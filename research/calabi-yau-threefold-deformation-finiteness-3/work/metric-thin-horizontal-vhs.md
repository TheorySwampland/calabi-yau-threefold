# Horizontal Calabi Yau variation entirely in a thin period region

Date: 2026-11-01. Status: an explicit Hodge-theoretic construction and a geometric strengthening, awaiting independent review. These are proper subfamilies, not entire deformation classes.

## Result

The [continuous thin-end example](metric-period-thin-part.md) can be strengthened to genuine horizontal integral variations of Hodge structure on algebraic bases. At a fixed rank and congruence level, their whole images under the Weil–Hodge projection to Siegel space can be arbitrarily thin. There are also actual smooth projective strict CY threefold families with this property.

The construction fixes an elliptic curve near its cusp while varying a K3 surface. It therefore leaves out complex deformation directions. The generic monodromy is proper in the full symplectic group. These qualifications are essential: the result disproves thickness conclusions based only on nonconstancy, horizontality, integrality, quasi-projectivity and geometric origin, but not a thickness theorem for full locally complete CY deformation spaces with additional monodromy hypotheses.

## A fixed unimodular K3 variation

Write the K3 lattice as an orthogonal direct sum

\[
\Lambda_{\rm K3}=U^3\oplus E_8(-1)^2=M\oplus T,
\quad M=U\oplus E_8(-1),\quad T=U^2\oplus E_8(-1).
\tag{1}
\]

Both summands are unimodular; \(T\) has signature \((2,10)\). Choose a chamber and an integral ample polarization in \(M\). A suitable smooth connected quasi-projective finite-level base \(S\) carries a family of \(M\)-polarized K3 surfaces with

\[
R^2 f_*\mathbf Z=M_S\oplus\mathbb T_{\mathbf Z},
\qquad h(\mathbb T)=(1,10,1),\qquad \dim S=10.
\tag{2}
\]

Its period map has rank ten. For precise moduli conventions use [Alexeev–Engel, arXiv:2505.22557v4, Theorem 4.7, Corollary 4.8, Lemma 4.16 and Theorem 4.22](https://arxiv.org/html/2505.22557v4): the unimodular lattice in (1) is explicitly among those for which their small cones coincide with Weyl chambers. This avoids the general chamber-definition issue corrected in that paper. Finite-level algebraic moduli and the removal of automorphisms are supplied by [Rizov, arXiv:math/0506120v2, Theorem 6.1.2 and Lemma 6.1.3](https://arxiv.org/pdf/math/0506120v2). A nonempty smooth quasi-projective open chart of the ample locus suffices.

Use the sign of the intersection pairing for which the Weil–Hodge form is positive. At every \(s\in S\), its real matrix \(G_s\) on \(T_{\mathbf Z}\) has

\[
\det G_s=1.
\tag{3}
\]

Indeed, the polarizing pairing is unimodular and the Weil operator has determinant one. Minkowski's convex-body theorem applied to the unit ball therefore gives an integral nonzero vector \(v_s\) satisfying

\[
\|v_s\|_s^2\le C_{12},
\qquad C_{12}=4\operatorname{Vol}(B^{12}_1)^{-1/6}.
\tag{4}
\]

The vector may vary with \(s\). No common short vector or bounded marking is asserted.

## The tensor variation

For \(t\ge1\), fix

\[
E_t=\mathbf C/(\mathbf Z+it\mathbf Z).
\]

Its principal weight-one Hodge metric has matrix \(\operatorname{diag}(t,t^{-1})\) in a suitable fixed integral cohomology basis. Thus there is a primitive class \(a\in H^1(E_t,\mathbf Z)\) with \(\|a\|_t^2=t^{-1}\). Consider the integral variation

\[
\mathbb V_t=H^1(E_t,\mathbf Z)\otimes\mathbb T_{\mathbf Z}.
\tag{5}
\]

It is polarized by a unimodular alternating form, has Hodge numbers \((1,11,11,1)\), and varies nontrivially with period-image dimension ten. Tensor products preserve Griffiths transversality. Moreover (5) is an integral geometric direct summand of the middle cohomology of \(E_t\times f\). It lies in primitive cohomology for a product polarization whose K3 class lies in \(M\), since \(T\perp M\).

The Weil–Hodge metric is the tensor product metric. Combining (4) with the short elliptic class gives, at every point of the base,

\[
0\ne w_s=a\otimes v_s\in(\mathbb V_t)_{\mathbf Z,s},
\qquad \|w_s\|^2\le C_{12}/t.
\tag{6}
\]

This is uniform over the entire algebraic family, not merely over a small analytic chart.

## A short vector gives small injectivity radius

Let \((\Lambda,Q)\) be any unimodular symplectic lattice of rank \(2g\), let \(\Gamma(m)\subset\operatorname{Sp}(\Lambda)\) be a fixed torsion-free principal congruence subgroup, \(m\ge3\), and put

\[
X_g=\operatorname{Sp}_{2g}(\mathbf R)/U(g).
\]

For the compatible positive form \(G\) represented by \(x\in X_g\), and \(0\ne w\in\Lambda\), consider

\[
u_w(z)=z+mQ(z,w)w.
\tag{7}
\]

This is a nonidentity integral symplectic transformation in \(\Gamma(m)\). Its infinitesimal generator \(A=mw\otimes Q(-,w)\) satisfies \(A^2=0\) and

\[
\|A\|_{G,\mathrm{HS}}=m\|w\|_G^2.
\]

The orbit path \(r\mapsto\exp(rA)x\) has constant speed bounded by a fixed multiple of this norm, for any fixed normalization of the invariant metric on \(X_g\). Consequently

\[
\operatorname{inj}_{\Gamma(m)\backslash X_g}([x])
\le\tfrac12 d(x,u_wx)
\le c_gm\|w\|_G^2.
\tag{8}
\]

After a finite level cover of \(S\), the monodromy of (5) lies in \(\Gamma(m)\). Its rank is fixed, with \(g=12\). Equations (6)–(8) show that the entire Weil–Hodge projection of its period image has injectivity radius at most \(c_{12}mC_{12}/t\). Thus, for every \(\epsilon>0\), choosing \(t\) sufficiently large gives a nonconstant global horizontal integral CY-type VHS whose whole projected image lies in the \(\epsilon\)-thin part at this fixed rank and level.

The projection used here is the generally nonholomorphic projection from the weight-three period domain to its compatible Weil–Hodge complex structure in \(X_g\). No holomorphicity of that projection is used. The original period map remains holomorphic and horizontal.

## An actual strict CY threefold subfamily

The same short vector occurs in the full middle-cohomology lattice of a strict CY threefold. Take the K3 family with non-symplectic involution \(\iota\) having invariant lattice \(M\) in (1). Its invariants are \((r,a,\delta)=(10,0,0)\), and its fixed locus is a genus-six curve together with five rational curves. Existence and the quotient construction are recorded in [Yoshikawa, *Calabi–Yau threefolds of Borcea–Voisin, analytic torsion, and Borcherds products*, §§3.1–3.3](https://www.numdam.org/item/AST_2009__328__355_0.pdf#page=7).

The integral splitting \(\Lambda_{\rm K3}=M\oplus T\) makes \(\mathrm{id}_M\oplus(-\mathrm{id}_T)\) a monodromy-invariant integral Hodge isometry fixing the chosen ample class. Global Torelli realizes it uniquely as an involution on each fiber; uniqueness makes these involutions glue over the fine level base. The relative fixed locus is smooth in characteristic zero, so the relative blowup and quotient construction applies.

Let \(P=E_t\times S_s\), blow up its disjoint fixed curves, and take the smooth quotient:

\[
b:B=\operatorname{Bl}_{E_t[2]\times S_s^\iota}P\longrightarrow P,
\qquad q:B\longrightarrow X_{t,s}=B/\langle(-1,\iota)\rangle.
\tag{9}
\]

The map \(q\) has degree two. This is the projective crepant resolution of the original quotient. The invariant product volume form descends without a zero or pole; hence \(K_X\simeq\mathcal O_X\). Blowup preserves \(H^j(\mathcal O)\), while the involution acts by minus one on \(H^1(E_t,\mathcal O)\) and \(H^2(S_s,\mathcal O)\). Taking invariants gives \(H^1(X,\mathcal O)=H^2(X,\mathcal O)=0\). Relative blowup and quotient over a suitable level base give a smooth projective family.

There is an integral correspondence on free cohomology

\[
j=q_*b^*:H^1(E_t,\mathbf Z)\otimes T
\longrightarrow H^3(X_{t,s},\mathbf Z)/\mathrm{tors}.
\tag{10}
\]

The tensor summand is invariant under the involution. The pull-push identity gives \(q^*j=2b^*\) on it, so \(j\) is injective. Projection formula then gives

\[
Q_X(jv,jw)=2Q_{\mathbb V_t}(v,w).
\tag{11}
\]

These correspondences preserve Hodge decomposition, so their Weil–Hodge metrics satisfy the same scaling:

\[
\|j(a\otimes v_s)\|_X^2
=2\|a\|_t^2\|v_s\|_s^2\le2C_{12}/t.
\tag{12}
\]

No unspecified rational denominator is needed. The nonzero vector in (12) lies in the actual integral free middle-cohomology lattice, whose cup product is unimodular. The BV Hodge formula gives \(h^{1,1}=h^{2,1}=35\); see [Artebani–Boissière–Sarti, §3, Theorem 3.1 and the following formula](https://sarti.pages.math.cnrs.fr/home/ABS_BV_mirrors_BHCR_arxiv.pdf#page=5). Thus now \(g=36\) is fixed. Taking a finite level cover for the full \(H^3\) local system and applying (8) proves uniform \(\epsilon\)-thinness of the entire period projection of this actual strict-CY family, for sufficiently large \(t\).

## What this does and does not exclude

The fixed-\(E_t\) family has dimension ten, while a full deformation space of \(X_{t,s}\) has dimension thirty-five. It is therefore not locally complete. Its middle-cohomology variation contains the proper tensor subsystem (10), so full symplectic generic monodromy is also absent. Already in (5), the monodromy preserves the rational Lagrangian \(a\otimes T_{\mathbf Q}\); its Levi action can nevertheless be large, so it need not be virtually unipotent. This is consistent with the [global period-escape exclusions](metric-period-escape.md).

Allowing the elliptic factor to vary connects these subfamilies inside the larger BV construction. The target thick-representative selector optimizes over the whole deformation class, so it may vary both the elliptic factor and directions outside the BV locus. The result does not say that the full deformation class stays thin and is not a counterexample to that selector or to deformation finiteness. It also concerns the Weil–Hodge/Siegel injectivity radius, not the normalized Ricci-flat diameter of a fiber.

Thus horizontal integral VHS, algebraic positive-dimensional variation, and even actual strict CY fibers do not by themselves force a period-thick point in every family. A proposed theorem must use an additional global premise such as local completeness of the full deformation family, an appropriate generic monodromy condition, or geometric information that rules out a fixed thin factor. Whether those stronger premises give a uniform period-thick point, and whether that would imply metric thickness, remain unresolved.
