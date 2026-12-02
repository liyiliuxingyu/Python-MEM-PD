# Python 数学建模例题 · Python 3.15

本仓库收录 20 章、348 个教材脚本，以及一个共用字体模块。当前目标是 **CPython 3.15.2**。第 3 章和第 4 章直接使用 3.15 新增的标准库函数和语法。使用 Python 3.12 的读者可以下载此前已验证的版本。[Python 3.12 版](https://github.com/liyiliuxingyu/Python-MEM-PD/tree/4ddef30b0d00f1c19311fbe553c2f44fa4ca8a0d) · [Python 3.15 官方新特性](https://docs.python.org/3.15/whatsnew/3.15.html)

## 运行例题

以下命令适用于 Linux。每章的脚本默认从当前工作目录读取数据，请先进入相应章节。只运行第 8 章人口预测例题时，安装 NumPy 和 SciPy 即可。

```sh
python3.15 -m venv .venv
. .venv/bin/activate
python -m pip install numpy==2.5.5 scipy==1.18.1
cd "08第8章  微分方程模型"
python Pex8_10_1.py
```

全库依赖见 [requirements.txt](requirements.txt)。部分例题需要第三方 Python 包以外的软件。Ubuntu 的系统依赖和安装命令见 [GitHub Actions 配置](.github/workflows/python315.yml)。第 5、6 章部分整数规划调用 GLPK_MI；从源码安装 CVXOPT 需要 GLPK 开发文件，并在安装时设置 `CVXOPT_BUILD_GLPK=1`。第 6 章整数二次规划使用 SCIP，由清单中的 PySCIPOpt 提供。外部 LaTeX 绘图需要 LaTeX、dvipng 和相关字体包。第 20 章的桌面视频例题使用 OpenCV 窗口，中文字体例题可使用宋体或 Noto Serif CJK SC。第 17 章先运行 `Pex17_1.py` 生成距离表，再运行 `Pex17_2.py`。

## 新版 Python 在例题中的用法

| 例题 | 写法 | 作用 |
|---|---|---|
| `Pex3_21.py` 二分法 | `math.signbit(fa) == math.signbit(fc)`（3.15） | 比较函数值的符号。两个极小的异号浮点数相乘可能下溢成负零，直接比较符号仍能选对半区。 |
| `Pex4_24.py` 双因素方差分析 | `np.array([*row for row in observations])`（3.15） | 按行展开六组观测，保持与因子编码的对应关系，省去创建二维数组再调用 `flatten()` 的步骤。 |
| `Pex8_10_1.py` 人口预测 | `batched(lines, 2, strict=True)`（严格模式自 3.13 起）和 `zip(..., strict=True)` | 每两行是年份和人口，每组内逐项配对。文件末尾缺行或一组内数量不等都会当场报错。 |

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

本轮以 Ubuntu 24.04、CPython 3.15.2 检查 349 份章节源码。选用的科学计算依赖已固定在清单中。每次验证先检查依赖完整性并实际求解一个 GLPK_MI 整数模型，再编译并运行各章示例。运行结果见 [GitHub Actions](../../actions/workflows/python315.yml)。

验证在临时目录内运行每个脚本，使用原章节数据及固定的交互输入。Matplotlib 使用 Agg 后端，Pillow 和 OpenCV 的桌面显示调用在测试中拦截。检查包含二分法下溢与浮点边界、方差分析的自由度和平方和、KS 统计量、整数二次规划的最优值 −17、聚类用的两两距离、人口记录缺项，以及仓库视频的 174 个可解码帧。可在已装好依赖的仓库根目录重跑 `python .github/scripts/verify_examples.py`。验证覆盖 Linux 命令行入口，未验证 Windows 桌面显示。
