"""3D-förhandsbilder via VTK (offscreen). Kör med: xvfb-run -a .venv-cq/bin/python render3d.py"""
import math, numpy as np, vtk, trimesh
import assembly_mesh as A, lod
from vtk.util import numpy_support as ns

COL = {"topp": (0.30, 0.47, 0.66), "kropp": (0.96, 0.52, 0.09), "botten": (0.33, 0.64, 0.30),
       "ringar": (0.15, 0.15, 0.17), "fot": (0.15, 0.15, 0.17), "skidor": (0.78, 0.80, 0.84), "stal": (0.70, 0.72, 0.78),
       "givare": (0.45, 0.45, 0.50)}

def to_actor(m, color, opacity=1.0):
    pts = vtk.vtkPoints(); pts.SetData(ns.numpy_to_vtk(np.asarray(m.vertices, float), deep=True))
    cells = vtk.vtkCellArray()
    f = np.asarray(m.faces, np.int64)
    arr = np.hstack([np.full((len(f), 1), 3, np.int64), f]).ravel()
    cells.SetCells(len(f), ns.numpy_to_vtkIdTypeArray(arr, deep=True))
    pd = vtk.vtkPolyData(); pd.SetPoints(pts); pd.SetPolys(cells)
    nm = vtk.vtkPolyDataNormals(); nm.SetInputData(pd); nm.SetFeatureAngle(35); nm.SplittingOn(); nm.Update()
    mp = vtk.vtkPolyDataMapper(); mp.SetInputConnection(nm.GetOutputPort())
    a = vtk.vtkActor(); a.SetMapper(mp)
    p = a.GetProperty(); p.SetColor(*color); p.SetOpacity(opacity); p.SetSpecular(0.25); p.SetSpecularPower(20)
    return a

def hole_actors(z0, z1, r=75.0, front_cut=True):
    """Genomskinligt hålrör Ø150 med halva framsidan bortklippt + botten och ringar."""
    cyl = vtk.vtkCylinderSource(); cyl.SetRadius(r); cyl.SetHeight(z1 - z0); cyl.SetResolution(120); cyl.CappingOff()
    tr = vtk.vtkTransform(); tr.Translate(0, 0, (z0 + z1) / 2); tr.RotateX(90)
    tf = vtk.vtkTransformPolyDataFilter(); tf.SetInputConnection(cyl.GetOutputPort()); tf.SetTransform(tr)
    src = tf
    if front_cut:
        pl = vtk.vtkPlane(); pl.SetOrigin(0, 0, 0); pl.SetNormal(0, 1, 0)   # behåll y>0 (bakre halvan)
        cl = vtk.vtkClipPolyData(); cl.SetInputConnection(tf.GetOutputPort()); cl.SetClipFunction(pl); cl.Update()
        src = cl
    mp = vtk.vtkPolyDataMapper(); mp.SetInputConnection(src.GetOutputPort())
    a = vtk.vtkActor(); a.SetMapper(mp); p = a.GetProperty(); p.SetColor(0.55, 0.55, 0.6); p.SetOpacity(0.35)
    acts = [a]
    # bottenskiva + ring
    disk = vtk.vtkDiskSource(); disk.SetInnerRadius(0); disk.SetOuterRadius(r); disk.SetCircumferentialResolution(120)
    tr2 = vtk.vtkTransform(); tr2.Translate(0, 0, z0)
    tf2 = vtk.vtkTransformPolyDataFilter(); tf2.SetInputConnection(disk.GetOutputPort()); tf2.SetTransform(tr2)
    m2 = vtk.vtkPolyDataMapper(); m2.SetInputConnection(tf2.GetOutputPort())
    a2 = vtk.vtkActor(); a2.SetMapper(m2); a2.GetProperty().SetColor(0.42, 0.36, 0.30); a2.GetProperty().SetOpacity(0.9)
    acts.append(a2)
    for z in (z1,):
        ring = vtk.vtkRegularPolygonSource(); ring.SetNumberOfSides(120); ring.SetRadius(r); ring.SetCenter(0, 0, z); ring.GeneratePolygonOff()
        m3 = vtk.vtkPolyDataMapper(); m3.SetInputConnection(ring.GetOutputPort())
        a3 = vtk.vtkActor(); a3.SetMapper(m3); a3.GetProperty().SetColor(0.3, 0.3, 0.3); a3.GetProperty().SetLineWidth(2)
        acts.append(a3)
    return acts

def render(actors, fname, size=(1400, 1700), cam=None, bg=(1, 1, 1), focal=None, dist=None, view_up=(0, 0, 1)):
    ren = vtk.vtkRenderer(); ren.SetBackground(*bg); ren.SetBackground2(0.88, 0.9, 0.95); ren.GradientBackgroundOn()
    for a in actors: ren.AddActor(a)
    rw = vtk.vtkRenderWindow(); rw.SetOffScreenRendering(1); rw.AddRenderer(ren); rw.SetSize(*size); rw.SetMultiSamples(8)
    ren.RemoveAllLights()
    for pos, inten in (((300, -400, 400), 0.9), ((-400, -200, 100), 0.5), ((0, 400, 300), 0.4)):
        l = vtk.vtkLight(); l.SetLightTypeToSceneLight(); l.SetPosition(*pos); l.SetFocalPoint(0, 0, 100); l.SetIntensity(inten); ren.AddLight(l)
    c = ren.GetActiveCamera(); c.SetFocalPoint(*focal); c.SetViewUp(*view_up)
    c.SetPosition(*(np.array(focal) + np.array(cam) * dist)); c.SetClippingRange(10, 3000); c.SetViewAngle(25)
    rw.Render()
    wf = vtk.vtkWindowToImageFilter(); wf.SetInput(rw); wf.Update()
    w = vtk.vtkPNGWriter(); w.SetFileName(fname); w.SetInputConnection(wf.GetOutputPort()); w.Write()

if __name__ == "__main__":
    # --- monterad i Ø150-hål, sonden står på skidorna i hålets botten ---
    zb = -lod.GROUND_TO_FACE
    parts = A.build(explode=0.0)
    acts = [to_actor(m, COL[k]) for k, m in parts.items() if k != "givare"]
    acts += hole_actors(zb, 235)
    render(acts, "bild_monterad.png", size=(1100, 1700), cam=(0.55, -1.0, 0.25), focal=(0, 0, 60), dist=830)
    # närbild underifrån: skidor, sensorgaller
    render([to_actor(m, COL[k]) for k, m in parts.items() if k != "givare"], "bild_botten_narbild.png", size=(1200, 1000),
           cam=(0.8, -0.8, -0.55), focal=(0, 0, 40), dist=520)
    # --- sprängskiss ---
    E = 70.0
    ex = A.build(explode=E)
    acts = [to_actor(m, COL[k]) for k, m in ex.items()]
    render(acts, "bild_sprang.png", size=(1500, 1800), cam=(0.75, -1.0, 0.30), focal=(0, 20, 95), dist=1050)
    # --- uppifrån/nos: gland, öga, tryckgivare ---
    render([to_actor(m, COL[k]) for k, m in parts.items() if k != "givare"], "bild_topp_narbild.png", size=(1200, 1000),
           cam=(0.8, -0.9, 0.7), focal=(0, 0, 190), dist=420)

    # --- extra bilder: tryckgivarsidan och genomskärning ---
    render([to_actor(m, COL[k]) for k, m in parts.items() if k != "givare"], "bild_givare_narbild.png", size=(1200, 1000),
           cam=(-0.35, 1.0, 0.2), focal=(-19, 30, 77), dist=320)

def clipped_actor(m, color, normal=(1, 0, 0), origin=(0, 0, 0), opacity=1.0):
    pts = vtk.vtkPoints(); pts.SetData(ns.numpy_to_vtk(np.asarray(m.vertices, float), deep=True))
    cells = vtk.vtkCellArray(); f = np.asarray(m.faces, np.int64)
    arr = np.hstack([np.full((len(f), 1), 3, np.int64), f]).ravel()
    cells.ImportLegacyFormat(ns.numpy_to_vtkIdTypeArray(arr, deep=True))
    pd = vtk.vtkPolyData(); pd.SetPoints(pts); pd.SetPolys(cells)
    cl = vtk.vtkClipClosedSurface(); cl.SetInputData(pd)
    planes = vtk.vtkPlaneCollection(); pl = vtk.vtkPlane(); pl.SetOrigin(*origin); pl.SetNormal(*normal); planes.AddItem(pl)
    cl.SetClippingPlanes(planes); cl.GenerateFacesOn(); cl.Update()
    mp = vtk.vtkPolyDataMapper(); mp.SetInputConnection(cl.GetOutputPort())
    a = vtk.vtkActor(); a.SetMapper(mp); a.GetProperty().SetColor(*color); a.GetProperty().SetOpacity(opacity)
    return a

if __name__ == "__main__":
    pa = A.build(explode=0.0)
    acts = [clipped_actor(m, COL[k], normal=(-1, 0, 0), origin=(0, 0, 0)) for k, m in pa.items()]
    render(acts, "bild_genomskarning.png", size=(1200, 1900), cam=(1.0, -0.15, 0.1), focal=(0, 0, 105), dist=800)
    render([clipped_actor(m, COL[k], normal=(-1, 0, 0), origin=(0, 0, 0)) for k, m in pa.items() if k in ("topp", "givare", "kropp")],
           "bild_genomskarning_topp.png", size=(1300, 1000), cam=(1.0, 0.3, 0.2), focal=(0, 0, 185), dist=420)
    render([clipped_actor(m, COL[k], normal=(-1, 0, 0), origin=(0, 0, 0)) for k, m in pa.items() if k in ("botten", "givare", "kropp")],
           "bild_genomskarning_botten.png", size=(1300, 1000), cam=(1.0, 0.3, 0.2), focal=(0, 0, 40), dist=420)

    # --- ljudkon mot skidor (snitt längs y=0: skidan vid azimut 0 ligger i snittet) ---
    def cone_mesh(full_deg, depth=125.0):
        h = math.radians(full_deg / 2); r0 = lod.US_FACE_D / 2
        prof = np.array([[0, 0], [r0, 0], [r0 + depth * math.tan(h), -depth], [0, -depth]], float)
        m = trimesh.creation.revolve(prof, sections=96)
        return m
    parts = A.build(explode=0.0)
    keep = ("botten", "skidor", "fot", "givare")
    acts = [clipped_actor(parts[k], COL[k], normal=(0, -1, 0), origin=(0, 0, 0)) for k in keep]
    acts.append(to_actor(cone_mesh(25.0), (0.9, 0.2, 0.2), 0.25))
    acts.append(to_actor(cone_mesh(15.0), (0.2, 0.3, 0.9), 0.35))
    render(acts, "bild_ljudkon.png", size=(1300, 1100), cam=(0.0, -1.0, 0.05), focal=(0, 0, -35), dist=520)
