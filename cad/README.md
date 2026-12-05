# Håldjupsmätare – lod/prob (CAD) – **runda 4**

Parametrisk 3D-modell (CadQuery) av proben i vinschen: en stående, tät, helgjuten prob som sänks i konturhål (Ø~150 mm, även Ø127 mm, ~15–16 m djupa) i dagbrott. Hålen kan vara torra eller vattenfyllda och ha grus/sediment i botten.

**Status: fjärde konstruktionsutkastet.** Runda 3 ligger orörd i `arkiv/r3/` (runda 2 i `arkiv/r2/`, runda 1 i `arkiv/v1/`, inkl. fjäderbenen). Rättaren har godkänt runda 3 för **provprint av topp, kropp, botten, stötringar och ankarplatta**, och för **baljtest, provgjutning och dragprov**. Endast skidfoten var blockerad (B1); den är rättad här (45°-kon på hålaxeln, toppyta Ø14, uppmätt vägg ≥ 3,16 mm). **Slutgjutningen är inte godkänd** förrän Jakob har beslutat om de fyra öppna punkterna i avsnitt 13 och testerna T1–T7 i avsnitt 11 är godkända.

Alla mått i mm. Z = 0 är ultraljudssensorns yta, Z uppåt. Azimut 0° = +X, 90° = +Y.

## 1. Syfte (kort)
Verktyg som automatiskt mäter djup, vattennivå och sediment i hundratals borrhål utan att någon sänker ett måttband. Proben hänger i en vinsch med mäthjul. Proben bär bara givare, ingen elektronik:
- **Bottenstöt:** tre stålskidor tar stöten mot botten (slak lina syns på motorström/mäthjul). Fungerar i vatten, torrt och i grus.
- **Tryckgivare** (område öppet, se avsnitt 13): vattennivån.
- **Ultraljud** (DYP-L08B50TW tills vidare, tittar rakt ned): avstånd till sedimentytan i vatten och kontroll av bottenstöten.
Hela insidan gjuts med epoxi (utskrifter är inte täta vid ~1,5 bar).

## 2. Ändringar i runda 4
| Punkt | Ändring |
|---|---|
| **B1** (blockerare, foten) | Den jämna 4 mm-fasen skar igenom det excentriska stånghålet. Foten har nu en **45°-kon centrerad på hålaxeln** med plan toppyta **Ø14** runt hålet (inte en jämn fas 1,2 mm, se avsnitt 13). Uppmätt vägg: **3,22 mm** ⟂ hålaxeln, **3,16 mm** i z-snitt, analytisk innervägg vid toppen **3,20 mm** (krav ≥ 2,0 mm). Assert + kontroll i `check_fit.py`. Käglmarginalen räknas konservativt med full radie; konen tar material på ovansidan och *förbättrar* spelet i bandet d ≤ 95 mm. |
| **S1** | Pilothål i kroppens tappar skärs till `R_SPIGOT − 1,0` (`JOINT_PILOT_DEPTH=1,0`). Skruvar **M2.5×3,5**. Uppmätt vägg till hålrummet: **0,70–0,71 mm**. 1,5 mm är inte möjligt i den 1,7 mm tjocka tappen med 1,0 mm pilotdjup (se avsnitt 13). Täthetsprovet T2 gäller ändå. |
| **S2** | `ROD_BOTTOM_Z=48,5`: stången sticker ut **0,5 mm** under plattan. Fri höjd över sensorns bakkant: **14,5 mm** (krav ≥ 12 mm). Kabel/böjskydd: **0 mm³** mot stång, platta, botten och kropp. |
| **S3–S7, F1–F3** | Införda i montering (avsnitt 6–8) och testplan (avsnitt 11): Loctite 270, mothåll genom flödeshål, Ø12 mot Ø21, två körnslag, varning för gängskärning (S355 varmförzinkad platta eller långsam montering), kabel knuten till lyftlinan, tvärpinne med CA eller Ø2 fjäderstift, Loctite inte på TPU, tätning av tryckgivarens gänga + 10 min vattenprov före gjutning, ögonlåsningens ordning, DIN 582 M6 WLL 75 kg CE-märkt, korrigera `SKID_TIP_TO_FACE` efter baljtest, reservsats 12 fötter, märkning av topp och kabelsida. |
| **T1–T7** | Rättarens acceptanskriterier infogade i avsnitt 11, i sak ordagrant. |

Ändringar från runda 3 (N1 gängad platta, N2 spår, `FOOT_OFFSET=5`, `EYE_CLEAR=5`, m.m.) ligger kvar, se `r3/README.md`. Runda 2 mot v1: se `r2/README.md`.

## 3. Delar och utskrift
STL-filerna ligger i utskriftsorientering (z = 0 är byggplattan). Allt ryms i Bambu P2S (256 mm), 0,4 mm munstycke, **utan support**.

| Fil | Antal | Material | Orientering | Mått | Inställningar |
|---|---|---|---|---|---|
| `lod_topp.stl` | 1 | PETG | Nosen/platta toppen ned (filen redan vänd) | 90×90×50 | 5 väggar, 15–20 % gyroid |
| `lod_kropp.stl` | 1 | PETG | Stående, nedre tappen mot plattan | 90×90×128 | 5 väggar, 15 % gyroid, brim 5 mm |
| `lod_botten.stl` | 1 | PETG | Hylsans kant mot plattan, sensorytan/bossarna uppåt | 91×90×66 | 5 väggar, 20 % infill |
| `lod_skidfot.stl` | **3** (+ reserv 12, F2) | TPU | Plan botten mot plattan, hålet uppåt | 24×24×17 | 100 % infill. Standard är offset 5, 45°-kon på hålaxeln (toppyta Ø14) och tvärpinne |
| `lod_stotring.stl` | **2** | TPU | Axeln lodrät | 118×118×36 | 3 perimetrar + 20 % infill |
| `lod_ankarplatta.dxf/.stl` | 1 | stål (3D-skrivs ej) | – | Ø70×5 | DXF: ytter Ø70, M6-gängborr Ø5,0 (gänga efter skärning), 4×Ø8, Ø12 kabelhål. Grada kanterna R0,5. Föredra S355 varmförzinkad (S3), annars montera sakta med Loctite som smörjning |
| `varianter/lod_skidfot_offset0.stl`, `…_forskjuten4.stl` | | TPU | | | Jämförelse (offset 0 och 4), samma kongeometri |

Överhäng (`check_utskrift.txt`): topp 33 mm², kropp 155 mm² (fönster/hål), botten 582 mm² varav 490 mm² är bron Ø32 runt ultraljudets mutter, **fot 25 mm²** (kort bro över det horisontella Ø2,2-pinhålet vid z≈11 – går utan stöd), stötring 156 mm² (45°-ramp). Nätkontroll: alla STL slutna/vattentäta, en kropp vardera, alla < 256 mm (`check_stl.py`).

**Mät den riktiga tryckgivaren innan kroppen skrivs ut** (AF27 krockar med kroppen, 161 mm³).

## 4. Konstruktion i korthet (monterat)
- **Kropp:** Ø90, **220 mm** totalt utan skidor (topp 50 + kropp **104** + botten **66**). Ledtappar 12 mm, tappvägg 1,7, limspel 0,2 radiellt, 0,5 axiellt, 3×**M2.5×3,5** per led (0/110/235°), pilothål till `R_SPIGOT−1,0`.
- **Ultraljudssensor:** M19×1,5 i plattan (hål Ø20, platta 4 mm), yta i Z=0. Kabeln (Ø4) går ut axiellt ur baksidan (Z=34) och böjer mot plattans Ø12-hål vid +X.
- **Stötringar:** Ø118, 36 mm, 45°-ramper. Nedre ringen mitt Z=48,5 (Z 30,5–66,5). Spel till Ø127: 4,5 mm/sida (4,5 mm förskjutning och 3,5° lutning; i Ø150: 16 mm / 12,3°).
- **Skjuvnycklar:** i kroppen z = 55/80/105 (kropp), i bottendelen **print-z 23 och 30** (N2).
- **Kabelrör** Ø28/Ø21 vid +X, **stångrör Ø10 / Ø6,5** på axeln.

### Nyckelmått och konstanter (`lod.py`)
| Konstant | Värde | Anmärkning |
|---|---|---|
| `SKID_TIP_TO_FACE` | 100 | stångspets → sensorns yta; **korrigeras efter baljtestet (F1)** |
| `GROUND_TO_FACE` | **105** | marken (fotens botten) → sensorns yta |
| `SKID_D` / `SKID_HOLE_D` / `SKID_EMBED` / `SKID_BAR_LEN` | 8 / 8,3 / 35 / 135 | |
| `SKID_TIP_R` / `SKID_ENTRY_R` | 44 / 40 | lutning 2,29° |
| `FOOT_OFFSET` | **5** | standard; fotens ytterkant r=60,5 |
| `FOOT_TOP_LAND_D` / `FOOT_TOP_CHAMFER` / `FOOT_PIN_D` | **14** / **0** / **2,2** | kon på hålaxeln, ingen jämn toppfas; hål för Ø2-pinne |
| `FOOT_PIN_FROM_MOUTH` | **6,6** | längs hålaxeln från mynningen; ≈ 5,4 mm från stångspetsen |
| `FOOT_WALL_MIN` | **2,0** | krav: vägg runt stånghålet ≥ 2 mm i varje snitt |
| `ROD_D` / `ROD_LEN` / `ROD_TUBE_OD` | 6,5 / 200 / 10 | M6 A4; Ø6,5 är frigång i lock och stångrör |
| `PLATE_TAP_D` | **5,0** | M6-gängborr i plattan |
| `ANCHOR_PLATE_Z` | **51,5** | mittplan; plattan ligger Z 49,0–54,0 |
| `ROD_BOTTOM_Z` | **48,5** | stången sticker ut 0,5 mm under plattan |
| `EYE_CLEAR` / `JAM_NUT_T` | **5** / **3,2** | kontramutter DIN 439 / ISO 4035 |
| `JOINT_SCREW_L` / `JOINT_PILOT_DEPTH` | **3,5** / **1,0** | M2.5×3,5; pilotspets vid R_SPIGOT−1,0 |
| `PS_Z` (`PS_PORT_TO_FACE`) | **77** | tryckport → sensoryta |
| `PS_PORT_TO_GROUND` | **182** | tryckport → mark (77 + 105). Vatten syns i porten först 182 mm över marken; grundare vatten fångas av ultraljudets vattenflagga (105 mm över marken) |
| `LEN_BOTTOM` / `LEN_BODY` | **66** / **104** | |
| `RING_Z_BOT_ASM` | **48,5** | |
| `MARK_DEPTH`, `SPIGOT_WALL`, `GLUE_GAP` | 0,4, 1,7, 0,2 | |
| `US_VARIANT` | `L08B50TW` | eller `L081M4W` |
| `US_CABLE_D` / `US_STRAIN_D` / `US_STRAIN_LEN` | 4 / **8 (antaget)** / **8 (antaget)** | mät böjskyddet |

## 5. Skidor mot ljudkonen
Ljudkon: r(d) = 9,5 + d·tan(½vinkel). Databladet anger "25±5°" / "15±5°" utan att säga hel- eller halvvinkel; jag räknar **helvinkel**. Sensorns noggrannhet är ±(1 cm + 1 %) ≈ ±11 mm vid 105 mm, så eko från d > 95 mm försvinner i markekot. **Fotomarginalen nedan är i det eko-relevanta bandet d ≤ 95 mm**, räknat konservativt med fotens fulla radie (hålaxelns toppkon crediteras inte). CAD-skärning av 30°-konen träffar fortfarande 9 mm³ av fotens *nedre* del (under 95 mm) – det räknas inte som eko.

**R_tip = 44, fot Ø24, `FOOT_OFFSET=5`, kon på hålaxeln (toppyta Ø14):**
| Tolkning | Stång (Ø8) | Fot (d ≤ 95 mm) |
|---|---|---|
| **25° hel** (L08B50TW nominell) | **+8,3 mm** | **+6,0 mm** |
| 30° hel (25+5) | +3,7 | **+1,6 mm** |
| 20° hel (25−5) | +12,9 | +10,3 |
| 25° tolkad som *halv*vinkel (50° hel) | −16,1 | −17,3 |
| **15° hel** (L081M4W nominell) | **+17,3** | **+14,5** |

Standardfoten klarar alltså 25° och även 30° i det relevanta bandet. Halvvinkelstolkningen av 25° misslyckas fortfarande – det avgörs av baljtestet (T1).

**Väggkontakt (avsiktlig):** fotens ytterkant ligger på r=60,5. Centrerad i Ø127 är spelet 3,0 mm, men ringen tillåter 4,5 mm förskjutning och 3,5° lutning, vilket ger kontakt vid r ≈ 74. Foten är därför en slät cylindrisk slityta med stor 45°-fas på väggsidan (konen på hålaxeln; hakar inte vid uppdrag) och 45°-fas nertill, låst med CA eller Ø2-fjäderstift (inte Loctite på TPU). Borrhålet i stångänden borras Ø2 efter montering, **cirka 5,4 mm från spetsen** (6,6 mm från fotens mynning), och avgradas. Fötterna är utbytbara; skriv ut en **reservsats om 12 st** (F2).

**Skidmontering:** fyll Ø8,3-hålen med epoxi *innan* stängerna trycks in. Slipas med **P80** och avfettas. Ventilhål Ø2 släpper ut överskott. Material under hålets inre kant är nu ≈ 7 mm (vinkelrätt mot 45°-ytan), tack vare den längre bottendelen.

**F1:** mät fotens verkliga höjd över marken i baljtestet och korrigera `SKID_TIP_TO_FACE` med den uppmätta skillnaden. Sensorytan kan sitta ±1–2 mm från plan.

**L081M4W:** samma mekanik antas (en ritning i databladet V3.0). 15° ger större marginal. Utdata RS485/Modbus. `US_VARIANT=L081M4W .venv-cq/bin/python check_fit.py`.

## 6. Lyftväg: ögonmutter → kontramutter → stång → gängad platta → epoxi → skal
- M6 A4-gängstång (200 mm) går genom Ø6,5-hålet i locket och stångröret, och **gängas i plattan**. Stången sticker ut **0,5 mm** under plattan (`ROD_BOTTOM_Z=48,5`). Kontrollera synligt att den når fram. Ingen mutter under plattan (den krockade med kabeln).
- Alternativ: svetsmutter på plattans *ovansida* – då måste stångröret kortas (det börjar vid Z=54, i plattans överkant). Jag har valt gänga i plattan (5 mm ≈ 5 gängor), vilket är renare. 5 gängor ger enligt Rättaren ≈ 20 kN i stången och ≈ 17 kN i plattan mot brottlast 14 kN i A4-70, alltså god marginal vid 400 N.
- **Kontramutter DIN 439 / ISO 4035** (3,2 mm) + **ögonmutter DIN 582 M6**, WLL **75 kg** rakt axiellt och 55 kg vid snett drag upp till 45°. Köp **CE-märkt och stämplad**. Muttern ska skruvas ned helt mot kontramutterns plana yta. 5 mm luft över lockets topp (`EYE_CLEAR`). Lasten går inte via locket.
- **Ögonlåsningens ordning (S7):** dra först kontramuttern, sedan ögat mot den, och vrid aldrig ögat efter att Loctite har härdat. Loctite 270 på gängorna.
- Täta Ø6,5-hålet i locket runt stången **inför sista hällningen**.
- Plattan Ø70×5 (Z 49,0–54,0): M6-gänga, 4×Ø8 flödeshål, Ø12 kabelhål. Kanter **R0,5**.
- Lasten går via formlåset (skjuvspåren, bärarea ≈ 2 × 306 mm²) och den sammanhängande epoxipluggen genom plattans hål, plus direkt kontakt mellan stångrörets ändar och plattans ovansida (Z=54). Räkna vidhäftning = 0. Dragprov enligt T4.

**S3 – montering av platta och stång:**
- Avfetta gängorna först.
- **Loctite 270** på stång och platta.
- Håll plattan mot rotation med ett **pinnverktyg i ett flödeshål** medan stången dras, och rikta kabelhålet **Ø12 mot rörets Ø21** (±13° spel).
- Lås stången mekaniskt med **två körnslag** i plattans gängkant.
- Rostfri stång i rostfri platta kan skära ihop sig (gnissling/galling). Använd stålplatta **S355 med varmförzinkning**, eller skruva sakta med Loctite som smörjning.

## 7. Montering och gjutning (B4, F3, S6)
**Förarbete:** passa ihop allt torrt. **Mät tryckgivarens sexkant/längd** och ultraljudets böjskydd innan du skriver ut kroppen resp. gjuter.

**Gjutning av stålskidorna först (separat steg):** bottendelen står med kanten på bakplåtspapper och bossarna uppåt. **Fyll varje Ø8,3-hål med epoxi först**, skuffa sedan ned den med **P80** slipade och avfettade stängerna långsamt. Överskott och luft pressas ut genom ventilhålet. Låt härda. Montera TPU-fötterna (CA eller Ø2-fjäderstift i tvärpinnen; **Loctite får inte komma på TPU**).

**S6 – före gjutning av insidan:** fyll tryckgivarens gänga med marint tätningsmedel och gör ett **vattenprov i 10 min innan** du gjuter. Fönstrets knivsegg ≈ 0,5 mm kan tappas av slicern och ge ett litet läckage under gjutningen.

**Resten:** sonden stående på de tre fötterna. Hela insidan gjuts efter montering av: ultraljud (ytan skyddad med tejp), stång gängad i plattan, tryckgivare med port nedåt, kabel.

**F3:** märk tydligt på proben vilken ände som är **topp**, och vilken sida **kabeln** sitter på.

Gjutregler (alla hällningar):
1. **Material:** gjutharts med **långsam härdare**. Blandningsförhållande efter tillverkaren, vägt, blandat 3 min, bägarbyte och blandning igen.
2. **Max 150 ml per hällning** (≈ 28 mm i kroppen, tvärsnitt ≈ 54 cm²). Totalt ≈ 970 ml (≈ 1,12 kg) ≈ **6–7 hällningar**. Räkna 2–3 hällningar per dygn, alltså 3 dygn.
3. **Ingen lagergräns inom plattan ±5 mm** (alltså inte i Z 44–59). Plattan ska ligga mitt i en hällning.
4. **Temperatur:** vattenbad 15–20 °C (hink med termometer; fyllhålet **ovanför** vattnet; sonden förankras så att den inte flyter). Rumstemperatur 15–20 °C.
5. **Mät temperaturen** i varje lager. Vittnesbägare (150 ml i samma bad) med termometer. Krav enligt T3: vägg ≤ 50 °C, kärna ≤ 55 °C; **avbryt vid 55 °C** (PETG mjuknar ~75 °C).
6. **Häll nästa lager först när det föregående har passerat exotermtoppen** (vittnesbägaren börjat svalna, < 30 °C) och ytan fortfarande är gummiaktig/kladdig. Är det kallt/hårt: slipa/rugga och avfetta.
7. **Provgjutning först (T3):** extra utskriven kropp med termoelement mitt i hartset. Mät toppen och tiden. Provet används också till dragprovet (T4).
8. Häll tunt och långsamt längs väggen vid fyllhålet. Flödeshålen i plattan släpper upp luft.
9. **Täta Ø6,5-hålet i locket runt stången inför sista hällningen.** Sista lagret fylls till överkanten av fyll-/ventilhålet.
10. **Härdning:** minst 7 dygn ≥ 18 °C innan vattenkontakt. Efterhärdning 24 h vid ~40–50 °C är bra *efter* att provgjutningen visat att kroppen tål det.

**Yttre beläggning:** efter härdning: slipa kroppen lätt (P120), avfetta, pensla **en tunn (0,3–0,5 mm) epoxibeläggning** över lagerlinjer och leder. Lämna ultraljudsytan och tryckportens fönster fria. TPU-delarna ska inte beläggas.

## 8. Kabel (S4, S5)
- Skala **30 mm** av manteln inne i probens kabelrör/gjutning och **separera ledarparen**.
- **Lim-foderkrympslang (3:1)** över varje skarv och över manteländen.
- **PUR-kabel** (skärmad, 8×0,25 mm², 20–25 m) rekommenderas.
- **Tejpa inte kabelrörets topp lufttätt** förrän epoxin nått över.
- Testa UART över 16–25 m av den *riktiga* kabeln innan gjutning (TTL vid 115200 är osäkert). För L081M4W: RS485.
- **S4 – knyt kabeln till lyftlinan** var **0,5–1 m**, med första fästet **inom 0,3 m från ögat** och en **slak ögla** mot förskruvningen. Annars drar kabeln (förskruvningen sitter 20 mm från axeln) proben snett: ≈ 3,6° vid 10 N och ≈ 11° vid 30 N, vilket vinklar ultraljudsaxeln och trycker foten mot väggen. T7 kräver att proben lutar ≤ 2° med uppbunden kabel.

## 9. Tryckgivare
- Port vid **Z = 77** (`PS_PORT_TO_FACE` = 77, `PS_PORT_TO_GROUND` = **182**), azimut ≈118° (−X/+Y), axel x=−19, y=36.
- Block, Ø13,7-hål (G1/4"), 4° lutning, fönster med två stag. Fönstret indraget 1 mm på −X-sidan, rundade kanter. Plats för AF24/Ø25/60 utan kollision. **AF27/Ø28/66 krockar med 161 mm³ – mät den riktiga givaren innan kroppen skrivs ut.**
- **Silikongel** i portkaviteten framför membranet, härdad *innan* epoxin hälls runt givarens bakdel.
- **S6:** täta givarens gänga och gör 10 min vattenprov före gjutning (se avsnitt 7).
- Vatten syns i porten först 182 mm över marken. Grundare vatten måste fångas av ultraljudets vattenflagga (105 mm över marken). Kalibrera flaggan enligt databladet, avsnitt 3.4.

## 10. Massa och flytkraft (`massa_utskrift.txt`)
Beräknat ur STL-nät, inga blyvikter. Foten är 5,8 cm³ (tidigare 6,4 cm³) efter B1-konen.
| Post | Massa |
|---|---|
| PETG (topp 94 + kropp 213 + botten 122; 5 väggar, 15 % infill, ±20 %) | 429 g |
| TPU (2 stötringar à 105 + 3 fötter à 7,0) | 231 g |
| Stål (3 stänger 161 + stång 42 + platta 139 + kontramutter/öga 20) | 361 g |
| Elektronik/kabel/skruv | 176 g |
| Gjutharts (≈ 970 cm³ × 1,15) | 1 115 g |
| **Totalt (scenario A, bara gjutharts)** | **≈ 2 313 g** |

- Undanträngd vattenvolym ≈ **1 596 cm³**. **Nettovikt i vatten ≈ +717 g** (sjunker). Tyngdpunkt Z≈93, flytcentrum Z≈108.
- Lättviktsharts i kroppen → ≈ 2 048 g, +452 g netto; i kropp + topp → ≈ 1 951 g, +355 g netto. Stålkulor behövs inte.
- Vinsch/last: räkna med ≈ 2,5–3 kg i luft inkl. kabel.

## 11. Testplan och acceptanskriterier
**Slutgjutningen väntar tills Jakob beslutat om punkterna i avsnitt 13 och testerna T1–T7 är godkända.**

**Förberedelser innan T1–T7:**
- Mät tryckgivarens sexkant, kropp och längd (AF27 krockar).
- Mät ultraljudets böjskydd (kuvertet Ø8×8 är antaget).
- Torrmontera allt: led-skruvhål, stång/platta (gänga, 0,5 mm utstick), kabelns väg till Ø12-hålet, tvärpinne i foten.
- Kalibrera vattenflaggan enligt DYP L08-databladet, avsnitt 3.4.
- Testa UART (L08B50TW) över **16–25 m av den riktiga kabeln** innan gjutning. För L081M4W: RS485.
- Förvara och transportera aldrig givaren under −25 °C, och låt inte is bildas på ytan (datablad).

**Acceptanskriterier per test (slutgjutning kräver alla):**

| Test | Krav för godkänt |
|---|---|
| **T1 Baljtest** (botten tryckt, givare, ≥ 50 cm vatten, fri 30 cm runt) | ≥ 20 avläsningar per läge på 3 lägen. Plan botten inom ±(1 cm + 1 %). Inga ekon vid 95–110 mm från sensorytan utom verklig botten. Siltlager på 5 cm syns som 5 ± 1,5 cm. Upprepat med borrslam/silt från typiskt dagbrott. |
| **T2 Täthet och tryck** | Givare ensam: 2,5 bar i 1 h utan fel. Färdig prob: 2,5 bar i 24 h. Massa före och efter ändras ≤ 0,1 g, och givarens utsignal driver ≤ 1 %. Skruvhål för leder täta. |
| **T3 Provgjutning** | Temperatur i väggen ≤ 50 °C och i kärnan ≤ 55 °C (avbryt vid 55). Inga sprickor eller delaminering. I ett sågat snitt inga bubblor > Ø2 mm vid platta, givare eller spår. |
| **T4 Dragprov** | Efter ≥ 4 h vid −18 °C eller kallare (frys eller ute): 400 N i 5 min, glidning ≤ 0,5 mm och 3 cykler. Sedan upp till 800 N eller brott (notera brottläge). Kontrollera i snittet att inget gått ur. Stången får inte ha vridit sig. |
| **T5 Kyla, TPU** | 4 h vid −20 °C: ring släpps 1 kg från 0,5 m utan spricka. M2.5 dras kallt utan spricka. Ring över 10 mm kant glider. Foten dras av med ≥ 100 N axiellt efter frys. |
| **T6 Kilprov** (KG160 med 16–32 mm makadam) | 10 av 10 ned och upp. Uppdragskraft ≤ 60 N. Ingen fastkilning. Återupprepa efter T5. |
| **T7 Hängning** | I luft och i vatten lutar proben ≤ 2° med uppbunden kabel (S4). |

**Till T1 (F1):** skriv ut bottendelen, montera sensorn, stänger och fötter (ingen gjutning). Häng i en hink/tank minst 50 cm djup och bred (fri 30 cm runt, så att 25°-strålen inte träffar sidoväggen). Mät fotens verkliga höjd över marken och korrigera `SKID_TIP_TO_FACE`. Visar sensorn ~105 mm ser den skidorna: ändra geometrin innan något gjuts.

**Till T6:** spalten i Ø150 är 16 mm, så sten kan kilas mellan rampen och väggen. Kontrollera om konturhålen i dagbrottet borras lutande (Jakobs beslut); gör de det släpar ringar och fötter mot väggen, och då behövs ett nötningsprov.

Öppet från runda 1 (system, inte CAD): kalibrering av mäthjulet och långsam körning de sista 1,5 m i torra hål.

## 12. Föreslagna inköp (INTE köpta, priser ungefärliga)
Inget är köpt i denna runda.

| Del | Antal | Ungefärligt pris | Källa |
|---|---|---|---|
| Gängstång M6 A4-70 (200 mm, kapas ur 1 m) | 1 | 25–70 kr | Montano.se 1 m 23,75 kr; Motonet 69 kr |
| Ögonmutter **DIN 582 M6**, WLL 75 kg, **CE-märkt och stämplad**, + kontramutter DIN 439 / ISO 4035 M6 A4 + ev. brickor | 1 set | ~80–150 kr (uppskattning) | t.ex. Elesa DIN 582-A4; kontrollera CE och stämpel |
| Loctite 270 (grön, hög hållfasthet) | 1 | ~80–150 kr (uppskattning) | vvs-/industrifackhandel |
| Rostfri rundstång Ø8, AISI 316 / 1.4404, 1 m (kapas till 3×135) | 1 | ≈ 107 kr ex moms (134 kr inkl) | Materialexperten.se |
| Ankarplatta Ø70×5 (DXF i mappen), M6-gängad efter skärning, kanter R0,5; **föredra S355 varmförzinkad** (S3) | 1 | ~100–300 kr (uppskattning) | lokal plåtverkstad/laserskärning |
| Sprint/fjäderstift Ø2 (rostfri) till fötterna, ev. CA-lim | 3 (+ reserv) | några kronor | |
| M2.5×3,5 självgängande (leder) | 6 + reserv | några kronor | |
| Marint tätningsmedel till tryckgivarens gänga (S6) | 1 | ~50–150 kr (uppskattning) | |
| Gjutharts + långsam härdare, ≈ 1,6 kg blandat | 1 set | ≈ 800–1 700 kr | Entropy CCR + CCS slow (HF Marin Sweden); alt. NM Gjutharts 785 L; alt. Epodex PRO MAX |
| Digital stick-termometer / termoelement | 1–2 | ~100–300 kr (uppskattning) | |
| Silikongel (dielektrisk) till tryckporten | 1 liten | ~300–700 kr (uppskattning) | t.ex. Sylgard 527 är långt överdimensionerad (0,9 kg-kit) |
| Lim-foderkrympslang 3:1 | 1 set | ~150–300 kr (uppskattning) | |
| PUR-kabel, skärmad 8×0,25 mm² | 20–25 m | ~30–60 kr/m (uppskattning) | |
| TPU-/PETG-filament, övriga M2.5-skruvar | – | redan i lager | |
| Reservsats TPU-fötter (F2) | **12 st, skrivs ut** (köps inte) | filament i lager | `lod_skidfot.stl` |
| *Öppet (Jakob avgör):* DYP-L081M4W RS485 + adapter | 1 + 1 | ~70–92 USD + adapter | ato.com, amazon.com |

## 13. Antagna sensormått, öppna beslut och avvikelser
**Antagna mått (verifiera!):**
| Mått | Värde i modellen | Källa / status |
|---|---|---|
| Ultraljud gänga/mutter/yta/längd | M19×1,5 / Ø28 / Ø19 / 34 mm | DYP L08-datablad V3.0, en ritning för alla fyra modellerna |
| Ultraljud kabel | Ø4 ±0,2, axiellt ur baksidan, 500±30 mm | Datablad V3.0 s. 3 |
| Böjskyddskuvert | **Ø8 × 8 mm, ANTAGET** | Ingen dimension i databladet. **Mät!** |
| Tryckgivare gänga | G1/4" Ø13,16, gänglängd 11 | Standard, gänglängd **antagen** |
| Tryckgivare sexkant/kropp/längd | **AF24 / Ø25 / 60 mm (antagna)** | Annonsen anger bara G1/4" och 74 g. **Mät innan kroppen skrivs ut.** |
| M12-förskruvningens mutter | 17 AF-ficka | **Antagen** |

**Öppna beslut (Jakob avgör; slutgjutningen väntar):**
1. **Ultraljudsgivare:** L08B50TW (ingen data i torra hål) eller L081M4W. Testerna gäller oavsett.
2. **Tryckgivare:** 0–30 PSI, behåll 0–100, eller ta bort den.
3. **Hållutning:** borras konturhålen lutande? Det avgör slitaget på fötter och ringar.
4. **Bly:** fortfarande ett antagande som saknar kontroll mot gällande miljökrav för arbete i borrhål. Konstruktionen använder inget bly.

**Avvikelser från Rättarens punkter:**
1. **B1 löst med kon på hålaxeln, inte med `FOOT_TOP_CHAMFER=1,2`.** En jämn 1,2 mm-fas ger 2,0 mm vägg men tar bort den stora antihak-fasen på väggsidan. Konen med toppyta Ø14 lämnar analytiskt 3,2 mm innervägg och behåller en stor 45°-fas utåt. Uppmätt minsta vägg 3,16 mm (z-snitt) / 3,22 mm (⟂ hålaxeln). Båda alternativen som Rättaren godkände är giltiga; detta är det som behåller fasen.
2. **S1: 1,5 mm vägg vid tappens pilothål är geometriskt omöjligt.** Tappväggen är 1,7 mm (`SPIGOT_WALL`) och den angivna åtgärden är 1,0 mm pilotdjup, vilket lämnar **0,70–0,71 mm** mot hålrummet. Jag har genomfört det angivna djupet och bytt till M2.5×3,5. T2 (täthet) gäller ändå. 1,5 mm skulle kräva tjockare tapp eller oanvändbart grund pilot.
3. **Gänga i plattan, inte svetsmutter.** En svetsmutter på ovansidan skulle sitta vid Z 54–60 och krocka med stångröret som börjar vid Z=54. Gänga i 5 mm platta ger ca 5 gängor och är renare. Svetsmutter går om stångröret kortas. (Godtaget tidigare.)
4. **Böjskyddets mått är antagna** (Ø8×8). Kollisionerna är 0 med det kuvertet även vid `ROD_BOTTOM_Z=48,5`, men den riktiga givaren måste mätas.
5. **30°-konen skär fotens nedre del** (9 mm³, −0,6 mm om hela foten räknas). Jag instämmer med Rättaren att bara d ≤ 95 mm är eko-relevant; där är marginalen +1,6 mm (konservativt, full radie). CAD-skärningen rapporteras ändå.
6. **Fönstrets knivsegg** är inte helt borta (ca 0,5 mm vid x≈−24). Kosmetiskt; åtgärdas i monteringen med S6 (tätning + 10 min vattenprov).

## 14. Kontroller
Alla kontroller omkörda i runda 4 (`check_stl.py`, `check_fit.py`, `massa.py`).
- **Nät:** alla STL slutna, en kropp, ryms i 256 mm.
- **B1 fotvägg:** min 3,22 mm ⟂ hålaxeln, 3,16 mm i z-snitt, analytisk 3,20 mm (krav ≥ 2,0, OK).
- **S1 tappilothål:** 0,70–0,71 mm till hålrummet i alla sex hål (nedre och övre tapp, tre azimut). Nominellt 0,70 mm.
- **S2 / N1 kabel:** 0 mm³ mot stång, platta, botten och kropp. Fri höjd 14,5 mm (≥ 12).
- **N2 pilothål (stötring i botten):** 1,50 mm till hålrummet i alla tre azimut.
- **Sensorer:** tryck AF24/Ø25/60: 0 mot allt. Ultraljud: 0 mot botten/platta/stång. Stång i M6-gänga: 41 mm³ ingrepp (förväntat; stången går 0,5 mm under plattan). Stålstänger: 0 mot botten, 173 mm³ mot fötter (presspassning). Stötringar: 0.
- **Leder:** alla tre azimut träffar i båda lederna (missar vid kontrollazimut 50°).
- **Massa:** avsnitt 10 (≈ 2 313 g, netto i vatten +717 g).
- **Bilder:** `bild_monterad.png`, `bild_sprang.png`, `bild_genomskarning*.png`, `bild_givare_narbild.png`, `bild_botten_narbild.png`, `bild_topp_narbild.png`, `bild_ljudkon.png`, `snitt_kontroll.png`.

## 15. Filer
- `lod.py` – parametrisk modell (`US_VARIANT`, `SKID_TIP_R`, `FOOT_OFFSET` som miljövariabler)
- `assembly_mesh.py`, `render_sections.py`, `render3d.py` – bilder
- `check_stl.py`, `check_fit.py`, `massa.py` – kontroller (`check_utskrift.txt`, `massa_utskrift.txt`)
- `bygg_allt.sh` – bygger allt
- `arkiv/r3/` – hela runda 3; `arkiv/r2/` – runda 2; `arkiv/v1/` – runda 1 (inkl. fjäderbenen)
- `varianter/` – fot offset 0 och 4 (samma kon), L081M4W-kontroller

## 16. Källor
- DYP L08-serien, datablad V3.0 (mekanisk ritning s. 3, vinkel, avsnitt 3.4 vattenflagga): https://evelta.com/content/datasheets/DYP-L08-L08B-V3.0.pdf
- ATO (modeller, 15±5°/25±5°): https://www.ato.com/underwater-ultrasonic-ranger-sensor
- Entropy CCR/CCS (HF Marin Sweden): https://hfmarinsweden.se/produkter/varumarken/entropy-resins
- NM Gjutharts 785: https://www.paintpro.se/farg/nm-gjutharts-785/
- Epodex PRO MAX: https://www.epodex.com/se/produkt/pro-max-system-hartshaerdare/
- Gängstång A4: https://montano.se/1947-gangstang-a4.html
- Rundstång Ø8 316: https://materialexperten.se/produkt/rostfri-rundstang-8-mm/
- Sylgard 527: https://www.ellsworth.com/products/by-market/consumer-products/encapsulants/silicone/dow-sylgard-527-silicone-dielectric-gel-clear-0.9-kg-kit/
- DIN 582 M6 (WLL 75 kg axiellt, 55 kg upp till 45°): https://www.elesa.com/siteassets/assets/PDF-Datasheets/PDF_DE/DIN%20582-A4.pdf

## Tillägg efter granskning runda 4 (Rättaren, 2026-12-04)
- Ledernas M2.5×3,5 i tapparna har bara ~1,0 mm ingrepp (0,70 mm vägg mot hålrummet). De är **monteringshjälp**, inte tätning eller last: limma leden först, skruva bara lätt, och täta pilothålen inifrån med en droppe epoxi före första hällningen. Läcker T2: slopa skruvarna och håll ihop med tejp/tvingar under härdning.
- Om T1 visar ~105 mm ser givaren skidorna – stoppa före gjutning.
- Status: godkänt för provprint av alla delar och för T1–T7. Slutgjutning väntar på Jakobs fyra beslut och godkända T1–T7.
