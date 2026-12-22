# Kråkan M34 • tygvinge och skulderfäste

Använd M34 för båda vingarna. Den här revisionen ersätter M33:s mönster och kontur vid skuldran. Tyget har formats om över plattan och flyttats ut vid bröstet. Slagpennornas två geometrilager per vinge har också flyttats ut lokalt med upp till 2,7 mm. Grundläget för skuldran, tygspetsen och stjärtstödet är kvar.

## Lägg ut fjäderdräkten

Vingkontur-A3.pdf visar vänster vinge i skala 1:1, projicerad i ett plan som innehåller linjen från skuldran till tygspetsen. Alla mått är i mm. Nollpunkten är axelns centrum. Tygprofilen går 34,6 mm framåt och 294,2 mm bakåt. Vid leden ligger 22,6 mm ovanför linjen och 77,8 mm nedanför den. Utgå från de båda kanterna var för sig. Profilen är bredast 66,8 mm från leden. Där är bredden 127,7 mm i profil och cirka 132,2 mm mätt över välvningen. Tygkonturen smalnar av snabbare efter 175 mm.

Data/Vingbredd.csv visar snitt från framkant till spets. För att passa in material över en monterad vinge, använd kolumnen Längs välvt tyg. De två sista kolumnerna visar hur långt fjäderkonturen sträcker sig utanför tyget upptill och nedtill i projektionen. En enskild fjäder behöver också ha en bas att fästa i. De längsta fjäderspetsarna sitter 332,7 mm från vänster led och 332,4 mm från höger.

Fjaderlager-A3.pdf har en översikt och fem kalkeringsblad med samma riktmärken. Bilderna visar fjädergruppernas sammanlagda silhuetter. Färgerna hör till ritningen. Kråkan ska ha svart dräkt. Föreslagen arbetsordning är långa slagpennor, övriga pennor, mellanlager, täckfjädrar och sist skulderfjädrar. Fäst de längsta pennorna där tyget ännu är brett. Låt spetsarna överlappa fritt. Vid 25 mm bakom leden behövs särskild omsorg så att den nedre tygkanten döljs.

## Klipp och montera

1. Skriv ut Tygmonster-A4.pdf liggande i 100 %. Kontrollera att skalan mäter 50 mm. Lägg sidorna 1 och 2 omlott med de tre orange kryssen mot varandra. Kopiera A och B separat. Lägg till 5 mm sömsmån. Spegelvänd båda för andra vingen.
2. Placera den 16 × 12,5 mm stora förstärkningen på insidan av B. Vinkeln 14,2° ingår i mallen. Sidan 3 innehåller en mall i naturlig storlek och en förstoring. Det grå korset markerar axeln och ska lämnas helt. Markera de fyra hålen först när de stämmer med plattan. Hålens centrumavstånd är 6,0 × 7,2 mm. Lappens föreslagna tjocklek är 0,65 mm, hålen Ø1,6 mm och plattans hål Ø2,2 mm.
3. Sy de gröna linjerna mot varandra, med märkena 1–8 parvis. Sömlängderna är 337,02 och 336,79 mm. Fördela skillnaden över sömmen. Håll fållen innanför konturen.
4. Använd två separata öglor per vinge, en per hålrad. Trä Ø0,6 mm flätad lina genom tyg, lapp och platta och tillbaka genom nästa hål. Knyt på utsidan. Dölj åtkomliga knutar under fjädrarna. Säkra ändarna så att de inte går in i leden. Bilder/Fast.png och Isar.png visar kopplingen utan yttertyg och knutar.
5. DXF-filerna har mm som enhet. Tygmonster-mm.dxf har separata konturer PANEL_A och PANEL_B utan sömsmån. SEAM, MATCH, PATCH, EYELET och PIVOT är referenser. Vingkontur-mm.dxf och Fjaderlager-mm.dxf visar monterad profil. Deras origo ligger i skulderleden.

## Modeller och kontroll

Krakan-M34.blend visar hela korpen och den kinematiska rörelsen. Ruta 1 visar start, 40 och 122 vinghöjning med 5,2° och 81 vila. Vingled-M34.blend visar kopplingen och hur delarna säras. STEP-filerna visar mekaniken med förstärkning och idealiserade linor. Tyg och fjäderdräkt finns i Blender. Fästets två sidor och hela STEP-montaget har återimporterats med 14 respektive 353 giltiga solider. Data/Montering.csv visar 30 lokala parkontroller utan överlappande volym. Noll i kolumnen Fri anger anliggning.

Data/Vingspel.csv jämför M33 och M34 vid 53 lägen per sida, från −5,2° till +5,2°. Minsta avstånd från tygyta till hårt skal var 1,57 mm. Avståndet till den rörliga plattan med axel och arm var minst 0,776 mm, inklusive utrymmet för förstärkningen. Data/Fjaderprov.txt listar gruppnamn, minsta avstånd till skal i mm, motsvarande vinkel i grader och avstånd vid 0° respektive +5,2°. Minsta uppmätta avstånd var 2,10 mm. Fyra delnät för slagpennor ändrades. Data/Blender.txt visar största relativa förskjutning för kontrollpunkter på lapp och linor mot plattan över 161 bildrutor. Data/Vingstag.csv visar den nominella länkgeometrin.

Data/Utplaning.txt anger längdavvikelser i det förenklade triangelnätet. 95:e percentilen är 0,60 % för A och 0,99 % för B, som mest 1,46 % och 3,57 %. Data/Placering.txt anger hålcentrens överföring till B med högst 0,014 mm beräknad avvikelse. Detta är ett provmönster. Sömnad, tygtjocklek, töjning, nedhäng, knutar, fästets hållfasthet och servolast har inte verifierats fysiskt. Avstånden i CAD är nominella. Motorval och funktion på en byggd robot återstår.

CAD innehåller arbetsfiler. De färdiga modellerna och ritningarna kan öppnas direkt. För ombyggnad av hela modellen behövs även tidigare revisioner, mellanliggande delnät, Blender 4.3.2, CadQuery, NumPy, SciPy, scikit-image, MeshLib, ReportLab och ezdxf.

## Underlag och rättigheter
Kortens huvudmått och hålbilder utgår från [Espressifs fotavtryck](https://github.com/espressif/kicad-libraries/blob/main/footprints/Espressif.pretty/ESP32-S3-DevKitC.kicad_mod), Adafruits [PCA9685 rev C](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB) samt [tetra-aeros ICM-42688-P](https://github.com/tetra-aero/ICM-42688-P_breakout). Den sistnämnda är en särskild kortlayout. Komponenthöjder och kabellängder är antaganden. För motorn används en [sekundär jämförelsetabell](https://github.com/sdfgeoff/mini-gearmotor-sizing-website/blob/master/src/utils/motors/25d/hp-12v.ts). Tillverkardata för aktuell motor med givare saknas.

Krakan-M32/Grundmodell/Kallor.json anger de arkiverade CAD-referenserna och motormåttritningen som användes för Ø25-motorn och DRV8874. Kontrollera [drivkortets aktuella version](https://www.pololu.com/product/4035) och [TI:s kretsdata](https://www.ti.com/product/DRV8874) vid komponentval. Äldre referensmaterial till vingmönstret har en licensfil i Krakan-M32/Grundmodell.
Ledmått och servomontage är omarbetade från [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Den uppladdade materiallistan anger två MG996R. Servohuset är en uppskattad måttmodell. Inget datablad för exemplaret har verifierats. Fågelns proportioner har studerats i användarens [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Helmodellen har egna fjädrar, huvud och vingar utan rustning. Äldre dolda kroppsdelar bygger på användarens Common Raven, Kruk.obj. Kontrollera dess licens och upphovsperson före spridning.
