# 正次数对称行列式格式中的原始 Calabi–Yau 三折叠

## 结论

本记录给出一个不预先固定矩阵大小或余维的格式约束。它适用于普通射影空间上的分裂丛对称退化 locus；不声称所有原始极化 Calabi–Yau 三折叠都有这种表示。

**定理。** 设
\[
 E=\bigoplus_{i=1}^{m}\mathcal O_{\mathbb P^N}(a_i),\qquad
 A\in H^0\!\left(\mathbb P^N,\operatorname{Sym}^2E\otimes\mathcal O(t)\right),
\]
其中 \(a_i,t\in\mathbb Z\)，且所有条目的允许次数严格为正：
\[
 a_i+a_j+t\geq1\quad(1\leq i,j\leq m).
\]
取 \(1\leq k<m\)，置 \(s=m-k\)。假设由全部 \((k+1)\)-阶子式定义的 scheme
\[
 X=D_k(A)\subset\mathbb P^N
\]
是光滑、非空、连通三折叠，具有预期余维 \(s(s+1)/2\)，且 \(K_X\simeq\mathcal O_X\)。记 \(H=\mathcal O_X(1)\)。若 \(H\) 原始，则矩阵条目全为线性式，且必有
\[
 (m,k,s,N)=(5,2,3,9).
\]
这正是 Reye congruence 的光滑线性截面族。所有这样的光滑 \(X\) 属于同一光滑变形族，并有
\[
 \boxed{
 H^3=35,\quad c_2(X)H=50,\quad
 (h^{1,1},h^{2,1})=(1,26),\quad h^0(X,H)=10.}
\]
其射影坐标环为算术 Gorenstein，\(h\)-向量为 \((1,6,21,6,1)\)。因此该类中的 Hodge 和恰为 \(27\)。定理不要求事先假定 \(\rho(X)=1\) 或算术 Gorenstein；这两项是分类后的结果。

若删去原始性，另有 \(8\times8\) 线性对称矩阵的 rank-one 分支。它是 \(\mathbb P^7\) 中四个二次超曲面的光滑完全交经二次 Veronese 嵌入，\(H=2\mathcal O_X(1)_{\mathbb P^7}\)。

这里的“所有条目次数为正”是对整个分裂丛格式的条件，包括对角条目；不能替换成仅对非零条目或非对角条目的条件。\(A\) 本身不要求一般。

## 典范类的直接计算

把 \(A\) 看成扭曲对称映射
\[
 A:E^*\longrightarrow E\otimes\mathcal O(t).
\]
若 \(x\in X\) 的矩阵秩小于 \(k\)，全部 \((k+1)\)-阶子式在 \(x\) 的一阶导数都为零。因此 \(T_xX=T_x\mathbb P^N\)，与 \(X\) 光滑且有正余维矛盾。故 \(A\) 在 \(X\) 上秩恒为 \(k\)。

在 \(X\) 上有向量丛列
\[
 0\longrightarrow K\longrightarrow E^*|_X\longrightarrow Q\longrightarrow0,
 \qquad \operatorname{rk}K=s,\quad\operatorname{rk}Q=k.
\]
对称形式在 \(Q\) 上非退化，故
\[
 Q\simeq Q^*\otimes\mathcal O_X(t),\qquad
 (\det Q)^2\simeq\mathcal O_X(kt).
\]
在 rank-\(k\) 对称矩阵轨道附近，Schur complement 给出 \(s\times s\) 对称块作为法向坐标。光滑及预期余维保证横截性，所以
\[
 N_{X/\mathbb P^N}\simeq\operatorname{Sym}^2K^*\otimes\mathcal O_X(t).
\]
由
\[
 \det(\operatorname{Sym}^2K^*)=(\det K^*)^{s+1},\qquad
 \det K^*=\det E\otimes\det Q
\]
可得
\[
 (\det N_{X/\mathbb P^N})^2
 \simeq
 (\det E)^{2(s+1)}\otimes\mathcal O_X\!\bigl(m(s+1)t\bigr).
\]
定义半整数
\[
 b_i=a_i+\frac t2,\qquad D=\sum_i b_i.
\]
这里仅是次数记号，没有假定 \(\mathcal O(t)\) 存在平方根。伴随公式于是给出
\[
 K_X^{\otimes2}
 \simeq\mathcal O_X\!\left(2(s+1)D-2(N+1)\right).
 \tag{1}
\]
因为 \(H\) ample，\(K_X\) 平凡使括号内整数等于零。又
\[
 N=\frac{s(s+1)}2+3,
\]
故
\[
 \boxed{(s+1)(2D-s)=8.}
 \tag{2}
\]
对角次数 \(2b_i\geq1\) 给出 \(D\geq m/2\)，从而
\[
 \boxed{k(s+1)\leq8.}
 \tag{3}
\]
等式 (2) 中 \(2D-s\) 是正整数，故
\[
 s+1\mid8,\qquad s\in\{1,3,7\}.
\]
这一步不借助对称行列式环的 Gorenstein 奇偶判据，因而没有把该判据作为隐藏假设。

同一典范类计算也可由 [Benedetti–Filippini–Manivel–Tanturri，§2.3、Proposition 3.5–3.6](https://arxiv.org/pdf/1802.08430) 的扭曲轨道退化 locus 分辨率得到。本文用法向丛直接推导 (1)，并始终使用复余维 \(s(s+1)/2\)。

## 次数清单

所有 \(b_i\) 同为整数或同为半整数，且 \(b_i\geq1/2\)。这些条件与 (2)–(3) 给出以下全部非零秩格式。

| \(s\) | \(D\) | \(m\) | \(k\) | 无序 \((b_i)\) | 结果 |
| --- | --- | --- | --- | --- | --- |
| 1 | \(5/2\) | 3 | 2 | \((3/2,1/2,1/2)\) | 奇异 quintic hypersurface |
| 1 | \(5/2\) | 5 | 4 | \((1/2)^5\) | 奇异 quintic symmetroid |
| 3 | \(5/2\) | 5 | 2 | \((1/2)^5\) | Reye congruence |
| 7 | \(4\) | 8 | 1 | \((1/2)^8\) | 四个二次式交的二次 Veronese 嵌入 |

具体地，\(s=1\) 时 \(2\leq m\leq5\)。\(D=5/2\) 排除整数 \(b_i\)，半整数和的奇偶性要求 \(m\) 为奇数，因此只余 \(m=3,5\)。\(s=3\) 时 \(4\leq m\leq5\)，同样的奇偶性排除 \(m=4\)。\(s=7\) 时 (3) 已强迫 \(k=1,m=8\)，所有 \(b_i\) 必取最小值。

因此“余维任意”并没有留下无穷格式。这里的分类来自典范类、整数性和条目正性，不是固定大小后的计算机枚举。

## 余秩一分支必有奇点

两个 \(s=1\) 格式的行列式次数都是 \(2D=5\)，定义 \(\mathbb P^4\) 中的 quintic。其 corank-at-least-two locus 必落在行列式超曲面的奇异 locus。

对一般矩阵，扭曲对称退化 locus 的 [Harris–Tu，Theorem 1 和 Theorem 10](https://backend.production.deepblue-documents.lib.umich.edu/server/api/core/bitstreams/bd1a49fd-4d49-4a44-8abb-7b620fffa224/content) 给出
\[
 [D_{m-2}(A)]=4\bigl(c_1c_2-c_3\bigr),
 \qquad c_i=e_i(b_1H,\ldots,b_mH).
 \tag{4}
\]
Theorem 10 的 squaring principle 正是允许半整数 \(b_i\) 的扭曲版本。代入两行分别为
\[
\begin{aligned}
 (b_i)&=(3/2,1/2,1/2):&
 (c_1,c_2,c_3)&=(5H/2,7H^2/4,3H^3/8),&
 [D_1]&=16H^3;\\
 (b_i)&=(1/2)^5:&
 (c_1,c_2,c_3)&=(5H/2,5H^2/2,5H^3/4),&
 [D_3]&=20H^3.
\end{aligned}
\]
全部允许次数正，所以相应对称矩阵丛由全局截面生成；一般截面对秩分层横截。(4) 非零，说明一般矩阵确有一维的次级退化 locus，故其 quintic 奇异。

这还排除了特殊矩阵偶然给光滑 quintic 的可能。固定格式的所有矩阵组成不可约仿射空间，非零行列式定义的五次超曲面族中光滑性为开条件。若有一个光滑成员，则一般成员也光滑，与上面的非零退化类矛盾。行列式恒零者当然不满足三折叠和预期余维假设。

## 余秩七分支的非原始性

\(m=8,k=1\) 时全部条目都是线性式。若条目张成的线性系统在 \(\mathbb P^{31}\) 上有基点，则该点矩阵秩为零，所有二阶子式的一阶导数均消失，与光滑性矛盾。故条目给出线性嵌入
\[
 \mathbb P^{31}\hookrightarrow\mathbb P\!\left(\operatorname{Sym}^2\mathbb C^8\right)=\mathbb P^{35}.
\]
rank-one 对称矩阵 locus 是 \(v_2(\mathbb P^7)\)。因此 \(X\) 是这个 Veronese variety 的余维四线性截面，其在 \(\mathbb P^7\) 中的原像 \(Y\) 是四个二次超曲面的光滑完全交。限制极化满足
\[
 H=2\mathcal O_Y(1),
\]
所以它被原始性假设排除。

其数值可供对照：对 \(A=\mathcal O_Y(1)\)，有 \(A^3=16,c_2(Y)A=64\)，故这个非原始嵌入的 \(H^3=128,c_2(Y)H=128\)。

## Reye 分支的几何与数值

\(m=5,k=2\) 时，光滑性同样排除所有线性条目的共同零点。因此 \(\mathbb P^9\) 线性嵌入 \(\mathbb P^{14}=\mathbb P(\operatorname{Sym}^2\mathbb C^5)\)，\(X\) 是 rank-at-most-two 对称矩阵 variety 的余维五线性截面。

映射
\[
 \mathbb P^4\times\mathbb P^4\longrightarrow\mathbb P^{14},
 \qquad ([u],[v])\longmapsto[uv^{\mathsf T}+vu^{\mathsf T}]
\]
给出交换两因子 involution 的商。它的像就是上述 rank-at-most-two variety。rank-one locus 来自对角线；光滑 \(X\) 避开该 locus，所以拉回得到 étale 二重覆盖
\[
 \pi:Y\longrightarrow X.
\]
其中 \(Y\subset\mathbb P^4\times\mathbb P^4\) 是五个交换对称的 \((1,1)\) 方程的光滑完全交，且
\[
 \pi^*H=x+y,
 \qquad x=c_1\mathcal O(1,0),\quad y=c_1\mathcal O(0,1).
\]
一般五个对称方程的零 locus 光滑；其在对角线上的限制是 \(\mathbb P^4\) 中五个一般二次式，因此没有共同零点。这也直接证明该分支非空。

Lefschetz 给出 \(\operatorname{Pic}(Y)=\mathbb Zx\oplus\mathbb Zy\)。交换 involution 在 \(H^2(Y,\mathbb Q)\) 的不变子空间恰为 \(\mathbb Q(x+y)\)，故 \(h^{1,1}(X)=1\)。\(Y\) 的两项结构层上同调为零，因而 \(X\) 也满足 \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\)。由 étale 覆盖得 \(\chi(\mathcal O_X)=0\)，于是 \(h^0(K_X)=1\)；配合 (1) 给出的 \(K_X^{\otimes2}\simeq\mathcal O_X\)，可再推出 \(K_X\simeq\mathcal O_X\)。

在 \(\mathbb Z[x,y]/(x^5,y^5)\) 中，
\[
 [Y]=(x+y)^5,\qquad
 c(TY)=\frac{(1+x)^5(1+y)^5}{(1+x+y)^5},
\]
所以
\[
 c_2(Y)=5xy,\qquad c_3(Y)=-5xy(x+y).
\]
取 \(x^4y^4\) 的系数得
\[
\begin{aligned}
 \int_Y(x+y)^3&=\binom84=70,\\
 \int_Yc_2(Y)(x+y)&=5\binom63=100,\\
 e(Y)&=-5\binom63=-100.
\end{aligned}
\]
étale 覆盖使三项均除以二，得到
\[
 H^3=35,\qquad c_2(X)H=50,\qquad e(X)=-50.
\]
故 \(h^{2,1}(X)=26\)。Riemann–Roch 和 Kodaira 消失给出
\[
 h^0(X,H)=\frac{35}{6}+\frac{50}{12}=10.
\]
\(H\) 的原始性也不需额外引用：若 \(H=nL\)，\(n\geq2\)，则 \(n^3\mid H^3=35\)，不可能。

这与 [Kapustka，Theorem 5.2 和 Remark 5.3](https://arxiv.org/pdf/0802.3669) 的 \(\rho=1,h^{1,2}=26\) 及无分歧二重覆盖描述一致。矩阵线性截面的光滑参数构成 Grassmannian 的非空 Zariski 开集；它不可约。因此上述不变量也适用于任意满足定理假设的光滑成员，不限一般选择。

这里 \(\pi_1(X)\simeq\mathbb Z/2\)：覆盖空间 \(Y\) 是 ample 完全交，因 Lefschetz 单连通。主问题允许有限非平凡基本群，所以这是真正处在题面范围内的 \(\rho=1\) 例子。

## 算术 Gorenstein 数据

通用 \(5\times5\) 对称矩阵 rank-at-most-two locus 的余秩为奇数 \(3\)，故其标准坐标环为 Gorenstein；其分辨率末项为 \(S(-10)\)。这一点见 [Benedetti–Filippini–Manivel–Tanturri，Proposition 3.5](https://arxiv.org/pdf/1802.08430)，其引用 Weyman 的对称行列式分辨率。余维五的适当线性截面给出正则序列，因而 \(X\subset\mathbb P^9\) 仍是算术 Gorenstein，且 \(\omega_X=\mathcal O_X\)。

由余维 \(6\)、次数 \(35\) 及对称 socle-degree-four \(h\)-向量得到
\[
 h_X(z)=1+6z+21z^2+6z^3+z^4,
\]
以及 Hilbert 级数
\[
 \operatorname{Hilb}_{R_X}(z)
 =\frac{1+6z+21z^2+6z^3+z^4}{(1-z)^4}
 =\frac{1-50z^3+175z^4-252z^5+175z^6-50z^7+z^{10}}{(1-z)^{10}}.
\]
它没有二次方程，并有 \(50\) 个线性独立的最小三次生成元；这也可直接由
\[
 h^0(2H)=55,\qquad h^0(3H)=170
\]
与 \(\mathbb P^9\) 的二次、三次多项式维数比较。显示的 Hilbert 分子本身不被额外解释为某个未经核实的纯 Betti 表。

## 适用边界

* 定理只涵盖分裂丛、所有允许条目次数正、预期余维、普通射影空间上的单个对称秩条件。
* 非分裂丛、允许零或负次数的稀疏格式、非预期余维、额外方程、加权射影 ambient 均未分类。
* 取 \(k=0\) 会回到全部条目同时为零的完全交问题；本记录将其排除，不把它作为新的非完全交分支。
* 原始性发挥不可替代的作用：它移除余维 \(28\) 的 Veronese 四 quadric 嵌入，而非仅仅消去一个记号冗余。
* 这是一个实际 \(\rho=1\)、任意格式起步的有界类，不是全局 Hodge 有界性定理。尚无把任意原始算术 Gorenstein Calabi–Yau 三折叠转成此格式的论证。

本记录的格式约束和分类推导已写全；一般性结论仍限于显示的假设，未进行独立复核。
