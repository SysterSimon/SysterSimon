# Kråkan M49 · Avtagbart nackfäste

M49 ersätter kil 12 med två skenor och en löstagbar överplatta. Lutningen är fortfarande 29° framåt. Skenorna använder spåren i bärplatta E-10 från M47. Den befintliga halsen har maximalt 60 × 50 mm bas och 160–170 mm till övre leden enligt uppgifterna. I huvudmodellen är måttet 165 mm längs halsen.

**Status** · Fästet mellan bärplattan och överplattan är modellerat med skruvar och muttrar. Hur den byggda halsen ska låsas mot överplattan beror på var dess fasta botten, servohorn och stag sitter. Bandkanalerna är förberedda. Hålbilden för användarens mekanism är ännu okänd. Ingen fysisk provning har gjorts. Den granskade CAD-geometrin bygger på användarens foton, mått och Kråkan M47–M48. [Thingiverse 4670841](https://www.thingiverse.com/thing:4670841/remixes) är användarens funktionsreferens. Länken kunde inte öppnas här. SG90 anger storleksklassen.

![Nackfästet mellan vingservona](Bilder/Montering.jpg)

De grå enheterna är vingservona. De ljusgröna remsorna visar det utrymme banden tar genom fästet. På bilden saknas själva halsen. De nedre skenorna är orange, överplattan är turkos och bärplattan är mörkblå. Färgerna särskiljer delarna i CAD. Svart PETG föreslås i den färdiga fågeln.

## Filer

- **Nackfaste-M49.3mf** innehåller de tre nya utskriftsdelarna på samma byggplatta. Delar innehåller motsvarande STL och STEP var för sig i utskriftsläge. Välj en av utskriftsversionerna.
- **Nackfaste-M49.step** visar de 23 delarna till fästet i chassits koordinater. **Inpassning-M49.step** visar omgivningen med vingservon, kabelvolymer, bandkanaler och en transparent volym för halsen. Bandens övre väg och lås är utelämnade. Volymerna ska inte skrivas ut.
- **Mekanik-M49.step** och **Vilolage-M49.step** innehåller var sitt samlat mekaniskt montage med 415 solider. I det första är höftvinkeln 40° i konstruktionskoordinater. I det andra är höftvinkeln 25° och kroppen lutar 15° bakåt mot markplanet vid Z = 0. Den smala stjärtskon 59B från M47 ingår i båda. Halsen är en utrymmesmodell i STEP. Fjäderdräkt och huvud visas i Blender.
- **Nackfaste-M49.blend** har monterat läge i bildruta 1 och sprängvy i bildruta 45. **Lyft-M49.mp4** visar den första delen av demonteringen med borttagen hals, öppet skal och förenklad visning av skruvar. **Krakan-M49.blend** är den separata helfiguren med rörelse för 34:1, 169 bildrutor vid 24 bilder/s. Det är ett räkneexempel. Hjulmotorn är inte vald.
- Bilder/Snitt.svg och Snitt.png visar infästningen. Bilder/Hals.jpg är en förenklad vy under fjäderdräkten. Skärmbilder och genomskärning är avsedda att läsas med angivna mått.

## Delar per robot

| Antal | Del | Specifikation |
|---:|---|---|
| 1 | 49A | Överplatta med framstopp, 53,75 × 61,60 mm i utskriftsplanet, 3,2 mm gods och 4,2 mm uppstickande stopp |
| 1 + 1 | 49B och 49C | Vänster och höger skena, 39 mm lång, 9,8 mm bred, högsta kant 25,70 mm |
| 4 | Övre M3 × 10 | Försänkt insexskruv, 90°, längd inklusive huvud, modellerad med Ø6,72 mm huvud |
| 4 | Nedre M3 × 10 | Cylindrisk insexskruv, längd under huvudet, modellerad med Ø5,5 × 3 mm huvud |
| 4 | Bricka | 3,2 × 7 × 0,5 mm, under bärplattan |
| 8 | M3-mutter | Sexkant, 5,5 mm nyckelvidd, 2,4 mm tjock. Ficka 5,85 × 2,70 mm |
| 2 | Möjliga band | Maximalt 2,5 × 1,1 mm i modellen. Välj längd efter den fasta basens omkrets. Placeringen av bandlåsen är öppen |

Blenderfilerna ingår i hela paketet. Det mindre utskriftspaketet innehåller bilder, film, den lokala mekaniken och utskriftsdelarna.

## Montering

![Längdsnitt genom vänster skena](Bilder/Snitt.png)

1. Ta bort kil 12. För in fyra muttrar i vardera skenan från utsidan, två i de sneda fickorna och två i de vågräta. Håll muttrarna på plats under monteringen. En liten tejpbit på öppningen kan hålla dem kvar tills skruvarna är i. Öppningarna vänds utåt, höga änden bakåt mot stjärten.
2. Sätt 49A på de lutande ytorna. Framstoppet ska ligga på den låga sidan mot näbben. Dra de fyra försänkta M3-skruvarna från ovansidan in i de övre muttrarna. Skruvhuvudena ligger nominellt 0,29 mm under anliggningsytan. För hård åtdragning kan skada plasten.
3. Trä eventuella band genom de två tvärkanalerna mellan skenor och överplatta. Kanalernas bredd är 3,65 mm, höjden 1,9 mm och avståndet mellan dem 24,3 mm. Sidourtag och rundade underkanter styr bandens väg.
4. Placera skenorna på bärplattan. Avståndet mellan skenornas centrum är 24 mm. Lämna 17 mm mellan skenornas främre lodräta ändar och bärplattans framkant. Dessa mått avser skenorna. Framstoppet skjuter längre fram. De nedre skruvarna sitter i X = 99 och 113 mm, Y = ±12 mm i chassit. Det motsvarar 41 respektive 27 mm från plattans framkant.
5. Sätt fyra brickor och fyra cylindriska M3-skruvar underifrån genom de två längsgående spåren. Rikta skenorna innan skruvarna dras ihop. Slitsarna tillåter förskjutning i längdled och infästningen är beroende av klämkraft. Förspänning och åtdragningsmoment är inte fastställda.
6. Halsbasen ska centreras vid X = 106, Y = 0, Z = 254 mm och ha en fri kabelväg bakåt. Vid 50 mm djup har den 0,9 mm nominellt spel till framstoppet. Använd endast band där de kan gå över en fast, bärande del. Servohorn, stag, kablar, givarledningar och rörliga höljen ska gå fria. Om basen saknar fri passage krävs en anpassad överplatta. Montering med enbart framstoppet räcker inte.

## Utskrift och digital kontroll

PETG med 0,4 mm munstycke, 0,16 mm från första lagret, 0,4 mm linjebredd, tre väggar, fem topplager, fem bottenlager och 100 % linjefyllning. Plan bädd, utan stöd i skivningskontrollen. 49A har undersidan nedåt och de två skenorna ligger med mutteröppningarna uppåt. Ingen maskinspecifik G-kod medföljer. Skivningen kontrollerar att verktygsbanor bildas. Verkliga bryggor, håltoleranser och plastens egenskaper återstår att verifiera.

De tre STL-filerna har var sin sluten volym. 3MF lästes in med tre delar och utan varningar. CuraEngine 5 gav 46 lager för överplattan och 61 för vardera skenan. Beräknad PETG-mängd är 25,72 g vid 1,27 g/cm³. Förenklade stålbeslag ger 10,36 g. Med 2 g för band är summan cirka 38,08 g. Det ersätter 15,53 g från M47, alltså en ökning med 22,55 g. Den totala beräknade vikten är nu 2,422 kg inklusive den tidigare reserverade massan på 210 g.

## Service och kabelspel

Bukskalet skymmer de fyra nedre skruvarna. Geometrin förutsätter öppet bukparti och fri tillgång ovanifrån. För skruvverktyget kontrollerades en rak cylinder med Ø8 mm och 100 mm längd under varje hål, med skruv och bricka borttagna. Närmaste modellerade kabel ligger cirka 3,02 mm utanför den volymen. Den provisoriska bukytan behöver tas undan.

Lossa först den strömlösa halsen med huvudet understött. Håll de nedre muttrarna på plats när skruvarna dras ut. Lyft fästet 2 mm rakt upp. Under följande 5 mm lyft förs det 3 mm mot näbben. Fortsätt uppåt. Animationsfilmen visar 36 mm lyft och återgång. Rörelsen gäller ett tomt fäste utan band och utan den övre mekanismen. Skruvarnas rotation är utelämnad. Monteringen sker i omvänd ordning.

| Granskad passage | Minsta beräknade spel |
|---|---:|
| Överplatta mot höger höftkabel, monterad | 3,70 mm |
| Skena mot samma kabel, monterad | 3,18 mm |
| Band mot närmaste vingservohållare | 3,94 mm |
| Fäste mot halskabel vid rent lodrätt lyft | 1,12 mm |
| Fäste mot halskabel med 3 mm förskjutning | 3,83 mm |
| Fäste mot samtliga granskade närdelar med förskjutning | 3,18 mm |

Lyftet är beräknat i 161 lägen, från 0 till 80 mm i steg om 0,5 mm. De 29 närdelarna omfattar bland annat vingarnas servofästen, stillastående horn och stag, bröst, två ramdelar och fyra kabelvolymer. Övre krage, huvud, dräkt, verkliga kontakter och rörliga kablar ingår inte. Skalan för spel mot kablarna bygger på triangulerade reservvolymer. Toleranser, kabelstyvhet, glapp och nötning tillkommer.

## Krafter och helhet

I den uppdaterade rörelseberäkningen följer både den antagna skallen på 75 g och hättan med ögon på 12 g den övre leden. I uppgivna 140 g för halsenheten ingår skalle, stag och bas med servon. Hätta och mjuk hals på tillsammans 26 g tillkommer i viktbudgeten. Fördelningen är uppskattad. M47:s omräknade bana använder de två alternativa 12 V-drivningarna med givare, 34:1 respektive 47:1. Huvudet nickar 17,5° i chassit och vingarna lyfter högst 5,2°. Mekanismen är en förenklad referens i Blender. Fästets läge bevarar M48:s frigångskontroll för stängd näbb.

- Vid hukning och resning beräknas som mest 0,160 Nm vid skenornas fot, 0,171 Nm vid överplattans skruvpar och 0,153 Nm över de två tänkta bandlägena. Varje moment gäller kring mitten mellan respektive rader. Beräkningen använder ett förenklat kraftpar utan förspänning. Vid lika last på båda skenorna blir största yttre dragreaktionen cirka 5,13 N per sida vid bärplattan, 4,17 N vid överplattan och 2,73 N per sida av det bakre bandet. Detta är lastfall, inga angivna tillåtna laster eller rekommenderade åtdragningsmoment.
- I längdplanet blir högsta momentbehovet under denna rörelse cirka 0,46 Nm per benservo vid jämn last, respektive 0,78 Nm vid antagen 75 % last på ena sidan. Beräkningen inkluderar de tidigare antagandena om 80 % verkningsgrad i överföringen och excenterfriktion. Kontinuerligt tillåtet hållmoment, temperatur och enskilda servons verkliga egenskaper är okända.
- Vid vila på plant golv beräknas cirka 1,03 N på stjärtskon, med tyngdpunkten cirka 12,25 mm bakom hjulcentrum. Underlaget förutsätter M47:s nominella kontaktgeometri. Stjärten är ett stöd och hjulen saknar mekanisk parkeringsbroms. Modellen garanterar ingen stabilitet på sluttning. I återläst STEP når båda hjul och sko markplanet med mindre än 0,001 mm numerisk avvikelse. Röret har 0,10 mm radiellt spel i skon.
- Förbandets förspänning, krypning i PETG, snedbelastning, verkligt bandlås, mekaniska stopp hos SG90-varianten, inverkan av fjäderdräkten och stötar ingår inte. Börja med den befintliga mekanismens botten och rörelseområde vid fortsatt anpassning. Ingen programvara för roboten har ändrats.

## Beräkningsfiler i hela paketet

Data innehåller CSV med semikolon som fältavgränsare och decimalpunkt. Utskrift och Skivning gäller delarna. Spel avser avstånd i fästet och mot närdelar. Noll anger ytberöring och kolumnen för skärning anger volym vid närkontakt. Gängor är släta i CAD. Omgivning gäller bland annat kabelvolymer och åtkomst, Verktyg den separat granskade stommen. Lyft och Lyft-fram jämför servicevägarna. Infastning sammanfattar krafterna. Kraft34 och Kraft47 beskriver hela rörelsen. Aterimport gäller de stora STEP-filerna.

CAD innehåller beräknings- och ritningsunderlaget. Kör från projektmappen med CAD i PYTHONPATH. S är en separat arbetskatalog för mellanresultat. Python-bibliotek omfattar CadQuery, trimesh, MeshLib, lib3mf, NumPy, SciPy och Matplotlib. Skivningsskriptet använder CuraEngine 5 från miljön för M46. Utskriftsgeometrin skapas av faste.py och utskrift.py. omvikt.py, cycle.py och last.py använder de medföljande indatafilerna. snitt.py genererar snittbilden. För att bygga om helheten från källfiler behöver montera.py och hel.py de föregående projektmapparna Krakan-M47 och Krakan-M48. Lyftkontrollerna använder tidigare Data/Bas.step i M48 och de triangulerade omgivningarna från kabel.py. För att läsa färdiga STEP-, 3MF- och Blenderfiler behövs inga tidigare revisioner.

## Referenser

Mekaniken bygger vidare på [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Ben, leder och infästningar är omarbetade. Formreferensen [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879) har [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Äldre dolda kroppsdelar i helfiguren bygger på användarens Common Raven, Kruk.obj. Upphovsperson och licens behöver klarläggas före spridning. M49:s nya fäste är ritat efter Kråkans bärplatta och användarens yttermått.
