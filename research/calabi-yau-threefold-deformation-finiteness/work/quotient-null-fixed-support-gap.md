# Fixed loci and gaps in Green-current support

Date: 2026-10-16. Status: a local vanishing lemma, an actual compact Kähler threefold whose entire fixed locus avoids both Green supports, a recent projective support-gap construction, and a precise surface theorem identifying extra input that forces contact. The threefold countermodel is nonprojective and has infinite fundamental group. It does not realize the residual common pencil or its absolutely continuous maximal-entropy measure.

## The invariant contact question

Accept the [full-pencil conclusion](quotient-null-full-pencil.md#the-common-trace-carrier) and the [volume-entropy conclusion](quotient-null-volume-entropy.md). They give a positive-volume measurable set \(E\), defined modulo smooth-volume null sets, and a common closed support
\[
J=\operatorname{Supp}\nu
 =\operatorname{Supp}T_g^+
 =\operatorname{Supp}T_g^-
\tag{1}
\]
for all loxodromic \(g\) in the countable group \(G\). Here \(\nu=\mathbf1_E\mu/\mu(E)\), and \(T_g^\pm\) are the actual positive Green eigencurrents. The set \(J\) is \(G\)-invariant.

The [group-rigidity note](quotient-null-group-rigidity.md#a-genuine-threefold-fixed-point-consequence) proves that some loxodromic element has a fixed point. The additional statement needed for support contact is
\[
\operatorname{Fix}(g)\cap J\ne\varnothing,
\tag{2}
\]
not merely membership in a chosen representative of \(E\). Indeed, removing the countable union of all nonidentity fixed loci changes \(E\) only by a null set and leaves all accepted current and measure assertions unchanged.

Even (2) would not define a value of the measurable frame at that fixed point or determine its derivative spectrum. Support contact and pointwise regularity are separate missing steps.

## Recurrence makes an eigencurrent vanish

**Lemma.** Let \(f\) be a biholomorphism of a complex manifold, \(U\) an invariant open set, and \(T\) a current satisfying
\[
f^*T=aT,\qquad a>0,\quad a\ne1.
\tag{3}
\]
Suppose that some sequence \(n_j\to+\infty\) satisfies
\[
f^{n_j}|_U\longrightarrow\operatorname{id}_U
\tag{4}
\]
locally in the smooth topology, with the local inverses converging likewise. Then \(T|_U=0\). Positivity and closedness are not needed for this implication.

**Proof.** Pullback by these local diffeomorphisms is continuous on currents, so
\[
(f^{n_j})^*T|_U\longrightarrow T|_U.
\]
By (3), the left side is \(a^{n_j}T|_U\). If \(0<a<1\), its limit is zero. If \(a>1\), convergence of its pairing with every compactly supported test form forces each pairing with \(T|_U\) to vanish. \(\square\)

A holomorphic rotation domain satisfies (4): the closure of the iterates is a compact group, positive powers return to the identity, and holomorphic convergence improves to smooth convergence on compact subsets. Therefore both expanding and contracting Green currents vanish on such a domain.

In the residual setting, (1) has the stronger consequence
\[
U\cap J=\varnothing
\quad\Longrightarrow\quad
\left(\bigcup_{h\in G}h(U)\right)\cap J=\varnothing.
\tag{5}
\]
Thus a rotation domain for a single loxodromic element would produce an open hole for the entire common support. This is compatible with a proper \(J\); the full-pencil theorem has not proved \(J=X\).

## A threefold with no fixed point on either support

[McMullen, *Dynamics on K3 surfaces: Salem numbers and Siegel disks*, Theorems 7.1, 7.4 and 10.1](https://people.math.harvard.edu/~ctm/papers/home/text/papers/k3/k3.pdf#page=23), constructs positive-entropy K3 automorphisms \(\phi:S\to S\) with a unique fixed point \(p\), which is the center of a Siegel bidisk \(D\). The examples in Section 10 use a degree-22 Salem characteristic polynomial of trace \(-1\). The surface is nonprojective.

Let \(C\) be an elliptic curve and set
\[
X=S\times C,\qquad f=\phi\times\operatorname{id}_C.
\tag{6}
\]
This is a smooth compact Kähler threefold with trivial canonical bundle. If \(\eta\) is a nowhere-vanishing two-form on \(S\) and \(dz\) is a holomorphic one-form on \(C\), then
\[
\Omega=\operatorname{pr}_S^*\eta\wedge\operatorname{pr}_C^*dz
\]
trivializes \(K_X\).

Write \(\lambda=d_1(\phi)>1\), and let \(t^\pm\) be the surface Green currents. Define
\[
T^\pm=\operatorname{pr}_S^*t^\pm.
\tag{7}
\]
They have continuous local potentials and satisfy
\[
f^*T^+=\lambda T^+,\qquad f^*T^-=\lambda^{-1}T^-.
\tag{8}
\]
They are also the limits obtained by normalizing the forward or backward pullbacks of a product Kähler form: its elliptic factor is multiplied by \(\lambda^{-n}\) and disappears.

Künneth decomposition, using \(H^1(S)=H^3(S)=0\), gives
\[
d_0(f)=d_3(f)=1,\qquad d_1(f)=d_2(f)=\lambda.
\tag{9}
\]
Explicitly, the nontrivial growth in \(H^{1,1}(X)\) occurs in the surface summand. In \(H^{2,2}(X)\), the same growth occurs in \(H^{1,1}(S)\otimes H^{1,1}(C)\); the remaining \(H^{2,2}(S)\) summand has eigenvalue one.

The elliptic tangent line is a global holomorphic invariant center direction on which \(Df\) is the identity. Its Lyapunov exponent is exactly zero for every invariant probability measure. If \(\mu_\phi=t^+\wedge t^-\) is the normalized surface maximal-entropy measure and \(m_C\) is Haar probability, then
\[
\mu_\phi\otimes m_C
\tag{10}
\]
is an \(f\)-invariant maximal-entropy measure, since the identity factor has zero entropy. This statement does not identify its nonzero exponents with the minimal values \(\pm\frac12\log\lambda\), and does not make it the absolutely continuous measure of the residual branch.

The rotation lemma applied on \(D\times C\) gives
\[
T^+|_{D\times C}=T^-|_{D\times C}=0.
\tag{11}
\]
Since \(p\) is the unique fixed point of \(\phi\),
\[
\boxed{
\operatorname{Fix}(f)=\{p\}\times C
\quad\text{and}\quad
\operatorname{Fix}(f)\cap
\bigl(\operatorname{Supp}T^+\cup\operatorname{Supp}T^-\bigr)
=\varnothing.
}
\tag{12}
\]
In particular, every fixed point of this particular positive-entropy automorphism has an open neighborhood on which both Green currents vanish. The same product carries a smooth invariant Calabi–Yau volume form, so preservation of such a volume does not prevent (12).

This is a counterexample to a general implication from \(K_X=0\), \(d_1=d_2>1\), a zero center direction, and the existence of a fixed point to support contact. Its precise exclusions are:

* \(X\) is nonprojective, because a projective \(X\) would make its submanifold \(S\times\{c\}\) projective.
* \(\pi_1(X)\simeq\mathbb Z^2\), so the example does not meet the finite-fundamental-group assumption.
* The construction concerns one automorphism. It supplies no common three-dimensional linear pencil for a non-elementary group.
* It supplies neither the residual measure class \(\mathbf1_E\mu\) nor the entire minimal Lyapunov spectrum already established there.

## What projectivity does and does not exclude

For a projective K3 surface, the multiplier \(\delta\) on its holomorphic two-form is a root of unity. At a fixed point, the product of the two derivative multipliers is \(\delta\). Consequently a multiplicatively independent fixed-point rotation cannot occur; this is [McMullen's Theorem 7.2 and its subsequent “Resonances” discussion](https://people.math.harvard.edu/~ctm/papers/home/text/papers/k3/k3.pdf#page=23). The argument leaves resonant rotation centers open.

There is also an elementary restriction on pointwise fixed curves. Suppose a positive-entropy projective K3 automorphism fixes a curve pointwise, and a point of that curve belongs to a rotation domain. Its derivative has eigenvalues \(1,\delta\). The compact closure of the local action is holomorphically linearizable: averaging a local coordinate map against the inverse derivative representation gives equivariant coordinates with invertible differential. In these coordinates, a power of the automorphism is the identity because \(\delta\) is a root of unity. Analytic continuation then makes that power globally the identity, a contradiction. This excludes a rotation neighborhood along a pointwise fixed curve; it does not prove that the curve meets a Green support.

Projectivity nevertheless does not force the Green currents to have full support. [Cao, *Dynamics on projective K3 surfaces: Herman rings*, September 2026 preprint, Theorem B and Corollary 1.6](https://arxiv.org/pdf/2609.38013#page=3), constructs a smooth projective K3 automorphism with
\[
\lambda=7+4\sqrt3
\tag{13}
\]
and two invariant biannuli conjugate to Diophantine rotations. Both Green currents vanish there. But Remark 1.4 explicitly states that these domains contain no periodic point. Their products with \(C\) give projective \(K\)-trivial threefolds with (9), a zero center direction, and open gaps in both supports, without giving a fixed point in those gaps. Their fundamental group remains infinite.

The biannuli do not contradict the fixed-point multiplier obstruction. On a biannulus the nonvanishing form \(d\log z_1\wedge d\log z_2\) is invariant under arbitrary coordinate rotations; there is no rotation center at which their product must equal the global two-form multiplier.

For comparison, [Filip–Tosatti, *Gaps in the support of canonical currents on projective K3 surfaces*, Theorems 1–2](https://arxiv.org/pdf/2302.08633#page=2), gives gaps for an uncountable dense collection of canonical boundary classes on projective \((2,2,2)\) K3 surfaces. That conclusion alone does not identify any class as the eigendirection of a specified loxodromic element: a dense uncountable set can miss the countable collection of loxodromic eigenrays. It also does not provide the residual linearity or common-support identity (1).

## A surface theorem that forces common support to be full

There is a precise positive result for the whole group. [Cantat–Dujardin, *Finite orbits for large groups of automorphisms of projective surfaces*, arXiv version 1, Theorem 5.12 in Section 5.5](https://arxiv.org/pdf/2012.01762#page=39), proves the following. If \(S\) is a compact Kähler surface and \(\Gamma\le\operatorname{Aut}(S)\) is non-elementary and contains a parabolic automorphism, then every nonempty open set contains a saddle periodic point of some loxodromic \(g\in\Gamma\) lying in \(\operatorname{Supp}\mu_g\). In particular,
\[
\overline{\bigcup_{g\in\Gamma_{\rm lox}}
\operatorname{Supp}\mu_g}=S.
\tag{14}
\]
The same section recalls that a saddle periodic point outside all periodic curves of a fixed surface automorphism lies in its maximal-entropy support.

**Corollary.** Under these surface hypotheses, suppose a closed set \(J_S\) contains the supports of all the Green currents of every loxodromic element. Then \(J_S=S\). In particular, a common support for those Green currents must be the whole surface.

**Proof.** On a surface, \(\mu_g=t_g^+\wedge t_g^-\), and its support is contained in the intersection of the two Green supports. Thus the union in (14) is contained in \(J_S\). Closedness gives the conclusion. \(\square\)

This corollary explains exactly why a countermodel for one element does not answer the common-pencil problem. Under the stated surface and parabolic hypotheses, common support rules out a rotation hole for even one loxodromic element.

The residual threefold is not a surface, the measurable transverse quotient is not an established complex surface, and the present non-elementary group has not thereby acquired a parabolic element. Therefore (14) cannot be applied to it directly. A genuine surface realization retaining these hypotheses would close the support-density step; the available fixed-point theorem alone does not.
