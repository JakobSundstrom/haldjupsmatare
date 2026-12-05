import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

fig, ax = plt.subplots(figsize=(16, 10), dpi=130)
ax.set_xlim(0, 160); ax.set_ylim(-8, 100); ax.axis("off")
LW = 2.2

def box(x, y, w, h, title, fc):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.6", fc=fc, ec="black", lw=1.8))
    ax.text(x + w/2, y + h + 1.8, title, ha="center", va="bottom", fontsize=13, weight="bold")

def line(xs, ys, c="black", lw=LW, ls="-"):
    ax.plot(xs, ys, color=c, lw=lw, ls=ls, solid_capstyle="round", zorder=2)

def dot(x, y): ax.plot(x, y, "o", color="black", ms=6, zorder=5)

def res_v(x, y1, y2, label):  # vertical resistor from y1 (top) to y2 (bottom)
    L = y1 - y2; z = 0.25*L
    line([x, x], [y1, y1 - z]); line([x, x], [y2 + z, y2])
    n = 6; ys = np.linspace(y1 - z, y2 + z, 2*n + 1)
    xs = [x] + [x + (1.4 if i % 2 else -1.4) for i in range(1, 2*n)] + [x]
    line(xs, ys, lw=1.8)
    ax.text(x + 2.2, (y1 + y2)/2, label, va="center", fontsize=10.5)

def res_h(x1, x2, y, label):
    L = x2 - x1; z = 0.25*L
    line([x1, x1 + z], [y, y]); line([x2 - z, x2], [y, y])
    n = 6; xs = np.linspace(x1 + z, x2 - z, 2*n + 1)
    ys = [y] + [y + (1.4 if i % 2 else -1.4) for i in range(1, 2*n)] + [y]
    line(xs, ys, lw=1.8)
    ax.text((x1 + x2)/2, y + 2.4, label, ha="center", fontsize=10.5)

def cap_v(x, ytop, ybot, label, pol=False):
    m = (ytop + ybot)/2
    line([x, x], [ytop, m + 0.8]); line([x, x], [m - 0.8, ybot])
    line([x - 2.2, x + 2.2], [m + 0.8, m + 0.8], lw=2.6)
    line([x - 2.2, x + 2.2], [m - 0.8, m - 0.8], lw=2.6)
    if pol: ax.text(x - 3.6, m + 1.2, "+", fontsize=11, weight="bold")
    ax.text(x + 2.8, m, label, va="center", fontsize=10)

def gnd(x, y):
    line([x, x], [y, y - 1.5])
    for i, w in enumerate([2.2, 1.4, 0.6]):
        line([x - w, x + w], [y - 1.5 - i*0.8]*2, lw=1.8)

# colours
BLUE, WBLUE = "#1f5fd6", "#7fa6ee"
BROWN, WBROWN = "#7a4a1e", "#c49a6c"
ORANGE, WORANGE = "#f07d00", "#f7bd7a"
GREEN, WGREEN = "#1a9a3a", "#86d39a"

# rows
Y5, YG, YSIG, YSG, YTX, YRX = 84, 78, 62, 56, 36, 12

# ESP32 box
box(3, 6, 22, 86, "ESP32-S3", "#e8eef9")
pins = [(Y5, "5V"), (YG, "GND"), (YSIG - 10, "GPIO4 (ADC1)"), (YTX - 8, "GPIO18 (RX1)"), (YRX, "GPIO17 (TX1)")]
for y, t in pins:
    ax.text(24, y, t, ha="right", va="center", fontsize=11, family="DejaVu Sans Mono")

# Probe box
box(118, 6, 38, 86, "PROB (i vatten)", "#e9f6ee")
box(132, 52, 21, 34, "", "#fff6e5")
ax.text(142.5, 82, "Tryckgivare\nFydun 0–100 PSI\n0,5–4,5 V", ha="center", va="top", fontsize=10, weight="bold")
box(132, 8, 21, 30, "", "#eef3ff")
ax.text(142.5, 36, "Ultraljud\nDYP-L08B50TW", ha="center", va="top", fontsize=10, weight="bold")
for y, t in [(70, "VCC"), (64, "GND"), (YSIG - 4, "OUT")]:
    ax.text(133.5, y, t, va="center", fontsize=9.5, family="DejaVu Sans Mono")
for y, t in [(28, "VCC röd"), (24, "GND svart"), (18, "TX vit"), (YRX, "RX gul")]:
    ax.text(133.5, y, t, va="center", fontsize=9.5, family="DejaVu Sans Mono")

# Cable region
ax.add_patch(Rectangle((74, 8), 34, 84, fc="#f3f3f3", ec="#999", lw=1.2, ls="--"))
ax.text(91, 94, "CAT5e (5 m prototyp, senare 15 m)", ha="center", fontsize=12, weight="bold")

def pair(y, c1, c2, l1, l2):
    line([74, 108], [y, y], c=c1, lw=3.2)
    ax.text(91, y + 1.2, l1, ha="center", fontsize=9, color=c1 if c1 not in (WBLUE, WBROWN, WORANGE, WGREEN) else "black")

# ---- 5V ----
line([25, 74], [Y5, Y5]); line([74, 108], [Y5, Y5], c=BLUE, lw=3.2)
line([74, 108], [Y5 + 2.2, Y5 + 2.2], c=WBLUE, lw=3.2)
ax.text(91, Y5 + 3.6, "blå + vit/blå = +5 V", ha="center", fontsize=9.5)
line([74, 74], [Y5, Y5 + 2.2]); line([108, 108], [Y5, Y5 + 2.2])
line([108, 128], [Y5, Y5]); dot(128, Y5)
line([128, 128], [Y5, 70]); line([128, 132], [70, 70])        # to pressure VCC
line([128, 128], [70, 28]); line([128, 132], [28, 28])        # to US VCC
# ---- GND ----
line([25, 74], [YG, YG]); line([74, 108], [YG, YG], c=BROWN, lw=3.2)
line([74, 108], [YG - 2.2, YG - 2.2], c=WBROWN, lw=3.2)
ax.text(91, YG - 5, "brun + vit/brun = GND", ha="center", fontsize=9.5)
line([74, 74], [YG, YG - 2.2]); line([108, 108], [YG, YG - 2.2])
line([108, 125], [YG, YG]); dot(125, YG)
line([125, 125], [YG, 64]); line([125, 132], [64, 64])
line([125, 125], [64, 24]); line([125, 132], [24, 24])
# probe decoupling caps
line([121, 128], [Y5, Y5]); line([121, 125], [YG, YG])
cap_v(121, Y5, YG, "")
ax.text(119.5, 87.5, "100 µF + 100 nF nära givarna", fontsize=8.5, ha="left")
# ---- Pressure signal ----
line([132, 116], [YSIG - 4, YSIG - 4]); line([116, 116], [YSIG - 4, YSIG]); line([116, 108], [YSIG, YSIG])
line([74, 108], [YSIG, YSIG], c=ORANGE, lw=3.2)
ax.text(91, YSIG + 1.3, "orange = tryck-signal", ha="center", fontsize=9.5)
line([74, 108], [YSG, YSG], c=WORANGE, lw=3.2)
ax.text(91, YSG - 3.4, "vit/orange = signal-GND", ha="center", fontsize=9.5)
line([108, 112], [YSG, YSG]); line([112, 112], [YSG, YG - 0.01]); line([112, 125], [YG, YG]) ; dot(112, YG)
line([74, 70], [YSG, YSG]); line([70, 70], [YSG, YG]); dot(70, YG)
# divider at ESP side
line([74, 58], [YSIG, YSIG]); dot(58, YSIG)
res_v(58, YSIG, YSIG - 10, "R1 10 kΩ")
dot(58, YSIG - 10)
res_v(58, YSIG - 10, YSIG - 20, "R2 20 kΩ")
gnd(58, YSIG - 20)
line([58, 25], [YSIG - 10, YSIG - 10])
dot(44, YSIG - 10)
cap_v(44, YSIG - 10, YSIG - 18, "100 nF")
gnd(44, YSIG - 18)
ax.text(30, YSIG - 7.5, "max 3,0 V", fontsize=9.5, color="#b00000")

# ---- Ultrasonic TX -> ESP RX ----
line([132, 116], [18, 18]); line([116, 116], [18, YTX]); line([116, 108], [YTX, YTX])
line([74, 108], [YTX, YTX], c=GREEN, lw=3.2)
ax.text(91, YTX + 1.3, "grön = givare TX (5 V-nivå)", ha="center", fontsize=9.5)
line([74, 58], [YTX, YTX]); dot(58, YTX)
res_v(58, YTX, YTX - 8, "R3 10 kΩ")
dot(58, YTX - 8)
line([58, 25], [YTX - 8, YTX - 8])
res_v(58, YTX - 8, YTX - 16, "R4 20 kΩ")
gnd(58, YTX - 16)

# ---- ESP TX -> Ultrasonic RX ----
line([25, 74], [YRX, YRX])
line([74, 108], [YRX, YRX], c=WGREEN, lw=3.2)
ax.text(91, YRX + 1.4, "vit/grön = ESP TX → givare RX", ha="center", fontsize=9.5)
line([108, 132], [YRX, YRX])

ax.text(3, -6, "Spänningsdelarna sitter vid ESP32-änden. Signal-GND (vit/orange) kopplas till GND i båda ändar.\n"
              "Ultraljud: 115200 baud, 5 V. Tryckgivare: 0,5–4,5 V ⇒ 0,33–3,0 V på GPIO4 efter delaren.",
        fontsize=10.5, va="bottom")
ax.set_title("Håldjupsmätare – kopplingsschema för hinktestet", fontsize=16, weight="bold", loc="left", x=0.02)
plt.savefig("kopplingsschema.png", bbox_inches="tight", facecolor="white")
