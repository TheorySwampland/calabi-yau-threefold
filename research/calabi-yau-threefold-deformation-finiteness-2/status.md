# 研究状态

更新：2026-10-28。已整合第六批 23 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是统一上界

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}.
\]

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)与[前序路线归属](work/predecessor-route-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批关闭实际核部门全部 \(b\ge1\) 的光滑整、无残余支持分支；证明有限整三次型且无双有理收缩的集合有界；控制有界低秩源的节点后继；并以整拼接控制实际闭 ADE 管的原始次数。Serre 边界和典范截面格的进一步计算缩小了可行路线，但没有产生普遍体积界或无限紧致变形类的反例。

## 第六批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| 全部 \(b\ge1\) 的光滑整、无残余非共同点支持与点对象有界；固定曲线和切向铅笔均包括在内。 | [固定切向曲线](work/source-fixed-tangent-curve.md)、[属二补充](work/source-genus-two-surface.md)。 | 保留实际理想核、指定共同点及有界参数族。新桥是 \(S+3H\) nef；奇异、非整和带残余支持仍需另外处理。 |
| 切向系统恒零分量属于统一有界的约化 \(\gamma\)-零除子支撑；两种条件下可进一步控制全重数。 | [奇异切向支持](work/source-singular-tangent.md)、[扩张代数与重数](work/source-multiple-tangent.md)、[conductor 修正](work/source-conductor-tangent.md)。 | 正则切向截面仍留下正次数低像支撑；恒零分量含残余曲线时须保留 Cartier 修正 \(D_P=C\cap P\)。一般奇异支持尚未闭合。 |
| 有限个整杯积三次型且无非平凡射影双有理收缩的 strict CY3 集合有界，任意 Picard 秩均适用。 | [三次型与收缩二择](work/finite-action-position.md)、[有限作用固定锥](work/finite-action-fixed-cone.md)。 | 无需给定 \(c_2\) 或单连通性。等变版在有界源且固定 ample 锥无 nef-big 相对边界时给统一不变极化；一般收缩目标的极化与奇点未控制。 |
| 有界且 \(\rho\le2\) 的源，其全部实际射影节点小收缩目标的最小 ample Cartier 立方及光滑射影 conifold 后继有界。 | [固定源节点指标](work/fixed-source-nodal-index.md)、[收缩格](work/nodal-contraction-lattice.md)。 | 每个光滑不可约秩二源族至多出现两个目标最小立方及两种整例外配置。未界定任意秩二 CY3 的源体积；高秩逃逸仍开放。 |
| 固定核心、有限个带固定边界标记的整限制同态及一个统一非零的归一化 Kähler 周期，推出秩一原始次数界；实际闭 ADE 填充丛给出所需有限性。 | [整 ADE 拼接](work/adapted-ade-carrier.md)、[度量综合](work/adapted-ade-period.md)。 | 保留整群的扭部分和边界标记。闭管结论移除了投影与根周期正规性要求；从任意极限提取这种拓扑仍未完成。 |
| 通用 Serre 束有实际稳定平坦边界，其奇异双对偶将 \(c_2\) 减半；该双对偶的任意点修补均不能同时保留截面并光滑为所需向量束。 | [nilpotent 边界](work/serre-minimal-boundary.md)、[截面障碍](work/serre-derived-boundary.md)、[ribbon 边界](work/serre-ribbon-boundary.md)。 | 降次数伴随正 \(c_3\) 缺陷，不是原始亚典范属数下降。新的曲线修补或支撑几何仍待构造。 |
| 指标 \(121\) 典范截面的不变 Gysin 像有指数 \(121d\)；满足整格、抽象 Hodge 和根反射条件的形式数据允许无界 \(d\)。 | [秩一光滑化格](work/rank-one-smoothing-lattice.md)、[典范填充格](work/rank-one-canonical-filling-lattice.md)、[整不变圈边界](work/rank-one-smoothing-specialization.md)。 | \(H^4\) Stanley–Reisner 特化缺陷是前序已有结果。形式格与单值表示没有实现为实际 VHS、曲面或 CY3；真实光滑扩张条件仍关键。 |

## 核部门与支持边界

本节始终保留[实际理想核输入](work/source-point-object.md)、处处平坦的原节点曲线族、指定余维二梯度共同点及 \(1\le b\le49\) 的有界参数部门。

[转置曲线](work/kernel-quotient-fiber.md)的一般成员光滑整，数值类为 \(\gamma\)，且 \(H\gamma\le K\)。[属二排除](work/kernel-genus-two-exclusion.md)和[阿贝尔曲面下降](work/kernel-abelian-descent.md)使[普通两步估计](work/kernel-curve-quotient.md)覆盖全部 \(b\ge1\)：nef 实类 \(N\) 满足 \(H^2N\le18(H\gamma)^2(N\gamma)\)，所有共同点行列式满足 \(H^2L_x\le36bK^2\)。全部共同点复形已在同一个原参数标记中有界。

对光滑整、无残余非共同点支持，令 \(e=H\gamma\le K\)，并选共同嵌入 \(Y\subset\mathbf P^N\)。[固定分量预算](work/source-fixed-tangent-divisor.md)与[参数 Hessian](work/source-fixed-tangent-hessian.md)给出

\[
B(e)=2e(e-3)_++\frac{e^2}{4}+2(N+2)e,
\qquad
H^2S\le18e^2\bigl(3e+2b+B(e)\bigr).
\]

源节点 Hessian 与参数判别式 Hessian 分别处理：后者为零使重数一固定分量垂直，非零时给法次数界。第一 jet 束的行列式使 \(K_S+3H|_S\) 全局生成，从而 \(S+3H\) nef；这补齐 \(b=1\) 的表面界。无需假设无固定曲线或在所有变形中保持支持。

一般支持中，[分量非铅笔定理](work/source-excess-fiber.md)继续处理二维切向像及全重数。若一个约化分量 \(P\) 上全部切向截面恒零，则 \(P\gamma=0\)，其约化支撑落在有限型普通曲线链构造的统一有界闭集内。此时实际法序列还给 \(D_P=C\cap P\) 为 Cartier 曲线或空，且 \(\mathcal O_P(S+D_P)\) 全局生成；没有残余分量包含于 \(P\) 时 \(D_P=\varnothing\)。在其余除子部分有界的条件下，nef 平移控制这些分量的全重数。

若全支持存在正则切向截面，正次数部分有界也足以控制全部零次数附加分量及其系数。非整支持的正确扩张预算是 \(0\le\dim\operatorname{Ext}^1(Q,T)-h^0(\mathcal O_S)\le1\)，保留全部 nilpotent 函数。整奇异支持、非空适当相交残余且 \(b_A=-\chi(\mathcal O_A)>0\) 时，交长有界，\(A^2=0\) 分支有 \(H^2S\le18K^2(2b+K+1)\)。尚缺正次数低像奇异支撑的界、负 \(A^2\) 的控制及被包含残余的 \(D_P\)／excess 修正；没有正则切向截面时不能擅用 \(HC\le K\)。

更一般的[点对象窗口](work/point-object-moduli.md)仍是充分条件；[行列式极化](work/point-determinant-polarization.md)已给有界体积的实际 big movable 线丛，其 nef 符号仍集中在非平坦曲线处。[低切向像](work/source-low-tangent-image.md)、[铅笔约束](work/source-pencil-completion.md)及[可动比较](work/source-pencil-movability.md)作为上述闭合的输入保留。完整特殊点对象界和任意 CY3 上的实际核存在性均未证明。

## 有限作用与节点收缩

有限三次型定理的关键是：无 nef-big 边界时，实际 ample 锥恰为 \(F>0\) 的一个连通分支，有限个三次型的有限个正分支各选一个整点即可。等变版用饱和不变格与实际固定 ample 锥；自由作用的 norm 立方为 \(|G|^2A^3\)。剩余情形确实给出等变双有理收缩，但没有给目标极化度、奇点类型或归纳所需有界性，也没有保证收缩为节点小收缩。

[周期核细化](work/finite-action-period-kernel.md)在源 \(\eta\) 和商 \(\eta\) 均给定上界时统一计数有限自由作用的共轭类，并给任意 Euler 特征的表示恒等式与负 Euler 时的忠实变形作用。固定源商的有限整周期、相同 \(H^3\) 作用对应相同 Kuranishi 作用是继承结果。新的 Enriques 例子在同一实际共轭类中有无界图次数，说明周期数据不控制固定标记下的位置；它不产生无限商变形类。

[低秩节点定理](work/fixed-source-nodal-index.md)先利用秩二 nef 锥至多两个支撑射线，再证明原始支撑类在节点目标上整 Cartier 下降。实际收缩及原始支撑类在源变形中持续，每个目标最小立方在一个非空开集出现，故一个不可约秩二源族至多有两个值。结合[收缩极化定理](work/conifold-polarization-index.md)，目标立方、局部指标、节点数、整例外配置及全部光滑射影后继有界。[源运输](work/conifold-source-selector.md)没有直接运输所有光滑化变形类。

高秩固定源的指标逃逸必须趋向非 big nef 边界，并伴随相邻 nef 区域变窄及完整负除子检测系统的最优 lc 阈值趋零。normal prime 若与节点例外曲线负交，则交数为 \(-1\) 且局部指标为一；控制联合饱和群还需完整秩的检测系统。[整周期计算](work/nodal-period-index.md)表明纯 \(H^3\) 和自由节点单值遗漏这一扭信息，而实际 spherical 配置的环境 Euler 配对能检测它。未得到高秩的统一阈值、宽度界或实际无限配置。

[任意局部节点指标](work/counterexample-mechanism.md)及[整手术扭群机制](work/conifold-torsion-realization.md)仍保留：局部相对射影小解消不等于紧致 CY3，实现无界联合饱和指标还需实际紧致收缩和全支撑光滑化关系。低秩有界源已被排除；高秩没有反例，也没有全面排除。

## 原始极化与 Serre 边界

秩一中令 \(H\) 为模扭原始 ample 生成元、\(d=H^3=\eta(X)\)。[通用 Serre 构造](work/serre-curve-existence.md)给稳定秩二束、唯一截面和实际 lci ribbon；[第五批属数研究](work/serre-genus-descent.md)保留

\[
1+\frac d8\le\gamma_H(X)\le1+100d.
\]

最低属数界仍等价于秩一体积问题。新的平坦扩张笔实际包含原束，并有 \(0\to F\to R_n\to\mathcal O_Z(2mH)\to0\)，其中 \(c_2(R_n)=m^2H^2\)、\(c_3(R_n)=(2m-1)m^2d>0\)。在 \(m=10\) 时第二 Chern 次数从 \(200d\) 降至 \(100d\)，但留下长度 \(1900d\) 的孤立奇性。其截面零曲线不再满足原始对偶化恒等式。

任意有限余长子层 \(P\subset R_n\) 都不能成为稳定、局部自由且带截面的束的平坦极限：保留唯一截面会在光滑重数一零支撑上制造不允许的点结构。另一个实际 ribbon resultant 边界可以在带截面族中光滑，但 \(c_2\) 不降且双对偶仍奇异。因而局部自由双对偶的条件下降尚未实现，点修补也不能完成该下降；新的曲线修补或不同支撑几何仍开放。

[固定指标扩张](work/fixed-index-extension.md)继续给出 \(\Omega^1(kH)\) 在 \(k\ge81\)、\(\Omega^2(kH)\) 在 \(k\ge121\) 的高阶上同调消失，以及一般 \(S\in|121H|\) 的唯一光滑射影扩张和无阻完整典范锥。兼容条件为二次、三次方程；未控制的是表示规模和实际光滑性。

新的截面格计算中，\(A=H|_S\)、\(\Lambda=H^2(S,\mathbf Z)/\mathrm{tors}\) 满足 \([\Lambda:\mathbf ZA\oplus A^\perp]=121d\)。实际 Lefschetz 铅笔的不变格正是 \(\mathbf ZA\)，其 Gysin 像及群上同调扩张障碍的阶均保留指数 \(121d\)。整 \(H^2\) 不变圈提升不能去掉它；已引用定理在 \(H^4\) 所需的 \(H^3(X,\mathbf Q)=0\) 不适用于 CY3。

对每个 \(d>0,c\ge0,c+2d\equiv0\pmod{12}\)，可写出符合典范截面数值的原始特征向量、奇幺模格、秩一抽象代数 Hodge 格和根反射表示，甚至匹配形式 Lefschetz 节点数；\(d=6s,c=12\) 已允许无界 \(d\)。这些不是实际 VHS、曲面、铅笔或 CY3。真实典范嵌入与处处光滑扩张仍不可省略。

第五批[Stanley–Reisner 构造](work/primitive-cone-smoothing.md)及[来源论证](work/primitive-cone-smoothing-source.md)继续说明给定表示大小不足以测量内在增长：quintic 细分给非原始 \(rH\)，原始 bicubic 类 \(mA+B\) 无界却始终有 \(\eta\le18\)。前序 \(H^4\) 特化缺陷仍按继承结果使用；未证明所有 CY3 都有保持原始极化的三球退化。

## 整拼接与度量边界

新[有限整限制数据准则](work/adapted-ade-carrier.md#finite-integral-restriction-profile)设秩一 \(X_i\) 含同一个固定核心 \(K\)，补域的 \(H^2(W_i,\mathbf Z)\to H^2(\partial K,\mathbf Z)\) 在固定目标标记中只有有限种含扭同态。若核心上一个固定整二循环的归一化 Kähler 周期有共同正下界 \(p_0\)，整 Mayer–Vietoris 将原始极化放入有限个秩一核，给出 \(d_i\le(N/p_0)^3\)。只有有理维数或未标记抽象群有限并不够。

对固定有限个实际闭非平凡 ADE 填充丛，每个边界的归一化 Kähler 周期有共同正下界时，横截根不变部消失，底的属至少为一。球面链环群恰是固定边界基本群中的扭元素子群，因而整边界限制指数有界，所需有限同态数据随之成立。这使[原闭管承载定理](work/metric-curve-locus.md)及[拓扑计算](work/metric-curve-topology.md)的结论不再需要内部投影 Lipschitz 界、底面积界、全纯投影或继承根周期正规性。

在闭管之外，[单尺度 bubble 论证](work/adapted-ade-bubble.md)保留真实完整 \(\mathbf C\times\mathrm{ALE}\) 极限、同尺度存活根以及实际投影的非恒定全局 Lipschitz 极限。精确 Ricci-flat 乘积中也有完整 ALE 中央纤维的继承根周期为零，故纤维完备性不自动给正规化。[第五批局部抵消](work/ade-period-regularity.md)与[条件周期定理](work/metric-ade-period.md)继续有效。正规化 \(A_1\) 周期零点可给 \(H^2=0\) 的实际 hypersurface Milnor cap，但一般增强填充尚未被识别为该模型。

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

1. 一般奇异支持：控制正次数低像分量、负平方及被包含残余的 Cartier／excess 修正，完成实际全点对象界。
2. ADE 增强填充：从实际几何建立有限整限制数据，保留固定边界标记与周期下界。
3. 收缩归纳：将无收缩的三次型选择推广到真实双有理收缩，明确控制目标极化、奇点及后续模型。

增强填充和收缩归纳的新续篇尚未纳入本批结论。高秩节点指标、真正的 Serre 属数下降、典范光滑扩张、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第六批 23 篇冻结笔记，包含属二光滑支持补充与前序归属记录，并通过链接保留此前成果。前五批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
