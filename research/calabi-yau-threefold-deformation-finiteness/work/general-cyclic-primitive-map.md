# Cyclic primitive map of degree three

Date: 2026-10-23. Status: a new derived boundedness result for the cyclic degree-three branch, with an explicit bound when the deck action has no fixed divisor. The calculation applies to nonfree complete systems. Independent review remains pending; the unrestricted deformation-finiteness proposition remains unresolved.

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(\rho(X)=1\), and let \(H\) be a numerically primitive ample line bundle. Suppose its complete rational map has three-dimensional image and degree three, and that its function-field extension is Galois. Put

\[
d=H^3,\qquad c=c_2(X)H,\qquad s=h^0(X,H),\qquad d=6s-c/2.
\tag{1}
\]

On a resolution of the base ideal write \(P=p^*H=M+F\), where \(M\) is free and \(F\ge0\) is exceptional. If \(a\) is the image degree, set

\[
3a=M^3=d-\ell,\qquad u=PFM.
\tag{2}
\]

The established [image-degree theorem](general-low-degree-pencil.md#main-conclusion) and [base-curve identity](general-rational-base-volume.md#exact-base-curve-contribution) give

\[
c+2\ell\le168,\qquad
u=\sum_{C\subset\operatorname{Bs}|H|}e_C\,H C,
\qquad 0\le u\le\ell-1
\tag{3}
\]

when the system is nonfree. For a free system \(u=\ell=0\). Here \(e_C\ge1\) is the generic two-dimensional Hilbert–Samuel multiplicity of the base ideal.

## Boundedness theorem

**Theorem.** The original smooth sources of complete cyclic degree-three primitive maps form an algebraically bounded collection. If the deck transformation has no fixed divisor, then

\[
H^3\le198.
\tag{4}
\]

More precisely, a symplectic deck transformation gives \(s\le10\) and \(d\le60\). A nonsymplectic deck transformation gives

\[
3s\le6+2u.
\tag{5}
\]

The latter case must have a base curve. In particular, a free system or a system with only isolated base points cannot realize the nonsymplectic case.

The deck group is \(C_3\). Its birational action on \(X\) is regular by the rank-one minimal-model argument: the action is an isomorphism in codimension one, transforms an ample divisor to an ample divisor, and the common section ring identifies the projective models. Thus there is a finite quotient \(X\to X/C_3\). If the action has a fixed divisor, its ramification divisor is nonzero and hence ample. The [finite-cover theorem](general-primitive-map.md#finite-cover-theorem) already bounds these sources. The rest of the proof concerns actions without fixed divisors.

Every member of \(|H|\) is deck-invariant. Choose the linearization for which the action on \(H^0(X,H)\) is the identity. A fixed component on which the fiber character of \(H\) is nontrivial is therefore contained in the base locus. This assertion includes both curves and isolated points and does not presume descent of \(H\) to a Cartier divisor on the quotient.

## Symplectic action

Suppose the deck generator fixes the holomorphic three-form. Take an equivariant resolution and a general invariant smooth member \(D'\in|M|\). The [ambient canonical-section calculation](general-conductor-volume-selection.md#regularity-of-the-resolved-section) gives

\[
q(D')=0,\qquad p_g(D')=s-1,\qquad
H^0(K_{D'})\simeq H^0(H)/\mathbb C
\tag{6}
\]

equivariantly, after multiplication by the invariant three-form. The quotient of \(D'\) by the deck action is birational to a general image hyperplane surface. On a smooth resolution \(T\) of that quotient, invariant two-forms give \(p_g(T)=s-1\).

Beauville's canonical-image theorem and its image-degree inequality, in exactly the moving-system form already used in the [degree-two argument](general-primitive-section-pencil.md#canonical-image-and-bounded-defect), give

\[
a\ge3p_g(T)-7=3s-10.
\tag{7}
\]

As \(3a\le d\le6s\), this yields \(s\le10\) and \(d\le60\). Fixed curves and isolated symplectic quotient points are allowed.

## Nonsymplectic trace identity

The following calculation is more general than the rank-one theorem. Let \(X\) be any smooth strict projective Calabi–Yau threefold with an order-three automorphism \(g\) having no fixed divisor. Let \(H\) be ample, \(g\)-linearized, and suppose \(g\) is the identity on \(H^0(X,H)\). Choose a primitive cube root \(\zeta\) so that

\[
g^*\Omega_X=\zeta\Omega_X.
\tag{8}
\]

The fixed locus is smooth. On a fixed curve the two normal tangent eigenvalues are \((\zeta^2,\zeta^2)\), and at an isolated fixed point they are \((\zeta,\zeta,\zeta^2)\). These are the only possibilities without a fixed divisor whose product is \(\zeta\).

Group fixed curves and isolated fixed points according to the character \(\zeta^j\), \(j=0,1,2\), of the pullback linearization on \(H\). Define

\[
h_j=\sum_{C\text{ of character }\zeta^j}H C,
\qquad
k_j=\sum_{C\text{ of character }\zeta^j}(g(C)-1)+N_j,
\tag{9}
\]

where \(N_j\) is the number of isolated fixed points of the same character. All curves here are disjoint smooth projective curves. No boundedness of their genera or of the isolated fixed-point count is assumed.

We use the holomorphic Lefschetz theorem, [Atiyah–Singer, *The index of elliptic operators III*, Theorem (4.6), printed p. 566](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf#page=22), with the pullback convention: the denominator at an isolated point is \(\det(1-dg)\), and the action on \(H^3(\mathcal O_X)\) is \(\zeta^{-1}\). For a fixed curve with normal eigenvalue \(\lambda=\zeta^2\), the contribution of \(mH\) is

\[
\zeta^{jm}\left[
\frac{mHC}{(1-\lambda)^2}
+\frac{(1-g(C))(1+\lambda)}{(1-\lambda)^3}
\right].
\tag{10}
\]

Indeed, expand \(e^{mH|_C}\operatorname{td}(C)/\prod_{i=1}^2(1-\lambda e^{-x_i})\) to degree one and use \(\deg N_{C/X}=2g(C)-2\). Thus (10) is a direct specialization of the fixed-component formula, including the genus term that vanishes for symplectic involutions but not here.

Set

\[
A=\frac1{(1-\zeta^2)^2}=-\frac\zeta3,
\qquad
B=\frac1{(1-\zeta)^2(1-\zeta^2)}
=\frac{2+\zeta}{9}.
\tag{11}
\]

The genus coefficient in (10) equals \((g(C)-1)B\), while an isolated point contributes \(\zeta^{jm}B\). Consequently the equivariant Euler characteristic is

\[
F_g(m)=mA\sum_{j=0}^2\zeta^{jm}h_j
+B\sum_{j=0}^2\zeta^{jm}k_j.
\tag{12}
\]

At \(m=0\), strictness and (8) give \(F_g(0)=1-\zeta^2=9B\). Therefore

\[
k_0+k_1+k_2=9.
\tag{13}
\]

At \(m=1\), Kodaira vanishing and the scalar section action give \(F_g(1)=s\). Substitute (13) into (12), use \(\zeta=-1-\zeta^2\), and compare the rational coefficients of \(1,\zeta^2\). The exact identities are

\[
\boxed{h_0-h_1+k_2=3,\qquad
3s=6+h_1-h_2-k_1-k_2.}
\tag{14}
\]

Let \(n_j\) be the number of fixed curves of character \(\zeta^j\). Since every curve has nonnegative genus and every isolated-point count is nonnegative,

\[
k_1+k_2\ge-(n_1+n_2),
\qquad n_j\le h_j.
\tag{15}
\]

The second inequality uses ampleness and integrality of \(H\). Equations (14) and (15) now give the useful estimate

\[
\boxed{3s\le6+2h_1.}
\tag{16}
\]

Only the fixed curves with one nontrivial character occur on the right. They are base curves, so \(h_1\le u\) in the primitive-map setting. This proves (5). Isolated base points, and arbitrarily complicated base behavior at special points of a curve, cannot increase the right side.

There is also a fixed-locus degree estimate. From \(k_2\ge-h_2\) and the first identity in (14),

\[
\sum_{C\subset\operatorname{Fix}(g)}HC
=h_0+h_1+h_2
\le3+2(h_1+h_2)
\le3+2u.
\tag{17}
\]

Together with (13), this bounds the number of isolated fixed points and the sum of the fixed-curve genera whenever \(u\) is bounded. These are consequences of the trace identity, rather than additional assumptions in the volume estimate.

## Primitive volume and remaining monodromy

In the nonsymplectic degree-three case, (16) forces \(u>0\) because \(s\ge4\). Hence the nonfree bound in (3) applies. It gives

\[
3s\le6+2(\ell-1)\le172-c.
\tag{18}
\]

The mixed-intersection identities on the resolved primitive surface give a sharper bound. In the notation of the [ambient fixed-part calculation](general-conductor-volume-selection.md#the-ambient-fixed-part), Hodge index says

\[
d(d-\ell)\le(d-u)^2,
\qquad \ell\ge2u-u^2/d,
\qquad 0\le u<d.
\tag{19}
\]

Since \(c/2=6s-d\), equations (3) and (19) imply

\[
84\ge c/2+\ell
\ge6s-d+2u-u^2/d
\ge2u-u^2/(6s).
\tag{20}
\]

For fixed \(s,u\), the middle expression decreases as \(d\) increases on \(d\ge u\), so its minimum on the permitted interval is at \(d=6s\). The last expression increases with \(u<6s\). Using \(u\ge(3s-6)/2\) from (5) therefore yields

\[
84\ge\frac{21s}{8}-\frac92-\frac3{2s}.
\tag{21}
\]

The right side is strictly increasing for \(s>0\), and at \(s=34\) it equals \(5760/68>84\). Hence \(s\le33\) and \(d\le198\). The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) bounds the sources. Combining the symplectic, nonsymplectic and divisorially ramified cases proves the theorem.

The cyclic calculation leaves the non-Galois extension with normal-closure group \(S_3\). The complementary [finite-realization theorem](general-image-extension-selection.md) now bounds that branch as well: the bounded exceptional image and primitivity give an actual finite quotient above the section threshold, while the range below the threshold already has bounded cube. Thus complete primitive maps of degree three are all bounded. The degree-one and degree-two primitive branches, higher Picard rank, and finiteness of all smooth models in a birational class remain outside these conclusions.
