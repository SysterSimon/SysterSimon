# Kråkan M51 – överlämning

## Konstruktionen

Kråkan ska vara så kompakt som mekaniken tillåter och ha formen av en svart korp med kraftigt bröst, grov näbb och yviga strupfjädrar. Bakre länkar ska se ut som organiska fågelben. Främre länkar ska vara diskreta och transparenta eller vita. Benen har separata axlar och var sin hjuldrift. Konstruktionen med genomgående axel och fasta fötter från en annan prototyp hör inte till M51.

| Parameter | Aktuellt underlag |
|---|---|
| Befintlig skalle och hals | 140 mm skalle. Cirka 140 g för huvud och hals med servon. Högst 60 × 50 mm halsbas. |
| Hals | Anpassad för servon i SG90-storlek. 160–170 mm till övre nackleden, tolkat längs halsen. Arbetsmått 165 mm och 29° framåt. |
| Huvudrörelse | 17,5° nickning i chassits koordinater i M51. Käköppning och sidvridning är kontrollfall. Verkliga infästningar och rörelsegränser saknas. |
| Vingar | Cirka 294 mm hopfällda från infästningen. Svart PETG med upphöjda skaft på tyg. Cirka 39,5 g per vinge. Litet lyft upp till 5,2°. |
| Hjul och vila | Ø100 mm, spårvidd 180 mm. I rörelsemodellen rullar hjulen 32 mm framåt. Kroppen lutar 15° bakåt i vila och skon tar mark. |
| Massa | Cirka 2,416 kg med beräknade reserver. Vilolast på skon cirka 1 N på plant underlag. |

## Drivning och elektronik

Målet är aktiv balans, körning, sväng, hukning, resning och sidokompensation. ESP32-S3, IMU, hjulgivare, PCA9685 och två MG996R för benen är utgångspunkten. Två 25D HP med givare och separata DRV8874 ingår som måttmodeller. Både 34:1 och 47:1 har analyserats. **Stäm av motorvalet med ägaren innan det låses.** Mätvärden, faktisk ström, glapp och värme saknas. PCA9685 styr servosignaler. Hjulmotorerna kräver egna motordrivare.

3S1P med 18650 används som utrymmesreferens. 4S har diskuterats och skulle kräva ny kontroll av matning, skydd och passning. Reservvolymer för kablage och kontakter är uppskattningar. Kontrollera verkliga kortrevisioner, lödpunkter, dragavlastning, åtkomst, kylning och kraftförsörjning innan konstruktionen låses. Inga köp, ingen färdig styrprogramvara och ingen fysisk funktionsprovning ingår.

## Fortsatt konstruktionsarbete

1. Fastställ verklig hålbild och armgeometri för halsen. Kontrollera rörelsefriheten även med strupfjädrar och tyg på plats.
2. Jämför drivningarna med avseende på moment, utväxling, återkoppling, ström, värme och montering.
3. Kontrollera att ben, kabelbågar, vingar och stjärtfäste går fria vid hela rörelsen. Utred hållning eller broms vid vila. Den animerade kontakten mot golvet visar geometrin.
