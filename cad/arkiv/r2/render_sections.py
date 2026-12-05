"""Längssnitt genom monterad sond (för kontroll). Skriver snitt_kontroll.png"""
import numpy as np, trimesh
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import assembly_mesh as A
parts = A.build()
cols = {"topp": "#4c78a8", "kropp": "#f58518", "botten": "#54a24b", "ringar": "#222222", "fot": "#222222", "skidor": "#b0b4bb", "stal": "#c44e52", "givare": "#999999"}
fig, axs = plt.subplots(1, 3, figsize=(20, 9))
cuts = [((0, 1, 0), (0, 0, 0), 0, "Snitt y=0 (X mot Z)"), ((1, 0, 0), (0, 0, 0), 1, "Snitt x=0 (Y mot Z)"), ((1, 0, 0), (-19, 0, 0), 1, "Snitt x=-19 (genom tryckgivaren)")]
for ax, (normal, origin, hor, title) in zip(axs, cuts):
    for k, m in parts.items():
        sec = m.section(plane_origin=origin, plane_normal=normal)
        if sec is None: continue
        for e in sec.entities:
            pts = sec.vertices[e.points]
            ax.plot(pts[:, hor], pts[:, 2], color=cols[k], lw=1)
    ax.axvline(-75, color="k", ls="--", lw=0.8); ax.axvline(75, color="k", ls="--", lw=0.8)
    ax.set_aspect("equal"); ax.set_title(title); ax.grid(alpha=0.3)
plt.savefig("snitt_kontroll.png", dpi=100, bbox_inches="tight")
