# Python 数学建模例题

本仓库有 20 章、348 个教材脚本和一个共用字体模块。当前主线使用 CPython 3.12、3.13、3.14 和 3.15。默认开发版本为 3.15.2。每个例题保留同一个文件名，用正在运行的 Python 选择相应实现。

## 查例题并运行

在仓库根目录运行以下命令。启动器会进入例题所在章节读取原始数据，生成的图片、表格也写入该章。仍可进入章节目录直接运行对应的 `.py` 文件。

```sh
python run_example.py --list --tested
python run_example.py --list --group solver
python run_example.py --info Pex6_7
python run_example.py Pex3_21
python run_example.py --headless Pex20_2
```

`--list` 列出全部章节文件；`--tested` 按本机 Python 系列、系统与架构筛出对应 CI 组合覆盖的文件；`--group` 可选 `base`、`solver` 或 `tex`。其中 326 份使用基础依赖，11 份另需优化求解器，12 份启用了外部 LaTeX。`Pex17_2` 请先运行 `Pex17_1` 生成距离表。

**Windows PowerShell**（以下用 3.14 举例，改版本号即可选择另一已安装的解释器）

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements/compat.txt
.\.venv\Scripts\python.exe run_example.py --headless Pex8_10_1
```

**Linux 和 macOS**（同样以 3.14 为例）

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install -r requirements/compat.txt
.venv/bin/python run_example.py --headless Pex8_10_1
```

求解器例题使用根目录的 `requirements.txt`。Python 3.12–3.14 可用 `python -m pip install --only-binary=:all: -r requirements.txt` 安装完整 Python 依赖。请使用各系列较新的补丁版本，NetworkX 3.7 排除了 3.14.1。Python 3.15 的固定版本 CVXOPT、CVXPY 需要源码构建。Ubuntu 的系统包、GLPK 编译选项及求解验证可直接查看 [CI 配置](.github/workflows/python315.yml)。[基础依赖](requirements/compat.txt) · [完整依赖](requirements.txt)

## Python 版本怎样影响代码

| 例题 | Python 3.12 | Python 3.13、3.14 | Python 3.15 |
|---|---|---|---|
| `Pex3_21` 二分法 | `math.copysign` 检查符号 | 同 3.12 | `math.signbit` 直接读取符号位 |
| `Pex8_10_1` 人口记录 | `batched(lines, 2)` 配合二元解包，末尾缺行会报错 | `batched(lines, 2, strict=True)` 检查缺行 | 同 3.13 |
| `Pex4_24` 双因素方差分析 | `np.asarray(observations).ravel()` 按行展开 | 同 3.12 | 同 3.12 |

二分法比较函数值符号，避免将两个极小数相乘造成下溢。人口例还用 `zip(..., strict=True)` 检查年份与人口的个数。方差分析在四个版本上都能直接解析，并验证观测顺序、自由度和平方和。[math 文档](https://docs.python.org/3.15/library/math.html#math.signbit) · [itertools 文档](https://docs.python.org/3.15/library/itertools.html#itertools.batched)

## 操作系统差异

| 项目 | Windows | Linux | macOS |
|---|---|---|---|
| `Pex2_28` 文件系统根目录 | 当前盘符或 UNC 网络共享的根 | `/` | `/` |
| Matplotlib 简体中文标签 | 微软雅黑、黑体 | Noto Sans CJK SC、思源黑体或文泉驿正黑 | 苹方简、黑体简 |
| 第 20 章 Pillow 中文文字 | 宋体或微软雅黑 | Noto CJK 的简体中文字面 | 按字面名称选择 Songti SC 或 PingFang SC |
| 无窗口绘图、视频抽帧 | 通过启动器加 `--headless` | 同左；第 20 章会自动识别无显示服务的环境 | 通过启动器加 `--headless` |

第 20 章可用 `PYTHON_MEM_PD_FONT` 设置 Pillow 字体文件。若是 TTC 字体集合，可用 `PYTHON_MEM_PD_FONT_INDEX` 设置字面索引（从 0 起）。OpenCV 静态图像用 Python 打开 Unicode 路径再编解码。`Pex2_22` 使用固定的小端 32 位整数，三个系统可互读同一份 24 字节的教材数据。外部 LaTeX 例题还需要可执行的 `latex`、`dvipng` 和相应字体包，即使在无窗口模式下保存图片也有此依赖。

第 9 章 `Pex9_2.py` 用 `rankdata(a, axis=0)` 逐列求秩。第 10 章 `mydijkstra.py` 保留手写的最短路径算法，七个例题共用其实现。第 20 章 `Pex20_3.py` 用同一个循环绘制九种颜色空间。

## 早期教材示例的勘误

- 四点追逐例 `Pex3_17.py` 的旧程序在第一步之后一边读取邻点一边改写同层位置。新版同步更新四点。全部 201 个时刻与独立逐点计算一致，重心各分量相对于原点的误差低于 `1e-13`。配图已重新生成。
- `laglangri.py` 补全拉格朗日基函数的观测权重，`newton.py` 纳入最高阶项。已用常数、一次及三次多项式验证节点值，并对三次式额外验证两个非节点值。
- `Pan6_1_2.py` 改正避撞约束的索引。旧循环生成的约束最终都读取同一对飞机。新版分别计算六架飞机的 15 对约束，已用工作簿数据核对约束并检验所得可行解。求解器的成功状态不能证明全局最优性。
- `Pex17_2.py` 的染色体交叉现在同时交换两个亲本的尾段。原先缓存的 NumPy 切片引用了随后被覆写的数据。已核对解码路线经过全部 102 个顶点各一次，路长等于 101 段距离之和。
- `game.py` 按原注释实行不放回抽牌。旧程序丢弃 `np.delete` 的返回值，已抽的牌仍在牌堆。新版按 100 个随机种子验证抽牌及胜负判定。
- 两个成对数值输入示例使用 `ast.literal_eval`，支持带符号数、科学计数法及元组字面量。旧版接受的任意 Python 表达式不再执行。
- 三个时间序列例题使用现行 statsmodels 的 ARIMA 接口。新版的拟合和预测已在原数据上运行，和历史版本估计器的结果未逐点对照；部分候选模型拟合出现估计警告。

## 验证范围

CI 在原生系统上编译全部章节源码，并按下表运行例题。表格每格为独立运行的章节文件数。

| CI 平台 | Python 3.12 | 3.13 | 3.14 | 3.15 |
|---|---:|---:|---:|---:|
| Ubuntu 24.04，x86-64 | 349 | 349 | 349 | 349 |
| Windows Server 2025，x64 | 337 | 337 | 337 | 326 |
| macOS 15，Apple Silicon | 337 | 337 | 337 | 326 |

337 = 基础组 + 求解器组，349 再包含 12 份外部 LaTeX 例题。Windows 与 macOS 的 3.15 组合验证预编译基础依赖，求解器源码构建和这两个系统的外部 TeX 安装尚未纳入 CI。Apple Silicon 上，清单固定的 OpenCV 预编译包要求 macOS 15 或更高版本。[各组合测试结果](../../actions/workflows/python315.yml)

每个脚本在临时目录中运行，使用教材原始数据和固定交互输入。Matplotlib 使用 Agg 后端，第 20 章走程序自身的无窗口分支。检查包括二分法的下溢和浮点边界、方差分析的自由度与平方和、人口记录缺行、简体中文字体字形、Unicode 图像路径和视频的 174 帧。桌面弹窗和按键需在有图形会话的设备上操作。在 Python 3.15 迁移中曾报错的六个例题还有以下检查。

| 例题 | 使用教材原数据核对的结果 |
|---|---|
| `Pex4_9.py`、`Pex4_10.py` | 每次重新生成 500 dpi PNG，检查中文刻度能否绘制，以及每组的中位数、四分位数、上下须和离群点。 |
| `Pex4_21.py` | 从体重记录独立计算双侧 KS 统计量（约 0.059045），并核对有限样本名义 P 值（约 0.856118）。均值和标准差用同一批数据估计，该 P 值未经估参校正。 |
| `Pex6_7.py` | 检查 SCIP 确认最优、解满足整数及线性约束，且按原目标函数重算得到 −17。 |
| `Pex11_11.py`、`Pex11_12.py` | 核对 7 个对象的 21 个距离、两种方法各自的 6 次合并及图上的编号。单链接与全链接的最后合并高度分别约为 1.016029 和 1.572033。 |

在已装好依赖的环境里运行 `python .github/scripts/verify_examples.py --profile base` 可重跑基础组。参数换成 `no-tex` 会加入求解器，换成 `full` 会再加入外部 LaTeX。
