# 来源与论证归属

更新：2026-11-01。本单元按 [ENTRY.md](ENTRY.md) 启动；题面、输入权威性与完整入口均已读取。既有成果作为出发点保留，不另行重证；本批新推导尚待独立复核。

## 输入版本

| 来源 | 固定版本 | 本单元使用范围 |
| --- | --- | --- |
| [Physics Atlas 56](input/56-calabi-yau-threefold-deformation-finiteness.md) | `56822bf` | 光滑射影 strict CY 三维簇的无极化、精确光滑变形有限性；不允许用奇异过渡识别变形类。 |
| [Numerical Semiampleness of Nef Adjoint Divisors](input/openai/numerical-semiampleness/sections/introduction.tex) | 2026-10-03，`1581d4c` | Theorem `thm:main` 与 Corollary `cor:cy`：klt、数值平凡的有理对上，nef 有理 Cartier 除子在同一簇上有 semiample 数值代表。 |
| [Log abundance in characteristic zero](input/openai/log-abundance/sections/introduction.tex) | 2026-09-24，`1581d4c` | 在论文的普通有效边界假设下采用丰沛性；不把任意 nef 实类改写为有效边界。 |
| [Minimal models and Mori fibre spaces for generalized log canonical Q-pairs](input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) | 2026-09-24，`1581d4c` | 保留有理固定 b-data 与其存在性量词；不据此断言任意 MMP 终止、统一步数或统一 Cartier 指标。 |
| [前一单元状态](../calabi-yau-threefold-deformation-finiteness-2/status.md) | `a874b1c` | 保留最小整 nef-big 体积 \(\eta\) 的变形不变性及其与目标有限性的桥梁、已经完成的条件部门和失败机制。启动时该单元工作树与此固定提交无差异。 |
| [research-cache 接续尝试](https://github.com/ACACIA0047/research-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261028-remarked-lc-threshold/ATTEMPT.md) | `e2eebb6` | 已有实际 lc member、有限正阈值 sector 与受控 re-marking 结果；一般固定 seed 的最优 Chern cost 和跨双有理类覆盖仍未界定。由本机只读副本读取该固定提交。 |

三篇给定论文按 [input/README.md](input/README.md) 的权限直接采用。其他论文属于普通文献输入，其结论保留原始假设，不自动获得给定论文的权威性。

## 承接边界

本单元不把前序路线、待办或附加限制转为新任务要求。下列接口用于避免重复投入。

* [实 nef 边界](../calabi-yau-threefold-deformation-finiteness-2/work/real-nef-boundary.md)已经区分有理 semiampleness、有限实有效表示和 NQC。已有实际 irrational null ray 例子仍有 \(\eta=6\)，所以无理性本身不是无界性证据。
* [定量 positivity](../calabi-yau-threefold-deformation-finiteness-2/work/quantitative-positivity.md)已经分析给定 jet 方法的量词与缩放。秩一代入所得不等式是体积下界，不能转为需要的体积上界。
* [双有理有界性升级](../calabi-yau-threefold-deformation-finiteness-2/work/birational-upgrade.md)保留从 bounded birational representatives 到 bounded movable section ring 的结论；任意模型上仍有 nef chamber 问题。本批的实际收缩路线可直接拉回 ample Cartier 除子，因而不需要从任意双有理对应制造 nef pullback。
* [有限覆盖下降](../calabi-yau-threefold-deformation-finiteness-2/work/finite-cover-descent.md)与[实际作用传播](../calabi-yau-threefold-deformation-finiteness-2/work/quotient-irrational-action.md)已经提供有界源的群阶界与实际共轭传播。有限数值作用不能自动替代有限几何作用。
* [度量选择](../calabi-yau-threefold-deformation-finiteness-2/work/metric-selector.md)给秩一归一化的四周期量化 \(\int_Z\omega^2\in d^{1/3}\mathbf Z\)，其中 \(d=H^3\)。[孤立端 exactness](../calabi-yau-threefold-deformation-finiteness-2/work/metric-isolated-end-exactness.md)的结果保留实际端 potential 与解析实现条件；一般曲线奇异集仍需新的周期提取机制。

## 首批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [实际收缩与 canonical core](work/nef-rank-reduction.md) | 给定 numerical semiampleness 加标准双有理事实，推出实际有限收缩至没有非零有理 nef 边界的 canonical 目标；目标 ample Cartier 体积原值拉回。另将 Nikulin 的有理／实边界结论用于高秩残余诊断。 |
| [primitive transition 与指标](work/primitive-transition-reduction.md) | 记录 Gross 的全局 reduction 的准确量词；构造局部 terminal Gorenstein 四维 smoothing 中无界的 transported Weil Cartier 指标。局部例子不构成紧 CY 反例。 |
| [商作用的提升障碍](work/quotient-lift-obstruction.md) | 在继承群阶界、周期作用与共轭传播后，用实际自由作用的 nonabelian cohomology 子集表达剩余提升问题；不把抽象群例子当作几何实现。 |
| [射影度量极限与原始次数](work/metric-projective-limit.md) | capacity 与 harmonic regularity 使实际极限上的连续、正秩 holomorphic projective map 成为 Lipschitz；向光滑近似传递整二类，给秩一原始次数界。实际射影解析极限无需孤立奇异集；统一直径与一般解析实现仍未给出。 |

## 第二批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [Kähler 解析极限与整周期](work/metric-kahler-limit.md) | 保留首批 capacity、坐标 Lipschitz 和 map-transfer；有限 good cover、局部 Kähler 势与 pluriharmonic 精确序列为标准来源。实常数 cocycle 的有理修正、bounded connection transgression 及正整 mixed period 是本批推导。实际紧 Kähler 解析实现已足够，不再另需射影性。 |
| [shrinking bubble 与 affine 收缩](work/metric-bubble-algebraization.md) | 在原四周期格上加入缩放因子 \(r_i^{-4}\)，不需 \(d_i\to\infty\) 即排除光滑完备 shrinking bubble 的紧复曲面；结合 Sun–Zhang 2026 普通文献定理，得到 semismall affine contraction。该文的局部 Hörmander Question 5.1 仍保留为缺口。 |
| [高秩整类的 nef 障碍](work/metric-integral-nef-obstruction.md) | 有界整代表消灭小面积曲线；Kähler identity 给无谱隙的 \(L^2\) type correction 与 trace 保持。\(L^3\) 强化下使用 Demailly Morse inequality 得 bounded-volume big bundle；光滑无收缩 core 上 effective 自动 ample。\(L^3\) 强化和小面积负见证均为未证条件。 |

## 普通文献

* Engel–Filipazzi–Greer–Mauri–Svaldi，[arXiv:2507.00973v1](https://arxiv.org/html/2507.00973v1)，Corollaries 1.2、8.3：fibered CY 三维簇的有界性。
* Nikulin，附 Shokurov appendix，[arXiv:alg-geom/9401010v2](https://arxiv.org/pdf/alg-geom/9401010v2)，1994-09-12，Theorems 4.3.1、4.3.1′：本批使用正文的阈值 40；摘要页仍有旧版本的 93。实 nef 零立方类不等于有理类，也不直接产生 fibration。
* Gross，[Primitive Calabi–Yau Threefolds](https://arxiv.org/abs/alg-geom/9512002)，§3：primitive deformation/degeneration 的全局方向及 transported polarization 的统一指标条件。精确范围与当前缺口见对应研究记录。
* Cheeger–Naber，[Regularity of Einstein manifolds and the codimension 4 conjecture](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf)，Theorem 1.4；Honda，[arXiv:1410.3296v5](https://arxiv.org/pdf/1410.3296v5)，Corollary 1.3、式 (1.4)：分别用于非塌缩 Einstein 极限的奇异集余维与弱调和函数的局部梯度控制。
* Tosatti，[Ricci-Flat Metrics on Calabi–Yau Manifolds](https://epubs.siam.org/doi/full/10.1137/25M1805515)，ICM 2026，§4.1–4.2：Theorem 4.1 固定复流形与上同调紧集；Theorem 4.5 处理固定流形上趋向 nef-big 类的序列。这些结论不供应跨所有变形类的统一直径或任意归一化极限的射影实现。
* Graf–Kirschner，[Finite quotients of three-dimensional complex tori](https://www.numdam.org/item/10.5802/aif.3326.pdf)，§3.1：奇异 Kähler 空间的局部势、pluriharmonic 精确序列及 smooth partition；Giesecke，[Simpliziale Zerlegung abzählbarer analytischer Räume](https://link.springer.com/article/10.1007/BF01111199)，Math. Z. 83 (1964)，177–213：复解析空间 triangulability。后者采用标准定理及检得的出版记录，原文全文访问受限；不需要 Lipschitz triangulation。
* Sun–Zhang，[On complete Ricci–flat Kähler manifolds, arXiv:2610.29891v1](https://arxiv.org/html/2610.29891v1)，2026-10-21，Theorem 1.1：Euclidean volume growth 下的 projective crepant affine algebraization；Theorems 2.4–2.5 与 Question 5.1 区分完备全局 weighted solvability 和尚未完成的局部接口。此为普通新文献，未提升为给定输入的特殊权威。
* Demailly，[Analytic Methods in Algebraic Geometry](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf)，(4.5)–(4.6)、§8.A：Kähler identity 和 holomorphic Morse inequality。Cheeger–Naber 同上，Theorem 7.20 的 scalar Hessian \(q<4\) 范围只记录为后续接口，没有据此宣称 one-form 的 \(L^3\) 修正已成立。

每条新论证的适用范围、推导及其他直接来源放在对应记录中。本批不宣称普遍有界性、完整文献排除或实际无限紧致变形族。
