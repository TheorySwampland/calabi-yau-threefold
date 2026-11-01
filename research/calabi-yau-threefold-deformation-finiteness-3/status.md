# 研究状态

更新：2026-11-01。已完整读取 [ENTRY.md](ENTRY.md)，完成首批四条全局路线的探索与记录。

## 判定

**未解决。** 尚未证明或否定题面的[精确光滑变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。本批得到实际收缩归结、去掉孤立奇异集限制的条件性度量次数界，以及两个全局机制的准确剩余障碍。新论证均尚待独立复核。

沿用前序的

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}
\]

及其与目标有限性的桥梁，保留原证据状态。普遍 \(\eta\) 上界、秩一原始 ample 次数上界与实际无限紧致变形族均未得到。来源版本、继承范围与新推导的区分见 [source.md](source.md)。

## 首批结果

| 路线 | 当前最强结果 | 适用范围与缺口 |
| --- | --- | --- |
| [实际收缩](work/nef-rank-reduction.md) | 每个非 fibered 光滑成员经至多 \(\rho(X)-1\) 次实际收缩，得到 canonical Gorenstein、\(K\simeq\mathcal O\)、\(H^1=H^2=0\) 的目标，其每个非零有理 nef 类都是 ample。目标上任何 ample Cartier 除子 \(A\) 原值拉回：\(\eta(X)\le A^3\)。 | 目标无需 terminal 或 Q-factorial。若原 nef cone 有有理极端射线，则得到 fibration 或 Picard-one canonical 目标。尚未统一界定所选目标的整 ample 次数；高秩目标可能只有无理 nef 边界。 |
| [度量极限](work/metric-projective-limit.md) | 秩一、单位 Kähler 体积且直径有界的 Ricci-flat 序列，若一个紧 GH 极限有连续映射到射影空间，在 regular 部分 holomorphic 且某点微分非零，则原始次数有界。实际 normal projective 解析实现自动满足这一条件，允许奇异曲线。 | 不再需要超平面避开整个奇异集、局部 cap 或极限 Kähler 形式的 exactness。一般解析实现、每个变形类的统一直径选择及高 Picard 数仍未解决。 |
| [primitive transition](work/primitive-transition-reduction.md) | 明确 Gross 全局归结中的 transported polarization 指标条件；构造任意 \(m\) 的局部 smoothing，其四维总空间 terminal Gorenstein、中心 canonical Gorenstein，而所给 Weil 除子的 Cartier 指标恰为 \(m\)。 | 证明仅靠这些局部奇点条件不能界定指标。例子为 affine，未实现任意 \(m\) 的紧 CY，也未否定固定 seed 优化后的指标界。有限过渡深度仍需有限分支。 |
| [自由商提升](work/quotient-lift-obstruction.md) | 在继承群阶界和有限 \(H^3\) 作用后，用实际自由作用的 \(H^1_{\rm free}(G,\ker\rho_3)\) 表达剩余共轭问题；只需有限有理多面锥捕获自由有限群的不变 ample 类，就可推出有限实际共轭类。 | 允许 \(H^3\) 作用不忠实；抽象群 cocycle 不替代实际自由自同构。尚未对一般源建立所需几何捕获性质，也未生产普遍有界源。 |

给定 numerical semiampleness 使“fibered”等价于存在非零有理 nef 零立方类，因此该部门可进入既有 fibered 有界性。Nikulin 修订版的 \(\rho>40\) 结论只给 small extremal ray 或**实** nef 零立方类，不能删除无理残余。即使所有 Picard 数都已界定，光滑秩一的 \(\eta=H^3\) 问题仍完整保留。

## 度量推进

本批最直接超出旧条件的结论是移除了射影极限的有限奇异集要求。关键构造为

\[
\alpha_i=F_i^*\omega_{\rm FS},\qquad
0<c\le\int_{X_i}\alpha_i\wedge\omega_i^2
=m_i d_i^{1/3}\le C,
\qquad m_i\in\mathbf Z_{>0}.
\]

极限上的 holomorphic 坐标通过 capacity 去奇点与调和梯度估计成为 Lipschitz；这些坐标给可传至近似簇的光滑射影值映射。映射在近似簇上不必 holomorphic。大 regular core 上的正性与小体积补集上的统一导数界共同保证整类的正周期。常数可以依赖这一个极限，因为一个无界次数序列的一条收敛子列已足以产生矛盾。

因此秩一方向现在可集中寻找：每个精确变形类一个统一有界直径的归一化代表，以及其序列极限上的上述全局映射。仅有代数切锥仍不够。把实际 compact Kähler 解析实现升级为具有正周期的整二类，可能进一步弱化射影假设；其中的全局上同调与 current 配对还没有证明，不能先作为结论采用。

## 后续方向

1. **全局解析实现与整类。** 保留已经完成的射影映射传递，探索实际紧 Kähler 解析极限是否已经足以提取正周期整类，并区分局部解析实现与全局 line bundle。与此同时，类内最优直径的统一上界仍是独立问题。
2. **canonical 目标上的整 ample 选择。** 从实际收缩目标直接生产有界 Cartier 体积，可绕过任意双有理模型的 chamber 运输。先以光滑 Picard-one 目标作必要测试；统一 Cartier 指标或秩界本身不等于次数界。
3. **固定 seed 的全局指标或作用约束。** 在局部无界例子以外使用紧性、实际可实现性与允许的模型／极化优化；自由商路线则只针对真实作用 strata 上的剩余共轭类。两条路线都保留全局生产缺口，不再逐个 K3 拼接格式或旗族验证。

## 记录范围

首批记录为本页、[来源记录](source.md)与 `work/` 中四篇论证。入口、输入、仓库 `AGENTS.md`、其他研究单元及 research-cache 均未修改。只对新增记录做文件与链接检查，没有追加独立数学审计。原研究目标保持 active。
