# 研究状态

更新：2026-10-28。已整合第八批 9 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是统一上界

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}.
\]

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)、[前序路线归属](work/predecessor-route-map.md)及[接续归属](work/predecessor-continuation-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批给出三种原始次数控制：光滑 link 切锥条件下的极限四周期；实际孤立解消 cap 的整边界满射；以及允许非零 cap \(H^2\) 的有限标记图拼接。前两者分别避开极限射影性和固定 cap 模型计数。一般奇异 link、实际填充提取、统一直径及其余代数路线仍未解决，未得到普遍体积界或无限紧致变形类的反例。

## 第八批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| 秩一 CY3 的归一化 Ricci-flat 度量直径有界时，若一个紧 GH 极限的每个奇点都有至少一个光滑 link 切锥，则该子序的原始次数有界。 | [全局度量提取](work/metric-global-extraction.md)、[无极化解析边界](work/metric-unpolarized-analytic.md)。 | 由有限径向端构造非零紧四周期，无需极限射影性或固定 cap 家庭。逆否只给一个没有光滑 link 切锥的点，实际奇异集仍可孤立。 |
| 正规孤立复三维 germ 的实际 proper Kähler 解消 cap 有整满射 \(H^2(W,\mathbf Z)\to H^2(\partial W,\mathbf Z)\)。全部补域为此类时，秩一序列的固定核心与持续非零归一化二周期给原始次数界。 | [解消 cap](work/crepant-cap-model.md)、[整边界限制](work/crepant-cap-boundary.md)。 | 解消须在穿孔 germ 上同构，并取足够小的实际解消邻域。无需 germ／模型有限、link 的 \(H^1\) 条件、crepancy 或附着控制；任意平滑化 cap 不满足该满射结论。 |
| 固定完整外侧边界分面与有限局部整 \(H^1,H^2\) 图，足以控制含非零 \(H^2\) 和扭群的 cap 拼接限制。 | [非零 cap 上同调](work/ade-cap-profile-extension.md)、[扩张代数](work/ade-cap-extension-algebra.md)、[标记解析家庭](work/ade-cap-analytic-family.md)。 | 保留全部映射、固定目标标记和 ADE 接口相容性；比上一批零上同调 cap 的单接缝条件更强。任意 link 或未标记 germ 类型不能替代这些数据。 |
| 一个固定正规 \(\mathbf Q\)-Gorenstein germ 的射影 \(\mathbf Q\)-factorial terminal crepant 模型只有有限个，按固定目标上的同构计。 | [固定 germ 模型](work/crepant-germ-finiteness.md)。 | 非空时目标自动 canonical；解析情形允许缩小邻域。结论不对所有 germ 一致，也不计任意非射影修改；解消 cap 的主次数定理已不依赖此计数。 |
| 归一化 Ricci-flat、直径有界的 \(d_i\to\infty\) 序列中，尺度 \(r_i\le C d_i^{-1/6}\) 的带基点极限解析；实际收敛方程与横截分面可给标记 Milnor cap，实际紧 proper flat 解析家庭则给有限原始立方。 | [局部 cap 提取](work/metric-local-cap-extraction.md)、[全局家庭准则](work/metric-global-extraction.md#what-an-actual-compact-family-would-give)。 | 这些是不同的充分条件。解析极限不自动使原逼近域成为同一家庭，\(d_i^{-1/6}\ll r_i\ll1\) 的中间尺度及边界标记仍需提取。 |

## 核部门与支持边界

本节始终保留[实际理想核输入](work/source-point-object.md)、处处平坦的原节点曲线族、指定余维二梯度共同点及 \(1\le b\le49\) 的有界参数部门。

[转置曲线](work/kernel-quotient-fiber.md)的一般成员光滑整，数值类为 \(\gamma\)，且 \(H\gamma\le K\)。[属二排除](work/kernel-genus-two-exclusion.md)和[阿贝尔曲面下降](work/kernel-abelian-descent.md)使[普通两步估计](work/kernel-curve-quotient.md)覆盖全部 \(b\ge1\)：nef 实类 \(N\) 满足 \(H^2N\le18(H\gamma)^2(N\gamma)\)，所有共同点行列式满足 \(H^2L_x\le36bK^2\)。全部共同点复形已在同一个原参数标记中有界。

此前已关闭全部 \(b\ge1\) 的光滑整、无残余非共同点支持。令 \(e=H\gamma\le K\)，并选共同嵌入 \(Y\subset\mathbf P^N\)。[固定分量预算](work/source-fixed-tangent-divisor.md)与[参数 Hessian](work/source-fixed-tangent-hessian.md)给出

\[
B(e)=2e(e-3)_++\frac{e^2}{4}+2(N+2)e,
\qquad
H^2S\le18e^2\bigl(3e+2b+B(e)\bigr).
\]

在[固定切向曲线论证](work/source-fixed-tangent-curve.md)中，源节点与参数判别式 Hessian 分别处理：后者为零使重数一分量垂直，非零时给法次数界。[属二补充](work/source-genus-two-surface.md)用第一 jet 束给 \(S+3H\) nef。[正规支持推广](work/source-normal-residual.md)以 \(\operatorname{Jac}(S)\omega_S(3H)\) 的全局生成得到同一 nef 平移；无需假设正规奇点有理、典范或 lc。

一般支持中，[约化零支撑定理](work/source-singular-tangent.md)保留 \(P\gamma=0\) 及其有界嵌入族。[全局节点判别式](work/source-passive-residual.md)证明 \(Q_{ij}=HP_iP_j\) 负定。有限种 \(Q\) 与实际 Chern 恒等式给出的 \(HS^2\ge-e\)，使非零系统部分 \(B\) 有界便控制所有零系统系数，允许被包含残余；\(HC\) 和 \(HD_P\) 随后才成为有界量。

若所有非零系统分量的切向像二维，在删去零系统并集的开集上应用[实际 flat-limit 计算](work/source-excess-fiber.md)，只保留移动曲线即得 \(H^2B\le K^2\)，从而关闭任意混合支持。无需在整个多重支持上假设正则截面。[扩张代数](work/source-multiple-tangent.md)的预算 \(0\le\dim\operatorname{Ext}^1(Q,T)-h^0(\mathcal O_S)\le1\) 与[conductor 修正](work/source-conductor-tangent.md)继续保留。

正规整支持、非零切向系统中，\(S\gamma=2b_A-A^2+SC\)。适当相交残余有交长界；[整个残余在 \(S\) 上 Cartier](work/source-contained-cartier.md) 时则有 \(SC\le K^2/16\) 及 \(b_A\ge\lceil b/2\rceil\)。两类的 \(A^2\ge0\) 分支有界，负 \(A^2\) 仍是缺口。[外部残余](work/source-residual-cycle.md)以全重数保留在普通极限中，故 \(HC_{\mathrm{out}}\le K\)；被包含残余可以在局部模型中离开极限，不能据此断言全 \(HC\le K\)。该模型不是紧致核反例。

更一般的[点对象窗口](work/point-object-moduli.md)仍是充分条件；[行列式极化](work/point-determinant-polarization.md)已给有界体积的实际 big movable 线丛，其 nef 符号仍集中在非平坦曲线处。[低切向像](work/source-low-tangent-image.md)、[铅笔约束](work/source-pencil-completion.md)及[可动比较](work/source-pencil-movability.md)作为上述闭合的输入保留。完整特殊点对象界和任意 CY3 上的实际核存在性均未证明。

## 三次型与收缩边界

[无收缩三次型准则](work/finite-action-position.md)和[等变固定锥](work/finite-action-fixed-cone.md)已由[反射墙定理](work/contraction-cubic-induction.md)推广：点除子墙位于 Hessian 退化集；允许的 \(E^3=0\) 曲线除子墙是整三次型反射镜面。在 \(F>0\) 的 Lorentz Hessian 域中，局部有限镜面排列与腔传递给有限立方选择。实际收缩曲线 \(EC=-1\) 或 \(-2\) 保证反射整性；没有恢复无条件 Type-III Chern 界。

此论证允许无限镜面，但保留全部 big 初等墙的类型假设。等变版也要求实际固定锥的相应边界条件，自由商再用 norm 立方 \(|G|^2A^3\)。[整 Cartier 下降](work/contraction-divisorial-lattice.md)通过两个相邻的大生成倍数证明：光滑 crepant 源上相对数值平凡的 Cartier 类直接下降，目标拉回格饱和。目标子格的位置及限制三次型仍需几何控制；形式例子 \(F=6xyz\) 的饱和平面可有无界限制判别式，未被实现为实际收缩。

[周期核细化](work/finite-action-period-kernel.md)在源 \(\eta\) 和商 \(\eta\) 均给定上界时统一计数有限自由作用的共轭类，并给任意 Euler 特征的表示恒等式与负 Euler 时的忠实变形作用。固定源商的有限整周期、相同 \(H^3\) 作用对应相同 Kuranishi 作用是继承结果。新的 Enriques 例子在同一实际共轭类中有无界图次数，说明周期数据不控制固定标记下的位置；它不产生无限商变形类。

[一般小收缩定理](work/contraction-small-lattice.md)将[低秩节点结论](work/fixed-source-nodal-index.md)推广到全部小 cDV 收缩。Wilson 的非消失输入保持一个非零有效例外类，故实际小墙及原始支撑立方在源变形中持续；一个不可约秩二源族至多有两个目标最小立方。由此，有界 \(\rho\le2\) 源的一次小收缩目标、同一目标上的全部光滑射影小 crepant 模型及光滑化有界。个别例外曲线和奇点类型可以变化；任意长 flop 链没有统一界。

节点部门仍有更精细的[收缩极化界](work/conifold-polarization-index.md)、[配置运输](work/conifold-source-selector.md)和[整格约束](work/nodal-contraction-lattice.md)。前者控制局部指标、节点数及整例外配置，配置运输没有直接运输所有光滑化变形类。

高秩固定源的指标逃逸必须趋向非 big nef 边界，并伴随相邻 nef 区域变窄及完整负除子检测系统的最优 lc 阈值趋零。normal prime 若与节点例外曲线负交，则交数为 \(-1\) 且局部指标为一；控制联合饱和群还需完整秩的检测系统。[整周期计算](work/nodal-period-index.md)表明纯 \(H^3\) 和自由节点单值遗漏这一扭信息，而实际 spherical 配置的环境 Euler 配对能检测它。未得到高秩的统一阈值、宽度界或实际无限配置。

[任意局部节点指标](work/counterexample-mechanism.md)及[整手术扭群机制](work/conifold-torsion-realization.md)仍保留：局部相对射影小解消不等于紧致 CY3，实现无界联合饱和指标还需实际紧致收缩和全支撑光滑化关系。低秩有界源已被排除；高秩没有反例，也没有全面排除。

## 原始极化与 Serre 边界

秩一中令 \(H\) 为模扭原始 ample 生成元、\(d=H^3=\eta(X)\)。[通用 Serre 构造](work/serre-curve-existence.md)给稳定秩二束、唯一截面和实际 lci ribbon；[第五批属数研究](work/serre-genus-descent.md)保留

\[
1+\frac d8\le\gamma_H(X)\le1+100d.
\]

最低属数界仍等价于秩一体积问题。[nilpotent 平坦扩张笔](work/serre-minimal-boundary.md)实际包含原束，并有 \(0\to F\to R_n\to\mathcal O_Z(2mH)\to0\)，其中 \(c_2(R_n)=m^2H^2\)、\(c_3(R_n)=(2m-1)m^2d>0\)。在 \(m=10\) 时第二 Chern 次数从 \(200d\) 降至 \(100d\)，但留下长度 \(1900d\) 的孤立奇性。其截面零曲线不再满足原始对偶化恒等式。

[截面障碍](work/serre-derived-boundary.md)排除任意有限余长子层 \(P\subset R_n\) 成为稳定、局部自由且带截面的束的平坦极限。另一个实际 [ribbon resultant 边界](work/serre-ribbon-boundary.md)可以在带截面族中光滑，但 \(c_2\) 不降且双对偶仍奇异。局部自由双对偶的条件下降尚未实现；新的曲线修补或不同支撑几何仍开放。

[固定指标扩张](work/fixed-index-extension.md)继续给出 \(\Omega^1(kH)\) 在 \(k\ge81\)、\(\Omega^2(kH)\) 在 \(k\ge121\) 的高阶上同调消失，以及一般 \(S\in|121H|\) 的唯一光滑射影扩张和无阻完整典范锥。兼容条件为二次、三次方程；未控制的是表示规模和实际光滑性。

[截面格计算](work/rank-one-smoothing-lattice.md)中，\(A=H|_S\)、\(\Lambda=H^2(S,\mathbf Z)/\mathrm{tors}\) 满足 \([\Lambda:\mathbf ZA\oplus A^\perp]=121d\)。实际 Lefschetz 铅笔的不变格正是 \(\mathbf ZA\)，其 Gysin 像及群上同调扩张障碍的阶均保留指数 \(121d\)。[整 \(H^2\) 不变圈提升](work/rank-one-smoothing-specialization.md)不能去掉它；已引用定理在 \(H^4\) 所需的 \(H^3(X,\mathbf Q)=0\) 不适用于 CY3。

[典范填充格](work/rank-one-canonical-filling-lattice.md)对每个 \(d>0,c\ge0,c+2d\equiv0\pmod{12}\) 构造符合必要数值的原始特征向量、奇幺模格、秩一抽象代数 Hodge 格和根反射表示，甚至匹配形式 Lefschetz 节点数；\(d=6s,c=12\) 允许无界 \(d\)。这些不是实际 VHS、曲面、铅笔或 CY3，真实典范嵌入与处处光滑扩张仍不可省略。

第五批[Stanley–Reisner 构造](work/primitive-cone-smoothing.md)及[来源论证](work/primitive-cone-smoothing-source.md)继续说明给定表示大小不足以测量内在增长：quintic 细分给非原始 \(rH\)，原始 bicubic 类 \(mA+B\) 无界却始终有 \(\eta\le18\)。前序 \(H^4\) 特化缺陷仍按继承结果使用；未证明所有 CY3 都有保持原始极化的三球退化。

## 整拼接与度量边界

度量结论取秩一 Ricci-flat Kähler 形式 \([\omega_i]=d_i^{-1/3}H_i\)、\(\int\omega_i^3=1\)，并额外给定直径界。新的光滑 link 准则使极限奇点孤立且有限，并给弱径向锥坐标。各端有 \(\omega_\infty=d\theta\)、\(|\theta|=O(r)\)；截断后得到紧支撑闭二形式 \(\eta\)，满足 \(\int\eta\wedge\omega_\infty^2=\int\omega_\infty^3>0\)。紧四周期因此非零，再用[已有整四周期量化](work/metric-selector.md#four-period-quantization)界定 \(d_i\)。无需极限解析性或射影性。

所以在直径有界而 \(d_i\to\infty\) 的序列中，每个紧 GH 极限都须有一个奇点不具任何光滑 link 切锥。这不强迫实际奇异曲线：真正局部 Ricci-flat 孤立 germ \(u^p+x^2+y^2+z^2=0\) 可有同一 \(\mathbf C\times A_1\) 切锥而 Milnor 数无界。一般奇异 link 的端尚未由本批径向论证处理。

另一个独立机制只需实际孤立解消 cap、固定核心及归一化 Kähler 周期下界。实分解定理给边界限制的实满射；例外 SNC 曲面与 blowup 公式证明 \(H_3(W,\mathbf Z)\) 无扭，再由对偶性把它提升为整满射。若全部补域属于此类，Mayer–Vietoris 使 \(H^2(X_i,\mathbf Z)\to H^2(K,\mathbf Z)\) 满射。持续非零核心二周期迫使自由核心格秩一，原始 \(H_i\) 限制为 \(\pm h\)，从而 \(d_i\le(|\langle h,S\rangle|/p_0)^3\)。这允许 germ、模型和附着任意变化。

该机制要求原逼近域上有实际 proper Kähler 解消态射，并取孤立解析 germ 的小邻域原像。完整光滑 bubble 是仿射空间的射影 crepant 解消，不足以识别任意大截断为这种 cap；光滑仿射二次曲面的截断就给非满射例子。独立的固定 germ crepant 模型有限性仍有价值，但主次数界已不依赖模型数、固定 germ 或 link 的 \(H^1\) 限制。

[有限整限制数据准则](work/adapted-ade-carrier.md#finite-integral-restriction-profile)继续覆盖另一类情形：固定核心、有限标记整限制同态与一个周期正下界给 \(d_i\le(N/p_0)^3\)。[闭 ADE 综合](work/adapted-ade-period.md)、[原承载论证](work/metric-curve-locus.md)及[根局部系统](work/metric-curve-topology.md)保留。对[整 \(H^1,H^2\) 为零的增强 cap](work/ade-enhancement-profile.md)，[整拼接](work/ade-enhancement-cohomology.md)和[边界标记](work/ade-enhancement-boundary.md)仍只需每个补域的一条受控接缝，不需统一 cap 数或 Milnor 数。

允许 cap \(H^2\ne0\) 的新拼接定理则保留完整外侧分面图与有限局部整 \(H^1,H^2\) 图。ADE 接口使 Mayer–Vietoris 左端映射 \(c\) 满射，同态提升的变化可由源自同构吸收，剩余仅有限 \(\operatorname{Ext}^1(P,\ker c)\) 歧义。固定标记孤立解析 germ 的实际 Milnor 家庭，加上相容分面、接口和全局边界标记，可提供这些图；非 LCI 的 \(b_2=2\) cap 因而允许。此处不能沿用较弱的单接缝假设。

解析提取仍有三层区别。尺度 \(r_i\le C d_i^{-1/6}\) 的带基点极限可用整重标定得到正规解析结构；中间尺度尚未由此处理。原逼近域若确有共同盒中的收敛 hypersurface 方程和横截分面，可识别为标记 Milnor cap；正则核心环带上收敛全纯坐标可给接缝同位。若整个紧序列实际属于一个有限维 proper flat 解析家庭，则有限拓扑类型界定原始立方。切锥代数性、一个解析极限或一个完整 bubble 均不自动提供这些原域与家庭数据。

[单尺度 bubble](work/adapted-ade-bubble.md)、[局部抵消](work/ade-period-regularity.md)与[条件周期定理](work/metric-ade-period.md)继续区分实际投影和正规化周期；[四维格承载](work/metric-lattice-selection.md)保留其核心假设。任意相关极限的几何提取、持续非零核心二周期及普遍归一化直径界仍未获得。

## 保留路线

| 路线 | 保留结果与缺口 |
| --- | --- |
| [周期选择](work/birational-period-selection.md)、[双有理有界表示](work/birational-upgrade.md)、[变形腔运输](work/deformation-chamber-transport.md) | 给定 \(\eta\) 界时周期纤维统一有限；有界光滑代表已得。所有几何一般纤维极小模型的共同 \(\eta\) 界可原值传至特殊纤维，但一般模型的该界仍未证。 |
| [对数稳定性](work/logarithmic-stability.md)、[对称幂](work/logarithmic-exterior.md) | 实际 Atiyah 子对象排除所需的一段稳定区。精确渐近 tilt 半稳定假设可移除修正 BMT 误差；普通斜率稳定性不推出它，且保留光滑原始除子假设。 |
| [等变轨道](work/equivariant-orbit-selector.md)、[选择复形](work/equivariant-selector-complex.md) | 固定射线定位或不变 clique 仍是收缩部门的候选机制；全局粗稠密及自动弱 systolicity 已有紧致反例。 |
| [商锥选择](work/quotient-cone-selection.md)、[Wilson 延拓](work/quotient-wilson-extension.md) | norm 极化有界 Chern 次数；正指标 Chern 截面界可给商有界。Chern-null 射线的 nef 达到及 conductor 控制仍缺，未恢复无条件 Type-III 界。 |
| [算术选择](work/arithmetic-selector.md)、[nef 格宽](work/nef-lattice-width.md) | 实际最小 nef 面有宽度／判别式下降准则；所需宽度下界、调整判别式上界及一、二维面机制仍缺。 |
| [一般存在性输入](work/general-existence-input.md) | anti-nef 广义伴随的刚性结果保留；固定体积或非典范有界性没有通过已检查接口制造新整选择子。 |

[数值扭转](work/numerical-twist.md)、[整轨道选择](work/integral-boundary-selection.md)保留给定阈值量词；[实 nef 边界](work/real-nef-boundary.md)仍需有限有效性／NQC 表示。[有限覆盖下降](work/finite-cover-descent.md)、[有限稳定子](work/equivariant-cubic-selection.md)与[商数值数据](work/quotient-numerical-data.md)保留源假设；[jet 障碍](work/quantitative-positivity.md)和[几何扭转障碍](work/twist-selection-obstruction.md)未变。

## 当前推进

1. 非零低维切向像：控制剩余支持，特别是正规支持的负 \(A^2\) 及一般非 Cartier／混合被包含残余；零系统附件已由判别式定理控制。
2. 实际度量提取：处理奇异 link 的端，构造原逼近域上的解消映射或标记填充家庭，并控制持续核心周期与归一化直径。
3. 未受控收缩墙：处理 \(E^3\ne0\) 的曲线除子墙、高秩小收缩及任意长 flop 链，不能预设其目标三次型或极化有界。

有界局部 potential 的后续笔记尚未纳入本批结论。高秩节点指标、真正的 Serre 属数下降、典范光滑扩张、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第八批 9 篇冻结笔记，并通过链接保留此前成果。前七批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830、8e9aa74、1b8fbc3。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
