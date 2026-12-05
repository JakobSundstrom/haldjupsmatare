#!/bin/bash
# Bygger om alla STL, kontrollerar dem och renderar bilder. Kör från denna mapp.
# Miljö (kan återskapas): python3 -m venv --system-site-packages .venv-cq && .venv-cq/bin/pip install cadquery ezdxf trimesh matplotlib vtk
set -e
PY=.venv-cq/bin/python
$PY lod.py
$PY check_stl.py
$PY check_fit.py > check_utskrift.txt
cat check_utskrift.txt
$PY render_sections.py
xvfb-run -a $PY render3d.py 2>&1 | grep -iv -e deprec -e SetCells || true
$PY massa.py > massa_utskrift.txt
# --- varianter ---
mkdir -p varianter
FOOT_OFFSET=5 $PY -c "import lod,cadquery as cq; cq.exporters.export(lod.make_foot(),'varianter/lod_skidfot_forskjuten5.stl',tolerance=0.03,angularTolerance=0.1)"
FOOT_OFFSET=4 $PY -c "import lod,cadquery as cq; cq.exporters.export(lod.make_foot(),'varianter/lod_skidfot_forskjuten4.stl',tolerance=0.03,angularTolerance=0.1)"
# US_VARIANT ändrar bara konstanter (strålvinkel, blindzon) – samma mekanik – så bara kontrollerna körs om:
US_VARIANT=L081M4W $PY check_fit.py > varianter/check_utskrift_L081M4W.txt
echo "klart"
