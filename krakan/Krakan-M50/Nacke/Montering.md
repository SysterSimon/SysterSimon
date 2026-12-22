# Kråkan • Halsens infästning i M50

Plattan och skenorna från M49 används fortfarande i M50. Den nya stjärtsadeln sitter i andra änden av bärplattan. Utskriftsfilen för nackfästet är Delar/Nackfaste-M49.3mf i huvudmappen. Den grå halsbasen och stagen är förenklade volymer enligt angivna yttermått. Exakt fäste mot den byggda varianten återstår.

![Halsen utan fjäderdräkten](Hals.jpg)

Låt ledutrymmet och området under näbben vara mjukt. Det tidigare geometriunderlaget M48 ger vid full hukning 5,4 mm till kragens framkant med 160 mm hals och stängd näbb. Vid 165 respektive 170 mm blir avstånden 10,2 och 14,9 mm. Den kortaste halsen ger liten marginal för strupfjädrar och monteringsfel. Öppning av näbben och sidorörelser ingår inte.

![Huvudets läge vid hukning](Profil.png)

![Nackfästet utan huvud och hals](Montering.jpg)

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

Lyft-M49.mp4 visar skenornas och plattans första rörelse vid demontering med öppet skal och borttagen hals.

## Montering

![Längdsnitt genom vänster skena](Snitt.png)

1. Ta bort kil 12. För in fyra muttrar i vardera skenan från utsidan, två i de sneda fickorna och två i de vågräta. Håll muttrarna på plats under monteringen. En liten tejpbit på öppningen kan hålla dem kvar tills skruvarna är i. Öppningarna vänds utåt, höga änden bakåt mot stjärten.
2. Sätt 49A på de lutande ytorna. Framstoppet ska ligga på den låga sidan mot näbben. Dra de fyra försänkta M3-skruvarna från ovansidan in i de övre muttrarna. Skruvhuvudena ligger nominellt 0,29 mm under anliggningsytan. För hård åtdragning kan skada plasten.
3. Trä eventuella band genom de två tvärkanalerna mellan skenor och överplatta. Kanalernas bredd är 3,65 mm, höjden 1,9 mm och avståndet mellan dem 24,3 mm. Sidourtag och rundade underkanter styr bandens väg.
4. Placera skenorna på bärplattan. Avståndet mellan skenornas centrum är 24 mm. Lämna 17 mm mellan skenornas främre lodräta ändar och bärplattans framkant. Dessa mått avser skenorna. Framstoppet skjuter längre fram. De nedre skruvarna sitter i X = 99 och 113 mm, Y = ±12 mm i chassit. Det motsvarar 41 respektive 27 mm från plattans framkant.
5. Sätt fyra brickor och fyra cylindriska M3-skruvar underifrån genom de två längsgående spåren. Rikta skenorna innan skruvarna dras ihop. Slitsarna tillåter förskjutning i längdled och infästningen är beroende av klämkraft. Förspänning och åtdragningsmoment är inte fastställda.
6. Halsbasen ska centreras vid X = 106, Y = 0, Z = 254 mm och ha en fri kabelväg bakåt. Vid 50 mm djup har den 0,9 mm nominellt spel till framstoppet. Använd endast band där de kan gå över en fast, bärande del. Servohorn, stag, kablar, givarledningar och rörliga höljen ska gå fria. Om basen saknar fri passage krävs en anpassad överplatta. Montering med enbart framstoppet räcker inte.

## Utskrift och digital kontroll

PETG med 0,4 mm munstycke, 0,16 mm från första lagret, 0,4 mm linjebredd, tre väggar, fem topplager, fem bottenlager och 100 % linjefyllning. Plan bädd, utan stöd i skivningskontrollen. 49A har undersidan nedåt och de två skenorna ligger med mutteröppningarna uppåt. Ingen maskinspecifik G-kod medföljer. Skivningen kontrollerar att verktygsbanor bildas. Verkliga bryggor, håltoleranser och plastens egenskaper återstår att verifiera.

De tre STL-filerna har var sin sluten volym. 3MF lästes in med tre delar och utan varningar. CuraEngine 5 gav 46 lager för överplattan och 61 för vardera skenan. Beräknad PETG-mängd är 25,72 g vid 1,27 g/cm³. Förenklade stålbeslag ger 10,36 g.
