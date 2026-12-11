"""Compile the actual Power House gate and 1s YAML owner together for CM98."""

import pathlib
import re
import subprocess
import tempfile
import unittest

from tests.support.cpp import compiler_command

ROOT = pathlib.Path(__file__).resolve().parents[2]


class WarmupExtensionRuntimeTest(unittest.TestCase):
    def test_actual_gate_and_owner(self):
        runtime = (ROOT / 'openquatt/includes/control/oq_power_house_runtime.h').read_text()
        yaml = (ROOT / 'openquatt/oq_warmup.yaml').read_text()
        methods = []
        for name in ('normal_start_input', 'warmup_demand'):
            match = re.search(rf'^  [\w:]+ {name}\([^{{]*\{{.*?^  \}}', runtime, re.M | re.S)
            self.assertIsNotNone(match, name)
            methods.append(match.group())
        observer = re.search(r'^    this->warmup_extension_restart_ = .*?^    this->run_extension_state_ = run_ext_decision.next;', runtime, re.M | re.S)
        self.assertIsNotNone(observer)
        owner = yaml.split('          const auto inputs = oq_sensor_source::runtime().room_control_snapshot(', 1)[1]
        owner = '          const auto inputs = oq_sensor_source::runtime().room_control_snapshot(' + owner.split('          if (changed) {', 1)[0]
        owner = (owner.replace('${oq_ot_room_temperature_fresh_expr}', 'ot_room_fresh')
                      .replace('${oq_ot_room_setpoint_fresh_expr}', 'ot_setpoint_fresh')
                      .replace('${ha_room_temperature_stale_s}', '900'))
        self.assertNotIn('${', owner)
        source = r'''
#include <cassert>
#include <cmath>
#include <cstdint>
#include <string>
#include "openquatt/includes/control/oq_power_house_tick_core.h"
#include "openquatt/includes/control/oq_power_house_demand_logic.h"
#include "openquatt/includes/control/oq_input_source_logic.h"
#define id(value) value
#define OQ_TOPOLOGY_DUO 1

template <typename T> struct Field {
  T state;
  bool has_state() const { return true; }
};
struct Select {
  std::string value;
  std::string current_option() const { return value; }
};
int oq_control_mode_code = 98, oq_heat_mode_code = 0, oq_strategy_active_code = 3;
int hp1_last_applied_level = 0, hp2_last_applied_level = 0;
bool oq_heating_external_support_run = false, oq_manual_hp_active = false, oq_manual_flow_active = false;
bool oq_warmup_settings_ready = true, oq_strategy_heat_request_active = false;
Field<bool> oq_warmup_enabled{true}, oq_enabled{true}, ph_run_extension_enabled{true};
Field<bool> heating_enable_valid{true}, heating_enable_selected{true};
Field<float> oq_warmup_trigger_c{0.0f}, oq_warmup_step_c{0.1f}, oq_warmup_step_minutes{60.0f};
Field<float> oq_warmup_max_hours{23.0f}, ph_comfort_band_below_c{0.2f};
Field<float> room_temp_selected{18.79688f}, room_setpoint_selected{18.5f};
Select oq_cm_override{"Auto"}, external_heat_demand_source{"Disabled"};
bool ot_room_fresh = true, ot_setpoint_fresh = true;
uint32_t clock_ms = 1000;
uint32_t millis() { return clock_ms; }
namespace oq_heat_intent_runtime {
  bool room_temperature_fresh(bool fresh) { return fresh; }
  bool room_setpoint_fresh(bool fresh) { return fresh; }
  uint8_t setpoint_source_code() { return 2; }
}
namespace oq_sensor_source {
  struct Reading { bool valid, fresh, held; uint32_t configuration_generation; float value; };
  struct Snapshot { Reading room, setpoint; };
  struct Runtime {
    Snapshot room_control_snapshot(bool room, bool setpoint, uint32_t) const {
      return {{room, room, false, 1, room_temp_selected.state},
              {setpoint, setpoint, false, 1, room_setpoint_selected.state}};
    }
  };
  Runtime& runtime() { static Runtime value; return value; }
}
namespace oq_power_house_runtime {
  struct Runtime {
    oq_power_house::StartupPhase startup_phase_ = oq_power_house::StartupPhase::READY;
    oq_heat_intent::State intent_state_;
    oq_power_house_run_extension::State run_extension_state_{
      oq_power_house_run_extension::Phase::WAIT_WARM_RESTART, 18.5f, false, false};
    bool warmup_extension_restart_ = false;
''' + '\n'.join(methods) + r'''
    void observe(const oq_power_house_run_extension::Input& run_ext_input,
                 const oq_power_house_run_extension::Decision& run_ext_decision) {
''' + observer.group() + r'''
    }
  };
  Runtime& runtime() { static Runtime value; return value; }
}
static bool owner_tick() {
''' + owner + r'''
    return changed;
}
int main() {
  namespace ext = oq_power_house_run_extension;
  auto& ph = oq_power_house_runtime::runtime();
  auto& warmup = oq_warmup_runtime::runtime();
  owner_tick();
  assert(!warmup.active());
  room_temp_selected.state = 18.6875f;
  ext::Input input{false, false, true, true, 18.6875f, 18.5f, 2736.0f, 1800.0f, 1, 1.0f, true};
  auto decision = ext::evaluate(input, {0.4f, 0.2f, 0.2f}, ph.run_extension_state_);
  assert(!decision.force_comfort_stop);
  ph.observe(input, decision);
  // In the real runtime this is published after all existing request caps.
  assert(ph.warmup_extension_restart_);
  assert(!ph.warmup_demand(clock_ms, true, true).extension_eligible);
  oq_strategy_heat_request_active = true;
  assert(ph.warmup_demand(clock_ms, true, true).extension_eligible);
  oq_cm_override.value = "Force CM98";
  owner_tick();
  assert(!warmup.active());
  oq_cm_override.value = "Auto";
  heating_enable_selected.state = false;
  owner_tick();
  assert(!warmup.active());
  heating_enable_selected.state = true;
  ot_room_fresh = false;
  owner_tick();
  assert(!warmup.active());
  ot_room_fresh = true;
  clock_ms += 1000;
  owner_tick();
  assert(warmup.active() && warmup.offset() == 0.0f && warmup.effective_target() == 18.5f);
  oq_control_mode_code = 1;
  clock_ms += 1000;
  owner_tick();
  assert(warmup.active());
  oq_control_mode_code = 2;
  hp1_last_applied_level = 1;
  input.cycle_active = input.actual_heating_active = true;
  decision = ext::evaluate(input, {0.4f, 0.2f, 0.2f}, ph.run_extension_state_);
  ph.observe(input, decision);
  clock_ms += 3600000;
  owner_tick();
  assert(warmup.active() && warmup.offset() == 0.0f);
  // Owner and consumer both refuse to retain warmup on a lower real goal.
  room_setpoint_selected.state = 17.5f;
  assert(!ph.warmup_demand(clock_ms, true, true).extension_eligible);
  owner_tick();
  assert(!warmup.active() && warmup.status() == oq_warmup::Status::SETPOINT_LOWERED);
  input.setpoint_c = 17.5f;
  decision = ext::evaluate(input, {0.4f, 0.2f, 0.2f}, ph.run_extension_state_);
  assert(decision.force_comfort_stop);
  ph.observe(input, decision);
  assert(!ph.warmup_extension_restart_);
}
'''
        with tempfile.TemporaryDirectory(prefix='openquatt-warmup-extension-') as tmp:
            path = pathlib.Path(tmp) / 'runtime.cpp'
            binary = pathlib.Path(tmp) / 'runtime'
            path.write_text(source)
            subprocess.run([*compiler_command('-I', str(ROOT)), str(path), '-o', str(binary)], check=True, timeout=60)
            subprocess.run([str(binary)], check=True, timeout=20)


if __name__ == '__main__':
    unittest.main()
