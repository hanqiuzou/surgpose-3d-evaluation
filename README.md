# SurgPose · 手术器械三维重建与跟踪评测

双目画面经过立体校正后，原始图像上的标注也要变换到相同坐标系。这个公开示例用合成平面展示从标注对齐到点云和误差计算的过程，附项目中的汇总评测记录。

![两种跟踪器的历史评测](results/benchmark.png)

## 复现几何与评测

在仓库根目录使用 Python 3.11，建议新建虚拟环境。

~~~bash
python -m pip install -r requirements.txt
python -m pytest -q
python -m scripts.evaluate
python -m scripts.plot
~~~

- configs/camera.json 指定 64×48 相机、焦距 100 px、基线 0.01 m、视差 10 px。按 Z = fB/d 得到 0.1 m 平面。
- src/geometry.py 使用 OpenCV 变换原始关键点，按校正后的内参反投影，并导出 outputs/plane.ply（3,072 点）。
- src/metrics.py 检查可见性与有效性。合成例中两个点误差为 2 和 12 mm，一个漏检。EPE 为 7 mm，严格小于 10 mm 的命中率为 1/3。tests/ 覆盖恒等变换、无效深度与失败计数。
- 可用 `python -m scripts.evaluate --clip local.npz` 评测自备单片段。reference、predicted 为 [帧,点,3] 米制相机坐标，visible、valid、detected 为 [帧,点] 布尔数组。预测无效深度应标为未检出或设为 NaN。逐片段输出 acc_10mm 为比例。

## 原项目记录

团队项目以 [SurgPose](https://doi.org/10.5281/zenodo.15278516) 双目画面为输入，使用 FoundationStereo 估计视差，校正关键点后结合深度恢复轨迹，比较了 7 种跟踪器。公开代码重写了几何与计分部分。模型、手术影像、原始标注和原始日志均留在本地。

| 模型 | 3D EPE (mm) | 失败数 | 失败率 | <10 mm 命中率 |
|---|---:|---:|---:|---:|
| LiteTracker | 16.16 | 8,981 | 6.53% | 59.48% |
| Track-On | 16.70 | 9,354 | 6.80% | 57.33% |

[汇总表](results/benchmark.csv) 取自同一版修订日志，各 280 段 × 50 帧，共 137,519 个有效点帧。沿用历史筛选约定，参考点必须可见、有效，且三个坐标分量均有限且非零。这个约定会排除坐标平面上的点。预测不可见或深度无效计失败，失败点不参与片段 EPE，计入命中率分母。片段平均 EPE 按片段有效点帧数加权。参考深度来自重建。绘图命令读取已有汇总表，重新执行模型推理需要另备数据、权重与推理环境。
