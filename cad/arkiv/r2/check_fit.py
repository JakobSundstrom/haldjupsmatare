"""Kontroller (runda 2): kollisioner givare/stång/platta/skidor, ledernas skruvhål, ljudkon-marginaler, överhäng."""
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
print(f"ultraljudssensor: mot botten {inter(us, P['botten']):.0f}, platta {inter(us, P['plate']):.0f}, stång/mutter {inter(us, rod):.0f}")
print(f"   stångens nedre ände / nedre mutter börjar vid Z={lod.ROD_BOTTOM_Z:.1f}; sensorns topp Z={lod.US_LEN:.1f} => luft {lod.ROD_BOTTOM_Z - lod.US_LEN:.1f} mm")
print(f"platta: mot kropp {inter(P['plate'], P['kropp']):.0f}, botten {inter(P['plate'], P['botten']):.0f}, stång {inter(P['plate'], rod):.0f} (stången i hålet, spel ska ge 0)")
print(f"stång (Ø6) mot kropp/stångrör {inter(rod, P['kropp']):.0f}, topp {inter(rod, P['topp']):.0f}, botten {inter(rod, P['botten']):.0f}")
print(f"stålstänger mot botten (hålen Ø8,3) {inter(P['bars'], P['botten']):.0f}, mot platta {inter(P['bars'], P['plate']):.0f}, mot fötter {inter(P['bars'], P['feet']):.0f} (förväntat >0: presspassning)")
print(f"skid-bossar mot platta: {inter(P['botten'], P['plate']):.0f}")
rt, rb = A.rings_cq()
print(f"stötringar mot topp {inter(rt, P['topp']):.0f}, botten {inter(rb, P['botten']):.0f}, kropp {inter(rt, P['kropp']) + inter(rb, P['kropp']):.0f}")
pcs = cq.Workplane("XY")

print("\n--- Leder: skruvhål hylsa <-> pilothål tapp (monteringsazimut) ---")
for nm, zc, hylsa, tapp, rng in (("botten/kropp", lod.Z_BOTTOM_RIM - lod.JOINT_SCREW_Z, P['botten'], P['kropp'], None),
                                 ("kropp/topp", lod.Z_CAP_RIM + lod.JOINT_SCREW_Z, P['topp'], P['kropp'], None)):
    for az in lod.JOINT_SCREW_AZ + (50.0,):
        h = lod.zrot(lod.line_cyl(2.0, (lod.R_SOCKET + 0.1, 0, zc), (lod.R_OUT - 0.2, 0, zc)), az)
        t = lod.zrot(lod.line_cyl(1.6, (lod.R_SPIGOT - 1.3, 0, zc), (lod.R_SPIGOT - 0.05, 0, zc)), az)
        print(f"  {nm} az={az:5.0f}°: hål i hylsväggen fritt={vol(h) - inter(h, hylsa) > 0.97*vol(h)}, pilothål i tappen fritt={vol(t) - inter(t, tapp) > 0.97*vol(t)}"
              + ("   <- (kontroll: fel azimut ska ge False)" if az == 50.0 else ""))

print("\n--- Ljudkon mot skidor (kon: r(d)=9,5+d·tan(½vinkel)) ---")
def cone_solid(full_deg, depth=130.0):
    h = math.radians(full_deg / 2); r0 = lod.US_FACE_D / 2
    return lod.rev([(0, 0), (r0, 0), (r0 + depth * math.tan(h), -depth), (0, -depth)])
for full in (15, 25, 30):
    c = cone_solid(full)
    print(f"  CAD-skärning kon {full}° hel: stänger {inter(c, P['bars']):.0f} mm3, fötter {inter(c, P['feet']):.0f} mm3, "
          f"tryckta delar {inter(c, P['botten']):.0f} mm3")
print("\nMarginaler (radiellt, mm; negativ = skidan skär konen):")
print("  Tolkning                        |   R=44 stång/fot  |   R=48 stång/fot  |   R=49 stång/fot  |   R=50 stång/fot")
for lab, full in (("25° hel (nominell L08B50TW)", 25), ("30° hel (25+5 tolerans)", 30), ("20° hel (25-5 tolerans)", 20),
                  ("50° hel (25° tolkad som HALV)", 50), ("15° hel (nominell L081M4W)", 15), ("20° hel (15+5 tolerans)", 20),
                  ("30° hel (15° tolkad som HALV)", 30)):
    row = []
    for R in (44, 48, 49, 50):
        mb, mf = lod.skid_clearance(full, R)
        row.append(f"{mb:6.1f}/{mf:6.1f}")
    print(f"  {lab:32s}| " + " | ".join(row))
print("\nMarginal fot vid R_tip=44 med excentrisk fot (hålet förskjutet FOOT_OFFSET inåt i foten => foten sticker ut utåt):")
for lab, full in (("25° hel", 25), ("30° hel", 30), ("20° hel", 20)):
    print("  " + lab + ": " + ", ".join(f"offset {fo:.0f} mm: {lod.skid_clearance(full, 44, fo)[1]:+.1f}" for fo in (0, 3, 4, 5, 6)))
for fo in (4, 5, 6):
    th = math.atan2(44 - lod.SKID_ENTRY_R, lod.SKID_TIP_TO_FACE); fc = 44 + fo - lod.FOOT_BORE_DEPTH * math.sin(th)
    print(f"  offset {fo}: fotens ytterkant r={fc + lod.FOOT_D/2:.1f} => spel till Ø127-hål {63.5 - fc - lod.FOOT_D/2:.1f} mm; fotväggen på tunna (inre) sidan {lod.FOOT_D/2 - fo - lod.FOOT_BORE_D/2:.1f} mm")
th, v, s_e = lod.skid_axis()
r_e = lod.SKID_ENTRY_R - lod.SKID_EMBED * math.sin(th); z_e = lod.LEN_BOTTOM - lod.SKID_EMBED * math.cos(th)
r_in = r_e - lod.SKID_HOLE_D / 2 * math.cos(th)
z_roof = lod.SOCKET_DEPTH + lod.R_SOCKET + 0.2 - r_in
print(f"\nHålbotten (skid-hål): axel r={r_e:.1f} z={z_e:.1f}; material under hålets inre kant ≈ {(z_e - z_roof) * math.cos(math.radians(45)):.1f} mm (vinkelrätt mot 45°-undersidan); boss yttre radie ≤ {lod.SKID_ENTRY_R + lod.SKID_BOSS_D/2:.2f} (Ø90 = 45)")
print("\nFörsta kontroll av Ø127-hål: fotens ytterkant vid R_tip:")
for R in (44, 48, 49, 50):
    th = math.atan2(R - lod.SKID_ENTRY_R, lod.SKID_TIP_TO_FACE); fc = R - lod.FOOT_BORE_DEPTH * math.sin(th)
    print(f"  R_tip={R}: fotens ytterkant r={fc + lod.FOOT_D/2:.1f} (Ø127-hål: 63.5 -> spel {63.5 - fc - lod.FOOT_D/2:.1f} mm), stånglutning {math.degrees(th):.2f}°, "
          f"erforderlig stånglängd {lod.SKID_TIP_TO_FACE/math.cos(th) + lod.SKID_EMBED:.1f} mm")
print(f"  stötringar Ø{lod.RING_OD:.0f}: spel till Ø127 = {(127 - lod.RING_OD)/2:.1f} mm/sida")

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
