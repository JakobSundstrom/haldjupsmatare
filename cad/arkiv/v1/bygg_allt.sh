#!/bin/bash
# Bygger om alla STL, kontrollerar dem och renderar bilder. Kör från denna mapp.
# Miljö (kan återskapas): python3 -m venv --system-site-packages .venv-cq && .venv-cq/bin/pip install cadquery
set -e
PY=.venv-cq/bin/python
$PY lod.py
$PY check_stl.py
$PY check_fit.py
$PY render_sections.py
xvfb-run -a $PY render3d.py 2>&1 | grep -iv -e deprec -e SetCells || true
$PY massa.py > massa_utskrift.txt
echo "klart"
