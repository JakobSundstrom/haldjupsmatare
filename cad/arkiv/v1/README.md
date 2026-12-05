# Håldjupsmätare – lod/prob (CAD)

Parametrisk 3D-modell (CadQuery) av proben i vinschen: en stående, tät, helgjuten prob som sänks i konturhål (Ø~150 mm, ~15–16 m djupa) i dagbrott. Hålen kan vara torra eller vattenfyllda och ha grus/sediment i botten.

**Status: första konstruktionsutkast.** Inget är provprintat, och sensormåtten är *antagna* (se avsnitt 5). Mät sensorerna innan du skriver ut och justera parameterblocket i `lod.py`.

## 1. Syfte (projektet och prototypen)
Projektet är ett verktyg som automatiskt mäter djup, vattennivå och sediment i hundratals borrade konturhål, hål efter hål, utan att en människa behöver sänka ett måttband.

Proben hänger i en vinsch. Mäthjulet (pulsgivare) mäter hur mycket lina som gått ut. Själva proben bär bara givare:

- **Bottenstöt:** tre skidor under proben tar stöten mot botten. Då slaknar linan, vilket syns på motorströmmen och på att mäthjulet stannar. Det fungerar i vatten, utan vatten och i grus.
- **Tryckgivare** (0–100 PSI): ger vattennivån. Ett torrt hål ger ingen tryckökning.
- **Ultraljud** (DYP-L08B50TW, tittar rakt ned): ger i vatten avståndet till sedimentytan, alltså mjuklandning och en kontroll av bottenstöten. Blindzonen är 8 cm.

Prototypens prob har **ingen elektronik**. Där sitter bara de två givarna och kabeln. Hela insidan gjuts med epoxi efter montering, eftersom 3D-utskrifter inte är täta vid 1,5 bar.

## 2. Delar och utskrift
Alla STL-filer ligger i utskriftsorientering (z = 0 är byggplattan). Alla delar ryms i Bambu P2S (256 mm) och skrivs ut **utan support** med 0,4 mm munstycke.

| Fil | Antal | Material | Orientering | Mått (utskrift) | Inställningar |
|---|---|---|---|---|---|
| `lod_topp.stl` | 1 | PETG | **Nosen/platta toppen ned**, hylsans kant uppåt (filen är redan vänd) | 90×91×50 mm | 5 väggar, 4–5 topp/botten, 15–20 % gyroid, 0,2 mm lager |
| `lod_kropp.stl` | 1 | PETG | Stående, nedre tappen mot plattan | 90×92×135 mm | 5 väggar, 15 % gyroid, brim 5 mm |
| `lod_botten.stl` | 1 | PETG | Hylsans kant mot plattan, **skidorna uppåt** | 103×102×159 mm | 5 väggar, 20 % infill, brim 6–8 mm (de 100 mm höga skidorna) |
| `lod_fjaderben.stl` | **6** | TPU | Stående på kant | 99×25×12 mm | 100 % infill, långsamt (följ filamentprofilen), brim |

Noteringar om utskriften:
- De 45°-ytorna (hylsornas inre fas och konerna) är gränsfall men brukar gå utan support. Den enda stora flata bron är den flata ytan runt ultraljudets mutter (Ø32 mm). Överhängsanalysen visar under 1 000 mm² överhäng över 45° per del (topp 234, kropp 180), mest 1 mm breda hyllor under fästplattorna.
- Topplocket skrivs vänt just för att slippa en bro på cirka Ø52 mm. Ligger det rätt upp och ned måste du ha support under taket.
- Väggen är 4–5 mm. Det blir 5 perimetrar (~2,1 mm) på båda sidor, så delarna blir i princip massiva. Det är avsiktligt. Det ger en styv och tung prob med lågt placerad massa.
- Bambu "TPU for AMS" är hård (68D). Benen blir stela, men fungerar. Känns de för hårda kan du sätta `LEG_T = 2.0`.
- Uppskattad massa av utskrivna delar (5 väggar, 15 % infill, ±20 %): topp ≈ 100 g, kropp ≈ 240 g, botten ≈ 135 g och 6 ben ≈ 23 g, alltså ≈ 500 g utskrivet.

## 3. Konstruktion i korthet
Måtten gäller monterat (Z = 0 är sensorns yta, Z uppåt). Se bilderna: `bild_monterad.png`, `bild_sprang.png`, `bild_genomskarning.png` och närbilderna.

- **Kropp:** cylinder Ø90 mm, **220 mm totalt** utan skidor (topplock 50 + kropp 111 + botten 59 mm).
- **Leder:** kroppen har en 12 mm lång tapp i varje ände. Topplocket och bottendelen har hylsor med 0,3 mm limspel (radiellt) och 0,5 mm axiellt spel.
  - Tappens vägg är 2,1 mm tjock (5 perimetrar).
  - Hylsans yttervägg är 1,6 mm (4 perimetrar).
  - Det finns tre radiella M2.5-hål per led (genomgång i hylsan, pilothål i tappen). Hålen sitter på ojämn delning (0°, 110°, 235°) så att delarna bara går ihop i ett läge. Dessutom finns en graverad markering vid 180° (–X).
  - Skruvarna är bara fixering medan limmet härdar (M2.5×4, tappen har bara ~1,8 mm gängtag). Hållfastheten kommer från lim och gjutning.
- **Kabelrör:** i kroppen går ett rör (Ø28/Ø21 mm) längs hela kroppen och hålls av två ribbor. Det sitter excentriskt (+X) rakt under kabelförskruvningen. Resten är ringkammaren för ballast och epoxi.
- **Botten (grön):** ultraljudet sitter i mitten av en 4 mm platta, riktat nedåt. Hålet är Ø20 och mutterns plats är en plan yta Ø32 på insidan. Konen är 45°.
- **Skidor:** tre stycken (0°/120°/240°), Ø12 mm, lutade ~9,4° utåt. Spetsarna ligger i radie 52 mm och sensorn ser bottnen mellan dem. Strålen (25° ±5°) rensar skidorna med minst ~5 mm marginal även på 100 mm avstånd.
- **Tryckgivare:** sitter i topplocket vid +Y (azimut 90°). Det är ett massivt block med ett Ø13,66 mm hål för G1/4-gängan, som lutar 4° utåt/nedåt så att luft kan stiga inåt vid gjutning. Membranet ligger 4 mm innanför ytterytan bakom ett galler med fyra stag (springor ~2,5 mm). Givarens kropp (hållen av gängan och gjutningen) hänger fritt in i lockets hålrum.
- **Topp:**
  - **Lyftögat sitter på axeln** (Ø6,6 mm hål, mutterficka 10 mm AF med 5,5 mm djup).
  - **M12-förskruvningen sitter excentriskt** (+X, 20 mm från axeln). Hålet är Ø12,5 med sexkantsficka 17 mm AF.
  - Det är tvärtom mot ritningsunderlaget (centrerad förskruvning). Skälet är att lyftpunkten ska ligga i linje med tyngdpunkten. Annars hänger proben snett (~9° med 19 mm offset). `GLAND_X` och öga går att byta.
  - Ögonskruven är **M6 rostfri, DIN 580 (skaft 10 mm)**, vilket är rätt skaftlängd för plåten (4,5 mm) plus muttern. Det är en metallinsats, inget printat öga. Lasten tas upp av mutterfickans tak och går vidare via limfogen och gjutningen till resten av proben. Den ska hålla med bred marginal för proben, men en riktig dragprov saknas (se 7).
  - **Gjuthål** Ø9 mm vid (–17, 0) och **ventilhål** Ø3,5 mm vid (0, –17), båda i det plana taket (högsta punkten).
- **Fjäderben (TPU):** 3 uppe och 3 nere. Benen är M2.5-fästa i 16×16 mm fästplattor (1 mm upphöjda) med fast fot (hål) och glidfot (spår 12 mm) för att bågen ska få plattas ut.
  - Spets-till-spets i fritt läge är **Ø142,5 mm**.
  - Uppe: fast fot på topplocket, glidfot på kroppen (azimut 30°/150°/270°).
  - Nere: fast fot på kroppen, glidfot på botten (azimut 90°/210°/330°).
  - Fästavstånd 83 mm.
  - I Ø127-hål (5") plattas benen ut ~10,4 mm i glidspåret. Ø135 kräver ~5,7 mm.

### Nyckelmått och viktiga parametrar (`lod.py`)
| Parameter | Värde | Anmärkning |
|---|---|---|
| **`SKID_TIP_TO_FACE`** | **100 mm** | Skidspets till sensorns yta. Det är en **fast känd konstant**. Sensorns blindzon är 80 mm, så marginalen är 20 mm. Djupet vid bottenstöt är mäthjulets djup för sensorytan + 100 mm. Visar ultraljudet X mm mindre än 100, har skidorna sjunkit ned X mm i sedimentet. |
| `US_FACE_PROTRUDE` | 0 | Sensorns yta ligger i plan med plattans yta. Sticker givaren ut 1 mm blir avståndet 1 mm mindre. |
| `R_OUT` | 45 mm | Ø90. |
| `LEN_TOTAL/TOP/BOTTOM` | 220/50/59 | Kroppens längd räknas fram (111). |
| `LEG_TIP_D` | 142,5 mm | Benens spets-till-spets. |
| `LEG_PAD_PITCH` | 83 mm | Fästavstånd för benen. |
| `PS_Z`, `PS_TILT_DEG`, `PS_RECESS` | 22 mm, 4°, 4 mm | Tryckgivarens läge. Portens höjd är **Z = 192 mm över sensorytan** (292 mm över skidspetsarna). Den konstanten ska dras bort från trycket för att få vattenytans läge. |
| `GLAND_X` | 20 mm | Förskruvningens läge. |
| `SOCKET`, `GLUE_GAP` | 12,5 mm, 0,3 mm | Led. |

Kör om `./bygg_allt.sh` efter ändring. Det bygger om STL, kontrollerar dem och renderar bilderna.

## 4. Montering, gjutning och ballast
**Förberedelse och provpassning**
1. Skriv ut, mät sensorerna med skjutmått, jämför med avsnitt 5 och prova torrt. Prova också fogarna tapp/hylsa och benens glidspår.
2. Skruva fast benen (M2.5×6) med en bricka på glidfoten. Dra åt och skruva ut kvarts varv så att benet kan glida. Skruvarna går direkt in i de utskrivna pilothålen (2,1 mm).

**Montering av givare**
3. **Ultraljud:** stryk marin tätningsmassa (AllisWay) under flänsen och på gängan. Stick sensorn utifrån genom Ø20-hålet med kabeln först (kontakten passerar). Skruva på muttern på insidan (nås genom den öppna kanten) och torka bort massa från membranet.
4. **Tryckgivare** (i topplocket, innan locket sätts på): stryk tätningsmassa i gängan och i hålet. Stick in givaren inifrån, med porten först, genom blocket tills gängspetsen ligger i nivå med gallrets golv (4 mm innanför ytan). Håll den fast med lite epoxi eller tejp tills gjutningen.
5. **Kabelförskruvning och öga:** montera förskruvningen med mutter i sexkantsfickan och ögonskruven med mutter i den sexkantiga fickan (glöm inte låsning, t.ex. gänglås). CAT5e dras in genom förskruvningen utifrån, innan du drar åt.

**Fogar och kablage**
6. Limma ihop bottendelen och kroppen med epoxi i fogen (tapp i hylsa), orienterade efter markeringen vid 180° och skruvhålens ojämna delning. Sätt fast med M2.5×4 medan det härdar. Topplocket limmas på sist (punkt 11).
7. Dra ultraljudets kabel upp genom kabelröret (Ø21 mm) och ut i kroppens topp. Dra CAT5e ned till samma höjd.
8. Löd ihop ultraljud (VCC/GND/RX/TX) och tryckgivare (VCC/GND/signal) med CAT5e. VCC och GND delas, så det blir fem ledare (VCC, GND, ultraljud RX, ultraljud TX, tryck-signal) av CAT5e:s åtta. Dubblera VCC/GND på flera ledare. Använd krympslang och märk ledarna. Löd medan topplocket hålls ovanför kroppen, och lägg splitsarna i lockets hålrum.
9. Sätt tejp över kabelrörets topp och runt kablarna så att kulorna inte hamnar i kabelkanalen.

**Ballast och epoxi**
10. Häll i **stålkulor** (väg upp, se tabellen) i ringkammaren. De hamnar i den nedre delen av botten, där tyngdpunkten ska ligga.
11. Sätt på topplocket (lim + skruvar). Resten av insidan ska gjutas med epoxi uppifrån genom **gjuthålet** (Ø9), med proben stående rätt upp. Luften går ut genom **ventilhålet** (Ø3,5), som ligger på samma höjd som taket. Gjut sakta och knacka ut luftbubblor. Använd **tunn epoxi** (laminer-/gjuthartstyp) så att den flyter genom kulorna.
12. **Värmeutveckling:** ~0,9 liter epoxi i en gjutning kan bli så varm att PETG mjuknar (~75 °C) och sprickor kan uppstå. Använd **långsam härdare** (pot life ≥ 2 h) och gjut i omgångar à ~250–300 ml med härdning emellan, eller gjut utomhus/svalt. Bubblor kan fastna i mutterfickornas tak. Knacka eller använd vakuum om möjligt.
13. Täta i slutet runt förskruvningen och ögonskruven med tätningsmassa. Prova täthet och funktion i en vattenfylld hink innan hålet.

**Så mycket ballast behövs (beräknat ur modellen, se `massa_utskrift.txt`)**
Utskrivet cirka 0,5 kg, TPU-ben 23 g och sensorer/hårdvara cirka 0,17 kg. Hålrummet är cirka 0,95 liter. Proben undantränger cirka 1,33 liter vatten (1,39 kg inklusive skidor och ben).

| Variant | Total massa | Stålkulor | Epoxi | Netto i vatten | Tyngdpunkt över sensorytan |
|---|---|---|---|---|---|
| **A: bara epoxi** | 1,72 kg | – | 0,92 liter (≈1,06 kg) | +0,34 kg | ≈107 mm (mitten) |
| **B: kulor + epoxi** | 2,19 kg | 0,55 kg (kulor i botten) | 0,85 liter | +0,80 kg | ≈89 mm |
| **C: lättviktsepoxi** (rek. för ~1,9 kg) | 1,90 kg | 0,55 kg | 0,26 liter epoxi + 0,6 liter epoxi med glasbubblor (densitet ~0,65) | +0,51 kg | ≈87 mm |
| **D: kulor 0,30 kg + glasbubblor** | 1,66 kg | 0,30 kg | 0,24 liter + 0,64 liter glasbubblor | +0,27 kg | ≈93 mm |

- Ballastblandning: stålkulor ~62 vol-% (bulk) + epoxi ≈ 5,3 g/cm³. Mutterfyllning (M-muttrar) blir lättare, ~60 % av det. Bly går att använda men stålkulor är enklare och säkrare.
- Den nedersta ringkammaren (upp till Z≈40 mm) rymmer ~124 cm³, så 0,55 kg kulor fyller bara botten. Resten av kroppen kan fyllas med epoxi eller lättviktsepoxi. Skumbitar flyter upp i flytande epoxi och måste i så fall spännas fast.
- **1 kg totalt går inte.** Kroppen undantränger ~1,33 liter vatten, så en prob på 1,0 kg flyter, och bara epoxin i hålrummet väger redan ~1,06 kg. Minst ~1,5–1,7 kg krävs för att sjunka, och jag rekommenderar ~1,7–1,9 kg (netto +0,3–0,5 kg i vatten) för att linan ska hållas sträckt.
- Kabelröret sitter 20 mm från axeln. Det ger en tyngdpunkt som ligger ungefär 1 mm vid sidan om axeln (grov uppskattning), så proben hänger i praktiken rakt.

## 5. ANTAGNA sensormått – verifiera!
| Mått | Värde i modellen | Källa / status |
|---|---|---|
| Ultraljud gänga | M19×1,5 | DYP L08-datablad V3.0 (L08B50TW), sid 3. Antas gälla V2.0. |
| Ultraljud mutter | Ø28 ±0,5 mm | Samma datablad |
| Ultraljud ytdiameter | Ø19 ±0,2 mm | Samma datablad |
| Ultraljud total längd | 34 ±0,5 mm | Samma datablad |
| Hål i plattan | Ø20 mm (rek. Ø19,5–22), plåt 1–5 mm | Databladets monteringsrekommendation. Modellen har 4 mm. |
| Kabel | Ø4 mm, 500 mm, HY2.0-kontakt | Samma datablad |
| **Antagande V2 = V3** | Okänt | Inget datablad för V2.0 hittades. Annonsernas "14×10×3 cm" är förpackningen, inte givaren. Chassit kan skilja mellan versionerna. **Mät!** |
| Tryckgivare gänga | G1/4" (Ø13,16 mm), gänglängd 11 mm | Standard, men gänglängden är **antagen** |
| Tryckgivare sexkant | **AF 24 mm (antagen, 22–27)** | Fydun-annonsen anger bara G1/4" och 74 g ("size as shown in picture"). Antagen från jämförbara givare (t.ex. Sensors One 17.620G: Ø23,5 × 60 mm, TE AST4100: Ø22,2 mm). |
| Tryckgivare kropp / längd | Ø25 mm, 60 mm utan kabel | **Antagna.** Provpassad även för AF27/Ø28/66 mm: går i princip (0,6 mm in i taket). |
| Hål för G1/4-gängan | Ø13,66 mm | G1/4-ytterdiameter + 0,5 mm |
| M12-förskruvningens mutter | 17 mm AF-ficka | **Antagen** (15–16 mm AF + spel) |
| M6-mutter | 10 mm AF, 5,5 mm ficka | Standard (ISO 4032: 10 mm AF, 5,2 mm) |
| Ögonskruv | M6 DIN 580, skaft 10 mm | Standardmått |

När du mätt: ändra `US_*`, `PS_*`, `GLAND_*` och `EYE_*` i parameterblocket högst upp i `lod.py` och kör `./bygg_allt.sh`.

## 6. Kontroller som gjorts
- **Nät:** alla fyra STL är slutna (vattentäta nät), konsekvent orienterade och består av en enda kropp (trimesh `is_watertight`, `is_winding_consistent`, `is_volume`).
- **Byggvolym:** största måttet är 159 mm (bottendelen), alltså långt under 256 mm.
- **Passning:** de antagna sensorerna kolliderar inte med topplock eller botten (`check_fit.py`). Den större varianten av tryckgivaren (AF27, Ø28, 66 mm) överlappar taket med ~0,6 mm (10 mm³). Det är gränsfall, och blir givaren ännu större måste `LEN_TOP` ökas.
- **Överhäng:** utskriftsanalysen (`check_fit.py`) visar bara små hyllor (<~60 mm²). Resten är bro Ø32 mm (ultraljudets tak).
- Förhandsbilder: `bild_monterad.png` (i Ø150-hål), `bild_sprang.png`, `bild_genomskarning*.png`, `bild_givare_narbild.png`, `bild_botten_narbild.png`, `bild_topp_narbild.png` och längssnitt i `snitt_kontroll.png`.

## 7. Kända risker och öppna frågor
1. **Massa:** 1 kg är fysiskt omöjligt, se ovan. Med 1,7–1,9 kg bör vinschen räknas om med cirka 2,5 kg i värsta fall (prob + kabel).
2. **Sensormått** är antagna (avsnitt 5). Särskilt tryckgivarens sexkant och längd avgör om blocket och gallret passar.
3. **Ögonlasten** är inte provad. Lasten går genom en 4,5 mm bro av PETG i taket (lager parallella med plåten) och vidare via limfogen och gjutningen. Gör ett dragprov (t.ex. 10 kg) innan du hänger proben i en vinsch.
4. **Ledernas fas:** kroppens tapp har en 45°-fas för att kunna skrivas ut utan support. Mot hylsans plana kant blir det ett litet kilformat gap, som fylls av lim/gjutning.
5. **Gjuttemperaturen** kan skada PETG (se punkt 12).
6. **Tryckgivarens läge** är i topplocket, inte långt ned, så att kroppen inte behövde ritas om. Vattennivån får korrigeras för porthöjden.
7. **Skidspetsarna** är platta Ø12 mm och kan sjunka i löst grus. Större fötter är enkla att lägga till om det blir ett problem.
8. **Ø127-hål (5"):** benen plattas ut ~10,4 mm, och glidspåret är dimensionerat för det. Kontrollera att TPU-benen (68D) inte känns för hårda.
9. **Mjukvaruberoende:** miljön ligger i `.venv-cq/` (kan återskapas: `python3 -m venv --system-site-packages .venv-cq && .venv-cq/bin/pip install cadquery`).

## 8. Filer
- `lod.py` – parametrisk modell och STL-export
- `assembly_mesh.py`, `render_sections.py`, `render3d.py` – bilder
- `check_stl.py`, `check_fit.py`, `massa.py` – kontroller, passning, överhäng och ballast (`massa_utskrift.txt`)
- `bygg_allt.sh` – kör allt

## 9. Källor för sensormåtten
- DYP L08-serien, datablad V3.0 (mekanisk ritning, hålrekommendation): https://evelta.com/content/datasheets/DYP-L08-L08B-V3.0.pdf
- DWIN L08-V1.0 (blindzon 8 cm, 25°): https://dwsensor.com/datasheets/DWIN-L08-V1.0-datasheet.pdf
- Fydun G1/4"-givare 0–100 PSI (annons, bara 74 g och G1/4"): https://www.amazon.de/dp/B081L7HZRW
- Jämförbara givare för antagna mått: https://www.sensorsone.com/17-620g-low-cost-heavy-duty-oem-hydraulic-pressure-sensor/ och https://www.te.com/en/product-CAT-PTT0041.html
