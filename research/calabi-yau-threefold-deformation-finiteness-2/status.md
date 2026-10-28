# 研究状态

更新：2026-10-28。已整合第二十一批 10 篇冻结笔记；后续探索继续。

## 判定

**未解决。** 尚未证明或否定题面的[精确变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。中心缺口仍是 \(\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}\) 的统一上界。

固定版本前序研究给出的 \(\eta\) 变形不变性及其与有界性、精确变形有限性的等价，仍按原证据状态保留。[来源记录](source.md)、[前序路线归属](work/predecessor-route-map.md)、[接续归属](work/predecessor-continuation-map.md)及[秩二墙归属](work/predecessor-wall-map.md)区分给定论文、继承结果及本批推导。全部新论证尚待独立复核。

本批将实际核的完整整支持推进至任意 residual lci scheme，并关闭约化支撑仅一个素因子的 \(S=mP\) 部门，保留全部重数和非正规性。regular tangent section 控制完整 nilpotent function algebra 与任意残余修正；即使原系统无 regular section，最大 passive vanishing 除子仍有界，并得到统一 nef shift。一般多素因子支持还留 omitted component 的自法次数、crossing 及 divided-system 修正；普遍实际核与主命题继续未解决。

## 第二十一批结果

| 结果 | 论证 | 适用范围与缺口 |
| --- | --- | --- |
| full integral 支持的任意 residual lci scheme 均已闭合，包括 contained、mixed、non-Cartier 及 transverse nilpotent 情形。完整交方案 \(Z=C\cap S\) 给 \(SC=A[Z_1]+2\chi(\mathcal O_{Z_1})+\ell_0\)。 | [混合残余完成](work/source-mixed-residual-structure.md)、[scheme duality](work/source-mixed-residual-duality.md)、[完整 residual line](work/source-mixed-residual-line.md)。 | \(Z_1\) 保留 pure 一维 scheme，\(\ell_0\) 保留零维 torsion；不把 \(SC\) 当作交长度。dualizing comparison 控制 \(R\subset C\) 的固定分量，外部分量继续用实际 transport／ordinary branch。 |
| whole-support regular tangent section 给代数注入 \(H^0(\mathcal O_S)\hookrightarrow H^0(\mathcal O_A)\)，保留全部 nilpotent。任意残余满足 \(SC\le2(B_0+B_1+1)\)，proper 时更强为 \(B_0+B_1+1\)。 | [非约化预算](work/source-nonreduced-budget.md)、[实际 tangent lift](work/source-nilpotent-extension-algebra.md)。 | \(B_1\) 界定 \(h^0(\mathcal O_A)\)，\(B_0\) 界定 \(h^0(\mathcal O_A(A))\)。全局 sharp estimate 使用实际 Kodaira–Spencer lift；不能由函数代数维数界推断每个局部支撑重数有界。 |
| 无原 regular section 时，最大共同 divisorial vanishing \(D\le S\) 的完整系数有界，\(R=S-D\) 上 divided curve \(A_R\) 有界，\(HC\le K\)，且所有实际 full 支持有统一 \(S+qH\) nef。 | [passive 分离](work/source-nonreduced-passive-separation.md)。 | 精确保留 \(\gamma=[A_R]+[C]-D^2\) 与 \(\omega_{A_R}=\lambda\vert_{A_R}(-2D)\)。\(-D^2\) 不是所称有效 cycle，\(\lambda(-2D)\) 不自动 nef；\(D\) 也不是全部原 passive 系数，\(R\) 不被当作新实际点支持。 |
| full support \(S=mP\)、\(P\) integral reduced 时，任意 \(m\)、非正规性及 residual scheme 的支持与点对象均有界。 | [多重支撑 branch jet](work/source-nonreduced-branch-jet.md)。 | 源弧可只保留 \(rP\)，并使原 fixed prime 进入 generic residual；新 \(HC_\eta\le K\) 控制 residual jet order。该阶数不是原 node smoothing order；regular 部门有 \(m\le K\)，全 passive 部门另用既有定理。 |
| reduced reducible 支持、regular section、所选点 proper residual 时，若 \(\Sigma\)-arc 保留 \(R\not\subset D=S-B\)，则 \(BR\le0\)、\(0\le DR\le c\)、\(AR\ge-c\)。 | [部分除子传输](work/source-reducible-transport.md)、[full primary subcurve](work/source-reducible-tangent-factor.md)、[conormal 比较](work/source-reducible-conormal.md)。 | colon \(I_{A_B}=I_A:G^K\) 只保留完整 primary components，不界定任意 nonreduced subcurve。所有 fixed primes 满足 ordinary、retained-branch 或 intrinsic-kernel 条件时闭合；omitted-component self-normal degree 与未受控 crossing 仍缺。 |

## 全局生产接口

[全局重评](work/global-existence-reassessment.md)把新指数信息与极化生产分开：固定 elliptic \(E\) 的产品最小四次体积精确为 \(4\eta(X)\)，其 fibration 的 moduli b-divisor 已为零。反向 elliptic lift 的基底若双有理于 \(X\)，继承的 anti-nef rigidity 与 Filipazzi–Xu orbibundle 引理使它落在排除部门；拉回三形式又直接排除严格中间形式消失。所查近期 period、截面算法、dataset transition 和纤维化有界性均保留原 family、degree 或实际 fibration 输入，未制造普遍有界表示。

[广义伴随论证](work/global-boundary-production.md)先在光滑修改上以 \(K_W\ge0\) 迫使例外除子垂直，再以秩一 ample 方向得矛盾；任意 normal 双有理模型则用一般纤维的 general type 与 absolute nef b-part，令任意符号的例外误差在交数中消失。它不假设 crepant boundary 有效，也不处理 generically finite maps 或另一变形类。三篇给定论文仍按原权威及量词使用；[新增 2026 论文](work/global-primary-boundedness-scan.md)均为普通来源，局部接口失败没有排除所有其它生产机制。

[整个 CY3 的 cone](work/global-cone-nonsmoothing.md)给另一统一生产障碍。对任意 \(H\) 和 \(m\ge121\)，既有 \(\Omega^1,\Omega^2\) 消失使 \(T^1(k)\simeq H^1(X,T_X(kmH))=0\) 对所有 \(k\ne0\) 成立；Coughlan–Sano 的形式光滑性与实际半通用 germ 的开像使每个小变形仍来自 polarized base 的 cone。零权重可变，故不要求 \(X\) 刚性；顶点始终有 log discrepancy 零的提取，无法成为 klt Fano 四维纤维。光滑 quintic 已在 \(m\ge11\) 满足此结论。此前原始 torsion-twist 例子仍为继承成果；第十三批得到统一阈值，并未制造更小极化的选择。

## 刚性实现边界

这里 rigid 指 \(h^{2,1}=0\)，不限制 Picard 数；其精确 smooth deformation 类就是一个复同构类。[阿贝尔商机制](work/rigid-abelian-realization.md)先去除纯平移核，再用有限 \(\mathrm{GL}_6(\mathbf Z)\) 群类型、\(H^1(A,T_A)^G=0\) 选出的孤立 invariant complex structure 与有限 \(H^1(G,A)\simeq H^2(G,\Lambda)\) 控制商目标；保留的固定目标 crepant 模型定理控制其实际解消。[K3×E 机制](work/rigid-k3-elliptic-realization.md)则给实际 \(\mathbf P^1\) fibration，沿用 fibered 有界性；\(\chi+\bar\chi\) rational projector 给 \(\rho(S)=20\) 和 \(\mathbf Q(i)\)／\(\mathbf Q(\sqrt{-3})\) maximal-order 限制。两者均保留 actual projective crepant morphism，不涵盖任意双有理伙伴。

[算术边界](work/rigid-arithmetic-realization.md)区分数域下降、\(\mathbf Q\) 上 weight-four modularity 与固定 rational period 的整实现：在同一 polarized rational CM 空间中，\(L_m=m^{-1}\mathbf Z+m\mathbf Z\omega\) 为 unimodular 格，其 Hodge endomorphism order 的 conductor 为 \(m^2\)。这些无限整周期尚未实现为 CY3 的 \(H^3\)，也不带同一 Galois 表示的整相容性。一般数域与 non-CM 部门、整周期选择及每个周期的几何实现数仍需控制；同一复簇的 arithmetic twists 不构成反例。

[退化边界](work/rigid-geometric-selection.md)从实际 flat polarized 代数曲线族出发，以有限底变换平凡化刚性 generic fiber，再由中心非 uniruled、余维一同构及 ample section ring 得局部 product。中心须整正规 canonical 且 \(K\sim_{\mathbf Q}0\)，总空间不另假设 \(\mathbf Q\)-Gorenstein。故真正奇异中心的光滑化不是 rigid，尽管其 crepant 解消可以 rigid。该结论不限制实 Kähler 类变化或任意 GH 极限，也未界定不同刚性极化分量的数目、\(h^{1,1}\) 或 \(\eta\)。

## 核部门与支持边界

本节始终保留[实际理想核输入](work/source-point-object.md)、处处平坦的原节点曲线族、指定余维二梯度共同点及 \(1\le b\le49\) 的有界参数部门。[任意残余完成](work/source-mixed-residual-structure.md)关闭 full integral \(S\)，[多重单素支撑](work/source-nonreduced-branch-jet.md)进一步关闭全部 \(S=mP\)：允许 nonnormality、任意 fixed multiplicity 与 residual nilpotents。regular 时每个 fixed prime 下界给 \(A^2\ge-aK\)，全 passive 部门另用旧定理；这些结论不生产普遍实际核。

[scheme duality](work/source-mixed-residual-duality.md)保留 \(Z=C\cap S\) 的 pure curve \(Z_1\) 与零维 torsion：\(\mathcal K(A)=\omega_{Z_1}\)，\(SC=A[Z_1]+2\chi(\mathcal O_{Z_1})+\ell_0\)。[完整 residual line](work/source-mixed-residual-line.md)由有界 \(SC\) 控制 full \(C\)、\(\omega_C\) 及 \(\mathcal O_C(S)\)，给 \(R\subset C\) 时 \(AR\ge-(w+q)HR\)。[函数代数预算](work/source-nonreduced-budget.md)把全部 \(H^0(\mathcal O_S)\) 忠实限制到 bounded \(A\)；[实际 tangent lift](work/source-nilpotent-extension-algebra.md)提升到 \((I_C\otimes\mathcal O_S)(A)\)，给 sharp \(SC\le2(B_0+B_1+1)\)。两者保留所有 Tor 与 nilpotent，只在 whole-support regular section 范围使用。

[passive 分离](work/source-nonreduced-passive-separation.md)无需原 regular section：负定 passive matrix 与 \(d=HA_R+HC-HD^2\) 界定最大共同 vanishing \(D\)，而 \(\omega_{A_R}=\lambda|_{A_R}(-2D)\) 及实际 charge 界定 divided lci curve。由此所有 full 支持有 \(HC\le K\) 与统一 \(S+qH\) nef，不能删掉 \(-2D\) 或把原 function algebra 换成 \(H^0(\mathcal O_R)\)。在 \(S=mP\) 的 regular 部门，源弧专化为 \(rP\)，generic residual 的首个非零 symbolic jet 阶数 \(\le K\) 给 \(S_\eta R\le aHR\)，再用 \(m/r\le K\) 控制完整 \(SR\)。它允许传输后 residual unit 消失。

[reduced reducible 传输](work/source-reducible-transport.md)只保留实际子除子 \(B\le S\)。若 fixed prime \(R\not\subset D=S-B\)，[完整 primary subcurve](work/source-reducible-tangent-factor.md)的 bounded colon 呈示与 conormal determinant 界定 cross contact \(DR\)，不用假设 \(B=S\) 或 arc tangent 在整个 \(D\) regular。[conormal 推广](work/source-reducible-conormal.md)保留 coefficient-one 的 \(DR\le2\)、generic reduced/activity 及 omitted 分支的 residual 控制；最后仍缺 \(R\subset D\) 的 self-normal \(DR\) 和一般 crossing。普通分支继续用[stable-map 保留](work/source-stable-map-tail.md)、[有界展示](work/source-stable-map-presentation.md)与[完整路径](work/source-tail-hilbert-limit.md)；新旧[源传输](work/source-noncartier-multiple-hessian.md)及[正规范围完成](work/source-noncartier-multiple.md)按各自 full-support 假设使用。

| 保留工具 | 结果及现在的作用范围 |
| --- | --- |
| [转置曲线](work/kernel-quotient-fiber.md)、[属二排除](work/kernel-genus-two-exclusion.md)、[阿贝尔曲面下降](work/kernel-abelian-descent.md)、[普通两步估计](work/kernel-curve-quotient.md) | \(e=H\gamma\le K\)，nef 实类满足 \(H^2N\le18e^2(N\gamma)\)，共同点行列式满足 \(H^2L_x\le36bK^2\)。全部共同点复形有界；它们继续提供新支持定理的定量接口。 |
| [固定分量预算](work/source-fixed-tangent-divisor.md)、[参数 Hessian](work/source-fixed-tangent-hessian.md)、[固定切向曲线](work/source-fixed-tangent-curve.md)、[属二第一 jet](work/source-genus-two-surface.md)、[正规 Jacobian](work/source-normal-residual.md) | 原无残余光滑支持定理保留；源节点 Hessian 与参数判别式不同。\(S+3H\) nef 的正规推广无需 rational、canonical 或 lc 奇点。 |
| [约化零支撑](work/source-singular-tangent.md)、[全局节点判别式](work/source-passive-residual.md)、[flat limit](work/source-excess-fiber.md)、[扩张代数](work/source-multiple-tangent.md)、[conductor](work/source-conductor-tangent.md) | \(HP_iP_j\) 负定与 \(HS^2\ge-e\) 使 active 部分有界便控制 passive 系数；全部 active 切向像二维时 \(H^2B\le K^2\)，可处理相应混合支持。扩张维数预算继续有效。 |
| [非零铅笔](work/source-nonzero-pencil.md)、[symbolic 判别式](work/source-pencil-discriminant.md)、[残余铅笔](work/source-pencil-residual.md)、[contained Cartier](work/source-contained-cartier.md)、[外部残余](work/source-residual-cycle.md) | 系数一 conductor、固定阶 jet 与 \(S\gamma=2b_A-A^2+SC\) 是新二分的输入。whole-contained-Cartier 情形有 \(-K^2/12\le SC\le K^2/16\) 及有界 residual conormal data。新 mixed-duality 已补齐 integral／单素支撑的任意残余；单独 \(HC_{\rm out}\le K\) 仍不足以处理一般多素支持。 |
| [稳定标记](work/source-marked-presentation.md)、[mixed-module 支持](work/source-mixed-module-bound.md)、[残余 integrability](work/source-residual-integrability.md) | 原 genus \(2\le g\le G\)、unpointed 稳定化保留节点的阶数界及实际 \(\operatorname{Ext}^1\) 维二闭合仍有效。它们过去留下的光滑 proper-residual 唯一 extension、ordinary reducible 与完全固定分支现由新定理关闭；一般 ordinary integrality 没有被强化。 |
| [完整点代数](work/source-point-algebra.md)、[Koszul 形式性](work/source-point-formality.md)、[实际局部对照](work/source-point-local-model.md) | 点代数为 exterior、可取全部高 \(m_n=0\)，但不指定 incidence 判别式。mixed-Hom 为完成的 \(I_{\mathcal Z}^{\vee}\)，节点 \(T^1\) 法弧长度是 symbolic 阶数。对角 twist 与非 proper pagoda 只排除从无标记点代数恢复任意标记阶数，不是本实际核部门反例。 |
| [多重 conormal 比较](work/source-noncartier-multiple-algebra.md)、[active conductor](work/source-active-conductor-local.md) | 固定 embedded double curve 可有任意大局部 support defect，不能替代实际 transport。若 \(S\) 沿 \(R\) generically singular 且首个 conormal map 秩一，其核精确为 \(\mathcal O_R(-S)\)；重数二／三自动满足，\(\operatorname{ord}_R(h)>\operatorname{ord}_R(I_A)\) 另给高阶版本，允许 \(R\subset C\)。在 reduced fixed cycle 前提下另有 transverse normalization correction \(\le K+b\)，未界定全部 conductor。 |

[点对象窗口](work/point-object-moduli.md)、[行列式极化](work/point-determinant-polarization.md)、[低切向像](work/source-low-tangent-image.md)、[铅笔约束](work/source-pencil-completion.md)及[可动比较](work/source-pencil-movability.md)继续保留。[非正规 integral 完成](work/source-active-normalization.md)、[Cartier movement](work/source-conductor-movement.md)及其 cross-note 依赖继续有效。剩余集中于多个 reduced support primes 的 omitted/self-normal/crossing 数据，以及无原 regular section 时带精确 passive 扭转的 active intersections 和原 full function algebra；完整特殊点对象界与普遍实际核存在性仍未证明。

## 三次型与收缩边界

[秩二商定理](work/quotient-exceptional-degree.md)仍允许源秩任意。[Lorentz 家庭定理](work/quotient-hyperbolic-action.md)给源 \(\rho\le6\) 的任意商；使用下述继承几何 selector 则扩至 \(\rho\le7\)。精确变形有限性由实际家庭得到，代数有界性与实际 \(G\)-linearized ample 立方界另沿用 \(\eta\)/MST。商秩、基本群与 divisorial 墙不限，普遍有界源和任意 flop 模型仍缺。

任意秩的非零 rational nef Chern-null sector 已由[零面定理](work/quotient-null-face.md)全局界定：nonbig 类用给定 numerical semiampleness 与 fibered 定理，big 类用精确 \(c_2\)-收缩分类。[零熵选择](work/quotient-null-dynamics.md)给 \(D^2=c_2D=0\)，其 norm 可 big；[秩五实际共轭桥](work/quotient-irrational-action.md)及旧秩四数值平凡机制继续保留。

Family bridge 要求每个有限 \(H^3\)-action stratum 的 common geometric generic 源满足实际共轭准则。有限个 generic 代表及实际 conjugator 只需在 finite cover 的 good open 铺展；一个 closed quotient 与参考纤维同构，再由 connected smooth projective action neighborhood 连接原特殊商。不要求 generic Hom 有限、conjugator 延拓到特殊点或条件代数可构造；仅在所选 special fibers 验证条件不足。

令 \(S\) 为完整零面 span，\(K=\operatorname{Ann}(W_\gamma+\mathbf Qc_2)\)。[表示论](work/quotient-lorentz-representation.md)在 non-elementary 情形用 actual nef Perron rays 生成绝对不可约 Lorentz 核 \(L\)，以 field-conjugate characters 将它放入 \(K\)，再由 Grassmannian descent 得 \(k\ge2\dim L\ge6\)。因此 \(k\le5\) 强制 actual Aut virtually cyclic；结合已得[有限核与离散性](work/quotient-irrational-cone.md)，给实际有限子群共轭有限性。[旧表示准则](work/quotient-irrational-representation.md)在 \(k\le3\) 还给包含全部有限子群的 finite normal subgroup。

[几何加强](work/quotient-hyperbolic-core.md)对同一 non-elementary 情形，在 rational \(\gamma\) 时排除只有两个 conjugate simple summands：它们使 envelope cubic 为零，新的 rational-square-ray selector 再产生 rational nef null 类。该 selector 沿用 `8fd695b` 的 surface duality 与 fixed-prime small-fixed-part 引理，保留待复核状态；常数依赖固定素因子，不需普遍 Type-III Chern 界。于是 rational \(\gamma\)、\(k\le8\) 也给虚循环性，秩七全覆盖。秩八残余必要条件包括 irrational \(\gamma\)、\(\dim W_\gamma=2\)、\(c_2\in W_\gamma\)、\(k=6,\dim L=3,F|_K=0\) 及 actual invariant signature \((1,5)\) form；没有实际例子或任意秩结论。[旧面几何](work/quotient-null-face-geometry.md)、[秩二变形桥](work/quotient-degree-deformation.md)与[tensor-orbit 对照](work/quotient-degree-fixed-point.md)的原范围保留。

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
| [商锥选择](work/quotient-cone-selection.md)、[Wilson 延拓](work/quotient-wilson-extension.md) | norm／Chern 切片条件准则保留；有界源的秩二商现已闭合，无需普遍例外次数界。表示论已关闭源秩至多六的全部自由商，继承几何 selector 再扩至七；更高源秩的实际 torsion 共轭与 rational-null 选择、普遍源生产及 conductor-sensitive Type-III 输入仍未统一解决。 |
| [算术选择](work/arithmetic-selector.md)、[nef 格宽](work/nef-lattice-width.md) | 实际最小 nef 面有宽度／判别式下降准则；所需宽度下界、调整判别式上界及一、二维面机制仍缺。 |
| [一般存在性输入](work/general-existence-input.md) | anti-nef 广义伴随的刚性结果保留；固定体积或非典范有界性没有通过已检查接口制造新整选择子。 |

[数值扭转](work/numerical-twist.md)、[整轨道选择](work/integral-boundary-selection.md)保留给定阈值量词；[实 nef 边界](work/real-nef-boundary.md)仍需有限有效性／NQC 表示。[有限覆盖下降](work/finite-cover-descent.md)、[有限稳定子](work/equivariant-cubic-selection.md)与[商数值数据](work/quotient-numerical-data.md)保留源假设；[jet 障碍](work/quantitative-positivity.md)和[几何扭转障碍](work/twist-selection-obstruction.md)未变。

## 当前推进

1. 核支持与生产：full integral 与任意 \(mP\) 的 arbitrary-residual 部门已闭合；regular 部门的 nilpotent algebra 与残余修正也已有界。推进多素支撑的 omitted/self-normal/crossing，以及 passive 分离后保留 \(-2D\) 的交数与原函数代数；普遍实际核仍缺。
2. 度量选择与提取：统一控制类内 \(\Delta\) 或其 canonical 中心；复结构变化不改变 \(R\)。同时从一般孤立端提取有界 primitive，处理非孤立奇异集。没有实际 \(R\)-逃逸序列，已有逐类紧性不提供统一常数。
3. 未受控商与收缩：区分表示论的源秩六闭合与继承几何输入下的秩七闭合。继续处理秩八以上实际 Lorentz 群的有限子群共轭、一般 rational-null、秩三 mixed big 边及 singular-cubic 算术；generic-stratum 假设不能由个别 special fibers 代替。
4. Affine cyclic 实现：在上述 product-block／product-action 范围之外寻找完整 positive/simple finite-lens 极化数据；普遍 normal cap 桥已被 type A 例子否定，有限 lens 的实现或排除不能由该例子、Brown 猜想或未识别的 Pfaffian smoothing 代替。
5. 原始 cone 与 canonical 实现：lci 子类已有次数界，一般非 lci 仍缺几何选择。探索实际 primitive link 的 Weinstein filling 与相容代数 cap，同时控制环生成元数量及唯一 canonical 延拓的 smooth locus；contact 替代障碍不能用来排除 smoothing。

一般刚性部门仍需超出已闭合商实现的机制；固定 rational Hodge 数据与 canonical 退化均未给统一选择子。精确 GV／sheaf 计数相等仍未宣称，但已不阻碍给定次数下的重数控制。高秩节点指标、真正的 Serre 属数下降、一般极小模型及对称幂／nef 面估计仍是开放的替代路线。这些是研究选择，不是接续任务必须逐项完成的额外要求。

## 记录边界

本页整合第二十一批 10 篇冻结笔记，并通过分组链接保留此前成果。前二十批提交依次为 17c1367、288410f、61957cf、80c3b8e、3830830、8e9aa74、1b8fbc3、d544311、c5f7e30、b8605f4、7fad0ae、2f651a7、be2fa1a、bc34ea1、96c17ba、f8e6231、9178960、1ef4063、ef06c73、8b5604d。Lacia 按入口组织整合，团队遵守 Owner 的并发与层级限制。

来源定位、前序检索及局部代数检查只支持其明确用途；文档检查覆盖链接与格式。本批没有追加独立数学审计，未变结果没有重新复核。全部新论证尚待独立复核，普遍选择子上界和实际无限紧致变形族仍未得到，整体研究目标继续推进。
