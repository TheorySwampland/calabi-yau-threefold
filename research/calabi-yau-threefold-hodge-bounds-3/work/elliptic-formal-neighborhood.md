# Elliptic normal holonomy and the finite type obstruction

Date: 2026-11-01. In the adopted-input and inherited-proof framework, an infinite-type smooth elliptic witness with split normal bundle of torsion order $n$ produces an actual covering family of source curves of degree $n$. The minimum-selector covering theorem then gives $H^3\le27n^3$. In particular, the surviving three-torsion cubic-lc branch at $H^3\ge730$ must have a nonzero Ueda obstruction. This is a conditional exclusion of infinite type, not an elimination of the torsion branch. New deductions await separate mathematical review.

## Scope

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be the actual integral nef-big minimum selector. Write

$$
V=H^3=\mu_{\mathrm{mov}}(X),\qquad r=h^0(X,H).
$$

Retain the inherited covering-family inequality

$$
V\le27e^3
\tag{1}
$$

whenever an algebraic family of integral curves covers $X$ and its general member has $H$-degree $e$. This is [the previous minimum-selector theorem, equation (2)](../../calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md), also recorded in the [pinned cache assumption audit, section 3](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/work/assumption-audit.md). It is an inherited research result, not asserted here for an arbitrary polarization.

Let $C\subset X$ be a supplied smooth elliptic degree-one witness through a reduced point $p$ of the finite complete base of $|H|$, with $r\ge10$ and the inherited section atomicity. Thus

$$
HC=1,\qquad L:=H|_C\simeq\mathcal O_C(p),\qquad
N:=N_{C/X}\simeq P\oplus P^{-1},
\tag{2}
$$

where $P$ has exact finite order $n\ge3$. These hypotheses include smoothness and the actual normal splitting; degree-one witness existence alone supplies neither. The [pinned elliptic-witness note](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/work/elliptic-witness-jet-budget.md), Proposition 2.1 and section 5, supplies the reduced-point first-jet statement and the three-torsion conclusion when an actual cubic residual boundary is lc.

## An actual member smooth along the witness

**Proposition.** If $P^2\not\simeq\mathcal O_C$, an actual member $S\in|H|$ containing $C$ can be chosen smooth at every point of $C$. On that smooth neighborhood,

$$
\deg N_{C/S}=-1,\qquad C^2_S=-1,\qquad K_S\cdot C=1.
\tag{3}
$$

**Proof.** Let

$$
U=\ker\{H^0(X,H)\longrightarrow H^0(C,L)\}.
$$

The actual first normal jets map $U$ to

$$
H^0(C,N^*\otimes L)
=H^0(C,LP^{-1})\oplus H^0(C,LP).
\tag{4}
$$

Each summand has dimension one. The reduced-base-point calculation in the inherited note says that the composite evaluation at $p$ has rank two. Therefore (4) is surjective. Let the respective nonzero summand sections vanish at $q_-$ and $q_+$. Their zero divisors have degree one, and $q_-=q_+$ would imply $LP^{-1}\simeq LP$, contrary to $P^2\ne\mathcal O_C$.

Consequently a first jet having both coefficients nonzero vanishes nowhere on $C$. Lift this jet to an actual section in $U$. Its divisor contains $C$ and has a nonzero conormal differential at every point of $C$, hence is smooth along $C$. The normal exact sequence there is

$$
0\longrightarrow N_{C/S}\longrightarrow N_{C/X}
\longrightarrow L\longrightarrow0.
$$

Since $\deg N=0$ and $\deg L=1$, the kernel has degree $-1$. Adjunction, using $K_X\simeq\mathcal O_X$, gives $K_S|_C\simeq L$. This proves (3). No smoothness or irreducibility of $S$ away from $C$ is asserted. $\square$

In particular, the cubic-lc three-torsion case supplies such a smooth neighborhood automatically. The elliptic curve has negative normal degree inside this surface, so the flat-normal-hypersurface version of Ueda theory is not applicable to the flag $C\subset S\subset X$. The relevant theory is the codimension-two theory for $C\subset X$ itself.

## Infinite type gives a covering family of fixed degree

For a compact submanifold with unitary flat normal bundle, Koike defines successive obstructions

$$
u_k(C,X)\in H^1(C,N\otimes\operatorname{Sym}^{k+1}N^*)
\tag{5}
$$

to linearizing the normal defining functions. Infinite type means that all these successive obstructions vanish. [Koike, *Higher codimensional Ueda theory for a compact submanifold with unitary flat normal bundle*, arXiv:1606.01837v1, Theorem 1.1, page 2](https://arxiv.org/pdf/1606.01837#page=2) gives a nonsingular holomorphic foliation near $C$, with $C$ a leaf and normal holonomy equal to that of $N$, when the pair is of infinite type and the normal holonomy is finite.

**Proposition.** Under (1)–(2), if $(C,X)$ is of infinite type, then

$$
\boxed{V\le27n^3.}
\tag{6}
$$

**Proof.** The finite holonomy is cyclic of exact order $n$. In transverse coordinates its generator has the form

$$
(x,y)\longmapsto(\zeta x,\zeta^{-1}y),
\qquad \zeta^n=1,
\tag{7}
$$

with $\zeta$ primitive. This action is free away from the transverse origin. Local Reeb stability supplies a saturated neighborhood whose leaves are compact and whose covering degrees over $C$ are the sizes of their transverse holonomy orbits. One source spelling out the local covering statement is [Hurder–Walczak, *Compact foliations with finite transverse LS category*, Proposition 2.11, printed page 14](https://homepages.math.uic.edu/~hurder/papers/60manuscript.pdf#page=14); its proof uses the holonomy covering. Thus every sufficiently nearby noncentral leaf $C_t$ is connected and is an $n$-sheeted topological cover of $C$ in this tubular neighborhood.

The tubular retraction identifies its homology class with $n[C]$. Since $C_t$ is a compact complex curve in projective $X$, it is algebraic and

$$
H\cdot C_t=n(H\cdot C)=n.
\tag{8}
$$

These leaves cover a nonempty analytic open subset of $X$. To pass to an algebraic covering family without asserting a global fibration, fix any very ample divisor $A$ on $X$. The same homology calculation gives $AC_t=nAC$, so all leaves lie in the projective Chow variety of curves of that fixed degree. It has finitely many irreducible components. Their universal-cycle evaluation images are closed algebraic subsets of $X$; if none of the components containing these integral leaves dominated $X$, their finite union could not contain the analytic open subset covered by the leaves. Hence one such component dominates $X$. Integrality is open near its smooth-leaf points, so its general cycle is an integral curve after restricting to the appropriate component and open subset. The $H$-degree is constant in this family and equals $n$.

Apply the inherited minimum-selector inequality (1) with $e=n$. This proves (6). Only an algebraic covering family is required; no global extension of the neighborhood foliation or uniqueness of a member through a general point is used. $\square$

**Corollary.** Suppose $V\ge730$ and a residual cubic boundary at coefficient $2/3$ is lc along $C$. Then the inherited normal-bundle test gives $n=3$, and $(C,X)$ cannot be of infinite type, since (6) would give $V\le729$. Thus some successive Ueda obstruction (5) is nonzero.

More generally, if an odd-index residual lc test has already restricted the torsion order to $n\le j$, infinite type would imply $V\le27j^3$. This last implication retains both the actual lc hypothesis and the infinite-type hypothesis.

## The first surviving obstruction is compatible with the volume form

Finite torsion does not make the obstruction groups (5) vanish. For exact order $n\ge3$, the degree-$(n-1)$ normal coordinate changes include the two shears

$$
x^{n-1}\frac{\partial}{\partial y},\qquad
y^{n-1}\frac{\partial}{\partial x}.
\tag{9}
$$

Both are invariant under (7), so they give trivial-line summands in

$$
N\otimes\operatorname{Sym}^{n-1}N^*.
$$

Each such summand has $H^1(C,\mathcal O_C)\simeq\mathbf C$. Moreover the vector fields in (9) have zero divergence with respect to $dx\wedge dy$, and preserve the local three-form $dz\wedge dx\wedge dy$ when $z$ is a coordinate along $C$. The Calabi–Yau volume form therefore does not remove these possible obstruction directions merely by imposing the first volume-preservation condition.

For $n=3$, this occurs already at quadratic order:

$$
N\otimes\operatorname{Sym}^{2}N^*
\simeq\mathcal O_C^{\oplus2}\oplus P^{\oplus2}\oplus(P^{-1})^{\oplus2},
\qquad h^1=2.
\tag{10}
$$

Equation (10) describes the available first obstruction space. It does not assert that either class is realized or nonzero for a particular projective $X$, and the preceding corollary does not identify the first nonzero order. Controlling these actual classes, or extracting a useful source operation from finite type, is the remaining geometric task. The normal-bundle order, smooth containing member and local foliation theorem alone do not prove a global Hodge bound.
