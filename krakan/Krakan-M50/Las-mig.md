# Kråkan M50 • Stjärtstöd och vila

**På plant golv fungerar viloposen geometriskt.** I modellen når skons rundade spets och båda hjulen golvet samtidigt. Kroppen bärs fortfarande till cirka 96 % av hjulen. Beräkningen av viktfördelningen utgår från ditt huvud på 140 mm och den befintliga halsen. Huvudets läge ger liten ändring av lasten på stjärtskon i de studerade fallen. En frirullande robot kan däremot rulla även på ett svagt lutande golv. Räkna med behov av aktiv hjulhållning eller mekanisk broms vid lutning.

![Kråkan i vila](Bilder/Vila.jpg)

Vila-M50.mp4 visar sänkning, en sekunds vila och resning. Hjulens axelcentrum flyttas totalt 32 mm mot näbben mellan ändlägena. Filmen följer en beräknad rörelse för 34:1, med separata ben, 40° höftslag från 65° till 25°, 15° bakåtlutning i vila och en liten rörelse i de hopfällda vingarna. Beräkningen använder styva delar. En komplett fysisk robot har inte verifierats.

## Vad som har ändrats

Sadel 60B skruvas under en reviderad bärplatta E-10. Anliggningsytan har ökat från cirka 204 till 415 mm², beräknat i ett 0,01 mm djupt snitt med respektive bärplatta. Hela rörmodulen kan lossas vid service. Rör, stjärtfjädrar och stjärtsko 59B har kvar sina mått. Vänster höftkabel löper nu längre från sadeln. Spåren till nackfästet är kvar.

![Sadel från undersidan](Bilder/Sadel.jpg)

Turkos visar sadeln, mässingsfärg visar muttrarna och orange visar kabelvolymen. Färgerna hör till CAD-vyn. Svart PETG föreslås för den fysiska sadeln.

## Delar per robot

| Antal | Beteckning | Mått eller utförande |
|---|---|---|
| 1 | E-10-Platta | Reviderad platta i PETG, 190,5 × 112 × 4 mm. Tre nya försänkningar på ovansidan |
| 1 | 60B-Sadel | PETG, yttermått cirka 32,29 × 36,10 × 25,59 mm |
| 3 | M3 × 12 | Försänkt 90° insex, längden inkluderar huvudet. CAD-huvud Ø6,72 mm med 2 mm insex |
| 3 | M3-mutter | Sexkant, 5,50 mm nyckelvidd, 2,40 mm hög. Ficka 5,85 mm, djup 2,85 mm |
| 1 | 58-Ror | Kolfiberrör 8 × 6 mm, kaplängd 254,58 mm |
| 1 | 59B-Stjartsko | Förslag svart TPU 95A, max Ø14 mm, hylsa Ø11,2 mm |
| – | Lim | Välj för de faktiska kombinationerna kolfiber/PETG och kolfiber/TPU. Fogarna och deras hållfasthet är ännu inte kvalificerade |

## Utskrift och montering

**Stjartfaste-M50.3mf** innehåller bara platta och sadel, orienterade för 220 × 220 mm byggyta. Skon ligger för sig i **Delar/59B-Stjartsko.3mf** eftersom materialet är ett annat. I Delar finns även separata STL och STEP. Skriv ut en uppsättning. Modell 58 är kapunderlag. Äldre sadel 60 ersätts helt.

De två PETG-delarna har var sin sluten STL-volym. 3MF lästes in med två objekt och noll varningar. Digital skivning utfördes separat i CuraEngine 5 med 0,4 mm munstycke och linjebredd, 0,16 mm lager även i första lagret, tre väggar, fem topp- och bottenlager, 100 % linjefyllning och stöd avstängt. 25 lager och cirka 73,0 g för plattan, 160 lager och cirka 8,1 g för sadeln vid 1,27 g/cm³. Inga helt fristående öar hittades i sadelns 160 tvärsnitt. Taket i den lutande hylsan har överhäng. Hålets rundhet, första lagret och faktisk passning är inte verifierade. Håll rörets insida och limytor fria från lösa trådar och eventuellt stöd. Skon har plan ände mot bädden i sin egen utskriftsfil.

![Längdsnitt](Bilder/Snitt.png)

1. Arbeta med urtagen batterimodul, öppet skal och åtkomst till båda sidor av plattan. Flytta undan kabeln Q-Buck från den bakre skruven. Låt matningen vara bortkopplad. Vid nybyggnad monteras sadeln innan batteribädd, kablage och skal.
2. För in röret 24,0 mm i sadelns Ø8,2 mm hylsa. Lägg ett märke 10,4 mm från den andra änden. Skon träs över röret till märket. Limma båda ändarna med lämpligt lim enligt limleverantörens anvisning och låt fogarna härda avlastade. Modellen ger 0,10 mm radiellt spel och cirka 0,15 respektive 0,20 mm till bottnarna. Använd märkena för rätt instick.
3. Sätt muttrarna i fickorna under sadeln. Placera sadeln mot bärplattans undersida med röret snett bakåt och nedåt. Två skruvar hamnar till höger i färdriktningen, en till vänster. Skruvcentra mätta från plattans bakre kant är 5,90 och 17,50 mm på höger sida och 17,50 mm på vänster. Tväravståndet från mittlinjen är 13,35 mm. Hålen är Ø3,50 mm med 90° försänkning Ø7,30 mm upptill.
4. Skruva uppifrån och dra jämnt. För hård åtdragning kan spräcka eller deformera plasten. Skruvhuvudena ligger nominellt 0,29 mm under ytan. M3-huvuden varierar. Säkerställ att inget huvud sticker upp mot batteribädden. Skruvmoment, dragkraft och långtidskrypning i PETG är inte fastställda.
5. Led vänster höftkabel som i bilden. Kabelvolymen är Ø2,2 mm med minsta beräknad centrumradie 13,47 mm och en längd på 156 mm i den modellerade delen. Lägg till utrymme för kontakter och dragavlastning. Sätt tillbaka övrigt kablage, batteribädd och batteri först när alla skruvar är åtkomna. Service kräver fri buk och öppet batteriutrymme.

![Sprängvy](Bilder/Sprangvy.jpg)

Den lokala verktygskontrollen använde en rak Ø8 × 80 mm volym ovanför varje skruv. Batterimodulen skymmer alla tre och Q-Buck den bakre. Kontroll av närliggande ytor i viloläget gav 2,25 mm mellan höftkabel och ny sadel, mot 1,11 mm med den tidigare kabelvägen och samma nya sadel. Mot plattan har kabeln 3,45 mm och mot Q-Sakring 1,71 mm. Minsta spel från sadel till bukdelarna 21 och 22 är 2,35 mm. Det är nominella mått utan toleranskedja eller kabelrörelse. Sprängvyn visar delarnas ordning med omgivningen borttagen.

## Vad som bär lasten

| Beräkning | Resultat |
|---|---|
| Total beräknad massa inklusive 210 g tidigare reserv | 2,419 kg |
| Sadel, beslag, rör, sko och antaget lim | 22,87 g |
| Tyngdpunkt i vila | 11,77 mm bakom hjulens centrumlinje och 159,77 mm över golvet |
| Stjärtsko till hjulens kontaktlinje | 282,47 mm i längsled |
| Skolast på plan mark med styva delar | 0,988 N, cirka 4,17 % av tyngden |
| Båda hjulen sammanlagt | 22,74 N |
| Minsta nominella frigång under fjädrar respektive rör | 4,54 mm och 6,26 mm |
| Med elastiskt rör vid E = 70 GPa, utan längskraft | Cirka 0,28 mm vertikal rörelse i röret och 4,30 mm frigång under fjädrarna |
| Med samma rör och 1 mm extra sättning i skon | Cirka 3,45 mm kvar under fjädrarna |

Frigången har beräknats från stjärtens och rörets geometri vid 2 801 tidpunkter per utväxling. Den räknar med styvt monterade fjädrar. En andra modell tar hänsyn till rörböjning och ändrad kroppslutning i stillastående. En idealiskt fast inspänd balk med 234,58 mm fri längd används. Med en ogynnsam tangentiell kraft motsvarande 25 % av normalkraften blir rörets beräknade böjspänning cirka 6,5 MPa och fjäderspelet 4,25 mm. Fem millimeter extra sättning ger kontakt med fjädrarna. Tvärlast, stötar, limsläpp, skevhet och lokalt mjuka fjädrar är inte simulerade.

### Huvud och hals

Din SG90-anpassade hals har behandlats som en enhet på 140 g inklusive huvudet. Jag tolkar 160–170 mm som längs halsen från monteringsytan till övre leden. Halsen lutar 29° framåt i kroppens koordinater. Grundfallet använder 165 mm och 75 g skalle, 20 g stag och 45 g servon med bas. Hätta och ögon tillkommer med 12 g och mjuk hals med 14 g. I 45 räknefall flyttas upp till 20 g mellan bas och skalle, längden ändras mellan 160, 165 och 170 mm och huvudvinkeln mellan 0° och 17,5°. Stödkraften blir 0,94–1,05 N och tyngdpunkten ligger 11,22–12,54 mm bakom hjulen. Fördelningen är antagen. Ändringar av hela robotens tyngdpunkt drygt 11 mm framåt kan avlasta stjärten helt.

[Bilder, frigång och montering av nackfästet](Nacke/Montering.md)

Nackfästet M49 ingår oförändrat i montaget och dess 3MF ligger i Delar som tillval. Halsbasen har 60 × 50 mm reserverat utrymme. Detaljer om hålbild och fria passager för stag och servohorn på den byggda varianten saknas. [Thingiverse 4670841](https://www.thingiverse.com/thing:4670841/remixes) är din uppgivna funktionsreferens. Modellen bygger på mått och foton. Den länken kunde inte verifieras. Fästet mot din befintliga mekanism är därför preliminärt.

### Kan strömmen slås av i vila?

**Strömlös parkering är inte säkerställd.** Med frirullande hjul, inget rullmotstånd och antaget friktionstal 0,25 mot skon är beräknad gräns cirka 0,52° med näbben nedför och 0,69° med näbben uppför. Skons friktion bestämmer här när roboten börjar rulla. Med fasthållna hjul når skons normalkraft noll vid ungefär 4,21° nos ned i grundfallet. Dessa gränser gäller längslutning och är inga godkända driftgränser.

Vid jämn lastfördelning och utan hjälp från ändstoppen beräknas cirka 0,38 Nm per MG996R i vila. Om båda stoppen har full anliggning och hela hållmomentet tas mekaniskt blir kraften mot varje stopp ungefär 34 N. Kuggarna kan då fortfarande överföra cirka 11 N via styrstagets excenter. Uppskattad elastisk rörelse i stoppet motsvarar 0,11° vid höften. Ett glapp på 0,10 mm ökar den sammanlagda rörelsen till cirka 0,36° eller 1,03° vid servot. Verklig avlastning beror på glapp, servots dödband, styrsignal och tillverkning. Pressa inte servona mot stoppen för att uppnå de beräknade värdena.

Den nya rörelseberäkningen utan avlastning ger som mest cirka 0,46 Nm per benservo vid symmetrisk belastning och 0,78 Nm på den mer belastade sidan vid 75 % lastandel. Det är modellvärden. Hjulmotorerna 25D HP med givare och 34:1 respektive 47:1 kvarstår som alternativ. Inget motorval är låst.

## Innehåll

- Lilla paketet innehåller bilder, film, lokalt STEP-montage, lokal Blenderfil med sprängvy i bildruta 55 samt utskriftsfiler. Stjartfaste-M50.step har elva kroppar inklusive kabelvolymen.
- Hela paketet har även Mekanik-M50.step med höftvinkel 40° i konstruktionskoordinater, Vilolage-M50.step vid 25° med golv på Z = 0 och Krakan-M50.blend med fjädrar och rörelse i 169 bildrutor vid 24 b/s. STEP-filerna lästes in på nytt med 421 giltiga solider vardera. Gängor och vissa köpedelar är förenklade. Hela montaget är referens för inpassning. Utskriftsfilerna här gäller ändrade delar och angivna tillval.
- Data innehåller mått, skivning, näravstånd, verktyg, reaktionskrafter, sättning, vilostopp och de två rörelsefallen som CSV med semikolon och decimalpunkt. Under Data finns också historisk geometri för jämförelsen. Använd endast Delar samt den separata 3MF-filen för utskrift.
- CAD innehåller beräkningsunderlaget. montera.py och hel.py använder STEP- och Blenderfiler från M49. S anger arbetskatalog och CAD läggs i PYTHONPATH. Skivningsskriptets programsökvägar är lokala. Verktyg som använts är CadQuery, Trimesh, MeshLib, SciPy, lib3mf, CuraEngine 5, Blender 4.3 och FFmpeg.

## Referenser

Mekaniken bygger vidare på [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Ben, leder och infästningar är omarbetade. Formreferensen [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879) har [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Äldre dolda kroppsdelar i helfiguren bygger på användarens Common Raven, Kruk.obj. Upphovsperson och licens behöver klarläggas före spridning. M50:s sadel är ritad för Kråkans bärplatta och rör.
