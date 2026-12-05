"""Kontroll: passar de antagna sensorerna, och var finns överhäng vid utskrift?"""
import math, numpy as np, trimesh
import cadquery as cq
import lod

# ---------- tryckgivare i topplocket (utskr.koord.) ----------
top, = [lod.make_top()]
th = math.radians(lod.PS_TILT_DEG); d = np.array([0, math.cos(th), -math.sin(th)])
tip = np.array([0, lod.R_OUT - lod.PS_RECESS, lod.PS_Z])
def ps_solid(af, body_d, total, thread_len, thr_d):
    thr = lod.line_cyl(thr_d, tuple(tip - d*thread_len), tuple(tip))
    hexl = 14.0
    p0 = tip - d*thread_len
    hx = cq.Workplane("XY").add(cq.Solid.makeCylinder(af/math.cos(math.radians(30))/2, hexl, cq.Vector(*(p0 - d*hexl)), cq.Vector(*d)))
    # cylindrisk bakkropp
    rest = total - thread_len - hexl
    p1 = p0 - d*hexl
    bd = lod.line_cyl(body_d, tuple(p1 - d*rest), tuple(p1))
    return thr.union(hx).union(bd)
for name, args in {"antagen (AF24, Ø25, 60)": (24, 25, 60, 11, 13.16),
                   "stor (AF27, Ø28, 66)":     (27, 28, 66, 12, 13.16)}.items():
    s = ps_solid(*args)
    inter = top.intersect(s)
    v = inter.val().Volume() if inter.vals() else 0.0
    # volym av sensorn utanför lockets hålrum men inne i material
    print(f"tryckgivare {name}: kollision med topplock = {v:.0f} mm3 (bör vara ~0 utom gängan i hålet)")
    bb = s.val().BoundingBox(); print("   sensorbox z:", round(bb.zmin,1), "..", round(bb.zmax,1), " y:", round(bb.ymin,1), "..", round(bb.ymax,1),
          " (tak ligger på z=%.1f vid y<28)" % (lod.LEN_TOP - lod.TOP_PLATE_T))

# ---------- överhangsanalys (utskriftsorientering) ----------
def overhang(fname, limit_deg=45.0):
    m = trimesh.load(fname)
    n = m.face_normals; a = m.area_faces
    c = m.triangles_center
    ang = np.degrees(np.arccos(np.clip(-n[:, 2], -1, 1)))     # 0 = rakt nedåt, 90 = lodrät vägg
    # nedåtvänd yta: vinkel mot lodlinjen > limit  <=> överhäng brantare än limit
    down = (n[:, 2] < -1e-3)
    flatdown = ang < (90 - limit_deg - 0.7)                         # yta lutar < 45° från horisontal = överhäng
    bad = down & flatdown & (c[:, 2] > 0.3)
    print(f"{fname}: överhängsarea (>45° från lod, ej på plattan) = {a[bad].sum():.0f} mm2 av {a.sum():.0f}")
    if bad.any():
        # klustra efter z-nivå
        zs = np.round(c[bad, 2]); 
        for z in sorted(set(zs)):
            sel = bad.copy(); sel[bad] = (zs == z)
            if a[sel].sum() > 15:
                cc = c[sel]; print(f"   z={z:6.1f}: {a[sel].sum():7.1f} mm2  x[{cc[:,0].min():.0f},{cc[:,0].max():.0f}] y[{cc[:,1].min():.0f},{cc[:,1].max():.0f}]")
for f in ["lod_topp.stl", "lod_kropp.stl", "lod_botten.stl"]:
    overhang(f)
