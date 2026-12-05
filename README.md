# Borehole depth probe (lod)

A “dumb”, epoxy-potted probe (the *lod*) for a portable hole-depth meter. It is lowered into blast holes used in open-pit contour drilling — typically about 150 mm in diameter (also 127 mm) and about 15–16 m deep, dry or water-filled, sometimes with gravel or sediment at the bottom.

The probe carries sensors and cable only; there is no electronics inside. It hangs from a winch with a measuring wheel. Intended measurements:

- **Bottom contact** — three stainless-steel skids; slack in the line is visible on the winch
- **Water level** — a pressure sensor (exact model still open)
- **Sediment / bottom check** — a downward ultrasonic ranger (**DYP-L08B50TW**, 8 cm blanking distance)

The printed PETG shell (Ø90 × 220 mm, split into top, body and bottom) is not relied on for sealing at depth; the interior is meant to be filled with epoxy after tests pass. Skid feet and support rings are TPU. The load path is a **DIN 582 M6 eye nut**, a lock nut, and a threaded steel anchor plate on an M6 stainless rod.

Mass is about **2.3 kg** (2 313 g in the baseline epoxy-fill case; net **+717 g** in water).

## Status (as of 4 December 2026)

- Design **round 4**. After four review rounds the probe was approved for **test-printing all parts** and for tests T1–T7 (fit, watertightness, pull test, and related checks).
- **Final epoxy potting is not approved** until open design decisions are settled and those tests pass.
- All printed parts fit a Bambu Lab P2S (0.4 mm nozzle) and are oriented to print without supports.

Open decisions (final potting waits on these):

1. Keep the DYP-L08B50TW, or buy a DYP-L081M4W (RS485, 15°).
2. Pressure sensor: 0–30 PSI, 0–100 PSI, or none.
3. Whether the holes are drilled inclined (wear on skids and rings).
4. Lead — the design contains none; confirm against applicable borehole environmental rules.

## Build

From `cad/`, with a CadQuery environment:

```bash
python3 -m venv --system-site-packages .venv-cq
.venv-cq/bin/pip install cadquery ezdxf trimesh matplotlib vtk
./bygg_allt.sh
```

`cad/bygg_allt.sh` rebuilds the STLs, runs fit/mass checks, and renders the images. `.venv-cq` is not in the repo.

## What’s in the repo

| Path | Contents |
|---|---|
| [`cad/`](cad/) | Current CadQuery model (`lod.py`), STLs, DXF for the anchor plate, renderings |
| [`cad/arkiv/`](cad/arkiv/) | Earlier rounds (`v1/` still has the spring legs later replaced by steel skids) |
| [`cad/varianter/`](cad/varianter/) | Foot-offset and L081M4W check variants of the current round |
| [`konceptskiss.png`](konceptskiss.png) | Historical v1 concept sketch (spring legs, ~1 kg ballast) — not the current geometry |
| [`cad/bild_monterad.png`](cad/bild_monterad.png) | Current assembled geometry |
| [`kopplingsschema.png`](kopplingsschema.png) | Wiring sketch for the topside electronics (not inside the probe) |
| [`docs/granskning/`](docs/granskning/) | Design reviews from rounds 1–4 |

![Assembled probe (current geometry)](cad/bild_monterad.png)

![Exploded view](cad/bild_sprang.png)

See [`cad/README.md`](cad/README.md) for print settings, assembly, the test plan, and open decisions.

## Datasheets

Manufacturer PDFs are not stored in this repository. Official product pages:

- **DYP-L08B50TW** (and the L081M4W option) — Shenzhen Dianyingpu, [L08 underwater ranging sensor](https://www.dypcn.com/ultrasonic-underwater-ranging-sensor-product/)
- **DWIN L08-V1.0** (same L08 family, UART/RS485 variants) — [product page](https://dwsensor.com/products/underwater/l08-v1-0/) and [datasheet index](https://dwsensor.com/datasheets/)
