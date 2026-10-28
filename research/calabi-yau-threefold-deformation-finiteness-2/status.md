# 研究状态

更新：2026-10-28。已整合第五批完成结果；后续任务仍在推进。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是统一上界

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}.
\]

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价仍按原证据状态保留。[来源记录](source.md) 区分这些研究输入、三篇给定论文和一般外部来源。以下新推导均有书面论证，尚待独立复核。

第五批补齐了实际核部门的 \(b=1\) 共同点估计，关闭若干光滑低切向像支持分支，并明确了 ADE 周期正规性的必要归一化。它还否定了“给定原始极化的可光滑 Stanley–Reisner 表示大小统一有界”这一中间目标，并给出条件性的 Serre 属数下降。普遍的原始体积上界和无限个紧致变形类的实际反例仍未得到。

## 第五批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| 对全部 \(b\ge1\)，普通两步曲线链支配 \(Y\times Y\)；nef 实类 \(A\) 满足 \(A^3\le8(A\gamma)^3\)、\(H^2A\le18(H\gamma)^2(A\gamma)\)。所有共同点满足 \(H^2L_x\le36bK^2\)。 | [属二排除](work/kernel-genus-two-exclusion.md)、[阿贝尔曲面下降](work/kernel-abelian-descent.md)、[原两步估计](work/kernel-curve-quotient.md)。 | 保留实际理想核、处处平坦的原曲线族及一个余维二梯度基底的共同点。其余共同点无需各自满足该基底条件；未构造任意 CY3 上的核。 |
| 光滑、整、无残余曲线支持中，低切向像不可能为常值；\(A^2>0\)、\(p_g(S)=0\)、扩张维数 \(r=2\) 及 \(A^2=0\) 均有支持次数界。 | [低切向像](work/source-low-tangent-image.md)。 | 本笔记仍限于 \(b\ge2\)。未闭合分支为 \(S\) 可动、\(r=1\)、\(A^2<0\)；固定曲线已形成有界嵌入族，其法子线的负次数仍无下界。 |
| 闭可动锥中的实类满足 \(H^2D\le18(H\gamma)^2(D\gamma)\)；光滑自由切向铅笔支持满足 \(H^2S\le36bK^2\)。 | [铅笔可动性](work/source-pencil-movability.md)。 | 在原参数标记中证明，允许 \(S\) 非 nef；现有论证明确保留 \(b\ge2\)，未推断支持在所有变形中持续。 |
| 实际闭 ADE 填充丛在既定拓扑假设下不能以 \(\mathbf P^1\) 为底；若继承根周期正规，则任何属数的底均被排除。 | [ADE 周期综合](work/metric-ade-period.md)、[正规性与局部抵消](work/ade-period-regularity.md)。 | 根正规性是额外条件。实际紧致 Ricci-flat CY3 的局部光滑 \(A_1\) 纤维也可同时具有零 Kähler 根周期和零继承全纯根周期。 |
| 可光滑三球 Stanley–Reisner 表示的顶点数与次数无界，即使光滑纤维的给定极化原始。 | [原始锥光滑化](work/primitive-cone-smoothing.md)、[构造来源](work/primitive-cone-smoothing-source.md)。 | 实际紧致 bicubic 构造的 \(\rho=2\)，始终有 \(\eta\le18\)；秩一原始极化及所有 CY3 的这种退化覆盖性仍无结论。 |
| 适当的半稳定无挠层边界若有非平凡曲线商和局部自由双对偶，就给出稳定、带截面的更低属 Serre 束。 | [Serre 属数下降](work/serre-genus-descent.md)。 | 未构造所需边界。余维二核修改、保持原始对偶化恒等式的直接完全交链接及一段除子修改均有明确障碍；模空间 properness 不保证下降。 |

## 核部门与支持边界

[转置曲线](work/kernel-quotient-fiber.md)的一般成员光滑整，数值类为 \(\gamma\)，且 \(H\gamma\le K\)。属二补充用实际共同点线性系排除阿贝尔曲面商：阿贝尔曲面上的 nef 线丛若与光滑主 theta 曲线交数为二，则至多有一个全局截面，而实际梯度在限制过程中至少保留两个。由此全部共同点复形在同一个原始参数标记中有界；无需把有理商延拓成原三重空间上的态射。

[分量非铅笔定理](work/source-excess-fiber.md)继续覆盖任意有效 Cartier 除子纤维及任意残余 lci 曲线，只要求每个约化分量的切向像二维，并计入全重数。第五批的低像补充则只处理光滑整支持、空残余和 \(b\ge2\)，不能替代奇异、可约、非约化或带残余支持的论证。

在该光滑剩余分支，写切向曲线 \(A=M+F\)，其中 \(F\) 是带全重数的固定曲线。已有 \(\lambda^{\otimes2}|_F\simeq\mathcal O_F\)、\(MF=2\chi(\mathcal O_F)\) 和嵌入曲线 \(M,F\) 的有界性；可能逃逸的量集中为 \(F^2=\deg\mathcal O_F(F)\)。若能由实际法序列和节点 Hessian 得到 \(F^2\ge-B\)，便有 \(H^2S\le18K^2(2b+B)\)。原源变量的节点 Hessian 尚未被证明等同于参数法方向上的判别式 Hessian。

更一般的[点对象窗口](work/point-object-moduli.md)仍是充分条件：每个实际点对象属于某个第一倾斜心，且其参数有统一下界，即可控制全部特殊支持；无需另假设半稳定性。[行列式极化](work/point-determinant-polarization.md)已给出有界体积的实际 big movable 线丛，剩余 nef 符号集中在非平坦曲线处。完整窗口、这些符号和任意 CY3 的实际核存在性均未解决。

## 原始极化与 Serre 边界

秩一中令 \(H\) 为模扭原始 ample 生成元、\(d=H^3=\eta(X)\)。[通用 Serre 构造](work/serre-curve-existence.md)给稳定秩二束、唯一截面和实际 lci ribbon，满足 \(HC=200d\)、\(p_a(C)=100d+1\)。最低属数仍满足

\[
1+\frac d8\le\gamma_H(X)\le1+100d.
\]

因此存在性已经解决，统一最低属数界仍等价于秩一体积问题。固定 ribbon 的平坦光滑化保持算术属，不能直接下降。

新的条件下降要求半稳定极限 \(F\) 的双对偶 \(E_0\) 局部自由，且 \(Q=E_0/F\ne0\)。这时 \(E_0\) 稳定并保留截面，\(Hc_2(E_0)=Hc_2(F)-H\operatorname{ch}_2(Q)\)，属数严格减少；局部扩张型光滑化还需要实际线丛恒等式。现有 ribbon 的度不增完全交链接链无法离开同属构造；稳定束若属于整线丛生成的数值 K 类，其截面属数仍至少 \(1+d/2\)。这些排除没有证明最小束必有可下降边界。

[固定指标扩张](work/fixed-index-extension.md)继续给出任意 ample 整类的余切高扭消失：\(\Omega^1(kH)\) 在 \(k\ge81\)、\(\Omega^2(kH)\) 在 \(k\ge121\) 时高阶上同调消失。秩一的一般 \(S\in|121H|\) 有唯一光滑射影扩张和无阻完整典范锥；内在负权兼容条件为二次、三次方程。未控制的是表示规模与实际光滑性，而非方程阶数。

Stanley–Reisner 构造使这一边界更明确：quintic 的细分保留秩一但给定极化为 \(rH\)；bicubic 的 \(mA+B\) 原始且立方为 \(9m(m+1)\)，但 \((A+B)^3=18\)。中心 \(\operatorname{Pic}(Z_K)=\mathbf Z[\mathcal O(1)]\) 既不保证光滑纤维秩一，也不控制整特化的饱和性。未得到原始秩一体积无界族，亦未证明所有 CY3 都有保持原始极化的三球退化。

## 度量与周期边界

[度量选择](work/metric-selector.md)在额外直径界下控制归一化 Chern 比；[格选择](work/metric-lattice-selection.md)将原始次数界归结为有界质量、实类非零的整四维循环。[闭曲线管](work/metric-curve-locus.md)与[其拓扑](work/metric-curve-topology.md)保留受控核心、非零边界 Kähler 周期、实际闭底填充丛、投影与底面积控制。任意度量极限尚未被识别为这种模型。

在 \(b_2(X)=1\) 和上述边界周期假设下，横截根局部系统 \(\mathcal R\) 的不变部为零，因此有理闭底已不可能。实际全纯投影给出继承周期截面 \(\Theta\in H^0(C,K_C\otimes\mathcal R_{\mathbf C}^{\vee})\)。若每条根的周期处处非零，有限 étale 覆盖上的一形式迫使底为椭圆曲线并产生非零不变向量，形成矛盾。

但紧致 CY3 的实际平行体积形式也允许局部周期 \((2\pi/a)\sin(ar)\) 在光滑 \(A_1\) 纤维 \(r=\pi/a\) 上消失。对一个固定延拓单位可缩小到无零周期邻域；随单位变化没有统一缩小尺度。与真正 ALE 超 Kähler 周期三元组的比较足以恢复根正规性，其对实际极限的建立仍在研究。增强点、开放分层、普遍直径界和普遍四维循环承载定理仍在结论之外。

## 节点指标与双有理边界

[收缩极化定理](work/conifold-polarization-index.md)保留完整假设：节点小收缩 \(f:Y\to Z\) 的目标有 ample Cartier 类 \(A\)，且 \(A^3\) 有界。由此节点数、各局部指标及整例外格嵌入类型有界，同一极化延拓给每个光滑 conifold 光滑化 \(\eta(X)\le A^3\)。仅有源 \(\eta(Y)\) 的界不能控制

\[
v(f)=\min_{A\text{ 为 }Z\text{ 上整 ample 类}}A^3.
\]

[有界源化归](work/conifold-source-selector.md)把光滑不可约源族中的离散射影节点配置运输到一个共同的非常一般源，未断言所有光滑化变形类也可运输。因此有界源的指标逃逸已要求固定 CY3 上无限多收缩类型；这仍是待解问题。

[局部反例机制](work/counterexample-mechanism.md)保持标准解析节点却实现任意例外线丛次数像 \(m\mathbf Z\)，其小解消只相对于局部代数底射影。对实际紧致节点跃迁，整手术得到 \(H_2(X,\mathbf Z)=H_2(Y,\mathbf Z)/I\)；若源 \(H_2\) 无扭，光滑化扭群为 \(I^{\mathrm{sat}}/I\)。[实现边界](work/conifold-torsion-realization.md)仍缺紧致射影 CY 序列、实际收缩和全支撑光滑化关系，未获得目标命题反例。

[周期选择](work/birational-period-selection.md)在给定 \(\eta\) 界时统一控制普通周期纤维。[双有理有界表示](work/birational-upgrade.md)给有界光滑代表，而[变形腔运输](work/deformation-chamber-transport.md)仅证明：若所有几何一般纤维极小模型的 \(\eta\le V\)，则全部特殊纤维光滑极小模型也有同一上界。一般模型的统一界仍是显式未证假设。

## 保留路线

| 路线 | 保留结果与缺口 |
| --- | --- |
| [对数稳定性](work/logarithmic-stability.md)、[对称幂](work/logarithmic-exterior.md) | 实际 Atiyah 子对象排除一段所需小体积稳定区。精确的渐近 tilt 半稳定假设可移除修正 BMT 的误差；普通斜率稳定性不推出该假设，且仍要求光滑原始除子。 |
| [等变轨道](work/equivariant-orbit-selector.md)、[选择复形](work/equivariant-selector-complex.md) | 有限作用可化归固定射线附近的小极化或不变 clique。实际 Enriques 例子否定全局粗稠密及自动弱 systolicity；所需固定点定位或可拆解包络未构造。 |
| [商锥选择](work/quotient-cone-selection.md)、[Wilson 延拓](work/quotient-wilson-extension.md) | 有界覆盖的 norm 极化有界 Chern 次数；正指标 Chern 截面的界可给商有界。秩二逃逸指向有理 \(c_2=0\) 射线，但 nef 达到与 conductor 控制未证；未恢复被撤回的无条件 Type-III 界。 |
| [算术选择](work/arithmetic-selector.md)、[nef 格宽](work/nef-lattice-width.md) | 实际最小 nef 面给精确宽度／判别式下降准则。所需归一化宽度下界、整除调整判别式上界及一、二维面机制仍缺。 |
| [一般存在性输入](work/general-existence-input.md) | 光滑 \(K\)-平凡双有理类中的 anti-nef 广义伴随迫使零边界、数值零 nef 部及典范 \(K\)-平凡模型；已检查接口不能从固定体积或非典范有界性制造新整选择子。 |

[数值扭转](work/numerical-twist.md)、[整轨道选择](work/integral-boundary-selection.md)保留给定阈值的量词；[实 nef 边界](work/real-nef-boundary.md)仍需有限有效性／NQC 表示。[有限覆盖下降](work/finite-cover-descent.md)、[有限稳定子](work/equivariant-cubic-selection.md)与[商数值数据](work/quotient-numerical-data.md)保留其源假设；[jet 障碍](work/quantitative-positivity.md)和[几何扭转障碍](work/twist-selection-obstruction.md)未变。

## 当前推进

以下是已分配的探索方向，尚未完成的结论不计入本批结果。

1. 固定切向曲线：用实际节点与法序列控制光滑低像剩余分支的 \(F^2\)。
2. 奇异支持：建立带重数、奇点和残余曲线的低切向像交数机制。
3. 固定源节点指标：在一个 CY3 上控制收缩极化或整例外格，或实现真正的指标逃逸。
4. 有限作用定位：建立固定射线的小极化定位或不变 clique 选择。
5. Serre 最小边界：构造保持截面和局部自由双对偶的可下降极限，或识别其实际障碍。
6. 秩一光滑化格：控制原始秩一光滑化的整特化与极化生成性，寻求内在次数界。
7. 适配度量的 ADE 周期：从实际 Ricci-flat／ALE 几何建立归一化比较及其统一性。

一般极小模型有界性、对称幂 tilt 条件、商的 Chern-null 分支及 nef 面格估计仍是开放的替代路线。这些方向是当前研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合已完成的第五批九篇笔记，并通过链接保留此前结果。前四批提交依次为 17c1367、288410f、61957cf、80c3b8e。Lacia 按入口组织研究与整合，团队遵守 Owner 的并发与层级限制。

来源定位和局部代数检查只支持其明确用途；文档检查只覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。所有新论证尚待独立复核，普遍选择子上界与实际无限紧致变形族均未得到，整体研究目标仍未完成。
