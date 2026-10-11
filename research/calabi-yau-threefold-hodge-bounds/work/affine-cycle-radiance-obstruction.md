# Affine cycle and radiance obstruction

Research date: 2026-10-12. This note gives a geometric obstruction to realizing a knot representation as the holonomy of an integral-affine three-manifold with a closed standard discriminant edge. It uses the translational part of affine holonomy, which is absent from a linear local system. In particular, the square-knot systems of [transvection-knot-obstruction.md](transvection-knot-obstruction.md) cannot arise from this standard affine model, even before imposing a coherent polarization or a projective smoothing.

The statements below are deductions from the standard focus–focus edge model. They do not assert that every positive graph in a projective semistable degeneration is the discriminant of such a model. That identification remains an explicit hypothesis.

## Convention and local model

Let \(B\) be a topological three-manifold, let \(\Delta\subset B\) be a locally flat embedded link, and put \(M=B\setminus\Delta\). We assume an integral-affine structure on \(M\) such that every point of \(\Delta\) has the standard local model

\[
(B_{\mathrm{ff}},0)\times(-\epsilon,\epsilon),
\qquad
\Delta=\{0\}\times(-\epsilon,\epsilon),
\tag{1}
\]

where \(B_{\mathrm{ff}}\) is the two-dimensional focus–focus affine disk. This is the generic edge model described in [Matessi, *On real Calabi–Yau threefolds twisted by a section*, Section 2.3](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12845). There are no positive or negative trivalent vertices in this note.

We use **tangent** affine holonomy

\[
\operatorname{Hol}(g)(x)=\rho(g)x+b(g),
\qquad
\rho:G=\pi_1(M)\longrightarrow\operatorname{GL}(V),
\quad V\simeq\mathbb R^3.
\tag{2}
\]

The integral structure means that the linear parts preserve a lattice. The translation \(b\) is a crossed homomorphism:

\[
b(gh)=b(g)+\rho(g)b(h).
\tag{3}
\]

Changing the developing-map origin changes \(b\) by a coboundary. Thus \([b]\in H^1(G,V_\rho)\) is the radiance class. These facts are recalled in [Goldman–Hirsch, *The radiance obstruction and parallel forms on affine manifolds*, Section 1.1](https://math.umd.edu/~wmg/Radiance.pdf).

The local system \(L\) in [toric-log-hodge-localization.md](toric-log-hodge-localization.md) is a cotangent or character system. If an affine identification exists, the tangent representation in (2) is its contragredient. The split rank-two symplectic systems used below are self-dual, so this distinction does not change the application; it is nevertheless essential to state the convention.

Around a meridian \(\mu\) of a component of \(\Delta\), coordinates in (1) give

\[
T=\rho(\mu)=
\begin{pmatrix}
1&1&0\\0&1&0\\0&0&1
\end{pmatrix},
\qquad N=T-I.
\tag{4}
\]

The tangent direction to the discriminant is \(e_3\), while \(\operatorname{im}N=\mathbb R e_1\). In invariant terms, the edge tangent maps isomorphically to the one-dimensional quotient

\[
Q_\mu=\ker N/\operatorname{im}N.
\tag{5}
\]

The affine meridian fixes the developed discriminant pointwise. Its translational part therefore belongs to \(\operatorname{im}N\), and can be made zero by moving the origin. This is a condition on affine holonomy, not just on the conjugacy class of \(T\).

## Longitudinal translation test

Let \(K\) be a closed component of \(\Delta\), and choose a peripheral longitude \(\lambda\) that goes once around \(K\). Assume

\[
\rho(\lambda)=I.
\tag{6}
\]

For every crossed homomorphism \(z:G\to V_\rho\), the peripheral relation \(\mu\lambda=\lambda\mu\) gives

\[
N z(\lambda)=0.
\]

Also a coboundary evaluates to zero on \(\lambda\), by (6). Consequently there is a well-defined linear map

\[
\boxed{
\tau_{\rho,\lambda}:H^1(G,V_\rho)
\longrightarrow Q_\mu,
\qquad
[z]\longmapsto[z(\lambda)].
}
\tag{7}
\]

**Proposition.** If the representation is realized by an affine structure with the closed standard edge (1), then its radiance class satisfies

\[
\boxed{\tau_{\rho,\lambda}([b])\ne0.}
\tag{8}
\]

In particular, \(\tau_{\rho,\lambda}=0\) excludes such an affine realization.

**Proof.** The local product model induces a one-dimensional integral-affine structure along \(K\). Its tangent direction is exactly (5). Since \(\rho(\lambda)=I\), its linear return map is the identity. Give \(K\) an orientation and continue a positive primitive tangent vector around it. On the universal cover of \(K\), the developing coordinate is strictly increasing in this direction. Its increment over one circuit is a positive real number: it is the affine length of this compact circle. A zero increment would make a locally strictly increasing developing coordinate periodic, which is impossible. This increment is the image of the affine translational holonomy \(b(\lambda)\) in (5), proving (8). \(\square\)

Equivalently, the developed singular line returns by a nonzero translation in its tangent direction. A translation confined to the shear image \(\operatorname{im}N\) cannot close a standard edge, because that image is transverse to the edge tangent in the fixed plane.

The test is computable from a group presentation: use the crossed-homomorphism equations for the generators, evaluate the longitude word, and project to (5). It imposes a necessary geometric condition on the possible cocycles, rather than merely counting their dimension. A nonzero map in (7) is not a sufficiency theorem for an affine atlas, a polarization, or a smoothing.

## Invariant covector obstruction

Assume now that \(\lambda\) is zero in \(H_1(M,\mathbb R)\), as is the preferred longitude of a knot in an integral homology three-sphere. Suppose there is a \(\rho(G)\)-invariant covector \(\alpha\in V^*\) whose restriction to \(\ker N\) is nonzero.

Invariance implies \(\alpha N=0\), so \(\alpha\) annihilates \(\operatorname{im}N\). Its nonzero restriction consequently induces an isomorphism \(Q_\mu\to\mathbb R\). For every crossed homomorphism \(z\), the function

\[
g\longmapsto\alpha(z(g))
\]

is an ordinary homomorphism \(G\to\mathbb R\). It vanishes on \(\lambda\). Therefore (7) is identically zero, and the affine realization is impossible.

**Corollary.** Let \(M\) be a knot exterior in an integral homology three-sphere. Suppose its tangent representation splits as

\[
V_\rho=W_\sigma\oplus\mathbb R,
\qquad \dim W=2,
\]

where the last factor is trivial, \(\sigma(\mu)\) is a nonidentity rank-one unipotent, and \(\rho(\lambda)=I\). Then \(\rho\) cannot be the affine tangent holonomy of a standard focus–focus discriminant circle with exterior \(M\).

Indeed, projection onto the trivial factor is the covector just required: \(\ker N=(\ker N\cap W)\oplus\mathbb R\), while \(\operatorname{im}N=\ker N\cap W\).

This applies to every square-knot connected-sum representation in [transvection-knot-obstruction.md](transvection-knot-obstruction.md). Their primitive meridians, identity longitude, and large twisted cohomology remain correct topological facts. The new conclusion is that these particular representations fail the additional radiance condition required by a standard affine edge. Their self-dual rank-two summand makes the conclusion apply whether the original matrices are interpreted as tangent or cotangent transport.

## Compact invariant-section theorem

There is a stronger obstruction for a compact base, which does not require trivial linear longitude.

**Theorem.** Suppose \(B\) is a closed connected three-manifold with \(H^1(B,\mathbb R)=0\), and its entire discriminant is a link with the local model (1). Then its affine cotangent system has no nonzero global parallel section:

\[
\boxed{H^0(M,V_\rho^*)=0.}
\tag{9}
\]

**Proof.** Suppose \(\alpha\ne0\) is a globally invariant covector. The character \(\alpha\circ b:G\to\mathbb R\) vanishes on every meridian, because the affine meridian has a fixed point and \(\alpha\) is invariant under its linear part. The first homology of \(M\), modulo the span of the meridians, is \(H_1(B,\mathbb R)=0\). Thus \(\alpha\circ b=0\) on all of \(G\).

It follows that the function \(\alpha\circ\operatorname{dev}\) on the universal affine cover descends to a real-valued function \(f\) on \(M\). It is locally a nonconstant affine function and has no local extrema there.

In a standard edge chart, invariance under (4) says that \(\alpha\) is a nonzero linear combination of \(dx_2\) and \(dx_3\). These two affine coordinates are single-valued across the focus cut and extend continuously across the edge. Consequently \(f\) extends continuously to \(B\). At a point of the edge its local expression is

\[
f=a x_2+b x_3+c,
\qquad (a,b)\ne(0,0).
\]

Both invariant coordinates take values on either side of their value at that point. Thus the extended function has no local extremum there either. This contradicts the existence of a maximum of a continuous real-valued function on compact \(B\). \(\square\)

An immediate consequence is worth separating from any hoped-for unknotting statement:

**Corollary.** A standard integral-affine structure on \(S^3\) cannot have its entire discriminant equal to a single unknot.

The unknot exterior has fundamental group \(\mathbb Z\). Its affine linear holonomy is generated by the meridian transvection, whose fixed covector space has dimension two, contradicting (9). Thus proving that projectivity forces a lone standard discriminant circle to be unknotted would actually exclude that entire one-circle configuration.

## Scope for projective degeneration

These restrictions precede projectivity: no coherent polarization or toric reconstruction can repair a representation that fails (8) or (9) while retaining the stated affine local model. They supply a concrete extra condition beyond the peripheral linear matrices and the size of the positive graph.

The later [polarized affine knot obstruction](polarized-affine-knot-obstruction.md) adds a finite compatible affine polyhedral decomposition, a strictly convex multivalued piecewise-linear polarization, and a Legendre dual with the stated edge models. Under those additional hypotheses, duality forces irreducible real rank-three holonomy, while positive affine volume and nonzero radiance force meridional rank at least four. Thus every knot of bridge number at most three is excluded; a separate central-peripheral argument excludes every single torus knot, regardless of bridge number.

Prime hyperbolic knots of higher meridional rank remain open under these affine criteria: no realization or charge bound for their complexity has been proved. Nor has an arbitrary coarse positive graph of non-toric components been identified with the standard discriminant link used here. The remaining reduction is to establish that affine identification for the degeneration under study, then impose radiance, the local fan conditions, and the compatible polarization and dual structure. The [domination cup obstruction](domination-cup-obstruction.md) has a different scope: it uses geometric real-Hodge and cup-product comparisons without requiring this standard affine-edge identification. No actual new projective Calabi–Yau smoothing is constructed in this note.
