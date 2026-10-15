# A closed ALE quotient has a quantized elliptic cost

Date: 2026-10-14. Status: a classification and curvature-cost calculation for a specified complete product model, with a conditional passage to covering curves. The argument does not establish that arbitrary diameter-divergent Calabi–Yau metrics produce this model.

Later development (2026-10-14): the [Hamiltonian suspension](primitive-elliptic-persistence-obstruction.md) destroys covering compact curves while retaining the integral polarization and Ricci-flat convergence on bounded domains. Thus the holomorphic realization condition below needs additional input. Complete metrics with specified dual end bounds are treated separately there; a [Mumford–Tate criterion](primitive-isotrivial-hodge-obstruction.md) also restricts actual isotrivial covers on compact threefolds.

## Model and conclusion

Continuation, 2026-10-16: [the TALE classification](primitive-tale-closed-quotient.md) now derives this finite product model from quartic TALE geometry, virtual lattice fundamental group, a global parallel volume form and the original compact-support obstruction. Its period-form argument does not assume compact elliptic curves in advance. Extracting such geometry and carrying its curves to compact approximants remain separate steps.

Let \(Y\) be a nonflat hyperkähler ALE four-manifold, with a chosen parallel complex structure \(I\), Kähler form \(\omega_Y\), and parallel holomorphic two-form \(\Omega_Y\). Let \(E\) be a flat elliptic curve with holomorphic one-form \(\eta\). Suppose a finite effective group \(G\) acts diagonally on \(Y\times E\) by holomorphic isometries, acts freely on the product, and preserves \(\Omega_Y\wedge\eta\). Assume

\[
H^2(Y,\mathbf R)^G=0.
\tag{1}
\]

The metric and volume-form requirements are part of the hypothesis. Arbitrary finite holomorphic automorphisms are not being classified.

**Theorem.** Let \(K\) be the kernel of the character of \(G\) on \(\eta\). Then \(K\) acts trivially on \(Y\) and by translations on \(E\). With \(E'=E/K\),

\[
U:=(Y\times E)/G
\cong (Y\times E')/\mu_m,
\qquad m\in\{2,3,4,6\},
\tag{2}
\]

where \(Y\) has type \(A_{m-1}\), and the remaining cyclic group acts freely on \(Y\). In its Gibbons–Hawking description, the \(m\) monopoles form one regular planar \(m\)-gon. In particular, \([\omega_Y]=0\).

The projection \(U\to Y/\mu_m\) is a holomorphic elliptic bundle, locally a product, with fiber \(E'\). If a product Kähler form on \(U\) represents an integral class, all these fibers have the same positive integral area \(h\). With the usual integral normalization of the second Chern form,

\[
\boxed{\int_U c_2(TU,g_U)\wedge\omega_U
=\left(1-\frac1{m^2}\right)h.}
\tag{3}
\]

Thus the model has Chern cost at least \(3/4\), independent of the order of the original translation subgroup. A verified budget of at most \(12\) gives \(h\le16\).

## When the zero-invariant hypothesis is automatic

Suppose a sufficiently large, invariant truncated tube \((Y_R\times E)/G\) embeds orientation-preservingly into a compact Kähler threefold \(X\) with \(H^2(X,\mathbf R)=\mathbf R H\) and \(H^3=d>0\). Assume the period of \(H\) on the covered elliptic slices is positive. Holomorphicity of the tube embedding is sufficient for this positivity.

The ALE end is a spherical space form. Hence \(H_c^2(Y,\mathbf R)\to H^2(Y,\mathbf R)\) is an equivariant isomorphism, and its intersection form is negative definite. If a nonzero invariant class existed, choose an invariant compactly supported closed two-form \(\phi\) representing it, with support inside \(Y_R\). Its vertical pullback descends to the quotient tube and extends by zero to a class \(\alpha\in H^2(X,\mathbf R)\). Writing \(e>0\) for the covered elliptic period, fiber integration gives

\[
\int_X\alpha^2H
=\frac{e}{|G|}\int_Y\phi^2<0.
\tag{4}
\]

The vertical component of the pulled-back \(H\) contributes zero by dimension; \(H^1(Y)=0\) removes mixed Künneth components. But \(\alpha=aH\), so the same expression is \(a^2d\ge0\). This proves (1). Since \([\omega_Y]\) is invariant, it also proves its vanishing.

This is a transfer argument for an actual closed tube with a compactly supported transverse class. It does not create such a tube from a local open patch of a collapsed limit.

## Geometric input

The required ALE facts have precise sources:

* Kronheimer's classification says that a hyperkähler ALE four-manifold has the topology of an ADE resolution, and its three Kähler periods do not vanish simultaneously on any root. The original sources are [the construction](https://doi.org/10.4310/jdg/1214443066) and [the classification](https://doi.org/10.4310/jdg/1214443067); an explicit accessible formulation is [Yan, Theorem 2.4](https://link.springer.com/article/10.1007/s00208-024-02944-3). In particular these manifolds are simply connected.
* [Wright, *Quotients of gravitational instantons*, Theorem A](https://arxiv.org/pdf/1102.2442#page=1) classifies a nonflat, nonsimply-connected Ricci-flat anti-self-dual ALE four-manifold as a cyclic isometric quotient of a Gibbons–Hawking space. The cyclic action permutes its monopoles freely.
* Wright's §7, especially Corollary 1 and §7.2, supplies the isometry facts used below. With more than two monopoles, the connected triholomorphic group is the Gibbons–Hawking circle. A finite-order isometry sends its generator \(T\) to \(\pm T\); a fixed-point-free isometry must have the plus sign. For Eguchi–Hanson, the triholomorphic group is \(SO(3)\), acting faithfully on its distinguished round two-sphere, and every nontrivial free finite isometry group has order two.

A finite free isometric quotient used here is complete, Ricci-flat, has Euclidean volume growth, and has finite \(L^2\) curvature. The [Bando–Kasue–Nakajima ALE theorem](https://doi.org/10.1007/BF01389045) supplies the ALE end for the quotient before applying Wright. Thus the quotient's end hypothesis is not merely inferred from a formal group action at infinity.

## Reduction to a cyclic action on an A-type space

Let \(a:G\to\mathbf C^*\) denote the action on \(\eta\), let \(K=\ker a\), and let \(m=|a(G)|\). Finite automorphisms of an elliptic curve have linear parts of orders \(1,2,3,4,6\). Preservation of the product volume form implies that the action on \(\Omega_Y\) is \(a^{-1}\); therefore every element of \(K\) is triholomorphic on \(Y\).

We first have \(m>1\). Otherwise \(G\) fixes all three hyperkähler period classes. At least one is nonzero by Kronheimer's root-period condition, contradicting (1).

The projection \(G\to\operatorname{Aut}(E)\) is injective. Indeed, its kernel acts freely and triholomorphically on \(Y\). A nontrivial such quotient would again be hyperkähler ALE and would have nontrivial fundamental group, contradicting the topology in Kronheimer's classification.

Choose \(g\in G\) whose elliptic linear part generates \(a(G)\). Its elliptic automorphism has a fixed point and, after taking that point as origin, has order exactly \(m\). Injectivity of the projection gives \(\operatorname{ord}(g)=m\). Every nonidentity power of its elliptic action has a fixed point. Freeness on \(Y\times E\) therefore forces \(\langle g\rangle\) to act freely on \(Y\).

Wright now makes \(Y\) a Gibbons–Hawking space. Write \(N\ge2\) for its number of monopoles, so \(b_2(Y)=N-1\). The free cyclic action gives \(m\mid N\).

Suppose first \(N>2\). Every element outside \(K\) has a fixed point on \(E\), hence acts freely on \(Y\), and therefore preserves \(T\). For \(k\in K\), both \(g\) and \(gk\) preserve \(T\), so \(k\) does also. Wright's moment-map calculation gives the induced differential on \(\mathbf R^3\) as \(\pm\rho(k)\), where \(\rho(k)\) is its action on the three parallel two-forms. Here the sign is positive and \(\rho(k)=1\). Centering the monopole set at its center of mass eliminates translations, so \(k\) acts trivially on \(\mathbf R^3\). Such an isometry is a constant Gibbons–Hawking circle rotation. In particular, \(K\) acts trivially on \(H^2(Y)\).

Thus (1) says \(H^2(Y)^{\langle g\rangle}=0\). Transfer and Euler characteristic for the free quotient give

\[
b_2(Y/\langle g\rangle)=\frac Nm-1=0,
\]

so \(N=m\). If \(N=2\), Wright's Eguchi–Hanson assertion instead gives \(m=2\) immediately. In all cases,

\[
N=m\in\{2,3,4,6\}.
\tag{5}
\]

The monopole set is a single orbit of a rotation of order \(m\). Its center-of-mass normalization puts it in the plane perpendicular to the rotation axis, giving the stated regular polygon. The chosen \(I\) is the invariant complex structure determined by that axis; the monopoles have equal height, so its Kähler periods vanish, consistently with (1).

## The translation subgroup has no transverse action

The preceding paragraph proves only that \(K\) lies in the circle when \(m>2\). Removing its remaining possible action is essential for both the integral cost and the moving-curve conclusion.

For \(m>2\), let \(K_0\) be the kernel of the action of \(K\) on \(Y\). It is a normal group of pure translations on \(E\); divide by it first and write \(E_0=E/K_0\). The remaining \(K'=K/K_0\) is a cyclic subgroup of the Gibbons–Hawking circle, of order \(k\), and acts faithfully by translations on \(E_0\).

The isometry \(g\) preserves \(T\), so it commutes with this circle action. Thus it centralizes \(K'\) as a group after quotienting by \(K_0\). On the elliptic factor its linear part is a primitive \(m\)-th root \(a\), and conjugation sends a translation by \(t\) to translation by \(at\). Consequently \(K'\subset\ker(a-1:E_0\to E_0)\), and

\[
k\mid
\begin{cases}
3,&m=3,\\
2,&m=4,\\
1,&m=6.
\end{cases}
\tag{6}
\]

These kernel orders are \(|a-1|^2\), the determinant of the induced endomorphism on the elliptic lattice.

The origin in \(\mathbf R^3\) is not a monopole. On its circle fiber, the free order-\(m\) element \(g\) acts by a primitive \(m\)-th root rotation, while \(K'\) supplies all \(k\)-th root rotations. If \(\gcd(k,m)>1\), some \(g^r k'\), with \(0<r<m\), acts identically on that circle. Its elliptic linear part \(a^r\ne1\) has a fixed point. It would fix a point of the product, a contradiction. Hence \(\gcd(k,m)=1\); together with (6), this forces \(k=1\).

For \(m=2\), use the Eguchi–Hanson sphere \(S\). Every element outside \(K\) acts freely on \(Y\), so its restriction to \(S\) is the antipodal isometry: a free finite action on this sphere has order two. Both \(g\) and \(gk\) restrict to that same antipodal map. Therefore each \(k\in K\) acts trivially on \(S\). The triholomorphic \(SO(3)\) action on \(S\) is faithful, so \(k\) acts trivially on \(Y\).

This proves that \(K\) is entirely a group of pure elliptic translations and justifies the isomorphism (2). The residual \(\mu_m\) has not been discarded. In particular, the other projection \(U\to E'/\mu_m\) retains its multiple fibers. Its sphere-orbifold signatures are respectively \((2,2,2,2)\), \((3,3,3)\), \((2,4,4)\), and \((2,3,6)\).

## Integral elliptic area and Chern cost

Because \(\mu_m\) acts freely on \(Y\), the projection

\[
p:U\longrightarrow Y/\mu_m
\tag{7}
\]

has compact fibers \(C_y\cong E'\), each with trivial holomorphic normal bundle in a local product chart. This is a different projection from the orbifold ALE fibration in the preceding paragraph. The fibers in (7) cover \(U\), and are homologous along paths in its connected base.

Let \([\omega_U]\) be integral, and put

\[
h=\int_{C_y}\omega_U\in\mathbf Z_{>0}.
\tag{8}
\]

On the original cover, the elliptic period is \(|K|h\). Thus an arbitrarily large translation subgroup multiplies the covered area by exactly the denominator it contributes to the quotient. It cannot make the integral model cost arbitrarily small.

For the Chern-form calculation, \(c_2\) has the normalization representing the integral second Chern class on compact manifolds. The ALE Gauss–Bonnet boundary term, used explicitly in [Wright, §8](https://arxiv.org/pdf/1102.2442#page=19), gives

\[
\int_Y c_2(TY,g_Y)
=\chi(Y)-\frac1{|\Gamma_\infty|}
=m-\frac1m.
\tag{9}
\]

For the product connection, \(c_2(T(Y\times E'))=\operatorname{pr}_Y^*c_2(TY)\). Its product with the transverse Kähler form vanishes by degree, leaving only the elliptic area. Dividing by the residual covering degree \(m\) proves (3).

| \(m\) | Transverse type | Cost per integral fiber degree | Largest \(h\) allowed by cost \(\le12\) |
| --- | --- | --- | --- |
| 2 | \(A_1\) | \(3/4\) | 16 |
| 3 | \(A_2\) | \(8/9\) | 13 |
| 4 | \(A_3\) | \(15/16\) | 12 |
| 6 | \(A_5\) | \(35/36\) | 12 |

The integral in (3) is a noncompact differential-form integral, including its ALE boundary contribution. It is not asserted to be an integral characteristic number.

## A precise way to obtain the budget from compact metrics

The model calculation alone does not bound an arbitrary compact threefold. One sufficient limiting hypothesis is the following. Let \((X_i,H_i)\) be compact Ricci-flat Kähler threefolds with \(c_2(X_i)H_i=12\), and use the polarization-scale metrics \(g_{H_i}\), with \([\omega_{H_i}]=c_1(H_i)\). Assume embeddings on an exhaustion of the fixed model \(U\), and positive scales \(\lambda_i\), such that

\[
\Phi_i^*(\lambda_i^{-1}g_{H_i},J_i,\lambda_i^{-1}\omega_{H_i})
\longrightarrow(g_U,J_U,\omega_U)
\quad\text{smoothly on every compact subset.}
\tag{10}
\]

In this paragraph the limit form need not be integral. Fix a fiber \(C\subset U\), of area \(a>0\), and set

\[
h_i=\int_{\Phi_i(C)}c_1(H_i)
=\lambda_i(a+o(1))\in\mathbf Z_{>0}
\tag{11}
\]

for all sufficiently large \(i\). The positivity follows from (10), even when \(\Phi_i(C)\) is only a smooth real surface.

Let \(U_R\) be a compact exhaustion containing \(C\), and put \(A_R=\int_{U_R}c_2(g_U)\wedge\omega_U\). The Ricci-flat Chern–Weil density \(c_2(g_{H_i})\wedge\omega_{H_i}\) is nonnegative and has total mass \(12\). Smooth convergence and invariance of the connection under constant metric rescaling imply

\[
12\ge\lambda_i(A_R+o(1)).
\tag{12}
\]

For fixed large \(R\), \(A_R>0\), so \(\lambda_i\) is bounded above. Equation (11) bounds it away from zero. Passing to a subsequence gives \(\lambda_i\to\lambda>0\) and an eventually constant integer \(h_i=h=\lambda a\). Since \(A_R\uparrow(1-m^{-2})a\), taking first \(i\to\infty\), then \(R\to\infty\), yields

\[
\left(1-\frac1{m^2}\right)h\le12.
\tag{13}
\]

The same argument on every subsequence proves that the integer bounds in the table hold for all sufficiently large \(i\). This is a concrete curvature-budget passage for a specified closed model, not an assertion that (10) follows from diameter escape.

## Holomorphic realization gives covering curves

Smooth embeddings in (10) transport integral periods but do not turn the image of \(C\) into a holomorphic curve. Add the hypothesis that, for large \(i\), the model contains an open set of the base in (7) whose complete elliptic fibers are embedded holomorphically in \(X_i\), with the same transported class used in (11). A holomorphic embedding of a suitable truncated product quotient is sufficient.

Those compact curves form a two-dimensional local analytic family, all of degree \(h_i\), whose union contains an analytic open subset of \(X_i\). They have Hilbert polynomial \(h_i t\), since their genus is one. A projective Hilbert component containing this local family has proper evaluation image containing that open subset; hence its evaluation is dominant. Smooth genus-one fibers form a nonempty open part of the component. Consequently a very general point of \(X_i\) lies on a smooth elliptic curve \(C_i\) of degree \(h_i\), and

\[
\varepsilon(H_i;x)\le h_i\le16
\quad\text{for very general }x.
\tag{14}
\]

Using the previously established jet/Seshadri relation in [the mobility note](primitive-seshadri-mobility.md), this gives \(k_0\le17\). The earlier uniform-defect bound with threshold 17 then bounds the primitive degree within this conditional model class.

The pure-translation conclusion is crucial here. A low-degree special elliptic slice in an arbitrary finite quotient can have nontrivial normal monodromy and need not move. In the classified metric model, the action left after removing pure translations is free on \(Y\), so (7) supplies a full local family with trivial normal bundle and the same degree. No silent descent of one special transverse class is used.

An exact isometric product open set in a compact Ricci-flat threefold of irreducible holonomy would itself raise a splitting obstruction. The application above instead separates a limiting metric budget from a holomorphic realization of the curves; it does not postulate an exact product metric inside a compact strict Calabi–Yau threefold.

## Remaining gap

The new result eliminates arbitrarily small curvature cost caused solely by translations in this closed finite-product model, and it identifies a conditional route to moving elliptic curves of degree at most 16. What remains unproved is that every relevant unbounded-curvature collapse admits a closed ALE quotient exhaustion of the form (10), together with holomorphic realization of its elliptic fibers. Open strata, varying ALE families, more general monodromy, and smooth convergence without holomorphic curve persistence remain outside the conclusion.

## HYM boundary and curve incidence

Three restrictions apply to attempts to obtain moving curves from the HYM compactification. They do not establish or exclude the required incidence theorem for \(T_X\).

First, elementary modification by a quotient supported in dimension at most one cannot preserve the tangent bundle's full Chern data. Indeed, let

\[
0\longrightarrow F\longrightarrow E\longrightarrow Q\longrightarrow0,
\qquad c_1(E)=0,\qquad \dim\operatorname{Supp}Q\le1
\]

on a smooth projective Calabi–Yau threefold. Write \([Q]_1\) for the effective curve cycle whose multiplicities are the generic lengths of \(Q\). Chern-character additivity gives

\[
c_2(F)=c_2(E)+[Q]_1.
\]

Since \(\operatorname{ch}_0(Q)=\operatorname{ch}_1(Q)=0\) and \(c_1(X)=0\), Riemann–Roch gives \(\chi(Q)=\int_X\operatorname{ch}_3(Q)\). Thus

\[
\deg c_3(F)=\deg c_3(E)-2\chi(Q).
\]

If \(c_2(F)=c_2(E)\) numerically, positivity against \(H\) forces \([Q]_1=0\), so \(Q\) is zero-dimensional. Equality of the third Chern numbers then forces \(\operatorname{length}(Q)=0\). The same monotonicity excludes a nontrivial sequence of these kernel modifications starting at \(T_X\) and returning to its full Chern data. This construction therefore requires a residual sheaf with smaller second Chern class and a curve quotient supplied separately.

Second, the explicit construction in [Wu–Yau, Theorem 2](https://arxiv.org/pdf/1405.5676#page=10) produces rank-\(r\) stable reflexive sheaves with

\[
c_1(E)=0,\qquad c_2(E)=nD^2,\qquad c_3(E)=2nD^3,
\qquad n\ge r,
\]

where \(D\) is very ample. In the present Picard-rank-one setting, write \(D\equiv mH\), \(m\in\mathbf Z_{>0}\), and \(d=H^3\). Matching \(c_2(E)H=12\) would imply

\[
12=nm^2d,\qquad c_3(E)=24m.
\]

For a strict Calabi–Yau threefold with \(h^{1,1}=1\),

\[
c_3(T_X)=2\bigl(1-h^{2,1}(X)\bigr)\le2,
\]

so the third Chern number already excludes the tangent topological data. Independently, rank three implies \(d\le4\), whereas Riemann–Roch gives \(\chi(\mathcal O_X(H))=d/6+1\), hence \(d\in6\mathbf Z_{>0}\). Wu–Yau's [Theorem 1](https://arxiv.org/pdf/1405.5676#page=7) instead assumes a suitable existing curve and constructs a stable reflexive deformation; it does not supply the missing curve incidence.

Third, an actual singular HYM boundary can have no codimension-two defect cycle. [Chen, Theorem 4.1(1–2)](https://arxiv.org/pdf/2606.25110#page=25), constructs a flat family on \(\mathbf P^3\times\Delta\) whose noncentral fibers are stable rank-two vector bundles and whose central fiber \(\mathcal C\) satisfies

\[
\mathcal C^{**}/\mathcal C\cong\mathcal O_{\{p_1,p_2\}}
\]

for two distinct points. The associated HYM connections have a subsequential Uhlenbeck limit satisfying

\[
\mathcal E_\infty\cong\mathcal C^{**},\qquad
Z_b=0,\qquad
\operatorname{Sing}(A_\infty)=\{p_1,p_2\}.
\]

The identification and vanishing of \(Z_b\) are proved in [Proposition 4.3](https://arxiv.org/pdf/2606.25110#page=30).

Choosing the Fubini–Study metric and pulling this degeneration back by \(PU(4)\) gives a further consequence: the two singular points sweep \(\mathbf P^3\), while the HYM condition, topological data, and equality \(Z_b=0\) are preserved. Thus even dominance of the universal boundary singular locus does not imply dominance of nonzero curve-defect supports. This deduction concerns rank two on \(\mathbf P^3\), outside the Calabi–Yau tangent-bundle setting. The incidence needed here must specifically involve the supports of nonzero codimension-two defect cycles.
