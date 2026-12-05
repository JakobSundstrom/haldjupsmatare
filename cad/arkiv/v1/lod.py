#!/usr/bin/env python3
"""
Parametrisk modell: håldjupsmätare ("lod") för konturhål i dagbrott.

Kör:  .venv-cq/bin/python lod.py        -> skriver lod_*.stl i samma mapp
Alla mått i mm. Delarna är modellerade i SIN UTSKRIFTSORIENTERING (z=0 = byggplattan).
`assembly()` placerar ut dem i monteringskoordinater (Z=0 = sensorns yta, Z uppåt, sonden
hänger i Z-axeln) för förhandsbilder.

Axlar/azimut: azimut 0° = +X, 90° = +Y.  Nyckel/markering på alla leder ligger vid 180° (-X).
Kabelgenomföringen sitter vid +X (azimut 0°), tryckgivaren vid +Y (azimut 90°).
"""
import math
import cadquery as cq

# =====================================================================================
# 1. PARAMETRAR
# =====================================================================================
# ---- Hål / kropp ----
HOLE_D        = 150.0   # hålets diameter (obs: även Ø5" = 127 mm hål förekommer)
R_OUT         = 45.0    # kroppens ytterradie (Ø90)
WALL_BODY     = 4.0     # kroppsrörets väggtjocklek (R_IN = 41)
WALL_END      = 5.0     # vägg i topp- och bottendelen (hålrumsradie 40)
R_IN_BODY     = R_OUT - WALL_BODY
R_IN_END      = R_OUT - WALL_END

# ---- Längder (monterat, ändar ej medräknade skidorna) ----
LEN_TOTAL     = 220.0
LEN_TOP       = 50.0    # topplockets längd, kant->nos
LEN_BOTTOM    = 59.0    # bottendelens längd, kant->sensorytan
LEN_BODY      = LEN_TOTAL - LEN_TOP - LEN_BOTTOM   # kropp mellan lederna (=120)

# ---- Leder (spigot/socket) ----
SPIGOT_LEN    = 12.0    # kroppens tapp, längd
SPIGOT_WALL   = 2.1     # tappens väggtjocklek (5 perimetrar à 0,42)
GLUE_GAP      = 0.3     # radiellt limspel tapp/hylsa
SOCKET_DEPTH  = SPIGOT_LEN + 0.5   # hylsans djup (0,5 mm axiellt spel)
R_SPIGOT      = R_IN_BODY + SPIGOT_WALL            # 43.1
R_SOCKET      = R_SPIGOT + GLUE_GAP                # 43.4
JOINT_SCREW_AZ = (0.0, 110.0, 235.0)   # M2.5-hål; ojämn delning = ger unik orientering
JOINT_SCREW_Z  = SPIGOT_LEN / 2.0
M25_PILOT_D   = 2.1     # självgängande M2.5 i PETG
M25_CLEAR_D   = 2.8     # genomgångshål M2.5

# ---- Skidor (bottenstöt) ----
SKID_TIP_TO_FACE = 100.0   # <<< NYCKELMÅTT: avstånd skidspets -> sensorns yta (mm) >>>
SKID_D        = 12.0       # skidans diameter
SKID_ROOT_R   = 33.0       # axelns radie vid roten (z=ROOT_Z_PRINT)
SKID_TIP_R    = 52.0       # axelns radie vid spetsen (skidorna lutar utåt ~9°)
SKID_AZ       = (0.0, 120.0, 240.0)
SKID_ROOT_Z   = 44.0       # (utskriftsz) där axeln startar, inne i konens massiva vägg

# ---- Ultraljudssensor DYP-L08B50TW (ANTAGET från DYP L08-datablad V3.0, sid 3) ----
US_THREAD_D   = 19.0       # M19x1.5 (datablad)
US_NUT_D      = 28.0       # mutter ytterdiameter Ø28±0,5 (datablad)
US_HOLE_D     = 20.0       # hål i bottenplattan (rek. Ø19,5–22 i databladet)
US_PLATE_T    = 4.0        # plattjocklek vid sensorn (rek. 1–5 i databladet)
US_FACE_PROTRUDE = 0.0     # sensorns yta sticker ut så här mycket utanför plattan (0 = i plan)
US_BEAM_DEG   = 25.0       # öppningsvinkel (datablad 25±5°)
US_DEAD_BAND  = 80.0       # blindzon 8 cm

# ---- Tryckgivare, generisk G1/4" 0,5–4,5 V (ANTAGNA mått, inget datablad för Fydun) ----
PS_THREAD_D    = 13.16     # G1/4" ytterdiameter (standard)
PS_THREAD_LEN  = 11.0      # gänglängd (antagen)
PS_HEX_AF      = 24.0      # sexkant (antagen 22–27 mm, mät!)
PS_BODY_D      = 25.0      # kroppens diameter (antagen)
PS_TOTAL_LEN   = 60.0      # total längd utan kabel (antagen)
PS_HOLE_D      = PS_THREAD_D + 0.5      # genomgångshål för gängan
PS_RECESS      = 4.0       # membranet ligger så här långt innanför ytterytan
PS_TILT_DEG    = 4.0       # givarens axel lutar utåt/nedåt (så att luft kan stiga inåt vid gjutning)
PS_AZ          = 90.0      # azimut i topplocket
PS_Z           = 22.0      # axelns höjd över lockets kant vid givarens spets (utskr.z)
PS_BLOCK_Y0    = R_OUT - 13.0       # blockets innerkant y=32: givarens sexkant (börjar y~30) ryms med tolerans för lutningen
PS_BLOCK_HALFW = 20.0
PS_BLOCK_H     = 36.0
PS_GUARD_HALFW = 11.0      # öppning i skyddsgaller, halv bredd (±x)
PS_GUARD_HALFH = 8.0       # halv höjd (±z); måste hålla sig ovanför hylsan (z > SOCKET_DEPTH)
PS_GUARD_BARS  = (-7.5, -2.5, 2.5, 7.5)   # stagens x-position
PS_GUARD_BAR_W = 2.5       # => springor ~2,5 mm

# ---- Topp: kabelgenomföring + lyftöga ----
GLAND_X       = 20.0       # M12-förskruvning sitter excentriskt (+X)
GLAND_HOLE_D  = 12.5       # M12x1,5 genomgångshål
GLAND_NUT_AF  = 17.0       # sexkantsficka (antagen mutter 15–16 mm AF)
GLAND_NUT_DEPTH = 4.0
EYE_HOLE_D    = 6.6        # M6-ögonskruv på axeln (lyftpunkt i linje med tyngdpunkten)
EYE_NUT_AF    = 10.6       # M6-mutter 10 mm AF + spel
EYE_NUT_DEPTH = 5.5
FILL_HOLE_D   = 9.0        # gjuthål (epoxi)
FILL_XY       = (-17.0, 0.0)
VENT_HOLE_D   = 3.5        # ventilationshål (luft ut)
VENT_XY       = (0.0, -17.0)
TOP_PLATE_T   = 10.0       # lockplåt (flat topp) tjocklek
TOP_FLAT_R    = 32.0       # radie på flat topp
TOP_CYL_H     = 37.0       # cylindrisk del av topplocket

# ---- Kroppens kabelrör (osymmetriskt under förskruvningen) ----
TUBE_X        = GLAND_X
TUBE_OD       = 28.0
TUBE_ID       = 21.0

# ---- Fjäderben (TPU) ----
LEG_TIP_D     = 142.5      # spets-till-spets i fritt läge
LEG_T         = 2.4        # bladtjocklek
LEG_W         = 12.0       # bredd
LEG_PAD_R     = R_OUT + 1.0        # fästplatta (radie 46)
LEG_PAD_SIZE  = 16.0
LEG_PAD_RAISE = 1.0
LEG_PAD_PITCH = 83.0       # c-c fäste fast/glid (glidskruven sitter i spårets yttre ände i fritt läge)
LEG_SLOT_TRAVEL = 12.0     # glidspår (Ø127-hål kräver ~10,4 mm, Ø135 ~5,7 mm)
LEG_BUMP_LEN  = 59.0       # längd på bågen
LEG_FOOT_HOLE_X = 8.0
LEG_BUMP_X0   = 16.0

TOP_LEG_AZ    = (30.0, 150.0, 270.0)     # monteringsazimut
BOT_LEG_AZ    = (90.0, 210.0, 330.0)
TOP_LEG_Z_CAP = 20.0       # fäste på topplocket, utskr.z
BOT_LEG_Z_BOT = 20.0       # fäste på bottendelen, utskr.z (från kanten)

# ---- Material ----
RHO_PETG = 1.27   # g/cm3
RHO_TPU  = 1.20
RHO_EPOXY = 1.15
RHO_STEEL = 7.85
SHOT_PACK = 0.62  # volymandel stålkulor (bulk)

# ---- Härledda monteringsmått ----
Z_BOTTOM_RIM = LEN_BOTTOM              # 59
Z_CAP_RIM    = LEN_BOTTOM + LEN_BODY   # 179
BODY_MAIN0   = SPIGOT_LEN
BODY_MAIN1   = SPIGOT_LEN + LEN_BODY
BODY_TOTAL_H = LEN_BODY + 2 * SPIGOT_LEN

# =====================================================================================
# 2. HJÄLPFUNKTIONER
# =====================================================================================
def rev(pts):
    """Rotationsprofil (r,z) kring Z."""
    return cq.Workplane("XZ").polyline(pts).close().revolve(360, (0, 0, 0), (0, 1, 0))

def box(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))

def cyl(d, z0, z1, x=0.0, y=0.0):
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(d / 2.0)
            .extrude(z1 - z0))

def hexprism(af, z0, z1, x=0.0, y=0.0, rot=0.0):
    d = af / math.cos(math.radians(30))
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y)
            .polygon(6, d).extrude(z1 - z0).rotate((x, y, 0), (x, y, 1), rot))

def zrot(wp, az):
    return wp.rotate((0, 0, 0), (0, 0, 1), az)

def line_cyl(d, p0, p1):
    """Cylinder from p0 to p1."""
    a = cq.Vector(*p0); b = cq.Vector(*p1)
    return cq.Workplane("XY").add(cq.Solid.makeCylinder(d / 2.0, (b - a).Length, a, (b - a)))

def pad_with_pilot(z, az, wall_r_in):
    """Fästplatta (16x16, 1 mm hög) + M2.5-pilothål för TPU-benet."""
    s = LEG_PAD_SIZE / 2.0
    pad = box(wall_r_in + 1.5, LEG_PAD_R, -s, s, z - s, z + s)
    return zrot(pad, az)

def pilot_cut(z, az):
    h = line_cyl(M25_PILOT_D, (LEG_PAD_R + 0.5, 0, z), (LEG_PAD_R - 4.0, 0, z))
    return zrot(h, az)

def joint_screw_holes_socket(zc):
    out = None
    for az in JOINT_SCREW_AZ:
        h = zrot(line_cyl(M25_CLEAR_D, (R_SOCKET - 0.5, 0, zc), (R_OUT + 0.5, 0, zc)), az)
        out = h if out is None else out.union(h)
    return out

def joint_pilot_holes_spigot(zc):
    out = None
    for az in JOINT_SCREW_AZ:
        h = zrot(line_cyl(M25_PILOT_D, (R_SPIGOT + 0.3, 0, zc), (R_SPIGOT - 1.8, 0, zc)), az)
        out = h if out is None else out.union(h)
    return out

def mark_at_180(z0, z1):
    """Liten graverad markering vid 180° (-X) på ytterytan."""
    return box(-R_OUT - 0.5, -R_OUT + 0.6, -0.8, 0.8, z0, z1)

# =====================================================================================
# 3. DELAR
# =====================================================================================
def make_top():
    """Topplock i MONTERINGSORIENTERING (z=0 = hylsans kant, nosen uppåt). Exporteras vänd (top_to_print)."""
    zc = TOP_CYL_H
    ztop = LEN_TOP
    zceil = ztop - TOP_PLATE_T
    ceil_r = 28.0
    z_s = zceil - (R_IN_END - ceil_r)         # där inre konen börjar
    assert abs(zc + (R_OUT - TOP_FLAT_R) - ztop) < 1e-9, "konen ska vara 45°: LEN_TOP = TOP_CYL_H + R_OUT - TOP_FLAT_R"
    outer = rev([(0, 0), (R_OUT, 0), (R_OUT, zc), (TOP_FLAT_R, ztop), (0, ztop)])
    # (konen går 45° från R_OUT till TOP_FLAT_R; justera ztop om dessa ändras)
    cav = rev([(0, -1), (R_SOCKET, -1), (R_SOCKET, SOCKET_DEPTH),
               (R_IN_END, SOCKET_DEPTH + (R_SOCKET - R_IN_END)),
               (R_IN_END, z_s), (ceil_r, zceil), (0, zceil)])
    top = outer.cut(cav)

    # --- block för tryckgivaren (+Y) i lockets cylinderdel, tappar fri hylsringen ---
    blk = box(-PS_BLOCK_HALFW, PS_BLOCK_HALFW, PS_BLOCK_Y0, R_OUT + 1, 0, PS_BLOCK_H)
    blk = blk.intersect(outer)
    sock_void = rev([(R_IN_END + 0.6, -1), (R_SOCKET, -1), (R_SOCKET, SOCKET_DEPTH),
                     (R_IN_END + 0.6, SOCKET_DEPTH)])
    blk = blk.cut(sock_void)
    top = top.union(blk)

    # genomgång för givarens G1/4-gänga (lutar utåt/nedåt) + försänkning/galler
    th = math.radians(PS_TILT_DEG)
    d = (0.0, math.cos(th), -math.sin(th))
    y_tip = R_OUT - PS_RECESS                       # 41
    tip = (0.0, y_tip, PS_Z)
    p_in = (tip[0] - d[0] * 18, tip[1] - d[1] * 18, tip[2] - d[2] * 18)
    p_out = (tip[0] + d[0] * 1.5, tip[1] + d[1] * 1.5, tip[2] + d[2] * 1.5)
    ps_hole = line_cyl(PS_HOLE_D, p_in, p_out)
    assert PS_Z - PS_GUARD_HALFH > SOCKET_DEPTH + 0.5, "gallret skulle skära in i hylsan"
    recess = box(-PS_GUARD_HALFW, PS_GUARD_HALFW, y_tip, R_OUT + 3,
                 PS_Z - PS_GUARD_HALFH, PS_Z + PS_GUARD_HALFH)
    bars = None
    for bx in PS_GUARD_BARS:
        b = box(bx - PS_GUARD_BAR_W / 2, bx + PS_GUARD_BAR_W / 2, y_tip - 0.5, R_OUT + 3,
                PS_Z - PS_GUARD_HALFH - 1, PS_Z + PS_GUARD_HALFH + 1).intersect(outer)
        bars = b if bars is None else bars.union(b)
    ps_features_cut = recess
    # utskuret + galler återinsatt (+Y -> rotera 90° runt Z; modellerat längs +Y direkt)
    top = top.cut(ps_features_cut).union(bars).cut(ps_hole)
    if abs(PS_AZ - 90.0) > 1e-6:
        raise ValueError("PS_AZ är hårdkodad till 90° i denna version")

    # --- förskruvning, öga, gjut- & ventilhål ---
    top = top.cut(cyl(GLAND_HOLE_D, zceil - 1, ztop + 1, GLAND_X, 0))
    top = top.cut(hexprism(GLAND_NUT_AF, zceil - 1, zceil + GLAND_NUT_DEPTH, GLAND_X, 0, rot=0))
    top = top.cut(cyl(EYE_HOLE_D, zceil - 1, ztop + 1, 0, 0))
    top = top.cut(hexprism(EYE_NUT_AF, zceil - 1, zceil + EYE_NUT_DEPTH, 0, 0, rot=0))
    top = top.cut(cyl(FILL_HOLE_D, zceil - 1, ztop + 1, *FILL_XY))
    top = top.cut(cyl(VENT_HOLE_D, zceil - 1, ztop + 1, *VENT_XY))

    # --- fästplattor + M2.5-pilot för TPU-ben ---
    for az in TOP_LEG_AZ:
        top = top.union(pad_with_pilot(TOP_LEG_Z_CAP, az, R_IN_END))
    for az in TOP_LEG_AZ:
        top = top.cut(pilot_cut(TOP_LEG_Z_CAP, az))

    # --- led: skruvhål genom hylsväggen + markering ---
    top = top.cut(joint_screw_holes_socket(JOINT_SCREW_Z))
    top = top.cut(mark_at_180(2.0, 11.0))
    return top


def top_to_print(wp):
    """Topplocket skrivs ut med NOSEN NER (platt topp mot plattan): då blir taket (Ø52 bro) golv och
       alla mutterfickor öppna uppåt -> ingen bro och inga stöd. Rotation 180° runt X + lyft."""
    return wp.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, LEN_TOP))


def make_body():
    """Kropp. Utskrift: stående, nedre tapp mot plattan. Stöd behövs ej (45° fas under axeln)."""
    z_lo = BODY_MAIN0
    z_hi = BODY_MAIN1
    prof = [(R_IN_BODY, 0), (R_SPIGOT, 0), (R_SPIGOT, z_lo - 1.9), (R_OUT, z_lo),
            (R_OUT, z_hi), (R_SPIGOT, z_hi), (R_SPIGOT, BODY_TOTAL_H), (R_IN_BODY, BODY_TOTAL_H)]
    body = rev(prof)
    # kabelrör, excentriskt under förskruvningen; slutar vid huvudcylinderns ändar
    # (röret och ribborna börjar vid z=0 så att de står på byggplattan)
    tube = cyl(TUBE_OD, 0, z_hi, TUBE_X, 0).cut(cyl(TUBE_ID, -1, z_hi + 1, TUBE_X, 0))
    # kabelröret hålls av två 3 mm ribbor (kort mot +X-väggen, lång diametral mot -X-väggen)
    webs = (box(TUBE_X + TUBE_OD / 2 - 1.5, R_IN_BODY + 1.0, -1.5, 1.5, 0, z_hi)
            .union(box(-R_IN_BODY - 1.0, TUBE_X - TUBE_OD / 2 + 2.0, -1.5, 1.5, 0, z_hi)))
    tube = tube.union(webs.cut(cyl(TUBE_ID, -1, z_hi + 1, TUBE_X, 0)))
    body = body.union(tube)
    # leder
    body = body.cut(joint_pilot_holes_spigot(SPIGOT_LEN / 2.0))
    body = body.cut(joint_pilot_holes_spigot(BODY_TOTAL_H - SPIGOT_LEN / 2.0))
    # fästplattor för benen
    # övre benen: fäste på kroppen LEG_PAD_PITCH under lockets fäste (mätt i monteringsz)
    z_top_pad_asm = Z_CAP_RIM + TOP_LEG_Z_CAP - LEG_PAD_PITCH
    z_bot_pad_asm = Z_BOTTOM_RIM - BOT_LEG_Z_BOT + LEG_PAD_PITCH
    zb_top = z_top_pad_asm - (Z_BOTTOM_RIM - SPIGOT_LEN)
    zb_bot = z_bot_pad_asm - (Z_BOTTOM_RIM - SPIGOT_LEN)
    for az in TOP_LEG_AZ:
        body = body.union(pad_with_pilot(zb_top, az, R_IN_BODY))
    for az in BOT_LEG_AZ:
        body = body.union(pad_with_pilot(zb_bot, az, R_IN_BODY))
    for az in TOP_LEG_AZ:
        body = body.cut(pilot_cut(zb_top, az))
    for az in BOT_LEG_AZ:
        body = body.cut(pilot_cut(zb_bot, az))
    # markeringar vid 180° nära båda lederna
    body = body.cut(mark_at_180(z_lo + 3, z_lo + 12)).cut(mark_at_180(z_hi - 12, z_hi - 3))
    return body, (zb_top, zb_bot)


def make_bottom():
    """Bottendel. Utskrift: kanten mot plattan, skidorna uppåt (= sonden upp och ned).
       Stöd behövs ej: konen går 45°, skidorna lutar ~9° utåt."""
    zc = LEN_BOTTOM - 19.0                 # cylindrisk höjd (40)
    zt = LEN_BOTTOM                        # sensorytans z i utskrift (59)
    flat_r = R_OUT - 19.0                  # 26
    outer = rev([(0, 0), (R_OUT, 0), (R_OUT, zc), (flat_r, zt), (0, zt)])
    zceil = zt - US_PLATE_T
    US_CEIL_FLAT_R = 16.0                       # plant tak runt muttern (mutter R=14)
    US_CEIL_R0 = zceil - (R_IN_END - US_CEIL_FLAT_R)   # inre konen startar här (45°) -> bro bara Ø32
    cav = rev([(0, -1), (R_SOCKET, -1), (R_SOCKET, SOCKET_DEPTH),
               (R_IN_END, SOCKET_DEPTH + (R_SOCKET - R_IN_END)),
               (R_IN_END, US_CEIL_R0), (US_CEIL_FLAT_R, zceil), (0, zceil)])
    bot = outer.cut(cav)

    # skidor: cylindrar lutande utåt, kapade plant vid spetsen; roten inbäddad i konen
    z_tip = zt + SKID_TIP_TO_FACE
    for az in SKID_AZ:
        a = (SKID_ROOT_R, 0, SKID_ROOT_Z)
        b0 = (SKID_TIP_R, 0, z_tip)
        # förläng axeln över spetsen och kapa med plan
        dx, dz = b0[0] - a[0], b0[2] - a[2]
        k = 1.12
        b = (a[0] + dx * k, 0, a[2] + dz * k)
        rod = line_cyl(SKID_D, a, b).intersect(box(-100, 100, -100, 100, 0, z_tip))
        rod = rod.cut(cav)
        bot = bot.union(zrot(rod, az))
    # sensor: hål i plattan
    bot = bot.cut(cyl(US_HOLE_D, zceil - 1, zt + 1))

    # fästplattor för benen (utskriftsazimut = -monteringsazimut p.g.a. vändningen)
    for az in BOT_LEG_AZ:
        bot = bot.union(pad_with_pilot(BOT_LEG_Z_BOT, -az, R_IN_END))
    for az in BOT_LEG_AZ:
        bot = bot.cut(pilot_cut(BOT_LEG_Z_BOT, -az))
    # led
    bot = bot.cut(joint_screw_holes_socket(JOINT_SCREW_Z))
    bot = bot.cut(mark_at_180(2.0, 11.0))
    return bot


def make_leg():
    """Ett TPU-ben (6 st). Profil i XY (x längs sonden, y radiellt ut), extruderad LEG_W i z.
       Utskrift: stående på kant. Fast fot (hål) vid x=8, glidfot (långhål) vid x=8+pitch."""
    t = LEG_T
    H = (LEG_TIP_D / 2.0) - LEG_PAD_R - t     # kamhöjd (centrumlinjen)
    x_hole = LEG_FOOT_HOLE_X
    x_slot = x_hole + LEG_PAD_PITCH          # spårets yttre (+x) ände = glidskruvens fria läge
    x0b, x1b = LEG_BUMP_X0, LEG_BUMP_X0 + LEG_BUMP_LEN
    L = x_slot + 8.0
    n = 120
    xs = [L * i / n for i in range(n + 1)]
    def yc(x):
        if x <= x0b or x >= x1b:
            return t / 2.0
        u = (x - x0b) / (x1b - x0b)
        return t / 2.0 + H * math.sin(math.pi * u) ** 2
    pts_c = [(x, yc(x)) for x in xs]
    up, lo = [], []
    for i, (x, y) in enumerate(pts_c):
        xa, ya = pts_c[max(i - 1, 0)]
        xb, yb = pts_c[min(i + 1, n)]
        tx, ty = xb - xa, yb - ya
        m = math.hypot(tx, ty); tx /= m; ty /= m
        nx, ny = -ty, tx
        up.append((x + nx * t / 2, y + ny * t / 2))
        lo.append((x - nx * t / 2, y - ny * t / 2))
    poly = up + lo[::-1]
    leg = cq.Workplane("XY").polyline(poly).close().extrude(LEG_W)
    hz = LEG_W / 2.0
    hole = line_cyl(M25_CLEAR_D, (x_hole, -2, hz), (x_hole, t + 2, hz))
    s0 = x_slot - LEG_SLOT_TRAVEL
    s1 = x_slot
    assert s0 - M25_CLEAR_D / 2 > x1b, "spåret får inte hamna i bågen"

    slot = (line_cyl(M25_CLEAR_D, (s0, -2, hz), (s0, t + 2, hz))
            .union(line_cyl(M25_CLEAR_D, (s1, -2, hz), (s1, t + 2, hz)))
            .union(box(s0, s1, -2, t + 2, hz - M25_CLEAR_D / 2, hz + M25_CLEAR_D / 2)))
    leg = leg.cut(hole).cut(slot)
    return leg


# =====================================================================================
# 4. MONTERING (för bilder)
# =====================================================================================
def tf_top():     return lambda s: s.translate((0, 0, Z_CAP_RIM))
def tf_body():    return lambda s: s.translate((0, 0, Z_BOTTOM_RIM - SPIGOT_LEN))
def tf_bottom():  return lambda s: s.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, Z_BOTTOM_RIM))

def leg_instance(leg, az, z_fixed_asm):
    """Placera ett ben via triangelnätet (exakt koordinatbyte)."""
    import numpy as np
    verts, tris = leg.val().tessellate(0.05, 0.2)
    V = np.array([(v.x, v.y, v.z) for v in verts])
    x, y, w = V[:, 0], V[:, 1], V[:, 2]
    X = LEG_PAD_R + y
    Y = w - LEG_W / 2.0
    Z = z_fixed_asm + LEG_FOOT_HOLE_X - x
    P = np.stack([X, Y, Z], axis=1)
    a = math.radians(az)
    R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    P = P @ R.T
    return P, np.array(tris)


# =====================================================================================
# 5. EXPORT
# =====================================================================================
def export_all(outdir="."):
    import os
    parts = {}
    parts["lod_topp"] = top_to_print(make_top())
    body, bz = make_body()
    parts["lod_kropp"] = body
    parts["lod_botten"] = make_bottom()
    parts["lod_fjaderben"] = make_leg()
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(outdir, name + ".stl"),
                            tolerance=0.03, angularTolerance=0.1)
        bb = wp.val().BoundingBox()
        print(f"{name}: vol={wp.val().Volume()/1000:.1f} cm3  bbox="
              f"{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f}")
    return parts


if __name__ == "__main__":
    export_all(".")
