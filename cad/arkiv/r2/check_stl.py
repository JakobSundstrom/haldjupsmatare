import trimesh, glob
for f in sorted(glob.glob("lod_*.stl")):
    m = trimesh.load(f)
    print(f"{f}: watertight={m.is_watertight} winding={m.is_winding_consistent} volume_ok={m.is_volume} "
          f"vol={m.volume/1000:.1f}cm3 ext={m.extents.round(1)} bodies={len(m.split(only_watertight=False))} "
          f"fits256={all(m.extents < 256)}")
