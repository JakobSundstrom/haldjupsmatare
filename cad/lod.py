#!/usr/bin/env python3
"""
Parametrisk modell: håldjupsmätare ("lod") för konturhål i dagbrott.   *** RUNDA 4 ***

Kör:  .venv-cq/bin/python lod.py        -> skriver lod_*.stl (+ DXF för ankarplattan) i samma mapp
      US_VARIANT=L081M4W .venv-cq/bin/python lod.py   -> bygger för DYP L081M4W (15°, RS485) istället
Alla mått i mm. Delarna är modellerade i SIN UTSKRIFTSORIENTERING (z=0 = byggplattan), utom
topplocket som modelleras i monteringsläge och vänds vid export (top_to_print).
Monteringskoordinater: Z=0 = ultraljudssensorns yta, Z uppåt. Azimut 0° = +X, 90° = +Y.
Nyckel/markering på alla leder vid 180° (-X). Kabelgenomföringen sitter vid +X, tryckgivaren vid -X/+Y.

Ändringar mot r3 (se README): B1 fotens topp är en 45°-kon på hålaxeln (toppyta Ø14, vägg ≥ 2 mm),
S1 pilothål i tappen till R_SPIGOT-1,0 (M2.5×3,5), S2 stången sticker ut 0,5 mm under plattan.
"""
import math, os
import cadquery as cq

# =====================================================================================
# 1. PARAMETRAR
# =====================================================================================
# ---- Hål / kropp ----
HOLE_D        = 150.0   # hålets diameter (obs: även Ø5" = 127 mm hål förekommer)
HOLE_D_MIN    = 127.0
R_OUT         = 45.0    # kroppens ytterradie (Ø90)
WALL_BODY     = 4.0     # kroppsrörets väggtjocklek (R_IN = 41)
WALL_END      = 5.0     # vägg i topp- och bottendelen (hålrumsradie 40)
R_IN_BODY     = R_OUT - WALL_BODY
R_IN_END      = R_OUT - WALL_END

# ---- Längder (monterat) ----
LEN_TOTAL     = 220.0
LEN_TOP       = 50.0    # topplockets längd, kant->nos
LEN_BOTTOM    = 66.0    # bottendelens längd, kant->sensorytan  [N1: +7 mm för kabelns fria höjd]
LEN_BODY      = LEN_TOTAL - LEN_TOP - LEN_BOTTOM   # kropp mellan lederna (=104)

# ---- Leder (spigot/socket)  [F2: tunnare tapp, mindre limspel] ----
SPIGOT_LEN    = 12.0    # kroppens tapp, längd
SPIGOT_WALL   = 1.7     # F2: tappens väggtjocklek (4 perimetrar à 0,42)
GLUE_GAP      = 0.2     # F2: radiellt limspel tapp/hylsa
SOCKET_DEPTH  = SPIGOT_LEN + 0.5   # hylsans djup (0,5 mm axiellt spel)
R_SPIGOT      = R_IN_BODY + SPIGOT_WALL            # 42.7
R_SOCKET      = R_SPIGOT + GLUE_GAP                # 42.9
JOINT_SCREW_AZ = (0.0, 110.0, 235.0)   # M2.5-hål (monteringsazimut); ojämn delning = unik orientering
JOINT_SCREW_Z  = SPIGOT_LEN / 2.0
M25_PILOT_D   = 2.1     # självgängande M2.5 i PETG
M25_CLEAR_D   = 2.8     # genomgångshål M2.5
JOINT_SCREW_L = 3.5     # M2.5×3,5 (S1: kortare skruv, grundare pilot)
JOINT_PILOT_DEPTH = 1.0 # pilotspets vid R_SPIGOT - 1,0
MARK_DEPTH    = 0.4     # B5: markeringens djup (v1: 0,6) – ytterväggen är bara 4 mm
KEY_GROOVE_W  = 3.0     # skjuvnycklar (ringspår i väggens insida, fylls av epoxin)
KEY_GROOVE_D  = 1.2

# ---- Ultraljudssensor: variantväljare (B1) ----
# DYP-L08-seriens datablad V3.0 har EN mekanisk ritning för alla fyra modellerna
# (M19x1,5, mutter Ø28, Ø19 yta, 34 mm lång, kabel 500 mm Ø4) => samma mekanik antas för L081M4W.
US_VARIANTS = {
    "L08B50TW": dict(name="DYP-L08B50TW-V3.0", iface="UART",  beam_full_deg=25.0, dead_band=80.0),
    "L081M4W":  dict(name="DYP-L081M4W-V3.0",  iface="RS485 (Modbus)", beam_full_deg=15.0, dead_band=50.0),
}
US_VARIANT    = os.environ.get("US_VARIANT", "L08B50TW")
US_BEAM_DEG   = US_VARIANTS[US_VARIANT]["beam_full_deg"]   # datablad: 25±5° resp. 15±5° (osäkert om hel- eller halvvinkel)
US_DEAD_BAND  = US_VARIANTS[US_VARIANT]["dead_band"]
US_THREAD_D   = 19.0       # M19x1.5 (datablad)
US_NUT_D      = 28.0       # mutter ytterdiameter Ø28±0,5
US_HOLE_D     = 20.0       # hål i bottenplattan (rek. Ø19,5–22)
US_PLATE_T    = 4.0        # plattjocklek vid sensorn (rek. 1–5)
US_FACE_D     = 19.0       # aktiv yta (Ø19, datablad)
US_LEN        = 34.0       # total längd (datablad)
US_FACE_PROTRUDE = 0.0
# Kabel går ut AXIELLT ur baksidan (datablad V3.0 s. 3: CABLE OD=4±0,2). Böjskyddets mått saknas – ANTAGET kuvert, mät den riktiga givaren.
US_CABLE_D    = 4.0
US_STRAIN_D   = 8.0        # ANTAGET böjskyddskuvert (mät!)
US_STRAIN_LEN = 8.0        # ANTAGET
US_CABLE_FREE = 12.0       # minsta fria höjd över sensorns bakkant (krav N1)

# ---- Skidor (B2): 3 st rostfria stänger gjutna i tryckta bossar ----
SKID_TIP_TO_FACE = 100.0   # <<< NYCKELMÅTT: stångspets -> sensorns yta (mm). Marken nås 5 mm längre ned (fotens botten) >>>
SKID_D        = 8.0        # stång Ø8 rostfri (AISI 316)
SKID_BAR_LEN  = 135.0
SKID_HOLE_D   = 8.3        # hål för stången i bossen
SKID_EMBED    = 35.0       # inbäddningsdjup (längs axeln)
SKID_TIP_R    = float(os.environ.get("SKID_TIP_R", 44.0))   # stångaxelns radie vid spetsen (förslag: 48, se README)
SKID_ENTRY_R  = 40.0       # axelns radie där den går in i bossen (plan Z=0)
SKID_BOSS_D   = 12.5       # tryckt boss runt hålet (plan botten i Z=0; sticker ≤1,3 mm utanför Ø90 nära Z=0)
SKID_VENT_D   = 2.0        # ventilhål i hålbotten (epoxiöverskott / luft ut i kammaren)
FOOT_OFFSET   = float(os.environ.get('FOOT_OFFSET', 5.0))   # hålexcentricitet: foten sticker utåt (standard 5 mm, klarar 25°-konen)
SKID_AZ       = (0.0, 120.0, 240.0)
FOOT_D        = 24.0       # TPU-fot Ø24 (slityta mot hålväggen i Ø127 vid lutning/förskjutning)
FOOT_H        = 17.0       # fotens höjd
FOOT_BORE_D   = 7.6        # TPU: 0,4 mm undermått => presspassning (räcker INTE ensamt, se tvärpinne)
FOOT_BORE_DEPTH = 12.0
FOOT_FLOOR    = 5.0        # botten under stången (marken ligger SKID_TIP_TO_FACE + FOOT_FLOOR under sensorn)
FOOT_CHAMFER  = 2.0        # 45°-fas nertill
FOOT_TOP_LAND_D = 14.0     # B1: plan toppyta Ø≥14 runt stånghålet; 45°-kon centrerad på hålaxeln (inte på fotens axel)
FOOT_TOP_CHAMFER = 0.0     # ingen axiell fas på yttercylindern (den skar igenom hålet vid offset 5 / fas 4)
FOOT_PIN_D    = 2.2        # tvärpinnehål för Ø2-pinne
FOOT_PIN_FROM_MOUTH = 6.6  # längs hålaxeln från mynningen; ≈ 5,4 mm från stångspetsen
FOOT_WALL_MIN = 2.0        # krav: vägg runt stånghålet ≥ 2 mm i varje snitt

# ---- Lyftstång + ankarplatta (B3) ----
ROD_D         = 6.5        # M6 A4 gängstång: kanal/hål Ø6,5
ROD_NOM_D     = 6.0
ROD_LEN       = 200.0      # M6 x 200
ROD_TUBE_OD   = 10.0       # styrrör för stången i kroppen (vägg 1,75)
ANCHOR_PLATE_Z = 51.5      # ankarplattans MITTPLAN (Z över sensorytan); plattan ligger Z 49,0–54,0  [N1]
ANCHOR_PLATE_D = 70.0
ANCHOR_PLATE_T = 5.0
ANCHOR_PLATE_R = 0.5       # graderade kanter R0,5
ANCHOR_FLOW_D = 8.0
ANCHOR_FLOW_R = 24.0       # flödeshålens radie (4 st, azimut 45°+k·90°)
ANCHOR_CABLE_D = 12.0      # kabelhål vid kabelröret (+X)
PLATE_TAP_D   = 5.0        # M6-gänga i plattan (gängborr Ø5,0); ingen mutter under plattan
ROD_BOTTOM_Z  = 48.5       # stången sticker ut 0,5 mm under plattan  [S2]
EYE_CLEAR     = 5.0        # spel cap-topp -> kontramutterns undersida (lasten går INTE via locket)
JAM_NUT_T     = 3.2        # kontramutter DIN 439 / ISO 4035 M6
JAM_NUT_AF    = 10.0

# ---- Tryckgivare, generisk G1/4" (ANTAGNA mått) – S2: nedflyttad till kroppen ----
PS_THREAD_D    = 13.16
PS_THREAD_LEN  = 11.0
PS_HEX_AF      = 24.0
PS_BODY_D      = 25.0
PS_TOTAL_LEN   = 60.0
PS_HOLE_D      = PS_THREAD_D + 0.5
PS_TILT_DEG    = 4.0       # axeln lutar utåt/nedåt (luft kan stiga inåt/uppåt vid gjutning)
PS_Z           = 77.0      # <<< NYCKELMÅTT: tryckportens höjd över sensorytan (v2: 70; v1 ≈ 148) >>>
PS_X           = -19.0     # givarens axel x-position (-X-sidan, utanför stångröret)
PS_Y_TIP       = 36.0      # membranets y-läge (givaren pekar mot +Y)
PS_WIN_DX      = 1.5       # fönstrets mitt förskjutet mot djupare vägg
PS_BLOCK_Y0    = 27.0      # blockets innerkant (hexens framkant ligger vid y≈25)
PS_BLOCK_HALFW = 13.0
PS_GUARD_HALFW = 6.5
PS_GUARD_HALFH = 8.0
PS_GUARD_BARS  = (-2.5, 2.5)   # stag relativt fönstrets mitt
PS_GUARD_BAR_W = 2.5

# ---- Topp: kabelgenomföring + lyftstångens hål ----
GLAND_X       = 20.0
GLAND_HOLE_D  = 12.5
GLAND_NUT_AF  = 17.0
GLAND_NUT_DEPTH = 4.0
FILL_HOLE_D   = 9.0
FILL_XY       = (-17.0, 0.0)
VENT_HOLE_D   = 3.5
VENT_XY       = (0.0, -17.0)
TOP_PLATE_T   = 10.0
TOP_FLAT_R    = 32.0
TOP_CYL_H     = 37.0

# ---- Kroppens kabelrör ----
TUBE_X        = GLAND_X
TUBE_OD       = 28.0
TUBE_ID       = 21.0

# ---- Stötringar (S4): 2 st TPU, ersätter fjäderbenen ----
RING_OD       = 118.0
RING_ID       = 91.0       # glida över Ø90 (0,5 mm spel/sida; bossarna sticker ≤1,3 mm ut nära Z=0–25)
RING_LEN      = 36.0
RING_LIP      = 1.5        # kantfas-läpp (plan ände)
RING_SCREW_AZ = (60.0, 180.0, 300.0)
RING_Z_TOP_CAP = 18.5      # ringens mitt på topplocket (z över lockets kant) -> ring Z 170,5–206,5
RING_Z_BOT_ASM = 48.5      # ringens mitt på bottendelen (Z över sensorytan) -> ring Z 30,5–66,5
RING_COUNTERBORE_D = 5.5
RING_BASE_T   = 3.0        # TPU under skruvhuvudet
PILOT_DEPTH   = 3.5

# ---- Material ----
RHO_PETG = 1.27   # g/cm3
RHO_TPU  = 1.20
RHO_EPOXY = 1.15  # gjutharts
RHO_STEEL = 7.9   # rostfri (A4/316)
SHOT_PACK = 0.62

# ---- Härledda monteringsmått ----
Z_BOTTOM_RIM = LEN_BOTTOM              # 66
Z_CAP_RIM    = LEN_BOTTOM + LEN_BODY   # 170
BODY_MAIN0   = SPIGOT_LEN
BODY_MAIN1   = SPIGOT_LEN + LEN_BODY
BODY_TOTAL_H = LEN_BODY + 2 * SPIGOT_LEN
BODY_Z0_ASM  = Z_BOTTOM_RIM - SPIGOT_LEN       # 47: kroppens z=0 i monteringsz
SKID_LEAN_DEG = math.degrees(math.atan2(SKID_TIP_R - SKID_ENTRY_R, SKID_TIP_TO_FACE))
FOOT_CENTER_R = SKID_TIP_R + FOOT_OFFSET - FOOT_BORE_DEPTH * math.sin(math.atan2(SKID_TIP_R - SKID_ENTRY_R, SKID_TIP_TO_FACE))
GROUND_TO_FACE = SKID_TIP_TO_FACE + FOOT_FLOOR     # 105: där marken ligger under sensorytan
PS_PORT_TO_FACE = PS_Z                              # 77: tryckport -> sensoryta
PS_PORT_TO_GROUND = PS_Z + GROUND_TO_FACE           # 182: tryckport -> mark (fötterna)
ANCHOR_Z0 = ANCHOR_PLATE_Z - ANCHOR_PLATE_T / 2
ANCHOR_Z1 = ANCHOR_PLATE_Z + ANCHOR_PLATE_T / 2

# =====================================================================================
# 2. HJÄLPFUNKTIONER
# =====================================================================================
def rev(pts):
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
    a = cq.Vector(*p0); b = cq.Vector(*p1)
    return cq.Workplane("XY").add(cq.Solid.makeCylinder(d / 2.0, (b - a).Length, a, (b - a)))

def axis_cyl(d, p, v, s0, s1):
    """Cylinder along unit vector v from p+v*s0 to p+v*s1."""
    a = cq.Vector(p[0] + v[0] * s0, p[1] + v[1] * s0, p[2] + v[2] * s0)
    return cq.Workplane("XY").add(cq.Solid.makeCylinder(d / 2.0, s1 - s0, a, cq.Vector(*v)))

def joint_screw_holes_socket(zc, sign=1):
    """Genomgångshål i hylsväggen. sign=-1 för delar modellerade i utskriftsvänt läge (bottendelen)."""
    out = None
    for az in JOINT_SCREW_AZ:
        h = zrot(line_cyl(M25_CLEAR_D, (R_SOCKET - 0.5, 0, zc), (R_OUT + 0.5, 0, zc)), sign * az)
        out = h if out is None else out.union(h)
    return out

def joint_pilot_holes_spigot(zc):
    """Pilothål i tappen, djup JOINT_PILOT_DEPTH från R_SPIGOT (S1: 1,0 mm, M2.5×3,5)."""
    out = None
    for az in JOINT_SCREW_AZ:
        h = zrot(line_cyl(M25_PILOT_D, (R_SPIGOT + 0.3, 0, zc), (R_SPIGOT - JOINT_PILOT_DEPTH, 0, zc)), az)
        out = h if out is None else out.union(h)
    return out

def mark_at_180(z0, z1):
    return box(-R_OUT - 0.5, -R_OUT + MARK_DEPTH, -0.8, 0.8, z0, z1)

def ring_pilots(z, sign=1):
    out = None
    for az in RING_SCREW_AZ:
        h = zrot(line_cyl(M25_PILOT_D, (R_OUT + 0.5, 0, z), (R_OUT - PILOT_DEPTH, 0, z)), sign * az)
        out = h if out is None else out.union(h)
    return out

def key_grooves(zs, r_in):
    """Skjuvnycklar: ringspår i väggens insida. Profil med 45°-tak (ingen horisontell brygga vid utskrift)."""
    out = None
    for z in zs:
        r0 = r_in - 0.5; r1 = r_in + KEY_GROOVE_D
        g = rev([(r0, z - 1.5), (r1, z - 1.5), (r1, z - 1.5 + (KEY_GROOVE_W - 1.7 - KEY_GROOVE_D + 0.5)),
                 (r0, z - 1.5 + KEY_GROOVE_W - 0.0 + 0.0)])
        out = g if out is None else out.union(g)
    return out

# --- skid-geometri (gemensam för modell, kontroll och bilder) ---
def skid_axis():
    """Returnerar (lutning_rad, enhetsvektor från spets mot kroppen i (r,Z)-planet, s_entry = längd spets->plan Z=0)."""
    th = math.atan2(SKID_TIP_R - SKID_ENTRY_R, SKID_TIP_TO_FACE)
    v = (-math.sin(th), math.cos(th))                    # (dr, dZ) per mm längs axeln upp mot kroppen
    return th, v, SKID_TIP_TO_FACE / math.cos(th)

def skid_clearance(beam_full_deg, tip_r=None, foot_offset=None):
    """Marginal (mm, radiellt) mellan ljudkon och skidor. Kon: r(d)=r_face + d·tan(halvvinkel), d = djup under sensorytan.
       Returnerar (marginal stång, marginal fot).  Negativ = skidan skär konen."""
    tip_r = SKID_TIP_R if tip_r is None else tip_r
    fo = FOOT_OFFSET if foot_offset is None else foot_offset
    th = math.atan2(tip_r - SKID_ENTRY_R, SKID_TIP_TO_FACE)
    h = math.radians(beam_full_deg / 2.0)
    r_face = US_FACE_D / 2.0
    # stång: axelns radie r(d) = tip_r - (SKID_TIP_TO_FACE - d)*tan(th)   (d från 0..100)
    mb = min((tip_r - (SKID_TIP_TO_FACE - d) * math.tan(th) - SKID_D / 2.0) - (r_face + d * math.tan(h))
             for d in range(int(US_DEAD_BAND), int(SKID_TIP_TO_FACE) + 1))
    # fot: lodrät cylinder Ø24, centrum offset; undersidans 45°-fas (FOOT_CHAMFER).
    # Toppfasen är en kon på hålaxeln (FOOT_TOP_LAND_D) och crediteras inte här — tabellen är konservativ (full radie).
    fc = tip_r + fo - FOOT_BORE_DEPTH * math.sin(th)
    mf = 1e9
    for i in range(0, int(FOOT_H) + 1):
        d = GROUND_TO_FACE - FOOT_H + i
        r_outer = FOOT_D / 2.0
        if i < FOOT_TOP_CHAMFER:
            r_outer -= (FOOT_TOP_CHAMFER - i)
        if i > FOOT_H - FOOT_CHAMFER:
            r_outer -= (i - (FOOT_H - FOOT_CHAMFER))
        mf = min(mf, (fc - r_outer) - (r_face + d * math.tan(h)))
    # relevant band: eko från d > 95 mm försvinner i markekot (noggrannhet ±11 mm vid 105 mm, DYP L08 V3.0)
    mf_echo = 1e9
    for i in range(0, int(FOOT_H) + 1):
        d = GROUND_TO_FACE - FOOT_H + i
        if d > 95.0:
            continue
        r_outer = FOOT_D / 2.0
        if i < FOOT_TOP_CHAMFER:
            r_outer -= (FOOT_TOP_CHAMFER - i)
        if i > FOOT_H - FOOT_CHAMFER:
            r_outer -= (i - (FOOT_H - FOOT_CHAMFER))
        mf_echo = min(mf_echo, (fc - r_outer) - (r_face + d * math.tan(h)))
    if mf_echo == 1e9:
        mf_echo = mf
    return mb, mf, mf_echo

# =====================================================================================
# 3. DELAR
# =====================================================================================
def make_top():
    """Topplock i MONTERINGSORIENTERING (z=0 = hylsans kant, nosen uppåt). Exporteras vänd (top_to_print)."""
    zc = TOP_CYL_H
    ztop = LEN_TOP
    zceil = ztop - TOP_PLATE_T
    ceil_r = 28.0
    z_s = zceil - (R_IN_END - ceil_r)
    assert abs(zc + (R_OUT - TOP_FLAT_R) - ztop) < 1e-9
    outer = rev([(0, 0), (R_OUT, 0), (R_OUT, zc), (TOP_FLAT_R, ztop), (0, ztop)])
    cav = rev([(0, -1), (R_SOCKET, -1), (R_SOCKET, SOCKET_DEPTH),
               (R_IN_END, SOCKET_DEPTH + (R_SOCKET - R_IN_END)),
               (R_IN_END, z_s), (ceil_r, zceil), (0, zceil)])
    top = outer.cut(cav)
    # förskruvning (+X), stångens hål (axeln, Ø6,5 – ingen mutterficka: ögat står FRITT ovanför locket), gjut- & ventilhål
    top = top.cut(cyl(GLAND_HOLE_D, zceil - 1, ztop + 1, GLAND_X, 0))
    top = top.cut(hexprism(GLAND_NUT_AF, zceil - 1, zceil + GLAND_NUT_DEPTH, GLAND_X, 0, rot=0))
    top = top.cut(cyl(ROD_D, zceil - 1, ztop + 1, 0, 0))
    top = top.cut(cyl(FILL_HOLE_D, zceil - 1, ztop + 1, *FILL_XY))
    top = top.cut(cyl(VENT_HOLE_D, zceil - 1, ztop + 1, *VENT_XY))
    # stötringens pilothål (3 st) + led
    top = top.cut(ring_pilots(RING_Z_TOP_CAP))
    top = top.cut(joint_screw_holes_socket(JOINT_SCREW_Z))
    top = top.cut(mark_at_180(2.0, 11.0))
    return top


def top_to_print(wp):
    """Topplocket skrivs ut med NOSEN NER. Rotation 180° runt X + lyft."""
    return wp.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, LEN_TOP))


def body_outer_envelope():
    return rev([(0, 0), (R_SPIGOT, 0), (R_SPIGOT, BODY_MAIN0 - (R_OUT - R_SPIGOT)), (R_OUT, BODY_MAIN0),
                (R_OUT, BODY_MAIN1), (R_SPIGOT, BODY_MAIN1), (R_SPIGOT, BODY_TOTAL_H), (0, BODY_TOTAL_H)])


def make_body():
    """Kropp. Utskrift: stående, nedre tapp mot plattan. Stöd behövs ej (45° fas under axeln)."""
    z_lo, z_hi = BODY_MAIN0, BODY_MAIN1
    chamfer = R_OUT - R_SPIGOT
    prof = [(R_IN_BODY, 0), (R_SPIGOT, 0), (R_SPIGOT, z_lo - chamfer), (R_OUT, z_lo),
            (R_OUT, z_hi), (R_SPIGOT, z_hi), (R_SPIGOT, BODY_TOTAL_H), (R_IN_BODY, BODY_TOTAL_H)]
    body = rev(prof)
    # kabelrör (+X) och stångrör (axeln); båda börjar vid z=0 (står på plattan), kort 3 mm-ribba till +X-väggen
    tube = cyl(TUBE_OD, 0, z_hi, TUBE_X, 0).cut(cyl(TUBE_ID, -1, z_hi + 1, TUBE_X, 0))
    rodtube = cyl(ROD_TUBE_OD, 0, z_hi, 0, 0)
    web_wall = box(TUBE_X + TUBE_OD / 2 - 1.5, R_IN_BODY + 1.0, -1.5, 1.5, 0, z_hi)
    web_rod = box(ROD_TUBE_OD / 2 - 1.0, TUBE_X - TUBE_OD / 2 + 1.5, -1.5, 1.5, 0, z_hi)   # stångrör -> kabelrör
    aux = web_wall.union(web_rod).cut(cyl(TUBE_ID, -1, z_hi + 1, TUBE_X, 0))
    body = body.union(tube).union(rodtube).union(aux)
    body = body.cut(cyl(ROD_D, -1, z_hi + 1, 0, 0))
    # skjuvnycklar (F3/B3: lastvägen går ankarplatta -> epoxi -> skal): spår i väggens insida, ovanför tryckgivarblocket
    body = body.cut(key_grooves((55.0, 80.0, 105.0), R_IN_BODY))
    # --- tryckgivarblock (-X/+Y), port vid PS_Z ---
    zb = PS_Z - BODY_Z0_ASM
    th = math.radians(PS_TILT_DEG)
    d = (0.0, math.cos(th), -math.sin(th))
    wx = PS_X + PS_WIN_DX
    assert zb - PS_GUARD_HALFH > BODY_MAIN0 + 2.0, "fönstret måste ligga över kroppens nedre tapp"
    blk = box(PS_X - PS_BLOCK_HALFW, PS_X + PS_BLOCK_HALFW, PS_BLOCK_Y0, R_OUT + 1, 0, zb + 16.0)
    blk = blk.intersect(body_outer_envelope())
    body = body.union(blk)
    tip = (PS_X, PS_Y_TIP, zb)
    p_in = tuple(tip[i] - d[i] * 18 for i in range(3))
    p_out = tuple(tip[i] + d[i] * 1.5 for i in range(3))
    # fönster: boxen indragen 1 mm på den tunna (-X) sidan för att ta bort knivseggen vid x≈-24; golv/tak rundade
    recess = box(wx - PS_GUARD_HALFW + 1.0, wx + PS_GUARD_HALFW, PS_Y_TIP, R_OUT + 3,
                 zb - PS_GUARD_HALFH, zb + PS_GUARD_HALFH)
    try:
        recess = recess.edges("|Y").fillet(1.5)
    except Exception:
        pass
    bars = None
    for bx in PS_GUARD_BARS:
        b = box(wx + bx - PS_GUARD_BAR_W / 2, wx + bx + PS_GUARD_BAR_W / 2, PS_Y_TIP - 0.5, R_OUT + 3,
                zb - PS_GUARD_HALFH - 1, zb + PS_GUARD_HALFH + 1).intersect(body_outer_envelope())
        bars = b if bars is None else bars.union(b)
    body = body.cut(recess).union(bars).cut(line_cyl(PS_HOLE_D, p_in, p_out))
    # leder
    body = body.cut(joint_pilot_holes_spigot(SPIGOT_LEN / 2.0))
    body = body.cut(joint_pilot_holes_spigot(BODY_TOTAL_H - SPIGOT_LEN / 2.0))
    body = body.cut(mark_at_180(z_lo + 3, z_lo + 12)).cut(mark_at_180(z_hi - 12, z_hi - 3))
    return body


def _boss_frame():
    """Skid-bossens geometri i bottendelens UTSKRIFTSKOORDINATER (azimut 0). Returnerar (E, v) med E=ingångspunkt, v=enhetsvektor in i delen."""
    th, _, _ = skid_axis()
    E = (SKID_ENTRY_R, 0.0, LEN_BOTTOM)
    v = (-math.sin(th), 0.0, -math.cos(th))
    return E, v


def make_bottom():
    """Bottendel. Utskrift: kanten mot plattan, sensorytan/skidbossarna uppåt (= sonden upp och ned).
       Skidorna är separata stålstänger (limmas i bossarna) – inga utskjutande delar -> inga stöd."""
    zc = LEN_BOTTOM - 19.0
    zt = LEN_BOTTOM
    flat_r = R_OUT - 19.0
    outer = rev([(0, 0), (R_OUT, 0), (R_OUT, zc), (flat_r, zt), (0, zt)])
    zceil = zt - US_PLATE_T
    US_CEIL_FLAT_R = 16.0
    US_CEIL_R0 = zceil - (R_IN_END - US_CEIL_FLAT_R)
    cav = rev([(0, -1), (R_SOCKET, -1), (R_SOCKET, SOCKET_DEPTH),
               (R_IN_END, SOCKET_DEPTH + (R_SOCKET - R_IN_END)),
               (R_IN_END, US_CEIL_R0), (US_CEIL_FLAT_R, zceil), (0, zceil)])
    # bossar: Ø12,5-cylindrar längs stångaxeln, plana mot sensorytan (z=59). Undersidan klipps av en plan 45°-yta som är
    # hylsans fas förlängd inåt => bossen växer ur väggen i 45° (inget överhäng, inga stöd).
    E, v = _boss_frame()
    z_roof = SOCKET_DEPTH + R_SOCKET + 0.2   # +0,2: undviker sammanfallande ytor med hylsans fas
    roof = (cq.Workplane("XZ").polyline([(20, z_roof - 20), (70, z_roof - 70), (70, 80), (20, 80)]).close()
            .extrude(15, both=True))
    half_space = box(-200, 200, -200, 200, 0, zt)
    s_end = (zt - SOCKET_DEPTH) / abs(v[2]) + 1.0
    bosses = None
    for az in SKID_AZ:
        b = zrot(axis_cyl(SKID_BOSS_D, E, v, -6, s_end).intersect(half_space).intersect(roof), -az)
        bosses = b if bosses is None else bosses.union(b)
    # bossarna fogas till den massiva ytterformen och dras av från hålrumsvolymen (stabilare boolska operationer
    # än att foga dem på den urholkade delen)
    if bosses is not None:
        outer = outer.union(bosses)
        cav = cav.cut(bosses)
    grooves = key_grooves((23.0, 30.0), R_IN_END)   # N2: fritt från stötringens pilothål
    if bosses is not None:
        grooves = grooves.cut(bosses)
    bot = outer.cut(cav).cut(grooves)
    for az in SKID_AZ:
        hole = axis_cyl(SKID_HOLE_D, E, v, -3, SKID_EMBED)
        vent = axis_cyl(SKID_VENT_D, E, v, SKID_EMBED - 1.0, SKID_EMBED + 9.0)
        bot = bot.cut(zrot(hole.union(vent), -az))
    # sensor: hål i plattan
    bot = bot.cut(cyl(US_HOLE_D, zceil - 1, zt + 1))
    # stötringens pilothål (print-azimut = -montering) och led
    bot = bot.cut(ring_pilots(Z_BOTTOM_RIM - RING_Z_BOT_ASM, sign=-1))
    bot = bot.cut(joint_screw_holes_socket(JOINT_SCREW_Z, sign=-1))
    bot = bot.cut(mark_at_180(2.0, 11.0))
    return bot


def make_foot():
    """TPU-fot Ø24 (3 st). Utskrift: plan botten mot plattan, hålet uppåt.
    B1: 45°-kon centrerad på stånghålets axel, plan toppyta Ø≥14 runt hålet (vägg ≥ 2 mm).
    Den stora fasen ligger på utsidan (väggsidan) så foten inte hakar vid uppdrag.
    Tvärpinne Ø2, 6,6 mm från mynningen (≈ 5,4 mm från stångspetsen)."""
    th, _, _ = skid_axis()
    foot = (cq.Workplane("XY").circle(FOOT_D / 2).extrude(FOOT_H)
            .faces("<Z").chamfer(FOOT_CHAMFER))
    d_down = (math.sin(th), 0.0, -math.cos(th))        # stången går utåt (+x) nedåt
    E = (-FOOT_OFFSET, 0.0, FOOT_H)
    # 45°-kon på hålaxeln: toppyta FOOT_TOP_LAND_D runt hålet
    land_r = FOOT_TOP_LAND_D / 2.0
    apex = (E[0] - d_down[0] * land_r, E[1] - d_down[1] * land_r, E[2] - d_down[2] * land_r)
    cone_h = land_r + 18.0
    keep = cq.Workplane("XY").add(cq.Solid.makeCone(0.05, cone_h, cone_h, cq.Vector(*apex), cq.Vector(*d_down)))
    cutter = box(-30, 30, -30, 30, FOOT_H - 14, FOOT_H + 8).cut(keep)
    foot = foot.cut(cutter)
    foot = foot.cut(axis_cyl(FOOT_BORE_D, E, d_down, -2, FOOT_BORE_DEPTH))
    foot = foot.cut(cyl(1.2, -1, FOOT_FLOOR + 0.5, -FOOT_OFFSET + FOOT_BORE_DEPTH * math.sin(th), 0))
    s_pin = FOOT_PIN_FROM_MOUTH
    pc = (E[0] + d_down[0] * s_pin, 0.0, E[2] + d_down[2] * s_pin)
    foot = foot.cut(line_cyl(FOOT_PIN_D, (pc[0], -FOOT_D, pc[2]), (pc[0], FOOT_D, pc[2])))
    return foot


def make_ring():
    """TPU-stötring (2 st), axeln lodrät vid utskrift. 45°-ramper, plan läpp i varje ände."""
    r0 = RING_ID / 2 + 0.0
    r1 = r0 + RING_LIP
    R = RING_OD / 2
    ramp = R - r1
    crest = RING_LEN - 2 * ramp
    assert crest > 4.0
    ring = rev([(r0, 0), (r1, 0), (R, ramp), (R, ramp + crest), (r1, RING_LEN), (r0, RING_LEN)])
    zc = RING_LEN / 2
    for az in RING_SCREW_AZ:
        ring = ring.cut(zrot(line_cyl(M25_CLEAR_D, (r0 - 1, 0, zc), (R + 1, 0, zc)), az))
        ring = ring.cut(zrot(line_cyl(RING_COUNTERBORE_D, (r0 + RING_BASE_T, 0, zc), (R + 1, 0, zc)), az))
    return ring


def make_anchor_plate(z_center=0.0):
    """Ankarplatta Ø70x5 (stål, ej utskriven). M6-gängad (Ø5 gängborr). Referens-STL/DXF. Kanter R0,5."""
    z0 = z_center - ANCHOR_PLATE_T / 2
    p = cyl(ANCHOR_PLATE_D, z0, z0 + ANCHOR_PLATE_T)
    p = p.cut(cyl(PLATE_TAP_D, z0 - 1, z0 + ANCHOR_PLATE_T + 1))
    for k in range(4):
        a = math.radians(45 + 90 * k)
        p = p.cut(cyl(ANCHOR_FLOW_D, z0 - 1, z0 + ANCHOR_PLATE_T + 1, ANCHOR_FLOW_R * math.cos(a), ANCHOR_FLOW_R * math.sin(a)))
    p = p.cut(cyl(ANCHOR_CABLE_D, z0 - 1, z0 + ANCHOR_PLATE_T + 1, GLAND_X, 0))
    try:
        p = p.faces(">Z or <Z").edges("%Circle").fillet(ANCHOR_PLATE_R)
    except Exception:
        try:
            p = p.faces(">Z or <Z").edges("%Circle").chamfer(ANCHOR_PLATE_R)
        except Exception:
            pass
    return p


def export_anchor_dxf(fname):
    import ezdxf
    doc = ezdxf.new("R2010"); doc.units = 4; msp = doc.modelspace()
    msp.add_circle((0, 0), ANCHOR_PLATE_D / 2)
    msp.add_circle((0, 0), PLATE_TAP_D / 2)          # M6-gänga (gängborr Ø5,0) – gänga efter skärning
    for k in range(4):
        a = math.radians(45 + 90 * k)
        msp.add_circle((ANCHOR_FLOW_R * math.cos(a), ANCHOR_FLOW_R * math.sin(a)), ANCHOR_FLOW_D / 2)
    msp.add_circle((GLAND_X, 0), ANCHOR_CABLE_D / 2)
    doc.saveas(fname)


def us_cable_solid():
    """DYP-kabeln (Ø4, axiellt ur baksidan) + ANTAGET böjskyddskuvert, sedan böj mot plattans kabelhål vid +X.
    Böjskyddets mått är antagna – mät den riktiga givaren."""
    z0 = US_LEN - US_FACE_PROTRUDE          # bakkant = 34
    boot = cyl(US_STRAIN_D, z0 - 0.5, z0 + US_STRAIN_LEN)
    z_boot = z0 + US_STRAIN_LEN
    # Ø4 från böjskyddets topp till en punkt 2 mm under plattan, redan centrerad i Ø12-hålet, sedan lodrätt genom hålet.
    # Så kabeln är helt inne i hålet när den når plattan och möter aldrig stången (som börjar på axeln vid Z=ROD_BOTTOM_Z).
    p0 = (0.0, 0.0, z0)
    p1 = (0.0, 0.0, z_boot)
    p2 = (GLAND_X, 0.0, ANCHOR_Z0 - 2.0)
    p3 = (GLAND_X, 0.0, ANCHOR_Z1 + 20.0)
    cable = line_cyl(US_CABLE_D, p0, p1).union(line_cyl(US_CABLE_D, p1, p2)).union(line_cyl(US_CABLE_D, p2, p3))
    return boot.union(cable)


# =====================================================================================
# 4. MONTERING (för bilder / kontroller)
# =====================================================================================
def tf_top():     return lambda s: s.translate((0, 0, Z_CAP_RIM))
def tf_body():    return lambda s: s.translate((0, 0, BODY_Z0_ASM))
def tf_bottom():  return lambda s: s.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, Z_BOTTOM_RIM))

def skid_bar_points(az):
    """(spets, övre ände) för stången i monteringskoordinater."""
    th, v, s_entry = skid_axis()
    a = math.radians(az)
    def P(s):
        r = SKID_TIP_R + v[0] * s
        Z = -SKID_TIP_TO_FACE + v[1] * s
        return (r * math.cos(a), r * math.sin(a), Z)
    return P(0.0), P(SKID_BAR_LEN)

# =====================================================================================
# 5. EXPORT
# =====================================================================================
def export_all(outdir="."):
    parts = {}
    parts["lod_topp"] = top_to_print(make_top())
    parts["lod_kropp"] = make_body()
    parts["lod_botten"] = make_bottom()
    parts["lod_skidfot"] = make_foot()
    parts["lod_stotring"] = make_ring()
    parts["lod_ankarplatta"] = make_anchor_plate(0.0).translate((0, 0, ANCHOR_PLATE_T / 2))
    for name, wp in parts.items():
        cq.exporters.export(wp, os.path.join(outdir, name + ".stl"), tolerance=0.03, angularTolerance=0.1)
        bb = wp.val().BoundingBox()
        print(f"{name}: vol={wp.val().Volume()/1000:.1f} cm3  bbox={bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f}")
    export_anchor_dxf(os.path.join(outdir, "lod_ankarplatta.dxf"))
    return parts


if __name__ == "__main__":
    assert 0 <= ANCHOR_Z0 - ROD_BOTTOM_Z <= 1.0 + 1e-9, "stången ska sticka ut 0–1 mm under plattan"
    assert ROD_BOTTOM_Z - US_LEN >= US_CABLE_FREE, "för liten fri höjd över sensorns bakkant"
    w_top = FOOT_D / 2 - FOOT_OFFSET - FOOT_BORE_D / 2
    assert w_top + 1e-9 >= FOOT_WALL_MIN, f"fotens innervägg vid toppen {w_top:.2f} mm < {FOOT_WALL_MIN} mm"
    print(f"US_VARIANT={US_VARIANT} ({US_VARIANTS[US_VARIANT]['name']}), strålvinkel {US_BEAM_DEG}°, blindzon {US_DEAD_BAND/10:.0f} cm")
    print(f"SKID_TIP_R={SKID_TIP_R}, FOOT_OFFSET={FOOT_OFFSET}, lutning {SKID_LEAN_DEG:.2f}°, mark {GROUND_TO_FACE} mm under sensorytan")
    print(f"N1: LEN_BOTTOM={LEN_BOTTOM}, ANCHOR_PLATE_Z={ANCHOR_PLATE_Z}, ROD_BOTTOM_Z={ROD_BOTTOM_Z}, "
          f"fri höjd {ROD_BOTTOM_Z-US_LEN:.1f} mm, PS_Z={PS_Z}, PS_PORT_TO_GROUND={PS_PORT_TO_GROUND}, RING_Z_BOT_ASM={RING_Z_BOT_ASM}")
    export_all(".")
