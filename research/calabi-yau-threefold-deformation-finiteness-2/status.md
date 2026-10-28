# 研究状态

更新：2026-10-28。已整合第十四批 6 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是 \(\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}\) 的统一上界。

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)、[前序路线归属](work/predecessor-route-map.md)、[接续归属](work/predecessor-continuation-map.md)及[秩二墙归属](work/predecessor-wall-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批把 canonical 延拓推进到实际光滑性检验：primitive root 的六十个上同调条件仍只是必要条件，固定 \(d=5\) 的光滑曲面族中唯一延拓实际跨越节点判别式。实际 Hodge 变化恒等式不进入 maximal-Higgs 部门。度量方向则在每个秩一精确变形类的 canonical GH 闭包中取得最小直径，并给不随复结构改变的 Chern 比值障碍；统一选择子和实际跨类逃逸序列均未得到。

## 第十四批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| \(K_S=121A\) 的 intrinsic canonical 候选若有光滑 strict CY3 延拓，则 primitive root ring \(R(S,A)\) 为 Cohen–Macaulay；只需检验 \(H^1(S,jA)=0\)、\(1\le j\le60\)，并有 \(h^0(S,jA)=j^3d/6+jc/12\)、\(1\le j\le120\)。 | [实际延拓](work/canonical-extension-realization.md)、[root 与 syzygy](work/canonical-extension-syzygy.md)。 | 这些是必要检验，未假设 root ring 一次生成，也不给 \(d\) 上界。canonical 极化代入 KLM Corollary 3.3 的数值条件是不可能不等式。 |
| 一节点 factorial quintic 的一般 \(121H\) 截面是光滑秩一曲面，满足 primitive root、全部 root 检验、\(N_2\) 和 \(\beta=1\)，但唯一非锥 canonical 延拓有节点。它处在实际光滑曲面族中，邻近唯一延拓可光滑。 | [固定次数光滑性校准](work/canonical-extension-realization.md)、[唯一奇异延拓](work/canonical-extension-syzygy.md)。 | 固定 \(d=5,c=50\)，中心及 very general 邻近曲面秩一；没有无界次数族。相同 root 数据与粗 syzygy 条件不决定光滑性，未声称完整 Betti 表相同。 |
| 实际 rank-one CY3 的 canonical section 家庭有 \(\operatorname{Sym}^2H^{2,0}\twoheadrightarrow H^{1,1}_{\rm prim}\)、\(E^{2,0}=T_{\mathbb P}\)，以及 \(N=24(p_g+1)+2h^{2,1}(X)-2\) 个 Lefschetz 节点。 | [实际 period 变化](work/canonical-extension-period.md)。 | 消去二阶局部单值后 Arakelov 比值随假想 \(d\to\infty\) 趋零。唯一延拓不推出 maximal Higgs；这些必要恒等式没有构造大次数实例或排除其存在。 |
| 每个秩一精确变形类的归一化直径下确界 \(\Delta\)，由该类的 canonical projective GH 闭包中的奇异 Ricci-flat 空间取得，并可由该类的一条 polarized 代数退化逼近。 | [类内直径](work/metric-deformation-diameter.md)、[canonical 最小值](work/metric-diameter-selection.md)。 | 不断言 smooth attainment 或奇异中心属于原精确类。极化、Hilbert 多项式与紧性常数依赖该类。非 flat 类若实际出现 \(R=c_2H/(H^3)^{1/3}\to0\) 或 \(\infty\)，则任何代表都逃逸；未构造这样的类序列。 |
| 同一 quintic 类内可有 \(d=5,c_2H=50\) 不变而归一化直径趋无穷，并有大测度区域上的 real special Lagrangian \(T^3\) fibration。 | [collapse 与 fibration](work/metric-collapse-fibration.md)。 | 秩一无非零零立方 nef 类，也无可提供它的其它光滑 CY minimal model。实际例子否定“任意代表直径有界”或“collapse 自动给低维 compact Kähler 底的 holomorphic fibration”，不否定类内最优选择。 |

## 全局生产接口

[全局重评](work/global-existence-reassessment.md)把新指数信息与极化生产分开：固定 elliptic \(E\) 的产品最小四次体积精确为 \(4\eta(X)\)，其 fibration 的 moduli b-divisor 已为零。反向 elliptic lift 的基底若双有理于 \(X\)，继承的 anti-nef rigidity 与 Filipazzi–Xu orbibundle 引理使它落在排除部门；拉回三形式又直接排除严格中间形式消失。所查近期 period、截面算法、dataset transition 和纤维化有界性均保留原 family、degree 或实际 fibration 输入，未制造普遍有界表示。

[广义伴随论证](work/global-boundary-production.md)先在光滑修改上以 \(K_W\ge0\) 迫使例外除子垂直，再以秩一 ample 方向得矛盾；任意 normal 双有理模型则用一般纤维的 general type 与 absolute nef b-part，令任意符号的例外误差在交数中消失。它不假设 crepant boundary 有效，也不处理 generically finite maps 或另一变形类。三篇给定论文仍按原权威及量词使用；[新增 2026 论文](work/global-primary-boundedness-scan.md)均为普通来源，局部接口失败没有排除所有其它生产机制。

[整个 CY3 的 cone](work/global-cone-nonsmoothing.md)给另一统一生产障碍。对任意 \(H\) 和 \(m\ge121\)，既有 \(\Omega^1,\Omega^2\) 消失使 \(T^1(k)\simeq H^1(X,T_X(kmH))=0\) 对所有 \(k\ne0\) 成立；Coughlan–Sano 的形式光滑性与实际半通用 germ 的开像使每个小变形仍来自 polarized base 的 cone。零权重可变，故不要求 \(X\) 刚性；顶点始终有 log discrepancy 零的提取，无法成为 klt Fano 四维纤维。光滑 quintic 已在 \(m\ge11\) 满足此结论。此前原始 torsion-twist 例子仍为继承成果；本批新处是统一阈值，并未制造更小极化的选择。

## 核部门与支持边界

本节始终保留[实际理想核输入](work/source-point-object.md)、处处平坦的原节点曲线族、指定余维二梯度共同点及 \(1\le b\le49\) 的有界参数部门。

[转置曲线](work/kernel-quotient-fiber.md)的一般成员光滑整，数值类为 \(\gamma\)，且 \(H\gamma\le K\)。[属二排除](work/kernel-genus-two-exclusion.md)和[阿贝尔曲面下降](work/kernel-abelian-descent.md)使[普通两步估计](work/kernel-curve-quotient.md)覆盖全部 \(b\ge1\)：nef 实类 \(N\) 满足 \(H^2N\le18(H\gamma)^2(N\gamma)\)，所有共同点行列式满足 \(H^2L_x\le36bK^2\)。全部共同点复形已在同一个原参数标记中有界。

全部 \(b\ge1\) 的光滑整、无残余非共同点支持已由[固定分量预算](work/source-fixed-tangent-divisor.md)、[参数 Hessian](work/source-fixed-tangent-hessian.md)和[固定切向曲线](work/source-fixed-tangent-curve.md)关闭：令 \(e=H\gamma\le K\)、\(Y\subset\mathbf P^N\)，则 \(B(e)=2e(e-3)_++e^2/4+2(N+2)e\)、\(H^2S\le18e^2(3e+2b+B(e))\)。源节点 Hessian 与参数判别式不同；后者零则重数一分量垂直，非零则控法次数。[属二第一 jet](work/source-genus-two-surface.md)和[正规 Jacobian 推广](work/source-normal-residual.md)给 \(S+3H\) nef，无需正规奇点有理、典范或 lc。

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

[无收缩三次型准则](work/finite-action-position.md)、[等变固定锥](work/finite-action-fixed-cone.md)与[反射墙定理](work/contraction-cubic-induction.md)保留明确 big 墙假设：点除子墙位于 Hessian 退化集，允许的 \(E^3=0\) 曲线除子墙为整反射镜面；Lorentz 域中局部有限排列和腔传递给有限立方选择，允许无限镜面。整性来自实际 \(EC=-1,-2\)，等变版保留固定锥边界，商再取 norm 立方 \(\lvert G\rvert^2A^3\)。[整 Cartier 下降](work/contraction-divisorial-lattice.md)以相邻生成倍数，使相对数值平凡 Cartier 类从光滑 crepant 源精确下降，拉回格饱和但位置未控；\(F=6xyz\) 的形式饱和平面可有无界限制判别式，尚未几何实现。没有恢复无条件 Type-III Chern 界。

新的[秩二支撑体积定理](work/contraction-wall-transport.md)允许任意除子收缩：Type III 的原始 nef-big 支撑 \(P\) 与 \(E\) 满足 \(P^2E=0\)、\(\delta=|\det(P,E)|\le2\)。若 \(\mathfrak d(F)=\operatorname{Disc}(F)/27\ne0\)，则 \(P^3\mid\delta^6\mathfrak d(F)\)，故 \(P^3\le64|\mathfrak d(F)|\)；若 \(F=a u^2v\)，则 \(P^3\le(32/27)|a\det(u,v)^3|\)。点除子墙也只有有限支撑立方。因此有限整二元三次型下，任一有除子收缩的源均有界，其他边界不限；非正规例外除子和奇异像曲线包含在 generic ruling 输入中。有限三次型本身仍未普遍获得。

[小墙 fold](work/small-flop-chart.md)精确要求 \(r(D)=D-\ell(D)e\)、\(\ell(e)=2\)、\(B(e,\ker\ell,\ker\ell)=0\)、\(e^3=4T\)，并迫使 cubic／Chern flop 权重 \(T,S\) 均为偶数。秩二中其 polar pair 同样给支撑体积界。单条全局原始普通曲线的 flop 和继承的 16-node 两模型轨道分别排除自动整 fold 和自动三次型同构。剩余秩二成员须有小墙且无除子墙；所需新输入可取原始小墙的 \(\iota_F(P)=P^3/\gcd B(P,P,\Lambda)\) 上界。高秩另有有限相容标记三次型准则，允许相邻三次型不同，但不能用有限个无标记同构类型替代。

新的[相邻判别式选择定理](work/rank-two-flop-arithmetic.md)进一步取消 fold 前提：有限源二元三次型与 \(\lvert\Delta(F-T\ell^3)\rvert\) 上界，\(\Delta=\operatorname{Disc}/27\)，使每个固定源标记中的原始 \((P,\ell,T)\) 有限，故实际源 \(\eta\le P^3\) 有界。证明分别处理相等非零、不同及双零判别式；无 Chern 成本或中间类型前提。同一笔记另证条件性整路径定理：固定实际整 crossing 类、有限 directed 一阶矩预算及有限终点三次型，给有限逐墙张量序列；它不制造 crossing 类，实薄区间不能替代该输入。

[Type III 家庭返回](work/type-iii-deformation-transport.md)在已确立的正属数正规 conic 部门给精确 cubic／Chern 补偿，实际返回家庭保持 \(\eta\)，几何实现的 Wilson 字保持一般纤维的截面体积且在固定家庭内只有有限无标记输出。\(E^3\ne0\) 时反射仍不保原三次型。条件性的非负 flop 矩排除算术属零像曲线的返回，指标二另强迫 \(E^3\in8\mathbf Z\)。持续的属零墙、未验证的非正规变形及无此家庭来源的小 flop 尚未被覆盖。

[周期核细化](work/finite-action-period-kernel.md)在源 \(\eta\) 和商 \(\eta\) 均给定上界时统一计数有限自由作用的共轭类，并给任意 Euler 特征的表示恒等式与负 Euler 时的忠实变形作用。固定源商的有限整周期、相同 \(H^3\) 作用对应相同 Kuranishi 作用是继承结果。新的 Enriques 例子在同一实际共轭类中有无界图次数，说明周期数据不控制固定标记下的位置；它不产生无限商变形类。

[秩二商逃逸](work/quotient-rank-two-small.md)从有界原覆盖、有限商数值类型及有界正 Chern 次数的实际 norm 极化出发。\(c_2\) 在闭 movable 锥上非负，且其中的 Chern-null 类均 nef；所以未达到的固定 rational null 方向实际在闭 movable 锥外。逃逸直线首次穿过小墙后，经过有限个腔，在后来光滑模型的大除子墙结束，仿射长度至多 \(K/(2S_0b_0)\le K/2\)。此界不控制首墙位置、原始分母或统一墙数。

同一逃逸的首次相邻模型满足 \(\Delta(F_i^+)\le\Delta(F)-T_i^2(P_i^3)^2/2\le\Delta(F)-\eta(X_i)^2/2\to-\infty\)。[覆盖运输](work/free-cover-small-flop.md)使小收缩目标的覆盖及 flop 后覆盖仍有限 étale；局部 germ 重复 \(\lvert G\rvert\) 次，但完整楼上 flop 差可为多个 covector 立方之和。原始格夹层只以有界因子比较楼下与楼上不变平面的支撑、polar index 和判别式，不能把后来覆盖默认为原有界族成员。

新的[可约小纤维定理](work/reducible-flop-degree.md)把[原 simple-fiber 结果](work/free-cover-small-flop.md)推广到任意小收缩。原有界族的所选相对 ample \(H\) 下，每个约化例外分量次数至多 \(d\)，则分量数至多 \(R(d)\)，全部非零 restricted-root 类次数至多 \(6dR(d)\)。相对 proper stable-map 栈经有限分层与 étale cover 分离几何纤维分量；相容相对 POT 使各分量虚次数恒定，全部分量并只有有限种虚次数。局部多覆盖公式和非负性给 \(n_\beta\le N_\beta\)，从而联合源／flop 张量及相邻商类型有限，秩二商 \(\eta\) 有界。

[独立 sheaf 论证](work/reducible-gv-sheaf.md)证明 \(\chi=1\) 的稳定性与极化无关，局部有效 cycle 至多给一个稳定结构层；其 Simpson 局部环等于完整绝对 Hilbert 孤立点环。形式 DVR 上有限相对 Hilbert 方案保留目标的无穷小移动，给 \(0<n_\beta^{\mathrm{def}}\le m_\beta=n_\beta^{\mathrm{sh}}\)，无需其平坦性或两种计数相等。[一般 Behrend 定理](work/fiberwise-behrend-bound.md)另由实际 normal cone、Nash 变换和 Chern–Mather 公式证明射影有限型族的纤维内在函数可构造，任意分量并的加权 Euler 值有限；它不需相对或对称 POT。

这些论证均保留原有界源和分量次数输入。故任意秩二自由商逃逸序列，对每种小墙选择，包括可约纤维，其最大原覆盖例外分量次数都必须趋于无穷；先对作用作实际源自同构共轭也不改变该结论。后来的 flop 源没有被自动放入原有界族，所需普遍次数界仍未得到。

[一般小收缩定理](work/contraction-small-lattice.md)将[低秩节点结论](work/fixed-source-nodal-index.md)推广到全部小 cDV 收缩。Wilson 的非消失输入保持一个非零有效例外类，故实际小墙及原始支撑立方在源变形中持续；一个不可约秩二源族至多有两个目标最小立方。由此，有界 \(\rho\le2\) 源的一次小收缩目标、同一目标上的全部光滑射影小 crepant 模型及光滑化有界。个别例外曲线和奇点类型可以变化；任意长 flop 链没有统一界。

节点部门仍有更精细的[收缩极化界](work/conifold-polarization-index.md)、[配置运输](work/conifold-source-selector.md)和[整格约束](work/nodal-contraction-lattice.md)。前者控制局部指标、节点数及整例外配置，配置运输没有直接运输所有光滑化变形类。

高秩固定源的指标逃逸必须趋向非 big nef 边界，并伴随相邻 nef 区域变窄及完整负除子检测系统的最优 lc 阈值趋零。normal prime 若与节点例外曲线负交，则交数为 \(-1\) 且局部指标为一；控制联合饱和群还需完整秩的检测系统。[整周期计算](work/nodal-period-index.md)表明纯 \(H^3\) 和自由节点单值遗漏这一扭信息，而实际 spherical 配置的环境 Euler 配对能检测它。未得到高秩的统一阈值、宽度界或实际无限配置。

[任意局部节点指标](work/counterexample-mechanism.md)及[整手术扭群机制](work/conifold-torsion-realization.md)仍保留：局部相对射影小解消不等于紧致 CY3，实现无界联合饱和指标还需实际紧致收缩和全支撑光滑化关系。低秩有界源已被排除；高秩没有反例，也没有全面排除。

## Affine cyclic 覆盖与实现

该路线仍缺带正极化的无界 finite-lens 输入；已得结果按其不同几何范围分组。

| 路线 | 保留结果与边界 |
| --- | --- |
| [五阶模型](work/affine-cover-realization.md)、[重数拓扑](work/affine-cover-topology.md)、[有限覆盖](work/finite-cover-descent.md) | 常底 Dwork/C₅ 有 \(\pi_1=C_5\)、skeleton \(L(5,2)\)；半线性版本有同一 skeleton、单连通纤维和中心重数 gcd 五。一般 dlt 约化支撑给 \(m\mid g\exp H_1(X_t,\mathbf Z)\)；\(g=1\) 时纤维 \(H_1\twoheadrightarrow C_m\)。既有十四个 type A／K 变形类保留，未构造无界 lens 阶。 |
| [重构接口](work/affine-cover-reconstruction.md)、[cyclic 指标](work/affine-cover-realization.md) | 保留 positive/simple affine 数据、相容 toric 分解与 gluing、整严格凸 multivalued 极化及标准光滑局部模型；轨道和可整下降极化，实际 étale cover 可随 proper 形式族提升。\(m\mid\iota_t(Y)\lvert\mathrm{GL}_{b_2}(\mathbf F_3)\rvert\) 阻止固定有限覆盖变形类上阶数逃逸。全局 toric 四维边界只容阶至多十二；Moraga 的 proper-pair 障碍不能自动用于相对退化。 |
| [Hopf 构造](work/affine-cyclic-construction.md)、[完整 holonomy](work/affine-solid-torus-holonomy.md) | 任意 \(m\) 的 integral-affine \(S^3\to L(m,1)\) seam 确实相容，但 null-homologous 平行周期方向排除严格极化。两 product 块在平坦 collar 与 longitudinal 导数延拓条件下，正对角 period 矩阵迫使有极化 seam 只为对角或交换，给 \(S^2\times S^1\) 或 \(S^3\)。阶 \(1,2,3,4,6\) 另限于保持两块的 product 作用；不覆盖任意 skew 作用。 |
| [Hodge-line cap](work/affine-hodge-cap.md) | 给定光滑总空间、连通 reduced SNC 纤维的完整非 isotrivial 射影家庭，精确 log ring 给相容 good-relative-minimal-model cap 当且仅当 \(C=\mathbf P^1\)、\(\deg\lambda=1\)，且至少三处奇异纤维。一般 lc-trivial 公式保留 \(\deg M_C+\sum_{q\ne p}b_q=1\)。底变换可破坏该家庭的 cap 而保留局部 skeleton；不据此排除无关 proper pairs。 |
| [Hantzsche–Wendt 实例](work/affine-global-cap.md)、[normal cap 接口](work/affine-boundary-realization.md) | 实际 Legendre 三重积自由 \(C_2^2\) 商给带整 cubical 极化的 base，\(\pi_1\) 有阶 \(4r^3\) 的有限商，profinite completion 无限。Kollár–Xu 因而排除有效 rational boundary、\(K+\Delta\sim_{\mathbf Q}0\) 的 proper normal lc 对以其为完整 crepant dlt dual complex。纤维属于有界 type A 部门；nonnormal cone 的正规化丢失粘合，光滑底 cone 的额外 vertex lc center 则使完整 dual complex 为 \(S^0\)。 |
| [Globalization 量词](work/affine-cap-globalization.md) | 完整 germ 的 moduli 像闭包维数至少二排除精确代数曲线 globalization；像曲线 genus 与 \(d h_Z=1\) 限制 degree-one cap。有效 rank \(r\ge2\)、classifying map 可延拓且有 transverse smoothing arc 的光滑 chart 中存在坏有限 jets。它们不自动成为保留全部 log 数据的代数族，也不排除固定 canonical ray、另一 smoothing 或仅同中心数据的有利选择。 |
| [Finite-lens 残余](work/affine-global-cap.md#what-remains-for-finite-fundamental-group) | Type A 例子否定普遍 normal-cap 桥，却不决定有限 lens。Brown 2025 的 \(L(7,q)\) 非实现仍是 Conjecture 4.2；cyclic Pfaffian／Stanley–Reisner smoothing 尚缺 positive/simple Gross–Siebert 模型与 essential-skeleton 识别，不能宣称七阶实现或排除。 |

## 原始极化与 Serre 边界

秩一中令 \(H\) 为模扭原始 ample 生成元、\(d=H^3=\eta(X)\)。保留路线按其实际输出与缺口分组。

| 路线 | 保留结果与缺口 |
| --- | --- |
| [Serre 曲线存在](work/serre-curve-existence.md)、[属数下降](work/serre-genus-descent.md) | 稳定秩二束、唯一截面和实际 lci ribbon 给 \(1+d/8\le\gamma_H(X)\le1+100d\)。最低属数统一界仍等价于秩一体积问题。 |
| [nilpotent 边界](work/serre-minimal-boundary.md)、[截面障碍](work/serre-derived-boundary.md)、[ribbon 边界](work/serre-ribbon-boundary.md) | 实际平坦边界的 reflexive hull 有 \(c_2=m^2H^2\)、\(c_3=(2m-1)m^2d>0\)，降低二阶次数但留下孤立奇性；有限点修补不能成为所需带截面束的平坦极限。另一可光滑 ribbon 边界不降 \(c_2\)。局部自由的真正属数下降尚缺。 |
| [固定指标扩张](work/fixed-index-extension.md) | \(\Omega^1(kH)\)、\(\Omega^2(kH)\) 分别在 \(k\ge81,121\) 消失高阶上同调；实际 CY3 的一般 \(121H\) 曲面截面有唯一光滑射影扩张及无阻三维 canonical cone。它不同于整个 CY3 的四维 cone；二、三次兼容方程未控制表示规模和实际光滑性。 |
| [延拓光滑性](work/canonical-extension-realization.md)、[root／syzygy](work/canonical-extension-syzygy.md) | 光滑延拓迫使 primitive root ring 为 CM，给六十个 \(H^1\) 检验及 \(j=1,\ldots,120\) 的 cubic Hilbert 值；必要而不充分。固定 \(d=5,c=50\) 的实际光滑曲面族中，root 数据、\(N_2\)、\(\beta=1\) 保持而唯一延拓从光滑变 nodal。KLM canonical 代入条件 \(q>\lceil q+2/B^2\rceil+1\) 不可能，未给大 \(d\) 排除。 |
| [实际 section VHS](work/canonical-extension-period.md) | \(\operatorname{Sym}^2H^{2,0}\twoheadrightarrow H^{1,1}_{\rm prim}\)、\(E^{2,0}=T_{\mathbb P}\) 与节点数 \(N=24(p_g+1)+2h^{2,1}(X)-2\) 均来自实际 CY 延拓。杀掉节点二阶单值后 top-Hodge 度为 \(2(p_g+1)\)，Arakelov 比值趋零；一维 extension space 不给 maximal Higgs。还需控制唯一延拓的实际光滑 locus。 |
| [截面格](work/rank-one-smoothing-lattice.md)、[整不变圈](work/rank-one-smoothing-specialization.md)、[典范填充格](work/rank-one-canonical-filling-lattice.md) | 实际铅笔的不变格、Gysin 像和群上同调障碍保留指数 \(121d\)；所引 \(H^4\) 提升条件不适用于 CY3。\(d=6s,c=12\) 的无界形式格／Hodge／反射数据不是实际 VHS、曲面或光滑 CY 扩张。 |
| [Stanley–Reisner 构造](work/primitive-cone-smoothing.md)、[来源](work/primitive-cone-smoothing-source.md) | quintic 细分只给非原始 \(rH\)，原始 bicubic 类 \(mA+B\) 虽无界而 \(\eta\le18\)。前序 \(H^4\) 特化缺陷仍为继承结果；未证明普遍保持原始极化的三球退化。 |

## 整拼接与度量边界

[类内最优直径](work/metric-deformation-diameter.md)取 \(\Delta(\mathcal C)=\inf_{X\in\mathcal C}\operatorname{diam}(X,d^{-1/3}H)\)，其中 \(d=H^3\)、\(c=c_2H\) 在秩一精确变形类中不变。\(\sup\Delta<\infty\) 等价于每类选择一个统一有界直径的光滑代表，允许任意小逼近误差。[canonical 最小值](work/metric-diameter-selection.md)只在该类的 GH 闭包中达到：normal projective canonical、\(K\simeq\mathcal O\) 的中心可由该类的一条 polarized 代数退化逼近，并处于有限 Weil–Petersson 距离。未断言 smooth attainment、奇异中心属于原精确类或不同 smoothing 分支相同；固定重标定与 Hilbert／embedding 常数均依赖该类。

非 flat 类的 \(R(\mathcal C)=c/d^{1/3}\) 也是类不变量。继承固定直径的 Chern-energy 界给 \(0<a(D)\le R\le b(D)<\infty\)，故若**实际**类序列有 \(R\to0\) 或 \(\infty\)，则 \(\Delta\to\infty\)，任取复结构代表也不能改善。没有构造这样的序列，亦未证明有界正 \(R\) 足以选择直径。给定 \(d\) 上界只给依赖该上界的有限类选择；“每个 \(d_i\to\infty\) 序列可再选有界直径子序”仍等价于统一 \(\sup\Delta\) 问题。

[实际 collapse 对照](work/metric-collapse-fibration.md)在同一 quintic 类保持 \(d=5,c=50\)，而归一化直径以 \(\sqrt{\lvert\log\lvert t\rvert\rvert}\) 发散；这不妨碍另一 interior 代表有有限直径。大测度区域上的 special Lagrangian \(T^3\) fibration 是实几何；秩一无非零零立方 nef 类、无到低维 compact Kähler 底的 holomorphic fibration，也无另一光滑 CY flop model 可补它。一个给定 relatively polarized 家庭的 \(L^3\) 恒定，已界定其 rank-one primitive degree；不同类分别取 degeneration 仍保留各自常数。单位直径重标定会使体积塌缩，不能套用下面的非塌缩六维极限准则。

度量结论取秩一 Ricci-flat Kähler 形式 \([\omega_i]=d_i^{-1/3}H_i\)、\(\int\omega_i^3=1\)，并额外给定直径界。新的[孤立端准则](work/metric-isolated-potential.md)假设一个紧 GH 极限的度量奇异集有限，并在每个实际穿孔端有 \(d\theta=\omega\) 且 \(r^{-1}\int_{\{r<d(p,\cdot)<2r\}}|\theta|\to0\)。截断得到紧支撑闭二形式 \(\eta\)，满足 \(\int\eta\wedge\omega^2=\int\omega^3>0\)，故有非零紧整四周期；[已有四周期量化](work/metric-selector.md#four-period-quantization)界定 \(d_i\)。局部 \(L^q\)、\(q\ge6/5\)，或 \(r^4\int_{\{r<d(p,\cdot)<2r\}}|\theta|^2\to0\) 均足够。

实际 potential \(dd^c\varphi=\omega\) 满足常数 Poisson 方程。局部 Cheng–Yau 估计给 \(|d\varphi|\le C(\operatorname{osc}\varphi/r+r)\)，所以 \(r^4\operatorname{osc}\varphi\to0\) 足够，有界 potential 的截断误差为 \(O(r^4)\)。不需解析紧化、光滑 tangent link 或 cap 家庭。[Székelyhidi 的实际局部模型](work/metric-isolated-potential-source.md)在 \(z^p+x_1^2+x_2^2+x_3^2=0\)、\(p\ge5\)，有趋零 potential 而切锥为 \(\mathbf C\times A_1\)，故给真正的奇异 link 适用部门；方程或切锥本身不能识别该度量。先前[光滑 link 准则](work/metric-global-extraction.md)及[解析边界](work/metric-unpolarized-analytic.md)继续有效。

独立的[Bedford–Taylor 通量论证](work/metric-potential-flux.md)假设实际孤立正规解析 germ 与双侧有界 psh potential；在解消上，Monge–Ampère 测度局部有限且不带例外集质量，给 \(\int_{\partial V_r}d^c\varphi\wedge\omega^2=\int_{V_r\setminus\{p\}}\omega^3\to0\)。它不需 Ricci 条件、连续延拓或 Kähler 解消。仅有上界仍可有对数残余通量，有限体积不够。两条准则均需实际整端 potential／primitive；一般 unpolarized GH 端上其存在性尚未证明。极化微观尺度上的 potential、psh barrier 或锥 potential 不补这个缺口。

[新的存在性部门](work/metric-potential-existence.md)要求每个实际孤立端平滑识别为有界 subanalytic 六维流形 germ，缺失点对应其唯一局部边界点，且度量与诱导 Euclidean 度量双侧可比。Valette 的局部 \(L^\infty\) Poincaré 引理给有界光滑 \(\theta\)、\(d\theta=\omega\)，截断误差为 \(O(r^5)\)，从而界定原始次数。常数只需对固定极限的有限个端成立。解析 germ、同胚或代数切锥均不自动给该度量比较。

若直径有界、\(d_i\to\infty\) 且极限奇异集有限，则继承四周期结果给 \([\omega^2]=0\)。任意全局 \(d\lambda=\omega^2\) 却必须满足 \(\|\lambda\|_{L^q(\cup_p A_p(r))}\ge c_qr^{-5+6/q}\)，所以不存在在所有孤立端均属 \(L^{6/5}\) 的全局原函数，\(L^2\) 环带总能量至少为 \(cr^{-4}\)。这量化了所需 Hodge 逆的障碍；普通 exactness 或 intersection-cohomology 比较不自动给受控逆。resolved conifold 与旋转 Eguchi–Hanson 的实际 Ricci-flat 对照均有非零二周期而平方类为零，但分别缺少单点度量完成或紧致孤立端条件，不能充作目标反例。

| 其余几何输入 | 保留结果与边界 |
| --- | --- |
| [实际解消 cap](work/crepant-cap-model.md)、[整边界](work/crepant-cap-boundary.md)、[固定 germ](work/crepant-germ-finiteness.md) | 孤立正规 germ 的足够小实际 proper Kähler 解消 cap 给整 \(H^2\) 边界满射；固定核心和持续非零周期使原始限制为 \(\pm h\)，从而界定 \(d_i\)，允许 germ、模型和附着变化。任意 smoothing cap 或完整 bubble 截断不自动满足前提。固定 \(\mathbf Q\)-Gorenstein germ 的射影 \(\mathbf Q\)-factorial terminal crepant 模型另有有限性，解析情形可缩小邻域；不对 germ 一致，也非主次数界所需。 |
| [有限整限制图](work/adapted-ade-carrier.md#finite-integral-restriction-profile)、[闭 ADE](work/adapted-ade-period.md)、[承载](work/metric-curve-locus.md)、[根系](work/metric-curve-topology.md)、[增强 cap](work/ade-enhancement-profile.md)、[整拼接](work/ade-enhancement-cohomology.md)、[标记](work/ade-enhancement-boundary.md)、[非零 cap](work/ade-cap-profile-extension.md)、[扩张代数](work/ade-cap-extension-algebra.md)、[Milnor 家庭](work/ade-cap-analytic-family.md) | 固定核心、有限标记整限制图和周期正下界给 \(d_i\le(N/p_0)^3\)。整 \(H^1=H^2=0\) 的增强 cap 只需每补域一条受控接缝；非零 \(H^2\) 情形保留完整外侧分面及有限局部整图。ADE 接口满射吸收自由提升歧义，剩余有限 Ext 歧义；实际 Milnor 家庭还需相容分面、接口和全局标记。 |
| [局部解析提取](work/metric-local-cap-extraction.md)、[单尺度 bubble](work/adapted-ade-bubble.md)、[局部抵消](work/ade-period-regularity.md)、[条件周期](work/metric-ade-period.md)、[四维格承载](work/metric-lattice-selection.md) | 尺度 \(r_i\le Cd_i^{-1/6}\) 给正规解析极限；实际收敛方程和横截分面才识别原域为标记 Milnor cap，有限维 compact proper flat 家庭另给原始立方界。中间尺度、实际投影／正规化周期比较及持续核心周期仍需提取；锥代数性和单个 bubble 不补这些前提。 |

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
2. 度量选择与提取：统一控制类内 \(\Delta\) 或其 canonical 中心；复结构变化不改变 \(R\)。同时从一般孤立端提取有界 primitive，处理非孤立奇异集。没有实际 \(R\)-逃逸序列，已有逐类紧性不提供统一常数。
3. 未受控收缩墙：在原有界覆盖上控制约化例外分量次数或相邻判别式；可约局部重数在给定次数下已受控。高秩仍需相容标记或新的支撑选择，薄实区间不能替代有界 Chern 成本的整 crossing 类。
4. Affine cyclic 实现：在上述 product-block／product-action 范围之外寻找完整 positive/simple finite-lens 极化数据；普遍 normal cap 桥已被 type A 例子否定，有限 lens 的实现或排除不能由该例子、Brown 猜想或未识别的 Pfaffian smoothing 代替。
5. Canonical 几何实现：控制唯一延拓的实际 smooth locus，寻找超出 root CM／Hilbert 值、\(N_2\)、\(\beta=1\) 及已算 VHS 恒等式的统一几何输入；固定 \(d=5\) 的节点校准没有排除大次数。

精确 GV／sheaf 计数相等仍未宣称，但已不阻碍给定次数下的重数控制。高秩节点指标、真正的 Serre 属数下降、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第十四批 6 篇冻结笔记，并通过分组链接保留此前成果。前十三批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830、8e9aa74、1b8fbc3、d544311、c5f7e30、b8605f4、7fad0ae、2f651a7、be2fa1a。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
