# 研究状态

更新：2026-10-28。已整合第七批 11 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是统一上界

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}.
\]

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)、[前序路线归属](work/predecessor-route-map.md)及[接续归属](work/predecessor-continuation-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批将源支持界推进到允许任意残余的混合切向类型，证明正规支持的统一 nef 平移，并以全局节点判别式控制零切向系统的全部系数。三次型选择已允许指定除子收缩墙；有界低秩源的一次任意小收缩及实际带标记的 ADE 增强填充也得到有界性结论。一般非零低维切向像、未受控收缩墙与任意极限的几何提取仍开放，未得到普遍体积界或无限紧致变形类的反例。

## 第七批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| 正规整 Cartier 支持有 \(S+3H\) nef。实际核部门中，非零切向系统、适当相交残余及 \(A^2\ge0\) 的支持有界，含零属数荷情形。 | [正规支持](work/source-normal-residual.md)。 | 平移本身只需光滑 \(K\)-平凡 \(Y\)、很丰沛 \(H\) 和正规 \(S\)，不要求有理或 lc 奇点。非正规支持及负 \(A^2\) 不由此自动解决。 |
| 切向系统非零的部分 \(B\) 有界，即推出全部零系统分量的系数有界；每个分量为零系统或二维切向像时，全支持与点对象有界。 | [全局节点判别式](work/source-passive-residual.md)、[混合支持](work/source-normal-residual.md)。 | 允许非正规、可约、多重支持及任意残余，不预设 \(HC\) 或 \(HD_P\) 界。当前剩余集中在非零、像维数至多一的分量；\(B\) 有界仍是一般系数定理的条件。 |
| 正规整 \(S\) 上整个残余 \(C\) 若为 Cartier 曲线，则 \(2SC=(A-C)C\)、\(SC\le K^2/16\)；\(A^2\ge0\) 分支有界。 | [被包含 Cartier 残余](work/source-contained-cartier.md)、[外部残余曲线](work/source-residual-cycle.md)。 | 要求非零实际切向系统。环境中的 lci 包含不推出在奇异 \(S\) 上 Cartier；一般被包含或混合残余、负 \(A^2\) 仍保留。 |
| 有限整三次型的集合若每个 big 初等墙均为点除子墙或 \(E^3=0\) 的整反射曲线除子墙，则有界。 | [收缩墙与反射选择](work/contraction-cubic-induction.md)、[除子收缩格](work/contraction-divisorial-lattice.md)。 | 任意 Picard 秩，无需 \(c_2\)、单连通性、锥猜想或目标体积界。一般小收缩墙和 \(E^3\ne0\) 的曲线除子墙仍不在定理范围。 |
| 有界且 \(\rho\le2\) 的光滑源，其一次任意射影小收缩目标、同目标上的光滑射影小 crepant 模型及光滑化均有界。 | [一般小收缩](work/contraction-small-lattice.md)。 | 允许孤立 cDV 奇点；每个光滑不可约秩二源族至多有两个目标最小 ample Cartier 立方。未控制任意长 flop 链或任意高秩源。 |
| 实际穿孔底 ADE 丛加上 \(H^1(Q,\mathbf Z)=H^2(Q,\mathbf Z)=0\) 的 cap，在每个补域控制一条外侧接缝即可给有限整限制数据及原始次数界。 | [增强填充](work/ade-enhancement-profile.md)、[整上同调](work/ade-enhancement-cohomology.md)、[接缝标记](work/ade-enhancement-boundary.md)。 | 保留固定核心、有限个实际接缝同位类和归一化周期正下界；不需统一 cap 数或 Milnor 数。任意极限提取、非零 cap \(H^2\) 及失控接缝仍在本批之外。 |

## 核部门与支持边界

本节始终保留[实际理想核输入](work/source-point-object.md)、处处平坦的原节点曲线族、指定余维二梯度共同点及 \(1\le b\le49\) 的有界参数部门。

[转置曲线](work/kernel-quotient-fiber.md)的一般成员光滑整，数值类为 \(\gamma\)，且 \(H\gamma\le K\)。[属二排除](work/kernel-genus-two-exclusion.md)和[阿贝尔曲面下降](work/kernel-abelian-descent.md)使[普通两步估计](work/kernel-curve-quotient.md)覆盖全部 \(b\ge1\)：nef 实类 \(N\) 满足 \(H^2N\le18(H\gamma)^2(N\gamma)\)，所有共同点行列式满足 \(H^2L_x\le36bK^2\)。全部共同点复形已在同一个原参数标记中有界。

此前已关闭全部 \(b\ge1\) 的光滑整、无残余非共同点支持。令 \(e=H\gamma\le K\)，并选共同嵌入 \(Y\subset\mathbf P^N\)。[固定分量预算](work/source-fixed-tangent-divisor.md)与[参数 Hessian](work/source-fixed-tangent-hessian.md)给出

\[
B(e)=2e(e-3)_++\frac{e^2}{4}+2(N+2)e,
\qquad
H^2S\le18e^2\bigl(3e+2b+B(e)\bigr).
\]

在[固定切向曲线论证](work/source-fixed-tangent-curve.md)中，源节点与参数判别式 Hessian 分别处理：后者为零使重数一分量垂直，非零时给法次数界。[属二补充](work/source-genus-two-surface.md)用第一 jet 束给 \(S+3H\) nef。本批将该平移推广到任意正规整 \(S\)：\(\operatorname{Jac}(S)\omega_S(3H)\) 全局生成，基点仅在有限奇点处，所以 \(\omega_S(3H)\) nef；无需假设奇点有理、典范或 lc。

一般支持中，[约化零支撑定理](work/source-singular-tangent.md)保留 \(P\gamma=0\) 及其有界嵌入族。新的全局节点判别式在整个零系统分量并集上给首非零法项，证明 \(Q_{ij}=HP_iP_j\) 负定。约化支撑有界使 \(Q\) 只有有限种；实际 Chern 恒等式 \(\gamma=i_*c_1(\lambda)-S^2+[C]\) 又给 \(HS^2\ge-e\)。因此非零系统部分 \(B\) 有界便控制所有零系统系数，允许被包含残余；\(HC\) 和 \(HD_P\) 随后才成为有界量。

若所有非零系统分量的切向像二维，在删去零系统并集的开集上应用[实际 flat-limit 计算](work/source-excess-fiber.md)，只保留移动曲线即得 \(H^2B\le K^2\)，从而关闭任意混合支持。无需在整个多重支持上假设正则截面。[扩张代数](work/source-multiple-tangent.md)的预算 \(0\le\dim\operatorname{Ext}^1(Q,T)-h^0(\mathcal O_S)\le1\) 与[conductor 修正](work/source-conductor-tangent.md)继续保留。

正规整支持、非零切向系统中，\(S\gamma=2b_A-A^2+SC\)。适当相交残余有交长界；整个残余在 \(S\) 上 Cartier 时则有 \(SC\le K^2/16\) 及 \(b_A\ge\lceil b/2\rceil\)。两类的 \(A^2\ge0\) 分支因此有界，负 \(A^2\) 仍是缺口。没有全支持正则截面时，外部残余 \(C_{\mathrm{out}}\) 仍以全重数保留在普通极限中，故 \(HC_{\mathrm{out}}\le K\)；被包含残余可以在局部模型中离开极限，不能据此断言全 \(HC\le K\)。该模型不是紧致核反例。

更一般的[点对象窗口](work/point-object-moduli.md)仍是充分条件；[行列式极化](work/point-determinant-polarization.md)已给有界体积的实际 big movable 线丛，其 nef 符号仍集中在非平坦曲线处。[低切向像](work/source-low-tangent-image.md)、[铅笔约束](work/source-pencil-completion.md)及[可动比较](work/source-pencil-movability.md)作为上述闭合的输入保留。完整特殊点对象界和任意 CY3 上的实际核存在性均未证明。

## 三次型与收缩边界

[无收缩三次型准则](work/finite-action-position.md)和[等变固定锥](work/finite-action-fixed-cone.md)仍保留。本批改用 \(F>0\) 且 Hessian 有 Lorentz 符号的域：点除子墙位于 Hessian 退化集；允许的 \(E^3=0\) 曲线除子墙是整三次型反射镜面。整群作用适当使完整镜面排列局部有限，有限路径跨镜给腔传递，再从有限个三次型域选整 ample 类。实际收缩曲线 \(EC=-1\) 或 \(-2\) 保证反射整性；没有恢复无条件 Type-III Chern 界。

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

[有限整限制数据准则](work/adapted-ade-carrier.md#finite-integral-restriction-profile)设秩一 \(X_i\) 含同一个固定核心 \(K\)，补域的 \(H^2(W_i,\mathbf Z)\to H^2(\partial K,\mathbf Z)\) 在固定目标标记中只有有限种含扭同态。若核心上一个固定整二循环的归一化 Kähler 周期有共同正下界 \(p_0\)，整 Mayer–Vietoris 将原始极化放入有限个秩一核，给出 \(d_i\le(N/p_0)^3\)。只有有理维数或未标记抽象群有限并不够。

此前[闭 ADE 综合](work/adapted-ade-period.md)已从实际闭管拓扑得到这些有限数据，保留[原承载论证](work/metric-curve-locus.md)及[根局部系统计算](work/metric-curve-topology.md)。本批新增穿孔闭曲面上的实际 ADE 丛与 cap 拼接：若每个 cap 的整 \(H^1,H^2\) 为零，则 cap 杀掉横截不变类，而边界圈恢复 \(H^2(W,\mathbf Z)=\mathbf Z\beta\)，底可有任意属。

一条实际外侧接缝 \(\iota:E\hookrightarrow\partial W\) 给出完整整公式 \(\beta|_{\partial W}=\pm\iota_!\eta\)，其中 \(\eta\) 是 \(H^1(E,\mathbf Z)=\mathbf Z\) 的原始生成元。每个补域只要有一条接缝落在固定有限个带余定向环境同位类中，就有有限限制数据；不要求统一 cap 数、Milnor 数或根格标记。连同固定核心和周期下界，这给原始次数界。

模型 \(q(z)-u^{2m}=\varepsilon\) 的实际乘积 Milnor box 具有平凡 \(\mathbf{RP}^3\) 侧边界丛、\(2m\) 个 Morse 点、\(H^1=H^2=0\) 及 \(H_3=\mathbf Z^{2m-1}\)。固定正则边界环带上实际投影的 \(C^1\) 收敛足以控制接缝同位类；仅有度量收敛或固定总边界微分同胚类型不够。一般 cap 的 \(H^2\ne0\)、非孤立填充或失控接缝尚未进入本批定理。

[单尺度 bubble 论证](work/adapted-ade-bubble.md)另保留真实完整 \(\mathbf C\times\mathrm{ALE}\) 极限、同尺度存活根及实际投影的非恒定全局 Lipschitz 极限。[局部抵消](work/ade-period-regularity.md)与[条件周期定理](work/metric-ade-period.md)继续表明纤维完备性不自动给周期正规化。新 cap 拼接定理使用其明确拓扑与接缝假设，没有从任意横截切锥推出它们。

[原度量选择](work/metric-selector.md)和[四维格承载](work/metric-lattice-selection.md)仍保留各自直径与核心假设。当前缺口是从任意相关极限提取完整填充及有限整限制数据，尤其处理增强点、开放分层与额外拓扑；没有普遍直径界、普遍填充提取或普遍原始次数界。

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
2. 实际度量提取：建立填充与边界标记，处理非零 cap \(H^2\)、非孤立情形及全局无极化极限。
3. 未受控收缩墙：处理 \(E^3\ne0\) 的曲线除子墙、高秩小收缩及任意长 flop 链，不能预设其目标三次型或极化有界。

非 LCI cap 扩展、全局极限提取和 crepant cap 模型的后续笔记尚未纳入本批结论。高秩节点指标、真正的 Serre 属数下降、典范光滑扩张、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第七批 11 篇冻结笔记，包含四篇源支持笔记及接续归属记录，并通过链接保留此前成果。前六批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830、8e9aa74。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
