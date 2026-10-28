# A projective cubic model from negative branch intersection

Date: 2026-10-28. Status: new conditional model construction with complete proof below, pending separate mathematical review. For a non-Galois cubic map to a canonical variety with torsion canonical class, the source branch components are birationally ruled. A finite intersection test on these components forces the normal closure to have Kodaira dimension zero and produces a finite, nonextracting projective source model. No automatic negativity or new uniform Hodge bound is claimed.

## Setting and result

Let $X$ be a strict smooth projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $R\subset F$ be a non-Galois extension of degree three. Suppose $R$ has a normal projective model $Q$ with canonical singularities and $K_Q\sim_{\mathbf Q}0$. Let $L/R$ be the normal closure, so

$$
G=\operatorname{Gal}(L/R)\simeq S_3,
\qquad H=\operatorname{Gal}(L/F)\simeq C_2.
\tag{1}
$$

Let $B=\sum_{i=1}^sD_i$ be the reduced branch divisor on the original smooth $X$ of $L/F$.

**Theorem.** Each $D_i$ is birational to a ruled surface over a curve. Choose a numerical curve class $\ell_i$ represented by a family of curves covering $D_i$. Suppose there are positive rational numbers $b_i$ such that

$$
\boxed{\left(\sum_jb_jD_j\right)\cdot\ell_i<0
\qquad\text{for every }i.}
\tag{2}
$$

Then $\kappa(L)=0$, and there is a diagram of finite projective morphisms

$$
Y_0\longrightarrow X_0=Y_0/H\longrightarrow Q_0=Y_0/G
\tag{3}
$$

with the following properties:

* $Y_0$ is terminal and has Cartier canonical divisor zero.
* $X_0$ and $Q_0$ are canonical and have Cartier canonical divisor zero.
* The three finite quotient maps in (3), including $Y_0\to Q_0$, are quasi-étale. Their degrees are respectively $2$, $3$, and $6$.
* $Q_0$ is birational to the prescribed target $Q$ and $X_0=\operatorname{Norm}_F(Q_0)$.
* The birational map $X\dashrightarrow X_0$ extracts no prime divisor: every prime on $X_0$ is represented on $X$.

The theorem also holds when $B=0$. It does not assert that $X_0$ is terminal, that $X\dashrightarrow X_0$ is small, or that the finite quotient is a morphism from the original smooth $X$.

Condition (2) is a finite system of strict linear inequalities once the ruling curve classes are known. The proof below gives concrete disjoint and connected-support cases where it is satisfied.

## The cubic branch component is paired with a curve blowup

Use the established [canonical-target discrepancy comparison](nonuniruled-cover-purity.md). For every primitive divisorial valuation $v$ of $F$, with primitive restriction $u$ to $R$ and ramification index $r(v/u)$,

$$
A_X(v)=r(v/u)A_Q(u).
\tag{4}
$$

Let $v=\operatorname{ord}_{D_i}$ for a source branch component. Since $A_X(v)=1$ and $Q$ is canonical, (4) forces

$$
r(v/u)=1,\qquad A_Q(u)=1.
\tag{5}
$$

Choose an extension to $L$. Its inertia in $L/F$ is the nontrivial subgroup $H$. The full inertia in $S_3$ is cyclic in characteristic zero and contains this transposition subgroup, so it is exactly that subgroup. Its permutation action on the three source embeddings has cycle type $(2,1)$.

Consequently $u$ has two extensions to $F$: the represented branch valuation $v$, with ramification and residue degrees $(1,1)$, and another valuation $v'$, with degrees $(2,1)$. The degree sum is $1+2=3$, so no residue factor is omitted. Equation (4) gives

$$
\boxed{A_X(v')=2,\qquad
\kappa(v)=\kappa(u)=\kappa(v').}
\tag{6}
$$

Here $\kappa(v)$ denotes the residue field of the valuation, not Kodaira dimension.

Over a smooth threefold, a valuation of log discrepancy two has a curve center. A point center has log discrepancy at least three. At the generic point of the curve center, the transverse local ring is regular of dimension two. The first ordinary blowup has log discrepancy two; any further exceptional valuation has strictly larger discrepancy. Thus $v'$ is the ordinary blowup valuation of its curve center $C_i\subset X$, generically along that curve.

The exceptional divisor of this blowup is generically a $\mathbf P^1$-bundle over $C_i$, and its function field is $\mathbf C(C_i)(z)$. By the residue-field equalities in (6),

$$
\mathbf C(D_i)\simeq\mathbf C(C_i)(z).
\tag{7}
$$

This proves the birational ruling assertion. It does not prove that $D_i$ is normal, that it has canonical surface singularities, or that a general ruling has negative intersection with $B$. Those distinctions matter for the next step.

## The intersection test forces all multiples to be fixed

The following argument applies to any effective divisor with the stated covering curves, independently of the cover.

Put $D_b=\sum_i b_iD_i$. For $m$ sufficiently divisible, let $E_m\in|mD_b|$ be effective and write

$$
E_m=\sum_i c_iD_i+P,
\qquad c_i\ge0,
\tag{8}
$$

where $P$ is effective and has none of the $D_i$ as a component. For a general member of the family representing $\ell_i$, one has

$$
P\cdot\ell_i\ge0,
\qquad D_j\cdot\ell_i\ge0\quad(j\ne i).
\tag{9}
$$

Indeed, these curves cover $D_i$ and are not contained in any fixed distinct effective divisor. Set $d_i=mb_i-c_i$. Linear equivalence gives

$$
\sum_jd_j(D_j\cdot\ell_i)=P\cdot\ell_i\ge0.
\tag{10}
$$

If some $d_i>0$, choose $i$ for which $d_i/b_i$ is maximal and positive. The off-diagonal inequalities in (9) imply

$$
\sum_jd_j(D_j\cdot\ell_i)
\le\frac{d_i}{b_i}\sum_jb_j(D_j\cdot\ell_i)<0,
\tag{11}
$$

contradicting (10). Therefore $c_i\ge mb_i$ for every $i$. The divisor $E_m-mD_b$ is effective and linearly trivial on projective $X$, so it is zero. Hence

$$
\boxed{|mD_b|=\{mD_b\}\quad\text{for every sufficiently divisible }m.}
\tag{12}
$$

It follows that $\kappa(X,D_b)=0$. Positive divisors with the same support have the same Iitaka dimension, by bounding their coefficients above and below by positive scalar multiples. Thus $\kappa(X,B)=0$. The [Galois branch-support identity](orbifold-tensor-descent.md#branch-theorem) now gives

$$
\boxed{\kappa(L)=\kappa(X,B)=0.}
\tag{13}
$$

This step is the new geometric input. It is stronger than merely naming a desired nonextracting normalization: it can be checked from finitely many divisor–curve intersections on the original source.

## The projective endpoint

First note that in this cubic setting the source volume form descends to $R$, even if the given hypothesis only states $K_Q\sim_{\mathbf Q}0$. Choose $m$ with $mK_Q\sim0$ and a generator $\sigma$ of that pluricanonical line bundle. Its pullback to smooth $X$ is a nonzero multiple of $\Omega_X^m$, by the canonical-target pullback argument underlying (4).

On $L$, every $g\in G$ therefore satisfies $(g\Omega_X/\Omega_X)^m=1$. These ratios are constants and define a character $\chi:G\to\mu_m$. The subgroup $H$ fixes $\Omega_X$, so $H\subseteq\ker\chi$. A normal subgroup of $S_3$ containing a transposition is the whole group. Thus $\chi$ is trivial: $\Omega_X$ descends to a rational top form on $R$.

Apply the finite-group good-model construction in [the nonmaximal normal-closure theorem](non-general-type-normal-closure.md#a-finite-group-good-model-from-the-ordinary-pair-theorem) to a smooth projective $G$-model of $L$. Its input is the ordinary effective klt quotient pair. The supplied ordinary minimal-model theorem and log abundance, at source commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`, give a projective terminal $G$-model $Y_0$ with semiample canonical divisor. The exact primary inputs are [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) and [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), both dated 2026-09-24. This construction is used in its previously proved scope; rational connectedness of the lower field is not required.

Equation (13) makes $K_{Y_0}\sim_{\mathbf Q}0$. The pulled-back source volume form is regular on $Y_0$, because the good-model map extracts no divisor. Its effective canonical divisor must therefore be zero. Thus

$$
K_{Y_0}^{\Omega}=0\quad\text{is Cartier}.
\tag{14}
$$

Form $X_0=Y_0/H$ and $Q_0=Y_0/G$. The descended rational top form on $Q_0$ pulls back to $\Omega$. At a prime of $Q_0$ with inertia order $r$, its order $a\in\mathbf Z$ satisfies

$$
0=ra+(r-1)=r(a+1)-1.
\tag{15}
$$

Hence $r=1$ and $a=0$. It follows that $Y_0\to Q_0$ is quasi-étale and that $K_{Q_0}=0$ is Cartier. The finite discrepancy formula makes $Q_0$ klt; Cartier integrality then makes it canonical. The same reasoning applies to $X_0$, and the intermediate finite map $X_0\to Q_0$ is quasi-étale as well.

Finally, let a prime of $Y_0$ restrict to a valuation $v$ of $F$, with ramification index $r$. The source-volume formula is

$$
0=\operatorname{ord}\Omega=rA_X(v)-1.
\tag{16}
$$

Both factors are positive integers, so $r=1$ and $A_X(v)=1$. Every prime of $X_0$ is therefore represented on smooth $X$. This proves the required nonextraction, and finite-normalization uniqueness gives $X_0=\operatorname{Norm}_F(Q_0)$.

The construction permits crepant divisorial contractions from $X$ to $X_0$. It does not turn quasi-étaleness over a singular quotient into an étale cover of the original smooth source, and does not assert that the rational map from $X$ is already finite.

## Concrete sufficient geometry

Suppose first that each branch component $D_i$ is normal and has canonical surface singularities. Take a resolution which also resolves a birational ruling and let $F_i$ be a general fiber of the ruling. Its image $\ell_i$ covers $D_i$. Since $D_i$ is Cartier on $X$ and $K_X=0$, adjunction gives $K_{D_i}=D_i|_{D_i}$. Canonical surface singularities give

$$
K_{\widetilde D_i}=\nu_i^*K_{D_i}+A_i,
\qquad A_i\ge0.
$$

A general ruling fiber has $K_{\widetilde D_i}\cdot F_i=-2$ and is not a component of $A_i$. Therefore

$$
\boxed{D_i\cdot\ell_i\le-2.}
\tag{17}
$$

Equality is not required. Extra blowups used to resolve a rational ruling can contribute horizontal exceptional curves and make the intersection more negative.

Consequently:

* If these normal canonical branch components are pairwise disjoint, (2) holds with all $b_i=1$.
* A connected chain also works if $D_j\cdot\ell_i=0$ for $|i-j|>1$ and each neighboring intersection is at most one. With $b_i=i(s+1-i)$ and $b_0=b_{s+1}=0$, equations (17) and the neighboring bounds give $\sum_jb_jD_j\cdot\ell_i\le-2$.

A useful sufficient condition does not require canonical surface singularities. Suppose a normal $D_i$ admits a resolution $\nu_i:\widetilde D_i\to D_i$ with an actual ruling, and every $\nu_i$-exceptional curve is vertical for that ruling. Then a general fiber avoids all discrepancy curves, so adjunction gives $D_i\cdot\ell_i=-2$ regardless of their discrepancy signs. Thus the same disjoint or chain criteria apply even when surface defects are confined to finitely many fibers. This is one way the intersection criterion can reach beyond a klt half-branch assumption.

These are genuine additional hypotheses. Birational ruledness alone does not establish (17): singularities met by every ruling can change the pullback intersection calculation.

If $\rho(X)=1$, every nonzero effective divisor is numerically a positive multiple of an ample divisor and has positive intersection with every curve. Thus a nonempty branch component admitting a negative covering ruling is impossible. In particular, when $\rho(X)=1$ and all branch components are normal canonical, one must have $B=0$, and the theorem's projective construction applies immediately. Picard number one without a condition controlling the branch surface singularities does not give this conclusion here.

## Remaining gap

The theorem produces a real projective degree-three finite normalization and a nonextracting canonical $K$-trivial source model when the whole-support intersection test succeeds. It does not prove that every cubic map to a canonical-zero target has this geometry. Components whose singularities obstruct negative ruling intersections, or whose mutual intersections defeat every positive weighting in (2), remain untreated.

No quadratic lower field of $F$ is manufactured by merely taking the usual quadratic resolvent: $L^{A_3}$ is quadratic over $R$ but is not contained in $F=L^H$, and their intersection is $R$. A different field construction would need an additional argument.

The models $Q_0$ constructed here are birational to the prescribed canonical image. No uniform polarization bound for all these models, and no new source Hodge bound, is proved in this note. Those quantitative steps remain separate from producing the finite nonextracting diagram (3).
