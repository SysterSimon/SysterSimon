# Kråkan M51 • Hals, stag och ny krage

**Rekommendation. Behåll 140 mm-skallen och den befintliga SG90-anpassade halsen.** Jag har gett näbben större rörelseutrymme genom att sänka kragens framkant 12 mm och flytta den 5,4 mm bakåt. Halsbasen sitter kvar på fästet från M49 med 29° framåtlutning. Den fasta kragen täcks av mjuka, överlappande strupfjädrar. Håll tyg, lim och styva fjäderskaft borta från ledögon och rörliga stag.

![Nacke i genomskärning](Bilder/Nick.jpg)

Den turkosa detaljen visar den bortre halvan av krage 41B. Det blå blocket visar ett antaget utrymme för servopaketet. Silverfärgade stag, orange horn och ledögon visar ett möjligt sätt att överföra nickrörelsen. Nackens bärplatta är mörkblå. Huvud, näbb och stag är förenklade modeller efter uppgivna mått och foton. [Thingiverse 4670841](https://www.thingiverse.com/thing:4670841/remixes) är den angivna funktionsreferensen. Åtkomsten till länken blockerades med HTTP 403. Ingen exakt hålbild, armgeometri eller färdig styrsignal har härletts från länken. Inget behöver köpas eller byggas om utifrån de antagna stagmåtten.

## Börja här

- **Nick-M51.mp4** visar den modellerade 17,5° nickningen i chassits koordinater. Filmen visar den nedåtgående rörelsen, en paus och samma sekvens baklänges. Kråkan lutar i sin helhet 15° bakåt i vila. Huvudets orientering ändras därför betydligt mindre i förhållande till golvet.
- **41B-Krage.3mf** är utskriftsdelen och ersätter 41-Krage. **Delar/41B-Krage.stl** är samma del. Den gamla kragen tas bort. Underkanten och passningen mot bröstet är bevarade. M51 ändrar inga hål i nackfästet och förutsätter samma serviceåtkomst som M49–M50.
- **Nacke-Neutral-M51.step** och **Nacke-Nick-M51.step** visar vardera 36 solider för fästet och det geometriska exemplet i ändlägena. Varje STEP är en lokal studie. Skallen och kragen visas i Blender. Förenklade armar och tappytor saknar bland annat lagerspel, gängor och servosplines. De är inte ritningar för tillverkning.
- I hela paketet finns **Krakan-M51.blend** med robotens rörelse och fjäderdräkt samt **Nacke-M51.blend** med frilagd rörelse och halverad krage. Båda har 169 bildrutor vid 24 b/s och öppnas i vila. Bildruta 1 är neutral, 85 är vila och 169 är återgång. Hjulens 34:1 är ett räkneexempel. Hjulmotorvalet är fortfarande öppet. M50:s STEP-filer för chassit gäller fortsatt.

## Spel till undernäbben

![Före och efter ändringen](Bilder/Spel.png)

Jag tolkar 160–170 mm som längden från basens mitt till huvudleden längs halsen, mätt före lutning. Vid 165 mm ligger övre leden cirka 80 mm framför och 144 mm ovanför basen i chassits koordinater. I det nya skalet får en volym på 60 × 50 mm som följer halsen upp till 170 mm en minsta marginal mot kragen på 8,25 mm. Detta gäller kragen separat. Närmare delar finns vid basen.

| Hals | Stängd näbb, tidigare | Stängd näbb, 41B | 41B med 10° käköppning | 41B med 20° käköppning |
|---|---:|---:|---:|---:|
| 160 mm | 5,4 mm | 18,2 mm | 14,0 mm | 8,6 mm |
| 165 mm | 10,2 mm | 23,0 mm | 19,0 mm | 13,6 mm |
| 170 mm | 14,9 mm | 27,8 mm | 24,0 mm | 18,5 mm |

Kolumnerna för stängd näbb gäller 17,5° nickning utan sidvridning. Övriga kolumner anger minsta spel i de undersökta lägena. Den fasta modellen omfattar bröst, krage, rygglucka och bakstycke. Värdena gäller hårda ytor före tyg och fjädrar.

- Stangd.csv omfattar 781 lägen för 11 längder med 1 mm steg och 71 nickvinklar med 0,25° steg.
- Svep.csv omfattar 1 125 lägen med tre halslängder, 15 nickvinklar, fem vridningar kring halsens riktning mellan −20° och +20° och fem antagna käköppningar mellan 0° och 20°. Vridning och käköppning används som geometriska kontrollfall. Dessa rörelser är inte anslutna till det visade stagparet. Minsta spel är 8,62 mm.
- Den antagna käkleden ligger 12 mm framför och 10 mm över nackleden i huvudets neutrala koordinater. I Kakled.csv varieras ledcentrum mellan 6–18 mm framåt och 4–16 mm uppåt. I 243 ytterligare fall vid maximal nickning sjunker minsta spel till 6,21 mm. Det är ingen garanterad marginal för den verkliga mekanismen. Håll därför den närmaste zonen fri från styva fästen. Ingen öppningsgräns för käken är fastställd.

## Stag under fjädrarna

Den befintliga halsen har företräde. För att undersöka utrymmet har jag ritat ett eget exempel med två parallella stag på 26 mm inbördes avstånd. Antaget centrumavstånd från servohornets axel till hålet är 10 mm. Övre ledögat ligger i neutralläget 15 mm bakåt och 6 mm nedåt från huvudleden, mätt i den lutande halsens koordinater. Nedre hornaxeln ligger 39 mm över basen och 5 mm bakom halsens centrum. Den blå volymen är 60 × 50 × 32 mm, där enbart de två första måtten är uppgivna maxmått.

- Vid nominellt 165 mm är staglängden mellan ledcentrum 120 mm. För 160 respektive 170 mm blir den 115 respektive 125 mm med samma antaganden. Staglängden är konstant genom rörelsen. Stagens modellerade diameter är 2 mm, ledögonens 7 mm.
- Hornet vrids 28,76° från neutral till maximal nickning. Om hornradien ändras till 9–11 mm och övre armens längdmått till 12–18 mm blir utslaget i stället cirka 21–40°. Använd inte dessa vinklar som styrgränser för den byggda halsen.
- Modellen lämnar som minst 5,39 mm mellan stagens rörelse inklusive ledögon och sidorna i det antagna 60 × 50 mm utrymmet. Avstånd till provskallen inklusive sadel är minst 4,15 mm i de 213 studerade nicklägena. Minsta spel till hårda kroppsskal är 49,05 mm för samma staggeometri. De avsedda kopplingarna till huvud och servon utgör separata delar. Tyg kan dras in i ett sådant mellanrum. Fäst strupdräkten i kragens fasta ytterkant och avsluta den löst mot huvudet.
- Med 140 g för hela halsen och huvudet antas 75 g skalle, 20 g stag och led samt 45 g bas och servon. Hätta och ögon tillkommer med 12 g och mjuk hals med 14 g. I de två beräknade körfallen blir största moment vid övre leden omkring 0,032 Nm. Om ett enda stag överför hela momentet innebär detta omkring 2,0 N och 0,017 Nm vid hornet i den ideala mekanismen. Vid jämn lastdelning halveras värdena per sida. Ledfriktion, länkarnas egen dynamik, glapp, tygmotstånd, rörelse hos käken, stötar och eventuell motverkan mellan servon är utelämnade. Beräkningen verifierar därför inte servokapaciteten.

**Återstående osäkerhet.** Det saknas mått på det byggda servopaketets fasta botten, hålbild, ledlägen och hornradier. En måttsatt bild från sidan och en från undersidan, eller CAD-filen för den anpassade mekanismen, skulle skilja den verkliga konstruktionen från räkneexemplet. Bandkanalerna på M49 är kvar. Inga band ska läggas över rörliga delar. Den här revisionen fastställer utrymmet och kragens form. Infästningen av den egna mekanismen är fortfarande preliminär.

## Utskrift och digital kontroll

41B skrivs stående på den plana kanten som möter bröstet. Filen ligger i utskriftsriktning. Byggmått cirka 155,2 × 159,7 × 35,2 mm. Svart PETG föreslås. Digital skivning utfördes med 0,4 mm munstycke och linjebredd, 0,16 mm från första lagret, tre väggar, fem topp- och bottenlager, 100 % linjefyllning och stöd avstängt. CuraEngine 5 gav 220 lager och 18,98 g vid 1,27 g/cm³. Maskinspecifik G-kod medföljer inte. Överhäng och verklig vidhäftning är inte fysiskt provade.

Både STL och 3MF lästes in som en sluten kropp utan upptäckta självskärningar. Antalet öppningar och underkantens kontaktpunkter är bevarade. Den nya delen sparar cirka 2,18 g räknat på solid volym. Beräknad totalmassa för roboten är 2,416 kg inklusive tidigare reserver. M51:s vilolast på stjärtskon blir cirka 1,00 N. Mekanisk låsning och strömlös parkering är fortfarande inte verifierade.

### Beräkningsunderlag i hela paketet

Data innehåller CSV med semikolon som fältavgränsare, millimeter, grader och decimalpunkt om inget annat anges. Stag och Havarm visar antagen geometri. Last34, Last47, Horn34 och Horn47 visar rörelse, moment och krafter. Kolumnen Euler 1 mm är ett separat idealfall för ett massivt ledat stålstag med 1 mm diameter. Den avser inte den ritade frigångsvolymen. Data innehåller även äldre geometri och snitt för jämförelser. Använd enbart 41B-Krage.3mf eller STL-filen i Delar för utskrift.

CAD innehåller källor för geometri, analys och rendering. Scriptsökvägen är CAD och S anger arbetskatalog. Skivningsverktygets sökvägar är lokala. montera.py behöver Inpassning-M49.step. hel.py behöver Krakan-M50.blend. film.py använder den nya helmodellen. Kontrollerna använder bland annat CadQuery, Manifold, Trimesh, MeshLib, SciPy, lib3mf och Blender 4.3.2.

## Referenser

Mekaniken bygger vidare på [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Ben, leder och infästningar är omarbetade. Formreferensen [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879) har [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Äldre dolda kroppsdelar i helfiguren bygger på användarens Common Raven, Kruk.obj. Upphovsperson och licens behöver klarläggas före spridning. M51 ändrar kragens framkant och visar ett eget exempel på nackstag.
