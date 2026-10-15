# A global pencil obstruction at a degree-five point

Batch-thirty-five advance: [the four-section small escape](degree-five-pencil-small-escape.md) turns any restriction-rank defect δ=5+N−dimW into an actual factor transition of gain δ, even when a pencil lifts. No escape forces full restriction rank and a relative-rank-five surface block after nodal coloop removal. The point-smoothing criterion below remains unchanged.

Date: 2026-10-16. Status: new conditional theorem and derivation, pending independent mathematical review. The restriction criterion below is for a smooth degree-five del Pezzo exceptional divisor, with ordinary nodes allowed at other points. It does not classify a nonnormal or merely weak del Pezzo endpoint of the strict Chern argument.

The [strict Chern selection theorem](strict-chern-exceptional-prime.md) leaves a point-exceptional prime of cube between one and five in its specified single-prime branch. For a smooth del Pezzo endpoint, the obstruction can be made substantially more precise than “the contraction is nonprimitive.” At degree five it is detected by five particular classes in the image of the global restriction map. Each obstruction class also produces an actual birational factor contracting the surface to a curve. None of these statements identifies that curve contraction with a fibration of the entire threefold.

## Restriction map

Let \(X\) be a smooth projective strict Calabi–Yau threefold and

\[
f:X\longrightarrow Y
\]

a projective crepant contraction whose exceptional locus is the disjoint union of a smooth del Pezzo surface \(E\) of degree five and ordinary \((-1,-1)\)-curves \(C_1,\ldots,C_N\). The surface maps to one point, and the curves map to distinct other points. Assume there are no other singularities of \(Y\).

Write

\[
E=\operatorname{Bl}_{p_1,\ldots,p_4}\mathbf P^2,\qquad
K=K_E=-3H+e_1+\cdots+e_4.
\]

The five conic pencils have fibre classes

\[
F_i=H-e_i\quad(1\leq i\leq4),\qquad
F_5=2H-e_1-\cdots-e_4.
\tag{1}
\]

They satisfy

\[
F_i^2=0,\qquad KF_i=-2,\qquad
\sum_{i=1}^5F_i=-2K.
\tag{2}
\]

Set

\[
V=H^2(E,\mathbb C)\oplus\mathbb C^N
\]

and define the global restriction image

\[
W=\operatorname{im}\!\left[
H^2(X,\mathbb C)\longrightarrow V,\quad
B\longmapsto\bigl(B|_E,\ B C_1,\ldots,B C_N\bigr)
\right].
\tag{3}
\]

The vector \((K,0)\) belongs to \(W\), since it is the restriction of \(E\). Denote the \(j\)-th unit vector of the nodal summand by \(\epsilon_j\), and abbreviate \((F_i,0)\) to \(v_i\). All the spaces and vectors are defined over \(\mathbb Q\); complex membership in \(W\) is equivalent to rational membership.

**Theorem.** In this setting,

\[
\boxed{
Y\text{ is globally smoothable}
\iff
v_i\notin W\text{ for all }i
\quad\text{and}\quad
\epsilon_j\notin W\text{ for all }j.
}
\tag{4}
\]

The smooth fibres can be taken projective. In particular, for a single singular point the criterion is that none of the five conic-pencil classes lies in the restriction image \(H^2(X)\to H^2(E)\). The dimension of that image alone does not decide the question.

The proof below separates the local discriminant, global tangent image, integrability, and necessity. A tangent-space calculation by itself would only prove the sufficient implication.

## Local deformation

The degree-five germ is the exact anticanonical cone over \(E\). The local rigidity calculation in [Gross, Proposition 5.4 and §5.5](https://arxiv.org/pdf/alg-geom/9506022#page=40) identifies the neighbourhood of a smooth exceptional del Pezzo of this degree with its canonical-bundle neighbourhood and gives \(\dim T^1=4\).

Here is a concrete description of its discriminant. Let \(G=\operatorname{Gr}(2,5)\subset\mathbf P^9\), let \(A\subset\bigwedge^2\mathbb C^5\) be the six-dimensional vector space cutting out \(E=G\cap\mathbf P(A)\), and put \(\Lambda=A^\perp\), of dimension four. On the affine cone \(\widehat G\), the projection

\[
p:\widehat G\longrightarrow\Lambda^*
\tag{5}
\]

has the anticanonical cone over \(E\) as its central fibre. Equivalently, its four linear equations are replaced by four constants. The central equations form a regular sequence in the Cohen–Macaulay Pfaffian cone, so (5) is flat.

Its Kodaira–Spencer map is an isomorphism. To see injectivity directly, a first-order translation of the six-dimensional linear section is trivial only if, after a translation within \(A\), its constant skew form \(a\) satisfies

\[
x\wedge a=0\qquad\text{for every }x\in A.
\tag{6}
\]

For a rank-four skew form \(a\), the kernel of \(x\mapsto x\wedge a\) has dimension five and cannot contain \(A\). For rank two, containment would put the projective linear section inside the Schubert locus of lines meeting a fixed line, forcing its intersection with \(\mathbf P(A)\) to have dimension at least three. That contradicts the fact that \(E\) is a surface. Thus \(a=0\). The four independent directions exhaust \(T^1\).

The dual Grassmannian meets \(\mathbf P(\Lambda)\) in five transverse points \([\alpha_1],\ldots,[\alpha_5]\). They are in linear general position. For the corresponding rank-two form \(\alpha_i\), its contact locus in \(G\) is a plane. Projection maps the affine contact plane isomorphically onto the hyperplane

\[
\mathcal H_i=\{t:\alpha_i(t)=0\}\subset\Lambda^*.
\]

Indeed, a kernel would give a singular point of the central section \(E\). These are all the critical values of (5). At a general point of \(\mathcal H_i\), the fibre has one ordinary double point; intersections of the hyperplanes give the corresponding distinct nodes. This also follows by using coordinates on \(G\) at the contact plane: transversality of the dual intersection makes the remaining quadratic transverse equation nondegenerate. Thus the local smoothing locus is exactly

\[
\Lambda^*\setminus\bigcup_{i=1}^5\mathcal H_i.
\tag{7}
\]

The usual action of \(\operatorname{Aut}(E)=\mathfrak S_5\) permutes the five conic pencils. Its action on \(H^2(E)/\mathbb C K\) is the four-dimensional standard representation, with the five lines generated by \([F_i]\). For these classical surface facts, see [Dolgachev–Farb–Looijenga, §2](https://link.springer.com/article/10.1007/s40879-018-0231-3). Under local duality,

\[
T^1_{\mathrm{loc}}
\cong
\bigl(H^2(E)/\mathbb C K\bigr)^*,
\tag{8}
\]

the five hyperplane normals are therefore exactly the five \([F_i]\), up to nonzero scalar and permutation. One can check this without selecting coordinates: the five discriminant components form an invariant five-element set; a line fixed by its \(\mathfrak S_4\) stabilizer in the standard representation is unique. A possible character from the choice of volume form does not change these projective lines.

After adjoining the \(N\) nodes, the local deformation base is smooth of dimension \(N+4\), its tangent space is

\[
T^1_{\mathrm{loc}}=\{u\in V^*:u(K,0)=0\},
\tag{9}
\]

and its bad hyperplanes are \(u(v_i)=0\) and \(u(\epsilon_j)=0\), in suitable local coordinates.

## Global tangent image

The local resolution of the degree-five cone is rigid; so is the local small resolution of a node. For the former, formal rigidity follows from the vanishing of \(H^1(\Theta_E\otimes(-K_E)^m)\) for \(m\geq0\), used in Gross's Proposition 5.4, together with the normal-bundle sequence. Consequently the local map to the new deformation directions has no kernel coming from local deformations of the resolution.

The support exact sequence on \(X\) and local duality identify the image of the global-to-local tangent map as

\[
\boxed{
\operatorname{im}\bigl[T^1(Y)\longrightarrow T^1_{\mathrm{loc}}\bigr]
=W^\perp.
}
\tag{10}
\]

More explicitly, the relevant support space is dual to

\[
H^0(R^1f_*\Omega_X^1)
=H^1(E,\Omega_E^1)\oplus\mathbb C^N
=V.
\]

The dual of its map to \(H^2(X,\Theta_X)\) is exactly restriction (3). The kernel of the local map to \(H^0(R^2f_*\Theta_X)\) is the annihilator of \(\mathbb C(K,0)\). This is the support-sequence calculation in [Gross, diagram (3.9) and the proof of Lemma 4.5](https://arxiv.org/pdf/alg-geom/9506022#page=33), retaining the actual image \(W\) instead of replacing it by exceptional divisor classes using a \(\mathbb Q\)-factorial hypothesis.

Thus, if none of the vectors in (4) lies in \(W\), a generic element of \(W^\perp\) avoids all the bad hyperplanes. This is a finite-union-of-proper-linear-subspaces argument. It gives a simultaneous first-order smoothing direction for every singular point.

## Integrability

In this case the global deformation base is smooth even when \(Y\) is not \(\mathbb Q\)-factorial.

Here is the needed consequence of [Gross, Theorems 1.16 and 2.2](https://arxiv.org/pdf/alg-geom/9506022#page=10). Let \(m=N+4\), let \(a\) be the dimension of the kernel of the global-to-local tangent map, and let \(s\) be the dimension of its cokernel. Since the local hull is smooth, the theorem writes the completed global hull as

\[
S=R/J,\qquad R=\mathbb C[[t_1,\ldots,t_m,x_1,\ldots,x_a]],
\]

with an ideal \(J'\subset J\) generated by \(s\) elements, the same support as \(J\), and the same tangent space. That tangent space has codimension \(s\) in \(R\). The \(s\) generators of \(J'\) therefore have independent linear parts, and \(R/J'\) is regular. Equality of supports now gives

\[
J'\subset J\subset\sqrt J=J',
\]

so \(J=J'\) and \(S\) is regular.

Every tangent vector in (10) is consequently represented by an analytic arc through the global deformation base. A vector avoiding all the local bad hyperplanes gives an arc whose general fibre is smooth. This proves the sufficient implication of (4). Since \(H^2(Y,\mathcal O_Y)=0\), an ample line bundle extends to a small deformation, giving projective smooth fibres.

## Boundary period

The converse needs more than (10), because an analytic image can be tangent to a hyperplane without being contained in it. The relevant boundary cycles rule this out.

Let \(L_E\) be the circle bundle of \(K_E\), the link of the degree-five cone. The Gysin sequence and Poincaré duality identify

\[
H^2(L_E,\mathbb C)=H^2(E,\mathbb C)/\mathbb C K,\qquad
H_3(L_E,\mathbb C)\cong H^2(E,\mathbb C)/\mathbb C K.
\tag{11}
\]

In the second identification, \([B]\) represents the inverse image of a divisor cycle \(B\) on \(E\), equivalently \(\operatorname{PD}_{L_E}(p^*B)\). Each nodal link contributes one analogous three-cycle. Thus the boundary three-cycle space is \(V/\mathbb C(K,0)\).

For completeness, the degree-five Milnor fibre has all its third homology coming from the link. Compactify it as \(V_5\setminus E\), with \(V_5\) a smooth three-dimensional linear section of \(G\). Weak Lefschetz gives \(b_2(V_5)=1\), and the Chern calculation

\[
e(V_5)=\int_G(2H^3-3Hc_2(S^*))H^3
=2\cdot5-3\cdot2=4
\]

gives \(b_3(V_5)=0\). Here \(S\) is the tautological rank-two bundle on \(G\). The complement Gysin sequence gives \(b_2(F)=0\) and \(b_3(F)=4\). The pair sequence for \((F,L_E)\), together with Poincaré–Lefschetz duality and \(b_2(L_E)=4\), then gives

\[
H_3(L_E,\mathbb C)\xrightarrow{\;\sim\;}H_3(F,\mathbb C).
\tag{12}
\]

For the homogeneous relative Calabi–Yau form, periods over these boundary cycles are linear in the parameters of (5). Indeed, the anticanonical cone's volume form has dilation weight one, and the parameters in (5) also have weight one. The periods are holomorphic at the origin, since the boundary family is nonsingular there; homogeneity therefore makes them linear. Their differential is precisely the local-duality pairing in (8). This last identification can be obtained directly from a Čech representative \(\xi_{\alpha\beta}\) of a Kodaira–Spencer class: the change in the form on overlaps is

\[
\mathcal L_{\xi_{\alpha\beta}}\Omega
=d(\iota_{\xi_{\alpha\beta}}\Omega),
\]

and pairing the resulting Čech–de Rham boundary class with a divisor cycle gives the same trace pairing as the support sequence.

At a general point of \(\mathcal H_i\), the nodal vanishing sphere is, by (12), a nonzero boundary class. Its period is a nonzero multiple of the equation of \(\mathcal H_i\). The preceding identifications show that this boundary class is proportional to \([F_i]\).

For an arbitrary nowhere-vanishing relative volume form, the corresponding period still has the form

\[
P_i(t)=\alpha_i(t)\,u_i(t),\qquad u_i(0)\ne0.
\tag{13}
\]

It vanishes on \(\mathcal H_i\), since the cycle vanishes there. Its linear term is a nonzero scalar multiple of \(\alpha_i\), since the new form differs from the homogeneous form by a holomorphic unit at the vertex. The same statement holds for the ordinary nodal period. Thus a boundary cycle of one of these specified types has zero period if and only if the corresponding local singularity persists, in a sufficiently small deformation.

Now remove disjoint small neighbourhoods of all exceptional sets from \(X\), obtaining a compact manifold \(M\) with boundary. Since \(H^1(E)=0\), the Thom sequence gives a surjection \(H^2(X)\to H^2(M)\), with kernel generated by \(E\). The image of restriction to the boundary is therefore

\[
\operatorname{im}[H^2(M)\to H^2(\partial M)]
=W/\mathbb C(K,0).
\tag{14}
\]

Poincaré–Lefschetz duality identifies this image with the boundary cycles that become zero in \(H_3(M)\):

\[
\operatorname{PD}_{\partial M}
\bigl(\operatorname{im}H^2(M)\bigr)
=\ker[H_3(\partial M)\to H_3(M)].
\tag{15}
\]

If \(v_i\in W\), its boundary cycle consequently bounds in the exterior \(M\). The exterior is differentiably unchanged in any small global deformation, so the period of the global holomorphic three-form on that cycle is identically zero. Equation (13) forces the local parameter to remain on \(\mathcal H_i\). The same argument applies to \(\epsilon_j\in W\). No global smoothing exists in either case. This proves the necessary implication of (4).

This argument uses the actual boundary/Gysin classes, not a claim that every local smoothing direction globalizes.

## Removing a nodal obstruction

A nodal vector \(\epsilon_j\) belongs to \(W\) exactly when the class of \(C_j\) is independent of all the other exceptional curve classes, including those represented in \(E\). It is therefore a coloop relative to the surface and the remaining nodes.

Delete all such coloops from the contracted set. This operation is projective: a rational divisor functional can be chosen zero on the surface and all retained curves and positive on every deleted curve; adding a sufficiently large multiple of \(f^*A\), with \(A\) ample on \(Y\), and applying relative semiampleness gives a factor

\[
X\longrightarrow Y'\longrightarrow Y
\]

which contracts exactly \(E\) and the retained curves. This is the same construction as in the [nodal coloop argument](nodal-coloop-flop-obstruction.md), with the span of the surface curves included.

On restriction images, deleting these nodes is projection \(W\to W'\). Because the deleted unit vectors already belong to \(W\), one has

\[
(F_i,0)\in W'\iff(F_i,0)\in W.
\tag{16}
\]

No new nodal coloop is created by deleting all the old coloops. Theorem (4) therefore gives the sharper statement

\[
\boxed{
\text{some projective factor contracting all of }E
\text{ has a smoothable target}
\iff
v_i\notin W\text{ for every }i.
}
\tag{17}
\]

For the necessity, contracting all of \(E\) at its point and resolving more of the other nodes only projects \(W\); any pre-existing pencil vector remains in the image. The statement concerns factors that contract the entire surface to its point. It does not exclude an escape through a different curve or divisorial contraction.

If \(r=\dim W\) and the complete target is smoothable, the Hodge changes are

\[
\Delta h^{1,1}=-r,\qquad
\Delta h^{2,1}=5+N-r\geq1.
\tag{18}
\]

The Euler loss is \(10+2N\): the surface has Euler number seven and its Milnor fibre has Euler number minus three, while each node contributes two. The Picard loss is the rank of the exceptional curve space, namely \(r\). Formula (18) follows. Deleting \(k\) nodal coloops reduces both \(N\) and \(r\) by \(k\), so the gain is unchanged. Thus every smoothing found by (17) is positive-cost, including the nonprimitive cases.

## The blocked pencil is geometric

Suppose \(v_i\in W\). Since the restriction data are rational, there is a rational divisor \(B\) on \(X\) such that

\[
B|_E=F_i,\qquad BC_j=0\quad\text{for every }j.
\tag{19}
\]

The divisor \(B\) is nef relative to \(f\): all \(f\)-contracted curves lie in \(E\) or among the \(C_j\), and \(F_i\) is nef. After clearing denominators, relative semiampleness and a sufficiently positive pullback from \(Y\) produce a projective factor defined by \(m f^*A+B\). Its restriction to \(E\) is the conic pencil. Thus

\[
X\longrightarrow Z\longrightarrow Y
\tag{20}
\]

maps \(E\) onto \(\mathbf P^1\), with three reducible conic fibres, and \(Z\to Y\) contracts that curve to the degree-five point. This is an actual birational factor, not merely a class on the exceptional surface. It may have relative Picard number greater than one.

Consequently the degree-five obstruction can be formulated as a lifted conic pencil, rather than an unspecified failure of the global deformation map. In Gross's Weierstrass example the restriction image is all of \(H^2(E)\), so all five pencils lift and (4) gives nonsmoothability. That example remains fibered and does not address the compact big-movable hypothesis.

## Degree below five

If \(E\) is a smooth del Pezzo surface of degree \(1,2,3,\) or \(4\), and its point contraction has the corresponding isolated canonical complete-intersection germ, [Gross, Theorem 3.8](https://arxiv.org/pdf/alg-geom/9506022#page=28) smooths this non-nodal point globally. The theorem imposes no primitivity or \(\mathbb Q\)-factoriality hypothesis.

When other singularities are ordinary nodes, first remove their coloops relative to the whole exceptional curve space, as above. Every retained node has a nonzero global first-order smoothing coordinate by the support exact sequence. The global deformation base is smooth for these complete-intersection singularities. The open locus smoothing the del Pezzo point and the open loci smoothing each retained node therefore meet. This gives an actual smoothable projective factor contracting \(E\).

Thus, in this smooth del Pezzo branch, degrees at most four cannot be a final obstruction merely because the contraction is nonprimitive. Degree five has the additional pencil test (17).

## Global consequence and limit

Combine this with strict Chern selection under the ordinary-node obstruction hypothesis. Suppose its single point-exceptional endpoint is a smooth del Pezzo surface and its other exceptional pieces are ordinary curves. If the degree is at most four, there is an actual transition after deleting nodal coloops. If the degree is five, either the same conclusion holds by (17), or a conic-pencil class satisfies (19) and gives the birational factor (20).

The hypothesis that every nonzero movable class is big has not been shown to exclude (19). The divisor \(m f^*A+B\) used in (20) is big; this construction does not produce a nef class of volume zero or a fibration of \(X\). Likewise, absence of an ambient fibration does not, by itself, make the restriction image avoid these five vectors.

The remaining global problem is therefore specific: control lifted conic pencils on the exceptional surface of a Chern-selected contraction, or exploit their birational factors to reach a different escape. For the general endpoint one must also justify passage from a prime with \(\chi(\mathcal O_E)=1\) and \(1\leq E^3\leq5\) to the smooth del Pezzo setting used here. Neither passage follows from those numerical conditions alone.
