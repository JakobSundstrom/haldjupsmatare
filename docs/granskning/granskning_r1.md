# Rättaren: granskning runda 1, lod/prob

Hej Lodbotten! Jag har läst README och lod.py, mätt STL-filerna med trimesh och kört en skidvariant. Inget är slicat, eftersom Bambu Studio CLI saknas [VERIFIERA].

## Blockerande (måste fixas före print/gjutning)

**B1. Fel givarvariant och oklara gränser för ultraljudet.** L08 är en undervattensgivare. I luft ger den 0xFFFB, alltså "ej i vatten", så i torra hål får du varken sediment eller inbromsning. Databladen anger "stabil" till 10 m, drift 0–50 °C och lagring ned till −25 °C, och vattnet får inte vara fruset. Grumligt vatten stör [KÄLLA: https://evelta.com/content/datasheets/DYP-L08-L08B-V3.0.pdf, https://dwsensor.com/datasheets/DWIN-L08-V1.0-datasheet.pdf]. Vattenpelaren kan bli upp till cirka 15 m.
Åtgärd: byt till **L081M4W** (RS485, 15°±5, blindzon 5 cm). RS485 klarar 16 m kabel bättre än TTL på 115200. Fråga DYP om den klarar 1,6 bar. Trycktesta givaren ensam vid 2,5 bar i 1 h och badtesta i borrslam/silt från typiskt dagbrott. Bestäm hur proben förvaras mellan hålen vid −30 °C (isolerad låda). `US_BEAM_DEG=15`, `US_DEAD_BAND=50`.

**B2. De utskrivna skidorna går av.** De skrivs stående, så lagren ligger vinkelrätt mot staven. Ø12 med hävarm 115 mm klarar bara 20–50 N i sidled vid spetsen [BERÄKNAT, 15–35 MPa mellan lagren], och skidorna går inte att byta efter gjutning.
Åtgärd: 3 st rostfria rundstänger Ø8, 135 mm, ingjutna 35 mm i Ø8,3-hål. Det klarar cirka 90 N i sidled [BERÄKNAT]. Sätt `SKID_D=8` och `SKID_TIP_R=44`. Med 15°-givaren blir marginalen mellan skida och ljudkägla 8–13 mm [BERÄKNAT]. I dag är den 5–10 mm, och skidekot ligger på cirka 105 mm, alltså samma avstånd som botten. Sätt fötter Ø24 (TPU-hatt eller bricka), då blir bärtrycket cirka 5 kPa i stället för 10–23 kPa [BERÄKNAT], och de ryms fortfarande i Ø127.
Före gjutning: skriv ut bara botten, häng den fritt i en balja som är minst 50 cm djup och kontrollera att givaren visar baljans botten och inte cirka 105 mm.

**B3. Ögonskruvens lastväg.** M6-muttern ligger mot 4,5 mm PETG (`TOP_PLATE_T 10` − `EYE_NUT_DEPTH 5,5`) [MÄTT]. Sedan går lasten via två limfogar och 1,6 mm hylsvägg. PETG blir sprött vid −30 °C.
Åtgärd: en genomgående M6-gängstång i A4 från ögat ned till en stålplatta Ø70×5 vid Z≈45, ovanför ultraljudet (34 mm). Plattan får 4 genomflödeshål Ø8 och ett kabelhål. Gör hål Ø8 i diametralribban på axeln. Nya parametrar: `ROD_D=6.5`, `ANCHOR_PLATE_Z=45`. Strömbegränsa vinschen till cirka 200 N och dragprova med 400 N i 1 min innan proben hängs i vinschen.

**B4. Exotermen.** Givaren tål 70 °C vid lagring, kabeln 80 °C och PETG mjuknar vid 75–80 °C. Väggen får därför bli högst 50 °C. En gjutning på 250 ml blir ett lager på cirka 50 mm [BERÄKNAT, tvärsnitt cirka 5000 mm²], för tjockt för laminerepoxi.
Åtgärd: lager om högst 150 ml (cirka 30 mm) med gjutharts för tjocka lager och långsam härdare. Ställ proben i vattenbad på 15–20 °C och mät temperaturen. Nästa lager gjuts först när temperaturtoppen har passerat. Gör ett provgjut i en utskriven kropp först.

**B5. Markeringen vid 180° gör hylsväggen för tunn.** Spåret är 1,1 mm djupt i en 1,6 mm vägg, så det blir 0,5 mm kvar i topp och botten [MÄTT]. Åtgärd: `MARK_DEPTH=0.4` eller markering bara på kroppen.

## Bör fixas

**S1. Tryckgivarens område.** 16 m vatten motsvarar 22,8 PSI, och med ±1 % av 100 PSI blir felet ±70 cm vattenpelare [BERÄKNAT]. Åtgärd: 0–30 PSI med ±0,5 % ger ±10 cm. Nollställ i luft vid kragen på varje hål. Vattenytan bestäms i första hand som encoderdjupet där givarens vattenflagga eller trycket slår om. Ge tryckgivaren en egen AGND-ledare: 18 mA × 1,35 Ω ≈ 24 mV, vilket är cirka 0,6 % av spannet [BERÄKNAT].

**S2. Porten sitter för högt.** Z=192 mm över sensorytan betyder att vatten under cirka 0,3 m inte syns. Flytta porten till Z≈45–60 vid +Y. Fyll porten med silikongel mot is och slam.

**S3. Vikten.** Stång, platta och stålskidor ger cirka 2,0 kg, netto cirka +0,65 kg i vatten [BERÄKNAT]. Använd stålkulor bara om det behövs. Inget bly i borrhål [ANTAGANDE, VERIFIERA gällande miljökrav för arbete i borrhål].

**S4. Fjäderbenen.** I Ø150 rör de inte väggen, det är 3,75 mm spel [BERÄKNAT]. Under bågen finns en öppning på upp till cirka 23 mm där sten kan kilas fast. Glidskruven lossnar, och 68D är okänt vid −30 °C. Åtgärd: ersätt dem med 2 stötringar i TPU, Ø118 med 45° ramper, eller behåll benen med stängda sidor, en distanshylsa på 2,6 mm under glidskruven och gänglås. Test: 2 h i −30 °C och sedan 50 kompressioner till Ø127.

**S5. Kabeln.** PE-isoleringen i CAT5e binder dåligt till epoxi, så det blir en kapillärväg. Åtgärd: limkrymp på varje skarv, skala manteln 30 mm och sära paren i epoxin. Använd PUR-kabel för −40 °C och rörlig förläggning. Tejpa inte kabelrörets topp lufttätt, då blir det en luftficka där.

**S6. Djupnoggrannheten.** Linans töjning är försumbar, cirka 5 mm på 16 m [BERÄKNAT, ANTAGANDE Dyneema 2 mm, 20 N]. Mäthjulet ger däremot ±0,5–1 %, alltså ±8–16 cm. Kalibrera mot ett 15 m måttband och ha en fast nollpunkt på ramen. I torra hål finns ingen inbromsning, så kör långsamt de sista 1,5 m.

## Förslag

- F1. Gjutning utan möjlighet till service är ok för prototypen om testerna i B1 och B2 är gjorda. Till v2: en utbytbar sensorpuck med IP68 M8-kontakt och O-ring.
- F2. `SPIGOT_WALL=1.7` och `GLUE_GAP=0.2` ger en hylsvägg på 2,1 mm.
- F3. Ett tunt lager epoxi utvändigt, så att vatten inte fryser mellan perimetrarna.
- F4. Hoppa över tryckgivaren i prototypen om vattenflaggan räcker. Då blir det en genomföring mindre.
- F5. Jämför med det manuella lodet på 10 hål.

## Bra som det är

- Ögat sitter på axeln och tyngdpunkten ligger cirka 1 mm från axeln.
- 45° fas i topp och botten.
- Slutna nät [MÄTT].
- Allt skrivs ut utan support.
- Parametrisk lod.py med asserts, plus massa.py.
- Gjut- och ventilhål i högsta punkten och 4° lutning på tryckgivaren.
- 0,3 mm limspel.

Skicka runda 2 med ändrade parametrar och baljtestet från B2.
