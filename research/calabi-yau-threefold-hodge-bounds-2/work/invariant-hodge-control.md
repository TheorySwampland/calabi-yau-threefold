# Cubic invariant Hodge control from the connected pencil and conductor

Date: 2026-10-28. Status: new geometric deductions beyond commit d8741b3, pending separate mathematical review. The note classifies the connected canonical-pencil base and bounds the part of the source's middle Hodge structure not supported on divisors by a transcendental conductor. It does not prove a uniform bound for all cubic Calabi–Yau sources.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Suppose $F=\mathbf C(X)$ has a non-Galois degree-three subfield $K$ with a rationally connected smooth projective model. Let $L/K$ be its normal closure, with $G=S_3$, $H=C_2$, and $F=L^H$.

Resolve the standard canonical pencil on a smooth projective $G$-model of $L$, and take its connected Stein factorization

$$
Y\xrightarrow{h}C\xrightarrow{\nu}\mathbf P^1_t.
\tag{1}
$$

Here $\mathbf P^1_t$ is the projective standard-representation pencil in [cubic-field-reduction.md](cubic-field-reduction.md). Put $d=\deg\nu$.

**Theorem 1.** The only possibilities are

$$
\boxed{(g(C),d)=(0,1),\ (0,2),\ (1,3).}
\tag{2}
$$

In the elliptic case, $q(Y)=1$ and $A_3$ acts on $C$ by translations without fixed points. The quotient $B=C/G$ is $\mathbf P^1$. The branch signature of $C\to B$ is $(2,2,3)$ for rational $C$, and $(2,2,2,2)$ for elliptic $C$. This controls the connected base, not the genus of a curve in the unresolved pencil's base locus.

Choose a smooth projective model $f:S\to B$ of $K$ with connected fibres. On an open $B^\circ$ where $f$ is smooth and $C\to B$ is étale, let $\mathbb V$ be $R^2f_*\mathbf Q$ modulo the geometric-generic Néron–Severi local system. Let $\mathbb L$ be the rank-two standard local system of $C\to B$. Put

$$
P=IH^1(B,\mathbb V\otimes\mathbb L),
\qquad
a(X)=\frac12\dim N^1H^3(X,\mathbf Q).
\tag{3}
$$

**Theorem 2.** There is a surjection of polarizable pure Hodge structures

$$
\boxed{P\twoheadrightarrow
\mathcal T^3(X):=H^3(X,\mathbf Q)/N^1H^3(X,\mathbf Q),}
\tag{4}
$$

and $h^{3,0}(P)=h^{0,3}(P)=1$. Consequently,

$$
\boxed{h^{2,1}(X)\le a(X)+\frac{\dim P-2}{2}.}
\tag{5}
$$

The dimension in (5) has a conductor formula that cancels the total rank of constant fibre cohomology. Let $r=\operatorname{rank}\mathbb V$, let $T_s$ be its local monodromy, and define

$$
k_s(\lambda)=\dim_{\mathbf C}\ker(T_s-\lambda I),
\qquad
h_0=\dim H^0(B^\circ,\mathbb V\otimes\mathbb L).
\tag{6}
$$

For a primitive cube root $\zeta$, put

$$
\delta_s=
\begin{cases}
2(r-k_s(1)),&s\text{ is unbranched in }C\to B,\\
r-k_s(1)-k_s(-1),&s\text{ has inertia }C_2,\\
-k_s(\zeta)-k_s(\zeta^2),&s\text{ has inertia }C_3.
\end{cases}
\tag{7}
$$

Only finitely many terms are nonzero. Then

$$
\boxed{\dim P=\sum_s\delta_s+2h_0,\qquad
h^{2,1}(X)\le a(X)+\frac12\sum_s\delta_s+h_0-1.}
\tag{8}
$$

All summands are nonnegative in the elliptic-base case. In the rational-base case the unique order-three branch value supplies the displayed possible negative resonance term. A constant summand of $\mathbb V$ contributes zero to $P$.

If $\mathbb V$ has trivial local monodromy at every branch value of $C\to B$, then $h_0=0$ and

$$
\boxed{
h^{2,1}(X)\le
a(X)+\sum_{s\text{ unbranched in }C\to B}
\operatorname{codim}\ker(T_s-I)-1.}
\tag{9}
$$

This is a direct vanishing-cycle conductor bound without a canonical-volume or polarization bound. Uniform control of its source Gysin term and conductor is not established here.

## Input

The full [entry](../ENTRY.md) and [input authority](../input/README.md) were reread for this continuation. The supplied 2026 results retain their authority and scope.

The starting geometric facts are

$$
H^0(Y,K_Y)=\operatorname{Std}\oplus\operatorname{sgn}^{\oplus m},
\qquad
H^0(Y,\Omega_Y^1)=\operatorname{sgn}^{\oplus q},
\qquad q\le2,
\tag{10}
$$

from [cubic-field-reduction.md](cubic-field-reduction.md) and [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md). The standard canonical representation occurs exactly once, and its projective action is faithful.

The previously proved transfer is

$$
\mathcal T^3(X)\simeq\mathcal T^3(Y)^H,
\qquad
\mathcal T^3(Y)^G=0.
\tag{11}
$$

See [finite-cover-hodge-transfer.md](finite-cover-hodge-transfer.md) for its proof and the retained term $a(X)$, and [decomposition-support-hodge.md](decomposition-support-hodge.md) for the stronger intersection-cohomology comparison canceling common resolution divisors. No ordinary-$H^3$ invariance under unresolved rational maps is assumed.

The new argument uses the Hodge-compatible decomposition theorem and relative hard Lefschetz from [de Cataldo–Migliorini, Hodge-theoretic aspects of the Decomposition Theorem](https://arxiv.org/abs/0710.2708). Purity of (3) is the curve case of [Zucker, Hodge theory with degenerating coefficients](https://annals.math.princeton.edu/1979/109-3/p01). The Euler–Poincaré formula is derived below from local invariant stalks; see also the parabolic-cohomology construction of [Dettweiler–Wewers](https://arxiv.org/abs/math/0310139).

## The connected canonical base

On the resolved model write

$$
K_Y\sim E+h^*A,\qquad E\ge0,\qquad
A=\nu^*\mathcal O_{\mathbf P^1}(1).
\tag{12}
$$

The full fixed divisor $E$ is $G$-invariant. Its canonical section gives an equivariant injection

$$
H^0(C,A)\hookrightarrow H^0(Y,K_Y).
\tag{13}
$$

The original pencil supplies one standard summand. Equation (10) therefore forces

$$
H^0(C,A)=\operatorname{Std}\oplus\operatorname{sgn}^{\oplus b}
\tag{14}
$$

for some $b\ge0$: there is no trivial summand and no second standard summand.

The action on $C$ is faithful because it induces the faithful action on $\mathbf P^1_t$. Pullback embeds $H^0(C,K_C)$ into the sign-isotypic space $H^0(Y,\Omega_Y^1)$, so $A_3$ acts trivially on all holomorphic one-forms on $C$. If $g(C)\ge2$, an automorphism acting trivially on those forms is the identity. This contradicts faithfulness. Thus $g(C)\le1$.

### Rational base

For $C\simeq\mathbf P^1$, every linearization of $A=\mathcal O_{\mathbf P^1}(d)$ differs from the standard one by a character. Hence

$$
H^0(C,A)\simeq\operatorname{Sym}^d(\operatorname{Std})\otimes\chi,
\qquad \chi\in\{1,\operatorname{sgn}\}.
\tag{15}
$$

The invariant polynomial ring of the standard representation is generated in degrees two and three. Its anti-invariant polynomials are the degree-three discriminant times invariant polynomials.

If $\chi=1$, absence of an invariant section forces $d=1$, since every integer $d\ge2$ equals $2a+3b$. If $\chi=\operatorname{sgn}$, degree $d$ must have no anti-invariant polynomial; among positive degrees this leaves only $d=1,2,4$. But

$$
\operatorname{Sym}^4(\operatorname{Std})
\simeq1\oplus\operatorname{Std}^{\oplus2},
\tag{16}
$$

so $d=4$ would violate the unique standard summand in (14). Thus $d=1$ or $2$. The complete section representation is respectively $\operatorname{Std}$ or $\operatorname{Std}\oplus\operatorname{sgn}$. In particular $m=0$ in (10) forces $d=1$.

### Elliptic base

If $g(C)=1$, the order-three elements act trivially on the one-form and hence by nontrivial translations. Put $C'=C/A_3$, an elliptic curve. The linearized line bundle $A$ descends to $A'$ on $C'$, with $\deg A=3\deg A'$.

For the étale cyclic cover $\rho:C\to C'$, the three eigensheaves of $\rho_*A$ are $A'$ tensored with degree-zero torsion line bundles. Since $\deg A'>0$, all three section dimensions equal $\deg A'$ by Riemann–Roch. The two nontrivial character dimensions in (14) are one, so $\deg A'=1$, $d=3$, and $b=1$.

The quotient $C/H$ has genus zero because its one-forms would pull back to $X$; $B=C/G$ has genus zero as well. For rational $C$ the faithful $S_3$ action has signature $(2,2,3)$. For elliptic $C$, only order-two inertia remains, and Riemann–Hurwitz gives four branch values.

Finally, the elliptic case has $q(Y)=1$. If $q(Y)=2$, the Albanese argument in [cubic-resolvent-geometry.md](cubic-resolvent-geometry.md#irregularity-bound) supplies a genus-two Albanese Stein curve on which $A_3$ acts identically. Every map to an elliptic curve factors through the Albanese map, forcing trivial $A_3$ action on $C$, a contradiction. This completes Theorem 1.

## The connected lower pencil

The field $\mathbf C(C)$ is algebraically closed in $L$ by Stein factorization. Faithfulness gives

$$
L=K\mathbf C(C),\qquad
K\cap\mathbf C(C)=\mathbf C(C)^G=\mathbf C(B).
\tag{17}
$$

Also $\mathbf C(B)$ is algebraically closed in $K$: an element of $K$ algebraic over it is algebraic over $\mathbf C(C)$, hence lies in $\mathbf C(C)$ and then in its $G$-invariants.

Resolving the rational map of a smooth projective model of $K$ to $B$ gives $f:S\to B$ with connected fibres. Up to birational equivalence, the normal closure is the normalization of $S\times_B C$. On a common smooth open its relative cohomology is therefore pulled back from that of $S$.

Thus the calculation uses the actual connected lower pencil, rather than presuming connected fibres over the original $j$-coordinate. The finite change of rational coordinate has degree bounded by (2).

## Removing divisor support

First use $\mathbb V_{\rm full}=R^2f_*\mathbf Q$. On a smooth equivariant model $Y\to C$, degree-three decomposition has full-support terms

$$
IH^1(C,R^2h_*\mathbf Q),\qquad
IH^0(C,R^3h_*\mathbf Q),\qquad
IH^2(C,R^1h_*\mathbf Q),
\tag{18}
$$

and terms supported at singular values. Only the first can survive modulo geometric coniveau one.

A point-supported term restricts to zero off fibre divisors, so the degree-three support lemma puts its image in $N^1$. Relative hard Lefschetz identifies $R^3$ with $R^1(-1)$. Its global invariant contribution is obtained by cupping degree-one classes with a relative ample divisor. The degree-two base contribution is obtained by cupping invariant degree-one classes with a fibre divisor. These are also in $N^1$. The invariant cycle theorem and the decomposition theorem provide the required lifts of the degree-one invariant classes; a $G$-invariant ample class may be chosen.

Finite pushforward along $C\to B$ identifies the standard multiplicity in the first term of (18) with

$$
IH^1(B,\mathbb V_{\rm full}\otimes\mathbb L).
\tag{19}
$$

Now let $\mathbb N\subset\mathbb V_{\rm full}$ be the geometric-generic Néron–Severi local system. Its monodromy is finite: it preserves the integral intersection pairing and an ample class, and its action on the ample class's orthogonal complement preserves a negative definite lattice.

After finite base change, a basis of these generic divisor classes is represented by divisors on the surface family, after shrinking the smooth open. Their closures are surfaces in the threefold. The maps from the base curves' cohomology, twisted by $(-1)$, realize the contribution of $\mathbb N$ through divisor Gysin maps. Finite trace preserves geometric coniveau. Therefore

$$
IH^1(B,\mathbb N\otimes\mathbb L)
\longrightarrow H^3(Y)
\quad\text{has image in }N^1H^3(Y).
\tag{20}
$$

This uses the Lefschetz $(1,1)$ theorem for surface divisor classes, not a generalized Hodge conjecture. Polarizable variations split, so (19) may be replaced by (3), with $\mathbb V=\mathbb V_{\rm full}/\mathbb N$.

The $G$-trivial part of $\mathcal T^3(Y)$ vanishes by (11). The $H$-fixed dimension of a standard representation is one, so its standard multiplicity surjects onto $\mathcal T^3(X)$. This proves (4).

All removed degree-three pieces have only types $(2,1)$ and $(1,2)$. The standard part of $H^{3,0}(Y)$ has multiplicity one by (10), hence $h^{3,0}(P)=1$ and (5) follows.

Generic fibre divisor classes, including classes created by blowing up that surface, have thus been removed. This does not assert that every residual level-one Hodge substructure is geometrically divisor-supported.

## The conductor calculation

Set $\mathbb W=\mathbb V\otimes\mathbb L$, of rank $2r$, and let $j:B^\circ\hookrightarrow B$. On a curve, $P=H^1(B,j_*\mathbb W)$. The missing-point stalk is its local invariant space, so additivity of Euler characteristic gives

$$
\chi(B,j_*\mathbb W)
=4r-\sum_s\operatorname{codim}\mathbb W^{T_s\otimes M_s},
\tag{21}
$$

where $M_s$ is the local monodromy of $\mathbb L$. Polarization and duality make the degree-zero and degree-two dimensions both $h_0$. Hence

$$
\dim P=
\sum_s\operatorname{codim}\mathbb W^{T_s\otimes M_s}-4r+2h_0.
\tag{22}
$$

The standard local system itself has zero intersection cohomology on $B$: it is the standard multiplicity in $H^*(C)$, which is zero for rational $C$, and is still zero for elliptic $C$ because $H^1(C)$ is sign-isotypic. Equivalently, its local codimensions sum to

$$
1+1+2=4\quad\text{or}\quad1+1+1+1=4.
\tag{23}
$$

Subtract $r$ times (23) from (22). At an unbranched point, $M_s=I_2$ and the invariant dimension is $2k_s(1)$. At order-two inertia, its eigenvalues $1,-1$ give dimension $k_s(1)+k_s(-1)$. At order three, its eigenvalues $\zeta,\zeta^2$ give $k_s(\zeta)+k_s(\zeta^2)$. These are exactly (7), proving (8).

For any constant summand $\mathbb V_0$,

$$
IH^1(B,\mathbb V_0\otimes\mathbb L)=0.
\tag{24}
$$

Its size is therefore irrelevant to this middle standard contribution. This cancellation comes from the actual genus-zero or genus-one $S_3$ curve in Theorem 1.

If $\mathbb V$ is unramified at every branch value, all branch terms vanish. Any global invariant would be fixed by the branch loops acting only through $\mathbb L$; those loops generate $S_3$ and have no common standard fixed vector. Thus $h_0=0$ and (9) follows.

The positive terms measure monodromy loss, not merely a count of critical values. One singular fibre can have large conductor. At the order-three branch, existing $\zeta$-eigenspaces can instead cancel a contribution. Omitting that resonance term would invalidate the formula.

## A curve conductor beyond the irregularity calculation

A complementary calculation identifies a genuine genus term before resolving the canonical base locus. Let $Y_0$ be a smooth projective $S_3$-model and let $\Gamma\subset Y_0^{S_3}$ be a smooth curve. Put

$$
Z=Y_0/C_2,\qquad T=Y_0/A_3,\qquad S_0=Y_0/S_3.
$$

The faithful normal representation along $\Gamma$ is standard. Schur's lemma gives

$$
N_{\Gamma/Y_0}\simeq M\otimes\operatorname{Std}
\tag{25}
$$

for a line bundle $M$ on $\Gamma$. The reflection quotient $Z$ and full quotient $S_0$ are smooth there, whereas $T$ has transverse $A_2$ equation $uv=w^3$.

Its simultaneous minimal resolution has two exceptional $\mathbf P^1$-bundles over $\Gamma$, meeting in a section. The global $A_3$ eigenline labels prevent exchange of these components. Semismall decomposition therefore supplies the contribution

$$
H^{k-2}(\Gamma,\mathbf Q)(-1)^{\oplus2}.
\tag{26}
$$

If these are the only singular strata of $T$, combining this with the exact $S_3$ quotient Hodge identity gives

$$
2IH^k(Z)\oplus H^k(\widetilde T)
\simeq H^k(Y_0)\oplus2IH^k(S_0)
\oplus\bigoplus_\Gamma H^{k-2}(\Gamma)(-1)^{\oplus2}.
\tag{27}
$$

In particular,

$$
\boxed{
2ih^{2,1}(Z)+h^{2,1}(\widetilde T)
=h^{2,1}(Y_0)+2ih^{2,1}(S_0)+2\sum_\Gamma g(\Gamma).}
\tag{28}
$$

With additional singular strata, (26) is the indicated clean stratum's contribution, and (27)–(28) must retain the other decomposition terms. These are actual curve contributions rather than abstract possible representation multiplicities.

The Calabi–Yau condition gives a precise adjunction constraint. In reflection coordinates, the quotient ideal of $\Gamma$ is $(x,y^2)$. Its conormal sequence gives

$$
0\longrightarrow M\longrightarrow N_{\Gamma/Z}
\longrightarrow M^2\longrightarrow0.
\tag{29}
$$

The sequence need not split: nonlinear equivariant changes can mix the invariant linear coordinate with the square of the anti-invariant coordinate. If $Z$ has trivial canonical bundle near $\Gamma$, for example when the neighbourhood is identified with $X$, then

$$
\boxed{K_\Gamma\simeq M^3,\qquad2g(\Gamma)-2=3\deg M.}
\tag{30}
$$

This condition is compatible with arbitrarily large genera $g\equiv1\pmod3$. For any such curve and cube root $M^3=K_\Gamma$, the general local construction

$$
Y_{\rm loc}=\operatorname{Tot}(M\otimes\operatorname{Std}),
\qquad
Z_{\rm loc}=Y_{\rm loc}/C_2
\simeq\operatorname{Tot}(M\oplus M^2)
\tag{31}
$$

has $K_{Z_{\rm loc}}\simeq\mathcal O$ and precisely the transverse resolvent singularity above. Thus local $S_3$ branching and local Calabi–Yau adjunction alone do not bound its genus conductor. These are not projective strict Calabi–Yau counterexamples, and their lower quotients are not asserted rationally connected.

The genus in (28) contributes to $H^3$, while $q(Y)\le2$ controls $H^1$. The existing irregularity argument supplies no bound for this Gysin term. The curve $\Gamma$ is in the unresolved pencil's base locus and is different from the connected pencil base $C$ classified in (2).

## Euler cancellation and its sign

For an arbitrary finite normal $S_3$ cover, let $S_{0,(J)}$ denote the stabilizer stratum of type $J$. Counting fibres of the cubic and quadratic quotients gives

$$
\boxed{
e(Z)-e(T)
=e(S_0)-2e(S_{0,(C_3)})-e(S_{0,(S_3)}).}
\tag{32}
$$

All transposition strata cancel. Equivalently, on a smooth model,

$$
e(Z)-e(T)=e(S_0)-e(Y_0^{(123)}).
\tag{33}
$$

Resolving the transverse $A_2$ curve changes the resolvent Euler characteristic by

$$
2e(\Gamma)=4-4g(\Gamma).
\tag{34}
$$

Thus the Hodge correction $2g(\Gamma)$ is nonnegative, but its Euler counterpart has no fixed nonnegative sign. The Euler identity cannot supply a positive total Milnor or genus budget without additional geometry.

## Remaining datum

The new advance is the finite connected-base classification (2), together with removal of generic fibre divisor classes and constant transcendental cohomology from the standard middle contribution. The remaining quotient is bounded by the explicit conductor (7)–(9). A separate geometric calculation identifies the curve-genus correction in smooth-resolvent comparisons and the exact Calabi–Yau constraint (30).

A bound for $a(X)$, the Picard number, and the conductor in (8) would give the Hodge sum on the cubic class without bounding canonical-cover volume. None of these three bounds is proved here. The finite list of canonical bases does not bound the nonconstant fibre variation or the conductor of its singular fibres. The unrestricted proposition and the residual cubic case remain unresolved by this note.
