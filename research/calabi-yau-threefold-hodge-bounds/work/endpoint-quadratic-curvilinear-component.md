# Endpoint quadratic curvilinear component

Date: 2026-10-23. Status: new local restriction from an unconditional part of Petrakiev's symmetric-position argument, with the generic-section lifting included; pending separate mathematical review. The weak or full higher Castelnuovo conjecture is not assumed.

## Result

Retain the endpoint

$$
Z\subset\mathbf P^{b+3},\qquad b\ge242,\qquad
\operatorname{Hilb}(\mathbf C[Z],t)
=\frac{1+bt+(b+4)t^2+bt^3+t^4}{(1-t)^4},
\qquad \deg Z=3b+6.
\tag{1}
$$

Let $Q=Q(Z)$ be the scheme defined by the quadratic part of $I_Z$. At a general smooth point $z\in Z$,

$$
\boxed{\dim T_zQ\le4.}
\tag{2}
$$

Now assume that $Z$ is an irreducible component of $Q$, as already proved when a general codimension-four quadratic section is nonempty finite of length at most $b+4$. At the generic point $\eta$ of $Z$, the quadratic scheme has an Artinian local ring of the form

$$
\boxed{
\mathcal O_{Q,\eta}\cong\mathbf C(Z)[\varepsilon]/(\varepsilon^m),
\qquad m\ge1,
}
\tag{3}
$$

where the choice of coefficient field in this isomorphism is not canonical. Thus the generic thickening transverse to $Z$ is curvilinear. The case $m=1$, when the quadratic scheme is generically reduced along $Z$, is retained.

For the same finite-small-section branch, let $B$ be the quadratic ring of a general four-linear-parameter Artinian reduction. The [torsion-length theorem](endpoint-quadratic-torsion-length.md) then sharpens to

$$
\boxed{\operatorname{length}H^0_{B_+}(B)\ge m(3b+6).}
\tag{4}
$$

No bound on $m$ is asserted. Quadratic generators do not by themselves bound the nilpotence order after other variables have been eliminated.

## The precise symmetric-position input

Take two general hyperplanes to obtain an integral curve section of $Z$, and a third general hyperplane to obtain the reduced point set

$$
\Gamma_Z\subset\mathbf P^b,
\qquad |\Gamma_Z|=3b+6.
$$

It is in symmetric position as a general hyperplane section of the integral curve. The Cohen–Macaulay coordinate ring and (1) give its Hilbert function

$$
h_{\Gamma_Z}=(1,b+1,2b+5,3b+5,3b+6,\ldots).
\tag{5}
$$

The required primary result is [Petrakiev, *A Step in Castelnuovo theory via Gröbner bases*, §3.3, Corollary 3.9 and Lemma 3.11, author-version pp. 12–13](https://arxiv.org/pdf/math/0604517). In that section the ambient dimension is denoted $n$, and the hypotheses are symmetric position, $h_\Gamma(2)=2n+m_0$, $m_0\le n-2$, and $|\Gamma|\ge2n+2m_0+1$. Here take

$$
n=b,\qquad m_0=5,
\qquad 3b+6\ge2b+11.
\tag{6}
$$

All the hypotheses hold. The cited corollary and lemma construct a subsystem of the quadrics whose common tangent space at a designated point of $\Gamma$ has dimension one. The tangent space of the full quadratic scheme is a subspace of that space. Symmetry transfers its dimension bound to every point. Consequently

$$
\dim T_pQ(\Gamma_Z)\le1
\qquad(p\in\Gamma_Z).
\tag{7}
$$

This is an unconditional upper bound. Petrakiev's subsequent Weak Conjecture 2.10 asks for dimension **equal** to one; it is neither invoked nor inferred. In particular, (7) permits an isolated reduced point with tangent dimension zero and also an isolated curvilinear nonreduced point with tangent dimension one. It does not produce a curve through $\Gamma_Z$.

## Lifting the tangent bound

Let $\Lambda\cong\mathbf P^b$ be the intersection of the three chosen hyperplanes. The regular linear reduction of the Cohen–Macaulay coordinate ring is the saturated coordinate ring of $\Gamma_Z$. Taking the degree-two part commutes with this quotient, so scheme-theoretically

$$
Q(\Gamma_Z)=Q\cap\Lambda.
\tag{8}
$$

Choose the hyperplanes so that their section points lie in the smooth locus of $Z$ and in the dense open set on which the rank of the quadratic Jacobian along $Z$ is constant. Their three differentials are independent on $T_zZ$, because the intersection with $Z$ is transverse. They are therefore also independent on $T_zQ$, which contains $T_zZ$. Equation (8) gives

$$
\dim T_zQ(\Gamma_Z)=\dim T_zQ-3.
\tag{9}
$$

Combining (7) and (9) proves (2). There is no assumption that a fourfold component of $Q$ contains $Z$.

## Generic local algebra and multiplicity

Assume now that $Z$ is an irreducible component of $Q$. Localizing at $\eta$ removes all the other irreducible components, so $\mathcal O_{Q,\eta}$ is Artinian with residue field $\mathbf C(Z)$. The ambient local ring $\mathcal O_{\mathbf P^{b+3},\eta}$ is regular of dimension $b$. If the linear parts of the quadratic equations have rank $r$ in its cotangent space, then

$$
\operatorname{edim}\mathcal O_{Q,\eta}=b-r.
$$

At a general smooth closed point of $Z$, the same conormal rank gives $\dim T_zQ=b+3-r$. Equation (2) consequently implies

$$
\operatorname{edim}\mathcal O_{Q,\eta}\le1.
\tag{10}
$$

An equicharacteristic Artinian local ring has a coefficient field. With embedding dimension at most one, its maximal ideal is principal, and the ring is a truncated polynomial ring over that field. This proves (3); its length is exactly $m$.

Shrink to a dense smooth open subset of $Z$ on which its primary thickening is Cohen–Macaulay and has constant generic multiplicity $m$. One way to obtain this open subset is to use a local projection étale on $Z$, restrict the thickening to a finite map, and apply generic freeness. Three general hyperplanes avoid the complementary closed subset, whose dimension is at most two, and avoid the intersections with the other components of $Q$.

The isolated finite subscheme $\Gamma\subset Q\cap\Lambda$ supported on $\Gamma_Z$ therefore has length

$$
\operatorname{length}\Gamma=m\deg Z=m(3b+6).
\tag{11}
$$

Indeed, proper general linear sections of this Cohen–Macaulay primary component compute its cycle multiplicity; locally the three transverse parameters leave length $m$ at each support point. Equation (7) also shows that each resulting local Artinian ring is $\mathbf C[\varepsilon]/(\varepsilon^m)$. The finite scheme $\Gamma$ is open and closed in the three-hyperplane section of $Q$.

Apply the isolated-finite-component lemma from [the torsion-length note](endpoint-quadratic-torsion-length.md#an-isolated-finite-component-produces-torsion) to a general fourth linear form. It contributes at least $\operatorname{length}\Gamma$ to the irrelevant torsion, proving (4).

## Remaining issue

The local alternatives are now precise: the quadratic equations either cut $Z$ generically reduced, or leave exactly one infinitesimal transverse direction with an unspecified nilpotence order. This local structure can coexist with disjoint curve components in the three-hyperplane quadratic section. Neither their exclusion, a positive-dimensional quadratic component through $\Gamma_Z$, nor the higher Castelnuovo case $m_0=5$ is proved here.

## Unconditional isolation follow-up

The [quadratic component theorem](endpoint-quadratic-component-isolation.md) now proves that $Z$ is a three-dimensional quadratic component without the finite-small-section hypothesis; it also treats every free high-Chern first image. Consequently the [torsion-length bound](endpoint-quadratic-torsion-length.md) applies to every general four-linear endpoint reduction, with lower bound $m(3b+6)$. The generic curvilinear description and the absence of an upper multiplicity bound remain unchanged. A separate [normal-map vanishing](endpoint-negative-cubic-normal-vanishing.md) rules out a trivial global cubic conormal quotient, but does not force multiplicity one.
