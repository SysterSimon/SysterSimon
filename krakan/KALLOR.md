# Underlag, arbetsgång och rättigheter

- [Robot Axis V1 av Axioma_Robotics](https://www.thingiverse.com/thing:5334670) är mekanisk referens under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). Ben, leder, servomontage och infästningar är omarbetade. Beakta begränsningen till icke-kommersiell användning.
- [Armored War Raven – Dark Fantasy Creature av Pigcraft](https://sketchfab.com/3d-models/armored-war-raven-dark-fantasy-creature-8d423aa65337450c98dc7047e6d10879) är proportionell formreferens under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Rustningen har utelämnats.
- Historiska arbetsfiler innehöll dolda referensdelar baserade på Common Raven, Kruk.obj. De har utelämnats ur dessa Blenderkopior. Äldre rapporter och beskrivningar hänvisar till tidigare versioner och innehåller silhuettjämförelser. Upphovsperson och licens för den använda filen behöver klarläggas före offentlig spridning av originalen. Materialet innehåller ingen ny generell licens.
- [Halsreferens 4670841](https://www.thingiverse.com/thing:4670841/remixes) är angiven som förebild. Den byggda halsen är anpassad för SG90-storlek. M51 visar ett geometriskt exempel baserat på mått och foton. Lägena är inte kalibrerade styrvärden.
- [M32](Krakan-M32/Las-mig.md) samlar länkar för kort, givare och motorer. Se [CAD-referenser](Krakan-M32/Grundmodell/Kallor.json) och [medföljande licens för äldre underlag](Krakan-M32/Grundmodell/SO-ARM100-LICENSE.txt).

## Arbeta vidare i filerna

Öppna den sparade helbilden i Blender 4.3.2 eller kompatibel version. Spela tidslinjen i kameravyn. För CAD räcker det att öppna de sparade STEP-filerna direkt. Huvudfilen i M50 och de två lokala nackstudierna i M51 har skilda syften. Enheterna är mm i STEP och m i Blender. CSV-filer har i regel semikolon som avgränsare och decimalpunkt.

M51/CAD innehåller konstruktions- och analysskript. Mappnamnen på disk börjar med Krakan-. Behåll mapparna på samma nivå. montera.py läser Krakan-M49/Inpassning-M49.step och hel.py utgår från en öppnad Krakan-M50.blend. film.py använder den färdiga Krakan-M51.blend. Kör endast i en arbetskopia eftersom vissa skript skriver över befintliga resultat.

Helbild/Kallor innehåller underlaget till den senare tiosekunderssekvensen. animate.py använder studio.py samt Stag.csv och Bildrutor.csv. Vid återskapande pekar A på Krakan-M51, R på dess Helbild och S på en arbetskopia av Helbild/Kallor. Öppna Krakan-M51.blend som indata. verify.py kontrollerar rörelsens geometri. Renderade mellanbilder och cachar ingår inte.

Tidigare beräkningar använder bland annat CadQuery, SciPy, NumPy, Manifold, Trimesh, MeshLib, lib3mf, CuraEngine 5, Blender och FFmpeg. Vissa skript har lokala sökvägar och förutsätter tidigare byggsteg. Underlaget är ett sparat konstruktionsläge, med färdiga modeller för direkt öppning. I M51 har hel.py anpassats så att den kan köras utan det äldre dolda vippbordet. Fullständig ombyggnad från samtliga historiska skript har inte provats i en ren miljö.
