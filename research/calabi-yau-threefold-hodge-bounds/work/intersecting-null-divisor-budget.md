# Chern budget for intersecting null divisors

Date: 2026-10-14. This note allows the divisors in the reduced logarithmic construction to intersect. It gives a fixed-Chern bound for the entire active exceptional configuration of a nonsemiample extremal nef ray. The argument is a deduction from the stated primary sources and previous active-facet result, pending independent review.

Scope updated: 2026-10-27. The paired primes used in the numerical bound need only be integral Gorenstein del Pezzo surfaces. Their normality is not inferred from the active-facet theorem; the weight estimates below do not require it. The complete numerical bridge restores the polyhedral reduction on a nonfibred threefold with no small contraction, without an extra finite-wall hypothesis.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $D$ be a nonzero rational nef divisor which is not semiample. Let $E_1,\ldots,E_p$ be distinct prime divisors with

$$
D|_{E_i}\equiv0.
\tag{1}
$$

They may intersect and may be singular. Put $B=\sum_iE_i$. Then

$$
\boxed{\Gamma=6c_2(X)+3\sum_iE_i^2+B^2
\in\overline{\operatorname{NE}}(X).}
\tag{2}
$$

For every integral ample $H$, put $c=c_2(X)H$ and $w_i=-HE_i^2$. If $p>0$, then

$$
\boxed{w_i\in\mathbf Z_{>0},\qquad
W:=\sum_iw_i<2c.}
\tag{3}
$$

In particular $p\le2c-1$. The estimate is independent of $\rho(X)$ and does not require a big common supporting divisor.

Now assume additionally that the nef cone is rational polyhedral, that $D$ spans one of its extremal rays, that $D^3=c_2(X)D=0$, and that every facet containing $D$ is divisorial. The active-facet calculation in [chern-null-active-facet.md](chern-null-active-facet.md) supplies (1) for the associated exceptional primes. Then

$$
\boxed{\rho(X)\le4c-1\quad\text{for integral ample }H.}
\tag{4}
$$

If $H$ is very ample, the stronger bound is

$$
\boxed{\rho(X)\le2c-1.}
\tag{5}
$$

Thus the Chern-null polyhedral residual at $c=12$ has $\rho\le47$ for an ample polarization and $\rho\le23$ for a very ample polarization of that same Chern degree. These are bounds with fixed Chern pairing, not absolute rank bounds when $c$ varies.

For very ample $H$, combining (5) with the strict Euler bound $e(X)>-6c$ in [fixed-chern.md](fixed-chern.md) also gives

$$
h^{1,1}(X)+h^{2,1}(X)=2\rho(X)-\frac{e(X)}2\le7c-3.
\tag{5a}
$$

Here $e(X)/2$ is integral. At $c=12$, this is $h^{1,1}+h^{2,1}\le81$, under the same active-facet hypotheses as (5).

## Residue sequence without disjointness

Locally choose an equation $f_i$ for each $E_i$ meeting the open set, and define

$$
\mathcal V=\Omega_X^1+\sum_i\mathcal O_X\frac{df_i}{f_i}
\subset\Omega_X^1(*B).
\tag{6}
$$

Replacing $f_i$ by a unit times $f_i$ changes $df_i/f_i$ by a regular differential, so these coherent subsheaves glue. The sheaf $\mathcal V$ is torsion-free of rank three. It need not be locally free or reflexive.

There is nevertheless an exact sequence

$$
0\longrightarrow\Omega_X^1\longrightarrow\mathcal V
\longrightarrow\bigoplus_i\mathcal O_{E_i}\longrightarrow0.
\tag{7}
$$

To verify it, work in a regular local ring $R$. If $\sum_i a_i\,df_i/f_i$ is regular, localize at the generic point of $E_j$. Every term except the $j$th is regular there, while characteristic zero and generic smoothness show that $df_j$ does not vanish modulo $f_j$. Consequently $a_j$ is divisible by $f_j$ at that height-one prime. Since $f_j$ generates the corresponding prime ideal in the regular local ring, $a_j\in(f_j)$ already in $R$. This holds for every $j$. Conversely, these divisibilities plainly make the sum regular. Thus its residue coefficients are independent modulo the ideals $(f_i)$, even at intersections. They give exactly (7).

This extends the sheaf used in [reduced-type-ii-budget.md](reduced-type-ii-budget.md). It does not identify $\mathcal V$ with a reflexive logarithmic cotangent sheaf, and it requires no normal-crossing hypothesis.

## Mixed nef semistability

Let $\mathcal V\twoheadrightarrow\mathcal Q$ be a torsion-free quotient and let $\mathcal Q_0$ be the image of $\Omega_X^1$ in $\mathcal Q$. It is a torsion-free quotient of $\Omega_X^1$ of the same generic rank as $\mathcal Q$.

[Campana–Păun, Theorem 1.3 with zero boundary](https://arxiv.org/pdf/1508.02456v4#page=3) makes $\det\mathcal Q_0$ pseudoeffective. The divisorial part of $\mathcal Q/\mathcal Q_0$ is effective, so $\det\mathcal Q$ is pseudoeffective too. For any ample integral $A$, the curve class $D A$ is movable and nonzero. Every quotient of $\mathcal V$ therefore has nonnegative slope for the mixed nef polarization $(D,A)$.

On the other hand, (1) and (7) give

$$
c_1(\mathcal V)DA=BDA=0.
$$

Thus $\mathcal V$ is slope-semistable of slope zero for $(D,A)$. After clearing denominators of $D$, [Langer, Theorem 3.13 and the ordered-polarization convention in §2.1](https://arxiv.org/pdf/2107.03125v2#page=8) applies directly: its nef tuple need only have numerically nontrivial product, and its sheaf need only be torsion-free. It gives

$$
\Delta(\mathcal V)A\ge0.
\tag{8}
$$

The factor retained in this three-dimensional discriminant pairing is $A$, since the tuple is ordered $(D,A)$. Bigness of $D$ is not required.

## Chern calculation and Hodge sign

Sequence (7) gives

$$
c_1(\mathcal V)=B,\qquad
\operatorname{ch}_2(\mathcal V)=-c_2(X)-\frac12\sum_iE_i^2.
$$

Therefore

$$
c_2(\mathcal V)=c_2(X)+\sum_iE_i^2+\sum_{i<j}E_iE_j
$$

and

$$
\Delta(\mathcal V)
=6c_2(\mathcal V)-2c_1(\mathcal V)^2
=6c_2(X)+4\sum_iE_i^2+2\sum_{i<j}E_iE_j
=\Gamma.
$$

Since (8) holds for every ample $A$, duality between the nef cone and the closed cone of curves proves (2).

The form $Q_H(U,V)=HUV$ is Lorentzian. Condition (1) puts every $E_i$, and their sum $B$, in $D^{\perp_{Q_H}}$. If $\nu(D)=2$, then $Q_H(D,D)>0$ and this orthogonal space is negative definite. If $\nu(D)=1$, it is negative semidefinite, with radical $\mathbf R D$. No nonzero effective divisor in it can be proportional to $D$: such numerical proportionality would give an effective multiple of the rational class $D$, since numerically trivial line bundles on a strict Calabi–Yau threefold are torsion. Threefold log abundance would then make $D$ semiample, contrary to the hypothesis.

Consequently

$$
HE_i^2<0\quad\text{for every }i,\qquad HB^2<0.
\tag{9}
$$

Here $D$ cannot be big, because a nef big divisor on $X$ is semiample. Its numerical dimension is therefore one or two, covering all cases above. Intersecting (2) with $H$ now gives

$$
0\le\Gamma H=6c-3W+HB^2<6c-3W,
$$

which proves (3). Notice that the positive cross-intersections of the $E_i$ have been retained in $B^2$; discarding them would give the wrong discriminant. Their total is controlled by the Hodge sign of $B$.

## From divisor count to Picard rank

Let $N$ be the number of facets containing the extremal ray of $D$, let $p$ be the number of distinct active exceptional primes, and let $b$ count primes supporting two active contractions. The active-facet result proves that every prime supports at most two rays, and every repeated prime is an integral Gorenstein del Pezzo surface with two type-III rulings. Moreover,

$$
N=p+b,\qquad N\ge\rho(X)-1.
\tag{10}
$$

For a nonsemiample $D$, that result also proves $b\ge1$. With only ampleness, $p\le W\le2c-1$ and $N\le2p$, so (10) gives $\rho(X)\le4c-1$.

If $H$ is very ample, its restriction to each paired del Pezzo surface is very ample. The elementary Gorenstein del Pezzo lemma in [reduced-type-ii-budget.md](reduced-type-ii-budget.md#very-ample-weight) gives

$$
w_i=-HE_i^2=(-K_{E_i})(H|_{E_i})\ge3
$$

on every paired prime. Every other active prime still contributes at least one. Therefore

$$
W\ge p+2b=N+b\ge\rho(X)-1+b\ge\rho(X).
$$

Combine this with $W<2c$ and integrality to obtain (5). This uses the active facet count, not an identification of Picard rank with the number of exceptional divisors.

For example, if all paired primes have degree eight, the retained cubic identity gives $w_i=2(Hf_i+Hg_i)\ge4$ for their two whole general fibre classes. This does not require identifying the surfaces with $\mathbf P^1\times\mathbf P^1$. The same calculation yields the slightly more precise

$$
\rho(X)+2b-1\le W<2c.
$$

The difference-rank refinement can retain $b\ge\operatorname{rank}q_D$ in numerical dimension one, or $b\ge\operatorname{rank}q_D-1$ in numerical dimension two. These additions constrain the remaining configuration but do not bound $c$ itself.

## Remaining scope

The proof bounds all prime divisors numerically trivial for a fixed nonsemiample rational nef divisor, even when those divisors intersect. Its rank conclusion additionally requires an extremal nef ray and divisorial active facets. The [polyhedral reduction](chern-null-polyhedral-reduction.md) now supplies its finite-cone conclusion from nonfibredness and absence of small contractions in its stated rank range: the [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) verifies the growth input needed for divisorial-wall finiteness. This restoration supplies no automatic normality or smoothing for the paired primes.

A smoothing that preserves the nonsemiample divisor need not preserve extremality, rational polyhedrality, or absence of small contractions. Thus (4)–(5) cannot automatically be reapplied after such a transition. Nor is $c_2(X)H$ uniformly bounded across the unrestricted target class. The fixed-Chern estimate is substantive but does not settle the absolute Hodge-bound problem.

Status: complete deduction as written, pending independent review. Only this new note was created; no index or old note was changed and no commit was made.
