# Hodge boundedness from a Calabi–Yau incidence cover

Date: 2026-10-28. Status: new common-cover Hodge theorem, a bounded subgroup-closure construction, and a local limitation, with complete derivations below; pending separate mathematical review. The unrestricted Hodge-bound problem remains unresolved.

The preceding [incidence-correspondence obstruction](covering-correspondence-descent.md) shows that finite incidence and unique hyperelliptic conjugation need not produce a compatible quotient. This note instead controls the quotient which is already given by the incidence field. It does not require the incidence group and hyperelliptic involution to generate a finite group in the main Hodge theorem.

Let $X$ always denote a smooth connected complex projective threefold with

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{1}
$$

A **smooth $K$-trivial cover model** means a smooth connected projective threefold $W$ with $K_W\simeq\mathcal O_W$ and function field $F$ finite over $\mathbf C(X)$. Vanishing of $H^1(\mathcal O_W)$ and $H^2(\mathcal O_W)$ is an additional condition when stated. It does not follow merely because the base $X$ satisfies (1).

The new conclusions have three distinct scopes.

* For a bounded-order Galois incidence extension, a regular deck action on a smooth $K$-trivial cover model gives an explicit Hodge bound from the cover's rational and mod-$p$ Betti numbers. Fixed curves and points provide all quotient corrections, and Smith theory bounds them. No invariant polarization is needed.
* If $\rho(X)=1$, the inherited Galois branch-support theorem makes every Kodaira-dimension-zero Galois incidence normalization finite étale. Thus any smooth $K$-trivial model of that field bounds the Hodge numbers of $X$ directly, without an incidence-degree bound or an initial regular-action hypothesis.
* If instead the smooth strict common-cover model has Picard number one and belongs to a birationally bounded class, its full birational automorphism group is uniformly bounded. A hyperelliptic involution with RC quotient then really generates a bounded finite group with incidence monodromy, producing an actual bounded-degree RC map from $X$.

These hypotheses on the incidence field or its smooth model have not been produced for every $X$.

## A regular deck action retains the quotient correction

Write

$$
b_k(T)=\sum_j\dim_k H^j(T,k),
\qquad
B_m(T)=\max_{\substack{p\text{ prime}\\p\le m}}b_{\mathbf F_p}(T)
\tag{2}
$$

for $m\ge2$. If $m=1$, the group below is trivial and no $B_m$ term is needed.

**Theorem.** Let $F/\mathbf C(X)$ be finite Galois with group $H$, of order $m$. Suppose $F$ has a smooth projective $K$-trivial model $W$ on which $H$ acts regularly. Then

$$
\boxed{b_{\mathbf Q}(X)
\le b_{\mathbf Q}(W)+(m-1)B_m(W).}
\tag{3}
$$

Consequently,

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)
\le\frac{b_{\mathbf Q}(W)+(m-1)B_m(W)-4}{2}.}
\tag{4}
$$

The rational map $W\dashrightarrow X$ need not be a morphism. In particular, the assertion is not obtained by incorrectly injecting ordinary cohomology of $X$ into that of an arbitrary smooth cover model.

### The action preserves the volume form

Pullback of $\Omega_X$ along the generically finite rational map gives a nonzero holomorphic three-form on $W$. One can define it on a graph resolution and use birational invariance of $H^0(K)$ to descend it. Since $K_W\simeq\mathcal O_W$, it is a nowhere-zero scalar multiple of $\Omega_W$. Every element of $H$ fixes it, because it comes from the fixed field $\mathbf C(X)$. Thus the regular action preserves $\Omega_W$.

Put $Z=W/H$. Every stabilizer acts in $\operatorname{SL}(T_wW)$, so $Z$ has Gorenstein quotient singularities and trivial canonical divisor. The descended form on $Z$ is the same rational form as $\Omega_X$ under their common function field. On a common resolution of $Z$ and $X$, its two relative canonical divisors therefore agree.

Apply [Yasuda, *Twisted jets, motivic measures and orbifold cohomology*, Theorem 1.5 (= Corollary 3.16), arXiv:math/0110228v5](https://arxiv.org/pdf/math/0110228v5). It identifies the Hodge structure of $X$ with the orbifold Hodge structure of $Z$. A geometric crepant resolution of $Z$ also exists by [Bridgeland–King–Reid, Theorem 1.2](https://arxiv.org/pdf/math/9908027v2), but no assertion that the original rational map to $X$ is a morphism is required.

### Exact fixed-locus contribution

For $h\in H$, let $C(h)$ denote its centralizer. The orbifold formula gives

$$
H^*(X,\mathbf Q)
\cong
\bigoplus_{[h]\subset H}
\bigoplus_{A\subset W^h/C(h)}
H^{*-2\operatorname{age}(h,A)}(A,\mathbf Q)
\bigl(-\operatorname{age}(h,A)\bigr)
\tag{5}
$$

as graded Hodge structures, with the components grouped by their integer age. The identity sector is $H^*(W,\mathbf Q)^H$. This is Yasuda's definition of orbifold cohomology applied to the global quotient, followed by the preceding comparison theorem.

A nonidentity $h$ cannot fix a divisor. Otherwise its tangent eigenvalues at a general fixed point would be $(1,1,\lambda)$; preservation of the volume form gives $\lambda=1$, and finite-order local linearization would make $h$ the identity. Therefore $W^h$ is a disjoint union of smooth projective curves and points. A fixed curve has age one. An isolated fixed point has age one or two.

For example, the positive correction to $h^{2,1}$ in (5) is exactly the sum of the genera of the centralizer quotients of fixed curves, counted over nonidentity conjugacy classes. The correction to $h^{1,1}$ counts their connected components and the age-one isolated-point orbits. These are genuine crepant-quotient contributions; they are not discarded as graph-resolution artifacts.

Taking total dimensions in (5), and using rational cohomology of a finite quotient as the invariant part of the upstairs cohomology, gives

$$
b_{\mathbf Q}(X)
\le b_{\mathbf Q}(W)
 +\sum_{[h]\ne[1]}b_{\mathbf Q}(W^h).
\tag{6}
$$

### A fixed-locus bound from Smith theory

Fix $h\ne1$, of order $r$, and choose a prime $p\mid r$. The element $u=h^{r/p}$ has order $p$. The Smith–Floyd inequality gives

$$
b_{\mathbf F_p}(W^u)\le b_{\mathbf F_p}(W).
\tag{7}
$$

This is the classical total Betti inequality of Smith theory; see [Borel–Floyd, *Seminar on Transformation Groups*, Chapter III, §4](https://doi.org/10.1515/9781400882670).

Since $u$ also preserves the volume form, its fixed locus consists only of smooth curves and points. These have torsion-free integral cohomology, so the left side of (7) is $b_{\mathbf Q}(W^u)$. The element $h$ acts on this fixed locus. Components permuted nontrivially contribute no fixed points. On a preserved curve $C$, either $h$ acts identically, contributing $2+2g(C)$ to total Betti number, or its restriction is a nontrivial finite-order automorphism. If that restriction has order $s\ge2$, Riemann–Hurwitz bounds its number of fixed points by

$$
\frac{2g(C)-2+2s}{s-1}
\le 2g(C)+2.
$$

The fixed subset of the isolated points cannot be larger than the original set. Therefore

$$
b_{\mathbf Q}(W^h)
\le b_{\mathbf Q}(W^u)
\le b_{\mathbf F_p}(W)
\le B_m(W).
\tag{8}
$$

There are at most $m-1$ nonidentity conjugacy classes. Substituting (8) in (6) proves (3). For (1), $b_{\mathbf Q}(X)=4+2(h^{1,1}(X)+h^{2,1}(X))$, proving (4). $\square$

The mod-$p$ term is part of the hypothesis of this argument. A bound for rational Hodge numbers alone is not silently substituted for it: torsion can increase mod-$p$ Betti numbers. No claim that such torsion growth actually occurs in the specific Calabi–Yau class is needed for this limitation.

## A bounded cover class supplies the mod-$p$ input

Let $\mathcal W$ be a birationally bounded collection of smooth projective strict Calabi–Yau threefolds. The inherited [bounded smooth representative theorem](../../calabi-yau-threefold-hodge-bounds/work/bounded-birational-cy-model.md) supplies finitely many smooth projective families whose fibres are flop models of every member of $\mathcal W$.

After a finite smooth stratification of the bases, each such smooth proper family has only finitely many integral topological types. Hence its fibres have uniformly bounded total mod-$p$ Betti numbers, even when $p$ ranges over all primes. There is no growing set of torsion groups inside a fixed smooth connected family.

The same bound passes to every smooth Calabi–Yau flop model. Here is the integral point. In dimension three, weak factorization uses blowups and blowdowns along smooth points and curves. The integral blowup formula adds only shifted cohomology of those centres, which is torsion-free. Thus all integral cohomology torsion groups are birational invariants for smooth projective threefolds. Smooth Calabi–Yau birational models also have equal rational Betti numbers. The universal coefficient theorem consequently gives

$$
\boxed{b_{\mathbf F_p}(W')=b_{\mathbf F_p}(W)
\quad\text{for every prime }p}
\tag{9}
$$

whenever $W,W'$ are smooth projective birational $K$-trivial threefolds. The required blowup and weak-factorization inputs are the same ones used in [finite-cover-hodge-transfer.md](finite-cover-hodge-transfer.md#birational-descent-after-removing-divisor-support), including [Abramovich–Karu–Matsuki–Włodarczyk, Theorem 0.1.1](https://arxiv.org/abs/math/9904135).

It follows that there is a constant $B_{\mathcal W}$ with

$$
b_{\mathbf Q}(W)\le B_{\mathcal W},
\qquad b_{\mathbf F_p}(W)\le B_{\mathcal W}
\tag{10}
$$

for all members of the whole smooth deformation-and-flop saturation of $\mathcal W$ and all primes $p$. Thus, if $|H|\le A$ and the incidence action is regular on **some smooth Calabi–Yau flop model** in this class, (3) gives

$$
\boxed{b_{\mathbf Q}(X)\le A B_{\mathcal W}.}
\tag{11}
$$

No bound on an invariant ample divisor for that regular action enters (11).

### Apply this to a quadratic RC common cover

Fix $A$. Suppose $F/\mathbf C(X)$ is Galois of degree at most $A$, has a smooth strict Calabi–Yau model $W$, and that model admits a quadratic rational map to a rationally connected threefold. Suppose also that the incidence group acts regularly on some smooth Calabi–Yau flop model of $W$.

The quadratic RC map makes the smooth $W$ collection birationally bounded by the inherited [normal-closure theorem](non-general-type-normal-closure.md): a quadratic extension is its own normal closure and has Kodaira dimension zero. Hence the collection has a constant $B_2$ as in (10). Equation (11) proves a uniform Hodge bound for $X$ depending only on $A$.

This applies, in particular, when $W$ has an actual rational fibration by hyperelliptic curves of genus at least two, by [covering-family-production.md](covering-family-production.md#hyperelliptic-branch). The genus of those curves is not required to be bounded. The group generated by the incidence action and the hyperelliptic involution may be infinite; this does not enter the Hodge-transfer argument.

## Picard number one on the original source

There is a useful application where no initial regular-action hypothesis is required.

**Proposition.** Assume $\rho(X)=1$. Let $F/\mathbf C(X)$ be finite Galois and admit a smooth projective $K$-trivial model $W$. Then the normalization

$$
q:Z\longrightarrow X
$$

in $F$ is finite étale. Consequently $Z$ is smooth and $K$-trivial, and

$$
\boxed{h^{p,q}(X)\le h^{p,q}(W)\quad\text{for every }p,q.}
\tag{12}
$$

Neither a bound for $[F:\mathbf C(X)]$ nor a regular deck action on the initially chosen $W$ is needed.

**Proof.** Let $B$ be the reduced divisorial branch support of $F/\mathbf C(X)$ on $X$. The inherited [Galois branch-support theorem](orbifold-tensor-descent.md#branch-theorem) gives

$$
0=\kappa(W)=\kappa(X,B).
$$

A nonzero effective divisor on a smooth projective variety of Picard number one is ample, hence big. Therefore $B=0$. Purity of the branch locus over smooth $X$ makes the finite normalization $Z\to X$ étale. In particular $Z$ is smooth, projective and $K$-trivial. It is birational to $W$, so its Hodge numbers equal those of $W$. Actual finite étale pullback and trace give a split Hodge injection

$$
H^k(X,\mathbf Q)\hookrightarrow H^k(Z,\mathbf Q),
$$

proving (12). $\square$

The étaleness step is an immediate use of the earlier branch theorem, not an independent new production theorem. The useful common-cover consequence is that a Hodge bound for the smooth $K$-trivial incidence model transfers with no divisor correction at all. In the quadratic-RC common-cover situation above, (12) removes both the degree bound for the incidence cover and the regularization condition, provided $\rho(X)=1$ and the cover model is strict Calabi–Yau.

For a non-Galois incidence extension, this argument applies if its Galois closure has Kodaira dimension zero and a smooth $K$-trivial model. The Kodaira dimension of the original non-Galois incidence field alone is not substituted for that closure condition.

## Picard number one on the common cover produces a map

The following uses Picard number one on $W$, rather than on $X$.

**Lemma.** For a birationally bounded collection $\mathcal W$ of smooth strict Calabi–Yau threefolds with $\rho(W)=1$, there is a constant $N_{\mathcal W}$ such that

$$
\operatorname{Bir}(W)=\operatorname{Aut}(W),
\qquad |\operatorname{Aut}(W)|\le N_{\mathcal W}.
\tag{13}
$$

**Proof.** A Picard-one smooth minimal Calabi–Yau has no projective flop: its nonzero nef classes are ample. Birational self-maps between smooth minimal threefolds factor into flops, so every such self-map is regular. Also

$$
H^0(W,T_W)\simeq H^0(W,\Omega_W^2)=0.
$$

The inherited bounded smooth representative theorem gives bounded flop representatives of $\mathcal W$. At Picard number one there is no change of model, so $\mathcal W$ itself occurs in finitely many smooth projective families with relatively very ample bundles $\mathcal A$.

On a connected such family let $P(n)=\chi(W,A^n)$ be its fixed Hilbert polynomial. Every automorphism acts trivially on $N^1(W)$, since it preserves the positive ray of the rank-one integral lattice. Its graph in $W\times W$, polarized by $A\boxtimes A$, has Hilbert polynomial

$$
\chi\bigl(W,(A\otimes g^*A)^n\bigr)=P(2n).
$$

This equality uses numerical equivalence and therefore does not require the automorphism to preserve a chosen line bundle up to linear equivalence. All automorphism graphs lie in one relative Hilbert scheme of finite type. The graph locus is the relative isomorphism scheme, and its fibres are zero-dimensional because $H^0(T_W)=0$. A quasi-finite morphism of finite type over a quasi-compact base has uniformly bounded geometric fibre cardinality. Taking the maximum across the finitely many families proves (13). $\square$

**Production theorem.** Suppose $F/\mathbf C(X)$ is finite Galois with group $H$. Suppose $F$ has a smooth strict Calabi–Yau model $W$ with $\rho(W)=1$, and $W$ has a birational involution $\tau$ such that the fixed field $F^{\langle\tau\rangle}$ has a rationally connected smooth projective model. Then there is an absolute constant $N_2$ and an actual dominant rational map

$$
\boxed{X\dashrightarrow T,
\qquad T\text{ smooth projective RC},
\qquad \deg(X\dashrightarrow T)\le N_2,}
\tag{14}
$$

whose normal closure has Kodaira dimension zero. In particular, this source collection is uniformly Hodge bounded.

**Proof.** The map $W\dashrightarrow W/\langle\tau\rangle$ has degree two and non-general-type normal closure. The inherited normal-closure theorem makes this $W$ collection birationally bounded. Apply (13) to obtain the absolute group bound $N_2$.

Both $H$ and $\tau$ act regularly on $W$, and

$$
G=\langle H,\tau\rangle\subset\operatorname{Aut}(W)
$$

is a finite group of order at most $N_2$. Put $K=F^G$. The variety with field $F^{\langle\tau\rangle}$ dominates a model of $K$, so the latter has a rationally connected smooth projective model $T$. The inclusion

$$
K\subset F^H=\mathbf C(X)
$$

gives (14), with degree $[G:H]\le N_2$.

The normal closure $L$ of $F^H/K$ is an intermediate field of the finite Galois extension $F/K$. Pullback of canonical forms gives

$$
0=\kappa(\mathbf C(X))\le\kappa(L)\le\kappa(F)=0,
$$

so $\kappa(L)=0$. The normal-closure Hodge theorem applies. $\square$

This is an actual finite-closure mechanism from a geometric condition on the common cover. It requires no prior bound on the incidence-group order. An actual hyperelliptic rational curve fibration of $W$ supplies $\tau$ and the RC quotient. There is still no theorem producing a Picard-one smooth strict model of every relevant incidence field.

## A local obstruction to smooth regularization

The regular-action hypothesis in the main Hodge theorem cannot be replaced merely by the assertion that the finite birational action preserves a volume form. There is already a local projective-resolution obstruction.

Consider the completed local isolated terminal Gorenstein germ

$$
Z=\operatorname{Spec}\frac{\mathbf C[[x,y,z,t]]}{(xy-z^3+t^3)},
\qquad
g(x,y,z,t)=(x,y,\zeta z,\zeta^{-1}t),
\qquad\zeta^3=1,quad\zeta\ne1.
\tag{15}
$$

It is of type $cA_2$, and $g$ has order three. It preserves the residue volume form

$$
\Omega=\frac{dx\wedge dz\wedge dt}{x}.
$$

The germ has smooth projective small resolutions. For an explicit construction, write $z^3-t^3=l_1l_2l_3$ with distinct linear forms and blow up $(x,l_1)$. In the chart $l_1=xu$, the equation becomes $y=u l_2l_3$ and the chart is smooth. The other chart, $x=l_1v$, has equation $vy=l_2l_3$, an ordinary node. Blowing up $(v,l_2)$ there resolves it; globally this is the next blowup associated with the ordered factors. The exceptional fibre consists of curves, and both steps are projective. The resulting smooth map is small and crepant.

The local class group is

$$
\operatorname{Cl}(Z)
\simeq\mathbf Z^3/\langle(1,1,1)\rangle,
\tag{16}
$$

generated by $D_i=\{x=l_i=0\}$. This is the $cA$ class-group calculation of [Iyama–Wemyss, *Reduction of triangulated categories and maximal modification algebras for $cA_n$ singularities*, Theorem 5.19, arXiv:1304.5259v2](https://arxiv.org/pdf/1304.5259v2). The three divisors are cyclically permuted by $g$, so

$$
\operatorname{Cl}(Z)_\mathbf R^{\langle g\rangle}=0.
\tag{17}
$$

If a projective small resolution $V\to Z$ were $\langle g\rangle$-equivariant, averaging a relatively ample line bundle would give a $g$-invariant relatively ample class. Smallness and smoothness identify $\operatorname{Pic}(V)_\mathbf R$ with $\operatorname{Cl}(Z)_\mathbf R$. Equation (17) makes that class zero, contradicting positive degree on an exceptional curve. Thus no such equivariant projective small resolution exists. Since $Z$ is terminal, any crepant resolution must be small.

This is a **local** obstruction over the specified terminal germ. It is not a compact Calabi–Yau counterexample, and it does not assert that every incidence action fails to regularize on some smooth model. It shows why the finite-group good model supplied by the accepted MMP, which can be terminal and non-$\mathbf Q$-factorial, is not automatically the smooth regular model required by (3). Resolving an arbitrary group model introduces the curve-supported cohomology terms emphasized in [finite-cover-hodge-transfer.md](finite-cover-hodge-transfer.md); they cannot be ignored.

## Remaining incidence condition

The common-cover route now has the following genuinely sufficient inputs.

| Geometric input | Result | Condition still requiring production |
| --- | --- | --- |
| Bounded-order Galois incidence field, bounded smooth $K$-trivial cover topology, regular action on a smooth model | Hodge bound (3), with all quotient corrections retained | Produce that smooth regular model and the cover bound |
| Quadratic RC smooth strict common cover, bounded incidence order, regular action on a smooth flop model | Uniform Hodge bound even when the generated conjugacy group is infinite | Produce the strict common-cover model and regularization |
| Picard-one original source and a smooth $K$-trivial Galois common-cover model | Étale normalization and Hodge domination (12), independent of degree | Produce a common-cover Hodge bound |
| Picard-one smooth strict common cover with a quadratic RC quotient | Actual bounded finite closure and favorable RC map (14) | Produce that Picard-one common-cover model |

Bounded genus or gonality of the covering curves alone does not supply these hypotheses. The genus controls the incidence ramification degree along a general curve, but it does not by itself make the incidence field $K$-trivial, bound its integral topology, or provide a smooth equivariant minimal model. A bare canonical incidence normalization may be singular and has not been substituted for the smooth model in the main theorem. No unrestricted production theorem follows, and the original Hodge-sum proposition remains unresolved.
