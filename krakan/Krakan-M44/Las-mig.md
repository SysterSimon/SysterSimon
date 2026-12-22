# Kråkan M44 • Hopfällda vingar

Bilder/Vinge.png visar vänster vinge utifrån. I filmen lyfter vingarna lätt vid sänkning och resning och ligger intill kroppen i viloläget. Stjärtskon tar mark när hjulen rullat 32 mm framåt. Stjärtens yttre fjädrar har smalnats av och böjts nedåt lokalt för att gå fria från vingarna. Skon och vingfästena är oförändrade.

## Mått och mallar

Tygspetsen ligger 294,2 mm från skulderleden. Cirka 34,6 mm av stommen ligger framför leden. Största profilbredd är cirka 128 mm vid 67 mm från leden, cirka 132 mm mätt över välvningen där. Med fjädrarna blir raka avståndet från leden till yttersta spetsen 332,7 mm på vänster och 332,4 mm på höger sida.

1. Börja med Monster/Vingkontur-A3.pdf. För själva tyget gäller Tygmonster-A4.pdf med 5 mm extra sömsmån. Skriv ut i 100 % och mät kontrollstrecket på 50 mm. Se Monster/Las-mig.md för rör och hållare. Stommen är kvar från M35 och breddtabellen från M37.
2. V och H avser fågelns vänster och höger. Använd Placering-V-A3.pdf och Placering-H-A3.pdf som sidovyer med skuldran till vänster på båda bladen. Lägg lagren i ordningen S, P, M, T och K. Håll skulderleden fri. De 99 fjädrarna per sida i modellen kan också användas som formreferens vid val av riktiga fjädrar.
3. Fjadrar-V-A4.pdf och Fjadrar-H-A4.pdf ger ungefärliga plana former med uträtat skaft, utan fästflik. Dubbelkrökta ytor behöver anpassas. Fjädrarnas sammanlagda plana area är cirka 0,519 m² före spill och fästmån. I DXF är CUT enda skärlagret. SKAFT och ID är referenser.
4. Matt.csv kopplar varje nummer till rätt blad, skaftlängd, maximal bredd samt rot och spets i sidovy. X ökar mot tygspetsen och Y uppåt. Orange punkter visar var skaftet börjar i 3D-modellen. En del hamnar utanför tyget i sidovy. Förläng då roten med en tunn fästflik in på stommen och behåll spetsens läge. Fästflikar och infästningarnas hållfasthet är ännu inte dimensionerade.

## Beräknade minsta avstånd i mm

| Avstånd | Vänster | Höger |
|---|---:|---:|
| Vingfjädrar till stjärt | 4,13 | 4,51 |
| Tyg till stjärt | 15,81 | 15,71 |
| Vingfjädrar till däck | 35,29 | 29,55 |
| Tyg till däck | 43,29 | 43,29 |
| Vinge till golv | 42,35 | 43,32 |

Data/Spel.csv omfattar 27 vinklar mellan 0 och 5,2° och 41 höftlägen mellan 25 och 65° per sida. Data/Tidigare.csv visar tidigare utformning. I Data/Film.csv kontrolleras 169 bildrutor ur Blender. Stjärtfjädrarna når som lägst cirka 4,54 mm över golvet. Stagändarnas beräknade lägesfel mot lederna är under 0,001 mm i animationen.

Avstånden gäller idealiserade ytor i utvalda lägen. Fjädrarnas böjning, materialtjocklek och glapp kan förbruka de små marginalerna. Filmen visar en föreskriven rörelse på plant golv. Balans, motorkraft och hållfasthet under den kombinerade rörelsen är inte verifierade fysiskt. Motorvalet är öppet.

Det stora arkivet innehåller även den animerade Blender-modellen. Mekanisk STEP-sammanställning finns separat i M43.
## Underlag och rättigheter
Kortens huvudmått och hålbilder utgår från [Espressifs fotavtryck](https://github.com/espressif/kicad-libraries/blob/main/footprints/Espressif.pretty/ESP32-S3-DevKitC.kicad_mod), Adafruits [PCA9685 rev C](https://github.com/adafruit/Adafruit-16-Channel-PWM-Servo-Driver-PCB) samt [tetra-aeros ICM-42688-P](https://github.com/tetra-aero/ICM-42688-P_breakout). Den sistnämnda är en särskild kortlayout. Komponenthöjder och kabellängder är antaganden. För motorn används en [sekundär jämförelsetabell](https://github.com/sdfgeoff/mini-gearmotor-sizing-website/blob/master/src/utils/motors/25d/hp-12v.ts). Tillverkardata för aktuell motor med givare saknas.

Krakan-M32/Grundmodell/Kallor.json anger de arkiverade CAD-referenserna och motormåttritningen som användes för Ø25-motorn och DRV8874. Kontrollera [drivkortets aktuella version](https://www.pololu.com/product/4035) och [TI:s kretsdata](https://www.ti.com/product/DRV8874) vid komponentval. Äldre referensmaterial till vingmönstret har en licensfil i Krakan-M32/Grundmodell.
Ledmått och servomontage är omarbetade från [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670), [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Den uppladdade materiallistan anger två MG996R. Servohuset är en uppskattad måttmodell. Inget datablad för exemplaret har verifierats. Fågelns proportioner har studerats i användarens [Armored War Raven av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Helmodellen har egna fjädrar, huvud och vingar utan rustning. Äldre dolda kroppsdelar bygger på användarens Common Raven, Kruk.obj. Kontrollera dess licens och upphovsperson före spridning.
