# 研究状态

更新：2026-11-01。完整重读 [ENTRY.md](ENTRY.md) 后继续第十三批：实际缩小邻域上的 critical \(L^4\) approximate primitive、明确的 heat spectral target、可达 core 的 \(\rho\le14\) 与 homogeneous-level 分类，以及一个 noncanonical quotient 的 ample selector。一般局部 primitive 与全类直径选择仍未完成；所有新推导尚待独立复核。

## 判定

**未解决。** 尚未证明或否定题面的[精确光滑变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。第十二批给出新的任意秩条件性归结：单位体积、直径有界的 Ricci-flat 序列，若一个紧 GH 极限的 Kähler 形式处处具有 local weak \(L^2\) primitives，则在所记录的 SWZ 普通文献输入下，原光滑三维簇的 \(\eta\) 有界。证明生产实际 integral holomorphic approximate polarizations，并用 cone peak、uniform section gradient 与 common-power argument 完成原模型选择；不预设解析实现、全局 holomorphic map 或 curvature 的 pointwise positivity。

此前不依赖 SWZ 的归结保持独立：实际 normal complex 解析实现自动 Kähler、canonical 且射影，并供应原模型上立方有界的 globally generated nef-big 线丛。新的 local-primitive 路线用更弱的几何接口交换所述额外普通 topology 输入。一般 local \(L^2\) primitive 的生产，以及全变形类的统一直径选择，仍未证明；所有新论证尚待独立复核。

第八批另给更弱的几何接口：只需一个连续的 \(F:Z\to\mathbf P^N\)，在 connected regular locus 上 holomorphic，且在某点 rank 为三，即可取得同一任意秩选择结论，不要求完整解析实现或 point separation。这条推广改用第四批依赖 SWZ 的 one-form gap，保留其普通来源边界；上段实际解析实现路线仍有不依赖该输入的独立证明。

第九批又将该 map 的连续性前提替换为 regular locus 上的全局 meromorphic map 与强临界能量 \(\int|dG|^6<\infty\)。秩一时仅一个无限阶拓扑线丛已足够；第十一批的 local-primitive sheaf 构造在第十二批进一步供应实际 approximate polarization，因而不再限于秩一。这些推广保留 SWZ gap 依赖。独立的全局代数路线现把每个可达 canonical core 的秩界改进为 \(\rho\le14\)，并有几何整 cubic 的 GIT semistability、秩至少九时的 Davenport goodness；不需 cone conjecture，但仍未普遍界定 ample Cartier 次数或原光滑模型的 Picard 数。

第十三批另关闭两个结构部门：cubic-one ample level 在 connected numerical symmetry group 下 homogeneous（或 quotient 为 compact）的高秩 core 必进入已有 Klein 分类；有 faithful canonical character、quasi-étale、noncanonical Picard-one quotient 的光滑 strict CY 则有统一 ample volume selector。前者不要求数值对称来自几何自同构，后者不限制覆盖源的 Picard 数；这些结构的普遍存在性均未证明。

沿用前序的

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}
\]

及其与目标有限性的桥梁，保留原证据状态。普遍 \(\eta\) 上界、秩一原始 ample 次数上界与实际无限紧致变形族均未得到。来源版本、继承范围与新推导的区分见 [source.md](source.md)。

## 第十三批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [null line 与 goodness](work/core-null-line.md)、[Gauss map](work/core-gauss-map.md) | rational binary section 与 Harari weak approximation 排除 \(\rho\ge9\) 的 rational null line，给 \(h\ge\rho-1\) 及 \(\rho\le14\)；完整 reduced tangent space 论证给 Davenport goodness。\(\rho\ge10\) 时，BBGW 存在性加 unirationality 与 biduality 给 Gauss birational、边界 generic full Hessian rank 和无有理点的 supporting dual patch。 | 正确实边界始终保留。尚未完成十变量定理的全部 localized counting 接口，不能声称 \(\rho\le9\)；仍无 universal degree。 |
| [ordinary dual count](work/core-dual-count.md) | Pila 的 coefficient-uniform affine count 在 translated／congruence boxes 上替代 ordinary dual 的旧估计；追踪 divisor weights 后仍落在 BBGW Proposition 10.9 的同一十变量 envelope 内。 | 是保留其他 stratum／exponential-sum 前提的 conditional transfer。任意 rational restriction 的 singular-locus 界、exceptional contact fibers 和 binary pure-cube second moment 尚未处理。 |
| [arithmetic compactness 与 homogeneous core](work/core-semisimple-chern.md) | 无 rational nef boundary 迫使 connected rational cubic stabilizer reductive 且 \(\mathbf Q\)-anisotropic，故 arithmetic quotient compact。结合有限 Chern orbit，homogeneous cubic-one level 的高秩 core 必 \(c_Z=0\)，从而为 Klein 且 \(\eta\le294\)。Borel density 另排除 simple Jordan determinant，含秩六、九部门。 | 不需 geometric Aut、rational polyhedral cone 或 rational Jordan coordinates。cone 本身 homogeneous 不等于 cubic-one level homogeneous；Picard-one ample degree 仍缺。 |
| [实际 shrinking primitive](work/metric-shrinking-primitive.md) | 沿选定 tangent sequence，在实际极限邻域生产 \(\|A_j\|_\infty\le Cr_j\) 及 \(\|\nabla A_j-\omega/2\|_4=o(r_j^{3/2})\)，继而有 \(L^2\) defect \(o(r_j^3)\)。允许 singular link。 | 使用 exact cone 的 bounded covariant derivative、critical Cap4、regular-core transfer 与慢 diagonal。域随尺度缩小，未给一个固定邻域上的 exact primitive。 |
| [heat homotopy](work/metric-heat-primitive.md)、[bolt residue](work/metric-radial-bolt-residue.md) | maximal de Rham Hilbert complex 给真正 weak heat identity。存在 \(L^2\) primitive 等价于该 datum 的 harmonic projection 为零且 \(\int\lambda^{-1}d\mu_e<\infty\)。EH×C 显式模型有 exact constant trace、所有有限 \(L^q\)-小残差和体积收缩，但 terminal two-form 不为零。 | scalar \(q>3\) Khasminskii gain 已有；de Rham-compatible two-form transport 仍含 full curvature operator。模型只反驳 fixed-neighborhood 捷径，极限 cone 自身 exact。 |
| [edge period escape](work/metric-edge-period-escape.md)、[homologous vanishing curves](work/metric-homologous-vanishing-curve.md) | semismall algebraic bubble 的 \(H_c^2=0\) 只给 outward end transport；EH×C 的 end \(H_2\) 可消失进 singular axis 而不产生 \(H_4\)。实际 compact CY 中十六条 shrinking curves 可同属一个 primitive global class，且 \(b_2=2\)。 | 排除 local-cycle 独立消耗 global Betti rank 的计数；没有构造或排除一个真正 RF noncollapsed limit 内的无限周期累积。 |
| [ALE period transport](work/metric-ale-period-transport.md) | actual holomorphic surface family 与 compact-cycle local system 给 constant real periods、holomorphic complex period one-forms；有限 ADE marking 和 bounded normalized periods 使 endpoint 只出现有限阶零点与有限种 power-law root scales。 | 实际 family、cycle transport、ALE normalization 与 weighted cycle-area 界是条件。已有 harmonic coordinates 的 \(W^{1,p},p<4\) 小误差不控制 codimension-four cycle trace。 |
| [noncanonical quotient selector](work/quotient-noncanonical-selector.md) | faithful volume-form character 使 quasi-étale cover degree 等于 quotient canonical index；Jiang 的 bounded index／noncanonical bounded-modulo-flops 与 quotient \(\rho=1\) 给 bounded ample target，拉回得 \(L_X^3\le NV_0\)。有实际 Fermat quintic 例子。 | 限制在 quotient 的秩一；允许 \(\rho(X)>1\)。一般 quotient 生产、canonical quotient、非 faithful symplectic kernel 和 divisorial branch 均不在结论内。 |
| [derived cover obstruction](work/derived-cover-obstruction.md) | Lesieutre 的无限 derived partners 已在一个 smooth blowup family 内；Fujino–Gongyo 还排除任意 proper generically finite klt Q-CY cover 对其作修补。实际 Pfaffian–Grassmannian 对显示 \(\eta\) 非 derived invariant。 | 不是一般 Fourier–Mukai finiteness 定理；不排除 rational maps，也未产生无限 strict CY deformation family。 |

## 第十二批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [bounded Coulomb transgression](work/metric-bounded-transgression.md) | Jiang–Naber 的 finite \(\mathcal H^2(S)\) 给 critical four-capacity 零；refined Kato 与截断尾部测试把 bounded closed two-form 的 global \(L^2\) primitive 化为 bounded Coulomb primitive，并有 \(\nabla A\in L^p,p<4\)。 | 不预设 singular Hodge graph-domain equality；仍须有初始 primitive。仅 dimension bound 不替代临界处所需 finite measure。 |
| [Čech class 的 approximate polarization](work/metric-cech-polarization.md) | 有限 integral Čech span、逐个 class 的 type correction、global scalar potential 与 Poisson lift，给 harmonic real classes \(\xi_i\to\omega_i\) strongly \(L^p,p<4\)。Diophantine approximation 与自由 diagonal 供应实际 holomorphic bundles，\(\Theta_\nu=q_\nu\omega_{i_\nu}+E_\nu\)，误差在 \(L^3\cap L^p,p>3\) 趋零且 trace 误差统一趋零。 | 依赖 local \(L^2\) primitives 和保留的 one-form gap；产生 uniform rescaled bundle gap，但不单凭小负曲率宣称 nef。 |
| [section gradient](work/metric-section-gradient.md) | 对 bounded curvature trace 及 bounded background 加 \(L^p,p>3\) curvature perturbation，全纯截面满足统一 \(C^0\) 与 gradient bound。对 \(\partial_Ls\) 使用 first-order Dirac 方程，避免 curvature derivative 假设。 | 临界 \(L^3\) 小量只供 gap，gradient 另外使用 \(p>3\)；tensor power 与 metric rescaling 的常数明确区分。 |
| [approximate polarization 的任意秩 selector](work/metric-approximate-polarization-selector.md) | full smooth annulus 上的 abelian gauge、有限 holonomy power、global correction 及 gradient centre transfer 给 pointed peaks；\(\operatorname{lcm}(1,\ldots,\nu)\) common-power contradiction 继而界定原模型 \(\eta\)。 | 无极化极限的 local primitive 是仍待生产的输入；不假设解析实现。固定 cone scale 的误差保留为可选小量而非误写为零极限；全类 diameter 仍缺。 |
| [exact cone 的 supported buffer extension](work/metric-cone-buffer-extension.md) | 对 canonical scalar harmonic-gradient 数据，含 singular link 的 exact cone 上有实际 compact-supported closed extension；平方范数代价为 \(3\rho^6/[1-(\rho/R)^6]\)。Gaussian mode gap 与径向公式给 sharp flat case。 | 独立副产物；discard holomorphic zero-gradient modes。未生产到 varying approximants 的 closedness-preserving transport，也不是任意 closed-form solver。 |

## 第十一批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [core cubic 秩界改进](work/core-cubic-refinement.md) | Bernert 的 fixed-box localized count 给 \(h_{\mathbf Q}(F)\le13\)，结合 \(h_{\mathbf Q}(F)\ge\rho-3\) 得可达 core 的 \(\rho\le16\)。另给 rational zero-space 维数至多三的直接 hyperbolic／Meyer 证明。 | 普通 preprint 输入；用其证明中的固定实 box 自由度，不冒称 full weak approximation。BBGW 十变量存在性未定位实际 nef 边界，不能据此声称 \(\rho\le9\)。 |
| [core cubic 半稳定性](work/core-cubic-semistability.md) | rational Hilbert–Mumford 的假想失稳只可能留下三个负权变量；weight budget 迫使固定 definite ternary quadratic fibration。有限坏素数上的近似与 Hasse–Minkowski 给正确实边界上的有理点矛盾，故几何整 cubic 为 GIT-semistable。 | 证明独立于秩 16 改进；不把 semistability 直接当作 circle-method goodness 或次数界。 |
| [从极限生产 projection](work/metric-projection-production.md) | 一个相容 continuous limit map，经有限距离分割与 fixed regular collar，供应 approximant 上 uniformly Lipschitz exact boundary extension。闭嵌入曲面自动有 neighborhood retraction，足够接近的边界 labels 保证相容。 | 只需单个极限的常数；内部可有 critical fibers。一般 regular boundary bundle、closed-surface stratum 和 nonzero boundary Kähler period 仍须生产。Hopf 例子说明不相容的 retraction 或 square-zero 二类不够。 |
| [局部 primitive 与 Čech class](work/metric-cech-class.md) | local weak \(L^2\) primitives，更一般 \(4/3<p<4\)，经 fine weak-form sheaf 与 capacity Stokes 给非零 real Čech 二类，继而给实际无限阶拓扑线丛及秩一 degree bound。 | 不要求 local contractibility 或一般 RCD de Rham comparison。保留 SWZ degree-one 输入；actual radial homotopy 的弱 Cartan identity 与 exponential distortion moment 尚缺。normal real-subanalytic metric-model 部门由 Valette 供应 primitive。 |
| [cutoff 的精确代价](work/metric-cutoff-capacity.md) | 任意真实 cutoff 都有正的 unweighted outer-error 下界；衰减权可消掉该误差，但固定紧流形上的重缩放例子迫使 global weighted inverse 退化。harmonic mode 的最优 same-ball closed-extension cost 精确为 \(\sqrt{n+p}\)。 | 只排除所测方法；严格内缩 buffer 可以压低高频代价，未反驳实际局部 solver。 |
| [固定域修正迭代](work/metric-fixed-domain-iteration.md) | compact Dirichlet complex 给不损失域的强收敛 series，终点为 canonical Bergman correction；harmonic lift 的 \(\bar\partial\)-误差由 Bochner 升为 inner \(L^\infty\)-小。 | square-sum estimate 不给 small total correction；fixed-width Agmon 与 Hartogs 模型标明局限。uniform buffered spectral-tail estimate 尚缺。 |
| [有 buffer 的 harmonic kernel jump](work/metric-harmonic-kernel-jump.md) | 实际 flat、\(K\)-trivial 三维 domain family 有 bounded harmonic functions 与任意强趋零的 \(\bar\partial\)-误差，但在固定 inner domain 上仍无法由 holomorphic functions 逼近。另得全部 flat harmonic modes 的 sharp buffered extension，及 Chiu global subquadratic extension 下的正面 lift criterion。 | 反例保留 macroscopic elliptic monodromy，非 GH-conical ball、非 strict compact CY 反例；local bounded-torsion 可以排除这个特定机制，但未解决一般 low-mode lifting。 |
| [rigid shrinking bubble 的周期](work/metric-rigid-bubble-period.md) | \(b_3=2\) 的定体积 period identity 迫使 actual shrinking smooth bubble 的 compact middle intersection 为零，所有 volume periods 共一实直线。在单个固定 rigid complex class 中，\(\Omega_B\) 更为 exact。 | 不需直径或 Picard 数前提，但必须有实际 shrinking convergence。actual scattering-end 部门无 \(L^2\) harmonic middle form；A1 radical 与 Li 的非平坦 \(\mathbf C^3\) 仍可通过必要条件，未强迫 global deformation。 |

## 第十批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [数域 norm 与 Chern functional](work/core-norm-chern.md) | RR 与 Fujita section bound 给 \(0\le c_Z(A)\le10A^3+36\)；因此 \(c_Z\) 在全部 integral cubic／ample-cone symmetry group 下只有有限 orbit。完整 rank-three field norm 情形由 congruence units 和 trace pairing 迫使 \(c_Z=0\)，进入继承的 Klein core 与 \(\eta\le294\) 部门。 | 不要求数值对称来自几何自同构；binary norm restriction 不在结论内。一般 cubic cone-cover 和 Picard-one ample 次数界仍未证明。 |
| [投影延拓与四周期](work/metric-projection-four-cycle.md) | 用 boundary projection 的 uniformly Lipschitz 延拓替代内部 ADE bundle 与 filling-cohomology 假设，允许 critical fibers。秩一 Poincaré–Lefschetz 消掉 filling 四周期的全局像；relative smoothing 与 coarea 生产有界 cap，MV 给非零整四周期及 \(d\le(2C)^3\)。 | 保留 fixed regular core、closed surface boundary bundles、nonzero boundary Kähler class。也可改用实际 smooth extension 的统一二次 Dirichlet energy；一般投影生产尚缺。 |

## 第九批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [core 三次型算术与秩](work/core-cubic-rank.md) | Amp 是完整 cubic-positive component；Hodge index 给 Gårding hyperbolicity。正确实边界上的有理逼近迫使 \(\rho(Z)\le18\)；辅助 cubic 光滑时至多 9，Q-reducible 时至多 4，几何 norm case 至多 3。 | 不用 cone conjecture。限制的是可达 core，不是原 \(X\)；三次型系数、整体尺度和 ample degree 仍未界定。辅助 cubic 的 singular locus 与 \(Z\) 的奇点不同。 |
| [拓扑线丛的秩一选择](work/metric-topological-line-selector.md) | 一个实际无限阶拓扑线丛已足以界定秩一原始次数。若 \(d_i\to\infty\)，则极限上的整个 topological line-bundle group 被一个共同整数 \(m\) 消灭；证明使用 Coulomb frame 与 uniformly Lipschitz Hopf lift。 | 不假设 holomorphicity、正曲率或解析实现。依赖 alternative one-form gap 和 Sormani–Wei finite-kernel theorem；仍未生产一般极限上的无限阶线丛，不混同任意 singular \(H^2\) 或 RCD harmonic class。 |
| [meromorphic map 的临界能量](work/metric-meromorphic-energy.md) | 强 \(L^6\) projective gradient 经弱 harmonic equation、scalar resolvent 与 small-drift bootstrap 升至局部 \(L^{12}\)，继而连续、holomorphic 且 Lipschitz 延拓；满秩时进入任意秩 selector。 | \(L^p,p<6\) 乃至 weak \(L^6\) 不足，有显式 flat quotient 例子；有限 current mass、graph volume 或固定 pole order 也不替代临界界。全局 meromorphic data 与能量生产仍缺。 |
| [实际 radial Poisson weight](work/metric-radial-poisson-weight.md) | GH-conical balls 上的实际 Poisson 解有常 trace、值与梯度界；CN Hessian \(L^q,q<4\) 与 regular-core convergence 给 \(L^3\)-小 Levi error，并有 \(\|E\|_3\le C\|E\|_2^{1/4}\)。 | 允许 singular link，无需 holomorphic map 或实际势。不给 pointwise Levi positivity、regular level 或 pseudoconvex boundary。 |
| [局部 coercivity 与 supported correction](work/metric-radial-local-coercivity.md) | radial weight 给 degree-one/two compact-test coercivity、带可控 harmonic residual 的 mixed solution。对原紧 strict CY 中真正 compact-supported closed error，global scalar correction 具有正确缩放的局部 \(L^2\) 与 sup bound。 | joint graph-domain 与 Neumann domain 仍不能替换；一般坐标 cutoff 引入额外外侧误差。没有解决 Sun–Zhang Q5.1 或生产一般坐标。 |
| [闭 edge 的四周期载体](work/metric-edge-four-cycle.md) | actual closed transverse bundle、nonzero horizontal boundary period 和 Lipschitz projection，经相对谱序列、MV 与 coarea 生产有界质量非零整四周期，故 \(d\le(2C)^3\)。允许 filling 的 \(H^2\ne0\)。 | actual bundle／投影生产仍缺。开 edge 的 cap 问题落在 \(H_3\)，bubble \(H_4=0\) 不消除；full-boundary PD 给一种可能的额外识别，但不提供 cap mass bound。 |
| [四周期质量的几何边界](work/metric-four-cycle-obstruction.md) | 固定 \(\mathbf{CP}^3\) 上可有固定体积、有界直径而四维 stable systole 发散；twistor submersion 与 comass 直接证明。 | 这些度量局部塌缩，不满足统一 Ricci lower bound，更非 CY 反例。所查 width／filling 定理的维数、同调分支或 filling 假设也不能直接补齐当前载体。 |

## 第八批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [单个满秩射影映射](work/metric-full-rank-map.md) | 一个全局连续、regular-holomorphic 且某点 rank 为三的 map 已供应 arbitrarily-large regular core 上的 positivity；既有 correction 与 section lift 给原模型 globally generated nef-big 线丛及有界立方。允许分歧与非单射。 | 依赖 SWZ 普通 topology 输入的 alternative one-form gap。rank 至多二或只有局部 map 不足；全局 map 与 classwise diameter 的生产仍未解决。 |
| [更弱的解析填充目标](work/metric-concave-end-criterion.md) | proper cofinal radius 只需在 \(\ker\partial\rho\) 上 Levi-positive，标量凸重参数即补齐 strict psh。另有保持整个原 puncture 的 normal 1-convex completion criterion，可把例外集合留在新增 filling 内。 | 尚未从 singular-link GH 几何生产任一条件。rank-two semipositivity 本身不足；删去穿过 puncture 的奇异曲线也会破坏 properness。 |

## 第七批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [smooth-link 的实际解析实现](work/metric-smooth-link-realization.md) | Zhang 已发表的无极化局部实现定理，配合 smooth-link annular regularity，给整个紧极限的实际 normal 解析结构；新 period／potential 机制与 selector 遂给任意 Picard 数的有界 \(\eta\)。另记一个独立的 Stein completion 机制。 | 局部实现归属 Zhang，不声称为新定理。要求极限的每个奇点有一个光滑 tangent link；由此推出奇点有限。无一般 singular-link 或直径选择结论。 |
| [任意秩小曲率部门](work/metric-small-curvature-sector.md) | 对每个 \(D\)，存在 \(\varepsilon(D),V(D)>0\)，单位体积、直径至多 \(D\) 且 \(\int|\mathrm{Rm}|<\varepsilon(D)\) 即有 \(\eta\le V(D)\)。Jiang–Naber 还给 \(L^1\) 曲率在 regular core 上的连续性，故有界直径的 \(\eta\)-逃逸极限必有非平坦 regular metric。 | Chen–Donaldson 平坦 orbifold 输入与旧秩一能量 gap 归属前序。新结论允许商奇异曲线，不要求每个低能量成员平坦，也不声称任意秩正 \(L^2\) 能量 gap。 |
| [edge tangent 唯一性](work/metric-edge-tangent-uniqueness.md) | holomorphic spectrum rigidity 将一个 edge cone 的 degree-one 函数传到所有 tangent；Ketterer rigidity 给 metric line，再由 Huang–Ozuch 的六维定理得唯一 flat quotient edge tangent。 | 无极化；只得 metric tangent 唯一性，未给 orbifold 邻域、轴坐标提升或解析实现。 |
| [regular CR collar 的函数生产](work/metric-cr-collar-production.md) | 实际光滑 strictly pseudoconvex collar 与 \(H_b^{0,1}=0\) 允许 boundary CR correction；Wang 的 Kähler harmonic extension 将函数延至整个填充，允许内部例外曲线及无内部收敛控制。 | reference 为 canonical Stein 三维空间时可供应 boundary cohomology。一般边界／collar 的生产及内部 point separation 仍是条件。 |
| [全类 collapse 的曲率与变分](work/metric-selector-variation.md) | \(\chi\ne0\)、\(\mathrm{Ric}\ge0\) 时，\(D\le C_6\mathrm{Vol}(M)(\sup|\sec|)^{5/2}\)。实际 Ricci-flat spectral maximizer 只满足有限维 projected stress balance；小特征值下绝对近驻点条件自动变弱。 | 不产生统一曲率代表或谱最大点；rigid Picard-one 的 unit-volume tangent 为零。finite-\(\pi_1\) 与 exact Killing 旧结论按原范围继承，不扩展到所有 strict quotient。 |
| [rigid 类与 canonical transition](work/rigid-transition-isolation.md) | polarized separatedness 使 rigid smooth CY 的 projective canonical CY degeneration 在有限基变换后为常族；再加 \(\rho=1\)，排除 genuine projective canonical extremal transition 的任一端点。 | 不证明 \((h^{1,1},h^{2,1})=(1,0)\) 不存在，也不给次数或直径上界；非 normal／非 canonical 中心和不带相对 ample 延拓的替换不在定理内。 |

## 第六批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [小解析模型与局部类下降](work/metric-small-model-descent.md) | Flenner 将局部实二类表示为实 Weil divisor；Fujino 的解析 ample model 生产相应小模型。两次 subharmonic 去奇点、Skoda、CLN 与 Chern–Lu 给其 projective map 的梯度界；actual completion 迫使该图在例外纤维上常值，故所有局部类为零，实际 normal 解析实现自动 Kähler。 | 保留实际解析实现和度量序列条件；不需 smooth small resolution、isolated singularity、smooth link、统一指标或有理度量类。不依赖第四批 SWZ one-form gap 输入；新完整论证尚待独立复核。 |
| [光滑 tangent link 的周期消失](work/metric-smooth-link-period.md) | 一个光滑 tangent link 给全尺度 annular control；单个 heat potential 的实际收缩流使二周期面积为 \(O(r^{2-\varepsilon})\)，所有有界 closed 正次形式局部 exact。 | 是独立纯度量机制，要求整个 link 光滑。一般 Kähler 结论现由上一行覆盖，无需把此 flow 推广到 singular link。 |
| [允许临界纤维的解算器](work/metric-critical-fiber-solver.md) | 已有 proper holomorphic map 时，半正 pullback weight 对 horizontal cutoff data 的逆曲率代价无需 rank 下界；也允许误差支撑以外存在任意临界纤维。 | proper map 与 complete auxiliary Kähler metric 的生产条件明确。不是任意数据的 full gap，也未生产一般局部 holomorphic map。 |
| [Li 临界区域的完整解算器](work/metric-li-critical-solver.md) | 显式实际势与 pseudoconvex 域给统一 full Neumann gap，并有 degree-two proper branched projection。与第五批无乘积结论共同表明临界纤维可以容许完整解算器。 | 使用 Li 模型的实际势，不从 GH splitting 推出一般域上的势或解算器。 |
| [实际 horizontal thin family](work/metric-thin-horizontal-vhs.md) | 固定 cusp 附近的 elliptic factor、变化 K3 factor，给任意 thin 的 integral horizontal CY-type VHS；整 Borcea–Voisin correspondence 将短向量放入实际 strict CY 三维簇的 \(H^3\)，精确平方范数因子为 \(2\)。 | 子族不 locally complete，monodromy 非满 symplectic；允许 elliptic factor 和其余变形方向变化后，不说明整个变形类仍 thin。既不反驳全类 selector，也不比较 Ricci-flat 直径。 |
| [canonical core 与 Chern functional](work/core-chern-cone.md) | 非零 Chern functional 的高秩 core 不可能有有限有理 polyhedral Aut-cover；零 functional 的 Klein 商为实际秩三例外，存在 cube \(294\) 的 ample Cartier 选择。 | 零 Chern 部门有界性继承前序。普遍 cone-cover 和 Picard-one core 的 ample 次数界均未证明；该结果是另一条件性全局归结。 |

## 第五批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [metric potential 去奇点](work/metric-potential-removal.md) | canonical volume 与 Skoda 使任意 single-valued metric potential 属于所有有限 \(L^p\)；RCD cutoff 给其正 harmonic remainder 的奇异 Riesz measure 以 \(r^{5/2}\) 上界，排除二维奇异集上的质量，故势自动 Lipschitz。 | 不需另给增长或下界。仍须有实际 canonical 解析实现及一个定义在整个局部 regular part 上的单值势。 |
| [局部势与二周期](work/metric-local-potential-class.md) | 有限 quotient cover 上的正 current 延拓供应单值势。canonical 三维空间除有限点外为 quotient；剩余各点的势存在性等价于普通局部二周期类 \([\omega_\infty]\) 消失。因此 quotient-only 实际解析实现自动 Kähler。 | 当时剩余的有限类已由第六批消除。resolved conifold 仍排除仅凭 semismallness、有限质量或 canonical volume 的推断；新证明使用 actual completion。 |
| [edge lift 的临界点](work/metric-edge-critical-lift.md) | Li 的实际 complete Ricci-flat \(\mathbf C^3\) 中，逼近 cone axis 的 holomorphic 函数必有缩入顶点的临界点；即使不指定 axial marking，也不存在穿过该区域的统一 metric-comparable product。 | 限制所提议的乘积生产步骤，不否定解析实现或紧 CY 有限性。相对解算器仍需 commutator 与 Bergman-field 控制，并须容许临界纤维。 |
| [携带满 monodromy 的 thin end](work/metric-period-thin-part.md) | 对 \(g\ge2\)，symplectic arithmetic quotient 任意深的一个连通 thin collar 已携带满基本群；\(g\ge3\) 时包含映射给基本群同构。 | full monodromy 本身不能供应 period-thick point。例子只排除 topology／Margulis 捷径，没有构造实际 horizontal CY period map 或 metric selector 的反例。 |

## 第四批结果

| 论证 | 当前结果与用途 | 保留条件与来源边界 |
| --- | --- | --- |
| [regular 一周期与 gap](work/metric-regular-period-gap.md) | Sun–Wang–Zhang 的 local homology 与 small-loop decomposition 配合 Pan–Wei、Sormani–Wei，给紧极限 regular locus 的 \(H_1(-,\mathbf R)=0\)，从而给 \(\lambda_1^{(1)}\ge\lambda(D)>0\)，不再需要解析实现。 | 限于当前 Ricci-flat、非塌缩、\(b_1=0\) 部门。2025 普通 preprint 的所用定理按原范围采用；其一个未使用的 Kummer remark 错误已单独隔离，未据此扩大权威性。 |
| [实际解析正则性与局部势](work/metric-analytic-regularity.md) | actual normal complex 解析实现下，度量与解析 regular locus 相同；光滑实际解析极限自动 Kähler。奇异点若有双侧有界局部 metric potential，则其自动 Lipschitz，PH overlap 自动相容，经 Richberg smoothing 得全局 Kähler。 | 该充分条件由第五、六批供应；原 regularity 与 gluing 论证保持独立。不从有限正 current 质量直接推断 scalar potential。 |
| [不依赖 Kähler 的 coherent 消失](work/metric-analytic-cohomology.md) | 有限 Čech cocycle 通过全局截断 scalar data 传至 \(X_i\)，其 closedness error 在所有有限 \(L^p\) 中趋零；Dirac 修正给 bounded primitive，经 normal extension 分裂原 cocycle。故 \(H^1(Y,\mathcal O)=H^2(Y,\mathcal O)=0\)，且 \(\operatorname{Pic}(Y)\simeq H^2(Y,\mathbf Z)\)。 | 不需 Y 为 Kähler 或给定 degeneration family；依赖上行普通 topology 输入。整类可提升为 holomorphic line bundle，不等于存在正类。 |
| [实际 edge product](work/metric-edge-product.md) | 实际 \(\Delta\times V_i\) 的 transverse surface gap 经 product Hilbert complex 给三维 full Neumann gap；同一复结构上的统一 metric／weight comparison 即可转移解算器，不需要导数界。另有横向 \(O(\varepsilon^2)\) 质量控制。 | 必须有实际 biholomorphic product 或另一横向能量机制。GH splitting 本身不提供这些数据，Bergman peak 排除不必要的全边界高阶控制捷径。 |
| [全局 period escape](work/metric-period-escape.md) | 非 rigid、局部完备的 quasi-projective CY family 不能整个落在具有 finite-étale bounded cover 的单一 period chart；全局 virtually-unipotent monodromy 迫使常值。generic derived Mumford–Tate 为满 symplectic 时，单一 proper rational parabolic 也被排除。 | 未证明整个变形类的不可避免 metric collapse 会导致任何一种 containment；多 cusp、变化的 flag、较小 Mumford–Tate 群和 rigid 部门保留。 |

## 第三批结果

| 论证 | 当前结果与用途 | 保留条件 |
| --- | --- | --- |
| [实际解析极限的 canonical 结构](work/metric-canonical-realization.md) | 平行体积形式的有限质量延拓给 canonical、\(K_Y\simeq\mathcal O_Y\)；基本群满射给 \(b_1(Y)=0\)。若实际实现为 Kähler，则 \(H^1(Y,\mathcal O)=H^2(Y,\mathcal O)=0\)，并自动射影；Kähler 解消的 irregularity 为零。 | 兼容 regular 复结构的实际 normal 解析实现仍是输入，Kähler 条件不由局部复坐标自动获得。 |
| [形式修正](work/metric-form-correction.md) | Dirac iteration 与 Cheeger–Naber regularity-scale 估计给 \(\|\beta_i\|_\infty\to0\) 及 \(L^q\)-小 curvature correction，\(1<q<4\)。 | 原先通过实际 Kähler 实现取得 gap 的证明完整保留；第四批提供不依赖实现的另一输入。仍不声称普遍 Riesz 界。 |
| [holomorphic section 与 nef 选择](work/metric-holomorphic-selector.md) | critical \(L^3\) 吸收、Nakano 不等式与大 regular core 正性给线丛值 \((0,1)\) gap；把射影坐标截面一致小量修正为无共同零点的 holomorphic 截面，直接在原 \(X_i\) 上得到 \(0<L_i^3\le C\)。 | 任意 Picard 数，原模型 nef gap 已在这组假设下闭合。常数可依赖一条子序列的单个极限；普遍实现和统一直径仍缺。 |
| [harmonic map 传递](work/metric-harmonic-map-transfer.md) | harmonic chart lift、受控 partition 与 tubular projection 保持同一整同伦类，同时给 Hessian \(L^q\)、\(q<4\)，及 \(\alpha_i^{0,2}\to0\) 于 \(W^{1,p}\)、\(p<4\)。 | 独立的更强正则性结果；Dirac 主路线不需要对 type error 求导，也不把 harmonic lift 当作 holomorphic。 |
| [局部 Neumann collar](work/metric-local-neumann.md) | 在实际光滑、严格 pseudoconvex conic collar 下，边界 subellipticity 与顶点无质量集中给完整 Neumann graph-domain 的统一 \(\bar\partial\) 解算器，并产生逼近锥函数的实际 holomorphic 函数。 | 光滑 link／受控 collar 是实质条件。一般 singular-link 锥不在此定理内；flat torus 去球例子说明仅 compact-test coercivity 不够。 |
| [bubble 上同调](work/metric-bubble-cohomology.md) | semismall affine contraction 给 \(H^k(B,\mathbf Q)=0\)、\(k>3\)，及 \(H_c^k=0\)、\(k<3\)。另有实际 smooth conical end 时，\(L^2\) harmonic forms 除三次外全消失。 | 收缩的生产仍限于已有秩一 bubble 部门；GH 锥逼近不替代实际 end 比较。 |
| [全类不可避免的 collapse](work/metric-class-collapse.md) | 最优归一化直径无界等价于所选变形类中**所有成员、所有点**的单位球体积一致趋零，也等价于类内最优第一 scalar eigenvalue 趋零。 | 给定精确量词的替代目标，未生产统一 thick point。任意秩时可同时优化复结构与单位体积 Kähler 类。 |

## 第二批结果

| 路线 | 当前最强结果 | 适用范围与缺口 |
| --- | --- | --- |
| [Kähler 解析极限](work/metric-kahler-limit.md) | 秩一归一化 Ricci-flat 序列的直径有界，且一个紧 GH 极限具有实际 compact normal Kähler 解析实现时，原始次数有界。有限 Čech cocycle 的有理修正制造正周期整二类，再用 Lipschitz classifying map 传递。 | 不需极限射影、\(H^2(Y,\mathcal O_Y)=0\)、整极限度量或孤立奇异集。辅助 Kähler 势的全局相容性仍是输入；一般实际解析／Kähler 实现和统一直径选择未给出。 |
| [缩小尺度的 bubble](work/metric-bubble-algebraization.md) | 任意上述秩一序列的光滑、完备、非紧 shrinking bubble 满足 \([\Omega^2]=c_2(B)=0\) 于实四次上同调，且无紧复曲面。Sun–Zhang 新定理遂给到 affine 三维簇的 semismall projective crepant 收缩；目标奇点孤立时为 small。 | 无需原始次数趋于无穷。只约束实际光滑完备 bubble；非紧例外除子仍可存在，不能替代原紧极限的实际邻域。新论文的局部 Hörmander 估计仍为 Question 5.1。 |
| [高秩整类与 nef 障碍](work/metric-integral-nef-obstruction.md) | 统一有界代表的整类消灭所有归一化面积低于固定阈值的曲线；已有无谱隙 \(L^2\) type correction 与 trace 保持。 | 当时缺少的 \(L^3\) 与原模型 nefness 现由第三批在实际 Kähler 实现假设下闭合。小面积负见证仍是另一未完成路线，原数值 concentration 例子的限定范围保留。 |

## 首批结果

| 路线 | 当前最强结果 | 适用范围与缺口 |
| --- | --- | --- |
| [实际收缩](work/nef-rank-reduction.md) | 每个非 fibered 光滑成员经至多 \(\rho(X)-1\) 次实际收缩，得到 canonical Gorenstein、\(K\simeq\mathcal O\)、\(H^1=H^2=0\) 的目标，其每个非零有理 nef 类都是 ample。目标上任何 ample Cartier 除子 \(A\) 原值拉回：\(\eta(X)\le A^3\)。 | 目标无需 terminal 或 Q-factorial。若原 nef cone 有有理极端射线，则得到 fibration 或 Picard-one canonical 目标。尚未统一界定所选目标的整 ample 次数；高秩目标可能只有无理 nef 边界。 |
| [射影度量极限](work/metric-projective-limit.md) | 秩一、单位 Kähler 体积且直径有界的 Ricci-flat 序列，若一个紧 GH 极限有连续映射到射影空间，在 regular 部分 holomorphic 且某点微分非零，则原始次数有界。实际 normal projective 解析实现自动满足这一条件，允许奇异曲线。 | 原定理保留；其 map-transfer lemma 支撑后续扩展。高 Picard 数已在第三批的实际 Kähler 实现假设下覆盖，一般实现和统一直径仍缺。 |
| [primitive transition](work/primitive-transition-reduction.md) | 明确 Gross 全局归结中的 transported polarization 指标条件；构造任意 \(m\) 的局部 smoothing，其四维总空间 terminal Gorenstein、中心 canonical Gorenstein，而所给 Weil 除子的 Cartier 指标恰为 \(m\)。 | 证明仅靠这些局部奇点条件不能界定指标。例子为 affine，未实现任意 \(m\) 的紧 CY，也未否定固定 seed 优化后的指标界。有限过渡深度仍需有限分支。 |
| [自由商提升](work/quotient-lift-obstruction.md) | 在继承群阶界和有限 \(H^3\) 作用后，用实际自由作用的 \(H^1_{\rm free}(G,\ker\rho_3)\) 表达剩余共轭问题；只需有限有理多面锥捕获自由有限群的不变 ample 类，就可推出有限实际共轭类。 | 允许 \(H^3\) 作用不忠实；抽象群 cocycle 不替代实际自由自同构。尚未对一般源建立所需几何捕获性质，也未生产普遍有界源。 |

给定 numerical semiampleness 使“fibered”等价于存在非零有理 nef 零立方类，因此该部门可进入既有 fibered 有界性。Nikulin 修订版的 \(\rho>40\) 结论只给 small extremal ray 或**实** nef 零立方类，不能删除无理残余。即使所有 Picard 数都已界定，光滑秩一的 \(\eta=H^3\) 问题仍完整保留。

第九批通过新的 cubic 算术把所有可达 core 的秩统一界为 18，第十一批改进为 16 并给 GIT semistability，第十三批再以 rational null-line 排除改进为 14。这些结论没有把 Nikulin 的实边界当作有理边界。每个非 fibered 光滑成员仍经实际收缩到该有限秩范围；只要能在这些 core 上选出统一有界立方的 ample Cartier 类，就能原值拉回并用 \(\eta\) 桥梁。homogeneous cubic-one level 部门现已归入 Klein；一般次数生产仍未完成。

## 全局目标的条件性归结

现在对**任意 Picard 数**，以下两项已经足够：每个精确变形类选择一个单位体积 Ricci-flat 代表，使其直径统一有界；这些代表的每个序列都有一条子序列，其紧 GH 极限具有与 regular 复结构兼容、拓扑相同的 compact normal complex 解析实现。第六批的[自动 Kähler 定理](work/metric-small-model-descent.md)供应旧 section-lift 证明所需的 Kähler 条件。

若 \(\eta\) 在所选代表上无界，取 \(\eta(X_i)\to\infty\)。一条具有上述极限的子序列上，[section-lift 定理](work/metric-holomorphic-selector.md)给

\[
L_i\text{ globally generated},\qquad
0<\eta(X_i)\le L_i^3
=\int_{X_i}(F_i^*\omega_{\rm FS})^3\le C,
\]

产生矛盾。极限的 embedding、截面数和分析常数不需跨所有极限统一；只需对这一个极限固定。通过继承的 \(\eta\) 桥梁即得精确变形有限性。

这是一条已经完成内部选择步骤的条件性归结。没有证明每个序列自动满足实际解析实现，也没有证明每类可选择统一有界直径。Kähler 性、small nef chamber、Picard 数、原始极化分母与只在另一双有理模型上得到 nef 类，已不再是这组度量假设之下的额外缺口。第二批的秩一 Čech 论证仍是独立的正整周期机制，不必为了本批新路线而重证。

第四至六批使这条归结完整通过解析实现到 Kähler 的接口。新的小模型并不改变原极限：它用于检测一个假想非零局部类，而 projective map 的 Lipschitz 延拓与 actual completion 相矛盾，迫使该类消失。此证明不借用第四批 realization-free one-form gap；随后可以直接接第三批独立的 Kähler canonical／projective 及 section-lift 链，避免把主条件性结论依赖于 SWZ 的普通 topology 输入。光滑 link 的 flow 证明作为独立局部机制保留。

第七批关闭了两组不需另给解析实现的部门：有界直径且所有极限奇点都有 smooth tangent link 的集合，以及有界直径且归一化 \(L^1\) 曲率足够小的集合。因此，一条假想有界直径的 \(\eta\)-无界序列，其每个 GH 极限都须有非平坦 regular metric，并至少有一个所有 tangent link 都奇异的点。即使该点的 flat quotient edge tangent 已唯一，一般实际邻域仍未生产。

若采用第四批所记录的 ordinary topology 输入，可以进一步把上述解析实现条件替换为[单个全局满秩 projective map](work/metric-full-rank-map.md)的存在。非单射与 regular ramification 不增加障碍：critical set 只有零体积，故仍可选取有一致正性的任意大 regular core。这里不把该 critical set 当作 capacity-zero；capacity removal 仍只作用于 metric singular set。

两条路线的依赖可按下图读取；“待生产”的节点仍是条件，并非已得结论。

```mermaid
flowchart TD
    D[待生产：全类统一直径代表] --> B[非塌缩紧 GH 子序列]
    B --> A[待生产：实际 normal 解析实现]
    A --> K[自动 Kähler 与 projective]
    K --> S[原模型有界 nef-big 选择]
    B --> F[更弱替代：全局满秩 projective map]
    F --> T[满秩 map 选择定理]
    G[SWZ 输入依赖的 one-form gap] --> T
    T --> S
    B --> P[更弱替代：local L2 primitives]
    P --> Q[实际 approximate polarization 与 cone peak]
    G --> Q
    Q --> S
    S --> R[继承 eta 桥梁：有限变形类]
```

图中上路的 Kähler 选择证明独立于 SWZ；两条下路用更弱的几何条件交换该额外普通文献依赖。第十二批的 local-primitive 路线没有先生产解析实现或满秩 map，而是直接在光滑 approximant 上生产截面。重启时先完整读取 ENTRY，再按所选路线读取对应主证明，避免重新投入已闭合的局部势、nefness 或分歧处理。

第九批给下路两种替代输入。任意秩时，一个在 regular locus 上 generic rank 三的全局 meromorphic map，只要其 projective gradient 属于强 \(L^6\)，就自动延拓成图中的连续 map。秩一时，一个实际无限阶拓扑线丛更已足够；不需要从它生产 holomorphic map。后一条证明没有证明一般 RCD de Rham 与 topological cohomology 的比较，也没有证明所需线丛必然存在。

第十一批把秩一分支进一步降为 local weak \(L^2\) primitives，第十二批完成同一条件下的任意秩 selector。sheaf 证明只比较为此构造的弱形式复形与 Čech 二类，没有建立任意 RCD 外微分复形的拓扑比较；arithmetic approximation 后的 line bundles 也不是直接当作 nef。若 \(\eta\) 发散，选择其增长超过 common tensor power 的立方，再用 pointed peak 反驳这些幂次的共同零点，才完成选择。另一条四周期分支已从 compatible continuous limit retraction 生产 interior quantitative projection；它仍等待奇异层的实际 boundary geometry。

## 后续方向

1. **实际 local \(L^2\) primitive 的生产。** 第十二批已把这一条件接到任意秩 \(\eta\) 上界。第十三批已经生产 selected shrinking scales 上的 critical \(L^4\) approximate primitive，并以 maximal-complex heat 给真正 weak homotopy；现在该 heat 路线缺的是 harmonic projection 消失及有限 negative spectral moment。EH residue 表明 norm 小量、constant trace、volume contraction 和单次外运周期都不够。一个 actual ADE family 的 period equation 可排除相应累积，但 exact relative structure 与 cycle trace 尚未生产。global meromorphic map 加强 \(L^6\) energy、boundary-projection 四周期仍是替代；exact-cone solver 尚未实现到一般 varying domain。Sun–Zhang Q5.1 未解决。
2. **排除整个变形类的不可避免 collapse。** 每类某个代表的一个单位球足够 thick 即可给直径界。thin-end 排除 monodromy-only 捷径，实际 thin CY 子族又排除仅靠 horizontality、geometric origin 或准射影基的推断。下一步须使用完整变形空间的自由度或另一种 metric 选择机制；rigid 类仍保留。不能把任何固定子族的退化当作全类最优代表不存在的证据。
3. **有限秩 core 上的全局代数生产。** \(\rho(Z)\le14\)、semistability、Davenport goodness 及高秩 Gauss nondefectivity 已有推导；ordinary dual count 已有 conditional replacement，下一算术接口是任意 rational restriction、exceptional contact fiber 和 binary pure-cube second moment 等完整前提，不能省略正确实分支。connected cubic symmetry 的 arithmetic quotient 已 compact；若其 cubic-one level quotient 也 compact，高秩部门即为 Klein，但一般 level 的覆盖仍缺。Picard-one 原始 degree 仍完整保留。rigid bubble 限制尚未排除所有剩余模型；noncanonical quotient selector 是另一已闭合结构部门，其普遍生产没有依据。固定 seed、自由商与 categorical realization 可保持平行，不进行逐个拼接格式或旗族验证。

## 记录范围

前八批提交为 `7b18134`、`bf30fb1`、`7965167`、`1025a93`、`ede715d`、`7deece5`、`ac4b66d`、`3b93b1c`，均已同步；前次暂停交接为 `a328526`。第九批为 `3bd3cc5`，第十批为 `a51eb7b`，第十一批为 `4d0dc18`，第十二批五篇为 `1649b66`，均已同步。第十三批为本页、[来源记录](source.md)及上述十二篇新记录；既有 work 记录保持原文和适用条件。只对新记录做文件与链接检查，不追加独立数学审计；普通来源和已发现具体错误的边界继续保留。

## 前次暂停与恢复

Owner 曾指定周额度降至约 1% 时收尾当前自然批次、暂停目标并检查子智能体。前次暂停时账户接口报七日窗口已用 99%、剩余约 1%；第八批已完成，当时研究按该资源限制收尾。暂停后再次检查确认所有子智能体均为 completed，没有未收回的研究分支。

Owner 随后已显式恢复 active goal。2026-11-01 22:55 UTC 恢复时完整重读 ENTRY，并确认本单元工作树干净；当前继续探索，不再沿用上次暂停状态。新一轮同时推进拓扑线丛传递、局部弱正性／紧支撑修正、受控四周期及 canonical core 的三次型算术。

恢复时完整重读 ENTRY，并从本页的两条选择路线和后续方向继续。主命题仍未解决；主要未生产的对象是全类统一直径代表，以及一般极限的全局满秩 projective map 或实际解析实现。不要把 quota 暂停当作数学完成，也不要重复审计已保留的八批论证。其他研究单元的并行改动不属于本次提交。

## 当前推进

当前 active goal 继续推进；上次额度暂停已经由 Owner 的恢复指令结束。第十三批十二篇记录已完成并整合。supporting dual patch 上的 localized counting 已有一个新的 ordinary-count replacement，但其他明确前提仍缺，现有记录不声称 \(\rho\le9\)。一般 local primitive 的谱障碍／跨尺度周期、全类 diameter selector 和有限秩 core 的原始 ample degree 继续是目标；不重复审计已闭合的 approximate-polarization／peak 接口。其他研究单元的并行改动保持原状。
