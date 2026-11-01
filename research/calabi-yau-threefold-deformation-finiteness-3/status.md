# 研究状态

更新：2026-11-01。恢复时完整重读 [ENTRY.md](ENTRY.md)，完成第二批三篇度量论证；首批四条全局路线的结果保留。

## 判定

**未解决。** 尚未证明或否定题面的[精确光滑变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。本批把秩一条件次数界从射影极限推进到实际紧 Kähler 解析极限，并建立 shrinking bubble 的 semismall 结构与高秩整类的两个推进接口。新论证均尚待独立复核。

沿用前序的

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}
\]

及其与目标有限性的桥梁，保留原证据状态。普遍 \(\eta\) 上界、秩一原始 ample 次数上界与实际无限紧致变形族均未得到。来源版本、继承范围与新推导的区分见 [source.md](source.md)。

## 第二批结果

| 路线 | 当前最强结果 | 适用范围与缺口 |
| --- | --- | --- |
| [Kähler 解析极限](work/metric-kahler-limit.md) | 秩一归一化 Ricci-flat 序列的直径有界，且一个紧 GH 极限具有实际 compact normal Kähler 解析实现时，原始次数有界。有限 Čech cocycle 的有理修正制造正周期整二类，再用 Lipschitz classifying map 传递。 | 不需极限射影、\(H^2(Y,\mathcal O_Y)=0\)、整极限度量或孤立奇异集。辅助 Kähler 势的全局相容性仍是输入；一般实际解析／Kähler 实现和统一直径选择未给出。 |
| [缩小尺度的 bubble](work/metric-bubble-algebraization.md) | 任意上述秩一序列的光滑、完备、非紧 shrinking bubble 满足 \([\Omega^2]=c_2(B)=0\) 于实四次上同调，且无紧复曲面。Sun–Zhang 新定理遂给到 affine 三维簇的 semismall projective crepant 收缩；目标奇点孤立时为 small。 | 无需原始次数趋于无穷。只约束实际光滑完备 bubble；非紧例外除子仍可存在，不能替代原紧极限的实际邻域。新论文的局部 Hörmander 估计仍为 Question 5.1。 |
| [高秩整类与 nef 障碍](work/metric-integral-nef-obstruction.md) | 统一有界代表的整类消灭所有归一化面积低于固定阈值的曲线；从射影值映射所得类可在无谱隙假设下修正为同类 \((1,1)\) curvature，修正量趋零于 \(L^2\)，trace 保持有界。 | 小面积负曲线见证会迫使 nef；更强的 \(L^3\) 修正加满秩极限映射会给 bounded-volume big line bundle，在光滑 canonical core 上进一步为 ample。这两个额外输入均未证明，\(L^2\) 不能直接控制三次 curvature concentration。 |

## 首批结果

| 路线 | 当前最强结果 | 适用范围与缺口 |
| --- | --- | --- |
| [实际收缩](work/nef-rank-reduction.md) | 每个非 fibered 光滑成员经至多 \(\rho(X)-1\) 次实际收缩，得到 canonical Gorenstein、\(K\simeq\mathcal O\)、\(H^1=H^2=0\) 的目标，其每个非零有理 nef 类都是 ample。目标上任何 ample Cartier 除子 \(A\) 原值拉回：\(\eta(X)\le A^3\)。 | 目标无需 terminal 或 Q-factorial。若原 nef cone 有有理极端射线，则得到 fibration 或 Picard-one canonical 目标。尚未统一界定所选目标的整 ample 次数；高秩目标可能只有无理 nef 边界。 |
| [射影度量极限](work/metric-projective-limit.md) | 秩一、单位 Kähler 体积且直径有界的 Ricci-flat 序列，若一个紧 GH 极限有连续映射到射影空间，在 regular 部分 holomorphic 且某点微分非零，则原始次数有界。实际 normal projective 解析实现自动满足这一条件，允许奇异曲线。 | 原定理保留；其 map-transfer lemma 是第二批 Kähler 扩展的输入。一般解析实现、每个变形类的统一直径选择及高 Picard 数仍未解决。 |
| [primitive transition](work/primitive-transition-reduction.md) | 明确 Gross 全局归结中的 transported polarization 指标条件；构造任意 \(m\) 的局部 smoothing，其四维总空间 terminal Gorenstein、中心 canonical Gorenstein，而所给 Weil 除子的 Cartier 指标恰为 \(m\)。 | 证明仅靠这些局部奇点条件不能界定指标。例子为 affine，未实现任意 \(m\) 的紧 CY，也未否定固定 seed 优化后的指标界。有限过渡深度仍需有限分支。 |
| [自由商提升](work/quotient-lift-obstruction.md) | 在继承群阶界和有限 \(H^3\) 作用后，用实际自由作用的 \(H^1_{\rm free}(G,\ker\rho_3)\) 表达剩余共轭问题；只需有限有理多面锥捕获自由有限群的不变 ample 类，就可推出有限实际共轭类。 | 允许 \(H^3\) 作用不忠实；抽象群 cocycle 不替代实际自由自同构。尚未对一般源建立所需几何捕获性质，也未生产普遍有界源。 |

给定 numerical semiampleness 使“fibered”等价于存在非零有理 nef 零立方类，因此该部门可进入既有 fibered 有界性。Nikulin 修订版的 \(\rho>40\) 结论只给 small extremal ray 或**实** nef 零立方类，不能删除无理残余。即使所有 Picard 数都已界定，光滑秩一的 \(\eta=H^3\) 问题仍完整保留。

## 度量推进

本批最直接超出旧条件的结论是去掉了极限的射影假设。实际紧 Kähler 空间的局部势给有限实常数 Čech 二 cocycle；在有限维 cocycle 空间中作有理近似，修正局部 connection，使归一化 curvature 仍有正 mixed period。清分母得到 topological unitary line bundle，取其 Lipschitz 射影值 classifying map。此映射无需 holomorphic，bounded connection transgression 与 capacity cutoff 保持总周期。传至近似簇后仍有

\[
\alpha_i=F_i^*\omega_{\rm FS},\qquad
0<c\le\int_{X_i}\alpha_i\wedge\omega_i^2
=m_i d_i^{1/3}\le C,
\qquad m_i\in\mathbf Z_{>0}.
\]

构造没有假设任意 singular de Rham 复形的 Poincaré lemma，也没有把有理 \((1,1)\) 类的稠密性作为输入。近似后的 curvature 可失去逐点正性和类型，正的总 mixed period 已经足够。常数、Čech 分母和 Lipschitz 界都可以依赖这一个极限，因为一个无界次数序列的一条收敛子列已足以产生矛盾。

因此秩一方向现在可集中寻找：每个精确变形类一个统一有界直径的归一化代表，以及其序列极限的实际 compact normal Kähler 解析实现。仅有代数切锥、光滑 bubble 的 affine algebraization 或局部复坐标仍不提供这组全局条件。高秩方向还要控制整类对曲线的符号；本批的面积阈值与 \(L^3\) 条件把这一缺口具体化。

## 后续方向

1. **实际 Kähler 实现与直径选择。** 正周期整类已经可从实际紧 Kähler 解析实现提取，继续寻找该实现的来源。局部 weighted \(\bar\partial\) 估计及其边界／算子 domain 条件是一个明确接口；原 Kähler 形式局部 exactness 不能由小而非零的周期替代。类内最优直径的统一上界仍是独立问题。
2. **高秩 curvature 与负曲线。** 尝试用 scalar potential gluing 或适用的形式估计，把现有 \(L^2\) 修正推进到 \(L^3\)；Cheeger–Naber 的 scalar Hessian \(L^q\)、\(q<4\)，不能直接用于当前 one-form correction。另一条路径是证明非 nef 必有面积趋零的负曲线见证。光滑 canonical core 上，big 已自动 ample，可先处理这一部门。
3. **全局代数生产。** 继续从实际 canonical 收缩目标直接生产有界 Cartier 体积，并保留固定 seed 的指标／自由商作用路线。统一 Cartier 指标、Picard 秩或有限过渡深度本身均不等于次数界。仍不逐个 K3 拼接格式或旗族验证。

## 记录范围

首批提交为 `7b18134`。第二批改动为本页、[来源记录](source.md)与三篇新度量论证；首批四篇论证保持原文。入口、输入、仓库 `AGENTS.md`、其他研究单元及 research-cache 均未修改。只对本批记录做文件与链接检查，没有追加独立数学审计。原研究目标继续推进。
