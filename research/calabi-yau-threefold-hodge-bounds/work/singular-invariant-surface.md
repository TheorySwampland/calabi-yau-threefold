# 奇异不变曲面的正规化

日期：2026-10-12。

状态：下面给出完整推导，依赖标准三维 flop、log flip 终止、log abundance，以及文中定位的横截面 GSV 不等式；尚待独立复核。本笔记把 [smooth-invariant-surface.md](smooth-invariant-surface.md) 的曲面结论扩展到任意奇异素因子。无须假设曲面正规、canonical 或 slc。

## 结论

设 \(X\) 为光滑复射影三维簇，\(K_X\sim0\)，\(D\) 为非数值平凡的 nef \(\mathbb Q\)-因子，且 \(\nu(D)=1\)。设 \(\mathcal F\) 为余维一、无 dicritical 奇点的叶状结构，其法丛满足

\[
N_{\mathcal F}\equiv kD,\qquad k>0.
\]

若 \(S\subset X\) 是约化、不可约的代数不变曲面，且其正规化不是 uniruled，则

\[
D\cdot S^2=0,\qquad n(D)\le2.
\]

因此，在已有的剩余分支 \(n(D)=3\) 中，**每一个代数不变素曲面的正规化都必须是 uniruled**。

这一步本身不需要 \(c_2(X)\cdot D=0\)、\(\kappa(D)=-\infty\) 或 \(\mathcal F\) 的 canonical 性；这些是原剩余分支的背景条件。这里只使用无 dicritical 奇点、法丛的数值类及 \(n(D)=3\)。

证明分为两个独立部分：叶状结构给出 \(D\cdot S^2\le0\)，而曲面正规化与三维 MMP 给出如下更一般的几何命题。

**几何命题。** 在上述 \(X,D\) 上，设 \(S\) 是任意素因子，正规化不是 uniruled。若 \(D\cdot S^2\le0\)，则等号成立；存在有限串 \(D\)-平凡的光滑三维 flop，把 \(S\) 变为 nef 且 semiample 的素因子 \(S'\)，其中 \(1\le\nu(S')\le2\)。特别地，\(n(D)\le2\)。

## 导子与极小解消

本节不使用叶状结构。记

\[
\nu:\bar S\longrightarrow S,\qquad
\mu:T\longrightarrow\bar S,\qquad
g=\nu\circ\mu,
\]

其中 \(\mu\) 是正规曲面 \(\bar S\) 的极小解消。极小解消不要求例外集为简单正规交叉；这是下面相对 nef 性成立的合适模型。

由于 \(S\) 是光滑三维簇中的 Cartier 因子，它是 Gorenstein，且伴随公式给出

\[
K_S=(K_X+S)|_S\sim S|_S.
\]

有限态射的对偶性与导子理想给出有效 Weil 因子 \(B\ge0\)，使

\[
\nu^*K_S=K_{\bar S}+B.
\tag{1}
\]

这里右侧的和是 Cartier；不要求 \(K_{\bar S}\) 或 \(B\) 分别为 \(\mathbb Q\)-Cartier。具体地，有限对偶性把 \(\omega_{\bar S}\) 识别为 \(\mathcal Hom_S(\nu_*\mathcal O_{\bar S},\omega_S)\)。由于 \(\omega_S\) 可逆，另一个因子是导子理想；在正规化的余维一处，它等于 \(\mathcal O_{\bar S}(-B)\)。这就得到 (1)。可参见 [Stacks Project 的有限对偶模公式](https://stacks.math.columbia.edu/tag/0BUK)。

设 \(B_T\) 为 \(B\) 在 \(T\) 上的严格变换。按兼容的典范因子选择，可以写成

\[
K_T+B_T=g^*K_S+A,
\tag{2}
\]

其中 \(A\) 是 \(\mu\)-例外因子。关键是

\[
A\le0.
\tag{3}
\]

证明如下。对每一个 \(\mu\)-例外不可约曲线 \(E\)，例外交矩阵负定，所以 \(E^2<0\)。极小性排除了光滑有理 \((-1)\)-曲线。由光滑曲面上的伴随公式，

\[
K_T\cdot E=2p_a(E)-2-E^2\ge0.
\]

又因 \(B_T\) 有效且不含例外分量，\(B_T\cdot E\ge0\)。因此 (2) 中的例外因子 \(A\) 是 \(\mu\)-nef。曲面负性引理推出 \(A\le0\)。于是

\[
g^*K_S=K_T+B_T+Z,
\qquad Z=-A\ge0.
\tag{4}
\]

这里的有效性对任意曲面奇点成立。它并非从 lc discrepancy 界推出，而是来自极小解消的相对 nef 性。

现在假设 \(\bar S\) 不是 uniruled。令 \(p:T\to T_0\) 为光滑曲面的极小化。由于 \(T_0\) 非 uniruled，\(K_{T_0}\) nef，且

\[
K_T=p^*K_{T_0}+E_0,\qquad E_0\ge0.
\]

将 (4) 改写为

\[
M:=g^*(S|_S)=P+E,
\quad
P=p^*K_{T_0}\ \text{nef},
\quad
E=E_0+B_T+Z\ge0.
\tag{5}
\]

等式只需按线性或数值等价理解。令 \(L=g^*(D|_S)\)。由于 \(L\) nef，

\[
D\cdot S^2=L\cdot M=L\cdot P+L\cdot E\ge0.
\tag{6}
\]

因此，假设 \(D\cdot S^2\le0\) 自动强化为等号；并且

\[
L\cdot P=0,\qquad L\cdot E_i=0
\quad\text{对每一个 }E_i\subset\operatorname{Supp}E.
\tag{7}
\]

## 负交曲线与 flop

仍假设 \(\bar S\) 非 uniruled 且 \(D\cdot S^2=0\)。若不可约曲线 \(C\subset X\) 满足 \(S\cdot C<0\)，则 \(C\subset S\)。取 \(T\) 上任一条支配 \(C\) 的曲线 \(\widetilde C\)。即使 \(C\) 位于 \(S\) 的非正规轨迹中，也可以这样取曲线；其到 \(C\) 的一般次数为正。投影公式给出

\[
M\cdot\widetilde C
=\deg(\widetilde C/C)(S\cdot C)<0.
\]

由 (5)，一条不在 \(\operatorname{Supp}E\) 中的曲线与 \(M=P+E\) 的交数非负。因此 \(\widetilde C\) 必须是 \(E\) 的分量，再由 (7) 得

\[
D\cdot C=0.
\tag{8}
\]

同时，所有 \(S\)-负交曲线都在有限多个 \(E_i\) 的像中。因此负交曲线只有有限条。

取充分小的有理数 \(\varepsilon>0\)，使 \((X,\varepsilon S)\) klt。运行该三维对的 MMP。每一个负极端射线都由 \(S\)-负交曲线生成。上一段说明收缩的例外集只能是一维的有限曲线并：不可能是纤维型收缩，也不可能是除子收缩。因 \(K_X\sim0\)，每一步 flip 实际上都是 flop。

这里使用三维光滑 flop 保持光滑性：[Kollár, *Flops*, Theorem 2.4](https://doi.org/10.1017/S0027763000001240)。因此后续模型仍是光滑、\(K\sim0\) 的射影三维簇；无须控制 \(S\) 的奇点类型是否保持。

由 (8)，\(D\) 在收缩的全部曲线上数值平凡。极端收缩的下降性质给出共同底空间上的 \(\mathbb Q\)-Cartier 类，其在 flop 两侧的拉回分别是 \(D\) 与严格变换 \(D'\)。等价地，在共同解消上两者的拉回相等。因此 \(D'\) 仍 nef，并且

\[
\nu(D')=1,\qquad
D'\cdot(S')^2=D\cdot S^2=0.
\tag{9}
\]

下降也可直接从相对 base-point-free 定理得到：对该收缩，\(D\) 相对 nef 且数值平凡，而 \(aD-(K_X+\varepsilon S)\) 相对 ample。足够可除的倍数因而沿收缩下降。关于收缩与相对下降，参见 [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 1.1 与 §16](https://arxiv.org/abs/0909.4445)。

交数不变性可在共同解消上由投影公式计算。也可注意到小收缩只把有限条曲线压到有限个点；在共同底空间上，\(S^2\) 与 \((S')^2\) 的推前作为一维循环相同，故与下降的 \(D\) 配对相同。相同论证保持 \(D^2\equiv0\)。

因为 \(S'\) 与 \(S\) 双有理，其正规化仍非 uniruled。于是 (5)–(8) 可以在每一个新模型上重新应用，所有后续步骤也都是 \(D\)-平凡的光滑 flop。

三维 klt log flip 终止定理保证此过程有限：[Kawamata, *Termination of log flips for algebraic 3-folds*](https://doi.org/10.1142/S0129167X92000308)。最终得到 \(S'\) nef。对 klt 对 \((X',\varepsilon S')\) 使用三维 log abundance，得到 \(S'\) semiample。此处使用的是**有效边界 \(\varepsilon S'\) 的 abundance**；没有假设未知的 \(D\) abundance。参见 [Keel–Matsuki–McKernan, *Log abundance theorem for threefolds*](https://doi.org/10.1215/S0012-7094-94-07504-2) 及其 [修正](https://arxiv.org/abs/math/0302360)。

## 从 semiample 曲面得到零交曲线

由于 \(S'\) 是非零有效 nef 因子，\(\nu(S')\ge1\)。它不可能 big。否则按 Kodaira 引理写 \(S'\equiv A+F\)，其中 \(A\) ample、\(F\ge0\)，则

\[
D'\cdot(S')^2
\ge D'\cdot S'\cdot A
\ge D'\cdot A^2>0,
\]

与 (9) 矛盾。因此 \(\nu(S')\in\{1,2\}\)。令 \(f:X'\to Y\) 是 \(S'\) 给出的连通纤维态射。

* 若 \(\dim Y=2\)，则一般纤维是曲线，(9) 说明它与 \(D'\) 的交数为零。这些曲线覆盖 \(X'\)。
* 若 \(\dim Y=1\)，则一般纤维 \(F\) 光滑，伴随公式给出 \(K_F\sim0\)，故 \(F\) 是 K3 或阿贝尔曲面。限制 \(D'|_F\) nef，且平方为零。如果限制数值平凡，则 \(F\) 中的所有曲线均为零交曲线；否则在 K3 情形，nef 有理平方零类给出椭圆纤维化，在阿贝尔情形，其数值类给出椭圆子群的商。后一表述只要求数值纤维化，不要求任意 \(\operatorname{Pic}^0\) 扭转后的线丛 semiample。两种情形都在 \(F\) 上产生覆盖的 \(D'\)-零交曲线。

因此一般点处总存在 \(D'\)-零交曲线，\(n(D')\le2\)。通过上述共同拉回关系，这些曲线的严格变换给出 \(X\) 上的一般点处的 \(D\)-零交曲线。因此

\[
n(D)\le2.
\tag{10}
\]

这证明了几何命题。

## 不变曲面的 GSV 余因子

现在加入叶状结构。任取不变素曲面 \(S\)，不预设其正规化的双有理类型。局部取约化方程 \(f_i\) 和叶状结构的定义一形式 \(\omega_i\)。在 \(S\) 的光滑一般点，不变性给出

\[
\omega_i=h_i\,df_i\pmod {f_i}.
\tag{11}
\]

设 \(f_i=u_{ij}f_j\)、\(\omega_i=v_{ij}\omega_j\)。则在 \(S\) 上

\[
h_i=(v_{ij}/u_{ij})h_j.
\]

所以 \(h_i\) 给出 \(\bar S\) 上的非零有理截面

\[
s\in H^0_{\mathrm{rat}}
\bigl(\bar S,\nu^*(N_{\mathcal F}\otimes\mathcal O_X(-S))\bigr).
\tag{12}
\]

需要处理的是 \(S\) 非正规轨迹上可能出现的极点。设 \(C\) 是该轨迹或 \(\operatorname{Sing}\mathcal F\cap S\) 的曲线分量，在 \(C\) 的一般点取一般横截光滑曲面 \(\Sigma\)。在光滑三维簇上，non-dicritical 与 strongly non-dicritical 等价；横截的曲面叶状结构仍 non-dicritical。精确来源是 [Cascini–Spicer, *MMP for co-rank one foliations on threefolds*, Remark 2.13 与 Lemma 2.14](https://doi.org/10.1007/s00222-021-01037-1)。

记约化不变平面曲线芽为

\[
B=(S\cap\Sigma)_{\mathrm{red}}=\bigcup_iB_i.
\]

Brunella 的 non-dicritical GSV 不等式包含如下分支形式：

\[
\operatorname{GSV}(\mathcal F_\Sigma,B_i)
\ge I(B_i,B-B_i).
\tag{13}
\]

该形式在 [Brunella, *Some remarks on indices of holomorphic vector fields*, Proposition 6 的证明，pp. 533–536](https://dmle.icmat.es/pdf/PUBLICACIONSMATEMATIQUES_1997_41_02_17.pdf) 中给出：证明对任意子并 \(B'\subset B\) 建立 \(\operatorname{GSV}(\mathcal F_\Sigma,B')\ge I(B',B-B')\)。不能只用总 GSV 非负来代替这里的分支不等式。

写 \(f=f_i f_{\mathrm{rest}}\)。沿分支 \(B_i\)，(11) 中针对整条曲线 \(B\) 的余因子 \(h\) 与针对单支 \(B_i\) 的余因子相差 \(f_{\mathrm{rest}}\)。由 GSV 指数的定义，

\[
\operatorname{ord}_{B_i}(h)
=\operatorname{GSV}(\mathcal F_\Sigma,B_i)
-I(B_i,B-B_i)
\ge0.
\tag{14}
\]

若限制的一形式在饱和前含有一个全纯公因子，该因子只增加 (14) 左侧的消失阶。一般横截面可取成不在相关分支上恒等退化。因此 (14) 适用于原三维定义形式的余因子。

由 (14)，(12) 在正规化上所有余维一处均无极点。正规性保证其延拓为全局非零正则截面。因此存在有效 Cartier 因子

\[
G=\operatorname{div}(s)\ge0,
\qquad
\mathcal O_{\bar S}(G)
\simeq\nu^*(N_{\mathcal F}\otimes\mathcal O_X(-S)).
\tag{15}
\]

与 (1) 合并，常见的叶状结构伴随记号可写为

\[
\nu^*N_{\mathcal F}=K_{\bar S}+\Delta,
\qquad
\Delta=B+G\ge B.
\tag{16}
\]

这里既没有把导子漏掉，也没有假设 \((\bar S,\Delta)\) 是 lc。后者不在论证中使用。

把 (15) 与 \(\nu^*D\) 配对，利用 \(N_{\mathcal F}\equiv kD\) 和 \(D^2\equiv0\)，得到

\[
0\le\nu^*D\cdot G
=D\cdot N_{\mathcal F}\cdot S-D\cdot S^2
=-D\cdot S^2.
\tag{17}
\]

这证明所需的 \(D\cdot S^2\le0\)。若 \(\bar S\) 非 uniruled，(6) 与 (17) 迫使等号成立，随后几何命题给出 (10)，完成主结论。

## 剩余范围

在 \(n(D)=3\) 分支中，本结果已经排除非 uniruled 正规化的所有代数不变素曲面，包含非正规曲面和任意孤立曲面奇点。条件“\(S\) 光滑”不再是瓶颈。

对紧致椭圆 everywhere-Kupka 鞍结曲线，[强 Kupka separatrix 的代数化](kupka-strong-separatrix.md) 已证明强法特征线为挠、强 separatrix 收敛，并由 Pereira 定理及曲面拉回排除得到代数化；弱 separatrix 无须收敛。其闭包仍可能沿曲线返回弱分支，故须保留正规化。[强 Kupka separatrix 的有理正规化](kupka-rational-normalization.md) 进一步排除正规化为有理曲面且拉回 \(N_{\mathcal F}\) 数值平凡的情形，包含潜在导子和返回分支。

一般局部或形式 separatrix 的代数化仍未得到证明。上述补充也不排除有理正规化上非零的 nef 限制，或 irrational ruled 正规化。特别是，不能从这些笔记推出 \(D\) semiample，或推出全局 Hodge 数有界。
