# Gorenstein Hilbert 数据与光滑化障碍

日期：2026-10-12。范围：primitive Picard-rank-one CY 三维簇的标准分次截面环；本札记研究任意余维的 Hilbert 数值与二次 syzygy 条件。除明确引用的定理外，以下构造和计算给出完整推导；局部不可光滑化论证为本批新推导，尚未经独立复核。

## 结论

存在一列正常、不可约、射影三维簇 \((Z_e,L_e)\)，其中 \(e\ge9\)，满足

\[
\omega_{Z_e}\simeq\mathcal O_{Z_e},\qquad
H^1(Z_e,\mathcal O_{Z_e})=H^2(Z_e,\mathcal O_{Z_e})=0,
\qquad \operatorname{Pic}(Z_e)=\mathbb Z[L_e].
\]

其极化 \(L_e\) 本原、很充足，标准分次截面环是正则度四的 Gorenstein 整环，具有二次 Gröbner 基，因而是 Koszul 环。还可令每个 \(Z_e\) 都是 \(\mathbb Q\)-factorial。尽管如此，其余维、次数以及 Hilbert 多项式的线性系数都无界：

\[
c_e=\binom{e-1}{3}-3,\qquad
d_e=L_e^3=e(e-4)^2,\qquad
\chi(Z_e,L_e^n)=\frac{d_e}{6}n^3+\frac{\Gamma_e}{12}n,
\qquad
\Gamma_e=2e(2e-5).
\]

每个 \(Z_e\) 只有一个奇点，该奇点不能局部光滑化。它的一个异常除子有 discrepancy \(-2\)，故这些例子不是 log canonical。这里 \(\Gamma_e\) 仅表示 Hilbert 多项式系数，不将它冒充奇异簇上的 \(c_2(Z_e)\cdot L_e\)。

所以，标准 Gorenstein、正则度四、自对偶自由分解、二次生成、Koszul、二次 Gröbner 基，甚至加上本原 Picard 秩一和 \(\mathbb Q\)-factorial，仍不能单独给出跨任意余维的 Hilbert 数值上界。这不是光滑 CY 的反例，也没有证明该 Hilbert 向量不能由另一个光滑 CY 实现。

与 [quadratic-smoothing-obstruction.md](quadratic-smoothing-obstruction.md) 的两奇点族须作区别：该族 locally factorial，两个奇点均为 log canonical、非 canonical；本札记的 Koszul 锥只有一个奇点，且非 log canonical、\(\mathbb Q\)-factorial 但非 factorial。两处 \(\Gamma\) 都仅为 Hilbert 系数。[small-chern-surface.md](small-chern-surface.md) 与 [small-chern-extension.md](small-chern-extension.md) 则从光滑曲面研究其不能延拓为光滑 CY 的障碍；[pfaffian-extension.md](pfaffian-extension.md) 和 [ample-fourfold-extension.md](ample-fourfold-extension.md) 的有界性结论要求实际光滑 CY 及各自的延拓假设，不能仅凭本札记的分次环性质调用。

## 光滑情形的数值坐标

设 \(X\subset\mathbb P^{c+3}\) 是题面中的光滑 CY 三维簇，\(L=\mathcal O_X(1)\)，并假定完整截面环 \(R(X,L)\) 由一次元生成。Kodaira 消没、Serre 对偶和 \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\) 给出 Cohen–Macaulay 性；\(K_X=0\) 给出 Gorenstein 性和 \(a(R)=0\)。因此

\[
\operatorname{Hilb}_R(t)=\frac{1+ct+at^2+ct^3+t^4}{(1-t)^4},
\qquad
d=L^3=2c+a+2.
\]

由 Riemann–Roch 和 \(h^0(L)=c+4\)，

\[
C:=c_2(X)\cdot L=12(c+4)-2d=8c+44-2a.
\]

Artinian reduction 的 Macaulay 约束包含 \(a\le\binom{c+1}{2}\)。即使另行施加 \(C>0\)，所得也只是 \(a<4c+22\)，不能从这两个不等式消去 \(c\) 并产生绝对上界。下面的实际整环族比“形式上通过这些不等式”的整数列更强：它同时实现整个自对偶分解及二次 Gröbner 条件。

## 构造

在 \(\mathbb C\) 上取光滑次数 \(e\ge9\) 的曲面

\[
S=\{f_e(x_0,x_1,x_2,x_3)=0\}\subset\mathbb P^3,
\qquad H=\mathcal O_S(1),\qquad q=e-4\ge5.
\]

Adjunction 给出 \(A:=K_S=qH\)。记

\[
B=\mathbb C[x_0,x_1,x_2,x_3]/(f_e),\qquad
R=B^{(q)}=\bigoplus_{n\ge0}H^0(S,nA),\qquad
T=R[t],\quad\deg t=1,
\]

并设 \(Z=\operatorname{Proj}T\)、\(L=\mathcal O_Z(1)\)。这是 \(S\) 的 canonical embedding 的射影锥。等价地，

\[
Z\simeq\{f_e(x)=0\}\subset\mathbb P(1,1,1,1,q),
\qquad L=\mathcal O_Z(q).
\]

这个加权模型只用于描述同一个普通射影锥；这里 \(L\) 是 Cartier 且很充足，不把加权 \(\mathcal O(1)\) 当作极化线丛。

因 \(B\) 正常，\(R\) 及 \(T\) 正常。Veronese 单项式分解说明 \(R\) 由一次元生成。曲面超曲面的标准上同调计算给出 \(H^1(S,nA)=0\) 对所有 \(n\in\mathbb Z\) 成立，所以 \(R\) 是 Cohen–Macaulay。其规范模为

\[
\omega_R=\bigoplus_{n\in\mathbb Z}H^0(S,K_S+nA)=R(1).
\]

于是 \(a(R)=1\)，\(\omega_T=T\)，\(a(T)=0\)，\(\dim T=4\)，\(\operatorname{reg}T=4\)。这也证明 \(\omega_Z=\mathcal O_Z\) 以及两个结构层消没。锥去掉顶点后是 \(S\) 上的线丛全空间，因此光滑；唯一奇点为顶点。

## Hilbert 向量

设 \(p_g=h^0(S,K_S)=\binom{e-1}{3}\)。由于 \(\dim T_1=p_g+1\)，其普通射影余维为 \(c=p_g-3\)。Gorenstein 对称性给出

\[
h_T=(1,c,a,c,1),\qquad a=e(e-4)^2-2c-2.
\]

次数为 canonical 曲面的次数 \(A^2=e(e-4)^2\)。利用 \(h^0(Z,L)=c+4\) 计算 Hilbert 多项式，

\[
\Gamma=12(c+4)-2d
=12\left(\binom{e-1}{3}+1\right)-2e(e-4)^2
=2e(2e-5).
\]

| \(e\) | \(q\) | \(c\) | \(a\) | \(d\) | \(\Gamma\) |
| --- | --- | --- | --- | --- | --- |
| 9 | 5 | 53 | 117 | 225 | 234 |
| 10 | 6 | 81 | 196 | 360 | 300 |
| 12 | 8 | 162 | 442 | 768 | 456 |
| 20 | 16 | 966 | 3186 | 5120 | 1400 |

特别地，\(a/c\to4\)，而 \(\Gamma\sim4e^2\)、\(d\sim e^3\)。这些向量有 \(a\ge c\)、\(\Gamma>0\)，并且

\[
d-4c=\frac{(e-8)(e^2-4e-6)}3>0.
\]

所以即使加入 \(d\ge4c\) 这种更强的线性数值筛选，仍无法排除此族。

## 本原 Picard 群与 Weil 除子

令 \(\pi:Y\to Z\) 为吹起顶点，\(p:Y\to S\) 为自然映射。采用商线丛约定，

\[
Y=\mathbb P_S(\mathcal O_S\oplus A),\qquad
\xi=\pi^*L=\mathcal O_Y(1),\qquad
\operatorname{Pic}Y=p^*\operatorname{Pic}S\oplus\mathbb Z\xi.
\]

异常截面 \(E\simeq S\) 对应商 \(\mathcal O_S\oplus A\twoheadrightarrow\mathcal O_S\)，故 \(\xi|_E=\mathcal O_E\)，且

\[
E\sim\xi-p^*A,\qquad E|_E=-A.
\]

任一 \(M\in\operatorname{Pic}Z\) 的拉回可唯一写成 \(p^*D+k\xi\)。因为 \(E\) 被收缩成一点，其在 \(E\) 上的限制平凡，故 \(D=0\)。又因 \(Z\) 正常，\(\pi_*\mathcal O_Y=\mathcal O_Z\)，拉回 Picard 群单射。因此

\[
\operatorname{Pic}Z=\mathbb Z[L].
\]

这不需要 \(S\) 的 Picard 秩一。另一种本原性检查是：每条锥母线 \(\ell\simeq\mathbb P^1\) 都有 \(L\cdot\ell=1\)。虽然 \(A=qH\) 在 \(S\) 上可除，\(L\) 在 \(Z\) 的 Picard 群里不可除。

现在令 \(S\) 非常一般。Noether–Lefschetz 定理给出 \(\operatorname{Pic}S=\mathbb Z[H]\)；可直接使用 [Brevik–Nollet，Theorem 1.1](https://arxiv.org/pdf/0806.1243)，取空 base locus。因为 \(Y\setminus E=Z\setminus\{v\}\)，

\[
\operatorname{Cl}Z
=\operatorname{Pic}(Y\setminus E)
=\operatorname{Pic}Y/\mathbb Z[E]
\simeq\operatorname{Pic}S
\simeq\mathbb Z[H].
\]

其中 \(L\) 映到 \(A=qH\)。故 \(Z\) 为 \(\mathbb Q\)-factorial，但不是 locally factorial；\(\operatorname{Pic}Z\subset\operatorname{Cl}Z\) 对应 \(q\mathbb Z\subset\mathbb Z\)。例如，锥 over \(S\cap\{x_0=0\}\) 是非 Cartier 的素 Weil 除子 \(D\)，而 \(qD\) 是截面 \(x_0^q\in H^0(Z,L)\) 的零除子。

这也指出使用光滑 Picard 秩一的低秩二次式论证时必须保留什么：本族显式含有秩四二次式

\[
z_{x_0^q}z_{x_1^q}
-z_{x_0^{q-1}x_1}z_{x_0x_1^{q-1}}=0.
\]

四个一次坐标相互独立，因为 \(q<e\)。Picard 秩一没有强迫涉及的素 Weil 除子 Cartier，所以不能将光滑情况下的除子分解反证搬来。

## 二次 Gröbner 基

记 \(P=\mathbb C[x_0,x_1,x_2,x_3]\)。\(R=(P/(f_e))^{(q)}\) 的自然表示有两类二次式：Veronese 单项式关系，以及 \(f_eP_{2q-e}\) 的提升。由于 \(2q-e=e-8\ge1\)，\((f_e)\) 与 \(q\)-Veronese 子环的交从 Veronese 次数二开始；较高次数由这些关系乘以 Veronese 单项式生成。

更强地，[Eisenbud–Reeves–Totaro，Theorem 2 及 Proposition 3](https://arxiv.org/pdf/alg-geom/9310007) 证明：理想 \(I\) 的 \(q\)-Veronese 表示存在次数至多 \(\max\{2,\lceil\operatorname{reg}(I)/q\rceil\}\) 的 Gröbner 基；二次初始理想推出 Koszul。这里 \(\operatorname{reg}(f_e)=e\)，\(q=e-4\ge e/2\)，所以 \(R\) 有二次 Gröbner 基。加入自由变量 \(t\) 保持这一性质，故 \(T\) 也具有二次 Gröbner 基并且 Koszul。

因此我们得到任意大余维中的真实 prime Gorenstein 理想及其自对偶最小自由分解，不只是满足 Hilbert 分子交错和关系的一列假想 Betti 数。

## 顶点不可光滑化

顶点仿射邻域的环为 \(R=B^{(q)}\)。令 \(G=\mu_q\) 在四个 \(x_i\) 上作相同的标量作用，则

\[
\operatorname{Spec}R=\operatorname{Spec}B/G.
\]

\(f_e\) 是特征 \(e\equiv4\pmod q\) 的 semi-invariant，故其理想 \((f_e)\) 稳定。\(\operatorname{Spec}B\) 在原点以外光滑，且 \(G\) 在那里自由作用。

### 变形提升

先说明这里研究所有局部变形，不只某个加权方程族或负权的一阶变形。设 \(A_0\) 是局部 Artinian \(\mathbb C\)-代数，给定 \(\operatorname{Spec}R\) 的变形。将它限制到去掉顶点的开集 \(U\)；原来的有限 étale \(G\)-torsor \(V\to U\) 在 nilpotent thickening 上唯一提升为 \(V_{A_0}\to U_{A_0}\)。

因为 \(B\) 是三维 Cohen–Macaulay 孤立超曲面奇点，\(H^1(V,\mathcal O_V)=0\)。因此

\[
B_{A_0}:=H^0(V_{A_0},\mathcal O_{V_{A_0}})
\]

是 \(B\) 的平坦变形，而且是去掉原点后变形的唯一填充。可使用 [Artin，Lectures on Deformations of Singularities，Lemma 9.1、Lemma 9.2、Proposition 9.2，正文 pp. 38–40](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr54.pdf)；证明是利用 depth 三的局部上同调消没，对 Artinian 小扩张归纳。唯一性使 \(G\) 作用一起延拓，取不变量恢复最初的商变形。有限性可从特殊纤维的有限生成及 nilpotent Nakayama 归纳得到。

于是每个商奇点的局部变形都来自 \(G\)-equivariant 的超曲面变形；对于形式一参数变形，逐阶兼容取逆极限即可。

### 特征迫使固定截面

在完成局部环内，用 Reynolds 算子选取四个特征为一的坐标提升 \(x_i\)。超曲面变形仍可写作

\[
B_{A_0}\simeq A_0[[x_0,x_1,x_2,x_3]]/(F).
\]

其关系理想的生成元可同样取为特征 \(4\pmod q\) 的 semi-invariant。因此 \(F\) 中每个单项式的总次数都满足

\[
\deg_x\equiv4\pmod q.
\]

因为 \(q\ge5\)，所有这些次数至少为四。于是每个变形中，\(x_0=\cdots=x_3=0\) 始终定义一条 \(G\)-固定截面。

还必须证明固定截面在商上仍奇异，而不能只因覆盖空间奇异便作结论。设存在形式一参数光滑化，取 \(K=\mathbb C((s))\) 并在固定截面处完成。覆盖纤维环为

\[
D=K[[x_0,x_1,x_2,x_3]]/(F),\qquad
r=\operatorname{ord}_xF\ge4.
\]

令 \(\mathfrak m\) 是其极大理想，\(\mathfrak n\) 是 \(D^G\) 的极大理想。任何不变量都可以 Reynolds 平均得到不变的幂级数代表；第一个非常数可能次数为 \(q\)，所以

\[
\mathfrak n\subset\mathfrak m^q,\qquad
\mathfrak n^2\subset\mathfrak m^{2q}\subset\mathfrak m^{q+1}.
\]

而 \(\mathfrak m^q/\mathfrak m^{q+1}\) 上的 \(G\) 作用平凡，Reynolds 平均证明自然映射

\[
\mathfrak n/\mathfrak n^2\longrightarrow\mathfrak m^q/\mathfrak m^{q+1}
\]

满射。由 \(\operatorname{gr}_{\mathfrak m}D=K[x_0,x_1,x_2,x_3]/(F_r)\)，

\[
\operatorname{edim}(D^G)
\ge \binom{q+3}{3}-\binom{q-r+3}{3}
\ge \binom{q+3}{3}-\binom{q-1}{3}
=2q^2+2>3.
\]

当 \(r>q\) 时把第二个二项式视作零。这个商环维数为三，故不正则，与光滑化矛盾。于是顶点没有形式局部光滑化，也没有解析或代数局部光滑化。

### 奇点的 discrepancy

上面的吹起已是解消，且 \(K_Z=0\)。写 \(K_Y=aE\)。由 adjunction，

\[
K_Y|_E=K_E-E|_E=A+A=2A,
\qquad aE|_E=-aA,
\]

从而 \(a=-2\)。这是本族没有达到 log canonical 的具体原因；不能隐去这个缺陷并将它当成 terminal/canonical CY 退化。

## 真正依赖光滑性的额外模

对光滑标准嵌入 \(X\subset\mathbb P^{c+3}\)，令 \(N^*=I/I^2\) 的层化为余法丛。Euler 序列和余法序列给出

\[
0\longrightarrow H^1(N^*)\longrightarrow\mathbb C
\xrightarrow{\,c_1(L)\,} H^1(\Omega_X)
\longrightarrow H^2(N^*)\longrightarrow0.
\]

因为 \(L\) 很充足，中间的 \(c_1(L)\) 非零，所以

\[
H^1(N^*)=0,\qquad h^{1,1}(X)=1+h^2(N^*).
\]

若 \(P=\mathbb C[z_0,\ldots,z_{c+3}]\)，\(I\subset P\) 为齐次理想，分次局部对偶进一步给出

\[
h^2(N^*)
=\dim_{\mathbb C}\operatorname{Ext}^{c+1}_P(I/I^2,P)_{-c-4}.
\]

因此，光滑情形的 Picard 秩一可转写成这个明确的余法模 Ext 分量为零；这是比 Hilbert 分子更细的条件。它不能仅凭 \(R=P/I\) 的 Hilbert 向量读取，本札记也未证明其消没能够统一约束 \(c\)。

[Schenck–Stillman–Yuan，§4](https://arxiv.org/pdf/2011.10871) 从 \(I/I^2\) 计算 AG CY 的 Hodge 数；该文还说明余维四正则度四的十六种候选 Betti 表只有八种产生光滑 CY，且次数十八同一 Betti 表可出现不同 \(h^{2,1}\)。这些具体结果支持继续研究余法模及光滑化条件，而不是将 Gorenstein 对称性当成光滑性。

## 适用边界

本族是锥，所以它没有在“光滑且 nonextendable 的 primitive Picard 秩一 CY”目标类内产生例子。其作用是精确阻断一种推理：不能先遗忘光滑性，只留下上述分次环和 Picard 条件，然后希望这些条件自动给出次数或线性 Riemann–Roch 系数的绝对上界。

已有的跨余维 complete-intersection 有界性见 [crepant-bounded-family.md](crepant-bounded-family.md)：Borisov–Li 的结论要求无基点 Cartier 除子、bpf-big Fano 宿主及反典范和式，不能直接用于任意 AG 非 complete-intersection 环。另有两个具备实际几何假设的补充：[primitive-surface-host.md](primitive-surface-host.md) 通过光滑本原截面的 Fano 宿主控制真正的 \(c_2(X)L\)；[abelian-quotient-hilbert-bound.md](abelian-quotient-hilbert-bound.md) 则证明 strict Picard 秩一 canonical 阿贝尔有限商的本原次数与 Hilbert \(\Gamma\) 有界，并另行控制其光滑 crepant resolution 的 Hodge 数。

一个实际非 complete-intersection 格式的任意余维约束见 [symmetric-determinantal-primitive.md](symmetric-determinantal-primitive.md)：对分裂丛间所有矩阵项次数严格为正的对称退化轨迹，光滑 CY 条件与本原极化最终只留下 Reye 格式，\((H^3,c_2H,h^{1,1},h^{2,1})=(35,50,1,26)\)。严格正次数、对称格式及预期余维均为该结论的必要范围，不能推广成任意 AG 环的结论。

局部不可光滑化仅排除这些具体 \(Z_e\) 所在的光滑化路径，没有排除同一个 Hilbert 多项式在另一个 Hilbert scheme 分支中存在光滑 CY。要完成原问题，仍需从光滑性、本原极化、nonextendability 或余法模中提出额外的跨余维机制。
