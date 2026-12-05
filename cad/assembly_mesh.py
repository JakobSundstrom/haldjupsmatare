"""Bygger monterad sond som trimesh-nät (för förhandsbilder, snitt). Sensorer visas som enkla attrapper."""
import math, numpy as np, trimesh, tempfile, os
import cadquery as cq
import lod
T = trimesh.transformations

def _load_cq(wp):
    f = tempfile.mktemp(suffix=".stl"); cq.exporters.export(wp, f, tolerance=0.05, angularTolerance=0.15)
    m = trimesh.load(f); os.remove(f); return m

def ps_solid(af=None, body_d=None, total=None, thread_len=None, thr_d=None, z_body_frame=False):
    af = af or lod.PS_HEX_AF; body_d = body_d or lod.PS_BODY_D; total = total or lod.PS_TOTAL_LEN
    thread_len = thread_len or lod.PS_THREAD_LEN; thr_d = thr_d or lod.PS_THREAD_D
    th = math.radians(lod.PS_TILT_DEG); d = np.array([0, math.cos(th), -math.sin(th)])
    tip = np.array([lod.PS_X, lod.PS_Y_TIP, lod.PS_Z])
    thr = lod.line_cyl(thr_d, tuple(tip - d*thread_len), tuple(tip))
    p0 = tip - d*thread_len
    hexl = 14.0
    hx = cq.Workplane("XY").add(cq.Solid.makeCylinder(af/math.cos(math.radians(30))/2, hexl,
                                cq.Vector(*(p0 - d*hexl)), cq.Vector(*d)))
    rest = total - thread_len - hexl
    p1 = p0 - d*hexl
    bd = lod.line_cyl(body_d, tuple(p1 - d*rest), tuple(p1))
    return thr.union(hx).union(bd)

def us_solid():
    body = lod.cyl(lod.US_THREAD_D, -lod.US_FACE_PROTRUDE, lod.US_LEN - lod.US_FACE_PROTRUDE)
    nut = lod.cyl(lod.US_NUT_D, lod.US_PLATE_T, lod.US_PLATE_T + 5.0)
    return body.union(nut)

def rod_solid():
    """Stången slutar i plattans underkant (plattan är M6-gängad). Upptill: kontramutter DIN 439 + ögats skaft."""
    z0 = lod.ROD_BOTTOM_Z; z1 = z0 + lod.ROD_LEN
    rod = lod.cyl(lod.ROD_NOM_D, z0, z1)
    z_jam0 = lod.LEN_TOTAL + lod.EYE_CLEAR
    jam = lod.hexprism(lod.JAM_NUT_AF, z_jam0, z_jam0 + lod.JAM_NUT_T)
    zc = z_jam0 + lod.JAM_NUT_T
    shank = lod.cyl(10.0, zc, zc + 10.0)
    return rod.union(jam).union(shank)

def eye_mesh():
    zc = lod.LEN_TOTAL + lod.EYE_CLEAR + lod.JAM_NUT_T + 10.0
    t = trimesh.creation.torus(major_radius=8.0, minor_radius=2.5)      # ring i XY
    t.apply_transform(T.rotation_matrix(math.pi / 2, (1, 0, 0)))          # ring i XZ
    t.apply_translation((0, 0, zc + 8.0 + 2.0))
    return t

def bars_cq():
    out = None
    for az in lod.SKID_AZ:
        a, b = lod.skid_bar_points(az)
        c = lod.line_cyl(lod.SKID_D, a, b)
        out = c if out is None else out.union(c)
    return out

def feet_cq():
    f = lod.make_foot()
    out = None
    for az in lod.SKID_AZ:
        a = math.radians(az)
        g = lod.zrot(f.translate((lod.FOOT_CENTER_R, 0, -lod.GROUND_TO_FACE)), az)
        out = g if out is None else out.union(g)
    return out

def rings_cq():
    r = lod.make_ring()
    top = r.translate((0, 0, lod.Z_CAP_RIM + lod.RING_Z_TOP_CAP - lod.RING_LEN / 2))
    bot = r.translate((0, 0, lod.RING_Z_BOT_ASM - lod.RING_LEN / 2))
    return top, bot

def assembly_cq():
    """Alla delar som CadQuery-solider i monteringskoordinater."""
    return dict(topp=lod.tf_top()(lod.make_top()), kropp=lod.tf_body()(lod.make_body()),
                botten=lod.tf_bottom()(lod.make_bottom()),
                plate=lod.make_anchor_plate(lod.ANCHOR_PLATE_Z), bars=bars_cq(), feet=feet_cq())

def build(explode=0.0, with_sensors=True):
    parts = {}
    top = trimesh.load("lod_topp.stl"); body = trimesh.load("lod_kropp.stl"); bot = trimesh.load("lod_botten.stl")
    top.apply_transform(T.rotation_matrix(math.pi, (1, 0, 0)))
    top.apply_translation((0, 0, lod.Z_CAP_RIM + lod.LEN_TOP + explode))
    body.apply_translation((0, 0, lod.BODY_Z0_ASM))
    bot.apply_transform(T.rotation_matrix(math.pi, (1, 0, 0)))
    bot.apply_translation((0, 0, lod.Z_BOTTOM_RIM - explode))
    parts["topp"] = top; parts["kropp"] = body; parts["botten"] = bot
    ring = trimesh.load("lod_stotring.stl")
    rt = ring.copy(); rt.apply_translation((0, 0, lod.Z_CAP_RIM + lod.RING_Z_TOP_CAP - lod.RING_LEN / 2 + (explode + 40 if explode else 0)))
    rb = ring.copy(); rb.apply_translation((0, 0, lod.RING_Z_BOT_ASM - lod.RING_LEN / 2 - (explode + 40 if explode else 0)))
    parts["ringar"] = trimesh.util.concatenate([rt, rb])
    foot = trimesh.load("lod_skidfot.stl")
    feet = []
    for az in lod.SKID_AZ:
        f = foot.copy(); f.apply_translation((lod.FOOT_CENTER_R, 0, -lod.GROUND_TO_FACE - (explode + 30 if explode else 0)))
        f.apply_transform(T.rotation_matrix(math.radians(az), (0, 0, 1))); feet.append(f)
    parts["fot"] = trimesh.util.concatenate(feet)
    bars = []
    for az in lod.SKID_AZ:
        a, b = lod.skid_bar_points(az)
        bars.append(_load_cq(lod.line_cyl(lod.SKID_D, a, b)))
        if explode: bars[-1].apply_translation((0, 0, -(explode + 30)))
    parts["skidor"] = trimesh.util.concatenate(bars)
    plate = _load_cq(lod.make_anchor_plate(lod.ANCHOR_PLATE_Z))
    rod = _load_cq(rod_solid()); eye = eye_mesh()
    parts["stal"] = trimesh.util.concatenate([plate, rod, eye])
    if with_sensors:
        us = _load_cq(us_solid()); ps = _load_cq(ps_solid()); cab = _load_cq(lod.us_cable_solid())
        if explode:
            us.apply_translation((0, 0, -explode - 60)); cab.apply_translation((0, 0, -explode - 60))
            ps.apply_translation((0, 90, 0))
        parts["givare"] = trimesh.util.concatenate([us, ps, cab])
    return parts
