# Source geometry of big extraction support

Date: 2026-10-28. Status: new structural theorem and a geometric sufficient criterion, with proofs below; pending separate mathematical review. The unrestricted Hodge-bound proposition remains unresolved. The principal new result identifies intrinsic extraction dimension with the Iitaka dimension of an actual reduced divisor on the smooth Calabi–Yau source. The big branch is therefore forced by represented sheets sharing a target divisor with exceptional sheets. A weighted intersection test rules out that branch when their ruling geometry is sufficiently sparse.

## Setup

Let $X$ be a smooth connected complex projective threefold with

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Write $L=\mathbf C(X)$ and let $K\subset L$ be a finite subextension of degree $e$. Choose a smooth projective model $S$ of $K$ satisfying the source divisor saturation condition from [extraction-production.md](extraction-production.md#source-divisor-saturation): every prime divisor on $X$ has a divisorial centre on $S$. Let $p:Z\to S$ be the normalization in $L$, and let $E$ be the reduced union of target divisors with at least one extension exceptional over $X$.

The existing construction gives

$$
\kappa(S,E)=\kappa_{\rm exc}(X/K).
\tag{1}
$$

For a prime $D\subset X$, let $v_D$ be the primitive restriction of $\operatorname{ord}_D$ to $K$. Define a reduced divisor on the source by

$$
D_X=
\sum_{\substack{D\subset X\text{ prime}:\\
\text{some extension of }v_D\text{ to }L
\text{ is exceptional over }X}}D.
\tag{2}
$$

On the saturated target this is exactly the union of represented sheets above $E$. A target divisor all of whose extensions are exceptional contributes no component to $D_X$. Finiteness follows from the finite support of $E$ and finiteness of the cover. Definition (2) does not depend on a target model, and smooth Calabi–Yau flops preserve it by strict transform.

## The source boundary theorem

**Theorem.** With the preceding notation,

$$
\boxed{\kappa_{\rm exc}(X/K)=\kappa(X,D_X).}
\tag{3}
$$

In particular, intrinsic extraction support is big if and only if $D_X$ is big. Every component of $D_X$ admits a dominant generically finite rational map of degree at most $e-1$ to an uniruled projective surface.

The equality of Iitaka dimensions uses only the normal projective source, the finite field extension, and source divisor saturation. The Calabi–Yau assumptions are used for the surrounding boundedness consequences and the ruling intersection calculation below.

### Ring of the complement

Put

$$
A=\Gamma(S\setminus E,\mathcal O_S)\subset K,
\qquad
C=\Gamma(X\setminus D_X,\mathcal O_X)\subset L.
\tag{4}
$$

The key assertion is

$$
\boxed{C\text{ is the integral closure of }A\text{ in }L.}
\tag{5}
$$

First, $A\subset C$. A source prime $D$ outside $D_X$ has a divisorial target centre $B$ outside $E$, by saturation and (2). For $a\in A$,

$$
\operatorname{ord}_D(a)=r_D\operatorname{ord}_B(a)\ge0.
$$

The prime-divisor criterion on the normal open variety $X\setminus D_X$ proves the inclusion.

Next, let $c\in C$ and take a prime $B\subset S$ outside $E$. Every extension $w$ of $\operatorname{ord}_B$ to $L$ is represented by a source prime outside $D_X$. Therefore $w(c)\ge0$ for all such extensions. Equivalently, $c$ is integral over the discrete valuation ring $\mathcal O_{S,B}$. Since this ring is integrally closed, the coefficients of the monic minimal polynomial of $c$ over $K$ belong to $\mathcal O_{S,B}$. This holds for every $B$ outside $E$, so these coefficients are in $A$. Thus $c$ is integral over $A$.

Conversely, if $c\in L$ is integral over $A$, the inclusion $A\subset C\subset\mathcal O_{X,D}$ for each source prime $D$ outside $D_X$ makes $c$ integral over every such discrete valuation ring. These rings are integrally closed, so $c$ has no pole outside $D_X$ and belongs to $C$. This proves (5).

For any effective divisor $F$ on a normal projective variety $V$,

$$
\Gamma(V\setminus\operatorname{Supp}F,\mathcal O_V)
=\bigcup_{m\ge0}H^0(V,\mathcal O_V(mF)),
\tag{6}
$$

where sections are viewed as rational functions. Its fraction field has transcendence degree $\kappa(V,F)$: the constant rational section $1$ allows the usual ratios of sections to be taken inside this union, and conversely every member is a section of some multiple. Integrality in (5) makes $\operatorname{Frac}C$ algebraic over $\operatorname{Frac}A$. Equations (1), (4), and (6) prove (3).

This compares the union of section spaces, rather than claiming equality in each degree. A pole allowance at an omitted exceptional sheet can change the degree in which a rational function appears. The argument needs no uniform bound for that change.

### Geometry of the components

Let $B\subset E$ and choose an exceptional extension $F$ of its valuation. An exceptional divisor over a smooth threefold is uniruled. Indeed, resolve it by a sequence of blowups of smooth centres; when its valuation first appears, it is birational to the projectivized normal bundle of a centre of codimension at least two, hence is covered by rational curves. Its finite image $B$ is consequently uniruled.

If $D\subset D_X$ lies over $B$, denote the ramification and residue degrees of the extensions by $r_i,f_i$. The map $D\dashrightarrow B$ has degree $f_D$, and at least one other extension is exceptional. Thus

$$
r_Df_D+\sum_{i\ne D}r_if_i=e,
\qquad
\boxed{f_D\le e-1.}
\tag{7}
$$

The source surface need not be uniruled: finite covers of ruled surfaces can have positive Kodaira dimension. What transfers automatically is the degree bound in (7).

### Pure exceptional support

If every extension above every component of $E$ is exceptional over $X$, then $D_X=0$ and

$$
\kappa(S,E)=0.
\tag{8}
$$

More generally, pure exceptional components disappear from the source boundary (2), although the equality (3) includes their possible interaction with the mixed components. They cannot produce bigness without a big $D_X$.

If $L/K$ is Galois, then $D_X=0$. Its Galois group acts birationally on smooth $X$. Birational maps between smooth projective varieties with trivial canonical class are isomorphisms in codimension one, so this action preserves the set of represented prime valuations. Transitivity on the extensions of a target valuation then excludes a mixture of represented and exceptional sheets. In particular, $\kappa_{\rm exc}=0$ for every quadratic extension. This also follows from the existing [normal-closure result](non-general-type-normal-closure.md), but (2) identifies the source-geometric reason.

## A ruling intersection criterion

The following elementary lemma applies to any smooth projective variety of dimension at least two.

**Lemma.** Let $D=\sum_{i=1}^sD_i$ be a nonzero reduced divisor. For every $i$, choose a numerical curve class $c_i$ represented by an algebraic family whose members cover a dense open subset of $D_i$. If there are positive rational numbers $a_i$ such that

$$
A_D:=\sum_i a_iD_i,
\qquad
A_D\cdot c_i\le0\quad\text{for every }i,
\tag{9}
$$

then $D$ is not big. If every inequality in (9) is strict, then $\kappa(D)=0$.

**Proof.** Divisors with the same effective support have the same Iitaka dimension, so suppose that $A_D$ is big. Kodaira's lemma gives an ample effective rational divisor $H$ and an effective rational divisor $G$ with

$$
mA_D\sim_{\mathbf Q}H+G
\tag{10}
$$

for some $m>0$. Write $g_i=\operatorname{mult}_{D_i}G$ and set $t=\min_i(g_i/a_i)$. Then $G-tA_D\ge0$ and at least one $D_i$ is absent from its support. Also $t<m$: otherwise (10) would make an ample divisor plus an effective divisor rationally linearly equivalent to zero, which is impossible after intersection with a high power of an ample divisor.

Choose an index attaining the minimum and a general curve in its covering family. It is not contained in $\operatorname{Supp}(G-tA_D)$, whence

$$
(m-t)A_D\cdot c_i
=H\cdot c_i+(G-tA_D)\cdot c_i>0.
$$

This contradicts (9).

For the strict assertion, take any effective $G\sim_{\mathbf Q}mA_D$ and repeat the minimum-coefficient argument without $H$. If $t<m$, a row with $A_D\cdot c_i<0$ gives a negative number equal to the nonnegative number $(G-tA_D)\cdot c_i$. Hence $G\ge mA_D$. Their effective rationally trivial difference is zero on a projective variety, so every divisible multiple has only its prescribed effective representative. Thus $\kappa(A_D)=\kappa(D)=0$. $\square$

Now suppose each component $D_i$ of the source boundary $D_X$ is smooth and admits a morphism to a curve whose general fibre $C_i$ is $\mathbf P^1$. Adjunction and $K_X=0$ give

$$
D_i\cdot C_i=K_{D_i}\cdot C_i=-2,
\qquad
m_{ij}:=D_j\cdot C_i\ge0\quad(i\ne j).
\tag{11}
$$

Consequently,

$$
\boxed{
\exists\,a_1,\ldots,a_s\in\mathbf Q_{>0}
\text{ with }
\sum_{j\ne i}m_{ij}a_j\le2a_i\ (1\le i\le s)
\quad\Longrightarrow\quad
\kappa_{\rm exc}(X/K)\le2.
}
\tag{12}
$$

The special choice $a_i=1$ works when the other components meet a general ruling fibre of every $D_i$ in total degree at most two. Strict inequality in every row gives $\kappa_{\rm exc}=0$. More generally, (9) applies whenever suitable covering curve classes are known; smooth ruled components are only one transparent sufficient situation. Singular components can be treated on a smooth resolution by adjoining the reduced exceptional support: this preserves Iitaka dimension by the same pullback-and-pushforward comparison used in the extraction-support theorem, and the lemma then applies to the resulting full intersection matrix.

Assume in addition that $K$ has a rationally connected model and $e\le M$. Then (12), together with [the full extraction-support theorem](extraction-support-bound.md), supplies a uniform Hodge bound depending only on $M$. The number of boundary components and the values of the positive weights need not be bounded in advance. The test asks for an intersection inequality, rather than an upper bound for a divisor volume.

Conversely, in the big branch, every proposed system of covering curves and positive weights must violate at least one inequality in (9). When all source components are smooth ruled surfaces, their weighted intersection pattern necessarily violates (12).

## The finite affine model in the big branch

There is also an algebraic consequence of the supplied minimal-model and abundance results. It does not establish boundedness, but makes the residual big branch a finite cover of an affine model with canonical singularities upstairs.

Resolve the saturated target and the norm support, retaining saturation. Its actual extraction support is the strict transform of $E$ together with all new exceptional target divisors, as proved in [extraction-production.md](extraction-production.md#source-divisor-saturation). Write this support again as $E$. The completed pair from [extraction-support-bound.md](extraction-support-bound.md#an-effective-boundary-with-the-full-support) has

$$
B=\Gamma^++\frac1{2e}E,
\qquad
K_S+B\sim_{\mathbf Q}N:=\Gamma^-+\frac1{2e}E,
\qquad\operatorname{Supp}N=E.
\tag{13}
$$

Its positive coefficients lie in a fixed finite set once $e$ is bounded. In the big branch, $K_S+B$ is big. Apply the supplied *Minimal models and Mori fibre spaces for generalized log canonical Q-pairs*, 2026-09-24, source commit `1581d4c`, [Corollary `cor:ordinary`](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), and *Log abundance in characteristic zero*, same date and commit, [Theorem `thm:main`](../input/openai/log-abundance/sections/introduction.tex), exactly as in the existing support theorem. They give a good minimal model and hence finite generation of a sufficiently divisible adjoint section ring.

Since $N$ has full support $E$, the ring $A$ in (4) is the degree-zero part of that section ring localized at the section defining a divisible multiple of $N$. Therefore $A$ is finitely generated. Bigness gives $\operatorname{Frac}A=K$. By (5), $C$ is the normalization of the finitely generated domain $A$ in the finite extension $L/K$, so $C$ is a finite $A$-module and

$$
U:=\operatorname{Spec}C\longrightarrow V:=\operatorname{Spec}A
\tag{14}
$$

is a finite map of degree $e$.

For clarity, $U$ has canonical singularities and trivial Cartier canonical class. To see this, write $S\dashrightarrow S_1\to T$ for the good minimal model and canonical morphism of the pair (13). The effective divisor $N_1\sim_{\mathbf Q}K_{S_1}+B_1$ descends to an effective ample rational divisor $N_T$ on $T$, with $N_1=h^*N_T$. Thus

$$
V\simeq T\setminus\operatorname{Supp}N_T.
\tag{15}
$$

Every prime of this open target has a strict transform on $S_1$ outside $N_1$, hence on $S$ outside $E$. All of its extensions to $L$ are represented on $X$. It follows that every prime of $U$ is represented on $X$. The nowhere-zero volume form $\Omega_X$ consequently has zero divisor on $U$, giving $K_U=0$. For every divisorial valuation centred on $U$, its discrepancy for this canonical-divisor choice is

$$
A_U(w)=\operatorname{ord}_w(\Omega_X)+1=A_X(w)\ge1.
\tag{16}
$$

Hence $U$ is canonical. Its singularities are rational and Cohen–Macaulay, so the Cartier trivial canonical class also makes it Gorenstein. No properness assertion is made for the natural affinization morphism $X\setminus D_X\to U$; fixed source boundary components can affect that issue.

The result is a finite affine model, not a bounded presentation for its coordinate ring. Neither generator degrees nor the geometry of its projective boundary have been bounded.

## What the degree and discrepancies still leave open

The remaining obstruction can now be stated in source geometry.

### Ramification along a ruling

For $D_i\subset D_X$, the target surface $B_i$ is uniruled, and $D_i\dashrightarrow B_i$ has degree $f_i\le e-1$. After resolving a ruling of $B_i$, a component of the generic inverse image of a ruling fibre has degree $d\le f_i$ over $\mathbf P^1$. On its smooth projective model, Riemann–Hurwitz reads

$$
2g-2=-2d+\deg R.
\tag{17}
$$

Bounding $d$ does not bound the branch degree $\deg R$. In particular, (7) does not make the source component ruled. Even when it is ruled, intersections with the other source boundary components enter (12). If the source component is singular, normalization and adjunction introduce conductor and discrepancy terms as well. Thus a useful missing mechanism is a bound or sign control for these ramification, intersection, and conductor contributions. Uniruledness of the target surface alone supplies none of them.

### Minimal covering degree

Suppose $e$ is minimal among finite maps from $X$ to rationally connected threefolds. The maps $D_i\dashrightarrow B_i$ in (7) have function fields of transcendence degree two. They do not give an intermediate field of transcendence degree three inside $L$ or a smaller-degree map from $X$. Therefore the strict inequality $f_i<e$ does not contradict degree minimality. A degree-reduction argument would have to extend the individual surface geometry to a global rationally connected threefold quotient. That extension has not been produced here.

### Divisorial negative part

For big $D_X$, its divisorial Zariski decomposition satisfies

$$
D_X=P_\sigma(D_X)+N_\sigma(D_X),
\qquad
0\le\operatorname{mult}_{D_i}N_\sigma(D_X)\le1.
\tag{18}
$$

The upper bound follows because $D_X$ itself is an effective representative. The negative part has no components outside $D_X$, and the positive part is big. Thus the big branch requires an actual positive part supported on the source surfaces in (2). The fact that the original sheets were exceptional over $X$ does not make these different, represented source divisors a negative part. Criterion (9) is one way to force their support to be nonbig; exceptional discrepancies by themselves do not establish its inequalities.

The complementary [intrinsic completed-adjoint construction](big-adjoint-mechanism.md) makes this distinction on the target as well. It extracts an explicit finite list of monomial valuations and obtains a model on which all higher completion corrections are effective and exceptional, hence asymptotically fixed. Its completed-adjoint ring and minimum volume are intrinsic to $X/K$; for $e\le3$ no such initial negative correction exists. Thus further target resolution cannot remove the residual positive part identified here through $D_X$.

## Outcome

The strongest conclusion is the exact identity (3), supplemented by the general intersection criterion (9) and its ruled-surface form (12). It reduces the unresolved big intrinsic extraction branch to a big reduced divisor on $X$ whose components have bounded-degree uniruled quotients and whose geometry defeats all applicable nonpositive covering-curve tests. The finite affine canonical model (14) is an additional consequence of the supplied MMP and abundance inputs.

A promising next step is to control ramification along the target rulings together with the intersections or conductor of these particular source divisors, or to extend their rulings to a genuine global quotient. No such uniform control or quotient is proved here, and no unrestricted Hodge bound follows from this note.
