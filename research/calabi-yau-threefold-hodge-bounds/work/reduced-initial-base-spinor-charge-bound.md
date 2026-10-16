# Reduced initial base and spinor charge

## Status

This note extends the [ordinary initial-form theorem](ordinary-initial-spinor-charge-bound.md) from an empty initial base scheme to an arbitrary finite reduced initial base scheme on the first ordinary exceptional plane. It allows both spinor hulls to be nonfree, arbitrary higher-order terms, and unbounded subsequent complete-intersection orders.

Only the first ordinary exceptional divisor can have a nonplane image. If its ideal order is \(h\) and the reduced initial base scheme has \(b\) points, its charge is \(h(h^2-b)\le h^3\). In that case the compatible linked intersection length satisfies \(m\ge2h-2\). Consequently this larger subclass still has total nonplane charge at most \(1728\) in the established global budget \(\sum m_p\le22\).

These are new research deductions pending separate independent review. The accepted finite-vertex linkage and numerical-envelope theorems are inputs. The absolute Hodge-sum proposition remains unresolved.

## Local statement

Let \(R=\mathbb C[[x,y,z]]\), with maximal ideal \(\mathfrak m\), and let six elements \(p_{ij}\) generate an \(\mathfrak m\)-primary ideal \(I\) and satisfy

\[
p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0.
\tag{1}
\]

Put \(h=\operatorname{ord}_{\mathfrak m}I\ge1\). Write \(p_{ij,h}\) for their degree-\(h\) initial forms, allowing zero initial forms when the corresponding generator has higher order. Assume that the ideal sheaf they generate on \(\mathbb P^2\) is the ideal sheaf of a finite reduced scheme \(Z=\{z_1,\ldots,z_b\}\). The empty scheme is allowed. Thus, at every \(z_i\), the germs of the initial forms generate the maximal ideal of the smooth surface. This is a condition on the scheme, not merely its support.

The initial forms resolve to a morphism

\[
\sigma:S=\operatorname{Bl}_Z\mathbb P^2\longrightarrow\mathbb P^2,
\qquad
L_S=h\ell-\sum_{i=1}^b e_i,
\qquad
\phi:S\longrightarrow Q^4=\operatorname{Gr}(2,4),
\qquad \phi^*\mathcal O_{Q^4}(1)=L_S.
\tag{2}
\]

Let \(m\) be the local intersection length of a general compatible pair of linked spinor curves, as in the [finite-vertex theorem](arbitrary-finite-vertex-spinor-linkage-bound.md).

**Theorem.** Every nonplane Rees divisor of \(I\), if one exists, is the strict transform of the first ordinary exceptional plane. If \(T=\phi(S)\) is a nonplane surface, then

\[
\boxed{
m\ge2h-2,\qquad
\mu_{\mathrm{np}}(I)=h(h^2-b)\le h^3.
}
\tag{3}
\]

In that case \(h\ge2\) and \(m\ge2\). If \(\dim T\le1\), or if \(T\) is a plane, then \(\mu_{\mathrm{np}}(I)=0\). The theorem does not bound total Samuel multiplicity: deep exceptional divisors over the points \(z_i\) can have arbitrarily large planar charge.

## Residual ideal

Let \(\pi:Y_1=\operatorname{Bl}_{\mathfrak m}\operatorname{Spec}R\longrightarrow\operatorname{Spec}R\) have exceptional plane \(E\). Divide the pullbacks of the six generators by the local equation of \(hE\). They generate a residual ideal \(J\) with

\[
I\mathcal O_{Y_1}=\mathcal O_{Y_1}(-hE)J.
\tag{4}
\]

Its restriction to \(E\) is the initial base ideal. Its support is precisely the finite set \(Z\): outside \(E\), the original ideal is a unit, and on \(E\) the common zero scheme is \(Z\).

Fix \(z_i\), and write the regular completed local ring there as \(\mathbb C[[t,u,v]]\), where \(t=0\) defines \(E\). Reducedness gives two constant linear combinations \(f,g\) of the divided generators whose differentials in the \(u,v\) directions are independent. Thus \((t,f,g)\) is a regular parameter system. The image of the primary ideal \(J\) in \(\mathbb C[[t,f,g]]/(f,g)\simeq\mathbb C[[t]]\) is a nonzero ideal \((t^{n_i})\). Hence

\[
\boxed{J_{z_i}=(f,g,t^{n_i})}.
\tag{5}
\]

No bound on \(n_i\) is asserted.

Every residual ideal is therefore a parameter ideal in a regular three-dimensional local ring. Its ordinary blowup has exceptional fiber \(\mathbb P^2\). The six divided generators induce a linear map of that fiber into their projective generator space. Because they generate the parameter ideal, the map has rank three, and its image is a plane. Every exceptional prime in the normalization maps finitely onto that same plane.

The common factor in (4) does not change the projective generator map. Thus these images are planes for the original six Plücker coordinates as well. This permits arbitrary \(n_i\), nontrivial normalization covers, and further resolutions.

## Exceptional charge

Blowing up \(J\) principalizes \(I\) after (4). On a common normal resolution, every exceptional prime is either the strict transform of \(E\), a prime over a residual point, or a divisor contracted by the map to this blowup. A divisor of the last kind cannot be a Rees divisor of \(I\), since its projective generator image has dimension at most one.

All primes over residual points are planar by (5). Hence only the strict transform of \(E\) can contribute to nonplane charge. Its projective map is the rational map of the initial forms, resolved by (2), and

\[
L_S^2=h^2-b.
\tag{6}
\]

If \(T\) is a surface and \(\gamma=[\mathbb C(S):\mathbb C(T)]\), then \(\gamma\deg T=h^2-b\). The ordinary exceptional valuation has \(v_E(I)=h\), so its Samuel charge is \(h(h^2-b)\). If \(\dim T\le1\), this valuation is contracted on the normalized ideal blowup. If \(T\) is a plane, its charge is excluded from \(\mu_{\mathrm{np}}\). This proves the charge assertion in (3).

## Both tangent sets

Suppose \(T\) is a nonplane surface. Pull back the two globally generated rank-two spinor bundles to \(S\), obtaining \(\mathcal A,\mathcal B\), both of determinant \(L_S\). First,

\[
H^1(S,\mathcal O_S(-L_S))=0.
\tag{7}
\]

Indeed, \(\sigma^*\mathcal O_{\mathbb P^2}(-h)\) has zero first cohomology. Adding each disjoint exceptional divisor once gives quotient \(\mathcal O_{e_i}(-1)\), whose zeroth and first cohomology vanish. The short exact sequences give (7), without a positivity vanishing theorem.

If \(c_2(\mathcal A)=0\), a general canonical section has no zero, by general-section transversality for a globally generated bundle on the smooth surface. Its sequence \(0\to\mathcal O_S\to\mathcal A\to L_S\to0\) splits by (7). The quotient to the trivial summand is induced by a constant nonzero functional on the four canonical sections, forcing the Grassmannian image into a ruling plane. This is a contradiction. Applying the same argument to \(\mathcal B\) gives

\[
c_2(\mathcal A)>0,\qquad c_2(\mathcal B)>0.
\tag{8}
\]

Choose a general compatible pair of ruling planes. Their common line avoids \(T\), and the individual intersection points avoid the exceptional-curve images and the branch loci relevant to the finite map on its open locus. Each plane therefore has a nonempty reduced inverse-image set on \(S\), away from the \(e_i\).

In corresponding Plücker coordinates, put \(a=p_{12}\), \(b_0=p_{13}\). Their leading forms \(a_h,b_{0,h}\) have reduced intersection away from \(Z\), consisting of those two disjoint zero sets. They also meet transversely at each \(z_i\).

To justify the last assertion, the derivatives of the six initial forms at \(z_i\) span a two-dimensional vector subspace of the affine Plücker cone. Relation (1) makes that subspace isotropic, so its projectivization is a line on \(Q^4\). A general compatible coordinate pair restricts independently to this subspace: send that line by a Grassmannian coordinate change to the span of the \(p_{12},p_{13}\) coordinate vectors. Independence is then evident. It is an open condition and can be imposed at all the finitely many \(z_i\) together with the preceding generality conditions.

Consequently \(a_h,b_{0,h}\) are a regular sequence with \(h^2\) distinct projective intersection points, and

\[
\operatorname{gr}_{\mathfrak m}\mathcal O_W
\simeq\mathbb C[x,y,z]/(a_h,b_{0,h}),
\qquad W=V(a,b_0).
\tag{9}
\]

The actual linked union \(W=C\cup D\) has \(h^2\) smooth branches with distinct tangent directions. Each tangent point in \(Z\) belongs to exactly one branch, and that branch belongs to exactly one of \(C,D\). The points away from \(Z\) furnished by (8) ensure that both tangent subsets are nonempty.

## Intersection length

Let \(C_0,D_0\) be the unions of tangent lines belonging to the branches of \(C,D\). Their union is the complete intersection in (9). The delta-filtration argument in the [ordinary initial-form note](ordinary-initial-spinor-charge-bound.md#delta-comparison) applies:

\[
\delta(W)=\delta(W_0),\qquad
\delta(C)\le\delta(C_0),\qquad
\delta(D)\le\delta(D_0).
\tag{10}
\]

Its hypotheses are supplied by (9), rather than by absence of base points in the full initial system. Reducedness of the associated graded ring identifies maximal-ideal order with the minimum normalized branch order. For an individual branch union, homogeneous polynomial evaluation on its tangent points embeds into its leading coefficient space, giving the inequalities.

The reduced-union sequences give

\[
m=\delta(W)-\delta(C)-\delta(D)
\ge\delta(W_0)-\delta(C_0)-\delta(D_0)
=\ell\mathbb C[x,y,z]/(I_{C_0}+I_{D_0}).
\tag{11}
\]

The last quotient is a nonzero Artin graded Gorenstein algebra. Duality for geometric linkage by \((a_h,b_{0,h})\) puts its socle in degree \(2h-3\). Since it is standard graded, every degree through the socle degree is nonzero. Its length is at least \(2h-2\), proving (3).

When \(h=1\), the complete-intersection tangent set has only one point and cannot have the two nonempty parts established above. Thus the nonplane case has \(h\ge2\).

## Global consequence

In the primitive Picard-one finite rank-six setting with \(c_2(X)H\ge2H^3\), assume that at every vertex the lowest-degree Plücker forms have finite reduced base scheme on the ordinary exceptional plane. Empty schemes are included. The accepted global data are \(L^3\le48\) and \(\sum_p m_p\le22\).

Each vertex with nonplane image has \(m_p\ge2\) and contributes at most \((m_p/2+1)^3\). Superadditivity on arguments at least two gives

\[
\boxed{\sum_p\mu_{\mathrm{np},p}\le1728,\qquad
H^3\le C(48,1728).}
\tag{12}
\]

The numerical envelope also gives the established degree-dependent Hodge-sum consequence. This is a bound for the stated embedding subclass.

One may mix these vertices with the accepted free-hull subclass and the new [split-product subclass](split-product-vertex-valuation-bound.md). The pointwise bound \((2m_p+1)^3\) gives total \(91\,125\), and degree \(C(48,91\,125)\).

The theorem shifts the remaining ordinary initial geometry to a nonreduced or positive-dimensional base scheme. Finite support alone does not imply reducedness. Nor does the theorem claim that every residual ideal with a two-generated restriction modulo \(t\) is a complete intersection: (5) uses two independent linear differentials, supplied specifically by reducedness.

The proof is geometric and uses no new computer calculation. No unchanged calculation was rerun.
