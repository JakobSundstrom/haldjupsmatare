"""Massa-, volym- och flytkraftsberäkning (runda 2). Kör: .venv-cq/bin/python massa.py
   Hålrum och undanträngning beräknas ur de faktiska STL-näten (tvärsnittsareor per 2 mm i Z, shapely).
   Inga blyvikter; stålkulor bara som alternativ om nettovikten blir för låg."""
import math, json, warnings
import numpy as np, trimesh
from shapely.geometry import Point
from shapely.ops import unary_union
warnings.filterwarnings("ignore")
import lod, assembly_mesh as A

# ---------------- utskrivna delar (massa: 5 väggar ≈ 2,1 mm skal + 15 % infill; TPU 3 mm skal + 20 %) ----------------
def printed_mass(fname, rho, infill, skin):
    m = trimesh.load(fname)
    V = m.volume; Ar = m.area
    Vs = min(V, Ar * skin)
    return rho * (Vs + infill * (V - Vs)) / 1000.0, V / 1000.0, m
mt, vt, _ = printed_mass("lod_topp.stl", lod.RHO_PETG, 0.15, 2.1)
mk, vk, _ = printed_mass("lod_kropp.stl", lod.RHO_PETG, 0.15, 2.1)
mb, vb, _ = printed_mass("lod_botten.stl", lod.RHO_PETG, 0.15, 2.1)
mr, vr, _ = printed_mass("lod_stotring.stl", lod.RHO_TPU, 0.20, 3.0)
mf, vf, _ = printed_mass("lod_skidfot.stl", lod.RHO_TPU, 0.30, 3.0)
print(f"PETG: topp {vt:.0f} cm3 -> {mt:.0f} g | kropp {vk:.0f} cm3 -> {mk:.0f} g | botten {vb:.0f} cm3 -> {mb:.0f} g")
print(f"TPU:  stötring {vr:.0f} cm3 -> {mr:.0f} g (x2) | skidfot {vf:.1f} cm3 -> {mf:.1f} g (x3)")
m_petg = mt + mk + mb; m_tpu = 2 * mr + 3 * mf

# ---------------- stål ----------------
m_bars = 3 * math.pi * (lod.SKID_D / 2) ** 2 * lod.SKID_BAR_LEN * lod.RHO_STEEL / 1000
m_rod = math.pi * 3.0 ** 2 * lod.ROD_LEN * lod.RHO_STEEL / 1000 * 0.93        # gängstång ≈ 93 % av nominell massa
V_plate = lod.make_anchor_plate(0).val().Volume() / 1000
m_plate = V_plate * lod.RHO_STEEL
m_fast = 2 + 15 + 3             # kontramutter DIN 439 M6 (~2 g), ögonmutter (~15 g), hylsor/skruvar (grov)
m_steel = m_bars + m_rod + m_plate + m_fast
print(f"Stål: 3 stänger Ø8x135 {m_bars:.0f} g, M6x200 stång {m_rod:.0f} g, plåt Ø70x5 {m_plate:.0f} g ({V_plate:.1f} cm3), kontramutter/ögonmutter {m_fast} g -> {m_steel:.0f} g")

# ---------------- elektronik, kabel, skruv ----------------
HW = 50 + 74 + 12 + 15 + 25      # US-sensor inkl. kabel 50, tryckgivare 74, M12-förskruvning 12, M2.5-skruvar 15, kabel/lödning/krympslang 25
print(f"Elektronik/kabel/skruv ≈ {HW} g")

# ---------------- hålrum: tvärsnittsareor ur näten ----------------
parts = A.build(with_sensors=False)
printed = [parts["topp"], parts["kropp"], parts["botten"]]
def env_r(Z):
    # ytterprofil (monterat): botten kon 26->45 på Z 0..19, cylinder, topplock cylinder till Z 207 sedan kon till 32 vid Z 220
    if Z < 0 or Z > lod.LEN_TOTAL: return 0.0
    if Z <= 19: return 26.0 + Z
    if Z <= lod.Z_CAP_RIM + lod.TOP_CYL_H: return 45.0
    return 45.0 - (Z - (lod.Z_CAP_RIM + lod.TOP_CYL_H))
def polys_at(m, Z):
    s = m.section(plane_origin=(0, 0, Z), plane_normal=(0, 0, 1))
    if s is None: return None
    p, T = s.to_2D()
    polys = p.polygons_full
    # tillbaka till XY (to_2D ger egen koordinatram): använd transformen
    Tinv = np.linalg.inv(T)
    out = []
    from shapely import affinity
    for g in polys:
        # applicera Tinv (affin 2D del)
        M = Tinv
        out.append(affinity.affine_transform(g, [M[0, 0], M[0, 1], M[1, 0], M[1, 1], M[0, 3], M[1, 3]]))
    return out
dz = 2.0
Zs = np.arange(dz / 2, lod.LEN_TOTAL, dz)
void_area = []
for Z in Zs:
    env = Point(0, 0).buffer(env_r(Z), 128)
    mat = []
    for m in printed:
        pl = polys_at(m, Z)
        if pl: mat += pl
    void = env.difference(unary_union(mat)) if mat else env
    void_area.append(void.area)
void_area = np.array(void_area)
V_void = void_area.sum() * dz / 1000
zb, zc = lod.Z_BOTTOM_RIM, lod.Z_CAP_RIM
print(f"Hålrum totalt (att gjuta) ≈ {V_void:.0f} cm3 (varav kropp Z {zb:.0f}–{zc:.0f}: {void_area[(Zs>=zb)&(Zs<zc)].sum()*dz/1000:.0f}, "
      f"topp Z>{zc:.0f}: {void_area[Zs>=zc].sum()*dz/1000:.0f}, botten Z<{zb:.0f}: {void_area[Zs<zb].sum()*dz/1000:.0f})")
zb, zc = lod.Z_BOTTOM_RIM, lod.Z_CAP_RIM
body_slab = (Zs >= zb) & (Zs < zc)
print(f"  tvärsnittsarea hålrum i kroppen ≈ {void_area[body_slab].mean()/100:.1f} cm2 -> 150 ml ≈ {150/(void_area[body_slab].mean()/100)*10:.0f} mm lagerhöjd")

# inlagda delar (undantränger harts)
def vol_mesh(wp):
    import tempfile, os, cadquery as cq
    f = tempfile.mktemp(suffix=".stl"); cq.exporters.export(wp, f, tolerance=0.02, angularTolerance=0.05)
    m = trimesh.load(f); os.remove(f); return m.volume / 1000
V_us = vol_mesh(A.us_solid()) - 0.0
V_ps = vol_mesh(A.ps_solid())
V_rod = vol_mesh(A.rod_solid()) - math.pi * 5 ** 2 * 10 / 1000 * 0       # stång + mutter + ögonmutterns skaft (del av skaftet ligger utanför, grovt)
V_ins = V_us + V_ps + V_rod + V_plate + 3.0                 # +3 cm3 kabel
V_ins -= math.pi * 5 ** 2 * 10 / 1000                       # ögonmutterns skaft sitter utanför locket
print(f"Inlagda delar i hålrummet: US {V_us:.0f}, tryckgivare {V_ps:.0f}, stång+mutter {V_rod:.0f}, platta {V_plate:.0f}, kabel 3 => {V_ins:.0f} cm3")
V_epoxy = V_void - V_ins
n_pours = V_epoxy / 150.0
print(f"Harts (gjutharts, {lod.RHO_EPOXY} g/cm3): {V_epoxy:.0f} cm3 ≈ {V_epoxy*lod.RHO_EPOXY:.0f} g -> {n_pours:.1f} hällningar à 150 ml")

# ---------------- undanträngning (flytkraft) ----------------
V_env = sum(math.pi * env_r(Z) ** 2 * dz for Z in Zs) / 1000
V_bars_out = 3 * math.pi * (lod.SKID_D / 2) ** 2 * lod.SKID_TIP_TO_FACE / 1000
V_feet_out = 3 * math.pi * (lod.FOOT_D / 2) ** 2 * lod.FOOT_H / 1000
V_rings_out = 2 * vr                        # solid utsida (infill slutet av yttre skal)
V_boss_out = 3 * 1.0                        # bossar utanför konen (grov)
V_eye = 3.0                                 # ögonmutter + stång ovanför locket
V_disp = V_env + V_bars_out + V_feet_out + V_rings_out + V_boss_out + V_eye
print(f"Kapslingens yttre volym {V_env:.0f} cm3; + stänger {V_bars_out:.0f} + fötter {V_feet_out:.0f} + stötringar {V_rings_out:.0f} + bossar {V_boss_out:.0f} + öga {V_eye:.0f} => undanträngd vattenvolym {V_disp:.0f} cm3 = {V_disp:.0f} g flytkraft")

# ---------------- tyngdpunkt / lyftcentrum ----------------
def mass_cg(rho_body_fill, rho_top_fill, rho_bot_fill, shot_mass=0.0, shot_z=20.0, label=""):
    """rho_*_fill = densitet på fyllnaden (g/cm3) i kropp, topp och botten. Fyllnaden = hålrum − inlagt."""
    ins_area_frac = V_ins / V_void
    M = 0.0; mom = 0.0
    for Z, a in zip(Zs, void_area):
        rho = rho_bot_fill if Z < lod.Z_BOTTOM_RIM else (rho_body_fill if Z < lod.Z_CAP_RIM else rho_top_fill)
        dm = a * dz / 1000 * (1 - ins_area_frac) * rho
        M += dm; mom += dm * Z
    fill_mass = M
    # fasta delar (centrum grovt): massor och Z-tyngdpunkt
    Zc = lambda m: float(m.center_mass[2])
    items = [(mt, lod.Z_CAP_RIM + 25), (mk, (lod.Z_BOTTOM_RIM + lod.Z_CAP_RIM) / 2), (mb, lod.Z_BOTTOM_RIM / 2),
             (2 * mr, (lod.Z_CAP_RIM + lod.RING_Z_TOP_CAP + lod.RING_Z_BOT_ASM) / 2), (3 * mf, -lod.GROUND_TO_FACE + 8),
             (m_bars, -55), (m_rod, 135), (m_plate, lod.ANCHOR_PLATE_Z), (m_fast, 150),
             (50, 17), (74, 72), (12, 200), (15, 110), (25, 100), (shot_mass, shot_z)]
    for m_, z_ in items:
        M += m_; mom += m_ * z_
    return M, mom / M, fill_mass
# flytcentrum
mom_b = 0.0
for Z in Zs: mom_b += math.pi * env_r(Z) ** 2 * dz / 1000 * Z
mom_b += V_bars_out * (-50) + V_feet_out * (-97) + V_rings_out * ((lod.Z_CAP_RIM + lod.RING_Z_TOP_CAP + lod.RING_Z_BOT_ASM) / 2) + V_boss_out * 10 + V_eye * 232
Zcb = mom_b / V_disp
print(f"Flytcentrum (Z över sensorytan) ≈ {Zcb:.0f} mm")

print("\n=== Scenarier (alla: ingen bly) ===")
RHO_LW = 0.65      # epoxi + glasbubblor (3M K1 el. liknande), uppskattning
scen = {}
def scenario(name, rb, rt, rbo, shot=0.0):
    M, zcg, fm = mass_cg(rb, rt, rbo, shot_mass=shot)
    net = M - V_disp
    scen[name] = dict(M=M, net=net, zcg=zcg, fill=fm)
    print(f"{name:62s} total {M:5.0f} g | netto i vatten {net:+5.0f} g | tyngdpunkt Z={zcg:4.0f} (flytcentrum {Zcb:.0f}) | fyllnad {fm:4.0f} g")
    return M, net
R = lod.RHO_EPOXY
scenario("A: bara gjutharts överallt (1,15 g/cm3)", R, R, R)
scenario("B: lättviktsharts (0,65) i kroppen, harts i topp/botten", RHO_LW, R, R)
scenario("C: lättviktsharts i kropp + topp, harts i botten", RHO_LW, RHO_LW, R)
scenario("D: lättviktsharts i kropp + topp, botten med stålkulor 150 g", RHO_LW, RHO_LW, R, shot=150)
scenario("E: som A men +300 g stålkulor i botten (sämre: svårt att få in)", R, R, R, shot=300)
V_body_void = void_area[body_slab].sum() * dz / 1000 * (1 - V_ins / V_void)
print(f"\nKroppens hårda fyllnad (Z {lod.Z_BOTTOM_RIM:.0f}–{lod.Z_CAP_RIM:.0f}): {V_body_void:.0f} cm3; per hällning à 150 ml: {V_body_void/150:.1f} st i kroppen")
json.dump(dict(V_disp=V_disp, V_env=V_env, V_void=V_void, V_epoxy=V_epoxy, V_ins=V_ins, m_petg=m_petg, m_tpu=m_tpu, m_steel=m_steel, HW=HW,
               m_bars=m_bars, m_rod=m_rod, m_plate=m_plate, Zcb=Zcb, scenarios=scen, n_pours=n_pours), open("massa.json", "w"), indent=1)
