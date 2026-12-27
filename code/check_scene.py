"""Composition and structure check on an already relinked native layer."""

from isaacsim import SimulationApp

app = SimulationApp({"headless": True})
from pxr import Usd, UsdUtils, UsdGeom, UsdPhysics
from geometry import *

try:
    f = str(ROOT / "isaac_sim/scene.usdc")
    stage = Usd.Stage.Open(f)
    layers, assets, missing = UsdUtils.ComputeAllDependencies(f)
    prims = list(stage.Traverse())
    data = dict(
        prims=len(prims),
        layers=len(layers),
        missing=list(missing),
        joints=[p.GetName() for p in prims if p.IsA(UsdPhysics.RevoluteJoint)],
        cameras=[str(p.GetPath()) for p in prims if p.IsA(UsdGeom.Camera)],
        bottle_free=not any(
            "Bottle" in str(r.GetTargets())
            for p in prims
            if p.IsA(UsdPhysics.Joint)
            for r in p.GetRelationships()
        ),
    )
    print(data, flush=True)
    assert (
        not missing
        and set(data["joints"]) == set(ARM + HAND)
        and data["bottle_free"]
        and len(data["cameras"]) == 3
    )
    (ROOT / "results/scene_check.json").write_text(json.dumps(data, indent=2))
finally:
    app.close()
