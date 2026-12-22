# Kråkan M41 • Balansen i längdriktningen

Öppna Balans.pdf och Balans-M41.mp4. Filmen visar 34:1 i halv hastighet med kort paus före och efter rörelsen. Den orange kurvan avser 47:1 i ett eget försök. Blenderfilen i det större paketet spelar upp 4 s i realtid. Den mekaniska utformningen och massorna följer M40. Underlaget för vingarna i M37 påverkas inte.

## Tolkning

- Två separata hjul på ett plant golv får samma moment. Kroppen släpps med en given vinkel från den aktuella jämvikten. Vid 65° höftvinkel är jämvikten −0,595° i chassits koordinater. Positiv avvikelse betyder näbben nedåt. Huvud, vingar och höftleder hålls stilla relativt kroppen under försöket. Huvud och hals är sammanlagt 140 g enligt uppgift. Fördelningen är uppskattad.
- Vid 10° framåt vänder hjulen efter 0,392 s med 34:1 och 0,389 s med 47:1. Efter 4 s står de cirka 7 respektive 9 mm framför startpunkten. Regleringen har en liten kvarstående avvikelse. En återhämtning innebär att kriterierna i rapporten är uppfyllda.
- De jämförda motorerna når båda den antagna strömgränsen. 34:1 ger större spänningsmarginal i detta fall. Motorerna är kandidater. Motorvärdena bygger på sekundärdata och antaganden. Kontroll mot tillverkarens aktuella tabell gick inte att utföra. Drivkortets faktiska strömgräns, batteriets spänningsfall, bromsning och värmeutveckling är öppna frågor.
- 36° är ett förslag till nedre körgräns med 10 mm tänkt reserv på plant golv. Det gäller enbart stödet vid en återhämtning från 10° bakåt med angivna antaganden. Vid 30° når stödet golvet redan vid cirka 9,17°. Vila är en egen kontrollerad rörelse, se M36 och de uppdaterade lasterna i M40. Kontakten och eventuell stöt ingår inte här.
- Gör inga slutsatser om högsta säkra lutning, förmåga att klara ett tröskelslag, en rullande start eller hur länge en verklig MG996R kan hålla ett visst moment utifrån gränsvärdena. Benen antas styva och lasten symmetrisk. Glapp, fjädring, hjulslirning, varierande spänning, värme, strömregleringens bandbredd och sensorbrus ingår inte. Sidolutning och sväng kräver en annan modell. Ingen fysisk provning gjordes.

## Modell och kontroll

Massor.csv innehåller 374 rader från M40, inklusive 210 g reserv. Modellen räknar i SI-enheter. Hjulradien är 0,05 m. Massan M är ungefär 2,352 kg. L är det radiella första massmomentet kring hjulcentrum, B tröghetsmomentet där utan de båda hjulens egenrotation och J hjulens sammanlagda rotationströghet. Vid högsta läget är L cirka 0,35048 kg m, B cirka 0,09282 kg m² och J cirka 0,000402 kg m². Hjulens rörelse betecknas x och kroppens avvikelse från jämvikten a. Med v och w som deras tidsderivator får varje motor relativ utgående vinkelhastighet v/r − w. Rotorns absoluta vinkelhastighet antas vara n v/r + (1−n) w. Varje rotors tröghet antas vara 10⁻⁶ kg m². Samma rotationsriktning antas genom växeln. B korrigeras för de rotorer som ingår i de fasta motormassorna.

- CAD/plant.py ger massmatris och återkoppling. CAD/sim.cpp integrerar två kopplade olinjära ekvationer med Runge–Kutta av fjärde ordningen. Momentet i data är drivmoment per hjul före avdrag för rotoracceleration. Rotortrögheten ingår direkt i massmatrisen. Arbetet beräknas från drivmoment och rullmotstånd. Det numeriska felet i energibalansen vid 10° är mindre än 2 × 10⁻⁹ J vid tidssteget 1 ms. Det kontrollerar integreringen inom modellen.
- Motorvärden vid 12 V för 34:1 respektive 47:1 är 300 och 220 r/min obelastat samt 1,06 och 1,48 Nm vid stopp. Tomgångsström 0,25 A och stoppström 5 A. Resistans 2,4 Ω i motorn och 0,4 Ω i bryggan. Batteri 9,6 V under last, fast spänningsfall 0,2 V, strömgräns 2,1 A per motor och rullmotståndstal 0,03. Förlustmomentet övergår mjukt genom noll. Motorns induktans försummas. Friktionstalet som krävs vid golvet beräknas ur resulterande kontaktkraft.
- Den virtuella återkopplingen har samma valda poler −2, −3, −9 och −12 per sekund i den linjäriserade modellen för båda utväxlingarna. Förstärkningarna räknas om vid ändrad höftvinkel eller växel. Ingen omräkning vid varierad rotortröghet. Mätning var 4 ms och normalt 12 ms fördröjning. Ideal vinkel och vinkelhastighet. Läget beräknas med 48 pulsräknarsteg per motorvarv och kroppsvinkel. Hastigheten skattas över 16 ms. Simuleringen har ingen koppling till robotens elektronik.
- CAD/legs.py kontrollerar benets kraftjämvikt mot momentet från virtuellt arbete, med antagen verkningsgrad 80 % och friktionspåslag vid excentern. Värdena är behov per ben. Enskilda maxima i en rad kan inträffa vid olika tider.

## Data

Svep.csv innehåller 2 600 fall från ±0,5° till ±25° i steg om 0,5°. Intervall.csv slutar vid första misslyckade vinkel från noll i respektive riktning. En andra kolumn begränsar även hjulens största avstånd från start till 150 mm. Lätt och tung rotor innebär halva och dubbla grundvärdet. Kombination innebär dubbel tröghet, 24 ms fördröjning, högst 1,5 A och friktionstal 0,40. I övrigt är friktionstalet 0,50 om inget annat framgår av CAD/grid.py.

Grepp innebär att beräknad friktion överskred antagandet någon gång. Efter den punkten gäller den beräknade banan bara om greppet räcker. Fall innebär vinkel större än 0,52 rad. Stjärt innebär golvkontakt. Ej åter innebär att tids- och rörelsegränserna inte uppfylldes. Återgångstid och extrema värden används endast för godkända fall. Vid avbrott kan vissa kolumner innehålla nan. Negativa avstånd i Stjart.csv betyder att startläget redan skär golvet. Rapportens stjärtavstånd gäller stödskon. Fjädrarnas form och böjning är inte kontrollerade här.

## Kör om

Från den uppackade mappen med Python 3, NumPy, SciPy och en C++17-kompilator under Linux. CSV-filerna skrivs om av skripten.

```
export OPENBLAS_NUM_THREADS=1
g++ -O3 -std=c++17 -fPIC -shared CAD/sim.cpp -o sim.so
python CAD/clip.py
python CAD/grid.py
python CAD/legs.py
python CAD/clearance.py
```

Blender 4.3.2 kan rendera den redan animerade filen i den stora utgåvan med CAD/render.py. För att skapa om animationen från grunden används CAD/animate.py på Krakan-M40.blend. Rendering och brusreducering använder arbetsmapparna frames och clean, Pythonpaketet oidn och Pillow. CAD/film.py använder FFmpeg och CAD/report.py använder ReportLab och DejaVu Sans. PDF-siffrorna är satta för den levererade körningen.

## Underlag och rättigheter
Kortens huvudmått och hålbilder utgår från [Espressifs fotavtryck](https://github.com/espressif/kicad-libraries/blob/main/footprints/Espressif.pretty/ESP32-S3-DevKitC.kicad_mod), Adafruits [PCA9685 rev C](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB) samt [tetra-aeros ICM-42688-P](https://github.com/tetra-aero/ICM-42688-P_breakout). Den sistnämnda är en särskild kortlayout. Komponenthöjder och kabellängder är antaganden. För motorn används en [sekundär jämförelsetabell](https://github.com/sdfgeoff/mini-gearmotor-sizing-website/blob/master/src/utils/motors/25d/hp-12v.ts). Tillverkardata för aktuell motor med givare saknas.

Krakan-M32/Grundmodell/Kallor.json anger de arkiverade CAD-referenserna och motormåttritningen som användes för Ø25-motorn och DRV8874. Kontrollera [drivkortets aktuella version](https://www.pololu.com/product/4035) och [TI:s kretsdata](https://www.ti.com/product/DRV8874) vid komponentval. Äldre referensmaterial till vingmönstret har en licensfil i Krakan-M32/Grundmodell.
Ledmått och servomontage är omarbetade från [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Den uppladdade materiallistan anger två MG996R. Servohuset är en uppskattad måttmodell. Inget datablad för exemplaret har verifierats. Fågelns proportioner har studerats i användarens [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Helmodellen har egna fjädrar, huvud och vingar utan rustning. Äldre dolda kroppsdelar bygger på användarens Common Raven, Kruk.obj. Kontrollera dess licens och upphovsperson före spridning.
