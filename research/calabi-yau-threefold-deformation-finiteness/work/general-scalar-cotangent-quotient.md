# Scalar quotient detected by the normalized symmetric cube

Date: 2026-10-27. Status: a local criterion for a Gorenstein klt threefold germ to be smooth or the scalar quotient \(\frac13(1,1,1)\). The proof extends a projective frame reduction across the singular locus and then uses a cyclic cover. The new deduction awaits independent mathematical review. No propagation through a birational history is assumed or proved here.

## Result

Let \((U,p)\) be a normal complex threefold germ with klt singularities and Cartier canonical divisor. After shrinking analytically, trivialize \(K_U\). Put
\[
\mathcal E=\Omega_U^{[1]},
\qquad
\mathcal W=
\left(\operatorname{Sym}^3\mathcal E
\otimes\mathcal O_U(-K_U)\right)^{**}.
\tag{SQ1}
\]
Then
\[
\boxed{
\mathcal W\text{ is locally free at }p
\iff
(U,p)\text{ is smooth or analytically }
\left(\mathbb C^3/\mu_3,0\right),
}
\tag{SQ2}
\]
where \(\mu_3\) acts by the same scalar on all three coordinates. Thus if \(\mathcal W\) is locally free everywhere on a Gorenstein klt threefold, all its singularities are isolated scalar \(\frac13(1,1,1)\) points.

The Cartier condition can be replaced by the stronger hypothesis \(K_U\simeq\mathcal O_U\) used in the proposed application. Numerical triviality of the canonical divisor alone does not give the order-three conclusion.

## Extending the projective frame reduction

Consider the representation
\[
\rho:\operatorname{GL}_3\longrightarrow\operatorname{GL}_{10},
\qquad
\rho(g)=\operatorname{Sym}^3(g)\otimes\det(g)^{-1}.
\tag{SQ3}
\]
Its kernel is exactly the scalar subgroup \(\mathbb C^*\). Scalars clearly lie in the kernel. Conversely, if \(\rho(g)=1\), the induced projective transformation fixes every cubic Veronese point \([v^3]\); therefore \(g\) fixes every line in \(\mathbb C^3\) and is scalar. Its image
\[
H=\rho(\operatorname{GL}_3)\simeq\operatorname{PGL}_3
\]
is a closed reductive subgroup of \(\operatorname{GL}_{10}\).

Assume \(\mathcal W\) is locally free. Shrink \(U\) and trivialize it. On \(U^\circ=U_{\mathrm{reg}}\), the frame bundle of \(\mathcal E\), modulo its scalar center, is the natural \(H\)-reduction of the frame bundle of \(\mathcal W\). In the chosen trivialization this reduction is a holomorphic section
\[
s:U^\circ\longrightarrow\operatorname{GL}_{10}/H.
\tag{SQ4}
\]
The quotient is affine because \(H\) is reductive; this is the direction of Matsushima's criterion proved in [Arzhantsev, *Invariant ideals and Matsushima's criterion*, Proposition 2.2](https://arxiv.org/pdf/math/0506430#page=2).

Embed the affine quotient as a closed subvariety of an affine space. Normality extends each coordinate of \(s\) across \(U\setminus U^\circ\), whose codimension is at least two. The defining equations continue to hold by density, so \(s\) extends to a holomorphic map on \(U\). This extension remains in the homogeneous space itself: its affineness supplies a closed embedding, rather than merely an affine closure with a boundary.

The quotient map \(\operatorname{GL}_{10}\to\operatorname{GL}_{10}/H\) is a holomorphic submersion and admits a local holomorphic section near \(s(p)\). Shrinking \(U\) once more, its pullback trivializes the extended principal \(H\)-bundle. Therefore the projective frame bundle of \(\mathcal E|_{U^\circ}\) is trivial. The central extension
\[
1\longrightarrow\mathbb C^*
\longrightarrow\operatorname{GL}_3
\longrightarrow\operatorname{PGL}_3
\longrightarrow1
\]
then gives a line bundle \(L^\circ\) on \(U^\circ\) with
\[
\mathcal E|_{U^\circ}\simeq(L^\circ)^{\oplus3}.
\tag{SQ5}
\]
Equivalently, after choosing the trivial projective frame, the transition matrices of \(\mathcal E\) are scalar.

There is no coherence assumption hidden in extending \(L^\circ\). The three summand projectors in (SQ5), and the maps identifying the summands, extend through the reflexive sheaf \(\mathcal E nd(\mathcal E)\). Their idempotent and inverse identities extend by density. The image of one projector is consequently a coherent rank-one reflexive direct summand \(L\) of \(\mathcal E\), and
\[
\boxed{\Omega_U^{[1]}\simeq L^{\oplus3}.}
\tag{SQ6}
\]
Taking determinants gives
\[
L^{[3]}\simeq\omega_U\simeq\mathcal O_U.
\tag{SQ7}
\]

## The cyclic cover and scalar action

Let \(d\) be the order of \(L\) in the local divisor class group. By (SQ7), \(d\mid3\). The chosen trivialization of \(L^{[d]}\) defines the normalized cyclic cover
\[
q:\widetilde U\longrightarrow U
\tag{SQ8}
\]
of degree \(d\), étale in codimension one, on which \(q^{[*]}L\) is trivial. Concretely, if \(L=\mathcal O_U(D)\) and \(dD=\operatorname{div}(f)\), take the normalization in the extension obtained by adjoining \(z\) with \(z^d=f\). The valuations of \(f\) along prime divisors are multiples of \(d\), so this cover has no divisorial ramification, and \(q^*D=\operatorname{div}(z)\) makes the reflexive pullback of \(L\) trivial.

The cover is again klt. Reflexive differential pullback across a finite quasi-étale map and (SQ6) give
\[
\Omega_{\widetilde U}^{[1]}
\simeq q^{[*]}\Omega_U^{[1]}
\simeq\mathcal O_{\widetilde U}^{\oplus3}.
\tag{SQ9}
\]
These equalities can be checked on the preimage of \(U^\circ\), where the map is étale, and extended reflexively. The klt Lipman–Zariski theorem makes \(\widetilde U\) smooth; see [Greb–Kebekus–Kovács–Peternell, *Differential forms on log canonical spaces*, Theorem 6.1](https://www.numdam.org/item/10.1007/s10240-011-0036-0.pdf#page=17). The cyclic-cover step is also the argument in [Greb–Kebekus–Peternell, *Projectively flat klt varieties*, proof of Proposition 4.1](https://arxiv.org/pdf/2010.06878#page=11).

Choose a point \(\widetilde p\) over \(p\) and its deck stabilizer \(G\subseteq\mu_d\). The decomposition (SQ6) is defined downstairs, so its reflexive pullback is equivariant. At \(\widetilde p\), all three cotangent summands are the same one-dimensional representation, namely the fiber of \(q^{[*]}L\). Hence \(G\) acts by scalars on the cotangent space, and likewise on the tangent space. Finite actions on smooth complex germs are analytically linearizable. The tangent representation is faithful, since a finite-order germ with identity derivative is the identity after linearization. Therefore
\[
(U,p)\simeq(\mathbb C^3/G,0),
\qquad G\subseteq\mu_3\text{ scalar}.
\tag{SQ10}
\]
The possibilities are the trivial group and \(\mu_3\), proving the forward implication in (SQ2). The two faithful scalar characters of \(\mu_3\) give the same quotient after changing its generator.

Conversely, a scalar action is killed by \(\rho\). On the scalar quotient the normalized symmetric cube on the smooth locus is therefore a trivial rank-ten bundle. Reflexive extension makes \(\mathcal W\simeq\mathcal O_U^{\oplus10}\). Smooth germs also satisfy local freeness. This proves the converse.

## Scope of the local criterion

The proof establishes the proposed reduction-extension step without requiring a connection, a global projective-flatness theorem, or triviality of the principal \(\operatorname{PGL}_3\)-bundle before passing to an analytic neighborhood. The indispensable hypotheses are normality for extension, local freeness of \(\mathcal W\), klt singularities for the smoothness of the cyclic cover, and the Cartier canonical divisor for the bound \(d\mid3\).

To use the lemma at the endpoint of a birational history, one must separately establish that the descended rank-ten bundle agrees on the regular locus with the normalized symmetric cube in (SQ1). That identification and the propagation of its local freeness are not consequences asserted by this local lemma.
