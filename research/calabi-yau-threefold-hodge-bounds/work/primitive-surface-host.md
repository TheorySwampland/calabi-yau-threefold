# 本原截面与 Fano 三维宿主

日期：2026-10-12。第十二批新推导；目标是利用真正光滑 CY 的本原极化，而不是只约束形式 Hilbert 向量。结论是一个有额外几何前提的实际有界性定理，尚未经独立复核。

## 条件定理

设 \(X\) 是光滑连通复射影三维簇，满足

\[
K_X\simeq\mathcal O_X,\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

设 \(L\) 是本原 ample 线丛，且 \(|L|\) 有光滑成员 \(S\)。这里“本原”至少要求不存在 \(k>1\) 和 \(M\in\operatorname{Pic}X\) 使 \(L=M^{\otimes k}\)；若 \(\rho(X)=1\)，取自由部分的 ample 生成元当然满足此条件。

额外假设：同一个抽象曲面 \(S\) 可以作为光滑有效 Cartier 除子嵌入某个正常 canonical Gorenstein Fano 三维簇 \(W\)，并存在 ample Cartier 线丛 \(H\) 及正整数 \(r,m\) 满足

\[
-K_W=rH,\qquad S\in|mH|.
\]

则必有

\[
\boxed{m=r+1},\qquad
\boxed{L^3=(r+1)H^3},\qquad
\boxed{c_2(X)\cdot L=(r+1)\left(\frac{24}{r}+rH^3\right)}.
\]

**一般宿主结论。** 不要求 \(W\) 的 Picard 秩为一。由 canonical Fano 三维簇的反典范体积上界，得到

\[
\boxed{L^3\le144,\qquad c_2(X)\cdot L\le192,\qquad h^0(X,L)\le40}.
\]

若 \(L\) 很充足，则完整嵌入余维 \(c\le36\)。

**光滑秩一宿主的改进。** 若进一步假设 \(W\) 光滑且 \(\operatorname{Pic}W=\mathbb Z[H]\)，则由 Fano 三维簇分类，得到

\[
\boxed{L^3\le44,\qquad c_2(X)\cdot L\le92,\qquad h^0(X,L)\le15}.
\]

若 \(L\) 很充足，此时完整线性系嵌入的余维自动满足 \(c=h^0(L)-4\le11\)。两个版本都不需要预先固定余维，不需要 \(X\) 是 complete intersection 或 Pfaffian，不需要其截面环由一次元生成，也不需要 \(S\) 的 Picard 秩为一。定理对 \(X\) 是否能延拓成四维 Fano 没有要求。

本条件类内的 \(44\) 和 \(92\) 均能达到，见下文的次数二十二 Fano 双覆盖例子。

## 本原性传到光滑 ample 截面

**引理。** 设 \(V\) 是光滑复射影三维簇，\(D\subset V\) 为光滑 ample 除子。如果线丛 \(A\in\operatorname{Pic}V\) 的限制 \(A|_D\) 是某个线丛的 \(k\) 次幂，那么 \(A\) 本身也是某个线丛的 \(k\) 次幂。

**证明。** 有限系数 weak Lefschetz 给出单射

\[
H^2(V,\mu_k)\longrightarrow H^2(D,\mu_k).
\]

Kummer 序列给出与限制兼容的单射

\[
\operatorname{Pic}V/k\operatorname{Pic}V\hookrightarrow H^2(V,\mu_k),
\qquad
\operatorname{Pic}D/k\operatorname{Pic}D\hookrightarrow H^2(D,\mu_k).
\]

假设说明 \(A\) 的 Kummer 类限制到 \(D\) 后为零，故在 \(V\) 上已为零，即 \(A\in k\operatorname{Pic}V\)。证毕。

这也可表述为 Picard 限制映射的饱和性。[Ravindra–Srinivas，§5(ii)](https://arxiv.org/pdf/math/0511134) 在更一般的正常射影情形明确记录了三维时无挠余核，并说明可以使用有限系数 Lefschetz 证明。上面的光滑 ample 情形适用于任意光滑成员，不需要取非常一般成员；Kummer 证明也避免对 Picard 群是否含挠元作额外假设。

因为 \(S\in|L|\) 且 \(K_X=0\)，adjunction 给出

\[
K_S=L|_S.
\]

所以在主定理的条件下，\(K_S\) 在 \(\operatorname{Pic}S\) 中不可写成大于一次的线丛幂。这是复向量空间上的 conormal Ext 消失没有直接记录的整系数条件。

## 宿主的除子倍数

从 \(S\subset W\) 一侧应用 adjunction：

\[
K_S=(K_W+S)|_S=(m-r)H|_S.
\]

两边与 ample 类 \(H|_S\) 相交，因 \(K_S=L|_S\) ample，得到 \(m-r>0\)。如果 \(m-r>1\)，则 \(L|_S\) 是 \(H|_S\) 的 \(m-r\) 次幂。上面的引理迫使 \(L\) 也是 \(m-r\) 次幂，与本原性矛盾。因此

\[
m-r=1.
\]

这里不是先假定 \(\operatorname{Pic}S=\mathbb Z[H|_S]\) 再比较生成元。即使曲面存在很多额外除子，只要上述两个光滑 ample 嵌入存在，整系数 Lefschetz 就排除了 \(m-r>1\)。

## 奇异宿主的 Hilbert 多项式计算

这一步使用本批协作所得的推广：无需在奇异 \(W\) 上引入普通切丛 Chern 类，也无需假定 \(\rho(W)=1\)。记 \(v=H^3\)，以及

\[
P(t)=\chi(W,\mathcal O_W(tH)).
\]

因为 \(H\) 是 Cartier 线丛，\(P(t)\) 是三次 Hilbert 多项式，最高项为 \(vt^3/6\)。Canonical 奇点是 Cohen–Macaulay，且 Gorenstein 条件给出 \(\omega_W=\mathcal O_W(-rH)\)；Serre 对偶因此给出

\[
P(-r-t)=-P(t).
\]

Fano 的 Kawamata–Viehweg 消没给出 \(P(0)=\chi(\mathcal O_W)=1\)。这三项事实唯一决定整个三次多项式：

\[
P(t)=\frac v6t^3+\frac{rv}{4}t^2
+\left(\frac{r^2v}{12}+\frac2r\right)t+1.
\]

已经由本原性知道 \(m=r+1\)。利用 Cartier 除子的结构层序列和上面的对偶性，

\[
\chi(\mathcal O_S)=P(0)-P(-m)=1+P(1),
\qquad K_S^2=mv.
\]

在光滑曲面 \(S\) 上应用 Noether 公式，并使用 \(S\subset X\) 的切丛序列，得到

\[
12\chi(\mathcal O_S)=K_S^2+c_2(S)
=2L^3+c_2(X)L.
\]

因此

\[
\begin{aligned}
c_2(X)L
&=12\bigl(1+P(1)\bigr)-2(r+1)v\\
&=(r+1)\left(\frac{24}{r}+rv\right).
\end{aligned}
\]

这里 \(c_2(X)\) 和 \(c_2(S)\) 始终是光滑簇的普通 Chern 类。\(W\) 的贡献完全通过线丛 Euler 特征多项式计算。

由 [Jiang–Zhang–Zou，Theorem 1.1(1)](https://arxiv.org/pdf/2510.06856)，\(V:=(-K_W)^3=r^3v\le72\)。于是对任意正整数 \(r\)，

\[
L^3=\frac{r+1}{r^3}V\le144,
\]

\[
c_2(X)L
=24\left(1+\frac1r\right)+\frac{r+1}{r^2}V
\le48+144=192.
\]

再由 \(h^0(X,L)=(2L^3+c_2(X)L)/12\)，得到 \(h^0(X,L)\le40\)。\(144\)、\(192\) 在此仅作为统一上界，不声称达到。

顺便，宿主的奇点在这些假设下只能孤立且避开 \(S\)：若局部环 \(A/(f)\) 正则且 \(f\) 定义 Cartier 除子，则 \(\operatorname{edim}A\le\operatorname{edim}(A/(f))+1=\dim A\)，所以 \(A\) 正则。因此 \(S\cap\operatorname{Sing}W=\varnothing\)；而 ample 除子与任何正维射影闭子簇相交，故 \(\operatorname{Sing}W\) 不含正维分支。这个观察与 adjunction 相容，但主计算不要求给奇点另作分类。

## 光滑宿主的 Chern 数计算

记 \(v=H^3\)、\(b=c_2(W)\cdot H\)，并设

\[
d=L^3=K_S^2,\qquad C=c_2(X)\cdot L.
\]

由于 \(m=r+1\)，

\[
d=((m-r)H|_S)^2=mv.
\]

从 \(S\subset X\) 的切丛序列及 \(c_1(X)=0\)，

\[
c_2(S)=\big(c_2(X)+L^2\big)|_S,
\qquad \int_Sc_2(S)=C+d.
\]

从 \(S\subset W\) 的切丛序列，

\[
c_2(S)=\big(c_2(W)-c_1(W)S+S^2\big)|_S,
\]

故

\[
\int_Sc_2(S)=mb-rm^2v+m^3v
=mb+m^2v.
\]

于是

\[
C=mb+(m^2-m)v=m(b+rv).
\]

Fano 消没给出 \(\chi(\mathcal O_W)=1\)，三维 Riemann–Roch 给出 \(c_1(W)c_2(W)=24\)，所以 \(rb=24\)。代入即得主定理公式。

进一步，由 \(X\) 的 Kodaira 消没和 Riemann–Roch，

\[
h^0(X,L)=\frac{2d+C}{12}
=\frac{r+1}{12}\left((r+2)v+\frac{24}{r}\right).
\]

计算只使用实际光滑簇的 Chern 类；这里没有将形式 Hilbert 系数解释为奇异簇 Chern 数的问题。

## 光滑秩一宿主的数值改进

所需 Fano 分类输入只有下表的第二列。可参见原始分类 [Iskovskikh，Fano 3-folds I](https://www.mathnet.ru/eng/im1823)、[Fano 3-folds II](https://www.mathnet.ru/eng/im1778)，以及 [Mukai，Theorem 2、Proposition 1](https://www.math.stonybrook.edu/~mmovshev/BOOKS/PNAS-1989-Mukai-3000-2.pdf)。一个带有全部模型和数值、并重新构造各族的 primary source 是 [De Biase–Fatighenti–Tanturri，Table 1 中 1–1 至 1–17](https://arxiv.org/pdf/2009.13382)，其 \((-K_W)^3\) 数据除以 \(r^3\) 即得 \(H^3\)。

| Fano 指数 \(r\) | 最大 \(H^3\) | 强制 \(m\) | 最大 \(d\) | 最大 \(C\) | 最大 \(h^0(L)\) |
| --- | --- | --- | --- | --- | --- |
| 1 | 22 | 2 | 44 | 92 | 15 |
| 2 | 5 | 3 | 15 | 66 | 8 |
| 3 | 2 | 4 | 8 | 56 | 6 |
| 4 | 1 | 5 | 5 | 50 | 5 |

因此 \(d\le44\)、\(C\le92\) 是光滑秩一宿主类范围内的统一上界。若进一步假设 \(L\) 很充足，则这些 \(X\) 均能放入 \(\mathbb P^{14}\)，且 Hilbert 多项式

\[
P_{X,L}(n)=\frac d6n^3+\frac C{12}n
\]

仅有有限种可能。对应有限个 Hilbert scheme 的光滑族部分给出有界参数空间，故本条件类的 Hodge 数有统一上界。这一有界性结论无需增加新的显式 Euler 数不等式。一般 canonical 宿主版本同理，只需将 \(\mathbb P^{14}\) 换成 \(\mathbb P^{39}\)。

Hodge 有界性本身不要求 $L$ 很充足：上述 $L^3\le144$ 已经满足 [crepant-bounded-family.md](crepant-bounded-family.md) 的有界 nef 体积判据，直接应用于光滑 $X$ 即可。很充足假设只用于这里对原完整线性系的环境维数和余维作显式估计。

## 达到上界的高余维例子

取光滑 Picard 秩一、指数一、次数二十二的 Fano 三维簇 \(W=V_{22}\)，记 \(H=-K_W\)。其 \(|H|\) 是到 \(\mathbb P^{13}\) 的嵌入；该模型的原始构造和分类见 [Mukai，Theorem 1 及 §3](https://www.math.stonybrook.edu/~mmovshev/BOOKS/PNAS-1989-Mukai-3000-2.pdf)。这里使用的是已知循环覆盖构造：[Cynk，Cyclic coverings of Fano threefolds，Theorem 1](https://doi.org/10.4064/ap80-0-9) 同时证明覆盖为光滑 CY、Picard 数保持以及 Euler 数公式。取光滑 \(B\in|2H|\)，令

\[
f:X\longrightarrow W
\]

是以 \(B\) 为分歧除子的双覆盖，设 \(L=f^*H\)。局部方程为 \(t^2=b\)；分歧光滑保证 \(X\) 光滑，覆盖公式给出 \(K_X=f^*(K_W+H)=0\)。又有

\[
f_*\mathcal O_X=\mathcal O_W\oplus\mathcal O_W(-H)
=\mathcal O_W\oplus K_W,
\]

所以由 Fano 消没及 Serre 对偶得到 \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\)。\(H^0(X,L)=H^0(W,H)\oplus\mathbb C t\) 定义 \(X\hookrightarrow\mathbb P^{14}\)：底空间由 \(|H|\) 分开，不同覆盖点由 \(t\) 分开，在分歧处 \(t\) 又分开覆盖方向的切向量。

为核定 Picard 群，考虑

\[
p:Y=\mathbb P_W(\mathcal O_W\oplus H)\longrightarrow W,
\qquad \xi=\mathcal O_Y(1).
\]

\(|\xi|\) 收缩异常截面 \(E\sim\xi-p^*H\) 到射影锥顶点。一般 \(X\in|2\xi|\) 避开 \(E\)，且经配方就是上述双覆盖。\(\xi\) big 且 globally generated；[Ravindra–Srinivas，Theorem 2(a),(c)](https://arxiv.org/pdf/math/0511134) 应用于这个四维宿主，给出

\[
\operatorname{Pic}X=\operatorname{Pic}Y/\mathbb Z[E]
=\mathbb Z[\xi|_X]=\mathbb Z[L].
\]

因此这里 \(L\) 确实本原，\(\rho(X)=1\)。\(t=0\) 的截面 \(S\subset X\) 同构于 \(B\subset W\)，正好满足条件定理的 \(m=2\)。于是

\[
(L^3,c_2(X)L,h^0(L),c)=(44,92,15,11).
\]

由 \(e(W)=4\) 及 Cynk 的覆盖公式，此例还有 \(e(X)=-128\)、\(h^{1,1}(X)=1\)、\(h^{2,1}(X)=65\)。这些是例子本身的数值，不是本条件类的 Hodge 上界。

这个例子说明所述数值上界在条件类内达到，并且条件类已包含余维十一的真正光滑 primitive Picard 秩一 CY；无需声称所有此类 \(X\) 都不能延拓。

## 更一般秩一宿主的二分

假设 \(W\) 仅是光滑射影三维簇，\(\operatorname{Pic}W=\mathbb Z[H]\)，\(H\) ample，且同一个 \(S\) 属于 \(|mH|\)。写 \(K_W=kH\)。同一证明给出

\[
m+k=1.
\]

由于 \(m\ge1\)，只能有 \(k\le0\)。若 \(k<0\)，\(W\) 是 Fano，已落入上述有界条件类。若 \(k=0\)，则 \(m=1\)，且 \(W\) 本身又是题面中的 CY：\(H^1(\mathcal O_S)=0\)，ample Lefschetz 给出 \(H^1(\mathcal O_W)=0\)，再由 \(K_W=0\) 和 Serre 对偶得到 \(H^2(\mathcal O_W)=0\)。

所以换一个光滑、Picard 群由 ample 类生成的三维宿主，只会得到“Fano 宿主的有界情形”或“另一个 CY 宿主”。它不能通过一个一般型秩一宿主产生新的无界序列。

## 适用边界

对于由无基点 Cartier 除子构成的 complete intersection，任意余维已有更一般的有界性机制：[Borisov–Li，Theorem 5.2](https://arxiv.org/pdf/1404.7490) 允许 \(X\) 为任意维数的 bpf-big Fano 宿主中、满足 \(\sum D_i=-K_P\) 的 scheme-theoretic intersection 的连通分支，在固定 \(\dim X\) 时得到不依赖余维的双有理有界性；其假设包含 \(X\) 的 Gorenstein canonical 奇点和 \(K_X=0\)。该机制及 stringy Hodge 推论见 [crepant-bounded-family.md](crepant-bounded-family.md)。本札记不重新证明该 complete-intersection 机制：我们的前提施加在光滑截面 \(S\) 的三维宿主上，不假定 \(X\) 是 complete intersection，并且给出本原极化的显式 \(c_2L\) 上界。一般 AG 非 complete-intersection 情形仍未解决。

* 需要 \(|L|\) 本身具有光滑成员。若只知道 \(|aL|\) 对某个 \(a>1\) 有光滑成员，adjunction 给出的是 \(K_S=aL|_S\)，上述本原性反证不再成立。
* 宿主 \(W\) 的存在及 \(-K_W=rH\)、\(S\sim mH\) 这两个 Cartier 整数比例关系是实质额外假设。本札记没有证明任意 smooth primitive Picard 秩一 CY 的典范超平面截面都满足它们。
* 一般 canonical 宿主版本允许 \(\rho(W)>1\)，但仍要求 \(K_W\) 与 \(S\) 同处一条 Cartier 整数方向。若仅给出任意高 Picard 秩 Fano 宿主，缺少这个比例前提，就不能从饱和性推出 \(m-r=1\)。
* \(H\) 必须是 Cartier 线丛；不能将 \(\mathbb Q\)-Cartier Weil 类的形式根直接放入 Kummer 或 Picard 饱和论证。
* 本结果没有从 \(\operatorname{Ext}^{c+1}_P(I/I^2,P)_{-c-4}=0\) 推出宿主存在，也没有给出该 Ext 条件本身的跨余维上界。新的有效输入是光滑 ample 限制中的整系数本原性。
* \(X\) 延拓成四维簇，与 \(S\) 同时具有另一个三维宿主是不同条件；这里无需把后者误认为前者。
