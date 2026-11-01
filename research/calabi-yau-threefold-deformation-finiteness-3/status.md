# 研究状态

更新：2026-11-01。恢复时完整重读 [ENTRY.md](ENTRY.md)，完成第三批七篇论证，得到任意 Picard 数的条件性整 nef-big 选择定理。

## 判定

**未解决。** 尚未证明或否定题面的[精确光滑变形有限性命题](input/56-calabi-yau-threefold-deformation-finiteness.md)。当前最强结果是：单位体积 Ricci-flat 序列若直径有界，且一个紧 GH 极限具有实际 normal Kähler 解析实现，则原光滑三维簇上存在立方统一有界的 globally generated nef-big 线丛，**不再限制 Picard 数，也不需要更换双有理模型**。一般解析／Kähler 实现与跨变形类的统一直径选择仍未证明。新论证均尚待独立复核。

沿用前序的

\[
\eta(X)=\min\{L^3:L\text{ 为整 nef-big 线丛}\}
\]

及其与目标有限性的桥梁，保留原证据状态。普遍 \(\eta\) 上界、秩一原始 ample 次数上界与实际无限紧致变形族均未得到。来源版本、继承范围与新推导的区分见 [source.md](source.md)。

## 第三批结果

| 论证 | 当前结果与用途 | 保留条件 |
| --- | --- | --- |
| [实际解析极限的 canonical 结构](work/metric-canonical-realization.md) | 平行体积形式的有限质量延拓给 canonical、\(K_Y\simeq\mathcal O_Y\)；基本群满射给 \(b_1(Y)=0\)。若实际实现为 Kähler，则 \(H^1(Y,\mathcal O)=H^2(Y,\mathcal O)=0\)，并自动射影；Kähler 解消的 irregularity 为零。 | 兼容 regular 复结构的实际 normal 解析实现仍是输入，Kähler 条件不由局部复坐标自动获得。 |
| [形式修正](work/metric-form-correction.md) | 上述实现排除有界平行一形式，给本序列的 one-form gap。Dirac iteration 与 Cheeger–Naber regularity-scale 估计推出 \(\|\beta_i\|_\infty\to0\) 及 \(\|\theta_i-\alpha_i\|_{L^q}\to0\)，\(1<q<4\)。 | 不宣称一般六维 Ricci 极限的 Hodge–Betti 连续性或普遍 Riesz 界；本证明利用实际 Kähler 实现。 |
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
| [射影度量极限](work/metric-projective-limit.md) | 秩一、单位 Kähler 体积且直径有界的 Ricci-flat 序列，若一个紧 GH 极限有连续映射到射影空间，在 regular 部分 holomorphic 且某点微分非零，则原始次数有界。实际 normal projective 解析实现自动满足这一条件，允许奇异曲线。 | 原定理保留；其 map-transfer lemma 是第二批 Kähler 扩展的输入。一般解析实现、每个变形类的统一直径选择及高 Picard 数仍未解决。 |
| [primitive transition](work/primitive-transition-reduction.md) | 明确 Gross 全局归结中的 transported polarization 指标条件；构造任意 \(m\) 的局部 smoothing，其四维总空间 terminal Gorenstein、中心 canonical Gorenstein，而所给 Weil 除子的 Cartier 指标恰为 \(m\)。 | 证明仅靠这些局部奇点条件不能界定指标。例子为 affine，未实现任意 \(m\) 的紧 CY，也未否定固定 seed 优化后的指标界。有限过渡深度仍需有限分支。 |
| [自由商提升](work/quotient-lift-obstruction.md) | 在继承群阶界和有限 \(H^3\) 作用后，用实际自由作用的 \(H^1_{\rm free}(G,\ker\rho_3)\) 表达剩余共轭问题；只需有限有理多面锥捕获自由有限群的不变 ample 类，就可推出有限实际共轭类。 | 允许 \(H^3\) 作用不忠实；抽象群 cocycle 不替代实际自由自同构。尚未对一般源建立所需几何捕获性质，也未生产普遍有界源。 |

给定 numerical semiampleness 使“fibered”等价于存在非零有理 nef 零立方类，因此该部门可进入既有 fibered 有界性。Nikulin 修订版的 \(\rho>40\) 结论只给 small extremal ray 或**实** nef 零立方类，不能删除无理残余。即使所有 Picard 数都已界定，光滑秩一的 \(\eta=H^3\) 问题仍完整保留。

## 全局目标的条件性归结

现在对**任意 Picard 数**，以下两项已经足够：每个精确变形类选择一个单位体积 Ricci-flat 代表，使其直径统一有界；这些代表的每个序列都有一条子序列，其紧 GH 极限具有与 regular 复结构兼容的 compact normal Kähler 解析实现。

若 \(\eta\) 在所选代表上无界，取 \(\eta(X_i)\to\infty\)。一条具有上述极限的子序列上，[section-lift 定理](work/metric-holomorphic-selector.md)给

\[
L_i\text{ globally generated},\qquad
0<\eta(X_i)\le L_i^3
=\int_{X_i}(F_i^*\omega_{\rm FS})^3\le C,
\]

产生矛盾。极限的 embedding、截面数和分析常数不需跨所有极限统一；只需对这一个极限固定。通过继承的 \(\eta\) 桥梁即得精确变形有限性。

这是一条已经完成内部选择步骤的条件性归结。没有证明每个序列自动满足实际解析／Kähler 实现，也没有证明每类可选择统一有界直径。small nef chamber、Picard 数、原始极化分母与只在另一双有理模型上得到 nef 类，已不再是这组度量假设之下的额外缺口。第二批的秩一 Čech 论证仍是独立的正整周期机制，不必为了本批新路线而重证。

## 后续方向

1. **一般实际 Kähler 实现。** 光滑 link 的 conic collar 已有局部解算器，但 singular-link 锥的奇异方向穿过每个外球面，不能使用已有完整 regular collar。继续寻找容许这些方向的边界 compactness、另一可控 pseudoconvex domain，或全局实现机制。实际 holomorphic 函数还需 separation、local properness 与全局 Kähler 势的相容性。
2. **排除整个变形类的不可避免 collapse。** 现在只需每类某个代表的某个单位球足够 thick；已有 annular Bishop–Gromov 估计会把它转成直径界。不能把固定 quintic 类中的长颈退化当作这一存在性命题的反例，也不能从实 SYZ collapse 直接推出 holomorphic fibration。
3. **保留全局代数生产。** actual canonical 目标的有界 Cartier 选择、固定 seed 指标与自由商实际作用仍是平行方向。统一指标、Picard 秩或有限过渡深度本身不等于体积界；仍不逐个 K3 拼接格式或旗族验证。

## 记录范围

前两批提交为 `7b18134`、`bf30fb1`。第三批记录为本页、[来源记录](source.md)与七篇新论证；前两批论证保持原文。入口、输入、仓库 `AGENTS.md`、其他研究单元及 research-cache 均未修改。只对本批记录做文件与链接检查，没有追加独立数学审计。原研究目标继续推进。
