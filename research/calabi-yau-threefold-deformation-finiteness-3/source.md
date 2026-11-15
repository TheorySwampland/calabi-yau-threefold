# 来源与论证归属

更新：2026-11-01。本单元按 [ENTRY.md](ENTRY.md) 启动；题面、输入权威性与完整入口均已读取。既有成果作为出发点保留，不另行重证；本批新推导尚待独立复核。

## 输入版本

| 来源 | 固定版本 | 本单元使用范围 |
| --- | --- | --- |
| [Physics Atlas 56](input/56-calabi-yau-threefold-deformation-finiteness.md) | `56822bf` | 光滑射影 strict CY 三维簇的无极化、精确光滑变形有限性；不允许用奇异过渡识别变形类。 |
| [Numerical Semiampleness of Nef Adjoint Divisors](input/openai/numerical-semiampleness/sections/introduction.tex) | 2026-10-03，`1581d4c` | Theorem `thm:main` 与 Corollary `cor:cy`：klt、数值平凡的有理对上，nef 有理 Cartier 除子在同一簇上有 semiample 数值代表。 |
| [Log abundance in characteristic zero](input/openai/log-abundance/sections/introduction.tex) | 2026-09-24，`1581d4c` | 在论文的普通有效边界假设下采用丰沛性；不把任意 nef 实类改写为有效边界。 |
| [Minimal models and Mori fibre spaces for generalized log canonical Q-pairs](input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) | 2026-09-24，`1581d4c` | 保留有理固定 b-data 与其存在性量词；不据此断言任意 MMP 终止、统一步数或统一 Cartier 指标。 |
| [前一单元状态](../calabi-yau-threefold-deformation-finiteness-2/status.md) | `a874b1c` | 保留最小整 nef-big 体积 \(\eta\) 的变形不变性及其与目标有限性的桥梁、已经完成的条件部门和失败机制。启动时该单元工作树与此固定提交无差异。 |
| [research-atlas-cache 接续尝试](https://github.com/ACACIA0047/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261028-remarked-lc-threshold/ATTEMPT.md) | `e2eebb6` | 已有实际 lc member、有限正阈值 sector 与受控 re-marking 结果；一般固定 seed 的最优 Chern cost 和跨双有理类覆盖仍未界定。由本机只读副本读取该固定提交。 |

三篇给定论文按 [input/README.md](input/README.md) 的权限直接采用。其他论文属于普通文献输入，其结论保留原始假设，不自动获得给定论文的权威性。

## 承接边界

本单元不把前序路线、待办或附加限制转为新任务要求。下列接口用于避免重复投入。

* [实 nef 边界](../calabi-yau-threefold-deformation-finiteness-2/work/real-nef-boundary.md)已经区分有理 semiampleness、有限实有效表示和 NQC。已有实际 irrational null ray 例子仍有 \(\eta=6\)，所以无理性本身不是无界性证据。
* [定量 positivity](../calabi-yau-threefold-deformation-finiteness-2/work/quantitative-positivity.md)已经分析给定 jet 方法的量词与缩放。秩一代入所得不等式是体积下界，不能转为需要的体积上界。
* [双有理有界性升级](../calabi-yau-threefold-deformation-finiteness-2/work/birational-upgrade.md)保留从 bounded birational representatives 到 bounded movable section ring 的结论；该路线在任意模型上仍有 nef chamber 问题。首批实际收缩路线可直接拉回 ample Cartier 除子；第三批度量路线在其实际 Kähler 极限假设下直接构造原模型的 globally generated 线丛。
* [有限覆盖下降](../calabi-yau-threefold-deformation-finiteness-2/work/finite-cover-descent.md)与[实际作用传播](../calabi-yau-threefold-deformation-finiteness-2/work/quotient-irrational-action.md)已经提供有界源的群阶界与实际共轭传播。有限数值作用不能自动替代有限几何作用。
* [度量选择](../calabi-yau-threefold-deformation-finiteness-2/work/metric-selector.md)给秩一归一化的四周期量化 \(\int_Z\omega^2\in d^{1/3}\mathbf Z\)，其中 \(d=H^3\)。[孤立端 exactness](../calabi-yau-threefold-deformation-finiteness-2/work/metric-isolated-end-exactness.md)的结果保留实际端 potential 与解析实现条件；一般曲线奇异集仍需新的周期提取机制。

## 首批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [实际收缩与 canonical core](work/nef-rank-reduction.md) | 给定 numerical semiampleness 加标准双有理事实，推出实际有限收缩至没有非零有理 nef 边界的 canonical 目标；目标 ample Cartier 体积原值拉回。另将 Nikulin 的有理／实边界结论用于高秩残余诊断。 |
| [primitive transition 与指标](work/primitive-transition-reduction.md) | 记录 Gross 的全局 reduction 的准确量词；构造局部 terminal Gorenstein 四维 smoothing 中无界的 transported Weil Cartier 指标。局部例子不构成紧 CY 反例。 |
| [商作用的提升障碍](work/quotient-lift-obstruction.md) | 在继承群阶界、周期作用与共轭传播后，用实际自由作用的 nonabelian cohomology 子集表达剩余提升问题；不把抽象群例子当作几何实现。 |
| [射影度量极限与原始次数](work/metric-projective-limit.md) | capacity 与 harmonic regularity 使实际极限上的连续、正秩 holomorphic projective map 成为 Lipschitz；向光滑近似传递整二类，给秩一原始次数界。实际射影解析极限无需孤立奇异集；统一直径与一般解析实现仍未给出。 |

## 第二批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [Kähler 解析极限与整周期](work/metric-kahler-limit.md) | 保留首批 capacity、坐标 Lipschitz 和 map-transfer；有限 good cover、局部 Kähler 势与 pluriharmonic 精确序列为标准来源。实常数 cocycle 的有理修正、bounded connection transgression 及正整 mixed period 是本批推导。实际紧 Kähler 解析实现已足够，不再另需射影性。 |
| [shrinking bubble 与 affine 收缩](work/metric-bubble-algebraization.md) | 在原四周期格上加入缩放因子 \(r_i^{-4}\)，不需 \(d_i\to\infty\) 即排除光滑完备 shrinking bubble 的紧复曲面；结合 Sun–Zhang 2026 普通文献定理，得到 semismall affine contraction。该文的局部 Hörmander Question 5.1 仍保留为缺口。 |
| [高秩整类的 nef 障碍](work/metric-integral-nef-obstruction.md) | 有界整代表消灭小面积曲线；Kähler identity 给无谱隙的 \(L^2\) type correction 与 trace 保持。原记录中的 \(L^3\) 条件现由第三批在实际 Kähler 实现假设下证明，并由 section lift 完成原模型 nefness；小面积负见证仍是未完成的另一机制。 |

## 第三批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [canonical 解析实现](work/metric-canonical-realization.md) | 首批 coordinate Lipschitz 与 capacity 为继承输入。平行体积形式的有限质量延拓、整数 discrepancy、Sormani–Wei 基本群满射及 rational-singularity 上同调，推出实际 Kähler 解析极限 canonical、strict、projective，及解消的 \(q=0\)。未生产实际实现。 |
| [Dirac 形式修正](work/metric-form-correction.md) | 利用实际实现和 differential extension 排除小 one-form eigenmode；weighted Dirac iteration 控制 \(\beta\) 的 sup norm，Cheeger–Naber 的逆 regularity-scale \(q<4\) 积分配合局部 first-order estimate 控制其导数。未把 scalar Riesz 或 generic 六维 Hodge–Betti 连续性当作定理。 |
| [holomorphic nef 选择](work/metric-holomorphic-selector.md) | twisted Weitzenböck、critical \(L^3\) 吸收和 Nakano inequality 给线丛值 gap；scalar section 的 Dirac iteration 只使用 bounded curvature trace。对同一 Hermitian bundle 的坐标截面作一致小修正，得到原光滑簇上的实际 globally generated nef-big 线丛及有界立方。任意 Picard 数均适用。 |
| [harmonic map 的高阶传递](work/metric-harmonic-map-transfer.md) | Honda harmonic lift、Mondino–Naber cutoff 和 Cheeger–Naber scalar Hessian 估计为来源输入；finite partition 与 tubular projection 保持整同伦类，给 \(W^{1,p}\)-小的 type error。是独立更强正则性，不是上述 Dirac 主证明的必需输入。 |
| [完整局部 Neumann domain](work/metric-local-neumann.md) | 精确 Hilbert-complex criterion 与 flat torus 去球反例区分 compact tests 和全 domain。实际严格 pseudoconvex conic collar 的 boundary compactness、顶点 Hardy cutoff 与 cone weight positivity 给条件性统一解算器。一般 singular-link 情形仍缺。 |
| [affine bubble 的完整上同调](work/metric-bubble-cohomology.md) | 在已有秩一 semismall affine algebraization 后，Leray 与 Artin vanishing 给普通 \(k>3\) 和紧支撑 \(k<3\) 消失。HHM 的 \(L^2\) 结论另要求实际 smooth conical end；未用 GH rate 替代该条件。 |
| [全类 collapse 与 selector](work/metric-class-collapse.md) | annular Bishop–Gromov 与双 tent Rayleigh 估计给精确 thick-point／scalar-eigenvalue 改写；Zhong–Yang 提供另一侧的特征值估计。没有用这个改写替代尚缺的统一几何存在定理。 |

## 第四批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [regular period 与独立 gap](work/metric-regular-period-gap.md) | 新采用 Sun–Wang–Zhang 的 local homology exponent、regular geodesic 与 small-loop decomposition，配合 Pan–Wei、Sormani–Wei 得 \(H_1(Z^{\rm reg},\mathbf R)=0\)。有界平行一形式的 primitive、capacity 去奇点及 Bochner／heat compactness 推出不依赖解析实现的 one-form gap。该普通 preprint 的未使用 Kummer remark 中存在错误，见下述来源边界。 |
| [解析 regularity 与 potential](work/metric-analytic-regularity.md) | 继承 canonical volume form 与 coordinate Lipschitz；光滑解析 chart 上的 eigenvalue 界和 weak CMA regularity 排除额外 metric-singular point。双侧有界 local potential 经 Honda、normal PH extension 和 Richberg smoothing 给全局 Kähler。未证明一般奇点 potential 的存在。 |
| [coherent cohomology 的实际传递](work/metric-analytic-cohomology.md) | 有限 Čech scalar data 全局截断后传至 approximant；\(\bar\partial^2=0\) 使 residual 只含一阶导数。新的 gap 与已证 Dirac 界给 bounded primitive，经 normal extension 分裂 cocycle，再由 analytic Serre duality 得 \(H^2(\mathcal O)=0\)。不假设奇异 smooth Dolbeault resolution 或 degeneration family。 |
| [实际 product edge](work/metric-edge-product.md) | Product complex Laplacian 来源给足够的 Hilbert-complex 谱结构。统一 metric／weight comparison 用右逆与范数比较传递，而非比较变动 adjoint 的系数。横向能量和 Bergman peak 计算刻画一般扰动尚缺的范围。 |
| [global period escape](work/metric-period-escape.md) | finite-étale cover 的 bounded-coordinate 论证、Deligne semisimplicity／fixed part 与 André monodromy normality 给两个全局排除。Khelifa 的 maximal-dimension bound 仅作为 equality-case 路线线索，不提供厚度。未把实际 collapse 连接到单一 bounded chart 或共同 parabolic flag。 |

### 新 topology 输入的范围

[Sun–Wang–Zhang, arXiv:2505.02630v1](https://arxiv.org/html/2505.02630v1) 是普通文献输入，不属于三个直接授权的稿件。本单元只使用 Theorem 1.1、Lemmas 2.5、3.6 的原量词，并没有独立重证它们。Remark 4.3、式 (4.11) 关于标准 Kummer quotient regular locus 的非零实 \(H^1\) 断言错误：自由 double cover 上 \(H^1\simeq\mathbf R^4\)，involution 为 \(-1\)，故 invariant part 为零。该错误已核对 PDF 与 HTML，并与所用三个陈述分开保留；不使用该 remark 或把 Corollary 1.5 的 positive Ricci 条件移用于 Ricci-flat。

第四批 coherent 消失继承这一普通 topology 输入。第三批通过 actual Kähler realization 得 one-form gap 的原证明仍保持独立，当前没有以新来源替换或重写它。

## 第五批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [metric potential 去奇点](work/metric-potential-removal.md) | normal psh extension、Skoda、canonical volume、Honda Poisson 解与 RCD test cutoff 为普通来源输入。正 harmonic remainder 的截断、Riesz measure 的 \(r^{5/2}\) 估计及二维支持消失为本批推导，给任意已存在单值势的 Lipschitz 正则性。未构造一般局部势。 |
| [局部势与二周期](work/metric-local-potential-class.md) | Harvey–Polking 延拓在有限 quotient cover 上给正 closed current，再经普通局部 \(dd^c\)-lemma 与平均供应势。canonical 三维空间 quotient-in-codimension-two、CM punctured-neighborhood \(H^1(\mathcal O)=0\)、PH 精确序列及 quotient locus 的二次 restriction 共同给有限二周期归结。resolved conifold 的非零局部类保留实际 completion 恢复曲线的限制。 |
| [edge lift 临界点](work/metric-edge-critical-lift.md) | Li 的 complete metric、distance comparison 与明确 GH comparison map 为已发表来源输入。代换 \(x=\sqrt R\,y\)、Cauchy estimate 与非退化临界点稳定性证明任何 axial lift 必有临界点；flat quotient cover 的一阶不变性进一步排除未标记的统一 product comparison。相对算子的 commutator 公式只是条件性替代。 |
| [thin end 与 monodromy](work/metric-period-thin-part.md) | Borel–Serre bordification、Tits building 的 homotopy type 与有限体积为标准来源输入。任意 thick part 的紧性使深 boundary collar 一致 thin，而其 upstairs boundary 的连通／单连通给满基本群／基本群同构。未把连续图像视为实际 horizontal VHS。 |

第五批继承第四批的实际解析正则性与 coherent 输入，并保留其普通 topology 来源边界。potential-removal note 在本单元保存；前一单元只作为旧 isolated-end 结果的只读来源。

## 第六批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [局部类与小解析模型](work/metric-small-model-descent.md) | Flenner 的 2-rational analytic class-group 定理供应实际实 Weil class；Fujino 的 analytic small Q-factorialization、big klt ample model 与实线性拉回关系供应同类的相对 projective curvature。新增的 subharmonic \(L^8\) 去奇点先控制 relative potential，再经 CLN、Chern–Lu 控制 projective map；actual completion 迫使例外纤维为一点。故实际 normal complex 实现自动 Kähler。完整生产链只用解析范畴；结论尚待独立复核。 |
| [smooth-link 的 bounded-form exactness](work/metric-smooth-link-period.md) | Colding–Minicozzi 的 smooth-link tangent uniqueness 与 Einstein regularity 给全尺度光滑 annulus；Jiang–Li–Zhang heat bounds 供应单个实际 heat potential。cone harmonic classification、其 level flow 的 Jacobian 收缩与全局周期追踪为新推导。没有把 GH 接近当作已知拓扑标记。 |
| [critical-fiber 的 horizontal solver](work/metric-critical-fiber-solver.md) | Demailly 的 complete auxiliary metric／incomplete measurement metric 定理与半正 generalized inverse estimate 为来源输入。\(K_D^{-1}\) 消除 Ricci 项，\(aTT^*\) 对 \(Tb\) 的逆曲率代价直接受 \(a^{-1}|b|^2\) 控制，为本批数据特定的估计。proper map 仍须实际给定。 |
| [Li 模型的 full solver](work/metric-li-critical-solver.md) | Li 已发表 metric 的完整势与 correction bounds 给缩放域上的有界 oscillation；实际 pseudoconvex boundary 加 Bochner–Kodaira 产生 full graph-domain gap。显式有限二重投影与 fifth-batch 无乘积结果对照，保留模型范围。 |
| [horizontal thin CY 子族](work/metric-thin-horizontal-vhs.md) | 采用有适当 level 的 lattice-polarized K3 moduli 及标准 Borcea–Voisin construction。Minkowski、短椭圆向量、整 transvection 与 \(q_*b^*\) 的精确范数因子 \(2\) 给整个实际子族一致 thin。没有完整变形类量词，也没有 metric diameter 推论。 |
| [core 的 Chern cone obstruction](work/core-chern-cone.md) | 保留前序 rational Chern-null boundedness，不重新声称关闭该部门。RR 给 intrinsic invariant Chern functional；big-nef local rational polyhedrality 与归一化 cubic 比值给非零 functional 的 cone-cover 排除。Oguiso–Sakurai 的实际 Klein core 用 invariant theta descent 得显式 cube \(294\)。 |

自动 Kähler 证明不使用第四批的 SWZ local topology 或 realization-free one-form gap。它可以直接接第三批独立的 actual Kähler realization、canonical/projective 与 section-lift 链；因此该条最强条件性有限性归结不因第四批新 topology 来源而增加依赖。一般实际解析实现和全类直径选择仍未证明。

## 第七批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [smooth-link realization](work/metric-smooth-link-realization.md) | 实际无极化局部 normal 解析结构已经由 Zhang 的 Theorem 1.1 与 §3 给出，本批不冒称为新定理。有限奇点、全局 chart gluing、已证 local period/potential 与任意秩 selector 的组合为本批应用。独立 Andreotti–Siu completion criterion 单独标为新推导，不作为 source-led 主结论的依赖。 |
| [small-curvature sector](work/metric-small-curvature-sector.md) | Chen–Donaldson Proposition 7、Jiang–Naber \(L^2\) 界及原始秩一 Chern-energy gap 保持前序归属。任意秩 selector 将 \(L^1\)-flat contradiction 提升为一个低曲率有界部门；regular core 上的 \(L^1\) 连续性与非平坦残余为新推导。 |
| [edge tangent uniqueness](work/metric-edge-tangent-uniqueness.md) | Liu–Székelyhidi 的无极化 holomorphic spectrum rigidity、Ketterer 的 cone/Obata rigidity 与 Huang–Ozuch 的维数六 split-cone 定理为普通来源输入。本批组合 degree-one 函数与 line splitting，得到 metric 唯一性，未构造实际邻域。 |
| [CR collar production](work/metric-cr-collar-production.md) | Tanaka 的 middle-degree subelliptic estimate 与 Green operator、Meng–Yau 的 CM boundary-cohomology 消失、Wang 的 Kähler harmonic extension 为来源输入。任意收敛 collar 序列上的 uniform boundary correction 和整个填充中的有界函数生产为本批组合；内部 point separation 不在结论内。 |
| [selector variation](work/metric-selector-variation.md) | Cheeger–Gromov F-structure 与 \(\chi\ne0\) 给 thick point，再与 Ricci volume comparison 得 fixed-volume curvature cost。Dai–Wang–Wei 的 Ricci-flat tangent 与 El Soufi–Ilias 的 eigenvalue variation 给 projected stress equation；旧 exact local Killing 与 diameter-normalized escape 保留原归属。 |
| [rigid transition isolation](work/rigid-transition-isolation.md) | Hashizume–Hattori 的 polarized separatedness 是关键普通输入；rigidity 的 isotriviality、finite polarized automorphism cover 与 Gorenstein family base-change 接通其假设。Picard-one contraction obstruction 给双向 transition 隔离，不转为 rigid 类非存在性。 |

## 第八批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [full-rank map criterion](work/metric-full-rank-map.md) | 保留 map-transfer、Dirac correction 与 section-lift；用第四批依赖 SWZ 的 alternative one-form gap 替换 actual-realization gap。新接口检验是 rank-three locus 的补集零体积，足够选择任意大 positive core，无需 map 单射、完整解析结构或 ramification capacity-zero。这条推广保留该普通 topology 输入的明确 caveat。 |
| [concave-end criterion](work/metric-concave-end-criterion.md) | Schur complement 与标量凸重参数把 tangential Levi positivity 提升为 strict psh；相容 normal 1-convex completion 经 Remmert reduction 与 bounded-function removal 给 one-point filling。AS 输入保持原范围；rank-two flat product 例子仅排除弱化，不是实际 one-point GH 反例。 |

没有把第八批的额外 SWZ 依赖追溯加入第六批自动 Kähler 定理或第三批 actual-Kähler selector。两条选择路线分开保留：较强几何前提有独立 gap 证明；较弱 full-rank map 前提使用较新的普通 topology 输入。

## 第九批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [core cubic rank](work/core-cubic-rank.md) | 继承 actual core 与 nef boundary cube-zero。完整 positivity component、Hodge normal form 的判别式论证给真正 Gårding hyperbolicity；Swarbrick Jones 的 weak approximation 在正确实边界 patch 上给 \(\rho\le18\)。Meyer、geometric factor rank 与 Browning–Heath-Brown localized count 给各细分约束。未把任意 rational cubic zero 视为 nef。 |
| [topological line selector](work/metric-topological-line-selector.md) | Sormani–Wei Theorem 1.4 的 fixed-limit finite kernel 给统一 torsion exponent；继承 one-form gap、scalar Sobolev 与 Dirac estimate。Coulomb frame 的有界 connection 与 Hopf lift 的 GH 紧性为新机制，阻止一个实际 infinite-order line bundle 的 transfer 变成 torsion。没有假设 general singular-cohomology classification 或 positivity。 |
| [critical meromorphic energy](work/metric-meromorphic-energy.md) | capacity-two cutoff 延拓 bounded Euclidean coordinates 及弱 extrinsic harmonic equation；Jiang–Li–Zhang scalar heat-gradient 与 fractional integration 给 resolvent 的 \(L^3\to L^6\)、\(L^4\to L^{12}\) gradient bound。新 small-drift bootstrap 在强临界 \(L^6\) 下获得连续／holomorphic extension；显式 weak-critical 例子标明边界。 |
| [radial Poisson weight](work/metric-radial-poisson-weight.md) | Ambrosio–Honda 的实际 Poisson convergence 与 CN Theorem 7.20 给值、梯度和 Hessian \(q<4\) 界；regular-core exhaustion 与 interpolation 生产 critical \(L^3\) Levi error。没有 endpoint \(L^4\)、点态正性或边界几何断言。 |
| [radial local coercivity](work/metric-radial-local-coercivity.md) | 继承 twisted Lichnerowicz／Nakano 输入；吸收 Levi error 得 compact-test gap。HB mixed equation 的 harmonic residual 与 single/joint graph-domain 区别显式保留；真正 supported closed data 通过 compact strict CY 的 scalar solution 得正确局部缩放，不用 one-form gap。 |
| [edge four-cycle carrier](work/metric-edge-four-cycle.md) | 相对 Leray–Serre、extension by zero、MV、coarea 与 fixed-boundary isotopy 为新组合。它允许 base \(H^2\) 留在 filling，而以 actual transverse four-fiber 补回四周期。JN neck decomposition 不被提升为实际 bundle；cap \(H_3\) 与 full-boundary PD 关系明确区分。 |
| [four-cycle obstruction](work/metric-four-cycle-obstruction.md) | 旧 stable systolic equality 保留归属；新的 CP3 connection metric 用固定 twistor bundle、体积归一化与 pullback comass 给四周期质量发散。该例无统一 Ricci lower bound，不能作为 CY 反例；各 width source 的适用范围在原记录中逐项说明。 |

第九批的拓扑线丛与 meromorphic-energy 选择结论仍通过第四批普通 SWZ gap，继承其未使用错误 remark 的隔离说明。core-rank 论证、radial support correction 和几何四周期载体不增加这一依赖。所有新增推导按 ENTRY 保留待独立复核状态，没有另设复核任务。

## 第十批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [norm symmetry 与 Chern functional](work/core-norm-chern.md) | Fujita 的 ample section bound 与旧 core RR 给数值高度界；finite arithmetic Chern orbit、任意 Cartier lattice 上的 congruence-unit action 及完整 rank-three norm 的零 functional 结论为新推导。Klein classification 与 \(294\) 的 theta descent 界继承旧记录。 |
| [boundary projection carrier](work/metric-projection-four-cycle.md) | Poincaré–Lefschetz、coarea 和 Mayer–Vietoris 为标准工具；以全局 homology image 消失替代 filling 自身 cohomology 消失、prescribed-boundary relative smoothing，以及允许 critical fibers 的 cap 生产为新组合。Azagra 等的 scalar Lipschitz smoothing 作为补充来源；无需 uniform collar radius。 |

## 第十一批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [core cubic refinement](work/core-cubic-refinement.md) | Bernert 的 \(h\ge14\) fixed-box count 是普通来源；从其证明取得 arbitrary fixed smooth real patch 的定位为本批推导。新的 \(h\le13\)、\(\rho\le16\) 不以 BBGW 的单纯存在性替代 real density。 |
| [core cubic semistability](work/core-cubic-semistability.md) | Kempf 的 rational Hilbert–Mumford 与 Hasse–Minkowski 为输入；negative-weight dimension、fixed ternary fibration、有限坏素数及真实边界逼近组成新的 semistability 证明。 |
| [projection production](work/metric-projection-production.md) | Tietze／Dugundji 与 target tubular retraction 给 ANR 机制；finite distance partition transfer、exact collar repair 与同伦相容性为新组合。Hatcher 的 \(K(G,1)\) 与 Hopf class 说明精确的拓扑边界。 |
| [Čech class](work/metric-cech-class.md) | SWZ local degree-one 输入沿用原 caveat。弱形式 fine sheaf、unbounded scalar truncation 和 capacity Stokes 构成新桥梁。Valette 只用于具有指定 normal real-subanalytic metric model 的部门；Bruè–Deng–Semola 的 flow regularity 不供应所需 exponential moment。 |
| [cutoff capacity](work/metric-cutoff-capacity.md)、[fixed-domain iteration](work/metric-fixed-domain-iteration.md) | cutoff capacity、weighted compact counterexample、projection spectrum 与 fixed-domain Hilbert-space iteration 均给出直接计算。compact-test estimate 与 supported scalar solver 保留旧归属；没有从 strong convergence 推出 uniform inverse bound。 |
| [harmonic kernel jump](work/metric-harmonic-kernel-jump.md) | flat bundle family、Bessel harmonic function 与全部 flat harmonic modes 的 sharp buffer formula 为直接推导。Chiu 的 global subquadratic harmonic theorem 是独立普通输入，未推广为局部 GH extension theorem。 |
| [rigid bubble period](work/metric-rigid-bubble-period.md) | 原 rank-two period lattice 的固定 covolume 保留前序归属；其对实际 shrinking bubble 的 intersection／phase 限制为新推导。HHM 的实际 scattering-end 前提不变。Friedman 关系与 Beauville contraction 仅说明 target smoothing 不等于原 source deformation。 |

## 第十二批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [bounded transgression](work/metric-bounded-transgression.md) | Jiang–Naber 的 finite codimension-four Hausdorff measure 为普通输入；nested cutoff 的 critical Cap4 消失、带尾部截断的 refined-Kato Coulomb regularization 为新推导。原 one-form gap 只在后续统一定量界使用，保留 SWZ 来源边界。 |
| [Čech polarization](work/metric-cech-polarization.md) | 旧 integral map transfer、Dirac type correction、scalar Poisson 与 CN Hessian 界作为输入；有限 Čech span、bounded transgression 的 global \(\partial\bar\partial\) 修正、harmonic real approximation 及可自由指定增长的 integral diagonal 为新组合。没有用普通 singular \(H^2\) 替换 Čech class。 |
| [section gradient](work/metric-section-gradient.md) | 以 conjugate Dirac 作用于 \(\partial_Ls\)，把 bounded trace 和超临界 curvature \(L^p\) 变成 gradient bound；这是对 exactly polarized 情形的实际新估计，不直接套用 Donaldson–Sun 的旧 gradient proposition。 |
| [approximate selector](work/metric-approximate-polarization-selector.md) | Donaldson–Sun 的 Gaussian cutoff／有限 holonomy power 框架保持归属；新的 full-annulus \(L^p\) gauge、local correction estimate、section-gradient centre transfer 以及 arithmetic common-power contradiction 完成此条件下的任意秩选择。所有 fixed-scale cone errors 保留为预先选定的小量。 |
| [cone buffer extension](work/metric-cone-buffer-extension.md) | Sun–Zhang 的 weighted Bochner identity 与 Chiu 的 canonical harmonic/cutoff 域为输入；Reeb mode gap、支持在固定内球的径向公式、orthogonal mode summation 和 sharp constant 为直接推导。未把 exact-cone 解算器移用于任意 GH approximant。 |

## 第十三批归属

| 记录 | 归属与新增内容 |
| --- | --- |
| [null line](work/core-null-line.md)、[Gauss map](work/core-gauss-map.md) | Harari conjugate-singular-pair weak approximation 用于新的 rational binary section；完整 reduced tangent-kernel 论证给 arithmetic goodness。BBGW 在 Gauss 论证中只供应十变量 rational-zero 存在性，再用 Kollár 与 biduality 得 supporting dual patch；尚未声称该论文的完整局部化。 |
| [ordinary dual count](work/core-dual-count.md) | Pila 的 uniform affine estimate 为输入；新的 translated／congruence substitution 与 ordinary \((P_1,Q_1)\) branch 的 divisor-weight 计算保留 BBGW Proposition 10.9 envelope。其他 stratification 与 exponential-sum premises 明确保留，不把该计算当作 full localized theorem。 |
| [homogeneous core](work/core-semisimple-chern.md) | Borel–Harish-Chandra 的 arithmetic compactness／finite-covolume 与 Borel density 是普通输入；无 rational nef boundary 对 unipotent／split-torus 的排除、有限 Chern orbit 与 cubic-one level 的组合为新推导。Jordan determinant 的群表为来源，零 invariant covector 由显式权计算。Klein 分类及 \(294\) 继承旧记录。 |
| [shrinking primitive](work/metric-shrinking-primitive.md) | exact cone Euler one-form、JN finite singular measure／Cap4 与 regular smooth convergence 给新的 actual-scale \(L^4\) approximation；没有把慢 diagonal 当成 fixed-domain exactness。 |
| [heat homotopy](work/metric-heat-primitive.md)、[bolt residue](work/metric-radial-bolt-residue.md) | Brüning–Lesch 的 Hilbert-complex 框架指定实际 operator domain；finite-time identity 与 datum-specific negative moment 由 spectral calculus 推导。EH 源提供度量与 harmonic two-form，本批直接计算 trace、flow、terminal residue。Khasminskii 的 scalar gain 与 full two-form curvature operator 分开引用。 |
| [end period](work/metric-edge-period-escape.md)、[homologous curve](work/metric-homologous-vanishing-curve.md) | proper algebraic exhaustion 供应 topological collar，pair sequence 给 outward transport；EH 说明 regular-annulus loss。Rong–Zhang 的实际 conifold family／GH 收敛是来源，十六 local generators 的同一 global primitive class 与归一化面积为本批计算。 |
| [ALE period](work/metric-ale-period-transport.md) | actual cycle family 的 Stokes／fiber integration 直接给 period equation。Kronheimer period package 按 Nakajima 的可访问作者文本及所列 pins 使用，保留原稿访问边界。weak harmonic lift 沿用旧证明，codimension-four trace 反例另给显式计算。 |
| [noncanonical quotient](work/quotient-noncanonical-selector.md) | Jiang 的 noncanonical boundedness modulo flops 与 index theorem 为普通已发表输入；quotient rank-one section-ring 升级、faithful character 的 degree=index 及 ample pullback 是新组合。Fermat quintic 只证明部门非空。 |
| [derived cover obstruction](work/derived-cover-obstruction.md) | Lesieutre 原例的非 klt-log-CY 性与 Fujino–Gongyo 的 generically finite descent 为来源；一个 smooth blowup family 和覆盖修补排除为新应用。实际 derived CY pairs 只用于区分 derived／birational／deformation 层次。 |

## 普通文献

* Engel–Filipazzi–Greer–Mauri–Svaldi，[arXiv:2507.00973v1](https://arxiv.org/html/2507.00973v1)，Corollaries 1.2、8.3：fibered CY 三维簇的有界性。
* Nikulin，附 Shokurov appendix，[arXiv:alg-geom/9401010v2](https://arxiv.org/pdf/alg-geom/9401010v2)，1994-09-12，Theorems 4.3.1、4.3.1′：本批使用正文的阈值 40；摘要页仍有旧版本的 93。实 nef 零立方类不等于有理类，也不直接产生 fibration。
* Gross，[Primitive Calabi–Yau Threefolds](https://arxiv.org/abs/alg-geom/9512002)，§3：primitive deformation/degeneration 的全局方向及 transported polarization 的统一指标条件。精确范围与当前缺口见对应研究记录。
* Cheeger–Naber，[Regularity of Einstein manifolds and the codimension 4 conjecture](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf)，Theorem 1.4；Honda，[arXiv:1410.3296v5](https://arxiv.org/pdf/1410.3296v5)，Corollary 1.3、式 (1.4)：分别用于非塌缩 Einstein 极限的奇异集余维与弱调和函数的局部梯度控制。
* Tosatti，[Ricci-Flat Metrics on Calabi–Yau Manifolds](https://epubs.siam.org/doi/full/10.1137/25M1805515)，ICM 2026，§4.1–4.2：Theorem 4.1 固定复流形与上同调紧集；Theorem 4.5 处理固定流形上趋向 nef-big 类的序列。这些结论不供应跨所有变形类的统一直径或任意归一化极限的射影实现。
* Graf–Kirschner，[Finite quotients of three-dimensional complex tori](https://www.numdam.org/item/10.5802/aif.3326.pdf)，§3.1：奇异 Kähler 空间的局部势、pluriharmonic 精确序列及 smooth partition；Giesecke，[Simpliziale Zerlegung abzählbarer analytischer Räume](https://link.springer.com/article/10.1007/BF01111199)，Math. Z. 83 (1964)，177–213：复解析空间 triangulability。后者采用标准定理及检得的出版记录，原文全文访问受限；不需要 Lipschitz triangulation。
* Sun–Zhang，[On complete Ricci–flat Kähler manifolds, arXiv:2610.29891v1](https://arxiv.org/html/2610.29891v1)，2026-10-21，Theorem 1.1：Euclidean volume growth 下的 projective crepant affine algebraization；Theorems 2.4–2.5 与 Question 5.1 区分完备全局 weighted solvability 和尚未完成的局部接口。此为普通新文献，未提升为给定输入的特殊权威。
* Demailly，[Analytic Methods in Algebraic Geometry](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf)，(4.5)–(4.8)、§8.A：Kähler／Nakano identity 和 holomorphic Morse inequality。第三批 one-form 证明使用独立 Dirac argument，未直接套用 scalar Hessian 定理。
* Sormani–Wei，[Hausdorff convergence and universal covers](https://web.math.ucsb.edu/~wei/paper/Sormani-Wei2001.pdf)，Theorem 1.1：到 revised 基本群的满射；实际解析空间的局部可缩性将其识别为普通基本群。Höring–Peternell，[Minimal models for Kähler threefolds](https://math.univ-cotedazur.fr/u/hoering/articles/a21-kaehler-mmp.pdf)，Remark 2.3、§3 footnote 4：Kähler 解消与 rational singularity 的 degree-one cohomology 比较。
* Kebekus–Schnell，[Extending holomorphic forms from the regular locus of a complex space to a resolution of singularities](https://www.math.stonybrook.edu/~cschnell/pdf/papers/ratlExt.pdf)，§1.2、Corollary 1.8：top-form integrability criterion 与 rational complex space 上 differential extension。Claudon–Graf–Guenancia，[Numerical characterization of complex torus quotients](https://ems.press/content/serial-article-files/43584)，Corollary 3.12 证明：Kähler Bott–Chern 空间到 \(H^2\) 的像及 Kähler cone 的 openness；不在本单元套用其 torus uniformization 主定理。
* Cheeger–Naber 同上，§7.1 (7.7)–(7.8)：逆 Einstein regularity scale 的 \(q<4\) 可积性。Li–Yau，[On the parabolic kernel of the Schrödinger operator](https://doi.org/10.1007/BF02399203)，§3–5：所需 scalar heat／Sobolev 输入。Melrose，[The Atiyah–Patodi–Singer Index Theorem](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/melrose.pdf)，Proposition 8.27：twisted Dirac identity；degree-one 与 scalar-section 的具体估计在新记录中推导。
* Haslinger，[Complex analysis, the \(\bar\partial\)-Neumann problem, and Schrödinger operators](https://www.mat.univie.ac.at/~has/dbar/dbar1.pdf)，Propositions 4.7、4.12、Remark 4.13(c)；D'Angelo–Kohn，[Subelliptic Estimates and Finite Type](https://library.slmath.org/books/Book37/files/dangelo.pdf)，§3、§9：Neumann domain、density 和严格 pseudoconvex collar 的局部 \(1/2\)-subelliptic estimate。
* Beilinson–Bernstein–Deligne，[Faisceaux pervers](https://publications.ias.edu/sites/default/files/Faisceaux%20pervers.pdf)，§4.1：affine vanishing；Hausel–Hunsicker–Mazzeo，[arXiv:math/0207169v2](https://arxiv.org/pdf/math/0207169v2)，Theorem 1A、§2.1：实际 scattering end 的 \(L^2\) cohomology 与 metric comparison。Hang–Wang，[A remark on Zhong–Yang's eigenvalue estimate](https://math.nyu.edu/~fengbo/eigenvalue1.pdf)用于 scalar eigenvalue 的下界侧。
* Pan–Wei，[Semi-local simple connectedness of non-collapsing Ricci limit spaces, arXiv:1904.06877v2](https://arxiv.org/pdf/1904.06877v2)，Theorem A；Sun–Wang–Zhang，[On the local topology of non-collapsed Ricci bounded limit spaces, arXiv:2505.02630v1](https://arxiv.org/html/2505.02630v1)，2025-05-05，所用结论及具体未用错误见上节。采用 exponent 上界时取一个共同整倍数作 annihilator，不把任意上界数字直接当作群的 exponent。
* Błocki，[On the regularity of the complex Monge–Ampère operator](https://gamma.im.uj.edu.pl/~blocki/publ/rc.pdf)，Proposition 1.1、Theorem 2.6：光滑坐标球中弱 determinant 与 Bedford–Taylor 的一致性及高 Sobolev regularity 下的光滑性；Gigli–Violo，[Monotonicity formulas for harmonic functions in RCD(0,N) spaces](https://link.springer.com/article/10.1007/s12220-022-01131-7)，Proposition 2.10：局部 Sobolev-to-Lipschitz。
* Vâjâitu，[On embeddable 1-convex spaces](https://ir.library.osaka-u.ac.jp/repo/ouka/all/4263/1412ojm.pdf)，p. 289：normal space 上连续 PH 延拓；Smith，[Smoothing plurisubharmonic functions on complex spaces](https://doi.org/10.1007/BF01450730)，Theorem 3.1，及 Barlet，[How to use the cycle space in complex geometry](https://library.slmath.org/books/Book37/files/barlet.pdf)，§4：连续强 psh Kähler cocycle 的 smoothing。Guo–Song–Sturm，[arXiv:2609.28986v1](https://arxiv.org/html/2609.28986v1)，Definition 1.1、Theorem 1.1 预先假设 Kähler 空间和 bounded local potentials，不能反向供应本单元所缺数据。
* Ruppenthal–Samuelsson Kalm–Wulcan，[Explicit Serre duality on complex spaces, arXiv:1401.8093v2](https://arxiv.org/pdf/1401.8093v2)，§1、§7：analytic Serre duality 与 Čech 公式的标准来源。有限 scalar transfer 及 bounded cocycle splitting 为本批新推导。
* Chakrabarti，[arXiv:0911.3451v2](https://arxiv.org/pdf/0911.3451v2)，Theorem 1.1、§3；Chakrabarti–Shaw，[arXiv:0911.0103v2](https://arxiv.org/pdf/0911.0103v2)，Theorem 1.1 后的 weight 说明；Berger，[arXiv:1508.01749v1](https://arxiv.org/pdf/1508.01749v1)，Theorem 1.1：product Dolbeault complex 与谱分解，只用于实际同复结构的 product。
* Deligne，[Théorie de Hodge II](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf)，(4.1.2)、(4.1.3.3)、(4.2.6)；André，[Mumford–Tate groups of mixed Hodge structures and the theorem of the fixed part](https://www.numdam.org/item/CM_1992__82_1_1_0.pdf)，§5：全局 geometric VHS 的 semisimplicity、fixed part 和 monodromy normality。Khelifa，[arXiv:2412.07053v1](https://arxiv.org/html/2412.07053v1)，Theorem 1.5(b)：满 symplectic CY datum 的 global period-image 维数上界，未作为 metric selector。

* Berman–Guenancia，[arXiv:1304.2087v2](https://arxiv.org/pdf/1304.2087v2)，§1、printed p. 9：normal space 的 psh extension；Demailly–Kollár，[Semi-continuity of complex singularity exponents and Kähler–Einstein metrics on Fano orbifolds](https://www.numdam.org/item/ASENS_2001_4_34_4_525_0.pdf)，Property 1.4(8)：局部指数可积性。两者只用于已经存在的势。
* Björn，[Removable singularities for bounded p-harmonic and quasi(super)harmonic functions on metric spaces](https://www.acadsci.fi/mathematica/Vol31/bjorn.pdf)，Theorems 3.4、6.3；Peng–Zhang–Zhu，[arXiv:2212.09022v1](https://arxiv.org/pdf/2212.09022v1)，Definition 1.2、Theorem 1.3、Lemmas 2.2、2.5、3.4：capacity 去奇点、bounded-Laplacian cutoff、弱 Laplacian 相容性与 Weyl regularity。第五批不依赖 Green representation。
* Dinh–Sibony，[Introduction to the theory of currents](https://people.math.harvard.edu/~demarco/Math274/DinhSibony_Introduction.pdf)，Theorem 6.4.4、printed p. 59：精确使用其所列 Harvey–Polking positive-current extension；原始出版记录为 [Harvey–Polking, CPAM 28 (1975), 701–727](https://doi.org/10.1002/cpa.3160280603)，原文 theorem pin 未取得。Graf–Kirschner 同上，Lemma 5.8：analytic klt 空间 quotient-in-codimension-two。
* Ionel–Min-Oo，[Cohomogeneity one special Lagrangian 3-folds in the deformed and the resolved conifolds](https://math.mcmaster.ca/minoo/mypapers/IM2.pdf)，§3、(3.12)–(3.14)：resolved conifold Kähler form 的非零例外曲线周期。例子是实际 complete Ricci-flat metric，但 completion 与节点的拓扑不同，不满足当前解析实现假设。
* Yang Li，[A new complete Calabi–Yau metric on C³](https://doi.org/10.1007/s00222-019-00861-w)，Invent. Math. 217 (2019), 1–34，Theorem 1.1、Lemmas 5.1、5.3–5.4、Proposition 5.6、Theorem 6.6、Proposition 6.8、Corollary 6.9；Székelyhidi，[arXiv:1906.11107v1](https://arxiv.org/pdf/1906.11107v1)，§4.2 Step 1：实际 complete model 的 cone comparison 与 regular-locus smooth convergence。临界点稳定性结论为本批推导。
* Borel–Serre，[Corners and Arithmetic Groups](https://www.e-periodica.ch/cntmng?pid=com-001%3A1973%3A48%3A%3A32)，Comment. Math. Helv. 48 (1973), §§8–9：compact bordification 及 boundary-building homotopy。原文下载遇到验证限制；所用 boundary 连通性亦见 [Borel, Cohomology of arithmetic groups, p. 114](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/wallhomgroup.pdf)，高秩基本群结论亦见 [Weinberger, Variations on a Theme of Borel](https://math.uchicago.edu/~shmuel/VTBdraft.pdf#page=48)。保留访问边界，不将 building 商误当作实际 boundary 商。

* Flenner，[Divisorenklassengruppen quasihomogener Singularitäten](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0328/LOG_0014.pdf#page=18)，J. Reine Angew. Math. 328 (1981), 128–160，§6 Satz 6.1、printed p. 144：所用定理针对 2-rational complex space，无 isolated／algebraic／quasihomogeneous 附加假设。Park–Popa，[Hodge symmetry and Lefschetz theorems for singular varieties](https://people.math.harvard.edu/~mpopa/papers/HL.pdf)，Proposition 12.1、Lemma 15.14 为 Chern 解释和解析 coherent 接口的补充来源。
* Fujino，[Minimal model program for projective morphisms between complex analytic spaces, arXiv:2201.11315v1](https://arxiv.org/abs/2201.11315v1)，2022-01-27，Theorems 1.24、1.8(2)、Definitions 2.45–2.46、Lemmas 11.3、11.16：解析小 Q-factorialization 与 big klt ample model；使用基为小 Stein germ、compact set 为单点的原假设。该普通文献独立于三个直接授权稿件，不将其权威性提升到输入级。
* Rubinstein，[Smooth and singular Kähler–Einstein metrics](https://www.math.umd.edu/~yanir/Rubinstein%2C%20Smooth%20and%20singular%20Kahler--Einstein%20metrics%202014.pdf)，Proposition 7.2、(7.7)：Chern–Lu；Demailly，[Complex analytic and differential geometry](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf)，III.(3.3)、printed p. 146：CLN mixed mass。第六批以 \(L^8\) subharmonic removal 替代奇点处最大值或任意 bounded CMA smoothness 的假设。
* Colding–Minicozzi，[arXiv:1206.4929v1](https://arxiv.org/pdf/1206.4929v1)，Theorem 0.3、Theorem 0.16 后讨论与 §1.2–1.4；Jiang–Li–Zhang，[arXiv:1407.5289v2](https://arxiv.org/pdf/1407.5289v2)，Theorem 1.1、Corollary 1.1：smooth tangent link 的唯一性、光滑 annulus 与 RCD heat bounds。第六批没有套用 singular-link 版本。
* Demailly，[Complex analytic and differential geometry, 2012-06-21](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf)，VIII Theorems 5.2、6.1、6.5 及 (6.8)：半正 curvature cost、辅助 complete Kähler metric 与 scalar \(K^{-1}\) 转换；必须检查数据在 curvature image 内，不能对 kernel 直接赋零逆值。
* Alexeev–Engel，[arXiv:2505.22557v4](https://arxiv.org/html/2505.22557v4)，Theorem 4.7、Corollary 4.8、Lemma 4.16、Theorem 4.22；Rizov，[arXiv:math/0506120v2](https://arxiv.org/pdf/math/0506120v2)，Theorem 6.1.2、Lemma 6.1.3：所用 unimodular K3 lattice 的 chamber 与 finite-level algebraic family。Yoshikawa，[Astérisque 328 (2009), 355–389](https://www.numdam.org/item/AST_2009__328__355_0.pdf)，§3.1–3.3；Artebani–Boissière–Sarti，[§3、Theorem 3.1 后公式](https://sarti.pages.math.cnrs.fr/home/ABS_BV_mirrors_BHCR_arxiv.pdf)：BV resolution 及 Hodge number。此处构造一个方法反例，不进行格式逐项分类。
* Oguiso–Sakurai，[arXiv:math/9909175v1](https://arxiv.org/pdf/math/9909175v1)，Theorems (3.3)–(3.4)、Lemmas (4.2)–(4.3)：实际 Chern-null contraction 与 Klein target；Prendergast-Smith，[arXiv:1008.4467v1](https://arxiv.org/pdf/1008.4467v1)，Theorem 3.1：big-nef local rational polyhedrality，应用在光滑源后限制到 target pullback subspace；Kumar，[Lemma 3.8](https://kumar.math.unc.edu/papers/kumar52.pdf)：invariant theta power 的 finite-quotient descent。

* Junsheng Zhang，[On polynomial convergence to tangent cones for singular Kähler–Einstein metrics](https://doi.org/10.1515/crelle-2025-0044)，J. reine angew. Math. 826 (2025), 271–302；固定文本 [arXiv:2407.07382v1](https://arxiv.org/html/2407.07382v1)，Theorem 1.1、§3 Proposition 3.1 后：isolated quadratic-curvature 部门的实际无极化解析实现。没有套用额外要求 \(\mathcal C=W\) 的 polynomial-rate 结论。Andreotti–Siu，[Projective embedding of pseudoconcave spaces](https://www.numdam.org/article/ASNSP_1970_3_24_2_231_0.pdf)，§3 Proposition 3.2，明确保留 depth 至少三及 proper interval exhaustion。
* Chen–Donaldson，[arXiv:1112.1594v1](https://arxiv.org/pdf/1112.1594v1)，Proposition 7：\(L^1\)-flat 非塌缩 Einstein limit 的 Euclidean orbifold 结构；沿用前序对其末尾 codimension induction 为 sketch 的来源标注。Jiang–Naber，[Annals 193 (2021), 107–222](https://annals.math.princeton.edu/2021/193-1/p02)，Theorem 1.6：two-sided Ricci／noncollapse 的 \(L^2\) curvature 界。
* Liu–Székelyhidi，[arXiv:1903.04390v2](https://arxiv.org/pdf/1903.04390v2)，Theorem 1、Corollary 2、Proposition 10：tangent cone algebraicity、holomorphic spectrum rigidity 与 harmonic extension。Ketterer，[arXiv:1311.1307v3](https://arxiv.org/pdf/1311.1307v3) 和 [arXiv:1410.5210v3](https://arxiv.org/pdf/1410.5210v3)，各 Theorem 1.2；Huang–Ozuch，[arXiv:2512.21317v2](https://arxiv.org/html/2512.21317v2)，2026-02-16，Theorem 1.23：所用高维结果的假设为 two-sided Ricci bound，不从论文标题增加 Einstein 前提，也不扩大为一般 tangent uniqueness。
* Tanaka，[A Differential Geometric Study on Strongly Pseudo-Convex Manifolds](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/1176f5ec-560f-499a-a260-819adc987afe/content)，1975，Theorems 6.3–6.5 与 §9；Meng–Yau，[Kohn–Rossi cohomology and complex Plateau problem](https://jag.math.tsinghua.edu.cn/Publications/PureMath/403.pdf)，PAMQ 18 (2022), Corollary 1.2；Xiaodong Wang，[arXiv:1408.2624v2](https://arxiv.org/pdf/1408.2624v2)，Theorem A、§3：正 Hermitian mean curvature 下 Kähler 填充的 harmonic extension 为 holomorphic，不需要 Ricci-flatness 或内部 cohomology 消失。
* Cheeger–Gromov，[Collapsing Riemannian manifolds while keeping their curvature bounded II](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/369.pdf)，Theorem 0.1；[Part I, p. 310](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/347.pdf)：positive-rank F-structure 的 Euler 消失。Dai–Wang–Wei，[§3 Lemma 3.2](https://web.math.ucsb.edu/~wei/paper/dww.pdf)；El Soufi–Ilias，[arXiv:math/0701777v1](https://arxiv.org/pdf/math/0701777v1)，Theorem 2.1(iii)、Lemma 2.1：Ricci-flat 模空间 tangent 与多重特征值变分。
* Hashizume–Hattori，[On boundedness and moduli spaces of K-stable Calabi–Yau fibrations over curves](https://msp.org/gt/2025/29-3/gt-v29-n3-p09-p.pdf)，Geom. Topol. 29 (2025), Proposition 4.4、Notation 4.3、Corollary 4.5：polarized Q-Gorenstein families 的 separatedness 与有限 polarized automorphism。Stacks Project，[§48.25](https://stacks.math.columbia.edu/tag/0C02)，Lemmas 48.25.3、48.25.8、48.25.10：Gorenstein fibers、relative dualizing 与 base change。

* Andreotti–Siu 同上，Proposition 1.1 的 normal Remmert reduction 与 §3 completion：第八批额外明确要求 reduction 在整个既有 puncture 上为同构，不能收缩已有 compact curves。Ni–Tam，[Plurisubharmonic functions and the structure of complete Kähler manifolds with nonnegative curvature](https://www.emis.de/journals/NYJM/JDGonline/p/2003/64-3-3.pdf)，Theorem 3.1、Lemma 4.1：其 heat-flow psh preservation 使用 nonnegative holomorphic bisectional curvature，未移用于一般 Ricci-flat 度量。

* Yuan–Zhang，[The arithmetic Hodge index theorem for adelic line bundles](https://web.math.princeton.edu/~shouwu/publications/hodge-index.pdf)，Theorem 5.20、printed p. 1169：用于 integral projective target 的几何 Hodge index。Swarbrick Jones，[Weak approximation for cubic hypersurfaces of large dimension](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-s.pdf)，ANT 7 (2013), Theorem A、Lemmas 1–2：geometrically integral nonconical cubic 的 nineteen-variable 与 h-invariant 条件。
* Browning–Heath-Brown，[Integral points on cubic hypersurfaces, arXiv:math/0611086v2](https://arxiv.org/pdf/math/0611086v2)，2007-06-19，Theorem 2、§2、§5：只取 smooth homogeneous cubic 的 localized real-density 推论，不冒称该推导证明所有地方的 weak approximation。Colliot-Thélène–Salberger，[Arithmetic on some singular cubic hypersurfaces](https://www.imo.universite-paris-saclay.fr/~jean-louis.colliot-thelene/CTSalberger.pdf)，PLMS 58 (1989), Propositions 1.2–1.3；Davenport，[Indefinite quadratic forms in many variables](https://doi.org/10.1112/S0025579300001741)，Mathematika 3 (1956), introduction：分别用于辅助 cubic 正规性和 Meyer 定理的精确陈述。
* Sormani–Wei 同上，[Theorem 1.4](https://web.math.ucsb.edu/~wei/paper/Sormani-Wei2001.pdf#page=2)：非塌缩固定 GH limit 下，\(\pi_1(X_i)/F_i\) 固定且 \(|F_i|\) 统一有界；第九批只由此推导有限 abelianization 的 exponent，不假设 \(\pi_1(X_i)\) 有限。
* Jiang–Li–Zhang 同上，Corollary 1.1、(1.2)：标量 heat-gradient kernel。Kairema，[arXiv:1202.6587v2](https://arxiv.org/pdf/1202.6587v2)，Theorem 3.7；Hajłasz–Koskela，[Sobolev met Poincaré](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Metric%20Space/hajlasz-koskela98sobolev%20met%20poincare.pdf)：fractional integration 与 metric Morrey 框架。第九批同时给出所需未加权 HLS 与 dyadic-average 推导，不需要一般 form Riesz estimate。
* Ambrosio–Honda，[Local spectral convergence in RCD*(K,N) spaces, arXiv:1703.04939v1](https://arxiv.org/pdf/1703.04939v1)，Theorem 4.8、Lemma 2.12、Theorem 4.16：cone-pole Dirichlet Poisson convergence；Cheeger–Naber 同上，Theorem 7.20：允许 bounded-Laplacian Poisson 数据的 scalar Hessian \(L^q,q<4\) 估计。
* Jiang–Naber，[arXiv:1605.05583v2](https://arxiv.org/pdf/1605.05583v2)，Theorem 1.15、Theorem 7.1：rectifiable codimension-four set 与 neck covering；这些结果本身不供应闭 edge bundle 或 endpoint capping。Armstrong，[The twistor discriminant locus of the Fermat cubic](https://nyjm.albany.edu/j/2015/21-22p.pdf)，§2：所用标准 CP3→HP1 twistor bundle。其他 width／filling 来源及不适用原因见 [四周期记录](work/metric-four-cycle-obstruction.md)。

* Fujita，[On polarized varieties of small \(\Delta\)-genera](https://www.jstage.jst.go.jp/article/tmj1949/34/3/34_3_319/_pdf)，Tohoku Math. J. 34 (1982)，Definitions (1.1)、(1.4) 与 Corollary (2.12)：ample line bundle 的 \(h^0(A)\le A^3+3\)，不要求 very ample 或 globally generated。Dirichlet，[Zur Theorie der complexen Einheiten](https://www.e-rara.ch/download/pdf/5688075.pdf#page=5)，1846，Werke I，p. 642：cubic totally real unit rank；congruence-lattice 处理在新记录中给出。
* Azagra–Ferrera–López-Mesas–Rangel，[Smooth approximation of Lipschitz functions on Riemannian manifolds](https://arxiv.org/pdf/math/0602051#page=2)，Theorem 1：scalar smoothing 的普通来源。第十批另给保留 prescribed boundary map、容许任意窄 collar 的向量值拼接与 target retraction 推导。

* Bernert，[Small solutions to homogeneous and inhomogeneous cubic equations, arXiv:2310.02039v1](https://arxiv.org/pdf/2310.02039v1)，2023-10-03，Theorem 1、§4 Lemma 4、§5.4、§7.3：固定 box 的 circle-method asymptotic；uniform coefficient-height center 不用于本次固定 cubic 的实 patch 定位。Papanikolopoulos–Siksek，[arXiv:1605.02787v1](https://arxiv.org/pdf/1605.02787v1)，§4、Lemma 7.1：oval 上的 rational point 不能只靠另一实分支的 chord operations 供应。
* Kempf，[Instability in invariant theory](https://annals.math.princeton.edu/1978/108-2/p04)，Annals 108 (1978)，Corollary 4.3；[原证明转录](https://arxiv.org/pdf/1807.02890v1#page=9)，Theorem 7(c)：perfect field 上的 rational destabilizing one-parameter subgroup。Voight，[Quaternion Algebras](https://jvoight.github.io/quat-book.pdf)，Theorem 14.3.3：Hasse–Minkowski 的标准精确陈述；本批只要求 rational representation。
* Dugundji，[An extension of Tietze's theorem](https://msp.org/pjm/1951/1-3/pjm-v1-n3-p04-s.pdf#page=6)，Theorem 4.1；Hatcher，[Algebraic Topology, Proposition 1B.9](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=70)、[Example 4.51](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf#page=44)：分别用于邻域 retraction、aspherical target 的延拓分类与 Hopf obstruction。
* Gogić–Timoney，[arXiv:1601.06848v2](https://arxiv.org/pdf/1601.06848v2#page=13)，Remark 5.10：compact Hausdorff 空间的 line bundles 与 Čech 二类。Valette，[L∞ cohomology is intersection cohomology](https://www.impan.pl/~gvalette/linfinity.pdf)，Theorem 1.2.2、Propositions 3.0.5、4.1.3、§4.2：所列 normal subanalytic metric model 的局部 bounded primitive，不对一般 GH limit 自动适用。Bruè–Deng–Semola，[Improved regularity estimates for Lagrangian flows on RCD(K,N) spaces](https://cvgmt.sns.it/media/doc/paper/5080/ImprovedRegularity_final.pdf#page=4)，Theorem 1.6、(1.10)–(1.11)：flow distortion 的指数形式，不是该指数的指数矩估计。
* Chiu，[Subquadratic harmonic functions on Calabi–Yau manifolds with maximal volume growth](https://onlinelibrary.wiley.com/doi/full/10.1002/cpa.22182)，CPAM 77 (2024)，Theorem 1.2：complete Ricci-flat Kähler／Euclidean-growth 上的 global real subquadratic harmonic function 为 holomorphic real part。全局 extension 是本次正面应用的额外假设。
* Rollenske–Thomas，[arXiv:0810.0141v3](https://arxiv.org/pdf/0810.0141v3#page=8)，§3 (3.2)、Theorems 1.2–1.3：nodal target 的 local-smoothing relation。Filippini–Garbagnati，[arXiv:1102.1854v2](https://arxiv.org/pdf/1102.1854v2#page=20)，Proposition 3.3、§5：rigid Beauville \((36,0)\) 经 27-node contraction 到 \((15,6)\) 的 smoothing；未当作 Picard-one 或 metric-bubble 实现。

* Jiang–Naber，[arXiv:1605.05583v2](https://arxiv.org/pdf/1605.05583v2#page=6)，2020-10-27，Theorem 1.15(2)、printed p. 6：本批明确使用 finite \(\mathcal H^2\) measure 供应 critical four-capacity，而非只使用 Hausdorff-dimension bound。其余 curvature／regularity-scale 范围不变。
* Calderbank–Gauduchon–Herzlich，[Refined Kato inequalities and conformal weights in Riemannian geometry](https://people.bath.ac.uk/dmjc20/Papers/kato.pdf)：refined-Kato 的标准背景；本批的 tracefree-matrix 与 harmonic-spinor 因子直接推导。Honda，[Poisson equation on compact Ricci limit spaces and applications, arXiv:1410.3296v5](https://arxiv.org/pdf/1410.3296v5)，Theorem 1.1：bounded Poisson 数据的所需 Lipschitz 正则性。
* Donaldson–Sun，[Gromov–Hausdorff limits of Kähler manifolds and algebraic geometry, arXiv:1206.2609v1](https://arxiv.org/pdf/1206.2609v1)，Propositions 2.1、2.3、3.5、Lemma 3.6、§§3.2.1–3.2.3：exactly polarized 的 gradient／Gaussian peak／finite-power 框架。本批另证 integrable-curvature perturbation 的 gradient 和全维 annulus gauge；没有对 \(L^p\) curvature 擅自作 link trace 或逐径向积分。
* Chiu 同上，Lemma 2.3、Proposition 2.5：exact cone 上 canonical harmonic gradients 与 singular cutoff 的域控制。Sun–Zhang 同上，Lemma 2.1、(2.2)：Gaussian weighted Bochner identity；支持延拓的 \(q\in\{0\}\cup[1,\infty)\) mode gap 在新记录中推得。

* Harari，[Méthode des fibrations et obstruction de Manin](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/duke.pdf#page=29)，Duke Math. J. 75 (1994)，§5.1；[Principe de Hasse et approximation faible sur certaines hypersurfaces](https://www.numdam.org/item/AFST_1995_6_4_4_731_0.pdf#page=10)，AFST 4 (1995)，Theorem 3.2.1、Appendix Propositions 1–2。使用其 conjugate-pair cubic 后果，精确变量与地方前提亦见 [Swarbrick Jones, p. 1354](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf#page=3)；Jones 引言把 §5.1 所属年份对调，记录已注明。
* Bonolis–Browning–Glas–Wang，[The Artin–Davenport conjecture on cubic forms, arXiv:2610.08226v2](https://arxiv.org/html/2610.08226v2)，2026-10-14，main theorem、Lemma 3.1：本批实际使用 rational-zero 存在性与 reduced tangent-kernel identity。Kollár，[Unirationality of cubic hypersurfaces](https://arxiv.org/pdf/math/0005146#page=1)，Theorem 2；Griffiths–Harris，[Algebraic geometry and local differential geometry](https://www.numdam.org/article/ASENS_1979_4_12_3_355_0.pdf#page=35)，(2.10)、§3(b) (3.12)–(3.14)：Q-density、linear contact fiber 与 birational biduality。
* Pila，[Density of integral and rational points on varieties](https://www.numdam.org/item/AST_1995__228__183_0.pdf#page=2)，Astérisque 228 (1995)，Theorem A、printed p. 183：coefficient-uniform affine counting。BBGW 同上，§10 Lemmas 10.7–10.8、Proposition 10.9：只对 ordinary dual branch 作所列 conditional substitution；§4、§9 的剩余全局无有理点前提没有被忽略。
* Borel–Harish-Chandra，[Arithmetic subgroups of algebraic groups](https://www.mathi.uni-heidelberg.de/~wienhard/retreat10/references/borel_harishchandra_2.pdf)，Theorem 7.8、Lemma 11.4、Theorem 11.6；Borel，[Density properties for certain subgroups of semi-simple groups without compact components](https://doi.org/10.2307/1970150)，Annals 72 (1960)，179–188；Furstenberg，[A note on Borel's density theorem](https://doi.org/10.1090/S0002-9939-1976-0422497-X)。Ferrara–Günaydin，[hep-th/0606108](https://arxiv.org/pdf/hep-th/0606108#page=7)，(2-15)–(2-19)、(3-4)、Table 3：所列 Euclidean Jordan cubic 的 real reduced structure group。
* Brüning–Lesch，[Hilbert complexes](https://doi.org/10.1016/0022-1236(92)90147-B)，JFA 108 (1992)，§§2–3；[Kähler–Hodge Theory for Conformal Complex Cones](https://www.mathematik.hu-berlin.de/~geomanal/bruening_publications/br1993_lesch.pdf#page=1)，p. 439：incomplete manifold 的 maximal de Rham complex，未把它与 compact-test closure 混同。Shonkwiler，[arXiv:0909.1967](https://arxiv.org/pdf/0909.1967#page=10)，§2.1.2：smooth domain 的 Hodge–Morrey–Friedrichs 背景。
* Eguchi–Hanson，[Self-Dual Solutions to Euclidean Gravity](https://homes.luddy.indiana.edu/hansona/papers/EguchiHanson-AnnPhys1979.pdf#page=9)，Ann. Phys. 120 (1979)，§II (2.25)–(2.33)、pp. 90–92；Brendle–Kapouleas，[arXiv:1405.0056v3](https://arxiv.org/pdf/1405.0056v3#page=4)，§2；Lye，[arXiv:2201.07295v2](https://arxiv.org/pdf/2201.07295v2#page=3)，Theorems 1、3：度量、bolt、缩放与 flat quotient end 的实际输入。
* Erbar–Rigoni–Sturm–Tamanini，[Tamed Spaces](https://cvgmt.sns.it/media/doc/paper/4946/Tamed_Spaces.pdf#page=17)，Lemma 2.24(i)；Elworthy–Le Jan–Li，[On the geometry of diffusion operators and stochastic flows](https://www.xuemei.org/On_the_geometry_of_diffusion_operators_and_stochastic_flows-book-1%20copy.pdf#page=37)，Proposition 2.3.1、Theorems 2.4.2、3.3.7：scalar occupation exponential 与兼容 de Rham 的 curvature-damped form transport，不把前者当成二形式估计。
* Rong–Zhang，[Continuity of extremal transitions and flops for Calabi–Yau manifolds, arXiv:1012.2940v2](https://arxiv.org/pdf/1012.2940v2#page=4)，Theorem 1.1 及其后明确例子：nodal quintic 的十六曲线 small resolution 与实际 RF convergence。Nakajima，[A convergence theorem for Einstein metrics and the ALE spaces](https://member.ipmu.jp/hiraku.nakajima/TeX/ale.pdf#page=13)，§3 Theorems 3.2–3.3 与 period discussion：Kronheimer ADE 参数的可访问 primary source；原文与补充 pins 见 ALE 记录，不隐藏访问边界。
* Jiang，[A gap theorem for minimal log discrepancies of non-canonical singularities in dimension three, arXiv:1904.09642v3](https://arxiv.org/pdf/1904.09642v3)，Theorem 1.6／6.1、Corollary 1.7／6.2、§2.4；已发表于 [JAG 30 (2021), 759–800](https://doi.org/10.1090/jag/759)。noncanonical 与 klt 是实质前提，不扩展为 canonical CY boundedness。
* Lesieutre，[Derived-equivalent rational threefolds, arXiv:1311.0056v1](https://arxiv.org/pdf/1311.0056v1)，Theorem 1、p. 2；Fujino–Gongyo，[On canonical bundle formulae and subadjunctions, arXiv:1009.3996v1](https://arxiv.org/pdf/1009.3996v1#page=1)，Lemma 1.1 与 §2；Borisov–Căldăraru，[The Pfaffian–Grassmannian derived equivalence](https://sites.math.rutgers.edu/~borisov/pubs/pdf/0608404.pdf#page=2)，Theorem 0.3、§0.5：分别用于已知 infinite orbit 的边界、proper generically finite cover descent，以及实际 rank-one cubes \(42\) 和 \(14\)。

每条新论证的适用范围、推导及其他直接来源放在对应记录中。本批不宣称普遍有界性、完整文献排除或实际无限紧致变形族。
