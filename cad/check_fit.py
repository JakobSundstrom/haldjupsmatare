"""Kontroller (runda 4): kollisioner givare/stång/platta/skidor, ledernas skruvhål, ljudkon-marginaler, överhäng."""
import math, numpy as np, trimesh
import cadquery as cq
import lod, assembly_mesh as A

def vol(wp):
    try:
        return wp.val().Volume() if wp.vals() else 0.0
    except Exception:
        return 0.0
def inter(a, b): return vol(a.intersect(b))

P = A.assembly_cq()
print(f"=== Variant: {lod.US_VARIANT} ({lod.US_VARIANTS[lod.US_VARIANT]['name']}) ===\n")
print("--- Kollisioner (mm3; ~0 = OK) i monterat läge ---")
us = A.us_solid(); rod = A.rod_solid()
for name, af, bd, tot, tl in (("tryckgivare antagen AF24 Ø25 L60", 24, 25, 60, 11), ("tryckgivare stor AF27 Ø28 L66", 27, 28, 66, 12)):
    ps = A.ps_solid(af, bd, tot, tl)
    print(f"{name}: mot kropp {inter(ps, P['kropp']):.0f}, botten {inter(ps, P['botten']):.0f}, platta {inter(ps, P['plate']):.0f}, "
          f"stång/muttrar {inter(ps, rod):.0f}, topp {inter(ps, P['topp']):.0f}")
    bb = ps.val().BoundingBox(); print(f"   givarens Z {bb.zmin:.1f}..{bb.zmax:.1f} (platta topp {lod.ANCHOR_Z1}), y {bb.ymin:.1f}..{bb.ymax:.1f}, "
          f"x {bb.xmin:.1f}..{bb.xmax:.1f}")
print(f"ultraljudssensor: mot botten {inter(us, P['botten']):.0f}, platta {inter(us, P['plate']):.0f}, stång {inter(us, rod):.0f}")
free = lod.ROD_BOTTOM_Z - lod.US_LEN
print(f"   stången slutar i plattans underkant Z={lod.ROD_BOTTOM_Z:.1f}; sensorns bakkant Z={lod.US_LEN:.1f} => fri höjd {free:.1f} mm (krav ≥ {lod.US_CABLE_FREE:.0f} mm, {'OK' if free >= lod.US_CABLE_FREE - 1e-6 else 'UNDERKÄNT'})")
print(f"platta: mot kropp {inter(P['plate'], P['kropp']):.0f}, botten {inter(P['plate'], P['botten']):.0f}, stång {inter(P['plate'], rod):.0f} (M6-gänga: förväntat ingrepp >0)")
print(f"stång (Ø6) mot kropp/stångrör {inter(rod, P['kropp']):.0f}, topp {inter(rod, P['topp']):.0f}, botten {inter(rod, P['botten']):.0f}")
print(f"stålstänger mot botten (hålen Ø8,3) {inter(P['bars'], P['botten']):.0f}, mot platta {inter(P['bars'], P['plate']):.0f}, mot fötter {inter(P['bars'], P['feet']):.0f} (förväntat >0: presspassning)")
print(f"skid-bossar mot platta: {inter(P['botten'], P['plate']):.0f}")
rt, rb = A.rings_cq()
print(f"stötringar mot topp {inter(rt, P['topp']):.0f}, botten {inter(rb, P['botten']):.0f}, kropp {inter(rt, P['kropp']) + inter(rb, P['kropp']):.0f}")

# --- N1: DYP-kabel axiellt + böjskyddskuvert ---
cab = lod.us_cable_solid()
print("\n--- N1: ultraljudskabel Ø4 (axiell) + ANTAGET böjskyddskuvert Ø8×8 ---")
print(f"kabel/böjskydd mot stång {inter(cab, rod):.0f} mm3 (ska vara 0), mot platta {inter(cab, P['plate']):.0f} (0 om den går i Ø12-hålet), "
      f"mot botten {inter(cab, P['botten']):.0f}, mot kropp {inter(cab, P['kropp']):.0f}")
# hur mycket av kuvertet som ligger i zonen Z=34..ROD_BOTTOM_Z på axeln
axis_zone = lod.cyl(lod.US_STRAIN_D + 0.2, lod.US_LEN, lod.ROD_BOTTOM_Z)
print(f"  böjskydd+kabel i den fria zonen (Z {lod.US_LEN:.0f}–{lod.ROD_BOTTOM_Z:.0f}): volym {vol(cab.intersect(axis_zone)):.0f} mm3")
print(f"  konstanter: PS_Z={lod.PS_Z:.1f}, PS_PORT_TO_FACE={lod.PS_PORT_TO_FACE:.1f}, PS_PORT_TO_GROUND={lod.PS_PORT_TO_GROUND:.1f}, "
      f"FOOT_OFFSET={lod.FOOT_OFFSET:.1f}, EYE_CLEAR={lod.EYE_CLEAR:.1f}, ANCHOR_PLATE_Z={lod.ANCHOR_PLATE_Z:.1f}")

print("\n--- Leder: skruvhål hylsa <-> pilothål tapp (monteringsazimut) ---")
for nm, zc, hylsa, tapp, rng in (("botten/kropp", lod.Z_BOTTOM_RIM - lod.JOINT_SCREW_Z, P['botten'], P['kropp'], None),
                                 ("kropp/topp", lod.Z_CAP_RIM + lod.JOINT_SCREW_Z, P['topp'], P['kropp'], None)):
    for az in lod.JOINT_SCREW_AZ + (50.0,):
        h = lod.zrot(lod.line_cyl(2.0, (lod.R_SOCKET + 0.1, 0, zc), (lod.R_OUT - 0.2, 0, zc)), az)
        t = lod.zrot(lod.line_cyl(1.6, (lod.R_SPIGOT - 1.3, 0, zc), (lod.R_SPIGOT - 0.05, 0, zc)), az)
        print(f"  {nm} az={az:5.0f}°: hål i hylsväggen fritt={vol(h) - inter(h, hylsa) > 0.97*vol(h)}, pilothål i tappen fritt={vol(t) - inter(t, tapp) > 0.97*vol(t)}"
              + ("   <- (kontroll: fel azimut ska ge False)" if az == 50.0 else ""))

print("\n--- N2: stötringens pilothål mot hålrum (krav ≥ 1,5 mm) ---")
bot_print = trimesh.load("lod_botten.stl")
zp = lod.Z_BOTTOM_RIM - lod.RING_Z_BOT_ASM   # utskrifts-z för pilothålen
print(f"  pilothål i bottendelen: utskrifts-z={zp:.1f}, spets vid r={lod.R_OUT - lod.PILOT_DEPTH:.1f}")
for az in lod.RING_SCREW_AZ:
    a = math.radians(-az)   # sign=-1 i make_bottom
    d = np.array([math.cos(a), math.sin(a), 0.0])
    # stråle inifrån (r=30) radiellt ut, flera träffar
    org = d * 30.0 + np.array([0.0, 0.0, zp])
    loc, ri, _ = bot_print.ray.intersects_location([org], [d], multiple_hits=True)
    rs = sorted(np.linalg.norm(loc[:, :2], axis=1)) if len(loc) else []
    # förväntat: innervägg ~40, sedan ev. luft (hålrum/spår), pilothål börjar ~41.5, ytter ~45
    inner = rs[0] if rs else float('nan')
    tip = lod.R_OUT - lod.PILOT_DEPTH
    gap = tip - inner
    print(f"  az={-az:+.0f}° (print): radiella träffar r={['%.2f'%r for r in rs]} -> innervägg r={inner:.2f}, pilottipp r={tip:.2f}, spel {gap:.2f} mm "
          f"({'OK' if gap + 1e-3 >= 1.5 else 'UNDERKÄNT'})")
# kontroll att spåren (print-z 23 och 30) inte skär pilothålet (z 17.5)
for z_g in (23.0, 30.0, zp):
    org = np.array([0.0, 1.0, 0.0]) * 30.0 + np.array([0.0, 0.0, z_g])  # az 90, typiskt friskt av pilothål vid 60/180/300
    # also at a pilot azimuth
    for az in (90.0, -60.0, 180.0):
        a = math.radians(az); d = np.array([math.cos(a), math.sin(a), 0.0])
        org = d * 30.0 + np.array([0.0, 0.0, z_g])
        loc, ri, _ = bot_print.ray.intersects_location([org], [d], multiple_hits=True)
        rs = sorted(np.linalg.norm(loc[:, :2], axis=1)) if len(loc) else []
        if z_g in (23.0, 30.0) and az == 90.0:
            print(f"  skjuvspår print-z={z_g:.0f} az={az:.0f}: r={['%.2f'%r for r in rs]}")

print("\n--- Ljudkon mot skidor (kon: r(d)=9,5+d·tan(½vinkel)) ---")
def cone_solid(full_deg, depth=130.0):
    h = math.radians(full_deg / 2); r0 = lod.US_FACE_D / 2
    return lod.rev([(0, 0), (r0, 0), (r0 + depth * math.tan(h), -depth), (0, -depth)])
for full in (15, 25, 30):
    c = cone_solid(full)
    print(f"  CAD-skärning kon {full}° hel: stänger {inter(c, P['bars']):.0f} mm3, fötter {inter(c, P['feet']):.0f} mm3, "
          f"tryckta delar {inter(c, P['botten']):.0f} mm3")
print("\nMarginaler (radiellt, mm; negativ = skidan skär konen):")
print("  Tolkning                        |   R=44 stång/fot* |   R=48 stång/fot* |   R=49 stång/fot* |   R=50 stång/fot*")
print("  (* fotmarginal i eko-relevant band d≤95 mm; eko djupare försvinner i markekot)")
for lab, full in (("25° hel (nominell L08B50TW)", 25), ("30° hel (25+5 tolerans)", 30), ("20° hel (25-5 tolerans)", 20),
                  ("50° hel (25° tolkad som HALV)", 50), ("15° hel (nominell L081M4W)", 15), ("20° hel (15+5 tolerans)", 20),
                  ("30° hel (15° tolkad som HALV)", 30)):
    row = []
    for R in (44, 48, 49, 50):
        mb, mf, me = lod.skid_clearance(full, R)
        row.append(f"{mb:6.1f}/{me:6.1f}")
    print(f"  {lab:32s}| " + " | ".join(row))
print("\nMarginal fot vid R_tip=44 med excentrisk fot (hålet förskjutet FOOT_OFFSET inåt i foten => foten sticker ut utåt):")
for lab, full in (("25° hel", 25), ("30° hel", 30), ("20° hel", 20)):
    print("  " + lab + ": " + ", ".join(f"offset {fo:.0f} mm: {lod.skid_clearance(full, 44, fo)[2]:+.1f} (hela foten {lod.skid_clearance(full, 44, fo)[1]:+.1f})" for fo in (0, 3, 4, 5, 6)))
for fo in (4, 5, 6):
    th = math.atan2(44 - lod.SKID_ENTRY_R, lod.SKID_TIP_TO_FACE); fc = 44 + fo - lod.FOOT_BORE_DEPTH * math.sin(th)
    print(f"  offset {fo}: fotens ytterkant r={fc + lod.FOOT_D/2:.1f} => spel till Ø127-hål {63.5 - fc - lod.FOOT_D/2:.1f} mm; fotväggen på tunna (inre) sidan {lod.FOOT_D/2 - fo - lod.FOOT_BORE_D/2:.1f} mm")
th, v, s_e = lod.skid_axis()
r_e = lod.SKID_ENTRY_R - lod.SKID_EMBED * math.sin(th); z_e = lod.LEN_BOTTOM - lod.SKID_EMBED * math.cos(th)
r_in = r_e - lod.SKID_HOLE_D / 2 * math.cos(th)
z_roof = lod.SOCKET_DEPTH + lod.R_SOCKET + 0.2 - r_in
print(f"\nHålbotten (skid-hål): axel r={r_e:.1f} z={z_e:.1f}; material under hålets inre kant ≈ {(z_e - z_roof) * math.cos(math.radians(45)):.1f} mm (vinkelrätt mot 45°-undersidan); boss yttre radie ≤ {lod.SKID_ENTRY_R + lod.SKID_BOSS_D/2:.2f} (Ø90 = 45)")
print("\nØ127-hål, fotens ytterkant (med standard FOOT_OFFSET=%g):" % lod.FOOT_OFFSET)
for R in (44, 48, 49, 50):
    th = math.atan2(R - lod.SKID_ENTRY_R, lod.SKID_TIP_TO_FACE); fc = R + lod.FOOT_OFFSET - lod.FOOT_BORE_DEPTH * math.sin(th)
    print(f"  R_tip={R}: fotens ytterkant r={fc + lod.FOOT_D/2:.1f} (Ø127-hål r=63.5 -> spel {63.5 - fc - lod.FOOT_D/2:.1f} mm när proben är centrerad; "
          f"ringen tillåter 4,5 mm förskjutning så foten tar i väggen – avsiktligt, slityta), stånglutning {math.degrees(th):.2f}°")
print(f"  stötringar Ø{lod.RING_OD:.0f}: spel till Ø127 = {(127 - lod.RING_OD)/2:.1f} mm/sida")


print("\n--- B1: fotens vägg runt stånghålet (krav ≥ 2,0 mm, pinhål och toppytans beta undantagna) ---")
foot_m = trimesh.load("lod_skidfot.stl")
th, _, _ = lod.skid_axis()
d_down = np.array([math.sin(th), 0.0, -math.cos(th)])
E = np.array([-lod.FOOT_OFFSET, 0.0, lod.FOOT_H])
pc = E + d_down * lod.FOOT_PIN_FROM_MOUTH
r_bore = lod.FOOT_BORE_D / 2
e2 = np.array([0.0, 1.0, 0.0]); e1 = np.cross(e2, d_down); e1 /= np.linalg.norm(e1)
walls = []
for s in np.linspace(0.4, lod.FOOT_BORE_DEPTH - 0.8, 22):
    c = E + d_down * s
    for k in range(36):
        ang = 2 * math.pi * k / 36
        direc = e1 * math.cos(ang) + e2 * math.sin(ang)
        org = c + direc * (r_bore + 0.05)
        if math.hypot(org[0] - pc[0], org[2] - pc[2]) < lod.FOOT_PIN_D / 2 + 0.4:
            continue
        loc, _, _ = foot_m.ray.intersects_location([org], [direc], multiple_hits=False)
        if len(loc) == 0:
            continue
        if loc[0][2] > lod.FOOT_H - 0.15:   # träff i toppytan, inte snittvägg
            continue
        w = float(np.linalg.norm(loc[0] - org) + 0.05)
        walls.append((w, s, c[2], math.degrees(ang)))
wmin = min(walls)[0]
print(f"  min vägg ⟂ hålaxeln: {wmin:.2f} mm (n={len(walls)}, krav ≥ {lod.FOOT_WALL_MIN:.1f}, "
      f"{'OK' if wmin + 1e-6 >= lod.FOOT_WALL_MIN else 'UNDERKÄNT'})")
# även z-snitt (Rättarens metod)
zwalls = []
for z in np.linspace(16.8, 5.3, 20):
    cx = -lod.FOOT_OFFSET + math.tan(th) * (lod.FOOT_H - z)
    for az in np.linspace(0, 360, 24, endpoint=False):
        a = math.radians(az); d = np.array([math.cos(a), math.sin(a), 0.0])
        org = np.array([cx, 0, z]) + d * (r_bore + 0.05)
        if math.hypot(org[0] - pc[0], org[2] - pc[2]) < lod.FOOT_PIN_D / 2 + 0.4:
            continue
        loc, _, _ = foot_m.ray.intersects_location([org], [d], multiple_hits=False)
        if len(loc) == 0:
            continue
        zwalls.append(float(np.linalg.norm(loc[0] - org) + 0.05))
print(f"  min vägg i z-snitt (XY): {min(zwalls):.2f} mm")
print(f"  analytisk innervägg vid toppen (utan lutning): {lod.FOOT_D/2 - lod.FOOT_OFFSET - lod.FOOT_BORE_D/2:.2f} mm")
print(f"  toppyta runt hålet: Ø{lod.FOOT_TOP_LAND_D:.0f} (krav ≥ 14), kon 45° på hålaxeln")

print("\n--- S1: ledens pilothål i kroppens tappar (pilotdjup R_SPIGOT-1,0, M2.5×3,5) ---")
body_m = trimesh.load("lod_kropp.stl")
nom = lod.R_SPIGOT - lod.JOINT_PILOT_DEPTH - lod.R_IN_BODY
print(f"  R_SPIGOT={lod.R_SPIGOT:.2f}, R_IN_BODY={lod.R_IN_BODY:.2f}, tipp r={lod.R_SPIGOT-lod.JOINT_PILOT_DEPTH:.2f}, nominell vägg {nom:.2f} mm")
print(f"  (1,5 mm är inte möjligt: tappväggen är bara {lod.SPIGOT_WALL:.1f} mm och piloten behöver 1,0 mm djup)")
for zc, name in ((lod.SPIGOT_LEN / 2, "nedre"), (lod.BODY_TOTAL_H - lod.SPIGOT_LEN / 2, "övre")):
    for az in lod.JOINT_SCREW_AZ:
        a = math.radians(az)
        inward = -np.array([math.cos(a), math.sin(a), 0.0])
        org = np.array([math.cos(a), math.sin(a), 0.0]) * 48.0 + np.array([0.0, 0.0, zc])
        loc, _, _ = body_m.ray.intersects_location([org], [inward], multiple_hits=True)
        rs = sorted({round(float(np.linalg.norm(p[:2])), 2) for p in loc}, reverse=True)
        # vägg = avstånd från pilotspets (första träff ≤ tip+0.15 efter ytterytan) till innervägg
        tip = lod.R_SPIGOT - lod.JOINT_PILOT_DEPTH
        after_tip = [r for r in rs if r < tip - 0.05]
        inner = after_tip[0] if after_tip else float("nan")
        gap = tip - inner
        print(f"  {name} z={zc:.1f} az={az:5.0f}°: r={rs} -> innervägg r={inner:.2f}, tipp r={tip:.2f}, vägg {gap:.2f} mm")

# ---------- överhangsanalys (utskriftsorientering) ----------
def overhang(fname, limit_deg=45.0):
    m = trimesh.load(fname)
    n = m.face_normals; a = m.area_faces; c = m.triangles_center
    ang = np.degrees(np.arccos(np.clip(-n[:, 2], -1, 1)))
    down = (n[:, 2] < -1e-3)
    flatdown = ang < (90 - limit_deg - 0.7)
    bad = down & flatdown & (c[:, 2] > 0.3)
    print(f"{fname}: överhängsarea (>45° från lod, ej på plattan) = {a[bad].sum():.0f} mm2 av {a.sum():.0f}")
    if bad.any():
        zs = np.round(c[bad, 2])
        for z in sorted(set(zs)):
            sel = bad.copy(); sel[bad] = (zs == z)
            if a[sel].sum() > 8:
                cc = c[sel]; print(f"   z={z:6.1f}: {a[sel].sum():7.1f} mm2  x[{cc[:,0].min():.0f},{cc[:,0].max():.0f}] y[{cc[:,1].min():.0f},{cc[:,1].max():.0f}]")
print("\n--- Överhäng ---")
for f in ["lod_topp.stl", "lod_kropp.stl", "lod_botten.stl", "lod_skidfot.stl", "lod_stotring.stl"]:
    overhang(f)
