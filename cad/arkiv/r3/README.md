# Håldjupsmätare – lod/prob (CAD) – **runda 3**

Parametrisk 3D-modell (CadQuery) av proben i vinschen: en stående, tät, helgjuten prob som sänks i konturhål (Ø~150 mm, även Ø127 mm, ~15–16 m djupa) i dagbrott. Hålen kan vara torra eller vattenfyllda och ha grus/sediment i botten.

**Status: tredje konstruktionsutkastet.** Runda 2 ligger orörd i `../r2/` (runda 1 i `../v1/`, inkl. fjäderbenen). Rättaren har godkänt runda 2 för **provprint, baljtest, provgjutning och dragprov**, under förutsättning att blockerarna N1 och N2 rättas – det är gjort här. **Slutgjutningen är inte godkänd** förrän Jakob har beslutat om B1 (L081M4W) och testerna i avsnitt 11 är godkända.

Alla mått i mm. Z = 0 är ultraljudssensorns yta, Z uppåt. Azimut 0° = +X, 90° = +Y.

## 1. Syfte (kort)
Verktyg som automatiskt mäter djup, vattennivå och sediment i hundratals borrhål utan att någon sänker ett måttband. Proben hänger i en vinsch med mäthjul. Proben bär bara givare, ingen elektronik:
- **Bottenstöt:** tre stålskidor tar stöten mot botten (slak lina syns på motorström/mäthjul). Fungerar i vatten, torrt och i grus.
- **Tryckgivare** (0–100 PSI, öppen fråga S1): vattennivån.
- **Ultraljud** (DYP-L08B50TW, tittar rakt ned): avstånd till sedimentytan i vatten och kontroll av bottenstöten.
Hela insidan gjuts med epoxi (utskrifter är inte täta vid ~1,5 bar).

## 2. Ändringar i runda 3
| Punkt | Ändring |
|---|---|
| **N1** (blockerare) | DYP-kabeln går ut **axiellt** ur baksidan och krockade med bottenmuttern. Plattan är nu **M6-gängad** (gängborr Ø5,0); stången slutar i plattans underkant. Inga muttrar under plattan. Fri höjd över sensorns bakkant: **15,0 mm** (krav ≥ 12 mm). Rättarens värden: `LEN_BOTTOM=66`, `ANCHOR_PLATE_Z=51.5`, `ROD_BOTTOM_Z=49`, `PS_Z=77`, `RING_Z_BOT_ASM=48.5`. Kabel Ø4 + antaget böjskyddskuvert Ø8×8 ingår i kollisionskontrollen (0 mm³ mot stång, platta, botten och kropp). **Mät det riktiga böjskyddet.** |
| **N2** (blockerare) | Bottendelens skjuvspår flyttade till `key_grooves((23.0, 30.0))`. Pilothålens spets (r=41,5 vid utskrifts-z 17,5) har nu **1,50 mm** till hålrummet (krav ≥ 1,5 mm). |
| **Fot** | `FOOT_OFFSET=5` är standard. `FOOT_TOP_CHAMFER=4` (45° upptill, hakar inte vid uppdrag). Tvärpinnehål Ø2,2 för Ø2-pinne som låser foten mot stången (presspassning räcker inte när foten släpar mot väggen). Foten är en utbytbar slityta: i Ø127 tar den i väggen vid ringens tillåtna förskjutning/lutning. |
| **Öga** | `EYE_CLEAR=5` och kontramutter DIN 439 / ISO 4035 (3,2 mm). Loctite 270. Kontrollera att ögonmuttern är märkt **WLL ≥ 70 kg** (M6 finns inte i DIN 582-serien). |
| **Platta** | Kanter graderade R0,5. M6-gänga i stället för genomgående Ø6,5. |
| **Fönster** | Tryckgivarens fönster indraget 1 mm på den tunna (−X) sidan, kanter filade 1,5 mm (knivsegg 0–0,3 mm → ca 0,6 mm kvar, kosmetiskt). |
| **Konstanter** | `PS_PORT_TO_GROUND` = 182 mm (77 + 105) tillagd. |

Ändringar från runda 2 mot v1 (skidor, stång, stötringar, gjutregler, F2, m.m.) ligger kvar, se `r2/README.md`.

Inte ändrat (Jakob avgör, se avsnitt 13): köp av L081M4W, 0–30 PSI-givaren (S1), att ta bort tryckgivaren (F4).

## 3. Delar och utskrift
STL-filerna ligger i utskriftsorientering (z = 0 är byggplattan). Allt ryms i Bambu P2S (256 mm), 0,4 mm munstycke, **utan support**.

| Fil | Antal | Material | Orientering | Mått | Inställningar |
|---|---|---|---|---|---|
| `lod_topp.stl` | 1 | PETG | Nosen/platta toppen ned (filen redan vänd) | 90×90×50 | 5 väggar, 15–20 % gyroid |
| `lod_kropp.stl` | 1 | PETG | Stående, nedre tappen mot plattan | 90×90×128 | 5 väggar, 15 % gyroid, brim 5 mm |
| `lod_botten.stl` | 1 | PETG | Hylsans kant mot plattan, sensorytan/bossarna uppåt | 91×90×66 | 5 väggar, 20 % infill |
| `lod_skidfot.stl` | **3** | TPU | Plan botten mot plattan, hålet uppåt | 24×24×17 | 100 % infill. Standard är offset 5 + toppfas 4 + tvärpinne |
| `lod_stotring.stl` | **2** | TPU | Axeln lodrät | 118×118×36 | 3 perimetrar + 20 % infill |
| `lod_ankarplatta.dxf/.stl` | 1 | stål (3D-skrivs ej) | – | Ø70×5 | DXF: ytter Ø70, M6-gängborr Ø5,0 (gänga efter skärning), 4×Ø8, Ø12 kabelhål. Grada kanterna R0,5 |
| `varianter/lod_skidfot_offset0.stl`, `…_forskjuten4.stl` | | TPU | | | Jämförelse (offset 0 och 4) |

Överhäng (`check_utskrift.txt`): topp 33 mm², kropp 160 mm² (fönster/hål), botten 582 mm² varav 490 mm² är bron Ø32 runt ultraljudets mutter, **fot 25 mm²** (kort bro över det horisontella Ø2,2-pinhålet vid z≈11 – går utan stöd), stötring 156 mm² (45°-ramp). Nätkontroll: alla STL slutna/vattentäta, en kropp vardera, alla < 256 mm (`check_stl.py`).

**Mät den riktiga tryckgivaren innan kroppen skrivs ut** (AF27 krockar med kroppen, 161 mm³).

## 4. Konstruktion i korthet (monterat)
- **Kropp:** Ø90, **220 mm** totalt utan skidor (topp 50 + kropp **104** + botten **66**). Ledtappar 12 mm, tappvägg 1,7, limspel 0,2 radiellt, 0,5 axiellt, 3×M2.5 per led (0/110/235°).
- **Ultraljudssensor:** M19×1,5 i plattan (hål Ø20, platta 4 mm), yta i Z=0. Kabeln (Ø4) går ut axiellt ur baksidan (Z=34) och böjer mot plattans Ø12-hål vid +X.
- **Stötringar:** Ø118, 36 mm, 45°-ramper. Nedre ringen mitt Z=48,5 (Z 30,5–66,5). Spel till Ø127: 4,5 mm/sida (4,5 mm förskjutning och 3,5° lutning; i Ø150: 16 mm / 12,3°).
- **Skjuvnycklar:** i kroppen z = 55/80/105 (kropp), i bottendelen **print-z 23 och 30** (N2).
- **Kabelrör** Ø28/Ø21 vid +X, **stångrör Ø10 / Ø6,5** på axeln.

### Nyckelmått och konstanter (`lod.py`)
| Konstant | Värde | Anmärkning |
|---|---|---|
| `SKID_TIP_TO_FACE` | 100 | stångspets → sensorns yta |
| `GROUND_TO_FACE` | **105** | marken (fotens botten) → sensorns yta |
| `SKID_D` / `SKID_HOLE_D` / `SKID_EMBED` / `SKID_BAR_LEN` | 8 / 8,3 / 35 / 135 | |
| `SKID_TIP_R` / `SKID_ENTRY_R` | 44 / 40 | lutning 2,29° |
| `FOOT_OFFSET` | **5** | standard; fotens ytterkant r=60,5 |
| `FOOT_TOP_CHAMFER` / `FOOT_PIN_D` | **4** / **2,2** | 45° upptill; hål för Ø2-pinne |
| `ROD_D` / `ROD_LEN` / `ROD_TUBE_OD` | 6,5 / 200 / 10 | M6 A4; Ø6,5 är frigång i lock och stångrör |
| `PLATE_TAP_D` | **5,0** | M6-gängborr i plattan |
| `ANCHOR_PLATE_Z` | **51,5** | mittplan; plattan ligger Z 49,0–54,0 |
| `ROD_BOTTOM_Z` | **49,0** | stången slutar i plattans underkant |
| `EYE_CLEAR` / `JAM_NUT_T` | **5** / **3,2** | kontramutter DIN 439 |
| `PS_Z` (`PS_PORT_TO_FACE`) | **77** | tryckport → sensoryta |
| `PS_PORT_TO_GROUND` | **182** | tryckport → mark (77 + 105). Vatten syns i porten först 182 mm över marken; grundare vatten fångas av ultraljudets vattenflagga (105 mm över marken) |
| `LEN_BOTTOM` / `LEN_BODY` | **66** / **104** | |
| `RING_Z_BOT_ASM` | **48,5** | |
| `MARK_DEPTH`, `SPIGOT_WALL`, `GLUE_GAP` | 0,4, 1,7, 0,2 | |
| `US_VARIANT` | `L08B50TW` | eller `L081M4W` |
| `US_CABLE_D` / `US_STRAIN_D` / `US_STRAIN_LEN` | 4 / **8 (antaget)** / **8 (antaget)** | mät böjskyddet |

## 5. Skidor mot ljudkonen
Ljudkon: r(d) = 9,5 + d·tan(½vinkel). Databladet anger "25±5°" / "15±5°" utan att säga hel- eller halvvinkel; jag räknar **helvinkel**. Sensorns noggrannhet är ±(1 cm + 1 %) ≈ ±11 mm vid 105 mm, så eko från d > 95 mm försvinner i markekot. **Fotomarginalen nedan är i det eko-relevanta bandet d ≤ 95 mm** (fotens ovansida, inkl. 4 mm-fasen). CAD-skärning av 30°-konen träffar fortfarande 9 mm³ av fotens *nedre* del (under 95 mm) – det räknas inte som eko.

**R_tip = 44, fot Ø24, `FOOT_OFFSET=5`, toppfas 4 mm:**
| Tolkning | Stång (Ø8) | Fot (d ≤ 95 mm) |
|---|---|---|
| **25° hel** (L08B50TW nominell) | **+8,3 mm** | **+6,0 mm** |
| 30° hel (25+5) | +3,7 | **+1,6 mm** |
| 20° hel (25−5) | +12,9 | +10,3 |
| 25° tolkad som *halv*vinkel (50° hel) | −16,1 | −17,3 |
| **15° hel** (L081M4W nominell) | **+17,3** | **+14,5** |

Standardfoten klarar alltså 25° och även 30° i det relevanta bandet. Halvvinkelstolkningen av 25° misslyckas fortfarande – det avgörs av baljtestet.

**Väggkontakt (avsiktlig):** fotens ytterkant ligger på r=60,5. Centrerad i Ø127 är spelet 3,0 mm, men ringen tillåter 4,5 mm förskjutning och 3,5° lutning, vilket ger kontakt vid r ≈ 74. Foten är därför en slät cylindrisk slityta med 45°-fas upptill (hakar inte vid uppdrag) och nertill, låst med lim och Ø2-tvärpinne. Borrhålet i stångänden borras Ø2 efter montering (eller så filas ett spår); pinnen/sprinten sätts genom fot och stång. Fötterna är utbytbara.

**Skidmontering:** fyll Ø8,3-hålen med epoxi *innan* stängerna trycks in. Slipas med **P80** och avfettas. Ventilhål Ø2 släpper ut överskott. Material under hålets inre kant är nu ≈ 7 mm (vinkelrätt mot 45°-ytan), tack vare den längre bottendelen.

**L081M4W:** samma mekanik antas (en ritning i databladet V3.0). 15° ger större marginal. Utdata RS485/Modbus. `US_VARIANT=L081M4W .venv-cq/bin/python check_fit.py`.

## 6. Lyftväg: ögonmutter → kontramutter → stång → gängad platta → epoxi → skal
- M6 A4-gängstång (200 mm) går genom Ø6,5-hålet i locket och stångröret, och **gängas i plattan**. Stången slutar i plattans underkant (Z=49). Ingen mutter under plattan (den krockade med kabeln).
- Alternativ: svetsmutter på plattans *ovansida* – då måste stångröret kortas (det börjar vid Z=54, i plattans överkant). Jag har valt gänga i plattan (5 mm ≈ 5 gängor), vilket är renare.
- **Kontramutter DIN 439** (3,2 mm) + **ögonmutter**, med 5 mm luft över lockets topp (`EYE_CLEAR`). Lasten går inte via locket. Lås gängorna med **Loctite 270**. Kontrollera att ögonmuttern är märkt **WLL ≥ 70 kg**.
- Täta Ø6,5-hålet i locket runt stången **inför sista hällningen**.
- Plattan Ø70×5 (Z 49,0–54,0): M6-gänga, 4×Ø8 flödeshål, Ø12 kabelhål. Kanter **R0,5**.
- Lasten går via formlåset (skjuvspåren, bärarea ≈ 2 × 306 mm²) och den sammanhängande epoxipluggen genom plattans hål. Räkna vidhäftning = 0. Dragprov enligt avsnitt 11.

## 7. Montering och gjutning (B4, F3, S6)
**Förarbete:** passa ihop allt torrt. **Mät tryckgivarens sexkant/längd** och ultraljudets böjskydd innan du skriver ut kroppen resp. gjuter.

**Gjutning av stålskidorna först (separat steg):** bottendelen står med kanten på bakplåtspapper och bossarna uppåt. **Fyll varje Ø8,3-hål med epoxi först**, skuffa sedan ned den med **P80** slipade och avfettade stängerna långsamt. Överskott och luft pressas ut genom ventilhålet. Låt härda. Montera TPU-fötterna (lim + Ø2-tvärpinne).

**Resten:** sonden stående på de tre fötterna. Hela insidan gjuts efter montering av: ultraljud (ytan skyddad med tejp), stång gängad i plattan, tryckgivare med port nedåt, kabel.

Gjutregler (alla hällningar):
1. **Material:** gjutharts med **långsam härdare**. Blandningsförhållande efter tillverkaren, vägt, blandat 3 min, bägarbyte och blandning igen.
2. **Max 150 ml per hällning** (≈ 28 mm i kroppen, tvärsnitt ≈ 54 cm²). Totalt ≈ 970 ml (≈ 1,12 kg) ≈ **6–7 hällningar**. Räkna 2–3 hällningar per dygn, alltså 3 dygn.
3. **Ingen lagergräns inom plattan ±5 mm** (alltså inte i Z 44–59). Plattan ska ligga mitt i en hällning.
4. **Temperatur:** vattenbad 15–20 °C (hink med termometer; fyllhålet **ovanför** vattnet; sonden förankras så att den inte flyter). Rumstemperatur 15–20 °C.
5. **Mät temperaturen** i varje lager. Vittnesbägare (150 ml i samma bad) med termometer. Målet är kärntemperatur **under ~45 °C**; avbryt/kyl om den passerar ~55 °C (PETG mjuknar ~75 °C).
6. **Häll nästa lager först när det föregående har passerat exotermtoppen** (vittnesbägaren börjat svalna, < 30 °C) och ytan fortfarande är gummiaktig/kladdig. Är det kallt/hårt: slipa/rugga och avfetta.
7. **Provgjutning först:** extra utskriven kropp med termoelement mitt i hartset. Mät toppen och tiden. Provet används också till dragprovet.
8. Häll tunt och långsamt längs väggen vid fyllhålet. Flödeshålen i plattan släpper upp luft.
9. **Täta Ø6,5-hålet i locket runt stången inför sista hällningen.** Sista lagret fylls till överkanten av fyll-/ventilhålet.
10. **Härdning:** minst 7 dygn ≥ 18 °C innan vattenkontakt. Efterhärdning 24 h vid ~40–50 °C är bra *efter* att provgjutningen visat att kroppen tål det.

**F3 – yttre beläggning:** efter härdning: slipa kroppen lätt (P120), avfetta, pensla **en tunn (0,3–0,5 mm) epoxibeläggning** över lagerlinjer och leder. Lämna ultraljudsytan och tryckportens fönster fria. TPU-delarna ska inte beläggas.

## 8. Kabel (S5)
- Skala **30 mm** av manteln inne i probens kabelrör/gjutning och **separera ledarparen**.
- **Lim-foderkrympslang (3:1)** över varje skarv och över manteländen.
- **PUR-kabel** (skärmad, 8×0,25 mm², 20–25 m) rekommenderas.
- **Tejpa inte kabelrörets topp lufttätt** förrän epoxin nått över.
- Testa UART över 16–25 m av den *riktiga* kabeln innan gjutning (TTL vid 115200 är osäkert). För L081M4W: RS485.

## 9. Tryckgivare (S2)
- Port vid **Z = 77** (`PS_PORT_TO_FACE` = 77, `PS_PORT_TO_GROUND` = **182**), azimut ≈118° (−X/+Y), axel x=−19, y=36.
- Block, Ø13,7-hål (G1/4"), 4° lutning, fönster med två stag. Fönstret indraget 1 mm på −X-sidan, rundade kanter. Plats för AF24/Ø25/60 utan kollision. **AF27/Ø28/66 krockar med 161 mm³ – mät den riktiga givaren innan kroppen skrivs ut.**
- **Silikongel** i portkaviteten framför membranet, härdad *innan* epoxin hälls runt givarens bakdel.
- Vatten syns i porten först 182 mm över marken. Grundare vatten måste fångas av ultraljudets vattenflagga (105 mm över marken). Kalibrera flaggan enligt databladet, avsnitt 3.4.

## 10. Massa och flytkraft (`massa_utskrift.txt`)
Beräknat ur STL-nät, inga blyvikter.
| Post | Massa |
|---|---|
| PETG (topp 94 + kropp 213 + botten 122; 5 väggar, 15 % infill, ±20 %) | 429 g |
| TPU (2 stötringar à 105 + 3 fötter à 7,7) | 233 g |
| Stål (3 stänger 161 + stång 42 + platta 139 + kontramutter/öga 20) | 361 g |
| Elektronik/kabel/skruv | 176 g |
| Gjutharts (≈ 970 cm³ × 1,15) | 1 115 g |
| **Totalt (scenario A, bara gjutharts)** | **≈ 2 315 g** |

- Undanträngd vattenvolym ≈ **1 596 cm³**. **Nettovikt i vatten ≈ +720 g** (sjunker). Tyngdpunkt Z≈93, flytcentrum Z≈108.
- Lättviktsharts i kroppen → ≈ 2 050 g, +450 g netto; i kropp + topp → ≈ 1 950 g, +360 g netto. Stålkulor behövs inte.
- Vinsch/last: räkna med ≈ 2,5–3 kg i luft inkl. kabel.

## 11. Testplan
**Slutgjutningen väntar tills Jakob beslutat om B1 och testerna nedan är godkända.**

1. **Mät innan utskrift/gjutning:**
   - Tryckgivarens sexkant, kropp och längd (AF27 krockar).
   - Ultraljudets böjskydd (kuvertet Ø8×8 är antaget).
2. **Passning:** torrmontera allt, kontrollera led-skruvhål, stång/platta (gänga), kabelns väg till Ø12-hålet, tvärpinne i foten.
3. **Provgjutning** i en extra tryckt kropp (avsnitt 7): mät topptemperatur och tid per 150 ml.
4. **Dragprov (S1):**
   - På provgjutningen: **400 N** efter **≥ 4 h i −30 °C** (utomhus), håll lasten, kontrollera att stång/platta inte glider i epoxin.
   - På den färdiga proben: **200 N i 10 min**.
5. **Baljtest (B2):** skriv ut bottendelen, montera sensorn, stänger och fötter (ingen gjutning). Häng den i en **hink/tank minst 50 cm djup** och **bred** (>Ø40 cm, så att 25°-strålen inte träffar sidoväggen). Fritt hängande ska givaren visa **baljans botten, utan eko från fot eller stång**. Upprepa **även i borrslam/silt från typiskt dagbrott**. Variera avstånd (20/30/40 cm) och rotation. Visar sensorn ~105 mm ser den skidorna: ändra geometrin innan något gjuts.
6. **Kyltest (S4):** TPU-ringarna i frys (−20 °C, ≥4 h): böj/stötprov, dra åt M2.5 kalla, dra ringen över en 10 mm kant. **Förvara och transportera aldrig givaren under −25 °C**, och låt inte is bildas på ytan (datablad).
7. **Kilprov (S4):** i **KG-rör 160** (ID ≈ 150 mm) med **makadam 16–32 mm**. Spalten i Ø150 är 16 mm, så sten kan kilas mellan rampen och väggen. Kontrollera om konturhålen i dagbrottet borras lutande; gör de det släpar ringar och fötter mot väggen, och då behövs ett nötningsprov.
8. **Trycktest av givaren ensam:** **2,5 bar i 1 h**.
9. **Kalibrera vattenflaggan** enligt DYP L08-databladet, avsnitt 3.4.
10. **Kommunikation:** testa UART (L08B50TW) över **16–25 m av den riktiga kabeln** innan gjutning. För L081M4W: RS485.
11. **Skidprov:** vik/dra i varje stång (tillfälligt 20 kg), släpp proben från 30 cm på grus/betong. Kontrollera att tvärpinnen håller foten.
12. **Täthet:** 24 h under vatten, sedan 0,5 m/3 m vattenpelare; slutlig provning i ett riktigt hål (1,5 bar).

Öppet från runda 1 (system, inte CAD): kalibrering av mäthjulet och långsam körning de sista 1,5 m i torra hål.

## 12. Föreslagna inköp (INTE köpta, priser ungefärliga)
| Del | Antal | Ungefärligt pris | Källa |
|---|---|---|---|
| Gängstång M6 A4-70 (200 mm, kapas ur 1 m) | 1 | 25–70 kr | Montano.se 1 m 23,75 kr; Motonet 69 kr |
| Ögonmutter M6 märkt WLL ≥ 70 kg + kontramutter DIN 439 / ISO 4035 M6 A4 + ev. brickor | 1 set | ~80–150 kr (uppskattning) | kontrollera WLL-märkningen; M6 saknas i DIN 582 |
| Loctite 270 (grön, hög hållfasthet) | 1 | ~80–150 kr (uppskattning) | vvs-/industrifackhandel |
| Rostfri rundstång Ø8, AISI 316 / 1.4404, 1 m (kapas till 3×135) | 1 | ≈ 107 kr ex moms (134 kr inkl) | Materialexperten.se |
| Ankarplatta Ø70×5 (DXF i mappen), M6-gängad efter skärning, kanter R0,5 | 1 | ~100–300 kr (uppskattning) | lokal plåtverkstad/laserskärning |
| Sprint/pinne Ø2 (rostfri) till fötterna | 3 | några kronor | |
| Gjutharts + långsam härdare, ≈ 1,6 kg blandat | 1 set | ≈ 800–1 700 kr | Entropy CCR + CCS slow (HF Marin Sweden); alt. NM Gjutharts 785 L; alt. Epodex PRO MAX |
| Digital stick-termometer / termoelement | 1–2 | ~100–300 kr (uppskattning) | |
| Silikongel (dielektrisk) till tryckporten | 1 liten | ~300–700 kr (uppskattning) | t.ex. Sylgard 527 är långt överdimensionerad (0,9 kg-kit) |
| Lim-foderkrympslang 3:1 | 1 set | ~150–300 kr (uppskattning) | |
| PUR-kabel, skärmad 8×0,25 mm² | 20–25 m | ~30–60 kr/m (uppskattning) | |
| TPU-/PETG-filament, M2.5-skruvar | – | redan i lager | |
| *Öppet (Jakob avgör):* DYP-L081M4W RS485 + adapter | 1 + 1 | ~70–92 USD + adapter | ato.com, amazon.com |

## 13. Antagna sensormått, öppna frågor och avvikelser
**Antagna mått (verifiera!):**
| Mått | Värde i modellen | Källa / status |
|---|---|---|
| Ultraljud gänga/mutter/yta/längd | M19×1,5 / Ø28 / Ø19 / 34 mm | DYP L08-datablad V3.0, en ritning för alla fyra modellerna |
| Ultraljud kabel | Ø4 ±0,2, axiellt ur baksidan, 500±30 mm | Datablad V3.0 s. 3 |
| Böjskyddskuvert | **Ø8 × 8 mm, ANTAGET** | Ingen dimension i databladet. **Mät!** |
| Tryckgivare gänga | G1/4" Ø13,16, gänglängd 11 | Standard, gänglängd **antagen** |
| Tryckgivare sexkant/kropp/längd | **AF24 / Ø25 / 60 mm (antagna)** | Annonsen anger bara G1/4" och 74 g. **Mät innan kroppen skrivs ut.** |
| M12-förskruvningens mutter | 17 AF-ficka | **Antagen** |

**Öppna frågor (Jakob avgör, ej ändrade):**
1. **Köp av L081M4W** (15°, blindzon 5 cm, RS485). Fördel: mer marginal mot skidorna, och L08B50TW ger ingen data i torra hål (0xFFFB). Nackdel: RS485-kabel/adapter och oklar mekanik (V2 vs V3). *Att L08 är kvar blockerar slutgjutningen tills Jakob valt*, oavsett variant ska testerna i avsnitt 11 göras.
2. **0–30 PSI-givare (S1):** 0–100 PSI ger bara ~22 % av skalan vid 15 m. Port/block är samma G1/4".
3. **Ta bort tryckgivaren (F4)?** Vattennivån kan ses av ultraljudets skiljeyta.

**Avvikelser från Rättarens punkter:**
1. **Gänga i plattan, inte svetsmutter.** En svetsmutter på ovansidan skulle sitta vid Z 54–60 och krocka med stångröret som börjar vid Z=54. Gänga i 5 mm platta ger ca 5 gängor och är renare. Svetsmutter går om stångröret kortas.
2. **Böjskyddets mått är antagna** (Ø8×8). Kollisionerna är 0 med det kuvertet, men den riktiga givaren måste mätas.
3. **30°-konen skär fotens nedre del** (9 mm³, −0,6 mm om hela foten räknas). Jag instämmer med Rättaren att bara d ≤ 95 mm är eko-relevant; där är marginalen +1,6 mm. CAD-skärningen rapporteras ändå.
4. **Fönstrets knivsegg** är inte helt borta (ca 0,6 mm vid x≈−24, mot tidigare 0–0,3 mm). Kosmetiskt, som Rättaren skrev.
5. Punkterna från runda 2 som jag avvek från (port Z 45–60, diametralribba, lastväg via vidhäftning) är godtagna av Rättaren och oförändrade i sak.

## 14. Kontroller
- **Nät:** alla STL slutna, en kropp, största mått 128 mm (kropp) / 118 mm (stötring), under 256 mm.
- **N1 kabel:** 0 mm³ mot stång, platta, botten och kropp. Fri höjd 15,0 mm (≥ 12).
- **N2 pilothål:** 1,50 mm till hålrummet i alla tre azimut.
- **Sensorer:** tryck AF24/Ø25/60: 0 mot allt. Ultraljud: 0 mot botten/platta/stång. Stång i M6-gänga: 41 mm³ ingrepp (förväntat). Stålstänger: 0 mot botten, 171 mm³ mot fötter (presspassning). Stötringar: 0.
- **Leder:** alla tre azimut träffar i båda lederna (missar vid kontrollazimut 50°).
- **Massa:** avsnitt 10.
- **Bilder:** `bild_monterad.png`, `bild_sprang.png`, `bild_genomskarning*.png`, `bild_givare_narbild.png`, `bild_botten_narbild.png`, `bild_topp_narbild.png`, `bild_ljudkon.png`, `snitt_kontroll.png`.

## 15. Filer
- `lod.py` – parametrisk modell (`US_VARIANT`, `SKID_TIP_R`, `FOOT_OFFSET` som miljövariabler)
- `assembly_mesh.py`, `render_sections.py`, `render3d.py` – bilder
- `check_stl.py`, `check_fit.py`, `massa.py` – kontroller (`check_utskrift.txt`, `massa_utskrift.txt`)
- `bygg_allt.sh` – bygger allt
- `../r2/` – hela runda 2; `../v1/` – runda 1 (inkl. fjäderbenen)
- `varianter/` – fot offset 0 och 4, L081M4W-kontroller

## 16. Källor
- DYP L08-serien, datablad V3.0 (mekanisk ritning s. 3, vinkel, avsnitt 3.4 vattenflagga): https://evelta.com/content/datasheets/DYP-L08-L08B-V3.0.pdf
- ATO (modeller, 15±5°/25±5°): https://www.ato.com/underwater-ultrasonic-ranger-sensor
- Entropy CCR/CCS (HF Marin Sweden): https://hfmarinsweden.se/produkter/varumarken/entropy-resins
- NM Gjutharts 785: https://www.paintpro.se/farg/nm-gjutharts-785/
- Epodex PRO MAX: https://www.epodex.com/se/produkt/pro-max-system-hartshaerdare/
- Gängstång A4: https://montano.se/1947-gangstang-a4.html
- Rundstång Ø8 316: https://materialexperten.se/produkt/rostfri-rundstang-8-mm/
- Sylgard 527: https://www.ellsworth.com/products/by-market/consumer-products/encapsulants/silicone/dow-sylgard-527-silicone-dielectric-gel-clear-0.9-kg-kit/
