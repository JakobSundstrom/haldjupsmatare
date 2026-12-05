"""Massa-, volym- och ballastberäkning. Kör: .venv-cq/bin/python massa.py"""
import math, json, numpy as np, trimesh
import cadquery as cq
import lod

# --- utskrivna delars massa (uppskattning: 5 väggar -> 2,1 mm skal på alla ytor, resten 15 % infill) ---
def printed_mass(fname, rho, infill=0.15, skin=2.1):
    m = trimesh.load(fname)
    V = m.volume; A = m.area
    Vs = min(V, A * skin)
    return rho * (Vs + infill * (V - Vs)) / 1000.0, V / 1000.0, rho * V / 1e6 * 1000
parts = {}
for f, rho in (("lod_topp.stl", lod.RHO_PETG), ("lod_kropp.stl", lod.RHO_PETG), ("lod_botten.stl", lod.RHO_PETG), ("lod_fjaderben.stl", lod.RHO_TPU)):
    est, v, solid = printed_mass(f, rho, infill=0.15 if "fjader" not in f else 0.25, skin=2.1 if "fjader" not in f else 3.0)
    parts[f] = (est, v, solid)
    print(f"{f}: volym {v:.1f} cm3, massa solid {solid:.0f} g, uppskattning (5 väggar/15% infill) {est:.0f} g")
m_top, m_body, m_bot, m_leg = (parts[k][0] for k in ("lod_topp.stl", "lod_kropp.stl", "lod_botten.stl", "lod_fjaderben.stl"))
# skidor ingår i bottendelen
m_printed = m_top + m_body + m_bot
m_legs = 6 * m_leg
HW = 15 + 31 + 74 + 12 + 15 + 25   # skruvar+muttrar, US 31 g, tryck 74 g, M12-förskruvning 12 g, ögonskruv 15 g, ~0,3 m kabel + lödning/krympslang
print(f"Utskrivet PETG ≈ {m_printed:.0f} g, TPU-ben 6 st ≈ {m_legs:.0f} g, sensorer/hårdvara ≈ {HW} g")

# --- hålrumsvolym (monterad) ---
def rev(pts): return lod.rev(pts)
env_top = rev([(0, 0), (lod.R_OUT, 0), (lod.R_OUT, lod.TOP_CYL_H), (lod.TOP_FLAT_R, lod.LEN_TOP), (0, lod.LEN_TOP)]).translate((0, 0, lod.Z_CAP_RIM))
env_body = lod.cyl(2 * lod.R_OUT, lod.Z_BOTTOM_RIM, lod.Z_CAP_RIM)
env_bot = rev([(0, 0), (lod.R_OUT, 0), (lod.R_OUT, 40), (26, 59), (0, 59)])
env_bot = env_bot.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, lod.Z_BOTTOM_RIM))
env = env_top.union(env_body).union(env_bot)
V_env = env.val().Volume() / 1000
# skidor, ben, plattor ger extra undanträngning
V_skids = 3 * math.pi * (lod.SKID_D / 2) ** 2 * (lod.SKID_TIP_TO_FACE + 8) / 1000
V_legs = 6 * 3.2
V_disp = V_env + V_skids + V_legs
print(f"Yttre volym (kapsling) {V_env:.0f} cm3; med skidor och ben undanträngs ≈ {V_disp:.0f} cm3 vatten = {V_disp:.0f} g flytkraft")

top = lod.make_top().translate((0, 0, lod.Z_CAP_RIM))
body, _ = lod.make_body(); body = body.translate((0, 0, lod.Z_BOTTOM_RIM - lod.SPIGOT_LEN))
sk = lod.SKID_AZ; lod.SKID_AZ = ()
bot = lod.make_bottom().rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, lod.Z_BOTTOM_RIM)); lod.SKID_AZ = sk
void = env.cut(top).cut(body).cut(bot)
V_void_tot = void.val().Volume() / 1000
bore = lod.cyl(lod.TUBE_ID, lod.Z_BOTTOM_RIM - lod.SPIGOT_LEN, lod.Z_CAP_RIM, lod.TUBE_X, 0)
void_ann = void.cut(bore)
V_bore = bore.val().Volume() / 1000 * 1.0
# givarnas volym (grov): ultraljud Ø19x34 + mutter, tryck 60 mm Ø25 ~ hex
V_sens = (math.pi * 9.5 ** 2 * 30 + math.pi * 14 ** 2 * 5 + math.pi * 12.5 ** 2 * 49 + 14 * 14 * 24 * 0.9) / 1000
print(f"Hålrum totalt {V_void_tot:.0f} cm3 (varav kabelrörets hål ≈ {V_bore:.0f} cm3), givare tar ≈ {V_sens:.0f} cm3")

# kumulativ ringformad volym uppifrån räknat från botten (Z=0 uppåt)
zs = list(range(0, int(lod.LEN_TOTAL) + 1, 5))
cum = []
prev = 0.0
for z in zs[1:]:
    box = lod.box(-60, 60, -60, 60, 0, z)
    v = void_ann.intersect(box).val().Volume() / 1000 if void_ann.intersect(box).vals() else 0.0
    cum.append((z, v))
def vol_below(z):
    for (zz, v) in cum:
        if zz >= z: return v
    return cum[-1][1]
RHO_B = lod.SHOT_PACK * lod.RHO_STEEL + (1 - lod.SHOT_PACK) * lod.RHO_EPOXY
print(f"Ballastblandning (stålkulor {lod.SHOT_PACK*100:.0f} vol-% + epoxi) ≈ {RHO_B:.2f} g/cm3")

V_void_ann_total = void_ann.val().Volume() / 1000
rows = []
base_mass = m_printed + m_legs + HW
def mass_for_height(h):
    Vb = vol_below(h)                       # volym ringformig kammare 0..h
    # (givarna ligger i övre/nedre kanterna: räkna bort ultraljudets del i nedre 40 mm)
    V_us_low = (math.pi * 9.5 ** 2 * 30 + math.pi * 14 ** 2 * 5) / 1000
    Vb_eff = max(Vb - V_us_low, 0)
    V_epoxy = (V_void_ann_total - Vb) + V_bore - (V_sens - V_us_low)
    V_epoxy_tot = V_epoxy + (Vb - Vb_eff)       # hålrum runt US utan kulor (epoxi)
    shot_mass = lod.SHOT_PACK * lod.RHO_STEEL * Vb_eff
    epoxy_mass = lod.RHO_EPOXY * (V_epoxy_tot + (1 - lod.SHOT_PACK) * Vb_eff)
    return base_mass + shot_mass + epoxy_mass, shot_mass, epoxy_mass, V_epoxy_tot + (1 - lod.SHOT_PACK) * Vb_eff
print("\nBallasthöjd h (mm över sensorytan) -> total massa:")
for h in (0, 20, 40, 60, 80, 100, 120, 140, 160, 175):
    M, sm, em, ve = mass_for_height(h)
    print(f"  h={h:3d}: total {M:6.0f} g  (stålkulor {sm:5.0f} g, epoxi {em:4.0f} g = {ve:4.0f} cm3)   netto i vatten {M - V_disp:6.0f} g")
print("\nMål -> nödvändig ballasthöjd:")
targets = {}
for tgt in (1000, 1500, 1800, 2000):
    hh = None
    for h in range(0, 176):
        if mass_for_height(h)[0] >= tgt: hh = h; break
    if hh is None: print(f"  {tgt} g: kan ej nås med stålkulor i hela kammaren"); continue
    M, sm, em, ve = mass_for_height(hh)
    targets[tgt] = (hh, sm, em, ve, M)
    print(f"  {tgt} g -> h≈{hh} mm: stålkulor ≈ {sm:.0f} g, epoxi ≈ {ve:.0f} cm3 ≈ {em:.0f} g, (beräknat {M:.0f} g)")
json.dump({"V_disp": V_disp, "V_env": V_env, "V_void": V_void_tot, "V_bore": V_bore, "m_printed": m_printed, "m_legs": m_legs,
           "HW": HW, "targets": {str(k): v for k, v in targets.items()}, "parts": {k: v for k, v in parts.items()}}, open("massa.json", "w"), indent=1)
# minimum massa (ingen ballast, bara epoxi)
M0 = mass_for_height(0)
print(f"\nUtan stålkulor (bara epoxi): {M0[0]:.0f} g -> flyter ({M0[0]-V_disp:+.0f} g netto)")

# ============ Scenarier (för README) ============
print("\n=== Scenarier ===")
RHO_FOAM = 0.04
Z_body_top = lod.Z_CAP_RIM
def scenario(name, h, f_disp, rho_fill=RHO_FOAM):
    Vb = vol_below(h); V_us_low = (math.pi * 9.5 ** 2 * 30 + math.pi * 14 ** 2 * 5) / 1000
    Vb_eff = max(Vb - V_us_low, 0)
    V_up_body = vol_below(Z_body_top) - Vb                  # ringkammare ovanför ballasten, i kroppen
    V_disp_fill = f_disp * V_up_body
    V_ann = V_void_ann_total
    V_epoxy = (V_ann - Vb) - V_disp_fill + V_bore - (V_sens - V_us_low) + (Vb - Vb_eff) + (1 - lod.SHOT_PACK) * Vb_eff
    shot = lod.SHOT_PACK * lod.RHO_STEEL * Vb_eff
    M = base_mass + shot + lod.RHO_EPOXY * V_epoxy + rho_fill * V_disp_fill
    # tyngdpunkt (z över sensorytan): bygg massprofil per 5 mm
    z_edges = [z for z, _ in cum]; vprev = 0.0; moment = 0.0; mm = 0.0
    for z, v in cum:
        dv = v - vprev; zc = z - 2.5; vprev = v
        if z <= h:                       # ballastzon
            dm = dv * (RHO_B)
        elif z <= Z_body_top:
            dm = dv * (lod.RHO_EPOXY * (1 - f_disp) + rho_fill * f_disp)
        else:
            dm = dv * lod.RHO_EPOXY
        moment += dm * zc; mm += dm
    # kabelrör/sensorer/hårdvara/PETG/TPU
    spans = [(lod.Z_CAP_RIM, lod.LEN_TOTAL, m_top), (lod.Z_BOTTOM_RIM, lod.Z_CAP_RIM, m_body), (-lod.SKID_TIP_TO_FACE, lod.Z_BOTTOM_RIM, m_bot)]
    for z0, z1, mp in spans:
        moment += mp * (z0 + z1) / 2; mm += mp
    moment += (V_bore * lod.RHO_EPOXY) * (lod.Z_BOTTOM_RIM + lod.Z_CAP_RIM) / 2; mm += V_bore * lod.RHO_EPOXY
    moment += m_legs * 110; mm += m_legs
    moment += HW * 120; mm += HW
    zcg = moment / mm
    print(f"{name:42s} total {M:5.0f} g | kulor {shot:4.0f} g | epoxi {V_epoxy:4.0f} cm3 ({lod.RHO_EPOXY*V_epoxy:4.0f} g) | skum {V_disp_fill:4.0f} cm3 | "
          f"netto i vatten {M - V_disp:+5.0f} g | tyngdpunkt ≈ {zcg:3.0f} mm över sensorytan (mitt = 110)")
    return M, shot, V_epoxy, V_disp_fill, M - V_disp, zcg
scen = {}
scen["A"] = scenario("A: bara epoxi", 0, 0.0)
scen["B"] = scenario("B: kulor h=40 + epoxi", 40, 0.0)
scen["C"] = scenario("C: kulor h=40 + 60% skumfyllnad ovan", 40, 0.6)
scen["D"] = scenario("D: kulor h=60 + 70% skumfyllnad ovan", 60, 0.7)
scen["E"] = scenario("E: kulor h=30 + 70% skumfyllnad ovan", 30, 0.7)
scen["G"] = scenario("G: kulor h=40 + lättviktsepoxi (glasbubblor 0,65) i kroppen", 40, 1.0, 0.65)
scen["H"] = scenario("H: kulor h=30 + lättviktsepoxi (0,65) i kroppen", 30, 1.0, 0.65)
scen["F"] = scenario("F: kulor h=50 + 90% skumfyllnad ovan", 50, 0.9)
print(f"V_void_ann_total={V_void_ann_total:.0f}, vol(≤40)={vol_below(40):.0f}, vol(≤60)={vol_below(60):.0f}, vol(body top)={vol_below(Z_body_top):.0f}")
json.dump({k: v for k, v in scen.items()}, open("massa_scenarier.json", "w"), indent=1)
