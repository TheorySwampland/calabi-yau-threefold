# Proof and evidence · 证明与证据对照

**Status.** Theorem 1.1 is a proposed answer to Problem 2 of the *Theoretical Physics Research Atlas* (revision `a722fedb`). The papers contain the arguments for all steps specific to the proposal. Standard results and the cited external theorems are used with their stated hypotheses. No human referee report or formal proof is claimed. The same numbers denote the same statements and equations in both languages.

**状态。** 定理 1.1 是覆盖原题全部量词的候选证明。下表区分引用的结论、本文给出的推导和文稿核对。外部定理按所列范围使用，未逐篇重证。分段审读、双语一致和 TeX 编译都不能替代数学验证。

## Argument · 论证链

| Location · 位置 | Mathematical assertion and dependency | 核对重点与边界 |
| --- | --- | --- |
| [§1 EN](tex/en/01.tex) · [中](tex/zh/01.tex) | (1.1) fixes the class. By (1.2), $b_2=\rho=h^{1,1}$ and $b_3=2+2h^{2,1}$. A fibration on **some** smooth projective flop model gives boundedness by Engel et al. and Betti invariance by Batyrev. | 先取 $B$，再任取光滑连通复射影三维簇。典范丛平凡且 $H^1(\mathcal O)=H^2(\mathcal O)=0$。不加单连通性。非纤维化假设排除原簇及所有光滑射影 flop 模型上的纤维化。 |
| [§2 EN](tex/en/02.tex) · [中](tex/zh/02.tex) | Lemma 2.1 uses the **same** covering family for $\gamma\le 2e+1/d$ and $3e\gamma^2\ge1$. The Ein–Küchle–Lazarsfeld criterion gives $\epsilon(H;x)\ge(H^3)^{1/3}/6$ for any big and nef Cartier $H$ in the nonfibred case. Lemma 2.2 uses Küchle's multipoint bound. | 先固定阶数和次数，再选点与截面。两次传递使用同一截面，非拟有限点须避开整条一般纤维。加厚计数改写自 OpenAI。多点估计给 $c_2L=O((L^3)^{3/4})$。 |
| [§3 EN](tex/en/03.tex) · [中](tex/zh/03.tex) | Lemmas 3.1–3.4 specialize OpenAI's Hodge and diagonal arguments to a rational ample $h$ with $1\le h^3\le2$ and $\epsilon(h;x)>1/7$ very generally. Lemma 3.5 bounds $b_3$ on the full class. | 初始系统只排除同时支配两侧的分量。引理 3.3 只要求光滑连通的一般纤维上有法丛为 $\mathcal O(-1)$ 的例外平面及所列体积条件。变形后重新判断纤维化。一般秩定理及其低维有理像假设未进入证明。 |
| [§4 EN](tex/en/04.tex) · [中](tex/zh/04.tex) | Under $\rho\to\infty$, Birkar's Corollary 1.6 forces the cube $V=q^3$ of a minimum-volume movable system on its nef model to tend to infinity. Lemma 4.1 gives (4.1) on every prime surface. | 最小值取自实际正维可动整线性系。结合引理 2.2、横截 Du Val 修正与轨形第二陈类非负性，排除收缩到曲线的除子。刚性及非正规素曲面亦在估计内。 |
| [§5 EN](tex/en/05.tex) · [中](tex/zh/05.tex) | Lemma 5.1 protects the generic point of $E$ over **each** prime surface by simultaneous differentiation. Independent differentiation gives the order $m(2+s)$ with $1/4<s<1/2$. Equation (5.1) holds over every point of the other factor. | 在 $1/4$ 的原始阶数上先同步微分，再取十重乘积。单独改造一侧后，对该侧任意固定点，包括例外集上的点，另一原簇上的基点集维数至多为一。 |
| [§6 EN](tex/en/06.tex) · [中](tex/zh/06.tex) | Lemma 6.1 gives $k/m=O(q^{-1/3})$ for nonexceptional surface images and $q(k/m)^6\le C$ for exceptional ones. Equations (6.1)–(6.3) use two cuts on $X\times G$. | 两个方向均在几何泛纤维上核对消失阶。对角点吹起并扣除规定阶数后，剩余基理想取指数 $1/m$ 满足 klt 条件。此处不需要平滑化或 $b_3$ 界。 |
| [§7 EN](tex/en/07.tex) · [中](tex/zh/07.tex) | Lemma 7.1 constructs the **final** smooth models and projective birational maps. In (7.4) the fixed divisors are compared in the complete systems. Restricted global sections only need to generate on the fibre. | 首次主化后只扣严格对角例外上的 $ks$。额外例外素除子的两侧像都是真子集，四维中心是两例外曲面之积。一般坐标纤维为另一改造因子的单点吹起。式 (7.1) 为同时选取的光滑形式提供下界。 |
| [§8 EN](tex/en/08.tex) · [中](tex/zh/08.tex) | Lemma 8.1 treats degeneracy by passing to a quotient. Mixed hard Lefschetz and decomposition fix the signs by continuity. The radical blocks are rescaled by $\varepsilon^{-1/2}$ and $\varepsilon^{-1}$. | 先在固定模型上令 $\varepsilon$ 趋零。对偶范数在商空间上取极限，最后的界不依赖最小非零特征值，也不要求收敛速度统一。 |
| [§9 EN](tex/en/09.tex) · [中](tex/zh/09.tex) | After all section constructions, normalize $h^3=1$. The primitive lift in (9.1) is used on the common kernel of dimension $r\ge\rho-3$. Lemma 9.1 bounds the total contribution by $C\sqrt r$ in either order of the factors. | 分开计算经 $g$ 与经 $p$ 的推前。全变换 $F_0=p^*E$ 用于半范数界。按第二曲面像分组，在商空间中用 Bessel 不等式求和，不限例外素除子数。 |
| [§10 EN](tex/en/10.tex) · [中](tex/zh/10.tex) | Stretching rescales the first lift by $(1+R)^{-1}$. The matrices in (10.2) are the **unstretched** ones. Equation (10.6) cancels an intersection. In (10.7), $65/44-3/2=-1/44$. | (10.6) 没有断言 $A_1v_R=0$。先固定一个与三维簇无关的大 $R$，再令 $r\to\infty$。$t$ 可在 $[1/4,1]$ 变化。最后取 $B=\lceil B_2+(B_3-2)/2\rceil$。 |

The middle bound uses §§1–3. The Picard bound uses the reduction in §1, both estimates of §2, the initial system and the norm estimates of §3, and §§4–10. It does not use Lemma 3.5. In particular the two contradictions do not require an induction in which one unknown rank bounds the other.

中间 Betti 数界与 Picard 数界共用正性和对角线工具。后者不调用引理 3.5。两者只有在最后一步才按 (1.2) 合并。上表中的定理编号指本文，外部输入的原编号和版本见[文献核对](PRIOR.md)。

## Formal statement · 形式化范围

The comparison statement named `uniform_hodge_bound` uses a single natural number followed by the threefold. Its quantity `HodgeBound X p k` asks for a spanning family of size $k$ in degree-one Čech cohomology of regular $p$-forms. On a smooth connected projective variety over $\mathbf C$, smoothness and connectedness imply integrality, and a regular form on a nonempty open is determined by its rational form. Regularity at each point gives precisely the required local extension condition. Finite intersections of affine opens are affine by separatedness. The [affine Čech comparison](https://stacks.math.columbia.edu/tag/01XD) therefore identifies the two groups with $H^1(X,\Omega^1_X)$ and $H^1(X,\Omega^2_X)$. A spanning family bounds dimension, and bases give the converse. Thus the numerical statement is the one in Theorem 1.1.

形式化题面中的全局自然数先于三维簇选取。随后允许按簇选取两个张成族，其大小之和不超过该自然数。这与定理 1.1 的对应是纸面解释。题面草稿中主声明的证明仍为 `sorry`。已有的两项审阅记录只针对题面翻译。

| Evidence · 证据 | Scope · 范围 |
| --- | --- |
| Statement review · 题意审阅 | A drafted comparison target, with reviews of its interpretation. 只有题面及解释的审阅记录。 |
| Existing compilation · 既有编译产物 | Build files for `Definition` and `Challenge` were observed. No fresh build or provenance check of those binaries was made. 已见的是定义和含占位证明的题面编译产物，不能据此确认解答。 |
| Lean proof · 形式化证明 | No formalization of this candidate is supplied. No compiled solution is claimed for the theorem or for any of the intermediate lemmas. 本文未提供或声称任何已编译的解答。 |
| Comparator acceptance · 解答验收 | No accepted proof for this proposal. 本题没有这项证明的 Comparator 验收记录。 |
| Typesetting and consistency · 排版与一致性 | [The local checks](check.py) concern file integrity, parallel expressions, cross-references and PDF properties. 排版检查与数学正确性相互独立。 |
