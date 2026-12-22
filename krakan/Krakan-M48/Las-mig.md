# Kråkan M48 · Utrymme för den befintliga nacken

Fästet ska utgå från den byggda mekanismen i SG90-storlek. [Thingiverse 4670841](https://www.thingiverse.com/thing:4670841/remixes) är användarens referens. Sidan gick inte att öppna här. Underlaget bygger på användarens foton, mått och Kråkan M47. SG90 avser storleksklassen. Antal servon, fabrikat, kraft, fästhål och utväxling är fortfarande öppna.

![Sidovy vid hukning](Bilder/Profil.png)

## Val av läge

Behåll tills vidare den 140 mm långa skallen och 29° framåtlutning från normalen till bärplattan. Nackledens läge har beräknats med måttet 160–170 mm längs mekanismen från basens mitt, före lutning. Vid 165 mm ligger leden 80,0 mm framför och 144,3 mm över basens mitt. I chassits koordinater är basen (106, 0, 254) och leden (185,99, 0, 398,31) i mm. X pekar mot näbben.

I M47 vrids huvudet 17,5° nedåt relativt chassit från stående till vila på stjärten. Chassit lutar samtidigt bakåt. Sidovyn håller chassit stilla för att visa ledens rörelse. En symmetriskt centrerad nickled behöver ±8,75° för att återge rörelsen. Om huvudet från början följer basens lutning skulle man i så fall behöva vinkla huvudets neutralläge 20,25° bakåt mekaniskt. Detta är ett geometriskt exempel. Huvudets befintliga nolläge och stagens infästning avgör om någon omvinkling behövs. Vinklarna gäller huvudleden.

## Frigång

Jämförelsen gäller samma fyra hårda kroppsskal som i M47. Huvudet omfattar en förenklad skalle, käkbas, stängd näbb och provisorisk sadel. CAD-kontrollen omfattar 11 längder i steg om 1 mm och 71 nicklägen i steg om 0,25°. I samtliga längdfall är det minsta avståndet mellan undernäbben och kragens framkant vid full hukning.

| Bas till nackled | Stående | Hukad |
|---|---:|---:|
| 160 mm | 16,0 mm | 5,4 mm |
| 165 mm | 20,2 mm | 10,2 mm |
| 170 mm | 24,5 mm | 14,9 mm |

Måtten kan inte användas som garanti för att näbben kan öppnas. De omfattar heller inte glapp, sidorörelser, fjädrar, tyg eller verklig staggeometri. Lämna området under näbben mjukt. Om den verkliga längden är 160 mm ger 5,4 mm ganska litet utrymme för material och felplacering.

## Så används STEP-filen

Halsutrymme-M48.step är ett utdrag för inpassning. Den innehåller 30 närliggande delar och fyra referensvolymer. Alla 34 solider återlästes och klarade geometrikontrollen. Skallen och kroppsskalen visas i bild och ingår i beräkningen. De är utelämnade ur STEP-filen. Referensvolymerna ska inte skrivas ut.

- Turkos volym anger 60 mm bredd och 50 mm djup upp till 160 mm. Det orange fältet visar de sista 10 mm upp till 170 mm. Tvärmarkeringen visar endast ledcentrum vid 165 mm.
- Ljusblå volym ger extra 3 mm per sida på bredd och djup, totalt 66 × 56 mm, från 10 mm ovanför monteringsytan längs halsen. Minsta beräknade spel från detta utökade utrymme till hårt skal är 3,60 mm. Det är en marginal till omgivningen. Verkliga rörliga stag och kontakter måste rymmas där de passerar.
- Vid basen når kilens främre stopp till 25,9 mm framför mittlinjen. Halva basdjupet är 25 mm. Alltså återstår 0,9 mm. En genomgående utökning med 3 mm skulle kollidera med stoppet. Därför börjar tillägget 10 mm upp.
- Grundvolymen har som minst 7,52 mm till vardera hållaren för vingservona, 11,90 mm till själva vingservona och 3,83 mm till kabelvolymen för höger höft i referensläget. Den tidigare kabelvägen Q-Hals kommer bakifrån. Kontakt, dragavlastning och sista anslutning är öppna.
- Kilen ger lutning och ett främre stopp. Den saknar ett slutligt förband mot den verkliga halsbasen. Hålbilden lämnas öppen tills SG90-varianten är känd.

![M47 med provisoriska stag och turkos måttram](Bilder/Nacke.jpg)

Den turkosa ramen visar 60 × 50 × 165 mm. De blå blocken och stagen är äldre schematiska former från M47. Bilden visar ungefärlig placering under fjäderdräkten. [Detalj vid kilen](Bilder/Bas.jpg).

## Belastning vid nickning

M47 räknar med 140 g totalt, fördelat på 75 g skalle, 20 g stag och led samt 45 g servon och bas. Fördelningen är ett antagande. På den rörliga skallen tillkommer 12 g för hätta och ögon. Beräknat tyngdmoment vid övre leden är cirka 0,017–0,022 Nm och högsta motverkande moment cirka 0,033 Nm under M47:s beräknade hukning och resning. Största relativa nickhastighet är cirka 11,2°/s. Vid 10 mm vinkelrät hävarm motsvarar 0,033 Nm ungefär 3,3 N sammanlagd verksam kraft. Med snedare stag ökar kraftbehovet. En okänd servoutväxling eller minskad hävarm nära ändlägena kan påverka resultatet mycket.

Beräkningen avser skalle och hätta runt övre leden, med tyngdkraft och tröghet från M47:s bana. Den utesluter friktion, länkarnas egen dynamik, last från tyg, kabelmotstånd och stötar. Servokapaciteten kan därför inte avgöras av storleksklassen. Roboten är inte fysiskt provad.

## Underlag

Data/Huvud.csv och Kragkant.csv visar mätningarna. Data/Halsbas.csv gäller Blender-geometrin. Avstand-STEP.csv jämför de närmaste soliderna i M47 med tre olika rektangulära volymer från botten. Noll betyder kontakt eller överlapp. Marginal.csv gäller endast det utökade utrymmet ovanför 10 mm. Last34.csv och Last47.csv gäller de två tidigare motoralternativen. Inget motorval görs i denna revision.

CAD/uttag.py och visa.py körs i Blender med Krakan-M47.blend som ingång. CAD/plats.py tar ut omgivande delar ur Mekanik-M47.step. CAD/montering.py bygger inpassningsfilen från Data/Bas.step. CAD/spel.py, krage.py och ritning.py använder Data/Uttag.npz och körs i denna ordning. CAD/last.py använder M47:s massor, bengeometri och banor. Python-biblioteken omfattar CadQuery, NumPy, SciPy, trimesh, MeshLib och Matplotlib.

Robotens mekaniska bakgrund är [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Fågelns formreferens är bland annat [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Nackritningen och inpassningsvolymerna är gjorda för Kråkan.
