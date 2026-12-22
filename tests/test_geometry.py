import numpy as np
from src.geometry import rectify, backproject, export_cloud
from src.metrics import evaluate


def test_identity():
    k = np.eye(3)
    uv = rectify([[1, 2]], k, np.zeros(5), k, k)
    np.testing.assert_allclose(backproject(uv, 2, k), [[2, 4, 2]])


def test_cloud(tmp_path):
    target = tmp_path / "test.ply"
    assert export_cloud(target, np.array([[1., 0, np.nan]]), np.eye(3)) == 1
    assert "element vertex 1" in target.read_text()


def test_failure_counts():
    xyz = np.ones((1, 3, 3))
    pred = xyz.copy()
    pred[0, 1, 2] = 0
    mask = np.ones((1, 3), bool)
    result = evaluate(xyz, pred, mask, mask, np.array([[True, True, False]]))
    assert result == dict(n_eval=3, failures=2, epe_mm=0., acc_10mm=1/3)
    assert evaluate(xyz, pred, ~mask, mask, mask)["epe_mm"] is None
