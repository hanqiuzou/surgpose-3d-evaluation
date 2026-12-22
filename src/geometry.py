"""Rectified pinhole geometry. Pixel coordinates are (u, v), depth is metres."""
import cv2
import numpy as np


def rectify(uv, intrinsics, distortion, rotation, projection):
    points = np.asarray(uv, dtype=float).reshape(-1, 1, 2)
    return cv2.undistortPoints(points, intrinsics, distortion,
                               R=rotation, P=projection).reshape(-1, 2)


def backproject(uv, depth, intrinsics):
    xy = (np.asarray(uv) - intrinsics[:2, 2]) / intrinsics.diagonal()[:2]
    return np.column_stack((xy, np.ones(len(xy)))) * np.asarray(depth).reshape(-1, 1)


def export_cloud(path, depth, intrinsics):
    v, u = np.where(np.isfinite(depth) & (depth > 0))
    xyz = backproject(np.column_stack((u, v)), depth[v, u], intrinsics)
    header = f"""ply
format ascii 1.0
element vertex {len(xyz)}
property float x
property float y
property float z
end_header"""
    np.savetxt(path, xyz, fmt="%.8f", header=header, comments="")
    return len(xyz)
