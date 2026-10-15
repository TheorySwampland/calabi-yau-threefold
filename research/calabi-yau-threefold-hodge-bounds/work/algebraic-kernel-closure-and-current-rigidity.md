# Algebraic kernel closure and current rigidity

Status: new batch31 exploration; complete arguments below are pending independent review. The strict Calabi–Yau endpoint remains open.

The batch30 finite-current lemma forces every interior class of the endpoint Lorentz cone to be nonrigid when its negative rank is at least four. This note identifies a setting where nonrigidity produces covering null curves, and a nearby setting where it does not. The distinction is whether the classes belong to the real Néron–Severi space.

**Proposition.** Let \(A\) be a projective abelian threefold and let \(\alpha\in N^1(A)_{\mathbb R}\) be nef of numerical dimension two. Assume \(\alpha^2\cdot S>0\) for every prime divisor \(S\). If \(\alpha\) contains more than one closed positive \((1,1)\)-current, there is an elliptic subtorus \(E\subset A\) and a Kähler class \(\beta\) on \(A/E\) such that

\[
\alpha=\pi^*\beta,\qquad \pi:A\longrightarrow A/E.
\]

In particular, the \(\alpha\)-null curves cover \(A\). If \(\alpha\) is rational, its numerical class has a semiample representative. A particular line bundle in that numerical class can still have a nontorsion \(\operatorname{Pic}^0\) twist; semiampleness of every representative is not asserted.

There is also a projective abelian-threefold model with a four-dimensional Lorentz space of **transcendental** real \((1,1)\)-classes. Every interior class is nonrigid and all positive currents in the cone have zero Lelong numbers, but there are no null curves or null prime divisors. This model has negative rank three, nontrivial fundamental group, and a Lorentz space disjoint from \(N^1(A)_{\mathbb R}\). It is not an endpoint counterexample.

## Current invariance

Let \(A=V/\Lambda\) be a compact complex torus of dimension \(n\), and let \(\theta\) be a nonzero constant semipositive real \((1,1)\)-form of rank \(q<n\). Write

\[
\alpha=[\theta],\qquad K=\ker\theta,\qquad
H=\overline{\operatorname{image}(K\longrightarrow A)}.
\]

The closure \(H\) is a connected real subtorus and need not yet be complex.

**Lemma.** Every closed positive current \(T\in\alpha\) is invariant under translation by \(H\), and

\[
\alpha\text{ is rigid}\quad\Longleftrightarrow\quad H=A.
\]

Fix a constant Kähler form \(\omega\). The positive measure

\[
\theta^q\wedge\omega^{n-q-1}\wedge T
\]

has total mass \(\alpha^{q+1}[\omega]^{n-q-1}=0\), so it vanishes. In coordinates diagonalizing \(\theta\), this tests a positive weighted sum of the diagonal coefficients of \(T\) in the kernel directions. Those coefficients vanish. Positivity of a matrix of measures forces the corresponding rows and columns to vanish as well. Thus \(\iota_vT=0\) for every constant real vector \(v\in K\). Since \(dT=0\), Cartan's formula gives \(\mathcal L_vT=0\). Translation invariance extends from \(K\) to its closure \(H\).

If \(H=A\), then \(T\) has constant coefficients and hence equals the unique constant representative \(\theta\) of its class.

If \(H\ne A\), pull back a nonconstant smooth real function \(u\) from the real torus \(A/H\). The form \(dd^cu\) annihilates \(K\): both \(u\) and \(d^cu\) are invariant in the \(K\) directions, and \(d^cu(v)=0\) for \(v\in K\), because \(K\) is complex. On \(V/K\), the form \(\theta\) is positive definite and \(dd^cu\) is uniformly bounded. Therefore

\[
\theta+\varepsilon dd^cu\geq0
\]

for all sufficiently small real \(\varepsilon\). These are distinct representatives, since a global pluriharmonic function on a compact complex manifold is constant.

Only smooth forms are wedged with \(T\); no product of two singular currents is used. The dense-leaf rigidity implication is also Proposition 1.2 of Sibony–Soldatenkov–Verbitsky, [*Rigid currents on compact hyperkähler manifolds*](https://arxiv.org/abs/2303.11362). The equivalence is explicitly recorded in the elementary torus section of Fu–Ouyang, [*Rigid and Nonrigid Isotropic Nef Classes on K3 Surfaces*, Proposition 3.2](https://arxiv.org/html/2609.33632v1#S3). No K3 collapse theorem from the latter preprint is used.

## Algebraic closure

**Lemma.** If \(A\) is projective and \(\alpha\in N^1(A)_{\mathbb R}\), then \(H\) is a complex subtorus.

The class itself need not be rational; membership in the real span of rational divisor classes suffices.

Put \(V_{\mathbb Q}=\Lambda\otimes\mathbb Q\), and choose a polarization with constant alternating form \(\omega_0\). The real-linear map \(F\) defined by

\[
\theta(v,w)=\omega_0(Fv,w)
\]

belongs to \(\mathcal E\otimes_{\mathbb Q}\mathbb R\), where \(\mathcal E=\operatorname{End}(A)\otimes\mathbb Q\). For a rational divisor class this follows because \(F\) is rational and commutes with the complex structure \(J\); extend by real linearity. This is the usual polarization identification with Rosati-symmetric endomorphisms; see Milne, [*Abelian Varieties*, Proposition 17.2](https://www.jmilne.org/math/xnotes/AVs.pdf). Nondegeneracy of \(\omega_0\) gives \(K=\ker F\).

Consider the rational commutant

\[
\mathcal B
=\{b\in\operatorname{End}_{\mathbb Q}(V_{\mathbb Q}):
be=eb\text{ for every }e\in\mathcal E\}.
\]

Every \(b\in\mathcal B\) commutes with \(F\), hence preserves \(K\). Let \(U\) be the smallest rational real subspace of \(V\) containing \(K\), equivalently the tangent space of \(H\). The space \(U\) is \(\mathcal B\)-stable: \(b^{-1}(U)\) is rational and contains \(K\), so by minimality it contains \(U\), proving \(b(U)\subseteq U\).

All elements of \(\mathcal E\) commute with \(J\). Commutant equations have rational coefficients, so their solution space commutes with extension of scalars. Consequently

\[
J\in\mathcal B\otimes_{\mathbb Q}\mathbb R.
\]

Thus \(U\) is \(J\)-stable, and \(H=U/(U\cap\Lambda)\) is a complex subtorus.

This rational-commutant step supplies arithmetic information absent from the purely analytic maximum-principle argument.

## Threefold consequence

Averaging smooth almost-positive representatives of a nef torus class shows that its constant representative is semipositive. Numerical dimension two means rank two, so its kernel is a complex line.

Under the proposition's hypotheses, nonrigidity gives \(H\ne A\), and algebraic closure makes \(H\) complex. If \(\dim_{\mathbb C}H=2\), then \(H\) is a smooth prime divisor. Its tangent contains \(K\), so \(\theta|_H\) has rank at most one and

\[
\alpha^2\cdot H=\int_H\theta^2=0,
\]

a contradiction. Hence \(H\) is an elliptic subtorus \(E\), and its tangent is exactly \(K\). The form \(\theta\) descends to a positive definite form on \(A/E\). This proves the proposition.

More generally, the argument gives a trichotomy for nef real divisor classes of numerical dimension two on an abelian threefold:

1. The kernel is dense in the whole threefold, and the class is rigid.
2. The kernel is dense in an abelian surface, whose translates are null prime divisors.
3. The kernel is an elliptic subtorus, and the class pulls back from a Kähler class on the quotient surface.

## Transcendental countermodel

Choose a projective abelian threefold \(A=V/\Lambda\) with Picard number one, as occurs at a very general principally polarized point. It is simple: otherwise a quotient polarization would give a nef nonample divisor class independent of the ample generator.

Choose a primitive nonzero integral real covector \(k\in\Lambda^*\), giving a circle-valued homomorphism \(s:A\to\mathbb R/\mathbb Z\). Put

\[
P=\ker k\cap\ker(k\circ J),
\]

a complex two-plane. Choose a complex line \(K\subset P\) whose integral annihilator is exactly \(\mathbb Zk\).

Such a line exists. An integral covector vanishing on all of \(P\) belongs to \(\operatorname{span}_{\mathbb R}(k,k\circ J)\). If this plane had a second rational direction, it would be a rational \(J^*\)-stable real two-plane, producing an elliptic quotient of \(A\), contrary to simplicity. Each integral covector not proportional to \(k\) therefore excludes at most one line in \(\mathbb P(P)\). Avoid the countably many excluded lines.

The character description of closed subgroups of a real torus now gives

\[
\overline{\operatorname{image}K}=\ker s,
\]

a connected real five-dimensional subtorus.

Let \(W\) be the space of constant real \((1,1)\)-forms annihilating \(K\). A basis of \(V/K\) identifies

\[
W\simeq\operatorname{Herm}_2(\mathbb C),
\qquad \dim_{\mathbb R}W=4.
\]

The nef cone in \(W\) is exactly the positive-semidefinite cone, since averaging detects constant representatives. This is the future Lorentz cone for the determinant form, of signature \((1,3)\). Taking \(D\) to be the identity and \(Q\) the polarization of the determinant gives identities of differential forms

\[
A\wedge B=Q(A,B)D^2,\qquad Q(D,D)=1,
\qquad A\wedge B\wedge C=0.
\]

Interior classes have numerical dimension two and two positive eigenvalues everywhere; boundary classes have numerical dimension one.

Every interior class is nonrigid. For a nonconstant smooth periodic function \(f\), set \(u=f(s)\). The form \(dd^cu\) annihilates \(K\). For each positive definite \(B\in W\), the forms \(B+\varepsilon dd^cu\) are semipositive and distinct for sufficiently small nonzero \(\varepsilon\).

Nevertheless, an interior class \(B\) has no null curve. A curve of zero \(B\)-degree would be tangent to \(K\). A local leaf inside that curve analytically continues to the entire leaf, and closedness would then force the curve to contain its real five-dimensional closure. This is impossible.

There is no \(B^2\)-null prime divisor either. Picard number one makes every prime divisor \(S\) a positive multiple of an ample class \(h\), so

\[
B^2\cdot S=c_S B^2h>0.
\]

In fact \(W\) contains no nonzero effective real divisor class: all such classes are positive multiples of \(h\), whose constant forms have rank three, whereas forms in \(W\) have rank at most two.

Every positive current in every nonzero nef class of \(W\) has zero Lelong numbers. The current-invariance lemma makes each such current invariant under the real five-torus \(\ker s\); a boundary class has an even larger kernel. Its trace measure is locally a product of five-dimensional Haar measure with a finite measure in the remaining real direction. Its mass in a radius-\(\rho\) ball is \(O(\rho^5)\). The Lelong normalization divides by \(\rho^4\), giving zero.

Finally \(K_A\) is trivial and \(c_2(A)=0\). Thus this model simultaneously has trivial canonical bundle, vanishing second Chern class, zero Lelong numbers, a Lorentz cup-product identity, no effective classes in \(W\), no null prime divisors, and nonrigidity of every interior class, yet no null curves.

Its precise limitations are

\[
W\cap N^1(A)_{\mathbb R}=\{0\},\qquad
\pi_1(A)\ne0,\qquad r=3.
\]

There is no line bundle in this cone to which algebraic 1-ampleness applies. Two positive eigenvalues give only the corresponding analytic positivity pattern. The constant-form lift is compatible, exactly as permitted by the batch30 bound \(r\leq3\).

## Endpoint implication

The abelian proposition proves a nonrigidity-to-fibration mechanism without singular-current multiplication. Its crucial input is the rational endomorphism algebra supplied by a real divisor class, which makes kernel closure complex algebraic.

For the strict Calabi–Yau endpoint there is no established substitute here for that algebra or for the global parallel kernel. The equality \(c_2(X)\cdot D=0\) does not by itself provide either object. The null foliation of a smooth semipositive form is not automatically a holomorphic subbundle, and the endpoint does not yet supply even one smooth semipositive representative. Thus endpoint rigidity and covering null curves remain unproved.

The useful target suggested by this calculation is a rational structure on null or transverse geometry strong enough to force algebraic leaf closure. Positivity, zero Lelong numbers, convexity of the current cone, and the maximum principle alone do not contain the arithmetic input exhibited by the abelian argument.
