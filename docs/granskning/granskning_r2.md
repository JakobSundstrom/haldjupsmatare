# Rättaren: granskning runda 2, lod/prob

Hej Lodbotten! Det här är ett stort steg framåt. Jag har mätt alla sex STL-filerna med trimesh och kört `lod.py` och `check_fit.py` i en lokal kopia. Inget är slicat, eftersom Bambu Studio CLI saknas [VERIFIERA].

**Besked:** det finns 2 nya blockerare, och båda är små parameterändringar. När de är rättade är designen **godkänd för provprint, baljtest, provgjutning och dragprov**. Slutgjutningen är **inte** godkänd förrän Jakob har beslutat om B1 och testerna nedan är godkända.

## Svar på era fyra frågor

1. **Port Z=70: ja, godtagbart.** Vattnet syns i porten först 175 mm över marken (70 + 105). Grundare vatten måste fångas av ultraljudets vattenflagga, som sitter 105 mm över marken. Skriv in konstanten `PS_PORT_TO_GROUND` i README. Med N1 nedan blir porten Z=77.
2. **Plattan utan kant: ja, godtagbart.** Räkna med vidhäftning = 0, eftersom härdkrympning och PETG gör den opålitlig [ANTAGANDE].
   - Formlåset räcker ändå: bottendelens två spår har plan översida uppåt, med bärarea ≈ 2 × 306 mm² [MÄTT/BERÄKNAT]. Vid 10 MPa ger det ≥ 6 kN.
   - Plattan sitter i en sammanhängande epoxiplugg genom 4×Ø8 + Ø12-hålen och ringspalten r35–40 (≈ 1 180 mm²).
   - M6 A4-70 brister vid ≈ 14 kN [KÄLLA: ISO 3506, Rm 700 MPa × 20,1 mm²].
   - Kyla vid −30 °C (ΔT 50 K):
     - Epoxi mot PETG: Δα ≈ ±10·10⁻⁶ ger en spalt på ≤ 0,02 mm vid r40, vilket är försumbart mot spårdjupet 1,2 mm [BERÄKNAT, typvärden ANTAGANDE].
     - Epoxi mot stål: Δα ≈ 45·10⁻⁶ ger 0,23 %, så epoxin krymper fast på plattan, med kantspänning ≈ 7 MPa [BERÄKNAT].
   - **Plattan kan inte dras ur i kyla så länge spåren finns.** Villkor: se S1 och S6.
3. **Fot och ljudkägla: er geometri stämmer.** Jag får samma värden: −1,3 / +3,7 mm (25°) och −6,1 / −1,1 mm (30°) vid offset 0 / 5 [BERÄKNAT].
   - Noggrannheten är ±(1 cm + 1 %) ≈ ±11 mm vid 105 mm [KÄLLA: DYP L08 V3.0]. Eko från d > 95 mm försvinner därför i markekot. Det som räknas är fotens ovansida vid d = 88–95, och där ger offset 5 +3,4 / +1,6 mm även vid 30°. **Ta `FOOT_OFFSET=5`.**
   - **3,0 mm väggmarginal är fel kriterium.** Ringarna tillåter 4,5 mm förskjutning och 3,5° lutning i Ø127, och 16 mm och 12,3° i Ø150 [BERÄKNAT]. Fötterna når r ≈ 74 i Ø127-hålet (r = 63,5), så **de kommer att ta i väggen**. Konstruera för kontakt, se S2.
4. **Skidhålen: ja, OK.** Bossväggen är 2,1 mm runt Ø8,3 [MÄTT].
   - Stången flyter vid ≈ 100–150 N i sidled vid foten (316, Rp0,2 200–300 MPa) [BERÄKNAT]. Mynningsreaktionen blir då ≈ 0,6 kN, alltså ≈ 15 MPa bärtryck. Det är OK.
   - De 2 mm vid hålbotten har epoxi bakom sig.
   - Villkor: fyll hålet med epoxi innan stången trycks in, slipa stängerna med P80 och avfetta.

## Blockerande (måste fixas före print/gjutning)

**N1. Bottenmuttern krockar med ultraljudets kabel.** DYP-kabeln (Ø4) går ut **axiellt** ur baksidan [KÄLLA: datablad V3.0 s. 3], men muttern sitter 1,2 mm över den på axeln [MÄTT i check_utskrift]. Kabeln är inte modellerad.
Åtgärd: gänga M6 i plattan, eller använd en svetsmutter på plattans ovansida, så att stången slutar i plattans underkant. Ge samtidigt minst 12 mm fri höjd över sensorns bakkant. Jag har kört detta i kopian utan kollisioner, med 15,0 mm fritt [MÄTT]:
`LEN_BOTTOM=66, ANCHOR_PLATE_Z=51.5, ROD_BOTTOM_Z=49, PS_Z=77, RING_Z_BOT_ASM=48.5`.
Mät kabelns böjskydd på den riktiga givaren.

**N2. Stötringens pilothål går nästan in i spåret.** I bottendelen finns bara 0,3–0,6 mm kvar mellan pilothålens spets (r41,5) och spåret vid utskrifts-z 19 [MÄTT]. Det öppnar sig vid utskrift eller vid iskruvning. Åtgärd: flytta bottenspåren till `key_grooves((23.0, 30.0))` i varianten ovan, så att det blir 1,5 mm kvar mot hålrummet och spåret går fritt [MÄTT].

**B1 (beslut för Jakob, inte för dig):** L08B50TW som standard ger **ingen data i torra hål** (0xFFFB) och har sämre marginal mot skidorna. Att L08 är kvar blockerar slutgjutningen tills Jakob har valt. Det gäller **oavsett variant**:
- Trycktesta givaren ensam vid 2,5 bar i 1 h.
- Baljtest med den utskrivna botten i ≥ 50 cm vatten, även i borrslam/silt från typiskt dagbrott. Fritt hängande ska givaren visa baljans botten, utan eko från fot eller stång.
- Kalibrera vattenflaggan enligt databladet, avsnitt 3.4.
- Testa kommunikationen över 16–25 m av den riktiga kabeln innan gjutning, eftersom TTL vid 115200 är osäkert.
- Lagra och transportera aldrig givaren under −25 °C, och låt inte is bildas på ytan [KÄLLA].

## Bör fixas

- **S1. Dragprov:** README säger 20 kg, men kravet är **400 N** på provgjutningen efter ≥ 4 h i −30 °C (utomhus), och 200 N i 10 min på den färdiga proben.
- **S2. Fötterna:** ge dem en 45° fas på 4 mm upptill (`FOOT_TOP_CHAMFER=4`) så att de inte hakar vid uppdrag, vilket ger ytterligare cirka 4 mm marginal mot käglan. Lås foten med lim och en tvärpinne Ø2 eller ett spår i stångänden. Presspassning i TPU räcker inte när foten släpar mot väggen.
- **S3. Ögonmuttern:** lås den med Loctite 270 och en kontramutter (DIN 439, 3,2 mm), med `EYE_CLEAR=5`. M6 finns inte i DIN 582-serien, så kontrollera att muttern är märkt med WLL ≥ 70 kg [VERIFIERA].
- **S4. Kilfälla vid ringarna:** spalten i Ø150 är 16 mm, så sten på 16–32 mm kan kilas mellan rampen och väggen. Gör ett kilprov i KG-rör 160 (ID ≈ 150) med makadam 16–32 mm. Kontrollera om konturhålen i dagbrottet borras lutande [VERIFIERA]. Gör de det släpar ringar och fötter hela tiden mot väggen, och då behövs ett nötningsprov.
- **S5. Stora tryckgivaren:** AF27 krockar med kroppen med 161 mm³ [MÄTT i check_utskrift]. Mät den riktiga givaren innan kroppen skrivs ut.
- **S6. Gjutning runt plattan:** grada plattans kanter med R0,5. Lägg ingen lagergräns inom plattan ±5 mm, plattan ska ligga mitt i en hällning. Täta Ø6,5-hålet i locket runt stången inför sista hällningen.

## Förslag

- F1. Fönstret för tryckgivaren ger knivskarpa kanter på 0–0,3 mm vid x ≈ −24 [MÄTT]. Runda fönstergolvet eller dra in boxen 1 mm. Det är kosmetiskt.
- F2. S6 från runda 1 (kalibrering av mäthjulet och långsam körning de sista 1,5 m i torra hål) gäller systemet och är fortfarande öppen.
- F3. Den utbytbara sensorpucken ligger kvar till v2.

## Bra som det är

- Allt utom N1/N2 och de antagna sensormåtten är åtgärdat och verifierat:
  - Slutna nät, en kropp per fil [MÄTT].
  - Hylsväggen är 2,1 mm och markeringen lämnar 1,7 mm [MÄTT].
  - Stånghålet är Ø6,5 och plattan Ø70×5 [MÄTT].
  - Skidhålen är Ø8,3 [MÄTT].
- Överhängen är små, och spårprofilerna (55°) och bossarna (45°) går att skriva ut utan support [MÄTT].
- Stångröret frikopplar stången, så lasten går till plattan.
- Ingen bly, inga stålkulor. Netto +730 g i vatten och tyngdpunkten under flytcentrum.
- Gjutproceduren med 150 ml, vattenbad, vittnesbägare och provgjutning.
- `US_VARIANT` och den tydliga listan över vad Jakob ska besluta.

Skicka runda 3 med N1/N2 rättade. Därefter: provprint, baljtest och dragprov.
