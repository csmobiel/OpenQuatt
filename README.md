
# OpenQuatt [![Discord](https://img.shields.io/badge/chat-Discord-44cc11)](https://discord.com/channels/1176602554885492786/1464174190788874427) [![Release](https://img.shields.io/github/v/release/OpenQuatt/OpenQuatt?label=release&color=007ec6)](https://github.com/OpenQuatt/OpenQuatt/releases/latest)

## Persoonlijke fork – Geleidelijk verwarmen

> [!IMPORTANT]
> Dit is een onafhankelijke, experimentele fork van het officiële [OpenQuatt-project](https://github.com/OpenQuatt/OpenQuatt).
>
> Deze fork is gericht op het optimaliseren van geleidelijk verwarmen, met als doel een rustige vermogensopbouw, langere verwarmingscycli en een zo efficiënt mogelijke werking van de warmtepomp.

### Afwijkingen van de officiële firmware

| Functionaliteit | Officiële firmware bij introductie van deze fork | Persoonlijke fork |
|---|---|---|
| Startdrempel geleidelijk verwarmen | 0,5–5,0 °C | 0,0 °C of 0,5–5,0 °C |
| Start zonder thermostaatverhoging | Nee | Ja, bij instelling 0,0 °C |
| Maximale opwarmduur | Vast 8 uur | Instelbaar van 1–24 uur |
| Power House | Originele regeling | Uitgebreide koppeling met geleidelijk verwarmen |
| Geleidelijk herstarten vanuit langer doorverwarmen | Geen specifieke geleidelijke herstart | Ja, bij instelling 0,0 °C |
| Geleidelijk verwarmen boven het thermostaatsetpoint | Geen specifieke regeling voor deze herstart | Herstart op het laagst beschikbare geschikte vermogen, zonder temperatuurboost |

#### Startdrempel 0,0 °C

Bij een startdrempel van 0,0 °C wordt geleidelijk verwarmen automatisch geactiveerd zodra aan de normale voorwaarden voor warmtevraag wordt voldaan. Een nieuwe thermostaatverhoging is daarvoor niet meer noodzakelijk.

Hierdoor kan geleidelijk verwarmen ook beginnen wanneer de woning afkoelt terwijl het thermostaatsetpoint ongewijzigd blijft.

De normale startvoorwaarden en compressorbeveiligingen blijven van toepassing.

Bij instellingen van 0,5 tot 5,0 °C blijft de oorspronkelijke werking behouden. Waarden tussen 0,1 en 0,4 °C zijn niet beschikbaar.

#### Instelbare maximale opwarmduur

De maximale duur van een geleidelijke opwarmsessie is instelbaar van 1 tot 24 uur. De standaardwaarde blijft 8 uur.

Hierdoor kan geleidelijk verwarmen gedurende vrijwel een volledig etmaal actief blijven, mits de overige voorwaarden voor de opwarmsessie van toepassing blijven.

#### Koppeling met Power House

De bestaande koppeling tussen geleidelijk verwarmen en Power House is uitgebreid om te voorkomen dat Power House bij het starten van een nieuwe opwarmsessie tijdelijk met het volledige thermostaatsetpoint rekent.

Het doel is om vanaf het begin met het begrensde regeldoel van geleidelijk verwarmen te werken.

De bestaande boostberekening, waterbegrenzing, flowregeling, ontdooiregeling en compressorbeveiligingen zijn niet bewust gewijzigd.

#### Geleidelijk herstarten vanuit langer doorverwarmen

Bij een activeringsdrempel van 0,0 °C en ingeschakeld geleidelijk verwarmen is de bestaande opwarmregeling uitgebreid naar automatische herstarts vanuit de Power House-functie langer doorverwarmen (comfort extension).

Hierdoor kan geleidelijk verwarmen ook actief worden wanneer de warmtepomp na een comfortstop opnieuw mag starten, terwijl de kamertemperatuur nog boven het daadwerkelijke thermostaatsetpoint ligt.

Het beoogde gedrag is als volgt:

- De bestaande comfortstop en herstarttemperatuur blijven bepalend.
- Geleidelijk verwarmen creëert geen zelfstandige warmtevraag of nieuwe starttoestemming.
- Zodra een bestaande warmtevraag een herstart toestaat, wordt gestreefd naar het laagst beschikbare geschikte thermische vermogen.
- De vermogensbegrenzing wordt vanaf de eerste vrijgegeven regelcyclus toegepast.
- Bij een uitgestelde compressorstart blijft de geleidelijke startvermogensbegrenzing van toepassing.
- De regeling maakt onderscheid tussen een afgegeven compressorcommando en een daadwerkelijk draaiende compressor.
- Zolang de kamertemperatuur gelijk is aan of hoger is dan het daadwerkelijke thermostaatsetpoint, wordt geen interne temperatuurboost toegepast.
- Wanneer de kamertemperatuur onder het thermostaatsetpoint komt en de compressor daadwerkelijk draait, neemt de bestaande geleidelijke vermogensopbouw en boostregeling over.
- De bestaande maximale opwarmduur blijft van toepassing.
- Bij een nieuwe comfortstop of relevante verlaging van het thermostaatsetpoint vervalt de betreffende herstartstatus.

Bij het bepalen van het minimumvermogen wordt rekening gehouden met de bestaande compressorkandidaten, hun beschikbaarheid en de geldende elektrische vermogenslimieten.

Er wordt geen vaste compressorfrequentie, geen vast thermisch vermogen en geen vaste keuze voor een bepaalde compressor opgelegd.

Wanneer geen geschikt minimumvermogen kan worden vastgesteld of wanneer bestaande beschermingsfuncties voorrang vereisen, behoudt de oorspronkelijke regelketen de controle.

De oorspronkelijke vermogensvraag blijft afzonderlijk beschikbaar voor de bestaande low-load-hysterese, zodat de geleidelijke vermogensbegrenzing een reeds toegestane herstart niet onbedoeld blokkeert.

#### Voorbeeld van geleidelijk herstarten

Onderstaand voorbeeld gaat uit van:

- Thermostaatsetpoint: 18,5 °C.
- Langer doorverwarmen: ingeschakeld.
- Comfortstopmarge: 0,4 °C.
- Herstartafkoeling: 0,2 °C.
- Geleidelijk verwarmen: ingeschakeld.
- Activeringsdrempel: 0,0 °C.

| Kamertemperatuur | Beoogd gedrag |
|---|---|
| 18,9 °C | Bestaande comfortstop |
| Circa 18,7 °C | Geleidelijke herstart zodra de bestaande startvoorwaarden zijn vervuld |
| 18,5–18,7 °C | Verwarmen op het laagst beschikbare geschikte vermogen, zonder temperatuurboost |
| Onder 18,5 °C | Bestaande geleidelijke vermogensopbouw en temperatuurboost, nadat de compressorstart is bevestigd |

Dit voorbeeld introduceert geen vaste temperatuurgrenzen in de firmware. De daadwerkelijke grenzen worden bepaald door de ingestelde thermostaattemperatuur en de bestaande Power House-instellingen.

#### Behoud van oorspronkelijke functionaliteiten

Het uitgangspunt van deze fork is om de bestaande OpenQuatt-regeling uit te breiden zonder een afzonderlijke verwarmingsstrategie te introduceren.

De volgende oorspronkelijke functionaliteiten worden behouden:

- Power House en HouseLine.
- Het lerende woningmodel.
- De bestaande compressoroptimizer.
- De oorspronkelijke start- en stopvoorwaarden.
- Comfortbanden en comfortstop.
- Temperatuurstappen, boostinterval en maximale boost.
- De bestaande low-load-hysterese en drempelwaarden.
- Minimale draai- en stilstandtijden.
- Compressorbeveiligingen.
- Elektrische vermogensbegrenzingen.
- Flowregeling en Delta T-regeling.
- Watertemperatuurbegrenzing.
- Ontdooien (defrost).
- Oil return.
- Koeling.
- Bestaande externe integraties en bediening.

De persoonlijke wijzigingen zijn beperkt tot de onderdelen die noodzakelijk zijn voor de uitgebreide functie geleidelijk verwarmen.

De bestaande fysieke beveiligingen blijven leidend. Het behoud van het oorspronkelijke gedrag is gecontroleerd met broncodevergelijkingen, regressietests en vergelijkende softwaretests. Volledige gelijkwaardigheid onder alle fysieke bedrijfsomstandigheden is nog niet aangetoond.

### Firmware-updates

Deze fork behoudt de officiële OpenQuatt-updatekanalen.

- Het reguliere `main`-updatekanaal in de OpenQuatt-webapp verwijst naar de officiële stabiele OpenQuatt-firmware.
- Het reguliere `dev`-updatekanaal verwijst naar de officiële OpenQuatt-ontwikkelfirmware.
- Persoonlijke firmware wordt uitsluitend handmatig geïnstalleerd via OTA-upload.
- Gebruik hiervoor het juiste `firmware.ota.bin`-bestand voor de betreffende hardwareopstelling (Single of Duo).
- Bij installatie van officiële firmware vervallen de specifieke uitbreidingen van deze fork, voor zover deze niet inmiddels onderdeel zijn geworden van de officiële firmware.
- Maak altijd een volledige backup voordat je van firmware wisselt.

Bij terugkeer naar officiële firmware wordt aanbevolen om vooraf de startdrempel terug te zetten naar minimaal 0,5 °C en de maximale opwarmduur naar 8 uur, om problemen met de compatibiliteit van opgeslagen instellingen te voorkomen.

### Onderhoud van deze fork

GitHub Actions controleert dagelijks of er een nieuwe officiële stabiele OpenQuatt-release beschikbaar is.

Nieuwe officiële releases worden waar mogelijk automatisch samengevoegd met de persoonlijke wijzigingen in een afzonderlijke kandidaatbranch. Vervolgens worden de bestaande tests en firmwarecompilaties uitgevoerd.

Kandidaatversies worden pas na handmatige beoordeling overgenomen. Er vindt geen automatische installatie op de warmtepomp plaats.

Bij iedere nieuwe officiële release moet worden gecontroleerd of de volgende persoonlijke uitbreidingen correct behouden zijn gebleven:

1. De activeringsdrempel van 0,0 °C voor geleidelijk verwarmen.
2. De instelbare maximale opwarmduur van 1 tot 24 uur.
3. De uitgebreide koppeling tussen geleidelijk verwarmen en Power House.
4. Geleidelijk herstarten vanuit langer doorverwarmen, inclusief herstarts boven het thermostaatsetpoint.
5. De vermogensbegrenzing tijdens de eerste regelcyclus en een eventueel uitgestelde compressorstart.
6. Het bepalen van het laagst beschikbare geschikte vermogen met behoud van de bestaande compressoroptimizer.
7. Het onderdrukken van temperatuurboost boven of op het daadwerkelijke thermostaatsetpoint.
8. De correcte overgang naar de bestaande geleidelijke vermogensopbouw onder het thermostaatsetpoint.
9. Het behoud van de officiële OTA-updatekanalen.

Wanneer een officiële release een of meer van deze uitbreidingen inmiddels zelf ondersteunt, moet worden beoordeeld of de betreffende persoonlijke wijziging nog noodzakelijk is.

Persoonlijke wijzigingen worden niet zonder meer opnieuw toegepast wanneer de oorspronkelijke OpenQuatt-regeling inhoudelijk is veranderd.

Het uitgangspunt is om zo dicht mogelijk bij de officiële OpenQuatt-broncode te blijven en het aantal persoonlijke wijzigingen beperkt te houden.

Onnodige refactoring, cosmetische broncodewijzigingen en uitbreidingen buiten het doel van deze fork worden vermeden.

### Teststatus en ondersteuning

> [!WARNING]
> Deze fork is experimenteel en wordt ontwikkeld en getest op een eigen Quatt Duo-installatie met een Heatpump Controller Q-edition.
>
> Hoewel de geautomatiseerde softwaretests, firmwarecompilaties en kritische broncodecontroles zijn geslaagd, is de aangepaste regeling nog niet onder alle bedrijfsomstandigheden gevalideerd.
>
> Gebruik van deze firmware is voor eigen risico.

#### Teststatus per 11 december 2026

De uitbreiding voor geleidelijk herstarten vanuit langer doorverwarmen is ontwikkeld, getest en opgenomen in de persoonlijke main-branch via [pull request #2](https://github.com/csmobiel/OpenQuatt/pull/2).

De volgende controles zijn uitgevoerd:

- Formatteringscontrole van 581 C/C++-bestanden.
- Alle 165 native regressietests geslaagd.
- Alle gerichte Python-contracttests geslaagd.
- GitHub CI-controles geslaagd.
- Sanitizer-tests geslaagd.
- Volledige firmwarecompilatie voor Single en Duo geslaagd.
- Meerdere kritische broncodecontroles uitgevoerd.
- Aanvullende regressietests voor de tijdens de reviews aangetroffen functionele fouten.
- Vergelijkende softwaretests voor het behoud van oorspronkelijke functionaliteiten.
- Controle van de officiële OTA-updateadressen.
- Controle van de interne checksum en SHA-256-integriteit van de OTA-binary.
- Verificatie dat de Git-tree van de gecompileerde firmware overeenkomt met de definitieve broncode.

Referenties:

| Onderdeel | Identificatie |
|---|---|
| OpenQuatt-basisversie | v0.64.0 |
| Definitieve ontwikkelcommit | `ad2e1015` |
| GitHub-buildcommit | `102c949b` |
| Mergecommit persoonlijke main | `08e970d` |
| Pull request | [#2](https://github.com/csmobiel/OpenQuatt/pull/2) |
| GitHub CI | Run #10 |

De gecompileerde Duo-firmware is op 11 december 2026 geïnstalleerd op de eigen Quatt Duo V2-installatie.

De webinterface is na installatie bereikbaar, de bestaande instellingen zijn volgens de eerste controle behouden en het reguliere OTA-kanaal staat op `main`.

De praktijkvalidatie van de nieuwe geleidelijke herstartregeling loopt nog. Er heeft geen beoordeling door een werkelijk onafhankelijke tweede reviewer plaatsgevonden.

Deze fork wordt niet onderhouden of ondersteund door de oorspronkelijke OpenQuatt-ontwikkelaars.

Problemen die specifiek betrekking hebben op de wijzigingen in deze fork kunnen worden gemeld via de [issues van deze repository](https://github.com/csmobiel/OpenQuatt/issues), indien deze beschikbaar zijn. Belast de officiële OpenQuatt-ontwikkelaars niet met problemen die uitsluitend door deze fork worden veroorzaakt.

### Credits en licentie

Alle credits voor het oorspronkelijke OpenQuatt-project gaan naar de oorspronkelijke ontwikkelaars en de OpenQuatt-community.

De oorspronkelijke licentie blijft ongewijzigd van toepassing.

- [Officiële OpenQuatt-repository](https://github.com/OpenQuatt/OpenQuatt)
- [Officiële OpenQuatt-releases](https://github.com/OpenQuatt/OpenQuatt/releases)
- [Persoonlijke fork](https://github.com/csmobiel/OpenQuatt)

---

## Oorspronkelijke OpenQuatt-documentatie

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/brand/openquatt-logo-horizontal-dark.svg" />
  <img src="docs/assets/brand/openquatt-logo-horizontal-light.svg" alt="OpenQuatt" width="420" />
</picture>

OpenQuatt is open-source ESPHome-firmware voor Quatt Hybrid `Single`- en `Duo`-installaties. Het project geeft je lokaal inzicht, lokale controle, een uitgebreide web-app en optionele Home Assistant-integratie bovenop de bestaande Quatt-hardware.

> [!IMPORTANT]
> OpenQuatt is momenteel een **open-sourceproject op best-effortbasis**. Ontwikkeling, documentatie en ondersteuning worden door de community geleverd op basis van beschikbare tijd; er is geen gegarandeerde responstijd of individuele ondersteuning.
>
> Voor gebruiksvragen en hulp bij diagnose kun je terecht in het [OpenQuatt Discord-kanaal](https://discord.com/channels/1176602554885492786/1464174190788874427). Een reproduceerbare bug meld je als [GitHub-issue](https://github.com/OpenQuatt/OpenQuatt/issues/new/choose).

> [!WARNING]
> OpenQuatt is community-firmware voor gebruikers met enig technisch inzicht. Gebruik het bewust en test wijzigingen stap voor stap.
>
> Gebruik van OpenQuatt kan gevolgen hebben voor Quatts commerciële garantie. Raadpleeg de [actuele Quatt-voorwaarden](https://www.quatt.io/algemene-voorwaarden); wettelijke rechten staan daar los van.

## Kies je route

Kies alleen de route die bij jouw huidige hardware en situatie hoort. Home Assistant is geen onderdeel van de basisinstallatie.

| Jouw situatie | Begin hier | Wat je gaat doen |
|---|---|---|
| Nieuwe Heatpump Controller Q-edition met OpenQuatt voorgeïnstalleerd | [Q-edition aansluiten en in gebruik nemen](docs/q-edition.md) | Controller aansluiten, online brengen en Quick Start afronden. Zelf firmware flashen is normaal niet nodig. |
| OpenQuatt draait al | [Overzicht van de web-app](docs/web-app.md) | Instellingen beheren, updaten, backups maken en diagnose uitvoeren via `openquatt.local`. |
| Eerst alleen rondkijken | [Web-app demo](https://openquatt.github.io/OpenQuatt/demo/) | De interface bekijken zonder hardware of wijzigingen aan je installatie. |

## Wat is OpenQuatt?

OpenQuatt is bedoeld voor gebruikers van een Quatt Hybrid `Single` of `Duo` die:

- meer inzicht willen in wat de installatie doet;
- lokale controle willen via een uitgebreide web-app;
- instellingen en verwarmingsstrategie zelf willen beheren;
- koeling willen kunnen gebruiken waar hun installatie dat ondersteunt;
- Home Assistant willen gebruiken voor dashboards en automatisering;
- de juiste installatie- of beheerroute voor hun hardware willen volgen.

OpenQuatt richt zich niet op Quatt All-Electric, Quatt Chill of koppeling met Quatt HomeBattery.

Je hoeft voor de eerste installatie niet eerst alle technische achtergronddocumenten te lezen. De routekiezer hierboven brengt je direct bij de juiste handleiding. Home Assistant is optioneel voor OpenQuatt zelf en aanbevolen voor dashboards en automatisering.

## Ondersteunde combinaties

OpenQuatt ondersteunt momenteel Quatt Hybrid `Single` en `Duo` (V1, V1.5 en V2).

De [`Electropaultje Heatpump Controller Q-edition`](https://electropaultje.nl/product/heatpump-controller-q-edition/) is de ondersteunde OpenQuatt-module. Deze hardware is speciaal voor OpenQuatt gemaakt en is de basis voor support en nieuwe ontwikkeling.

De Q-edition ondersteunt `Single` en `Duo`, met Wi-Fi en Ethernet in dezelfde firmware. Bestaande Waveshare- en Heatpump Listener-modules worden niet meer ondersteund; v0.50.0 is daarvoor de laatste firmwarerelease.

## Wanneer is de installatie klaar?

De basisinstallatie is afgerond wanneer:

- `http://openquatt.local` stabiel bereikbaar is;
- Quick Start volledig is afgerond;
- de warmtepompgegevens worden bijgewerkt;
- aanvoertemperatuur, flow en buitentemperatuur aannemelijke waarden tonen.

Home Assistant en het meegeleverde dashboard zijn optionele vervolgstappen. Ze zijn niet nodig om OpenQuatt zelf te installeren of via de web-app te gebruiken.

Gebruik de [installer](https://openquatt.github.io/OpenQuatt/install/) om Wi-Fi via USB in te stellen of als herstelroute voor een HCQ. Ga bij problemen naar [Problemen oplossen](docs/problemen-oplossen.md).

## Mogelijkheden

OpenQuatt biedt:

- lokale controle en inzicht zonder afhankelijk te zijn van een cloud-dashboard;
- een uitgebreide geïntegreerde web-app voor installatie, instellingen, updates, backup en beheer;
- `Power House` als aanbevolen verwarmingsstrategie voor normale ingebruikname;
- koeling als bewuste OpenQuatt-functie waar de installatie dat ondersteunt;
- optionele Home Assistant-integratie met dashboards;
- OpenTherm-thermostaat- en ketelkoppeling op de Heatpump Controller Q-edition.

## Beperkingen

Belangrijke beperkingen voor deze fase:

- OpenQuatt is bedoeld voor Quatt Hybrid `Single` en `Duo`, niet voor Quatt All-Electric, Quatt Chill of Quatt HomeBattery.
- Alleen de Heatpump Controller Q-edition wordt ondersteund.
- OpenTherm-aansturing van de ketel via `OTB` is alleen beschikbaar op de Heatpump Controller Q-edition.
- OpenQuatt is geen officiële Quatt-helpdesk of individuele installatieservice.

## Documentatie

Belangrijkste pagina's voor gebruikers:

- [Heatpump Controller Q-edition aansluiten en in gebruik nemen](docs/q-edition.md) voor de normale route met nieuwe OpenQuatt-hardware
- [Overzicht van de web-app](docs/web-app.md) voor Quick Start, instellingen, updates, backup en beveiliging
- [OpenQuatt Home Assistant](docs/dashboard/README.md) voor dashboards, optionele HA-packages en de companion-repository
- [Verwarmen en comfort](docs/dagelijks/verwarmen.md) voor de keuze tussen Power House en stooklijnregeling; zie ook [Koelen](docs/dagelijks/koelen.md)
- [MQTT inputbronnen](docs/mqtt.md) voor externe MQTT-bronwaarden zoals dauwpunt, buiten- en kamerwaarden en toestemmingssignalen
- [Problemen oplossen](docs/problemen-oplossen.md) voor diagnose zonder meteen te gaan tunen

Meer heb je voor normaal gebruik meestal niet nodig.

## Licentie

Dit project bevat een `LICENSE`-bestand in de root van de repository.

Built with [ESPHome](https://esphome.io/).
