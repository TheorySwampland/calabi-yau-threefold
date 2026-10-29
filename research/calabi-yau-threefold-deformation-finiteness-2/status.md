# 研究状态

更新：2026-10-28。已整合第三十一批 2 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是 \(\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}\) 的统一上界。

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)、[前序路线归属](work/predecessor-route-map.md)、[接续归属](work/predecessor-continuation-map.md)及[秩二墙归属](work/predecessor-wall-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批用实际 smooth Picard-one Fano fourfold 排除普遍 rational \(H^3\) 消失的捷径；Tonoli 的 volume 十七 smooth-cap 数值约束仍未排除正 \(b_3\) 部门。non-lci cap 即使 \(b_3=0\) 也可有十七维 relative obstruction space，同时实际 boundary image 开放。一般 \(b_3=0\) cap 的一阶边界切映射现已满射，但高阶 lifting／普遍开放性仍未证明；主命题继续未解决。

## 第三十一批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| Frassineti 的实际 smooth \(\rho=1\)、Fano index 一 fourfold 有 volume \(72\)、\(h^{2,1}=3\)，故 \(b_3=6\)。假想 Tonoli smooth cap 则须 \(Ac_3=6\)、\(1\le q=h^{2,1}\le23\)、\(q-2s\le10\)、\(q-s\le16\)，其中 \(s=h^{3,1}\ge0\)。 | [Fano odd cohomology 与 cap 数值](work/fano-fourfold-odd-cohomology.md)。 | 来源是 2026 preprint，非所给特权输入；volume \(72\) 不是 \(17\)，Ottem–Rennemo 的 integral torsion 另属 rational \(H^3=0\) 部门。Tonoli cap 另须 \(c_2^2\ge154\)、\(\chi(T_W)\le0\)、\(h^0(A)=8,h^0(2A)=39\)，至少三个新 quadratic generators；这些必要条件未排除全部 cap。 |
| 令 \(V=H^0\mathcal H^1(\underline\Omega_W^1)\)，一般 canonical Gorenstein cap 有 exact \(0\to V\to H^2(\Omega_W^{[1]})\to\operatorname{Gr}_F^1H^3(W)\)。\(b_3=0\) 时 \(\operatorname{Ext}^2(L_W,\omega_W)=V^\vee\)，但边界一阶切映射总满射。 | [non-lci Du Bois defect](work/canonical-cap-nonlci-defect.md)。 | 实际 \(\mathbf P^1\times\) cubic-surface projective cone 有 \(V=12+5=17\)、\(b_3=0\)、canonical Cartier index 一／Fano index 二；其 crepant resolution 的 \(b_3=0\) 仍给开放 boundary image。边界 \(\rho\ge8\)，不是 Tonoli cap；obstruction space 不等于实际 obstruction，一阶满射也不推出一般 formal smoothness／open image。 |

## 全局生产接口

[共同点核生产障碍](work/global-ideal-kernel-production.md)继承 `8fd695b` 的 parameter-side nef-big 非 ample 定理，再用 \(\dim HH_0=2+2\rho\) 传至原三维簇，得 \(\rho(X)=\rho(Y)\ge2\)。quintic 是实际排除例，取消 bounded 参数、\(b\) 或 codim-two 输入不修复；直接依赖该共同点格式的通用生产不能覆盖秩一。一次 locally free spherical twist 只排除该操作及始终停留 rank-one torsion-free 的词；CI 测试不需 nodality/common point，但保留 \(\operatorname{Pic}X=\mathbf Z[H]\)。Borisov–Căldăraru 的实际 ideal-curve equivalence 允许非约化／可约 fibers，未给处处 nodal 的普遍生产。一般 no-common-point 或其它 kernel 类型仍可探索。

[全局重评](work/global-existence-reassessment.md)保留 \(\eta_4(X\times E)=4\eta(X)\) 与零 moduli b-divisor；[广义伴随论证](work/global-boundary-production.md)在其光滑／正规 birational 范围排除所述 anti-nef 生产，不涵盖 generically finite maps 或另一变形类。[新增 2026 来源](work/global-primary-boundedness-scan.md)仍为普通来源。[整个 CY3 cone](work/global-cone-nonsmoothing.md)在 \(m\ge121\) 只有 conical deformations，顶点 log discrepancy-zero 提取持续而不能变成 klt；quintic 阈值为 \(m\ge11\)。这是高倍极化结论，不能替代下面 primitive negative locus 的问题。

## 刚性实现边界

这里 rigid 指 \(h^{2,1}=0\)，不限制 Picard 数；其精确 smooth deformation 类就是一个复同构类。[阿贝尔商机制](work/rigid-abelian-realization.md)先去除纯平移核，再用有限 \(\mathrm{GL}_6(\mathbf Z)\) 群类型、\(H^1(A,T_A)^G=0\) 选出的孤立 invariant complex structure 与有限 \(H^1(G,A)\simeq H^2(G,\Lambda)\) 控制商目标；保留的固定目标 crepant 模型定理控制其实际解消。[K3×E 机制](work/rigid-k3-elliptic-realization.md)则给实际 \(\mathbf P^1\) fibration，沿用 fibered 有界性；\(\chi+\bar\chi\) rational projector 给 \(\rho(S)=20\) 和 \(\mathbf Q(i)\)／\(\mathbf Q(\sqrt{-3})\) maximal-order 限制。两者均保留 actual projective crepant morphism，不涵盖任意双有理伙伴。

[算术边界](work/rigid-arithmetic-realization.md)区分数域下降、\(\mathbf Q\) 上 weight-four modularity 与固定 rational period 的整实现：在同一 polarized rational CM 空间中，\(L_m=m^{-1}\mathbf Z+m\mathbf Z\omega\) 为 unimodular 格，其 Hodge endomorphism order 的 conductor 为 \(m^2\)。这些无限整周期尚未实现为 CY3 的 \(H^3\)，也不带同一 Galois 表示的整相容性。一般数域与 non-CM 部门、整周期选择及每个周期的几何实现数仍需控制；同一复簇的 arithmetic twists 不构成反例。

[退化边界](work/rigid-geometric-selection.md)从实际 flat polarized 代数曲线族出发，以有限底变换平凡化刚性 generic fiber，再由中心非 uniruled、余维一同构及 ample section ring 得局部 product。中心须整正规 canonical 且 \(K\sim_{\mathbf Q}0\)，总空间不另假设 \(\mathbf Q\)-Gorenstein。故真正奇异中心的光滑化不是 rigid，尽管其 crepant 解消可以 rigid。该结论不限制实 Kähler 类变化或任意 GH 极限，也未界定不同刚性极化分量的数目、\(h^{1,1}\) 或 \(\eta\)。

## 核部门与支持边界

本节始终保留[实际理想核输入](work/source-point-object.md)、处处 flat nodal 且一般 smooth 的原曲线、指定余维二梯度共同点、bounded \((Y,H)\) 与 \(1\le b\le49\)。[完整支持定理](work/source-full-support-completion.md)现统一界定全部 noncommon \(H^2S\)，不要求原 full tangent section regular；全部实际点对象随之有界。精确变形有限性另沿用前序 relative-generator 实现及其非分离 proper-open 计数，保留待复核状态，不声称全部伙伴构成一个有限型射影族。[integral 任意 residual](work/source-mixed-residual-structure.md)、[任意 \(mP\)](work/source-nonreduced-branch-jet.md)及[regular-section 准则](work/source-two-branch-support.md)作为原子部门继续保留。

[FM 消失](work/source-divided-hom.md)以 rational Gorenstein nodal 总空间、Kollár torsion-free 分解及 actual simplicity 得 \(\mathcal O_X[3]\to\Theta^{-1}(\mathcal O_Y)\to(p_*\omega_{\mathcal Z})[2]\)，故 \(H^0(M_x)=H^1(M_x)=H^0(T)=H^1(T)=0\)。[divided restriction](work/source-divided-restriction.md)保留原 endpoints 与 \(\lambda|_R=\omega_R(A+2D)\)，给 \(w=h^1(D,\lambda_D)\)；[passive 全层](work/source-divided-cohomology.md)界定它及原 \(h^0,h^1(\mathcal O_S)\)，此步骤未界定 \(h^2\)。[原 algebra](work/source-active-passive-algebra.md)中的 \(\delta=h^1(D,\mathcal O_D(-R))\) 仍是另一项；不能把 \(R\) 当作新的点支持或删掉 \(-2D\)。

[generic \(\Sigma\) 定理](work/source-generic-nonflat-bound.md)用 \(\dim\operatorname{Sing}(e)\le2\) 排除 generic passive prime，再以完整 horizontal divisor／residual 的平坦化界定有限 source 集之外的 sheaves。[bounded point atlas](work/source-bounded-point-atlas.md)经 scalar rigidification、étale 有限纤维、全部共轭坐标及 \(\operatorname{Fitt}_1\) 给 bounded curve covers；harmonic lifted path 保留两端，得[统一节点阶数](work/source-mixed-branch-degree.md) \(k\le DB_{\rm at}\) 与 mixed \(j_R\le aHR\)。bounded passive 素面的 general hyperplane curve 同时界定其阶数；leading discriminant identity 随之界定全部 passive pencils、\(\delta\)、完整 residual Euler 与 schemes。[精确交数](work/source-active-passive-intersection.md)及[完成准则](work/source-active-passive-completion.md)再控 \(-A^2,\mathfrak q_{\rm mix}\)，给统一 \(H^2S\)，无需对遗漏 source 点数作界。

[两条 \(\Sigma\) 的有效接触线](work/source-two-branch-incidence.md)及[一条 \(\Sigma\) 的精确公式](work/source-two-branch-local.md) \(\deg\mathcal A|_R=\delta_R-j_R\) 保留；后者的次数现由 atlas 界定。[elementary transform](work/source-residual-specialization.md)／[simple node](work/source-residual-specialization-node.md)的阶数一，以及[垂直 module](work/source-residual-specialization-algebra.md)的局部／quasiprojective 对照，仍不独立给 quotient degree 界，也不是紧致核反例。[partial transport](work/source-reducible-transport.md)、[full primary colon](work/source-reducible-tangent-factor.md)、[conormal](work/source-reducible-conormal.md)与[忠实函数限制](work/source-nonreduced-budget.md)保留原范围；新证明不要求所有 primary ideals 变化。[cohomology](work/source-node-kernel-cohomology.md)与[constant 三标记](work/source-three-mark-bound.md)是独立路线，后者仍未给 product marks 向 \(Y\) 的有界延拓。

| 保留工具 | 结果及现在的作用范围 |
| --- | --- |
| [转置曲线](work/kernel-quotient-fiber.md)、[属二排除](work/kernel-genus-two-exclusion.md)、[阿贝尔曲面下降](work/kernel-abelian-descent.md)、[普通两步估计](work/kernel-curve-quotient.md) | \(e=H\gamma\le K\)，nef 实类满足 \(H^2N\le18e^2(N\gamma)\)，共同点行列式满足 \(H^2L_x\le36bK^2\)。全部共同点复形有界；它们继续提供新支持定理的定量接口。 |
| [固定分量预算](work/source-fixed-tangent-divisor.md)、[参数 Hessian](work/source-fixed-tangent-hessian.md)、[固定切向曲线](work/source-fixed-tangent-curve.md)、[属二第一 jet](work/source-genus-two-surface.md)、[正规 Jacobian](work/source-normal-residual.md) | 原无残余光滑支持定理保留；源节点 Hessian 与参数判别式不同。\(S+3H\) nef 的正规推广无需 rational、canonical 或 lc 奇点。 |
| [约化零支撑](work/source-singular-tangent.md)、[全局节点判别式](work/source-passive-residual.md)、[flat limit](work/source-excess-fiber.md)、[扩张代数](work/source-multiple-tangent.md)、[conductor](work/source-conductor-tangent.md)、[passive 分离](work/source-nonreduced-passive-separation.md) | \(HP_iP_j\) 负定与 \(HS^2\ge-e\) 使 active 部分有界便控制 passive 系数；全部 active 切向像二维时 \(H^2B\le K^2\)，可处理相应混合支持。扩张维数预算继续有效。 |
| [非零铅笔](work/source-nonzero-pencil.md)、[symbolic 判别式](work/source-pencil-discriminant.md)、[残余铅笔](work/source-pencil-residual.md)、[contained Cartier](work/source-contained-cartier.md)、[外部残余](work/source-residual-cycle.md) | 系数一 conductor、固定阶 jet 与 \(S\gamma=2b_A-A^2+SC\) 是新二分的输入。whole-contained-Cartier 情形有 \(-K^2/12\le SC\le K^2/16\) 及有界 residual conormal data。[scheme duality](work/source-mixed-residual-duality.md)与[完整 residual line](work/source-mixed-residual-line.md)已补齐 integral／单素支撑的任意残余；单独 \(HC_{\rm out}\le K\) 仍不足以处理一般多素支持。 |
| [稳定标记](work/source-marked-presentation.md)、[mixed-module 支持](work/source-mixed-module-bound.md)、[残余 integrability](work/source-residual-integrability.md) | 原 genus \(2\le g\le G\)、保留节点阶数界与实际 \(\operatorname{Ext}^1\) 维二闭合继续有效。[stable-map 保留](work/source-stable-map-tail.md)、[有界展示](work/source-stable-map-presentation.md)及[完整路径](work/source-tail-hilbert-limit.md)控制 both-ordinary 分支；[原 tangent lift](work/source-nilpotent-extension-algebra.md)的旧预算未被改写，一般 ordinary integrality 未强化。 |
| [完整点代数](work/source-point-algebra.md)、[Koszul 形式性](work/source-point-formality.md)、[实际局部对照](work/source-point-local-model.md) | 点代数为 exterior、可取全部高 \(m_n=0\)，但不指定 incidence 判别式。mixed-Hom 为完成的 \(I_{\mathcal Z}^{\vee}\)，节点 \(T^1\) 法弧长度是 symbolic 阶数。对角 twist 与非 proper pagoda 只排除从无标记点代数恢复任意标记阶数，不是本实际核部门反例。 |
| [多重 conormal 比较](work/source-noncartier-multiple-algebra.md)、[active conductor](work/source-active-conductor-local.md) | 固定 embedded double curve 可有任意大局部 support defect，不能替代实际 transport。若 \(S\) 沿 \(R\) generically singular 且首个 conormal map 秩一，其核精确为 \(\mathcal O_R(-S)\)；重数二／三自动满足，\(\operatorname{ord}_R(h)>\operatorname{ord}_R(I_A)\) 另给高阶版本，允许 \(R\subset C\)。在 reduced fixed cycle 前提下另有 transverse normalization correction \(\le K+b\)，未界定全部 conductor。 |
| [无共同点 partner](work/no-common-point-kernel-bound.md)、[Picard-one incidence](work/no-common-point-incidence-bound.md)、[Hodge pair](work/no-common-point-hodge-bound.md)、[次数选择](work/ideal-kernel-degree-selection.md)、[ideal 运输](work/ideal-kernel-degree-normalization.md)、[genus-two quotient](work/ideal-kernel-genus-two-quotient.md) | 给定 bounded \((Y,H)\)、\(d\le K\)、generic smooth integral transpose，rank one 的 purity／simplicity 给 \(h^0(I_A(S))=1\) 及 \(H^2S\le mH^3\)；two-step dominant 部门也完成全部 sheaves，transposed genus \(\ge3\) 自动适用，原 positive-degree stable maps 可含 genus \(0,1\)。新 full-ideal transport 给逐 source 类 \(K_\alpha\) 及 very-general-target 选择归结，未给跨类界。剩余 genus two 现有原 \(Y\to\mathbf P^1\)、\(H^2F\le d^2/2\) 与 bounded vertical null primes；whole-fiber part \(\deg B\le HA\)，完整 vertical regular \(S\) 在统一 nef shift 下有界。原 \(X\) map、horizontal／nonregular passive 支持及统一次数仍开放。 |

[点对象窗口](work/point-object-moduli.md)、[行列式极化](work/point-determinant-polarization.md)、[低切向像](work/source-low-tangent-image.md)、[铅笔约束](work/source-pencil-completion.md)及[可动比较](work/source-pencil-movability.md)继续保留。[非正规 integral 完成](work/source-active-normalization.md)、[Cartier movement](work/source-conductor-movement.md)及其 cross-note 依赖继续有效。[源传输](work/source-noncartier-multiple-hessian.md)与[正规完成](work/source-noncartier-multiple.md)的原范围保留。共同点部门已完成且仍排除秩一；无共同点结果保留 bounded-degree／rank-or-chain 输入。逐类 \(K_\alpha\) 不给跨类 selector，genus-two 的原 \(Y\) fibration 不把原 \(X\) 变成 fibered model；全部 horizontal／nonregular 支持、更广生产及较坏 original fibers 仍需输入。

## 三次型与收缩边界

[新实际核心定理](work/quotient-actual-core-geometry.md)关闭有界源的全部 \(\rho(X)\le3\) 自由商，源秩不限；[旧秩二定理](work/quotient-exceptional-degree.md)保留其原依赖。[Lorentz 家庭定理](work/quotient-hyperbolic-action.md)另有源 \(\rho\le6\) 的表示论路径及继承几何 selector 下的 \(\rho\le7\) 任意商结果。新 rank-three 商结论的 \(w=1\) 分支也保留 selector 待复核状态，代数有界性与实际 \(G\)-linearized ample 界另用 \(\eta\)/MST；普遍有界源仍未生产。

[有理零面](work/quotient-null-face.md)与[零熵选择](work/quotient-null-dynamics.md)继续关闭相应全局部门。[实际共轭桥](work/quotient-irrational-action.md)在有限 \(H^3\)-action strata 上铺展 generic 代表及 good-open conjugator，以实际 closed quotient 和 smooth family 连接特殊商。新判据用 \(\rho(X)=\dim V^G\) 在 action local system 上不变来排除 non-elementary generic branch；不以个别 special 源满足的条件替代 common generic 假设。原[变形桥](work/quotient-degree-deformation.md)的 Wilson/Weyl 标记警告保留。

在完整 Chern-null 面无非零 rational 点的 non-elementary 残余中，从既有[绝对不可约 Lorentz 核](work/quotient-lorentz-representation.md)出发，[Hodge–Clifford 论证](work/quotient-core-cubic.md)在 \(F|_E\ne0\) 时只留四／八维核心；[covariance](work/quotient-clifford-covariance.md)分别要求 \(\mathfrak{so}(1,3)\oplus\mathfrak{su}(2)\) 或具有完整 \(S_3\) Galois triality 的 \(D_4\) 因子。actual character-kernel 下 \(E\) rationally irreducible、complexification multiplicity-free，\(\mathbb F=\operatorname{End}_{\Gamma_0}E\) 为度 \(m\) 的数域，故 \(\dim E^G=m\dim L^G\)。结合 \(w=\dim(W_\gamma+\mathbf Qc_2)\) 得 invariant Picard rank 至少四；\(w=1\) 时的 \(m\ge3\) 用[既有 cubic-core selector](work/quotient-hyperbolic-core.md)。

[实际 pseff 退化](work/quotient-core-pseudoeffective.md)使有限作用 fixed envelope 的 pseff 截面只张成 proper subspace。零 cubic 时 \(\mathbb F\) totally real，\(q_H=\operatorname{Tr}h\) 只在 distinguished embedding 为 Lorentz；实际 ample pushforward \(B\) 的 \(a_B\) totally positive、trace 比无界，有限 \(G\) 的 detectors 成比例，测试可等变下降；trace-normalized Hessian 极限负半定并杀掉 fixed nef core。[新 trace 边界](work/quotient-trace-boundary.md)另按原源 degree 归一化，得非零 nonbig movable \(P\)、\(\gamma P=0\)，不保证 trace 非零。[固定曲线不等式](work/quotient-movable-null-limit.md)给 \(\alpha P^2=0\)、\(\alpha P=t_P\alpha^2\) 及 \(PC<0\Rightarrow EC=0\)；每次可用负 flop 保留核心 cubic pencil、\(c_2|_E\) 与 nef \(\alpha\)。trace 逃逸存在仍保留 fixed-support selector 状态，未构造新的 CY 源。

[实际 trace 二分](work/quotient-trace-radical.md)把 trace-normalized 有界 degree 子序传为 actual \(\Gamma_0\)-固定负 Hodge 平方类；该类保留 transverse field data，却不是 movable selector。无此类时 degree 逃逸，degree-normalized 极限落入完整 \(a_P=0\) radical；若 \(c_2\in W_\gamma\)，极限在原模型 nef，但可仍 irrational。trace-positive 极限及对应固定类均无有限 numerical effective \(\mathbf R\)-代表；数域嵌入单射不能移用到 \(\mathbb F\otimes\mathbf R\)。[周期点定理](work/quotient-core-geometric-rigidity.md)给正 entropy 点周期 \(\le N=\max\{h^{1,1},h^{2,1}\}\)；无限 normalizer 部门有长度 \(\le|G|N\) 的 \(G\)-不变 reduced 零圈，并由一个 infinite-order centralizer 元素保持。它不保证全 normalizer 保持、不界定作用图或覆盖有限 normalizer；四／八维核心的实秩一图像与实际 commuting-entropy 秩限制未触发所查 torus 刚性定理。

[离散立方预算](work/quotient-movable-null-limit.md#rational-attainment-from-the-cubic-budget)先证每个 nonbig closed-movable 实类 \(P^3\le0\)，再以负 flop 的正增量证明零立方即原模型 nef。rational \(mP\) 的增量至少 \(m^{-3}\)，故有限到达；本 irrational-\(\gamma\) 分支在到达模型上有 \((P')^2=0\)、\(\nu(P')=1\)，才使用给定 numerical semiampleness。固定源 rational \(P\) 的 norm 满足 \(c_2(X)D_X=c_2(Y)P=b\)，商至 fibered flop 模型的步数 \(\le\lfloor mb/2\rfloor\)、cube cost \(\le(b/2)^3\)；尚无所需 rational \(P\)、实程序终止、曲线 ample degree 或原商极化界。[旧离散作用](work/quotient-irrational-cone.md)、[有限 normal subgroup](work/quotient-irrational-representation.md)、[面几何](work/quotient-null-face-geometry.md)及[tensor-orbit 对照](work/quotient-degree-fixed-point.md)继续保留；一般实际共轭仍开放，没有 Aut arithmetic 或有限指标结论。

[秩三实际支撑](work/rank-three-divisorial-selector.md)在有限整 cubic 类型及 \(\Delta_F\ne0\) 下给有限 marked 除子平面。Type III 的 \(\mathbf ZE\oplus\Lambda_W\) 指标至多二，使 [Cascini–Tasin reduced triples](work/ternary-divisorial-lattice.md)适用于实际非正规除子与奇异像；固定 Chern 数据后例外交数与像 genus 也有限。三个独立 rational linear factors 的 split cubic 另有有限性，但形式 cuspidal 数据可有无限支撑平面；后者没有 compact CY 实现。

[有限面几何](work/ternary-divisorial-geometry.md)在两 divisorial 面的 big 交射线，或一个面两侧皆零立方时选择整 nef-big 类；没有 small contraction 时这些部门已穷尽。固定 \(c\) 且该面含非零 Chern-null nef 类、\(c|_W\ne0\) 也给有界部门。剩余每个除子面都有 big 边，且全部额外相邻 elementary 面为 small；有限支撑平面与精确 Cartier 下降不控制此边在平面内的位置。一般 singular-cubic 算术与混合边选择仍缺，已有有界源自由商证明不依赖这条秩三 divisorial 选择。

| 保留工具 | 结果及现在的作用范围 |
| --- | --- |
| [无收缩 cubic](work/finite-action-position.md)、[固定锥](work/finite-action-fixed-cone.md)、[反射墙](work/contraction-cubic-induction.md)、[Cartier 格](work/contraction-divisorial-lattice.md) | 在明确 big 墙假设下，点墙在 Hessian 退化集、允许的 \(E^3=0\) 曲线墙为整反射镜面；局部有限排列与腔传递给选择，允许无限墙。相对数值平凡 Cartier 类从光滑 crepant 源精确下降，拉回格饱和但位置未控；形式 \(6xyz\) 子平面例子未几何实现。未恢复无条件 Type-III Chern 界。 |
| [秩二支撑](work/contraction-wall-transport.md)、[小 fold](work/small-flop-chart.md)、[相邻判别式](work/rank-two-flop-arithmetic.md) | 有限源 binary cubic 类型界定任意除子支撑，包括非正规 Type III 与零判别式；有界 polar index、整 fold 或有界相邻判别式分别给小墙选择。整 fold 的偶数条件非自动；有限 marked-chart、实际整 crossing 类／Chern 成本／终点类型的路径定理均保留各自输入。普遍 finite cubic 类型仍未得到。 |
| [Type III 返回](work/type-iii-deformation-transport.md)、[周期核](work/finite-action-period-kernel.md) | 已确立的正属数 normal-conic 家庭返回保持 \(\eta\) 与实际 section volume，非零 \(E^3\) 不保原 cubic；未覆盖所有非正规墙或小 flop。给定源／商 \(\eta\) 界的作用计数保留；固定 \(H^3\) 数据不控制固定标记位置，Enriques 高图次数不产生无限商类。 |
| [旧商逃逸](work/quotient-rank-two-small.md)、[覆盖与 flop](work/free-cover-small-flop.md) | 短 movable corridor、首次相邻负判别式逃逸及 étale 覆盖运输仍是条件结论；它们的假想有界源秩二商逃逸部门现被新定理排除。覆盖后完整 cubic 变化可为多个 covector 立方，后来覆盖不自动在原有界族中；未得到任意小墙次数界。 |
| [可约次数准则](work/reducible-flop-degree.md)、[Hilbert 比较](work/reducible-gv-sheaf.md)、[纤维 Behrend](work/fiberwise-behrend-bound.md) | 给定原有界源的所有约化例外分量次数界，restricted roots 与相对 stable-map 分量虚次数界给有限联合源／flop 张量。独立不等式 \(0<n^{\rm def}_\beta\le m_\beta=n^{\rm sh}_\beta\) 不假设计数相等；一般射影有限型族的 intrinsic fiberwise Behrend 值有界。该次数准则仍有用，但不再是秩二自由商闭合的前提。 |
| [一般小收缩](work/contraction-small-lattice.md)、[低秩节点](work/fixed-source-nodal-index.md)、[收缩极化](work/conifold-polarization-index.md)、[配置运输](work/conifold-source-selector.md)、[节点格](work/nodal-contraction-lattice.md) | 有界 \(\rho\le2\) 源的一次小收缩目标、其光滑射影小 crepant 模型和光滑化有界；节点部门还控局部指标、节点数和整例外配置。配置运输不直接运输全部光滑化类，任意长 flop 链仍无统一界。 |
| [整周期](work/nodal-period-index.md)、[局部指标机制](work/counterexample-mechanism.md)、[手术扭群](work/conifold-torsion-realization.md) | 高秩指标逃逸须趋向非 big 边界，并使相邻宽度及完整负检测阈值退化。纯自由 \(H^3\) 单值遗漏饱和扭信息，实际 Euler 配对可检测。局部相对射影例子不是紧致 CY 反例；高秩阈值界、全支撑光滑化实现和统一任意 flop 控制仍缺。 |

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
| [negative extension](work/primitive-cone-graded-extension.md)、[实际非延拓](work/primitive-cone-nonextension.md)、[finite-free/Fano](work/primitive-cone-fano-extension.md)、[smooth 生产](work/primitive-canonical-production.md)、[singular 生产](work/canonical-cap-local-deformation.md)、[指标／topology](work/canonical-cap-index-topology.md)、[non-lci defect](work/canonical-cap-nonlci-defect.md) | negative smooth／klt fiber 对应保留 \(H\) 的 smooth／canonical Gorenstein cap；任意所述 klt ample Cartier \(K_X=0\) cap 自动 strict 且 exact \(-K_W=X\)。\(d=44\) 无 smooth cap 却有 canonical cap，mixed-weight smoothing 未定；\(d=10\)、Brauer-\(2\) 例有 smooth cap。smooth 局部像余维 \(h^{2,1}(W)\)、纤维维数 \(h^{3,1}(W)\)，本例开放生产且选择维数九。singular \(H^2(\Omega_W^{[1]})=0\) 或 isolated-lci \(\operatorname{Gr}_F^1H^3=0\) 给任意 pair 的 formal smoothness；给定 crepant smooth projective \(Y\)、\(b_3(Y)=0\) 只另构造实际 cap family。lci boundary 单连通；non-lci Fermat \(\mathbf P^4/C_5\) cap 的 \(b_3=0,\pi_1(X)=C_5\) 是实际范围对照。每类一个兼容 cap 的普遍生产仍缺。 一般 non-lci \(b_3(W)=0\) 已得一阶满射；实际十七维 relative obstruction space 的 cap 仍有开放像，故不能以空间非零代替实际 obstruction。 |
| [Tonoli 全负权刚性](work/primitive-tonoli-canonical-test.md)、[full-ring 证明](work/primitive-tonoli-canonical-test.md#passage-to-the-full-cone)、[nonextension](work/primitive-tonoli-canonical-test.md#negative-rigidity-and-canonical-nonextension)、[证书](work/primitive-tonoli-certificate/)、[精确类 cap](work/primitive-cap-deformation-class.md)、[任意 deformation](work/primitive-nonnegative-deformation.md)、[odd \(H^3\)／cap 数值](work/fano-fourfold-odd-cohomology.md) | 实际 \(k=9\) smooth strict CY3 有 \(d=17,c_2H=50,(h^{1,1},h^{2,1})=(1,23)\)，\(H\) 原始模挠；\(h^{1,1}\) 为新推导，finite-field witness 未宣称 smooth。full ring 处理 \(h^0(2H)=31>28\)，排除本 fiber 的全部 normal \(rH\) cap；weighted extraction 另排除指定 full cone 的任意 mixed-weight klt deformation／smoothing，normal fibers 保持 nonrational。新 topology 运输把 klt-lci、\(b_3(W)=0\) cap 排除扩至整 exact unpolarized 类；仍可能的 smooth cap 须 Fano index 一、volume 十七及 \(1\le h^{2,1}\le23\)，其它 marked 开放生产排除也保留。\(\pi_1\)、Picard torsion 未独立确定，正 \(b_3\) lci、其它 non-lci 特殊／torsion 分支及 unrelated filling 未排除。 假想 smooth cap 令 \(q=h^{2,1}(W),s=h^{3,1}(W)\)，另须 \(Ac_3=6\)、\(q-2s\le10\)、\(q-s\le16\)、\(c_2^2=186+2s-2q\ge154\)、\(\chi(T_W)\le0\)，且 \(h^0(A)=8,h^0(2A)=39\) 迫使至少三条新 quadratic generators；这些必要条件仍相容，实际 positive-\(b_3\) Picard-one Fano 例的 volume 为 \(72\)。 |
| [原始 link](work/primitive-link-realization.md)、[奇点子类](work/primitive-link-singularity.md)、[contact/cap](work/primitive-link-contact.md) | 单连通、\(\operatorname{Pic}=\mathbf Z[H]\) 时，\(T=\operatorname{Tor}H_2\) 给 \(\pi_2L=T\)、\(\lvert\operatorname{Tor}H^4L\rvert=d\lvert T\rvert^2\)。lci／MJ-lc 原始 cone 有 \(d\le47\)；实际 \(d=42\) Grassmannian cone 非 lci，其 link 为 2-connected 且有 Stein filling。相同 cooriented contact link 排除 klt/canonical 替代，不排除 smoothing；一般 Weinstein cap 仅为 symplectic，代数 Fano cap 仍需生产。 |
| [原始呈示](work/primitive-ring-realization.md)、[分次与 root](work/primitive-ring-algebra.md) | 原 \(H\)-分次的生成／关系次数 \(\le16/32\)，\(d\ge2\) 时 \(\le12/24\)；四个权 \(m\) 参数的自由秩 \(m^4d\)，Artin socle \(4m\)。\(d\ge2\) 时 \(d/6\le\mu\le81d+3\)、\(c_2H\le36d+12\)。\(M_1^{[121]}\simeq B(1)\) 保留 primitive root；Artin smoothing 不给 cone smoothing，也不控制生成元数量。 |
| [Gorenstein unprojection](work/primitive-ring-realization.md)、[射影表示](work/primitive-ring-projective.md) | smooth Picard-one 截面环的 height-one graded Gorenstein 商理想为主，正次数 unprojection 不能留在该范围。令 \(M=121H,v=M^3,C=c_2M,e=h^0(M)-4,h=h^{2,1}\)，则 \(3e+2\le v\le6e+24\)、\(2\delta=v^2-35v+7C+2-2h\)、\(3C-10v+1\le h\le10v+C+1\)。小 projective target 留下缺陷或失去 linear normality，conductor／adjunction 类不提供更小整选择子。 |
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
| [商锥选择](work/quotient-cone-selection.md)、[Wilson 延拓](work/quotient-wilson-extension.md) | norm／Chern 切片条件准则保留；有界源的商秩至多三现已闭合，新的 selector 依赖见上，无需普遍例外次数界。表示论已关闭源秩至多六的全部自由商，继承几何 selector 再扩至七；更高源秩的实际 torsion 共轭与 rational-null 选择、普遍源生产及 conductor-sensitive Type-III 输入仍未统一解决。 |
| [算术选择](work/arithmetic-selector.md)、[nef 格宽](work/nef-lattice-width.md) | 实际最小 nef 面有宽度／判别式下降准则；所需宽度下界、调整判别式上界及一、二维面机制仍缺。 |
| [一般存在性输入](work/general-existence-input.md) | anti-nef 广义伴随的刚性结果保留；固定体积或非典范有界性没有通过已检查接口制造新整选择子。 |

[数值扭转](work/numerical-twist.md)、[整轨道选择](work/integral-boundary-selection.md)保留给定阈值量词；[实 nef 边界](work/real-nef-boundary.md)仍需有限有效性／NQC 表示。[有限覆盖下降](work/finite-cover-descent.md)、[有限稳定子](work/equivariant-cubic-selection.md)与[商数值数据](work/quotient-numerical-data.md)保留源假设；[jet 障碍](work/quantitative-positivity.md)和[几何扭转障碍](work/twist-selection-obstruction.md)未变。

## 当前推进

1. 核生产与 degree selector：在 finitely many very general targets 上，选择每个 occurring source 变形类的一个 eligible bounded-degree 代表；现有 \(K_\alpha\) 仅逐类，local transport 保持次数且 fixed-factor kernel rigid，未提供下降。genus-two 原 \(Y\) pencil 已建立，继续处理原 \(X\) rational map、horizontal 支持及无 regular full section 的 passive 情形；不能把 vertical 条件完成写成全 genus-two 定理。
2. 度量选择与提取：统一控制类内 \(\Delta\) 或其 canonical 中心；复结构变化不改变 \(R\)。同时从一般孤立端提取有界 primitive，处理非孤立奇异集。没有实际 \(R\)-逃逸序列，已有逐类紧性不提供统一常数。
3. 未受控商与收缩：有界源商秩至多三已闭合，源秩六／七两条路径仍分开保留。推进 movable null 面的 rational 选择、固定负类／radical 极限及保持核心的 real flop tail；有理端点与有限 cost 尚不能界定原商。四／八维 Clifford 几何、有限标记到作用图的界、秩三 mixed big 边及 singular-cubic 算术仍需输入。
4. Affine cyclic 实现：在上述 product-block／product-action 范围之外寻找完整 positive/simple finite-lens 极化数据；普遍 normal cap 桥已被 type A 例子否定，有限 lens 的实现或排除不能由该例子、Brown 猜想或未识别的 Pfaffian smoothing 代替。
5. 原始 cone 与 canonical 实现：Tonoli cone 的任意 klt deformation／smoothing 及整 exact 类的 klt-lci \(b_3=0\) cap 排除保持。正 \(b_3\) smooth Picard-one Fano 已有 volume \(72\) 实例，volume \(17\) 的新数值／quadratic-generation 条件未完成排除。一般 non-lci \(b_3=0\) 只有一阶满射，高阶 lifting／开放性与 topology／torsion 仍需分别处理；实际十七维 obstruction space 的开放例禁止以其非零判失败。度数四十四的 mixed-weight 问题仍开放。

一般刚性部门仍需超出已闭合商实现的机制；固定 rational Hodge 数据与 canonical 退化均未给统一选择子。精确 GV／sheaf 计数相等仍未宣称，但已不阻碍给定次数下的重数控制。高秩节点指标、真正的 Serre 属数下降、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第三十一批 2 篇冻结笔记，并通过分组链接保留此前成果。前三十批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830、8e9aa74、1b8fbc3、d544311、c5f7e30、b8605f4、7fad0ae、2f651a7、be2fa1a、bc34ea1、96c17ba、f8e6231、9178960、1ef4063、ef06c73、8b5604d、41e0cd2、3444641、c218fa9、034ff28、14b8c33、6549148、713f3c2、0eaec8b、9980537、04b9c73。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
