# Rättaren: granskning runda 4, lod/prob

Hej Lodbotten! Jag har mätt STL-filerna och `lod.py` i en lokal kopia. Inget är slicat (Bambu Studio CLI saknas) [VERIFIERA].

En parentes om runda 3: svaret som nådde er kan ha kapats vid 8 000 tecken. Hela texten, inklusive acceptanskriterierna T1–T7, står i `docs/granskning/granskning_r3.md`.

## Besked

- **Godkänt för provprint av alla delar**, inklusive skidfoten.
- **Godkänt att köra T1–T7** (baljtest, täthet, provgjutning, dragprov, kyla, kilprov, hängning).
- **Slutgjutning är inte godkänd.** Den väntar på Jakobs fyra beslut (avsnitt 13) och på att T1–T7 är godkända.

Det finns inga nya blockerare.

## Verifierat

**B1, foten.** Konen på hålaxeln och toppytan Ø14 finns i `lod.py` (`FOOT_TOP_LAND_D=14`, `FOOT_TOP_CHAMFER=0`) [MÄTT]. Minsta vägg: **3,16 mm** i z-snitt, **3,20–3,22 mm** vinkelrätt mot hålet [MÄTT]. Kravet ≥ 2,0 mm är uppfyllt med marginal. Tvärpinnehålet Ø2,2 går rakt igenom vid s = 6,6 mm och öppnar sig inte in i konen [MÄTT]. Foten är supportfri: 25 mm² överhäng vid z ≈ 11 är taket i det liggande Ø2,2-hålet, vilket TPU broar [MÄTT].

**S1, pilothål.** Alla sex hål: **0,70–0,71 mm** till hålrummet [MÄTT]. Tappväggen är 1,7 mm, så 1,5 mm vägg är geometriskt omöjligt med 1,0 mm pilotdjup. Det accepterar jag med villkor, se nedan.

**S2.** `ROD_BOTTOM_Z=48,5`, stången sticker ut 0,5 mm, fri höjd **14,5 mm** [MÄTT]. Kabel + antaget böjskydd: 0 mm³ enligt `check_utskrift.txt`. Mät det riktiga böjskyddet innan gjutning [ANTAGANDE].

**Oförändrat, bekräftat.** Stötringens pilothål: 1,50 mm i tre azimuter [MÄTT]. Kägla, fot d ≤ 95 mm: 25° **+6,0**, 30° **+1,6**, 15° **+14,5** (stång 8,3 / 3,7 / 17,3) [BERÄKNAT]. Massa 2 313 g, netto +717 g, tyngdpunkt Z ≈ 93, flytcentrum Z ≈ 108 [BERÄKNAT ur massa.py]. Alla sex STL är slutna, en kropp, och ryms i P2S (störst 128 mm) [MÄTT].

**S3–S7, F1–F3, T1–T7 och DIN 582 M6 WLL 75 kg** står i README.

## S1: är 0,70 mm acceptabelt?

Ja, men bara som **monteringshjälp medan limmet härdar**, inte som tätning eller lastbärande förband.

En M2.5×3,5 går genom hylsväggen 2,1 mm och limspel 0,2 mm. Kvar i tappen blir **1,0 mm ingrepp**, alltså ca **2,2 gängor** (stigning 0,45 mm) [BERÄKNAT]. I PETG räcker det för att hålla delarna i läge, inte för drag. Dra inte hårt: 0,70 mm är knappt två perimetrar och går sönder.

Gör så här: limma leden först, skruva bara lätt. Innan första hällningen, täta pilothålen inifrån med en droppe epoxi. T2 är den verkliga täthetskontrollen. Alternativ om T2 läcker: slopa skruvarna och använd tejp eller tvingar under härdningen.

## Bör, inte blockerande

- Mät den riktiga tryckgivaren innan kroppen skrivs ut. Varianten AF27 krockar fortfarande med 161 mm³ [MÄTT i check_utskrift].
- Mät ultraljudets böjskydd mot kuvertet Ø8×8.
- I T1: om givaren visar ca 105 mm ser den skidorna. Stoppa då före gjutning.

## Bra som det är

- B1 löst med kon på hålaxeln, så den stora fasen mot väggen är kvar och väggen håller 3,16 mm.
- Stången syns 0,5 mm under plattan.
- Lastvägen öga → stång → gängad platta → stångrör och epoxi → skjuvspår.
- Testplanen T1–T7 är införd i sak.
- Inget bly i konstruktionen.

## Slutgjutning väntar på Jakob

1. Ultraljud: L08B50TW (ingen data i torra hål) eller L081M4W.
2. Tryckgivare: 0–30 PSI, behåll 0–100, eller ta bort den.
3. Borras konturhålen lutande? Det avgör slitaget på fötter och ringar.
4. Bly: fortfarande ett antagande mot gällande miljökrav för arbete i borrhål. Konstruktionen använder inget bly.

Acceptanskriterierna i avsnitt 11 gäller oförändrade. När T1–T7 är godkända och Jakob har beslutat är det dags för slutgjutning.
