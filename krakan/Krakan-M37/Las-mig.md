# Kråkan M37 • Vilostopp och vingmått

Monster innehåller ritningar för tyg, rör, fäste och fjäderlager med samma grundform som M34 och M35. Vingbredd-5mm.csv anger bredden längs tygets välvning och i profil samt fjädrarnas överhäng. Måtten är tagna från den digitala vänstervingen. Spegla för höger.

## Vilostopp

Öppna Vilostopp.pdf för monteringsbilder och lastfall. Vilostopp.mp4 och Vilostopp.blend visar vänster sida i rörelse. Vilostopp.step visar närbilden vid 25°. Det lilla drivhjulet och servot är dolda för att visa kontakten. Krakan-M37.step är hela mekanikens referensmontage vid 40° med 357 solider. Krakan-M37.blend har M36:s animation med de nya sidostyckena och fjäderdräkten. Rörelsen i filmen illustrerar geometrin. Den visar ingen aktiv balansreglering.

Ersätt V-02-Sida och H-02-Sida parvis. Stopp och förstärkning ingår i varje del. Använd separata STEP eller STL i mm eller Sidostycken.3mf med båda delarna. Filerna är nominella. Orientering och stöd vid tillverkning måste anpassas till processen. Lagerpassning, krympning och anliggning är särskilt viktiga. Pressa inte servona mot stoppen. De två oberoende benen har ingen gemensam axel.

Båda delarna har räknats som massiva PA12 med 1,05 g/cm³, cirka 26,3 g per sida. Med PETG vid 1,27 g/cm³ blir båda cirka 11 g tyngre tillsammans. Massbudgeten är preliminär. Stoppet kan ta upp last när benet är helt sänkt. Avlastning och trygg parkering vid strömavbrott är inte verifierade. Långtidskrypning, tillverkning, servoaxelns splinesinsats, servotemperatur och slutligt val av hjulmotor är öppna frågor.

## Beräkningar

Data/Svep.csv är avstånd från det tillagda materialet i 161 lägen per sida. Data/Passning.csv avser vänster sida vid 40°. Stoppkraft.csv använder det ideala servomomentet i statisk vila multiplicerat med 62/22. Givet noll servomoment återstår en kugglast från excentern. Ledlast.csv och Resning.csv gäller före avlastning. Snett lastade fall är räkneexempel. Tolerans.csv omvandlar en förskjutning vinkelrät mot flanken till vinkelfel vid tre radier.

FEM.csv gäller vald kort ribba vid 1 Nm, FEM-utan och FEM-lang visar jämförelser. Stoppkraft.csv skalar finaste nätets deformation och spänning med beräknat moment. Tryck och kraft i samma tabell avser den analytiska ytan. FEM använder trianglar vars centrum hamnar på ytan. Lokalt p99 gäller volymvägd von Mises-spänning i en sfär med 12 mm radie kring stoppet. Modellens inspänning och material är idealiserade.

För att upprepa lastberäkningarna med bifogade data kör CAD/run36.py, CAD/reaction.py och CAD/support37.py i den ordningen med NumPy och SciPy. CAD/wing37.py ger breddtabellen. CAD/stop.py körs i en separat tom arbetsmapp med CadQuery och skriver side.step som CAD/fem.py läser från samma arbetsmapp med Gmsh och SciPy. CAD/assembly37.py och Blender-skripten för hela montaget kräver även tidigare revisioner och arbetsfiler. Utskriftsunderlagen gäller de ändrade delarna. Robotens funktion har inte provats fysiskt.

## Underlag och rättigheter
Kortens huvudmått och hålbilder utgår från [Espressifs fotavtryck](https://github.com/espressif/kicad-libraries/blob/main/footprints/Espressif.pretty/ESP32-S3-DevKitC.kicad_mod), Adafruits [PCA9685 rev C](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB) samt [tetra-aeros ICM-42688-P](https://github.com/tetra-aero/ICM-42688-P_breakout). Den sistnämnda är en särskild kortlayout. Komponenthöjder och kabellängder är antaganden. För motorn används en [sekundär jämförelsetabell](https://github.com/sdfgeoff/mini-gearmotor-sizing-website/blob/master/src/utils/motors/25d/hp-12v.ts). Tillverkardata för aktuell motor med givare saknas.

Krakan-M32/Grundmodell/Kallor.json anger de arkiverade CAD-referenserna och motormåttritningen som användes för Ø25-motorn och DRV8874. Kontrollera [drivkortets aktuella version](https://www.pololu.com/product/4035) och [TI:s kretsdata](https://www.ti.com/product/DRV8874) vid komponentval. Äldre referensmaterial till vingmönstret har en licensfil i Krakan-M32/Grundmodell.
Ledmått och servomontage är omarbetade från [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Den uppladdade materiallistan anger två MG996R. Servohuset är en uppskattad måttmodell. Inget datablad för exemplaret har verifierats. Fågelns proportioner har studerats i användarens [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Helmodellen har egna fjädrar, huvud och vingar utan rustning. Äldre dolda kroppsdelar bygger på användarens Common Raven, Kruk.obj. Kontrollera dess licens och upphovsperson före spridning.
