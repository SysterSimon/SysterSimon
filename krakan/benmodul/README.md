# Kråkan – benmodul

En kroppsburen MG996R driver båda benen över en 8 mm sexkantsaxel. Fötterna har tre framåtriktade tår och en baktå. Två 78 mm långa länkar på vardera sidan håller kroppsbryggan vågrät. Fågelns framåtriktning är positiv Y, höger är positiv X och uppåt är positiv Z. Alla CAD-mått anges i millimeter.

| Mått | Värde |
| --- | --- |
| Största bredd över klorna | 174,5 mm |
| Avstånd mellan benens mittlinjer | 100 mm |
| Monteringsplan | 98 × 88 mm |
| Kroppens fästhål | 4 × Ø4,5 mm, hålbild 58 × 62 mm |
| Monteringsplanets höjd | 203,9 mm upprätt, 179,7 mm i nigning |
| Slag framåt | 27,3 mm |
| Skenbenets vinkel från lodlinjen | 28–55° |
| Servoutslag från monteringsmitt | −24,6° till +31,2° |

## Bygg CAD-filerna

Använd Python 3.12 med CadQuery 2.7, NumPy, SciPy och VTK 9.3. Kör följande från denna katalog.

```sh
python src/mechanism.py ut
python src/foot.py ut/print
python src/assembly_step.py ut
```

`ut/build/Krakan_komplett.step` innehåller hela modulen i upprätt läge. Fötterna i STEP-filen har en förenklad facetterad yta för inpassning. De fullupplösta fötterna för utskrift finns i `ut/print`. `Kroppsfaste.step` har sitt origo vid knäaxelns mitt, 38 mm under kroppens monteringsplan. De genererade STL-filerna ligger i konstruktionskoordinater. Byggpaketets separata utskriftskopior har riktats mot bädden.

Sätt knävinkeln till 40° vid montering. Axelvev och servohorn pekar då rakt upp, med 24 respektive 12 mm radie. Det 50 mm långa staget kopplar ihop dem. Placera huvud och batteri så att tyngdpunktsprojektionen ryms inom fötternas stödyta i hela slaget. Provbelasta med den egna kroppen. Konstruktionen är digitalt rörelsekontrollerad och saknar fysisk lastprovning.
