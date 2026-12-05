"""Bygger monterad sond som trimesh-nät (för förhandsbilder). Sensorer visas som enkla attrapper."""
import math, numpy as np, trimesh, tempfile, os
import cadquery as cq
import lod
T = trimesh.transformations

def _load_cq(wp):
    f = tempfile.mktemp(suffix=".stl"); cq.exporters.export(wp, f, tolerance=0.05, angularTolerance=0.15)
    m = trimesh.load(f); os.remove(f); return m

def ps_dummy():
    th = math.radians(lod.PS_TILT_DEG); d = np.array([0, math.cos(th), -math.sin(th)])
    tip = np.array([0, lod.R_OUT - lod.PS_RECESS, lod.PS_Z])
    thr = lod.line_cyl(lod.PS_THREAD_D, tuple(tip - d*lod.PS_THREAD_LEN), tuple(tip))
    p0 = tip - d*lod.PS_THREAD_LEN
    hexl = 14.0
    hx = cq.Workplane("XY").add(cq.Solid.makeCylinder(lod.PS_HEX_AF/math.cos(math.radians(30))/2, hexl,
                                cq.Vector(*(p0 - d*hexl)), cq.Vector(*d)))
    rest = lod.PS_TOTAL_LEN - lod.PS_THREAD_LEN - hexl
    p1 = p0 - d*hexl
    bd = lod.line_cyl(lod.PS_BODY_D, tuple(p1 - d*rest), tuple(p1))
    return _load_cq(thr.union(hx).union(bd))

def us_dummy():
    # ansluten med ytan i Z=0, sträcker sig uppåt (inåt i sonden); mutter på plattans insida
    body = lod.cyl(lod.US_THREAD_D, -lod.US_FACE_PROTRUDE, 34.0 - lod.US_FACE_PROTRUDE)
    nut = lod.cyl(lod.US_NUT_D, lod.US_PLATE_T, lod.US_PLATE_T + 5.0)
    return _load_cq(body.union(nut))

def build(explode=0.0, leg_out=0.0, with_sensors=True):
    parts = {}
    top = trimesh.load("lod_topp.stl"); body = trimesh.load("lod_kropp.stl"); bot = trimesh.load("lod_botten.stl")
    leg = trimesh.load("lod_fjaderben.stl")
    top.apply_transform(T.rotation_matrix(math.pi, (1, 0, 0)))   # STL är utskriftsvänd (nosen ner)
    top.apply_translation((0, 0, lod.Z_CAP_RIM + lod.LEN_TOP + explode))
    body.apply_translation((0, 0, lod.Z_BOTTOM_RIM - lod.SPIGOT_LEN))
    bot.apply_transform(T.rotation_matrix(math.pi, (1, 0, 0)))
    bot.apply_translation((0, 0, lod.Z_BOTTOM_RIM - explode))
    parts["topp"] = top; parts["kropp"] = body; parts["botten"] = bot
    legs = []
    def add(az, zf, ex):
        m = leg.copy()
        M = np.array([[0, 1, 0, lod.LEG_PAD_R + leg_out], [0, 0, -1, lod.LEG_W / 2],
                      [-1, 0, 0, zf + lod.LEG_FOOT_HOLE_X], [0, 0, 0, 1.0]])
        m.apply_transform(M); m.apply_transform(T.rotation_matrix(math.radians(az), (0, 0, 1)))
        m.apply_translation((0, 0, ex)); legs.append(m)
    z_cap_pad = lod.Z_CAP_RIM + lod.TOP_LEG_Z_CAP
    z_body_bot = lod.Z_BOTTOM_RIM - lod.BOT_LEG_Z_BOT + lod.LEG_PAD_PITCH
    for az in lod.TOP_LEG_AZ: add(az, z_cap_pad, explode)
    for az in lod.BOT_LEG_AZ: add(az, z_body_bot, 0.0)
    parts["ben"] = trimesh.util.concatenate(legs)
    if with_sensors:
        us = us_dummy(); us.apply_translation((0, 0, -explode - (60 if explode else 0)))
        ps = ps_dummy(); ps.apply_translation((0, 0, lod.Z_CAP_RIM + explode))
        if explode: ps.apply_translation((0, 70, 25))
        parts["givare"] = trimesh.util.concatenate([us, ps])
    return parts
