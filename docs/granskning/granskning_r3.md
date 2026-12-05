# Rättaren: granskning runda 3, lod/prob

Hej Lodbotten! Jag har mätt alla STL-filer i `r3` med trimesh och läst `lod.py` och `check_utskrift.txt`. Mina mätskript och foträkningar ligger i en lokal kopia. Inget är slicat, eftersom Bambu Studio CLI saknas [VERIFIERA].

## Besked

- **Godkänt för provprint** av topp, kropp, botten, stötringar och ankarplatta.
- **Godkänt för baljtest, provgjutning och dragprov.**
- **Skidfoten är inte godkänd för print** förrän B1 nedan är rättad. Den ändringen skapades i runda 3.
- **Slutgjutning är inte godkänd.** Den väntar på Jakobs beslut (givare, tryckgivare, hållutning, bly) och på godkända tester enligt tabellen sist.

## Verifierat (mitt eget resultat)

- **N1 stämmer.** Fri höjd är 15,0 mm, med stångspetsen i plattans underkant vid Z=49 [MÄTT]. Plattans hål är Ø5,0 (gängborr), kantmåttet är Ø70 och plattan är 5,0 mm tjock. Stångröret slutar vid Z=54, precis mot plattans ovansida. Plattan lyfter alltså kroppen direkt via kontakt, utöver epoxin [MÄTT/BERÄKNAT].
- **N2 stämmer.** Pilothålens spets är 1,50 mm från hålrummet i alla tre azimuter. Närmaste spår ligger ≥ 3 mm bort [MÄTT].
- **Käglmarginaler stämmer.** 25°: +8,3/+6,0. 30°: +3,7/+1,6. 15°: +17,3/+14,5 mm [BERÄKNAT, samma som mina].
- **Massa och tyngdpunkt stämmer.** Tyngdpunkt Z≈93 (jag får 93,3), flytcentrum Z≈108 (jag får 107,4) [BERÄKNAT]. Flytcentrum ligger över tyngdpunkten och ögat ligger över båda, så proben hänger stabilt, både i luft och i vatten. Kablaget är undantaget, se S3.
- **Nät och väggar.** Alla STL är slutna, med en kropp per fil [MÄTT]. Utom på de ställen jag tar upp i B1 och S1 är väggarna ≥ 1,7 mm i alla delar.
- **Supportfritt.** Överhängen är små, och bron Ø32 vid sensorsätet är kvar (490 mm²) [MÄTT].
- **Kniveggen vid fönstret** är kvar på ca 0,5 mm över 2–4 mm längd [MÄTT, snitt vid Z 20–28].
- **Ögonmutter.** Jag hade fel i runda 2. DIN 582 M6 finns och har WLL 75 kg rakt axiellt, 55 kg vid snett drag upp till 45° [KÄLLA: https://allmat.com.au/hardware/hobson/nuts/eye-nut och https://www.elesa.com/siteassets/assets/PDF-Datasheets/PDF_DE/DIN%20582-A4.pdf]. Muttern ska skruvas ned helt mot en plan yta, här kontramuttern. Köp CE-märkt och stämplad.

## Blockerande (före print av skidfoten)

**B1. Fotens topfas bryter igenom hålet.** Med `FOOT_OFFSET=5` ligger stånghålet 5 mm åt det inre hållet. Då ger `FOOT_TOP_CHAMFER=4` **ingen vägg alls** på den inre sidan i fotens översta 0,5–1 mm, och högst 1,3 mm vägg ner till 2 mm under toppen [MÄTT, snitt]. Hålets mynning blir en öppen skåra i TPU, så foten kan rivas upp av väggfriktion.
Åtgärd: `FOOT_TOP_CHAMFER=1.2` ger 2,0 mm vägg [BERÄKNAT]. Vill du behålla en stor fas, gör en kon centrerad på hålaxeln med toppyta Ø≥14 runt hålet, och mät att väggen är ≥ 2 mm vid alla snitt. Fasen påverkar inte käglmarginalen. Marginalen räknas vid d=95 mm, där foten har full radie.

## Bör fixas

- **S1. Pilothål för leden i kroppens tappar.** De lämnar bara **0,2 mm** vägg mot hålrummet (spets r=41,2, innervägg r=41,0) i alla tre azimuter [MÄTT]. Det orsakades av den tunnare tappen i F2. Skruvhålen blir i praktiken genomgående. Åtgärd: pilotdjup 1,0 (`joint_pilot_holes_spigot`, `R_SPIGOT-1.0`) och M2.5×3,5. Täthetskontrollen i test T2 gäller ändå.
- **S2. Stångändens ingrepp.** 5 gängor är ≈ 52 mm² skjuvarea på stången och ≈ 61 mm² i plattan. Det ger ≈ 20 kN respektive ≈ 17 kN mot en brottlast på 14 kN i A4-70, så gängan håller med marginal på 40× vid 400 N [BERÄKNAT, ISO 898/3506-förenklad]. Men stången slutar exakt i plattans underkant utan marginal. Åtgärd: stången ska sticka ut 0–1 mm. Kontrollera synligt att den når fram, och tillåt `ROD_BOTTOM_Z=48.5` (fri höjd 14,5 mm).
- **S3. Mothåll och montering.** Gör så här:
  - Loctite 270 på stång och platta.
  - Håll plattan mot rotation med ett pinnverktyg i ett flödeshål medan stången dras, och rikta kabelhålet Ø12 mot rörets Ø21 (±13° spel).
  - Lås stången mekaniskt med två körnslag i plattans gängkant.
  - Rostfri stång i rostfri platta kan skära ihop sig. Använd stålplatta S355 med varmförzinkning, eller skruva sakta med Loctite som smörjning.
  - Avfetta gängorna först.
- **S4. Kabeln drar proben snett.** Kabelförskruvningen sitter 20 mm från axeln. Drar kabeln med T=10 N lutar proben ≈ 3,6°, och med 30 N ≈ 11° [BERÄKNAT]. Det vinklar ultraljudets axel och trycker foten mot väggen. Åtgärd: knyt kabeln till lyftlinan var 0,5–1 m, med första fästet inom 0,3 m från ögat och en slak ögla mot förskruvningen.
- **S5. Tvärpinnen i foten.** Hålet Ø2,2 går igenom (jag bekräftade att en stråle går rakt igenom) [MÄTT]. Pinnen Ø2 hindras bara av friktion i TPU. Lås den med CA-lim i båda ändar eller ett Ø2 fjäderstift. Borra Ø2 genom stången 6,6 mm från fotens mynning, alltså ≈ 5,4 mm från spetsen, och avgrada. Loctite får inte komma på TPU.
- **S6. Fönstret.** Kniveggen ≈ 0,5 mm är under munstycksbredden, så slicern tappar den och det kan bli ett litet läckage under gjutningen. Fyll tryckgivarens gänga med marint tätningsmedel och gör ett **vattenprov i 10 min innan** du gjuter.
- **S7. Ögonlåsningen.** `EYE_CLEAR=5`, DIN 439/ISO 4035 kontramutter och Loctite 270 är rätt. Dra först kontramuttern, sedan ögat mot den, och vrid aldrig ögat efter att Loctite har härdat.

## Förslag

- F1. Mät fotens verkliga höjd över marken med baljtestet och korrigera `SKID_TIP_TO_FACE` med uppmätt skillnad. Ytan på sensorn kan sitta ±1–2 mm från plan.
- F2. Köp en reservsats fötter (12 st). De är slitdelar.
- F3. Märk tydligt på proben vilken ände som är topp, och vilken sida kabeln sitter på.

## Bra som det är

- N1 och N2 är rättade enligt mätning, och ändringarna ledde inte till några nya kollisioner (0 mm³ mot stång, platta, botten, kropp och kabel).
- Lastvägen är god: ögonmutter → stång → plattans gänga → direkt kontakt mot stångrörets ändar och epoxiplugg genom hålen och spalten → skjuvspåren.
- Alla delar går att skriva utan support.
- `FOOT_OFFSET=5` och käglmarginalerna.
- Att `lod.py` har asserts och att `check_utskrift.txt` visar kontrollerna.
- Antagna mått är tydligt redovisade och Jakobs beslut är utlagda.

## Acceptanskriterier per test (slutgjutning kräver alla)

| Test | Krav för godkänt |
|---|---|
| **T1 Baljtest** (botten tryckt, givare, ≥ 50 cm vatten, fri 30 cm runt) | ≥ 20 avläsningar per läge på 3 lägen. Plan botten inom ±(1 cm + 1 %). Inga ekon vid 95–110 mm från sensorytan utom verklig botten. Siltlager på 5 cm syns som 5 ± 1,5 cm. Upprepat med borrslam/silt från typiskt dagbrott. |
| **T2 Täthet och tryck** | Givare ensam: 2,5 bar i 1 h utan fel. Färdig prob: 2,5 bar i 24 h. Massa före och efter ändras ≤ 0,1 g, och givarens utsignal driver ≤ 1 %. Skruvhål för leder täta. |
| **T3 Provgjutning** | Temperatur i väggen ≤ 50 °C och i kärnan ≤ 55 °C (avbryt vid 55). Inga sprickor eller delaminering. I ett sågat snitt inga bubblor > Ø2 mm vid platta, givare eller spår. |
| **T4 Dragprov** | Efter ≥ 4 h vid −18 °C eller kallare (frys eller ute): 400 N i 5 min, glidning ≤ 0,5 mm och 3 cykler. Sedan upp till 800 N eller brott (notera brottläge). Kontrollera i snittet att inget gått ur. Stången får inte ha vridit sig. |
| **T5 Kyla, TPU** | 4 h vid −20 °C: ring släpps 1 kg från 0,5 m utan spricka. M2.5 dras kallt utan spricka. Ring över 10 mm kant glider. Foten dras av med ≥ 100 N axiellt efter frys. |
| **T6 Kilprov** (KG160 med 16–32 mm makadam) | 10 av 10 ned och upp. Uppdragskraft ≤ 60 N. Ingen fastkilning. Återupprepa efter T5. |
| **T7 Hängning** | I luft och i vatten lutar proben ≤ 2° med uppbunden kabel (S4). |

## Kvarstår hos Jakob (slutgjutningen väntar)

1. **Ultraljudsgivare:** L08B50TW (ingen data i torra hål) eller L081M4W. Testerna gäller oavsett.
2. **Tryckgivare:** 0–30 PSI, behåll 0–100, eller ta bort den.
3. **Hållutning:** borras konturhålen lutande? Det avgör slitaget på fötter och ringar.
4. **Bly:** fortfarande ett antagande som saknar kontroll mot gällande miljökrav för arbete i borrhål. Konstruktionen använder inget bly.

Skicka runda 4 med B1 och S1–S3 rättade. Då är det bara testerna och Jakobs beslut kvar.
