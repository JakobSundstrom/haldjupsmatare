# Håldjupsmätare – lod/prob (CAD) – **runda 2**

Parametrisk 3D-modell (CadQuery) av proben i vinschen: en stående, tät, helgjuten prob som sänks i konturhål (Ø~150 mm, även Ø127 mm, ~15–16 m djupa) i dagbrott. Hålen kan vara torra eller vattenfyllda och ha grus/sediment i botten.

**Status: andra konstruktionsutkastet.** Inget är provprintat. Sensormåtten är fortfarande antagna (avsnitt 13). Första versionen ligger orörd i `../v1/` (inkl. fjäderbenen `../v1/lod_fjaderben.stl`) för jämförelse.
Alla mått i mm. Z = 0 är ultraljudssensorns yta, Z uppåt. Azimut 0° = +X, 90° = +Y.

## 1. Syfte (kort)
Verktyg som automatiskt mäter djup, vattennivå och sediment i hundratals borrhål utan att någon sänker ett måttband. Proben hänger i en vinsch med mäthjul. Proben bär bara givare, ingen elektronik:
- **Bottenstöt:** tre stålskidor tar stöten mot botten (slak lina syns på motorström/mäthjul). Fungerar i vatten, torrt och i grus.
- **Tryckgivare** (0–100 PSI, öppen fråga S1): vattennivån.
- **Ultraljud** (DYP-L08B50TW, tittar rakt ned): avstånd till sedimentytan i vatten och kontroll av bottenstöten.
Hela insidan gjuts med epoxi (utskrifter är inte täta vid ~1,5 bar).

## 2. Ändringar mot v1 (Rättarens punkter)
| Punkt | Ändring | Var |
|---|---|---|
| **B2** skidor | Tryckta Ø12-skidor ersatta av **3 rostfria stänger Ø8×135** (SKID_D=8), limmade 35 mm djupt i Ø8,3-hål i tryckta bossar. TPU-**fot Ø24** per stång (`lod_skidfot.stl`). Stångspets 100 mm under sensorn, marken 105 mm under (fotens 5 mm). SKID_TIP_R=44, SKID_TIP_TO_FACE=100 (parameter kvar). | `lod.py`, avsnitt 5 |
| **B1** sensor | DYP-L08B50TW är standard. Omkopplare `US_VARIANT` (env eller konstant) för **DYP-L081M4W** (RS485, 15°, blindzon 5 cm). Samma mekanik enligt databladet, så bara konstanterna och kontrollerna ändras. | avsnitt 5, 13 |
| **B3** lyftväg | **M6 A4-gängstång ×200** från ögonmuttern genom locket och ett **stångrör Ø10 (Ø6,5 hål)** i kroppen ned till en **ankarplatta Ø70×5** vid Z≈44,5 (plåten ligger Z 42–47). 4×Ø8 flödeshål, Ø12 kabelhål, Ø6,5 stånghål. ROD_D=6,5. Plattan som `lod_ankarplatta.dxf/.stl` (referens, ej utskrift). Ögonskruvens mutterficka är borttagen. | avsnitt 6 |
| **B4** gjutning | Omskriven: gjutharts, långsam härdare, ≤150 ml/hällning, vattenbad 15–20 °C, temperaturmätning, vänta in toppen, provgjutning först. | avsnitt 7 |
| **B5** | MARK_DEPTH = 0,4 (markeringen på alla leder). | `lod.py` |
| **S2** tryckport | Flyttad ned i kroppen: **port vid Z = 70**, galler + 4° lutning + plats för AF24/Ø25/60 kvar. Silikongel-not. | avsnitt 9 |
| **S4** stötfångare | Fjäderbenen borta. **2 TPU-stötringar Ø118** med 45°-ramper (`lod_stotring.stl`, 2 st), M2.5 ×3 per ring. | avsnitt 4 |
| **S5** kabel | Se avsnitt 8. | |
| **F2** | SPIGOT_WALL = 1,7, GLUE_GAP = 0,2. | `lod.py` |
| **F3** | Tunn yttre epoxibeläggning, se avsnitt 7. | |
| **S3** | Massa/flytkraft omräknat med stång, platta, stålskidor, stötringar. Inget bly. Stålkulor behövs inte. | avsnitt 10 |
| Test | Hinktest (B2) och kyltest (S4) tillagda. | avsnitt 11 |
| *Bugg i v1* | v1:s bottendel hade skruvhålen i fel azimut (delen är modellerad utskriftsvänd). Bara ett av tre hål träffade kroppens pilothål. Rättat, och `check_fit.py` kontrollerar nu alla tre leder (med negativ kontroll). | |

Inte ändrat (Jakob avgör, se avsnitt 13): köp av L081M4W, 0–30 PSI-givaren (S1), att ta bort tryckgivaren (F4).

## 3. Delar och utskrift
STL-filerna ligger i utskriftsorientering (z = 0 är byggplattan). Allt ryms i Bambu P2S (256 mm), 0,4 mm munstycke, **utan support**.

| Fil | Antal | Material | Orientering | Mått | Inställningar |
|---|---|---|---|---|---|
| `lod_topp.stl` | 1 | PETG | Nosen/platta toppen ned (filen redan vänd) | 90×90×50 | 5 väggar, 15–20 % gyroid |
| `lod_kropp.stl` | 1 | PETG | Stående, nedre tappen mot plattan | 90×90×135 | 5 väggar, 15 % gyroid, brim 5 mm |
| `lod_botten.stl` | 1 | PETG | Hylsans kant mot plattan, sensorytan/bossarna uppåt | 91×90×59 | 5 väggar, 20 % infill |
| `lod_skidfot.stl` | **3** | TPU | Plan botten mot plattan, hålet uppåt | 24×24×17 | 100 % infill. Hålet är 0,4 mm undermått (presspassning) |
| `lod_stotring.stl` | **2** | TPU | Axeln lodrät | 118×118×36 | 3 perimetrar + 20 % infill; undersidans 45°-ramp är gränsfall för TPU |
| `lod_ankarplatta.dxf/.stl` | 1 | stål (3D-skrivs ej) | – | Ø70×5 | DXF för laser/vattenskärning; **referens** |
| `varianter/lod_skidfot_forskjuten4.stl`, `…5.stl` | 3 | TPU | som foten | | Förslag, se avsnitt 5 (fotens hål förskjutet 4 resp. 5 mm) |

Överhäng (>45° från lod, `check_utskrift.txt`): topp 33 mm², kropp 164 mm² (tryckgivarens Ø13,7-hål och fönstret, <60 mm² per nivå), botten 582 mm² varav 490 mm² är bron Ø32 runt ultraljudets mutter (som i v1), fot 0, stötring 156 mm² (45°-rampens undersida). Skidbossarna växer ut ur väggen i 45° (hylsans fas förlängd inåt) – inga stöd. Nätkontroll: alla STL slutna/vattentäta, en kropp vardera, alla < 256 mm (`check_stl.py`).

## 4. Konstruktion i korthet (monterat)
- **Kropp:** Ø90, **220 mm** totalt utan skidor (topp 50 + kropp 111 + botten 59). Ledtappar 12 mm, tappvägg **1,7**, limspel **0,2** radiellt, 0,5 axiellt, 3×M2.5 per led (ojämn delning 0/110/235°).
- **Ultraljudssensor:** M19×1,5 i plattan (hål Ø20, platta 4 mm), yta i Z=0. Antagen mekanik enligt DYP-databladet.
- **Stötringar (S4):** Ø118, 36 mm långa, 45°-ramper (kant 1,5 mm, krön 10 mm). Innerdiameter 91 (glid över Ø90). Sitter på topplockets cylinder (mitt Z=188,5) och bottendelens cylinder (mitt Z=41,5). 3×M2.5×6 med försänkta huvuden (Ø5,5 försänkning, 3 mm TPU under huvudet, pilothål Ø2,1 i väggen, 3,5 mm djupa). Spel till Ø127-hål: 4,5 mm per sida. Stötringarna är lösa från kroppen så att de kan bytas efter kyltest.
- **Skjuvnycklar:** ringspår (3 mm × 1,2 mm, 35°-tak) i kroppens insida vid z = 55/80/105 (kropp) och i bottendelen (Z 40 och 33), som epoxin fyller. De hjälper lastvägen i avsnitt 6.
- **Kabelrör:** Ø28/Ø21 vid +X under M12-förskruvningen (som v1) plus **stångrör Ø10 / Ø6,5** på axeln, en 3 mm-ribba mellan rören och en till +X-väggen. Den långa diametrala ribban från v1 är borta.

### Nyckelmått och konstanter (`lod.py`)
| Konstant | Värde | Anmärkning |
|---|---|---|
| `SKID_TIP_TO_FACE` | 100 | stångspets → sensorns yta |
| `GROUND_TO_FACE` | **105** | marken (fotens botten) → sensorns yta. Ultraljudet ser skidorna som ~105 mm om de ligger i strålen |
| `SKID_D` / `SKID_HOLE_D` / `SKID_EMBED` / `SKID_BAR_LEN` | 8 / 8,3 / 35 / 135 | |
| `SKID_TIP_R` / `SKID_ENTRY_R` | 44 / 40 | lutning 2,29° utåt nedåt, stångaxelns radie vid spets resp. vid bossens plan Z=0 |
| `SKID_BOSS_D` | 12,5 | boss, plan botten i Z=0, sticker ≤0,7 mm utanför Ø90 vid Z<25 |
| `FOOT_D` / `FOOT_H` / `FOOT_FLOOR` | 24 / 17 / 5 | |
| `ROD_D` / `ROD_LEN` / `ROD_TUBE_OD` | 6,5 / 200 / 10 | M6 A4 |
| `ANCHOR_PLATE_Z` | **44,5** (plattans mittplan, Z 42–47) | se avvikelse nedan |
| `PS_Z` (**port → sensorns yta**) | **70** | v1: ≈148 |
| `PS_X`, `PS_Y_TIP` | −19, 36 | portens läge: azimut ≈118° (mellan +Y och −X) |
| `MARK_DEPTH`, `SPIGOT_WALL`, `GLUE_GAP` | 0,4, 1,7, 0,2 | |
| `RING_OD`, `RING_LEN` | 118, 36 | |
| `US_VARIANT` | `L08B50TW` | eller `L081M4W` |

## 5. Skidor mot ljudkonen (B2/B1)
Ljudkon: r(d) = 9,5 + d·tan(½vinkel), d = djup under sensorytan. Databladet anger "25±5°" och "15±5°" utan att säga hel- eller halvvinkel. Jag räknar den som **helvinkel** (halvvinkel 12,5° resp. 7,5°) och redovisar även ±5° och halvvinkelstolkningen. Marginal = radiellt avstånd skidyta → kon, minimum över höjden (negativ = skidan skär konen). CAD-skärningar (`check_fit.py`, `bild_ljudkon.png`) bekräftar.

**R_tip = 44, fot Ø24, Ø8-stång** (som specat):
| Tolkning | Stång (Ø8) | Fot (Ø24) |
|---|---|---|
| **25° hel** (L08B50TW nominell) | **+8,3 mm** | **−1,3 mm (SKÄR konen)** |
| 30° hel (25+5) | +3,7 | −6,1 |
| 20° hel (25−5) | +12,9 | +3,5 |
| 25° tolkad som *halv*vinkel (50° hel) | −16,1 | −26,9 |
| **15° hel** (L081M4W nominell) | **+17,3** | **+8,2** |
| 20° hel (15+5) | +12,9 | +3,5 |
| 30° hel (15° som *halv*) | +3,7 | −6,1 |

**Slutsats:** stängerna själva är utanför konen i alla rimliga fall utom halvvinkelstolkningen av 25°. **Foten Ø24 på R=44 klarar inte 25°** (fotens inre överkant skär konen vid marken, ~23 mm³ i CAD). Den klarar 15° med god marginal.

**Minsta geometriändring (förslag, inte standard):** förskjut hålet i foten **5 mm inåt** så att foten sticker ut 5 mm utåt (`FOOT_OFFSET=5`, `varianter/lod_skidfot_forskjuten5.stl`; 4 mm = `…4.stl`). Bottendelen, bossarna och stängerna ändras inte.
| Fotförskjutning | 25° hel | 30° hel | 15° hel | Spel fot → Ø127-vägg |
|---|---|---|---|---|
| 0 (nu) | −1,3 | −6,1 | +8,2 | 8,0 mm |
| 4 mm | **+2,7** | −2,1 | +12,2 | 4,0 mm |
| 5 mm | **+3,7** | −1,1 | +13,2 | 3,0 mm |
Alternativ med större spetsradie i stället: R_tip = 48 → fot +2,3 (25°), 49 → +3,1, 50 → +4,0, men spelet mot Ø127 sjunker till 4,5/3,6/2,7 mm och stånglutningen växer (bossarna är gjorda för 44; över ~50 måste hålbottnen flyttas). Fotförskjutning är enklare. **30°-fallet (25+5°) klaras inte i något av alternativen** inom Ø127; där avgör hinktestet (avsnitt 11).

**Bossens geometri:** stången (axel 2,29° från lodlinjen) går in i bossen vid radie 40 i planet Z=0. Hålet är 35 mm djupt (Ø8,3, ventilhål Ø2 i botten). Bossen har plan botten i sensorplanet och växer ur väggen via en plan 45°-yta (hylsans fas förlängd), så inget stöd behövs. Materialet under hålets inre kant är bara **~2,0 mm** PETG (vinkelrätt mot 45°-ytan). Epoxin bär lasten, inte plasten. Stången är 135 mm och räcker precis (krävs 135,1).

**L081M4W (B1):** samma mekaniska ritning som L08B50TW enligt DYP-L08 V3.0-databladet (M19×1,5, mutter Ø28, yta Ø19, 34 mm, kabel Ø4×500). Jag hittade **ingen variantspecifik ritning**, så detta är ett antagande (V2.0 vs V3.0 är också oklart: annonser säljer V2.0). 15° ger +17,3 mm stångmarginal och +8,2 mm fotmarginal. Blindzon 5 cm i stället för 8 cm. Utdata RS485/Modbus, så kabelkravet blir A/B i stället för UART (samma antal ledare). `US_VARIANT=L081M4W .venv-cq/bin/python check_fit.py` skriver kontrollerna för 15° (`varianter/check_utskrift_L081M4W.txt`).

## 6. Lyftväg: ögonmutter → stång → ankarplatta → epoxi → skal (B3)
- M6 A4-gängstång (200 mm, Z 35,2 → 235,2) går genom Ø6,5-hålet i locket, stångröret Ø10 och plattan. **Ögonmuttern (DIN 582 M6) står 3 mm ovanför lockets topp** (`EYE_CLEAR`), så att lasten *inte* går via locket (locket är limmat/skruvat med 3×M2.5 och bär inget). Hålet i locket gjuts igen med epoxi runt stången.
- Under plattan: bricka Ø12 + mutter (låses med gänglås eller epoxi). Stången ligger 1,2 mm över ultraljudets topp (Z 34). Ingen övre mutter (den skulle krocka med stångrörets underkant vid Z 47).
- Plattan Ø70×5 (Z 42,0–47,0): 4×Ø8 flödeshål (r=24, vid 45°+k·90°), Ø12 kabelhål under kabelröret, Ø6,5 stånghål. Hålen låter epoxi och luft passera och epoxipluggarna i hålen fungerar som skjuvpinnar.
- **Lasten går ändå via epoxins vidhäftning** mot PETG (plattan kan inte hakas på en kant eftersom den måste kunna föras in genom botten). Skjuvnycklarna (ringspåren) ger formlås. Statisk last ≈ 23 N (2,3 kg), dynamiskt kanske 3×. Gör **dragprov** (avsnitt 11) innan proben hänger i vinschen.

## 7. Montering och gjutning (B4, F3)
**Förarbete:** passa ihop allt torrt (leder, skruvhål, stång, platta, sensorer). Kontrollera mätt gängdiameter/sexkant på tryckgivaren mot avsnitt 13.

**Gjutning av stålskidorna först (separat steg):** bottendelen står med kanten på bakplåtspapper och bossarna uppåt (som utskriften). Fyll varje Ø8,3-hål med förtjockad epoxi, skuffa ned den rensade/slipade stången (P120, avfettad) långsamt. Överskott och luft pressas ut genom ventilhålet i botten (droppar ned i kammaren på papperet). Låt härda. Montera TPU-fötterna med fuktad/såpad stångände.

**Resten:** en hållbar uppställning är sonden stående på de tre fötterna (kabelgenomföringen upp). Hela insidan gjuts efter montering av: ultraljud (ytan skyddad med tejp), stång och platta (stången styrs av stångröret), tryckgivare med port nedåt, kabel.

Gjutregler (alla hällningar):
1. **Material:** gjutharts med **långsam härdare** för tjocka gjutningar (se inköp). Blandningsförhållande efter tillverkaren, vägt, blandat 3 min, bägarbyte och blandning igen.
2. **Max 150 ml per hällning** (≈ 28 mm i kroppens tvärsnitt, hålrummets tvärsnitt ≈ 54 cm²). Totalt ≈ 975 ml gjutharts (≈ 1,12 kg) ≈ **6–7 hällningar** (bottenzonen 222 cm³, kroppen 610 cm³, toppen 207 cm³ minus inlagda delar ~65 cm³). Räkna 2–3 hällningar per dygn, alltså 3 dygn.
3. **Temperatur:** vattenbad 15–20 °C (hink med termometer, nivå i höjd med lagret som ska härda; fyllhålet ska ligga **ovanför** vattnet, sonden förankras så att den inte flyter). Rumstemperatur 15–20 °C.
4. **Mät temperaturen** i varje lager. Lägg en **vittnesbägare** (150 ml i samma bad) bredvid och stick en termometer i den, eftersom proben själv kyls av badet. Målet är att kärntemperaturen blir **under ~45 °C**, avbryt/kyl om den passerar ~55 °C (PETG mjuknar ~75 °C, och hartset släpper vid Tg ~50 °C vid efterhärdning).
5. **Häll nästa lager först när det föregående har passerat exotermtoppen** (vittnesbägaren börjat svalna, < 30 °C) och ytan fortfarande är gummiaktig/kladdig (kemisk vidhäftning, normalt inom ~24 h). Är det kallt/hårt: slipa/rugga och avfetta före nästa lager.
6. **Provgjutning först:** gjut en extra, utskriven kropp (med lock/botten tejpade) med termoelement mitt i hartset. Mät toppen och tiden. Om toppen är klart under 45 °C vid 150 ml kan du pröva 200–250 ml. Provet används också till dragprovet.
7. Häll tunt och långsamt längs väggen vid fyllhålet (Ø9 vid −X, 4° lutande tryckport och ventilhålet Ø3,5 släpper ut luft). Knacka på kroppen, håll nere bubbelrester med tandpetare. Flödeshålen i plattan släpper upp luft.
8. Sista lagret fylls till överkanten av fyll-/ventilhålet. Kabeln tätas (avsnitt 8).
9. **Härdning:** minst 7 dygn ≥ 18 °C innan vattenkontakt. Efterhärdning 24 h vid ~40–50 °C är bra *efter* att provgjutningen visat att kroppen tål det.

**F3 – yttre beläggning:** efter härdning: slipa kroppen lätt (P120), avfetta, pensla **en tunn (0,3–0,5 mm) epoxibeläggning** (tunn laminerings-/beläggningsepoxi) över lagerlinjer och leder, så att utskriftens porositet förseglas. Lämna ultraljudsytan och tryckportens fönster fria. TPU-delarna ska inte beläggas.

## 8. Kabel (S5)
- Skala **30 mm** av manteln inne i probens kabelrör/gjutning och **separera ledarparen** (sprid dem), så att epoxin vätter mellan paren. En kabel där ledarna ligger tätt ihop läcker längs ledarna.
- **Lim-foderkrympslang (3:1)** över varje skarv (och över kabelns mantelände vid införingen).
- **PUR-kabel** (polyuretan, 20–25 m) rekommenderas i stället för PVC: tålig mot slitage, kyla (<−30 °C) och olja, och den vidhäftar bättre i epoxin. Skärmad, 8 ledare 0,25 mm² räcker (US: 4, tryck: 3, plus skärm). Förstärkning för drag ska ligga i vinschens infästning, inte i kabeln mot proben.
- **Tejpa inte kabelrörets topp lufttätt** (i kabelrörets mynning/ovanför förskruvningen): luft som fångas där trycks ned och ger bubbla i gjutningen. Lämna mynningen öppen/ventilerad tills epoxin nått över, och fyll sedan upp.
- M12-förskruvningen är en extra barriär men inte det enda skyddet: epoxin runt kabeln är tätningen.

## 9. Tryckgivare (S2)
- Porten flyttad från toppen (≈148 mm över sensorn) till **Z = 70** (`PS_Z`, port → sensoryta = **70 mm**), i kroppens vägg vid azimut ≈118° (−X/+Y), eftersom stångröret ligger på axeln och en 60 mm lång givare då måste stå förskjuten (axel x=−19, y=36).
- Block i kroppen, Ø13,7-hål (G1/4"), **4° lutning** utåt/nedåt (luft stiger inåt/uppåt vid gjutning), fönster 13×16 mm med två 2,5 mm stag (galler mot grus), membranet ~1,8–7 mm innanför ytan (väggen är krökt). Plats för givare AF24/Ø25/60 mm utan kollision (och med AF27/Ø28/66 mm bara ~161 mm³ in i väggen, se `check_utskrift.txt`).
- **Silikongel:** fyll gängans portkavitet/ytan framför membranet med silikongel (t.ex. dielektrisk gel) och låt den härda **innan** epoxin hälls runt givarens bakdel. Gelen skyddar membranet mot grus/epoxi utan att blockera trycket. Portgallret sitter framför.
- **Port → sensoryta = 70 mm** ska läggas in som korrektion i mjukvaran (tryckportens nivå är 70 mm över ultraljudsytan, som är proben "nollpunkt").
- Z=70 är praktiskt taget **minimum**: fönstrets underkant ligger då på Z=62 och leden/tappen på Z 47–59. Din önskade Z 45–60 går inte: Z 42–47 är ankarplattan, Z 47–59 är leden, och en 60 mm givare kan inte korsa stången på axeln.

## 10. Massa och flytkraft (S3, `massa_utskrift.txt`)
Beräknat ur STL-nät (tvärsnittsareor per 2 mm), inga blyvikter.
| Post | Massa |
|---|---|
| PETG (topp 94 + kropp 226 + botten 111; 5 väggar, 15 % infill, ±20 %) | 431 g |
| TPU (2 stötringar à 105 + 3 fötter à 8) | 235 g |
| Stål (3 stänger 161 + stång 42 + platta 138 + mutter/ögonmutter/brickor 24) | 365 g |
| Elektronik/kabel/skruv (US 50, tryck 74, förskruvning 12, skruv 15, kabel 25 g) | 176 g |
| Gjutharts (≈ 974 cm³ × 1,15) | 1 121 g |
| **Totalt (scenario A, bara gjutharts)** | **≈ 2 330 g** |

- Undanträngd vattenvolym ≈ **1 596 cm³** (kapsling 1 334 + stänger 15 + fötter 23 + **stötringar 218** + bossar 3 + öga 3). **Nettovikt i vatten ≈ +730 g** (sjunker). Tyngdpunkt Z≈91, flytcentrum Z≈108.
- Alternativ (inget kräver bly): lättviktsharts (glasbubblor, ~0,65 g/cm³) i kroppen → ≈ 2 040 g, +450 g netto; i kropp + topp → ≈ 1 950 g, +350 g netto. Stålkulor behövs inte i något fall. Stålskidorna, plattan och stången (365 g) bär redan det mesta av den låga massan.
- Stötringarna är stora (109 cm³ var, 105 g med 20 % infill): de undanträngmer 218 g och väger 210 g, alltså i princip neutrala. De kan göras lättare (10 % infill) om vinschen blir lastgräns.
- Vinsch/last: räkna fortfarande med ≈ 2,5–3 kg i luft inkl. kabel.

## 11. Testplan
1. **Passning:** torrmontera allt, kontrollera led-skruvhålens azimut, stång/platta/sensor, tryckgivarens sexkant mot blocket (mät först!).
2. **Provgjutning** i en extra tryckt kropp (avsnitt 7, punkt 6): mät topptemperatur och tid per 150 ml.
3. **Hinktest (B2): ultraljud mot skidor.** Skriv ut bottendelen, montera sensorn, stänger och fötter (ingen gjutning). Häng den i (ögla/snöre) i en **hink/tank minst 50 cm djup** och **bred** (>Ø40 cm: vid 50 cm djup är 25°-strålen ≈ Ø40 cm bred, så sidoväggarna kan annars ge eko). Sänk till bottnen och läs av. **Sensorn ska visa hinkbottnen, inte ~105 mm** (fotens botten, som skidorna sitter 100–105 mm under sensorn). Variera avståndet (20/30/40 cm) och rotera proben så att skidorna passerar olika punkter. Gör om med fotförskjutning 4/5 mm (`varianter/`). Visar sensorn 105 mm i vattnet ser den skidorna: ändra geometrin enligt avsnitt 5 innan något gjuts.
4. **Kyltest (S4):** lägg båda TPU-ringarna i frys (−20 °C, ≥4 h) tillsammans med några skruvade prov. Kontrollera: böj/stötprov (släpp 1 kg från 0,5 m mot ringkant), dra åt M2.5-skruvarna kalla (spricker försänkningen?), dra ringen över en 10 mm kant (rampen ska glida, inte haka). Bambu "TPU for AMS" är 68D, alltså hård och stel i kyla. Känns det osäkert: lägg till en mjukare TPU eller minska ramptjockleken.
5. **Dragprov:** på provgjutningen: häng 20 kg (~9× statisk last) i ögonmuttern i 10 min. Kontrollera att inget glider (stången/plattan i epoxin). På färdig prob: häng 10 kg extra i 1 h före första användning.
6. **Skidprov:** vik/dra i varje stång (tillfälligt 20 kg), och släpp proben från 30 cm på grus/betong.
7. **Täthet:** 24 h under vatten, sedan 0,5 m/3 m vattenpelare; slutlig provning i ett riktigt hål (1,5 bar) med lös extra prob som referens.

## 12. Föreslagna inköp (INTE köpta, priser ungefärliga)
| Del | Antal | Ungefärligt pris | Källa |
|---|---|---|---|
| Gängstång M6 A4-70 (200 mm, kapas ur 1 m) | 1 | 25–70 kr | Montano.se 1 m 23,75 kr; Motonet 69 kr; Materialexpert 200 mm 37 kr |
| Ögonmutter M6 DIN 582 A4 + M6 A4-mutter ×3 + brickor ×4 | 1 set | ~80–150 kr (uppskattning) | Montano/Biltema/Clas Ohlson (ej kontrollerat) |
| Rostfri rundstång Ø8, AISI 316 / 1.4404, 1 m (kapas till 3×135) | 1 | ≈ 107 kr ex moms (134 kr inkl) | Materialexperten.se |
| Ankarplatta Ø70×5 (DXF i mappen); lasar-/vattenskuren i stål (S355/A4) | 1 | ~100–300 kr (uppskattning) | lokal plåtverkstad/laserskärning |
| Gjutharts + långsam härdare, ≈ 1,6 kg blandat (1,1 kg gjutning + prov + spill) | 1 set | ≈ 800–1 700 kr | Entropy CCR (2 kg 1 026 kr) + CCS slow (0,84 kg 672 kr, HF Marin Sweden, rek. pris); alt. NM Gjutharts 785 L 1,4 kg 794 kr (endast företag, 30–200 mm); alt. Epodex PRO MAX från 372 kr (10 cm/hällning) |
| Digital stick-termometer / termoelement (provgjutning, vittnesbägare) | 1–2 | ~100–300 kr (uppskattning) | elektronikhandel |
| Silikongel (dielektrisk) till tryckporten | 1 liten | Sylgard 527 0,9 kg-kit ≈ 100–116 USD (mycket mer än behövs); en mindre förpackning ~300–700 kr (uppskattning) | Ellsworth/LabPro (Sylgard 527); annars liten tub silikongel |
| Lim-foderkrympslang 3:1 (4–6 mm och 9 mm) | 1 set | ~150–300 kr (uppskattning) | elektronikhandel (du har redan vanlig krympslang från Electrokit) |
| PUR-kabel, skärmad 8×0,25 mm² | 20–25 m | ~30–60 kr/m (uppskattning) → 600–1 500 kr | kabelgrossist |
| TPU-/PETG-filament, M2.5-skruvar | – | redan i lager (Bambu TPU for AMS, PETG, M2.5-kit) | |
| *Öppet (Jakob avgör):* DYP-L081M4W RS485 + RS485–TTL/USB-adapter | 1 + 1 | ~70–92 USD (ATO 69,12 USD, Amazon V2.0 91,71 USD) + adapter ~60–150 kr | ato.com, amazon.com |

## 13. Antagna sensormått, öppna frågor och avvikelser
**Antagna mått (verifiera!):**
| Mått | Värde i modellen | Källa / status |
|---|---|---|
| Ultraljud gänga/mutter/yta/längd | M19×1,5 / Ø28 / Ø19 / 34 mm | DYP L08-datablad V3.0, gäller *alla fyra* modellerna (en ritning). L081M4W har ingen egen ritning (antagande) |
| Hål i plattan | Ø20 (rek. Ø19,5–22), platta 4 mm (rek. 1–5) | Databladets rekommendation |
| Tryckgivare gänga | G1/4" Ø13,16, gänglängd 11 | Standard, gänglängd **antagen** |
| Tryckgivare sexkant/kropp/längd | **AF24 / Ø25 / 60 mm (antagna)** | Annonsen anger bara G1/4" och 74 g. Mät! |
| M12-förskruvningens mutter | 17 AF-ficka | **Antagen** |
| M6 stång/mutter/ögonmutter | 6,0 / 10 AF / DIN 582 | Standard |
När du mätt: ändra `US_*`, `PS_*`, `GLAND_*` i parameterblocket i `lod.py` och kör `./bygg_allt.sh`.

**Öppna frågor (Jakob avgör, ej ändrade i denna runda):**
1. **Köp av L081M4W** (15°, blindzon 5 cm, RS485). Fördel: mer marginal mot skidorna. Nackdel: RS485-kabel/adapter och oklar mekanik.
2. **0–30 PSI-givare (S1):** 0–100 PSI-givaren ger bara ~22 % av skalan vid 15 m (≈ 1,5 bar = 22 PSI). 0–30 PSI ger tre gånger bättre upplösning men är känsligare för överlast. Port/block är samma G1/4".
3. **Ta bort tryckgivaren (F4)?** Då försvinner blocket, fönstret, gelsteget och en gjutningsrisk. Vattennivån kan ändå ses av ultraljudets skiljeyta. Beslut väntar.

**Avvikelser från Rättarens punkter (och varför):**
1. **S2 "port vid Z≈45–60" går inte.** Z 42–47 är ankarplattan, Z 47–59 är leden/tappen, och en 60 mm givare kan inte passera stången på axeln. Valt: Z=70 (praktiskt minimum), givaren förskjuten till x=−19.
2. **B3 "genom diametralribban"** är ersatt av ett eget **stångrör Ø10** (+ ribba till kabelröret). Den diametrala ribban fanns i v1 men en stång på axeln och kabelröret på +X gör ribban överflödig och den hade kolliderat med givaren.
3. **B2 Ø24-foten klarar inte 25°-konen** vid R=44 (−1,3 mm). Förslag: fot 5 mm förskjuten (+3,7 mm), se avsnitt 5. Jag har inte gjort det till standard eftersom du angav R=44/Ø24.
4. **B3 lastväg:** plattan kan inte hakas på en kant (den måste in genom botten). Lasten går via epoxins vidhäftning och skjuvnycklarna, inte via formlås. Dragprov krävs.
5. **Hålbottnen i skidhålet** har bara ~2 mm PETG under inre kanten (35 mm djup Ø8,3 rymmer inte i 4–5 mm vägg). Det fungerar eftersom epoxin är bärande, men det är det svagaste stället.
6. **Plattans Z:** jag har lagt plattans *mittplan* på Z 44,5 (Z 42–47) så att den inte krockar med kropprör som börjar vid Z=47 och med ultraljudets topp (stången slutar 1,2 mm ovanför sensorn).
7. **B4 tidsåtgång:** 150 ml/hällning betyder ~6–7 hällningar, ≈ 3 dygn plus 7 dygns härdning. Gränsen är konservativ för en riktigt långsam härdare (tillverkare anger 3–5 cm/hällning), men jag har följt den tills provgjutningen visat toppen.
8. **Vattenbad 15–20 °C** kräver att sonden förankras (den flyter tills den är full). Fyllhålet måste ligga över vattnet.

## 14. Kontroller
- **Nät:** alla STL slutna (watertight), konsekvent orienterade, en kropp vardera (`check_stl.py`). Största mått 135 mm (kropp), 118 mm bred (stötring): långt under 256 mm.
- **Sensorfrihet/kollisioner (`check_fit.py` → `check_utskrift.txt`):** tryckgivare AF24/Ø25/60: 0 mm³ mot kropp, botten, platta, stång, topp. Ultraljud: 0 mot botten/platta/stång (1,2 mm luft till stångmuttern). Platta: 0 mot kropp/botten/stång. Stålstänger: 0 mot botten (spel), 178 mm³ mot fötter (avsiktlig presspassning). Stötringar: 0 mot topp/botten/kropp.
- **Leder:** skruvhål hylsa ↔ pilothål tapp träffar i alla tre azimut för båda lederna (och missar vid kontrollazimut 50°).
- **Överhäng:** avsnitt 3.
- **Massa/flytkraft:** avsnitt 10.
- **Bilder:** `bild_monterad.png`, `bild_sprang.png`, `bild_genomskarning*.png`, `bild_givare_narbild.png`, `bild_botten_narbild.png`, `bild_topp_narbild.png`, `bild_ljudkon.png`, `snitt_kontroll.png`.

## 15. Filer
- `lod.py` – parametrisk modell och export (`US_VARIANT`, `SKID_TIP_R`, `FOOT_OFFSET` kan sättas som miljövariabler)
- `assembly_mesh.py`, `render_sections.py`, `render3d.py` – bilder
- `check_stl.py`, `check_fit.py`, `massa.py` – kontroller (`check_utskrift.txt`, `massa_utskrift.txt`)
- `bygg_allt.sh` – bygger allt, kontroller, bilder och varianter
- `../v1/` – hela runda 1 (inkl. fjäderbenen)
- `varianter/` – fotförskjutning 4/5 mm, L081M4W-kontroller

## 16. Källor
- DYP L08-serien, datablad V3.0 (en mekanisk ritning för L081MTW/L081M4W/L08B50TW/L08B504W, vinkel 15°/25°): https://evelta.com/content/datasheets/DYP-L08-L08B-V3.0.pdf
- ATO (modeller, 15±5°/25±5°): https://www.ato.com/underwater-ultrasonic-ranger-sensor
- Entropy CCR/CCS (HF Marin Sweden): https://hfmarinsweden.se/produkter/varumarken/entropy-resins
- NM Gjutharts 785: https://www.paintpro.se/farg/nm-gjutharts-785/
- Epodex PRO MAX: https://www.epodex.com/se/produkt/pro-max-system-hartshaerdare/
- Gängstång A4: https://montano.se/1947-gangstang-a4.html, https://www.motonet.se/produkt/gangstang-a4-hst-m6-1-m?product=75-00217
- Rundstång Ø8 316: https://materialexperten.se/produkt/rostfri-rundstang-8-mm/
- Sylgard 527: https://www.ellsworth.com/products/by-market/consumer-products/encapsulants/silicone/dow-sylgard-527-silicone-dielectric-gel-clear-0.9-kg-kit/
