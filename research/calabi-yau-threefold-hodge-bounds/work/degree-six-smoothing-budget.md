# Degree-six smoothing budget

Research date: 2026-10-12. The zero local Chern cost of degree-six del Pezzo divisors in [type-ii-chern-budget.md](type-ii-chern-budget.md) does not prevent a global count. Smoothing them successively, while preserving an ample polarization's second-Chern pairing, gives such a count.

Subsequent improvement: [the logarithmic argument](logarithmic-type-ii-budget.md) now bounds the same degree-six collection by two at $c=12$, and [the reduced-divisor version](reduced-type-ii-budget.md) bounds all primitive type-II divisors together by five. The proof below is retained for its independent smoothing, polarization, and persistence mechanism.

## Theorem

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be very ample, and write

\[
c=c_2(X)\cdot H>0.
\]

Let $E_1,\ldots,E_n$ be distinct smooth degree-six del Pezzo exceptional divisors of primitive type-II contractions on $X$. Then

\[
\boxed{6n<63c.}
\tag{1}
\]

In particular,

\[
\boxed{c_2(X)\cdot H=12\quad\Longrightarrow\quad n\leq125.}
\tag{2}
\]

The proof constructs a sequence of projective contraction–smoothing transitions ending at a smooth strict Calabi–Yau threefold $Y$ with an ample integral divisor $A$ such that

\[
c_2(Y)\cdot A=c,\qquad e(X)-e(Y)=6n.
\tag{3}
\]

The statement is a derived consequence of the cited smoothing, deformation, and very-ampleness results. It does not bound the full Picard number.

## One contraction

Let $L$ be an ample integral divisor on the current smooth threefold and $E$ one of the remaining primitive degree-six divisors. Primitivity and adjunction give

\[
L|_E\equiv a(-K_E),\qquad E|_E=K_E.
\]

The positive coefficient $a$ is an integer: $E$ has a $(-1)$-curve $\ell$ with $(-K_E)\cdot\ell=1$, so $a=L\cdot\ell$. Since a rational surface has no nontrivial numerically trivial line bundle, the numerical restriction identity is also a line-bundle identity.

Set

\[
D=L+aE.
\]

It is nef, is zero exactly on curves in $E$, and is big because

\[
D^3=L^3+6a^3>0.
\]

Thus a sufficiently divisible multiple defines the primitive contraction $f:X\to Z$ of $E$ to a point. The integral descent argument in [cartier-descent.md](cartier-descent.md) gives an ample Cartier divisor $B$ on $Z$ with

\[
f^*B=D.
\tag{4}
\]

Explicitly, two consecutive sufficiently large powers of $D$ are globally generated and factor through $f$; dividing their descended line bundles gives (4) without a Cartier-index multiplier.

Adjunction gives $c_2(X)\cdot E=12-2K_E^2=0$, hence

\[
c_2(X)\cdot D=c_2(X)\cdot L.
\tag{5}
\]

The target has rational singularities, so $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$. Therefore $B$ extends over a sufficiently small disk in each smoothing component, and the extension is ample on nearby smooth fibers. Projection formula, rationality, and flatness give

\[
\chi(Y,B_t^{\otimes k})=\chi(Z,B^{\otimes k})
=\chi(X,D^{\otimes k})
=\frac{D^3}{6}k^3+\frac{c_2(X)\cdot L}{12}k.
\tag{6}
\]

Comparing Riemann–Roch on $Y$ proves $c_2(Y)\cdot B_t=c_2(X)\cdot L$. Thus the ample polarization passes through this transition with its second-Chern pairing unchanged. It need not be very ample at intermediate stages.

## Choice of smoothing

[Gross, *Deforming Calabi–Yau Threefolds*, Proposition 5.4 and Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022) identify the germ with the anticanonical cone over $E$ and establish global smoothability of its primitive contraction. More precisely, [Kapustka–Kapustka, *Primitive Contractions of Calabi–Yau Threefolds I*, Theorem 3.3 and Remarks 3.4–3.5](https://arxiv.org/pdf/math/0703810#page=6) identify the global deformation germ with the product of the local deformation germ and a smooth factor. Consequently **both** local degree-six smoothing components occur globally for this one primitive contraction.

Their local base is a plane and a line meeting at the origin:

\[
\operatorname{Spec}\frac{\mathbf C[[u,v,w]]}{(uw,vw)}.
\]

The two local Milnor fibers $F$ have the following invariants. The compactifications are the sweep-out models in Gross §5.5; the local components are also described in [Altmann, *The Versal Deformation of an Isolated Toric Gorenstein Singularity*, §2.5 and Example 8.2](https://www.math.fu-berlin.de/altmann/PAPER/versal.pdf).

| Component | Compactification $V$ with $F\simeq V\setminus E$ | $b_2(F)$ | $b_3(F)$ | $e(F)$ | $e(E)-e(F)$ |
| --- | --- | ---: | ---: | ---: | ---: |
| Line | $(\mathbf P^1)^3$ | $2$ | $1$ | $2$ | $4$ |
| Plane | Flag threefold $(1,1)\subset\mathbf P^2\times\mathbf P^2$ | $1$ | $2$ | $0$ | $6$ |

Here $e(E)=6$, while the two compactifications have Euler characteristics $8$ and $6$. Choosing the plane component therefore gives

\[
e(X)-e(Y)=6.
\tag{7}
\]

Equivalently, the primitive transition has Hodge change $(-1,+2)$ by Kapustka–Kapustka, Proposition 3.1 and Theorem 3.3. The nonzero $b_2(F)$ is essential: the isolated-complete-intersection expression $e(E)-1+\mu$ is not valid here.

## Persistence of the other divisor

Distinct primitive type-II exceptional divisors are disjoint, as explained in [type-ii-chern-budget.md](type-ii-chern-budget.md). After contracting $E_1$, every other $E_j$ lies in the target's smooth locus and has normal bundle $K_{E_j}$. Since $E_j$ is rational,

\[
H^0(E_j,K_{E_j})=H^1(E_j,K_{E_j})=0.
\]

The relative Hilbert scheme is therefore étale at $[E_j]$. After shrinking a smoothing disk, each $E_j$ extends uniquely to an embedded divisor $E_{j,t}$. Smoothness, the del Pezzo property, degree six, and pairwise disjointness persist. The relevant embedded deformation obstruction is $H^1(N)$, and the tangent space is $H^0(N)$; see the [Stacks obstruction statement](https://stacks.math.columbia.edu/tag/0CZU) and [description of lifts](https://stacks.math.columbia.edu/tag/0CZV), applied to the Cartier ideal of $E_j$.

Their primitive contraction property also persists. Here is a direct topological proof which does not assume that every nearby cohomology class extends across the singular central fiber. Let $U=X\setminus E_1$. The Thom–Gysin sequence contains

\[
H^2(X,\mathbf Q)\longrightarrow H^2(U,\mathbf Q)
\longrightarrow H^1(E_1,\mathbf Q)=0.
\tag{8}
\]

The first arrow is surjective. The complement of a small exceptional neighborhood is homotopy equivalent to $U$ and is the common exterior of the resolution and smoothing surgeries. It contains the remaining divisors. A differentiable trivialization of the family of pairs identifies their restrictions on this exterior.

Accordingly every class in $H^2(Y,\mathbf Q)$, restricted to $E_{j,t}$, comes from a class in $H^2(X,\mathbf Q)$ by (8). The original restriction image has dimension one because $E_j$ was primitively contractible and $H^2(X,\mathbf Q)$ consists of divisor classes. The new image also contains the nonzero class

\[
[E_{j,t}]|_{E_{j,t}}=K_{E_{j,t}}.
\]

Thus the new restriction image has dimension exactly one. For an integral ample divisor $L_t$ on $Y$, its restriction is $a_j(-K_{E_{j,t}})$ with $a_j$ a positive integer, since $-K_{dP_6}$ is primitive in the Picard lattice. The divisor $L_t+a_jE_{j,t}$ is nef and big and vanishes precisely on curves in $E_{j,t}$. Its contraction is primitive because those curves span one numerical ray. This also recovers the criterion in Kapustka–Kapustka, Lemma 2.5.

Therefore the operation in the preceding sections can be repeated until all $n$ chosen divisors have been smoothed, choosing the Euler-drop-six branch at every step. Taking the initial polarization to be $H$ and using (5)–(7) proves (3).

## Final Euler estimate

The initial very ample polarization gives

\[
e(X)<15c
\]

by [fixed-chern.md](fixed-chern.md). The final divisor $A$ is ample. [Gallego–Purnaprajna, *Very Ampleness and Higher Syzygies for Calabi–Yau Threefolds*, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036#page=38) makes $8A$ very ample. Kanazawa's strict inequality $e(Y)>-6c_2(Y)\cdot(8A)$ therefore gives

\[
e(Y)>-48c.
\]

Combining these two estimates with (3) yields

\[
6n=e(X)-e(Y)<63c,
\]

as asserted. At $c=12$, this is $n<126$, hence $n\leq125$.

Only the final ample polarization is multiplied by eight. No factor accumulates with the number of transitions.

## Simultaneous smoothing

Existence of some simultaneous global smoothing also follows directly from [Gross, Theorem 4.3](https://arxiv.org/pdf/alg-geom/9506022#page=32). The integral divisor

\[
D=H+\sum_i a_iE_i
\]

contracts exactly the selected disjoint divisors. The resulting target is $\mathbf Q$-factorial: it factors through each individual primitive target, and the further map contracts only the other disjoint divisors. Thus a neighborhood of each singular point is algebraically isomorphic to the corresponding individual target neighborhood, which is $\mathbf Q$-factorial. Away from these points the target is smooth.

Each singularity is good in Gross's Definition 4.2, as verified in his Theorem 5.8 proof for smooth degree-six del Pezzo contractions. The hypotheses of Theorem 4.3 therefore hold at all points simultaneously.

An arbitrary smoothing supplied this way has Euler drop at least $4n$, giving the weaker but sufficient count $4n<63c$. The sharper theorem above uses successive single-contraction branch choices and does not assume that arbitrary prescribed combinations of simultaneous local branches globalize.

## Scope

This closes the degree-six count left open by the direct Chern-pairing correction. Together with the high-degree result, $c=12$ allows at most $125+5=130$ smooth primitive type-II exceptional del Pezzo divisors of degree at least six.

The argument does not yet bound the lower-degree divisors. Their correction changes the pairing by the positive quantity $a(12-2d_E)$, so the fixed-pairing estimate used here no longer applies. Nor does this count control type-III divisors, small contractions, or Picard directions not supplied by these exceptional surfaces. The unrestricted fixed-$c$ Picard bound remains open.
