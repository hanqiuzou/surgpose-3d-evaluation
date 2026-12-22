"""Run a synthetic fixture or score an external XYZ clip."""
import argparse
import json
from pathlib import Path

import numpy as np
from src.geometry import backproject, export_cloud, rectify
from src.metrics import evaluate


def demo():
    cfg = json.loads(Path("configs/camera.json").read_text())
    camera = np.array([[cfg["fx"], 0, cfg["cx"]], [0, cfg["fy"], cfg["cy"]], [0, 0, 1.]])
    depth = np.full((cfg["height"], cfg["width"]),
                    cfg["fx"] * cfg["baseline_m"] / cfg["disparity_px"])
    Path("outputs").mkdir(exist_ok=True)
    export_cloud("outputs/plane.ply", depth, camera)
    raw = [[12, 10], [45, 30], [37, 12]]
    uv = rectify(raw, camera, np.array(cfg["distortion"]), np.eye(3), camera)
    xyz = backproject(uv, depth[0, 0], camera)[None]
    prediction = xyz.copy()
    prediction[0, :, 0] += [0.002, 0.012, 0]
    mask = np.ones((1, 3), dtype=bool)
    return evaluate(xyz, prediction, mask, mask, np.array([[True, True, False]]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--clip", help="Local NPZ with XYZ and boolean masks")
    args = parser.parse_args()
    if args.clip:
        with np.load(args.clip, allow_pickle=False) as clip:
            result = evaluate(**{key: clip[key] for key in
                                ("reference", "predicted", "visible", "valid", "detected")})
    else:
        result = demo()
    print(json.dumps(result, indent=2))
