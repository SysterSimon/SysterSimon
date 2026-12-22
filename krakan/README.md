# Kråkan M51

Kråkan är en tvåhjulig korprobot med separata ben, rörligt huvud och hopfällda vingar. **M51 är den senaste digitala konstruktionen.** Den senaste helbilden visar hur fågeln nickar, sänker kroppen till stjärtstödet och reser sig igen. Modellens rörelser är beräknade. Fysisk balans, hållfasthet och strömlös parkering återstår att verifiera.

[Se filmen](Krakan-M51/Helbild/Krakan-M51.mp4) · [Öppna helbilden](Krakan-M51/Helbild/Krakan-M51.png) · [Läs projektstatus](STATUS.md) · [Källor och rättigheter](KALLOR.md)

![Kråkan M51 med hopfällda vingar och framåtlutad hals](Krakan-M51/Helbild/Krakan-M51.png)

## Hitta rätt version

| Vill du … | Öppna | Användning |
|---|---|---|
| Redigera den senaste animationen | [Krakan-Helbild.blend](Krakan-M51/Helbild/Krakan-Helbild.blend) | 240 bildrutor vid 24 b/s, 10 sekunder. Filmen är exporterad vid 16 b/s. |
| Se konstruktionssekvensen | [Krakan-M51.blend](Krakan-M51/Krakan-M51.blend) | 169 bildrutor. Neutral vid 1, vila vid 85 och återgång vid 169. |
| Granska halsen | [Nackstudie M51](Krakan-M51/Las-mig.md) · [Snitt](Krakan-M51/Nacke-M51.blend) · [Film](Krakan-M51/Nick-M51.mp4) | [Neutralläge](Krakan-M51/Nacke-Neutral-M51.step) och [nickning](Krakan-M51/Nacke-Nick-M51.step) har vardera 36 solider. Stag och horn är antaganden. |
| Öppna hela mekaniken | [Referensläge](Krakan-M50/Mekanik-M50.step) · [Viloläge](Krakan-M50/Vilolage-M50.step) | M50 gäller fortsatt, 421 solider per montage i den dokumenterade kontrollen. Referensläget har 40° höftvinkel. Fjäderdräkt och skalle finns i Blender. |
| Hitta komponenter och kablage | [Översikt](Krakan-M30/Krakan.pdf) · [Komponentlista](Krakan-M32/Komponenter.csv) · [Kabelstöd](Krakan-M43/Kabelfaste.pdf) · [Massor M51](Krakan-M51/Data/Massor.csv) | Läs äldre listor ihop med ändringarna nedan. Masslistan innehåller även reserver och beräknade värden. |

## Inför tillverkning

Senaste ändring per del gäller. Använd en fil per del och sida när en modell finns i flera format. Mät mallarnas kontrollstreck vid 100 % utskrift. Måtten är i mm i STEP, STL och 3MF. Blender använder meter.

| Del | Underlag | Viktigt vid val av fil |
|---|---|---|
| Krage | [41B i 3MF](Krakan-M51/41B-Krage.3mf) · [STL](Krakan-M51/Delar/41B-Krage.stl) | Ersätter 41. Äldre geometri i Data finns för jämförelser. |
| Nackfäste | [Montering](Krakan-M49/Las-mig.md) · [3MF](Krakan-M49/Nackfaste-M49.3mf) · [Inpassning](Krakan-M49/Inpassning-M49.step) | 49A, 49B och 49C ersätter kil 12. Se även [utrymmet](Krakan-M48/Las-mig.md). |
| Bärplatta och stjärtstöd | [Montering M50](Krakan-M50/Las-mig.md) · [Delar](Krakan-M50/Delar/) · [Lokalt montage](Krakan-M50/Stjartfaste-M50.step) | E-10, sadel 60B, rör 58 och sko 59B. [M47](Krakan-M47/Stjartstod-M47.pdf) beskriver tidigare lastfall och skovarianter. |
| Vingar | [Guide A3](Krakan-M46/Vingguide-A3.pdf) · [Guide A4](Krakan-M46/Vingguide-A4.pdf) · [3MF](Krakan-M46/3MF/) · [STL](Krakan-M46/STL/) | Följ [M46](Krakan-M46/Las-mig.md). Åtta delar per sida, A–H, med separat provbit. [Rörstomme](Krakan-M35/Rorstomme-A3.pdf). |
| Hjul, kablar och nav | [M43](Krakan-M43/Las-mig.md) · [M40](Krakan-M40/Hjul.pdf) · [M32](Krakan-M32/Nav-M32.pdf) | M43 ersätter motorhattarna från M40. M40 uppdaterar delar av M32. Välj rätt utförande för färdigt hjul eller råämne. |
| Höft, servo och ben | [Axlar](Krakan-M31/Axel-M31.pdf) · [Vilostopp](Krakan-M37/Vilostopp.pdf) · [Koppling](Krakan-M38/Koppling.pdf) · [Hasled](Krakan-M39/Hasled.pdf) · [Stag](Krakan-M39/Stag-mm.dxf) | Två oberoende höftaxlar. Främre stag i klar polykarbonat. |
| Beräkningar | [Resning](Krakan-M36/Resning.pdf) · [Balans](Krakan-M41/Balans.pdf) · [Tvärfall](Krakan-M42/Tvarfall.pdf) · [Senaste lastfall](Krakan-M51/Data/) | Tidigare fall visar metod och antaganden. Använd M51 vid jämförelse av aktuell massa och halsrörelse. |

## GitHub-version och kontroll

De publicerade helmodellerna innehåller den aktiva scenen. Äldre dolda referensskal och övergivna provscener har tagits bort i en kopia. Samtliga 16 Blenderfiler öppnades i Blender 4.3.2 utan externa Blenderbibliotek. För helbildsanimationen gav den rensade filen samma kontrollvärden som originalet i samtliga 240 bildrutor. [Kontrollserien](Krakan-M51/Helbild/Kallor/checkpose.csv) omfattar huvudets och kroppens vinklar, staglängd, stjärtsko, fjädrar och däck.

## Arkivets omfattning

Mapparna M30–M51 bevarar tekniska beskrivningar, beräkningsdata, komponenter, monteringsbilder, delmodeller och CAD-skript. M30–M45 innehåller även äldre alternativ. Använd tabellen för att avgöra vilken revision som gäller. De ursprungliga beskrivningarna kan hänvisa till äldre helmodeller och dubletter som utelämnats. Hela samlingen är inte en enda utskriftskö. Gängor, köpedelar och infästningar behöver konstruktionskontroll före tillverkning.

[Källor och arbetsgång](KALLOR.md) beskriver Blender, måttmodell och rättigheter. [Filförteckningen](FILER.csv) har sökväg, byte och SHA-256 för varje underlagsfil. [Kontrollsummor](SHA256SUMS) kan verifieras i arkivets rot med `sha256sum -c SHA256SUMS`.
