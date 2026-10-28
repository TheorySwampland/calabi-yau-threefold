# 研究状态

更新：2026-10-28。已整合第十批 7 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是统一上界

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}.
\]

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)、[前序路线归属](work/predecessor-route-map.md)、[接续归属](work/predecessor-continuation-map.md)及[秩二墙归属](work/predecessor-wall-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批从 subanalytic 度量比较提取实际有界 primitive；以相邻判别式控制秩二小墙支撑，并由原有界覆盖上的例外曲线次数界关闭 simple-fiber 商部门。完整点代数则把剩余判别式阶数定位到带标记的混合模块。一般度量端、无次数控制的小墙、混合模块的统一阶数仍有缺口；未得到普遍体积界或无限紧致变形类的反例。

## 第十批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| 秩一归一化 Ricci-flat 序列直径有界时，若紧 GH 极限的奇异集有限，且每个实际端平滑识别为有界 subanalytic 六维流形 germ，度量与其诱导 Euclidean 度量双侧可比，则原始次数有界。 | [实际 primitive 提取](work/metric-potential-existence.md)。 | Valette 局部 \(L^\infty\) Poincaré 引理给有界 \(\theta\)、\(d\theta=\omega\)，无需预设 potential。度量比较仍是额外输入；普通 \([\omega^2]=0\) 不给受控原函数。 |
| 实际点对象的完整 DGA 有形式 exterior 模型；通用 mixed-Hom 复形恢复 incidence 理想及所选节点的相对 \(T^1\)，一般法弧上的长度恰为 symbolic 判别式阶数。 | [点代数与混合模块](work/source-point-algebra.md)、[形式性](work/source-point-formality.md)、[实际对照模型](work/source-point-local-model.md)。 | 非零三重 Yoneda 是迭代 \(m_2\)，不强迫 \(m_3\ne0\)。固定 Noetherian 基上的带标记形式族会给统一阶数，但尚未由实际等价构造；对照模型不满足本核部门的完整曲线 incidence。 |
| 有限源整二元三次型，加上相邻 flop 的归一化判别式绝对值有界，便界定原始小墙支撑立方；每个固定源标记中候选 \((P,\ell,T)\) 实际有限。 | [秩二 flop 算术](work/rank-two-flop-arithmetic.md)。 | 处理相等、不同及零判别式，使用 Mordell 方程整点有限性。不需整 fold、Chern 成本或有限中间三次型；相邻判别式上界仍需几何产生。 |
| 有界源的秩二自由商若沿未达到的 rational Chern-null 方向逃逸，首次相邻 flop 满足 \(\Delta(F^+)\le\Delta(F)-\eta(X)^2/2\to-\infty\)，随后在短仿射区间内到达某个后来模型的除子墙。 | [秩二商逃逸](work/quotient-rank-two-small.md)。 | null 方向在闭 movable 锥外。有限段长不界定首墙位置、原始分母或统一墙数；原源数值类型不自动适用于后来的 flop 模型。 |
| 有界光滑 strict CY3 覆盖的秩二自由商，若所选小收缩每个非平凡约化纤维均为一条光滑 \(\mathbf P^1\)，且其全部提升曲线在原源极化下次数有界，则商有界。 | [自由覆盖与小 flop](work/free-cover-small-flop.md)。 | 覆盖全部 simple length \(1,\ldots,6\)，由 Hilbert 重数和联合曲线类得到有限源／flop 张量对。不需所有 flop 源有界；一般可约纤维的重数控制仍缺。 |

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

正规整支持、非零切向系统中，\(S\gamma=2b_A-A^2+SC\)，写 \(A=F+M\)。[非零铅笔](work/source-nonzero-pencil.md)证明：系数一固定分量 \(R\not\subset C\) 若接触 \(A\) 的其余部分，则是光滑有理曲线，conductor 度二；支持方程的 conormal 缺陷 \(B_R\) 不超过该 conductor。实际节点平滑线为 \(\mathcal O_R(A-D_R)\)，其中 \(D_R=C\cap R\) 为有限 Cartier 除子。在残余与 \(S\) 适当相交的部门，若每个固定分量的首个非零 [symbolic 判别式](work/source-pencil-discriminant.md)阶数 \(k\le k_0\)，固定阶 symbolic 层有界给 \(AR\ge-a(k_0)HR\)，再给 \(A^2\ge-aK\)。结合 \(SC\le K+2\) 即关闭该条件部门；未得到普遍阶数界。

[光滑适当残余部门](work/source-pencil-residual.md)中，\(M\ne0\) 时，\(M^2>0\) 直接界定支持，\(M^2=0\) 给自由铅笔。其余可能逃逸仅在系数一横向有理固定曲线，满足 \(MR\in\{1,2\}\)、\(D_R\ne0\) 且参数 Hessian 为零。一般正规支持中，位于 \(C\) 外的系数一横向有理固定分量在零 Hessian 时还满足 \(1\le\deg J\le\min\{2-\deg B_R,\deg D_R+\deg B_R\}\)；这尚不界定法次数。适当残余且 \(M=0\) 时 \(b_A=0\)，该完全固定分支另行保留，不能借铅笔垂直性处理。

[整个残余在 \(S\) 上 Cartier](work/source-contained-cartier.md) 的部门得到更强闭合：令 \(D=A-C\)，新恒等式 \(C^2=2b_C-3SC\) 给 \(-K^2/12\le SC\le K^2/16\)。\(C,D\) 的 Hilbert 多项式、\(\mathcal O_C(S)\) 及实际 conormal inclusion 均有界；再由 \(\mathcal O_C(A)=\omega_C\otimes\mathcal O_C(S)\) 控制被包含固定分量。因此 \(\operatorname{Supp}F\subset\operatorname{Supp}C\) 使支持及点对象有界。精确抵消 \(S\gamma=2(b_A-b_C)-D^2\) 在 \(D^2\ge0\) 时给 \(H^2S\le18K^2(3K+2b)\)，允许 \(A^2<0\)。剩余固定分量在 \(C\) 外；有界 symbolic 阶数也可控制它们。一般混合或非 Cartier 包含不能并入此结论。[外部残余](work/source-residual-cycle.md)仍只有 \(HC_{\mathrm{out}}\le K\)；局部消失模型不界定所有被包含残余，也不是紧致核反例。

[完整点代数](work/source-point-algebra.md)利用实际 Fourier–Mukai 等价，给 \(R\operatorname{Hom}(M_x,M_x)\simeq(\bigwedge T_xX,0)\)。[Koszul 形式性证明](work/source-point-formality.md)保留 exterior 乘法、Calabi–Yau trace 与结合变形的交换子关系；可取所有 \(m_n\)、\(n\ge3\)，均为零的模型。非零三重 Yoneda trace 来自迭代二元乘法。完成的源局部环由此恢复，但普通点代数并不指定 incidence 判别式。

将 \(M_x\) 与几何点对象 \(\mathcal O_y\) 耦合后，通用 mixed-Hom 复形是完成的 \(P^\vee\)，其中 \(P=I_{\mathcal Z}\)。其 \(H^1\) 的 annihilator 正是 \(I_{\mathcal Z}\)，所选节点的相对 \(T^1\) 为 \(\widehat{\mathcal O}_Y/(\Delta)\)；一般法弧上该模块的长度就是所需 symbolic 阶数。一个共同 Noetherian 基上的带标记形式展示，由系数理想链稳定性给统一非零阶数界；尚未从等价推出这种有界展示。

[实际对照](work/source-point-local-model.md)包括固定射影 CY 上的对角理想球面 twist，以及非 proper pagoda 的结构层 flop 核：完整点代数保持不变而额外节点标记可有任意高阶。前者 incidence 为零维，后者缺少所需 proper 理想曲线 incidence；把后者结构层核换成理想还会失去 full faithfulness。它们只排除从无标记点代数恢复任意附加阶数，没有给本实际核部门的反例。

更一般的[点对象窗口](work/point-object-moduli.md)仍是充分条件；[行列式极化](work/point-determinant-polarization.md)已给有界体积的实际 big movable 线丛，其 nef 符号仍集中在非平坦曲线处。[低切向像](work/source-low-tangent-image.md)、[铅笔约束](work/source-pencil-completion.md)及[可动比较](work/source-pencil-movability.md)作为上述闭合的输入保留。完整特殊点对象界和任意 CY3 上的实际核存在性均未证明。

## 三次型与收缩边界

[无收缩三次型准则](work/finite-action-position.md)和[等变固定锥](work/finite-action-fixed-cone.md)已由[反射墙定理](work/contraction-cubic-induction.md)推广：点除子墙位于 Hessian 退化集；允许的 \(E^3=0\) 曲线除子墙是整三次型反射镜面。在 \(F>0\) 的 Lorentz Hessian 域中，局部有限镜面排列与腔传递给有限立方选择。实际收缩曲线 \(EC=-1\) 或 \(-2\) 保证反射整性；没有恢复无条件 Type-III Chern 界。

新的[秩二支撑体积定理](work/contraction-wall-transport.md)允许任意除子收缩：Type III 的原始 nef-big 支撑 \(P\) 与 \(E\) 满足 \(P^2E=0\)、\(\delta=|\det(P,E)|\le2\)。若 \(\mathfrak d(F)=\operatorname{Disc}(F)/27\ne0\)，则 \(P^3\mid\delta^6\mathfrak d(F)\)，故 \(P^3\le64|\mathfrak d(F)|\)；若 \(F=a u^2v\)，则 \(P^3\le(32/27)|a\det(u,v)^3|\)。点除子墙也只有有限支撑立方。因此有限整二元三次型下，任一有除子收缩的源均有界，其他边界不限；非正规例外除子和奇异像曲线包含在 generic ruling 输入中。有限三次型本身仍未普遍获得。

[小墙 fold](work/small-flop-chart.md)精确要求 \(r(D)=D-\ell(D)e\)、\(\ell(e)=2\)、\(B(e,\ker\ell,\ker\ell)=0\)、\(e^3=4T\)，并迫使 cubic／Chern flop 权重 \(T,S\) 均为偶数。秩二中其 polar pair 同样给支撑体积界。单条全局原始普通曲线的 flop 和继承的 16-node 两模型轨道分别排除自动整 fold 和自动三次型同构。剩余秩二成员须有小墙且无除子墙；所需新输入可取原始小墙的 \(\iota_F(P)=P^3/\gcd B(P,P,\Lambda)\) 上界。高秩另有有限相容标记三次型准则，允许相邻三次型不同，但不能用有限个无标记同构类型替代。

新的[相邻判别式选择定理](work/rank-two-flop-arithmetic.md)进一步取消 fold 前提：有限源二元三次型与 \(\lvert\Delta(F-T\ell^3)\rvert\) 上界，\(\Delta=\operatorname{Disc}/27\)，使每个固定源标记中的原始 \((P,\ell,T)\) 有限，故实际源 \(\eta\le P^3\) 有界。证明分别处理相等非零、不同及双零判别式；无 Chern 成本或中间类型前提。同一笔记另证条件性整路径定理：固定实际整 crossing 类、有限 directed 一阶矩预算及有限终点三次型，给有限逐墙张量序列；它不制造 crossing 类，实薄区间不能替代该输入。

[Type III 家庭返回](work/type-iii-deformation-transport.md)在已确立的正属数正规 conic 部门给精确 cubic／Chern 补偿，实际返回家庭保持 \(\eta\)，几何实现的 Wilson 字保持一般纤维的截面体积且在固定家庭内只有有限无标记输出。\(E^3\ne0\) 时反射仍不保原三次型。条件性的非负 flop 矩排除算术属零像曲线的返回，指标二另强迫 \(E^3\in8\mathbf Z\)。持续的属零墙、未验证的非正规变形及无此家庭来源的小 flop 尚未被覆盖。

前述零立方反射墙论证允许无限镜面，但保留全部 big 初等墙的类型假设。等变版也要求实际固定锥的相应边界条件，自由商再用 norm 立方 \(|G|^2A^3\)。[整 Cartier 下降](work/contraction-divisorial-lattice.md)通过两个相邻的大生成倍数证明：光滑 crepant 源上相对数值平凡的 Cartier 类直接下降，目标拉回格饱和。目标子格的位置及限制三次型仍需几何控制；形式例子 \(F=6xyz\) 的饱和平面可有无界限制判别式，未被实现为实际收缩。

[周期核细化](work/finite-action-period-kernel.md)在源 \(\eta\) 和商 \(\eta\) 均给定上界时统一计数有限自由作用的共轭类，并给任意 Euler 特征的表示恒等式与负 Euler 时的忠实变形作用。固定源商的有限整周期、相同 \(H^3\) 作用对应相同 Kuranishi 作用是继承结果。新的 Enriques 例子在同一实际共轭类中有无界图次数，说明周期数据不控制固定标记下的位置；它不产生无限商变形类。

[秩二商逃逸](work/quotient-rank-two-small.md)从有界原覆盖、有限商数值类型及有界正 Chern 次数的实际 norm 极化出发。\(c_2\) 在闭 movable 锥上非负，且其中的 Chern-null 类均 nef；所以未达到的固定 rational null 方向实际在闭 movable 锥外。逃逸直线首次穿过小墙后，经过有限个腔，在后来光滑模型的大除子墙结束，仿射长度至多 \(K/(2S_0b_0)\le K/2\)。此界不控制首墙位置、原始分母或统一墙数。

同一逃逸的首次相邻模型满足 \(\Delta(F_i^+)\le\Delta(F)-T_i^2(P_i^3)^2/2\le\Delta(F)-\eta(X_i)^2/2\to-\infty\)。[覆盖运输](work/free-cover-small-flop.md)使小收缩目标的覆盖及 flop 后覆盖仍有限 étale；局部 germ 重复 \(\lvert G\rvert\) 次，但完整楼上 flop 差可为多个 covector 立方之和。原始格夹层只以有界因子比较楼下与楼上不变平面的支撑、polar index 和判别式，不能把后来覆盖默认为原有界族成员。

正面结果保留原有界源族的所选相对 ample \(H\)。若所选小收缩的每个非平凡约化纤维均为单条光滑 \(\mathbf P^1\)，所有提升曲线的 \(H\)-次数有界，则 length \(1,\ldots,6\) 的典范增厚 Hilbert 重数、联合整曲线类及源／flop 张量对均有限；有限群算术与 norm 格夹层再给有限相邻商类型，因而商 \(\eta\) 有界。故逃逸序列对每种这样的墙选择，其最大提升曲线次数都必须趋于无穷，即使先对作用作实际源自同构共轭也如此。可约纤维的局部计数重数尚未统一受控；所记 GV／Simpson 延伸仅是条件路线。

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

度量结论取秩一 Ricci-flat Kähler 形式 \([\omega_i]=d_i^{-1/3}H_i\)、\(\int\omega_i^3=1\)，并额外给定直径界。新的[孤立端准则](work/metric-isolated-potential.md)假设一个紧 GH 极限的度量奇异集有限，并在每个实际穿孔端有 \(d\theta=\omega\) 且 \(r^{-1}\int_{\{r<d(p,\cdot)<2r\}}|\theta|\to0\)。截断得到紧支撑闭二形式 \(\eta\)，满足 \(\int\eta\wedge\omega^2=\int\omega^3>0\)，故有非零紧整四周期；[已有四周期量化](work/metric-selector.md#four-period-quantization)界定 \(d_i\)。局部 \(L^q\)、\(q\ge6/5\)，或 \(r^4\int_{\{r<d(p,\cdot)<2r\}}|\theta|^2\to0\) 均足够。

实际 potential \(dd^c\varphi=\omega\) 满足常数 Poisson 方程。局部 Cheng–Yau 估计给 \(|d\varphi|\le C(\operatorname{osc}\varphi/r+r)\)，所以 \(r^4\operatorname{osc}\varphi\to0\) 足够，有界 potential 的截断误差为 \(O(r^4)\)。不需解析紧化、光滑 tangent link 或 cap 家庭。[Székelyhidi 的实际局部模型](work/metric-isolated-potential-source.md)在 \(z^p+x_1^2+x_2^2+x_3^2=0\)、\(p\ge5\)，有趋零 potential 而切锥为 \(\mathbf C\times A_1\)，故给真正的奇异 link 适用部门；方程或切锥本身不能识别该度量。先前[光滑 link 准则](work/metric-global-extraction.md)及[解析边界](work/metric-unpolarized-analytic.md)继续有效。

独立的[Bedford–Taylor 通量论证](work/metric-potential-flux.md)假设实际孤立正规解析 germ 与双侧有界 psh potential；在解消上，Monge–Ampère 测度局部有限且不带例外集质量，给 \(\int_{\partial V_r}d^c\varphi\wedge\omega^2=\int_{V_r\setminus\{p\}}\omega^3\to0\)。它不需 Ricci 条件、连续延拓或 Kähler 解消。仅有上界仍可有对数残余通量，有限体积不够。两条准则均需实际整端 potential／primitive；一般 unpolarized GH 端上其存在性尚未证明。极化微观尺度上的 potential、psh barrier 或锥 potential 不补这个缺口。

[新的存在性部门](work/metric-potential-existence.md)要求每个实际孤立端平滑识别为有界 subanalytic 六维流形 germ，缺失点对应其唯一局部边界点，且度量与诱导 Euclidean 度量双侧可比。Valette 的局部 \(L^\infty\) Poincaré 引理给有界光滑 \(\theta\)、\(d\theta=\omega\)，截断误差为 \(O(r^5)\)，从而界定原始次数。常数只需对固定极限的有限个端成立。解析 germ、同胚或代数切锥均不自动给该度量比较。

若直径有界、\(d_i\to\infty\) 且极限奇异集有限，则继承四周期结果给 \([\omega^2]=0\)。任意全局 \(d\lambda=\omega^2\) 却必须满足 \(\|\lambda\|_{L^q(\cup_p A_p(r))}\ge c_qr^{-5+6/q}\)，所以不存在在所有孤立端均属 \(L^{6/5}\) 的全局原函数，\(L^2\) 环带总能量至少为 \(cr^{-4}\)。这量化了所需 Hodge 逆的障碍；普通 exactness 或 intersection-cohomology 比较不自动给受控逆。resolved conifold 与旋转 Eguchi–Hanson 的实际 Ricci-flat 对照均有非零二周期而平方类为零，但分别缺少单点度量完成或紧致孤立端条件，不能充作目标反例。

另一个独立机制只需[实际孤立解消 cap](work/crepant-cap-model.md)、固定核心及归一化 Kähler 周期下界。[整边界证明](work/crepant-cap-boundary.md)以实分解定理给边界限制的实满射；例外 SNC 曲面与 blowup 公式证明 \(H_3(W,\mathbf Z)\) 无扭，再由对偶性把它提升为整满射。若全部补域属于此类，Mayer–Vietoris 使 \(H^2(X_i,\mathbf Z)\to H^2(K,\mathbf Z)\) 满射。持续非零核心二周期迫使自由核心格秩一，原始 \(H_i\) 限制为 \(\pm h\)，从而 \(d_i\le(|\langle h,S\rangle|/p_0)^3\)。这允许 germ、模型和附着任意变化。

该机制要求原逼近域上有实际 proper Kähler 解消态射，并取孤立解析 germ 的小邻域原像。完整光滑 bubble 是仿射空间的射影 crepant 解消，不足以识别任意大截断为这种 cap；光滑仿射二次曲面的截断就给非满射例子。独立的[固定 germ 定理](work/crepant-germ-finiteness.md)给固定正规 \(\mathbf Q\)-Gorenstein germ 上射影 \(\mathbf Q\)-factorial terminal crepant 模型有限性，解析情形可缩小邻域；它不对所有 germ 一致，也不计任意非射影修改。主次数界已不依赖模型数、固定 germ 或 link 的 \(H^1\) 限制。

[有限整限制数据准则](work/adapted-ade-carrier.md#finite-integral-restriction-profile)继续覆盖另一类情形：固定核心、有限标记整限制同态与一个周期正下界给 \(d_i\le(N/p_0)^3\)。[闭 ADE 综合](work/adapted-ade-period.md)、[原承载论证](work/metric-curve-locus.md)及[根局部系统](work/metric-curve-topology.md)保留。对[整 \(H^1,H^2\) 为零的增强 cap](work/ade-enhancement-profile.md)，[整拼接](work/ade-enhancement-cohomology.md)和[边界标记](work/ade-enhancement-boundary.md)仍只需每个补域的一条受控接缝，不需统一 cap 数或 Milnor 数。

[允许 cap \(H^2\ne0\) 的拼接定理](work/ade-cap-profile-extension.md)则保留完整外侧分面图与有限局部整 \(H^1,H^2\) 图。[扩张代数](work/ade-cap-extension-algebra.md)利用 ADE 接口使 Mayer–Vietoris 左端映射 \(c\) 满射，同态提升的变化可由源自同构吸收，剩余仅有限 \(\operatorname{Ext}^1(P,\ker c)\) 歧义。固定标记孤立解析 germ 的[实际 Milnor 家庭](work/ade-cap-analytic-family.md)，加上相容分面、接口和全局边界标记，可提供这些图；非 LCI 的 \(b_2=2\) cap 因而允许。此处不能沿用较弱的单接缝假设。

[解析提取](work/metric-local-cap-extraction.md)仍有三层区别。尺度 \(r_i\le C d_i^{-1/6}\) 的带基点极限可用整重标定得到正规解析结构；中间尺度尚未由此处理。原逼近域若确有共同盒中的收敛 hypersurface 方程和横截分面，可识别为标记 Milnor cap；正则核心环带上收敛全纯坐标可给接缝同位。若整个紧序列实际属于一个有限维 proper flat 解析家庭，则有限拓扑类型界定原始立方。切锥代数性、一个解析极限或一个完整 bubble 均不自动提供这些原域与家庭数据。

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

1. 非零低维切向像：从实际 mixed-Hom 模块取得有限型带标记展示或一般法弧 \(T^1\) 长度界，处理接触残余的零 Hessian、高 symbolic 阶数及一般非 Cartier／混合残余。纯点代数形式性已确定，不能替代混合数据。
2. 实际度量提取：从一般孤立端推出有界 primitive 所需的局部几何或估计，排除平方原函数的临界集中；非孤立奇异集与普遍归一化直径界仍缺。
3. 未受控收缩墙：在原有界覆盖上控制例外曲线次数或相邻判别式，并处理可约纤维计数重数；高秩仍需相容标记或新的支撑选择。不能把薄实区间当作有界 Chern 成本的实际整 crossing 类。

一般可约纤维的 GV／Simpson 计数推广仍仅保留条件接口。高秩节点指标、真正的 Serre 属数下降、典范光滑扩张、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第十批 7 篇冻结笔记，并通过链接保留此前成果。前九批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830、8e9aa74、1b8fbc3、d544311、c5f7e30。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
