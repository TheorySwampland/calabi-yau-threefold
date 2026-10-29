# Closing the polarized adjoint pencil wall

Date: 2026-10-28. Starting state: f74f431. Status: one new point-production lemma and its consequences, pending separate mathematical review. The attained invariant, secondary normalization, and point operation from [adjoint-endpoint-generation.md](adjoint-endpoint-generation.md) are accepted inputs.

The large-cube moving-pencil branch is excluded by an actual smooth point blowup. It is unnecessary to make $M-S$ globally nef. Consequently every secondary-normalized $\beta$-minimizer satisfies
$$
\boxed{1\le M^3\le26.}
\tag{1}
$$
For $M^3>1$, the same lemma also gives
$$
\boxed{h^0(T,M)\le1.}
\tag{2}
$$
These bounds concern the nef divisor, not the polarized adjoint volume $\beta(X)=\operatorname{vol}(K_T+M)$. Its canonical contribution remains uncontrolled.

## A surface produces an ambient point

**Lemma.** Let $T$ be a smooth projective complex threefold and $M$ a nef integral Cartier divisor. Suppose $S\subset T$ is an integral surface with $d=M^2S>0$, and there is an effective rational divisor
$$
D\equiv M-S,\qquad S\not\subset\operatorname{Supp}D.
\tag{3}
$$
Then there is a smooth point $x\in S$ outside $\operatorname{Supp}D$ with
$$
\boxed{\epsilon_T(M;x)\ge1.}
\tag{4}
$$

**Proof.** Resolve the normalization of $S$ by $\nu:F\to S$, and set $N=\nu^*(M|_S)$. It is integral nef-big, with $N^2=d\ge1$. The surface Ein–Lazarsfeld argument supplies $\epsilon_F(N;y)\ge1$ away from a countable union of proper closed subsets. The required nef-big version is justified immediately below.

Choose such a point $y$ where $\nu$ is an isomorphism onto the smooth locus of $S$, avoiding the inverse image of $\operatorname{Supp}D$, and write $x=\nu(y)$. Every integral curve $C\subset S$ through $x$ satisfies
$$
MC=N\widetilde C\ge\operatorname{mult}_y\widetilde C
=\operatorname{mult}_xC.
$$
For an integral curve $C$ through $x$ not contained in $S$, the point $x\notin\operatorname{Supp}D$ ensures $C\not\subset\operatorname{Supp}D$. Therefore
$$
MC=SC+DC\ge SC\ge\operatorname{mult}_xC.
\tag{5}
$$
The last inequality is the local intersection bound with a Cartier surface smooth at $x$. These two cases cover every curve through $x$ and prove (4). $\square$

Only one point on one fixed surface is needed. There is no assertion that a surface Seshadri constant automatically equals the ambient one, and no relative very-general-point argument is used.

## The exact surface input

The introductory theorem in [Ein–Lazarsfeld, *Seshadri constants on smooth surfaces*, Astérisque 218 (1993)](https://www.numdam.org/item/AST_1993__218__177_0.pdf#page=3) is stated for ample bundles. Its [Corollary 1.2 and proof in §2, pp.180–181](https://www.numdam.org/item/AST_1993__218__177_0.pdf#page=5) give the needed nef-big extension as follows.

For integral nef-big $N$ on smooth $F$, write $nN\sim A+E$ with $A$ ample and $E\ge0$. All $N$-null curves are among the finitely many components of $E$. Outside them, a bad pair $(C,y)$ has
$$
m=\operatorname{mult}_yC>NC\ge1.
$$
Any positive-dimensional family of such pairs moves the curves themselves, since an integral curve has finitely many singular points. The cited deformation inequality and Hodge index give
$$
m(m-1)\le N^2C^2\le(NC)^2\le(m-1)^2,
$$
a contradiction. Countably many finite-type Hilbert strata leave at most countably many additional bad points. This proves the surface input with its actual integral nef-big hypotheses.

## Producing the effective residual without nef subtraction

Let $M$ be integral nef-big on smooth projective $T$, with $a=M^3$. Let $S$ be an integral member of a moving pencil with no fixed prime divisor, and put $d=M^2S$.

Another pencil member restricts to a nonzero section of $\mathcal O_S(S)$. Since $S$ is integral, multiplication by its powers gives
$$
h^0\!\left(S,\mathcal O_S(nM-jS)\right)
\le h^0\!\left(S,\mathcal O_S(nM)\right)
\qquad(j\ge0).
\tag{6}
$$
Telescoping the restriction sequences for $j=0,\ldots,n-1$ yields
$$
h^0\!\left(T,n(M-S)\right)
\ge h^0(T,nM)-n\,h^0(S,nM|_S).
\tag{7}
$$

The nef-big asymptotic on $T$ is $h^0(T,nM)=an^3/6+o(n^3)$. Pullback to a smooth resolution of $S$ injects its sections into a nef-big surface system of square $d$, so
$$
h^0(S,nM|_S)\le\frac d2n^2+o(n^2).
$$
Thus
$$
\boxed{\operatorname{vol}(M-S)\ge a-3d.}
\tag{8}
$$
In particular, $a>3d$ produces an actual effective rational representative $D\sim_{\mathbf Q}M-S$. This argument permits base curves and singular pencil members. It does not assume that $S$ or $M-S$ is nef.

Fix this $D$ first. A general prime member $S_0$ of the same pencil is not a component of its finite support, and $D\equiv M-S_0$. The preceding point lemma therefore applies to $S_0$.

## The actual operation on the normalized minimum

Take an attained pair $(T,M)$ for
$$
\beta(X)=\min_{T,M}\operatorname{vol}(K_T+M)
$$
and minimize $a=M^3$ among all such pairs. The frozen alternative says that if $a\ge27$, there is an actual complete connected moving prime pencil with
$$
1\le d=M^2S\le3.
\tag{9}
$$
Here $a>3d$, so (8) and the point lemma produce an actual point $x\in T$ with $\epsilon(M;x)\ge1$.

Blow it up:
$$
\pi:T'\longrightarrow T,\qquad E=\operatorname{Exc}(\pi),
\qquad M'=\pi^*M-E.
$$
The produced Seshadri inequality makes $M'$ nef; its cube $a-1>0$ makes it big. The accepted point identity gives
$$
K_{T'}+M'=\pi^*(K_T+M)+E,
\qquad
R(T',K_{T'}+M')=R(T,K_T+M).
\tag{10}
$$
Thus $(T',M')$ is another actual $\beta$-minimizer and has smaller nef cube. This contradicts the secondary normalization and proves (1).

This is a global operation: every curve through $x$ was tested in (5), and both integrality and bigness of the new nef part are supplied. No unscaled generation, singular-target adjoint, weighted-fibre ideal, or global nefness of $M-S$ enters.

## The complete first system has at most one section

Assume now that a normalized minimizer has $a>1$ and $h^0(T,M)\ge2$. Choose a pencil in $|M|$ and a moving prime component $S$ of its general member. Such components form a positive-dimensional algebraic family with fixed numerical class; $q(T)=0$ also fixes their linear class after choosing a connected parameter family. A member supplies an effective residual numerically equivalent to $M-S$.

Fix one such residual $D\ge0$, and choose another general prime $S_0$ of the family outside $\operatorname{Supp}D$. Since $M$ is nef-big and these surfaces move, $M^2S_0>0$. For example, a Kodaira decomposition $M\equiv A+E_0$ with $A$ ample rational shows this for a general $S_0$ not contained in $E_0$.

The point lemma again produces $\epsilon(M;x)\ge1$. Since $a>1$, the same blowup (10) lowers the secondary cube. This contradiction proves (2).

For $a=1$, the blowup would have zero nef cube, so this argument makes no section-count assertion. The already accepted restriction $\dim\phi_{|M|}\le2$ remains valid there.

## New residual scope

The previous alternative of a large nef cube and a degree-at-most-three surface pencil no longer survives at a secondary-normalized $\beta$-minimizer. Its based-pencil wall is crossed indirectly by a point operation; no unproved nef subtraction was used.

The remaining source parameter is
$$
\operatorname{vol}(K_T+M)
\quad\text{with}\quad
1\le M^3\le26,
$$
and with $h^0(T,M)\le1$ when $M^3>1$. The bounded nef cube is not a bound for this adjoint volume, and no Hodge bound follows without controlling that remaining canonical contribution. This note changes neither $\mu_{\mathrm{adj}}$ nor its two-nef-divisor requirements, and asserts no smaller admissible $\mu_{\mathrm{adj}}$ pair.
