"""Evaluate one clip. Inputs [frames, points, 3] in metres."""
import numpy as np


def evaluate(reference, predicted, visible, valid, detected):
    if reference.shape != predicted.shape or reference.shape[-1] != 3:
        raise ValueError("Expected matching XYZ arrays")
    if any(mask.shape != reference.shape[:-1] for mask in (visible, valid, detected)):
        raise ValueError("Expected one mask value per point")
    keep = visible & valid & np.all(np.isfinite(reference) & (reference != 0), axis=-1)
    good = keep & detected & np.isfinite(predicted).all(axis=-1) & (predicted[..., 2] > 0)
    errors = np.linalg.norm(reference[good] - predicted[good], axis=-1) * 1000
    count = int(keep.sum())
    return dict(n_eval=count, failures=count - len(errors),
                epe_mm=float(errors.mean()) if errors.size else None,
                acc_10mm=float((errors < 10).sum() / count) if count else None)
