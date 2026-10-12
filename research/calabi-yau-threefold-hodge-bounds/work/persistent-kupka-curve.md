# Persistent Kupka curve

## Status

The residual foliation must have a singular curve that is Kupka at its general point. This follows from the negative-twist cohomology vanishing, a global Koszul class, and the classification of generic canonical codimension-two singularities. The conclusion allows nonreduced transverse singular schemes, including saddle-nodes.

Two further conditional conclusions are proved below. If every generic point of the pure singular curve is Kupka, the Euler identity becomes a comparison of two punctual lengths. If a connected component of the pure singular scheme is smooth and reduced and is generically Kupka, it is everywhere Kupka and elliptic. Neither conclusion makes a nonsimple or nonreduced connected component everywhere Kupka without an additional argument.

[Persistent curve decomposition](persistent-curve-decomposition.md) now uses the generic support of this same class to prove \(\chi(\mathcal O_C)\le c_2(X)H-1\) without requiring every component to be generically Kupka. [Derived defect comparison](derived-defect-comparison.md) shows why a local comparison of the punctual lengths does not follow: canonical germs can have fixed reduced pure curve, arbitrarily large \(\lambda\), and \(Q=0\).

These are derived results, pending independent review. This note combines the persistent-singularity and Bott-local-cohomology arguments; it does not change their earlier source notes.

## Setting

Let \(X\) be a smooth simply connected projective threefold with \(K_X\simeq\mathcal O_X\). Let \(\mathcal F\) be a saturated codimension-one foliation with canonical singularities, defined by

\[
\omega\in H^0(X,\Omega_X^1\otimes N),
\qquad N=\mathcal O_X(kD),\quad k>0,
\]

where \(D\) is nonzero nef, \(\nu(D)=1\), \(\kappa(D)=-\infty\), and \(c_2(X)D=0\). The defining section has no divisorial zero. Write its singular scheme as \(Z\), and separate its zero-dimensional part:

\[
0\longrightarrow T\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_C\longrightarrow0,
\qquad \lambda=\operatorname{length}T.
\]

Here \(C\) is the pure one-dimensional scheme, possibly initially empty. It is Cohen–Macaulay, and it need not be reduced or locally a complete intersection. Write \(\Sigma=|C|\).

The inputs from [Foliation Chern defect](foliation-chern-defect.md) and [Negative twist and Bott obstruction](nef-extension-bott.md) are

\[
N[C]=0,
\qquad
e(X)=-2\chi(\mathcal O_C)-\lambda,
\qquad
H^q(X,N^m)=0\quad(m\ne0).
\tag{1}
\]

Only \(H^1(X,N^{-1})=0\) and \(c_1(N)\ne0\) are needed for the existence argument. The full vanishings are useful when expressing the same class in local cohomology.

## Koszul class

Consider the wedge Koszul complex of the twisted one-form:

\[
\mathcal K(\omega):\quad
\mathcal O_X
\xrightarrow{\wedge\omega}\Omega_X^1\otimes N
\xrightarrow{\wedge\omega}\Omega_X^2\otimes N^2
\xrightarrow{\wedge\omega}N^3.
\tag{2}
\]

The terms have degrees zero through three. Since the zero scheme has codimension at least two, grade sensitivity and Koszul duality give

\[
\mathcal H^2(\mathcal K(\omega))
\simeq\mathcal E xt^2(\mathcal O_Z,\mathcal O_X)
\simeq\mathcal E xt^2(\mathcal O_C,\mathcal O_X)
\simeq\omega_C.
\tag{3}
\]

For completeness, dualize the contraction Koszul complex of the section of \(E=\Omega_X^1\otimes N\). Its degree-zero homology is \(\mathcal O_Z\), and any other homology is supported in codimension at least two. Its sheaf Ext groups in degrees zero and one vanish, so the dual complex in degree two computes \(\mathcal E xt^2(\mathcal O_Z,\mathcal O_X)\). The middle isomorphism in (3) follows because a zero-dimensional sheaf on a smooth threefold has no sheaf Ext in degree two. The last is adjunction for the Cohen–Macaulay curve and \(K_X\simeq\mathcal O_X\).

The dualizing sheaf \(\omega_C\) is Cohen–Macaulay and pure of dimension one. In particular, it has no nonzero subsheaf supported at finitely many points. This purity holds even when \(Z\) has isolated or embedded points.

Locally trivialize \(N\) and differentiate the resulting ordinary defining form. Integrability gives \(\omega\wedge d\omega=0\). Upon changing the trivialization, the extra derivative term is divisible by \(\omega\), so its Koszul class vanishes. Consequently the local classes glue to

\[
\sigma=[d\omega]\in
H^0\!\left(X,\mathcal H^2(\mathcal K(\omega))\otimes N^{-1}\right)
=H^0(C,\omega_C\otimes N^{-1}|_C).
\tag{4}
\]

This is the persistent-singularity class of [Massri–Molinuevo–Quallbrunn, Definition 3.3 and Remark 3.2](https://arxiv.org/pdf/1909.00724), pp. 8–9 of the cited version. Their conormal line bundle \(L\) is \(N^{-1}\). Its annihilator is the ideal of persistent singularities.

Their [Proposition 3.8](https://arxiv.org/pdf/1909.00724) says that \(H^1(X,L)=0\) and absence of persistent singularities force \(c_1(L)=0\). Applying its contrapositive yields

\[
\sigma\ne0.
\tag{5}
\]

By purity, (5) implies that \(C\) is nonempty and that \(\sigma\) is nonzero at the generic point of some irreducible curve. Neither an isolated point nor a punctual embedded component can alone support this obstruction.

## Generic canonical singularity

At a general point of a canonical codimension-two singular component, the foliation is locally the pullback under a submersion of a canonical foliation germ on a smooth surface. This is [Loray–Pereira–Touzet, Proposition 3.5](https://arxiv.org/pdf/1107.1538), pp. 7–8. Their Proposition 3.3, p. 6, classifies the transverse surface germ. These propositions require canonicity; they do not require numerical triviality of \(K_{\mathcal F}\).

Thus, in suitable coordinates at a general curve point, a local defining form has the form

\[
\omega=A(x,y)\,dx+B(x,y)\,dy,
\qquad
d\omega=\delta(x,y)\,dx\wedge dy,
\qquad
\delta=B_x-A_y.
\tag{6}
\]

The transverse vector field \(B\partial_x-A\partial_y\) has trace \(\delta(0)\). A Kupka point is precisely a zero of \(\omega\) with \(d\omega\ne0\).

The canonical surface classification has the following relevant dichotomy:

* If the trace is nonzero, the curve is generically Kupka. This includes canonical saddle-nodes with zero determinant.
* If the trace is zero, the transverse linear part is invertible with opposite eigenvalues. The coefficient ideal is then \((A,B)=(x,y)\), and \(\delta\in(x,y)\).

In the second case write \(\delta=Aq-Bp\) with holomorphic \(p,q\). Then

\[
d\omega=\omega\wedge(p\,dx+q\,dy),
\]

so the Koszul class \(\sigma\) is zero near the general point of that component.

Since (5) is generically nonzero on some curve, that curve must belong to the first case. Therefore

\[
\boxed{\text{At least one singular curve is generically Kupka.}}
\tag{7}
\]

This removes the radical-ideal hypothesis needed by the general existence theorem in Massri–Molinuevo–Quallbrunn, Theorem 3.15, for the present canonical setting. It does not make the entire singular scheme radical.

## Bott local cohomology

The earlier Bott construction on \(U=X\setminus\Sigma\) gives a nonzero class

\[
b_{\mathcal F}\in H^1(U,N^{-1})
\simeq H^2_\Sigma(X,N^{-1}),
\tag{8}
\]

where the isomorphism uses (1). The construction and its holomorphic-division extension criterion are [Brunella–Perrone, Section 2, Lemma 2.1](https://doi.org/10.5565/PUBLMAT_55211_02), pp. 298–300; the global nonvanishing is recorded in [Negative twist and Bott obstruction](nef-extension-bott.md).

The generic calculation (6) makes the scheme-theoretic support of this obstruction explicit. On the two open sets \(A\ne0\) and \(B\ne0\), use

\[
\beta_A=-\frac\delta A\,dy,
\qquad
\beta_B=\frac\delta B\,dx,
\qquad
d\omega=\beta_A\wedge\omega=\beta_B\wedge\omega.
\]

Their difference is

\[
\beta_B-\beta_A=\frac\delta{AB}\,\omega.
\]

Thus the corresponding local-cohomology class is the generalized fraction

\[
b_{\mathcal F}=\left[\frac\delta{AB}\right]
\in\mathcal H^2_\Sigma(N^{-1})
\tag{9}
\]

in the chosen local frame. Both \(A\) and \(B\) annihilate this class. At these general curve points the actual pure singular-scheme ideal is \(I_C=(A,B)\), including when this ideal is nonreduced.

This annihilation extends globally. Indeed, \(\mathcal H^2_\Sigma(N^{-1})\) has no nonzero subsheaf supported at finitely many points: at a point of the smooth threefold, the depth-three vanishing of local cohomology in degrees below three, together with support composition, gives

\[
\mathcal H^0_{\{p\}}\!\left(\mathcal H^2_\Sigma(N^{-1})\right)=0.
\]

Since the generic canonical product description fails only at finitely many points of each projective singular curve, \(I_C b_{\mathcal F}\) has finite support and must vanish. The change-of-support spectral sequence then identifies the annihilated part as

\[
\mathcal H om\!\left(\mathcal O_C,\mathcal H^2_\Sigma(N^{-1})\right)
\simeq\mathcal E xt^2(\mathcal O_C,N^{-1})
\simeq\omega_C\otimes N^{-1}|_C.
\tag{10}
\]

Here lower local-cohomology sheaves vanish because the support has codimension two. Formula (9) identifies the lift of the Bott class with (4), up to the sign convention for the order of the wedge product. Agreement at the general curve points determines the lift globally by purity.

The ideal in this argument is \(I_C\), not the ideal of its reduction. For example, a transverse saddle-node can be written

\[
\omega=x\,dy-y^{p+1}\,dx,\qquad p\ge1.
\]

Then \(\delta=1+(p+1)y^p\) is a unit and \(I_C=(x,y^{p+1})\). The fraction in (9) has this exact annihilator, up to the harmless sign from \(A=-y^{p+1}\). Replacing it by \((x,y)\) would discard the transverse multiplicity and is false when \(p\ge1\).

## Conditional Euler identity

Suppose every generic associated point of the pure curve \(C\) is Kupka. The generic product description makes \(C\) a local complete intersection there, possibly with nonreduced transverse structure. Since \(\delta\) is a unit, the class \(\sigma\) generates \(\omega_C\otimes N^{-1}\) at every such generic point.

Consequently multiplication by \(\sigma\) gives an exact sequence

\[
0\longrightarrow\mathcal O_C
\xrightarrow{\sigma}\omega_C\otimes N^{-1}|_C
\longrightarrow Q\longrightarrow0,
\tag{11}
\]

where \(Q\) has finite length. The kernel is zero because it has finite support and \(\mathcal O_C\) is pure. Serre duality on the Cohen–Macaulay curve and \(N[C]=0\) give

\[
\chi(\omega_C\otimes N^{-1}|_C)=-\chi(\mathcal O_C).
\]

Taking Euler characteristics in (11), and then using (1), yields

\[
\boxed{
\operatorname{length}Q=-2\chi(\mathcal O_C)\ge0,
\qquad
e(X)=\operatorname{length}Q-\lambda.
}
\tag{12}
\]

This isolates a precise remaining comparison. Under the hypothesis of this subsection, the sign \(e(X)\ge0\) is equivalent to \(\lambda\le\operatorname{length}Q\). No such inequality is proved here. If there is a generic holomorphic-division component, \(\sigma\) vanishes there, so the global injection (11) is unavailable.

## Smooth reduced component

Suppose \(C_0\) is a connected component of the pure singular scheme \(C\), and suppose \(C_0\) is smooth and reduced and is generically Kupka with nondegenerate transverse linear part. “Connected component” here means a component disjoint from the other curve components; a smooth irreducible branch meeting another component is not enough.

The restriction of (4) gives a nonzero section

\[
\sigma_0\in H^0(C_0,\omega_{C_0}\otimes N^{-1}|_{C_0}).
\]

The restriction of \(d\omega\) to the singular scheme is tensorial. At a general Kupka point of \(C_0\), it belongs to the line subbundle \(\det N_{C_0/X}^*\otimes N|_{C_0}\) of \(\Omega_X^2|_{C_0}\otimes N|_{C_0}\). Since \(C_0\) is smooth and reduced, this factorization extends across its finitely many remaining points. Adjunction therefore supplies the reciprocal nonzero section

\[
\tau_0=d\omega|_{C_0}\in
H^0(C_0,\omega_{C_0}^{-1}\otimes N|_{C_0}).
\]

Their product is a holomorphic function on the connected projective smooth curve \(C_0\), nonzero at its general point. Hence it is a nonzero constant. Both sections are nowhere zero. In particular, \(d\omega\) never vanishes on \(C_0\), so every point of \(C_0\) is Kupka.

The generic local expression makes the relation with the transverse Baum–Bott residue visible. Put

\[
J=\det\frac{\partial(A,B)}{\partial(x,y)}\Big|_{C_0}.
\]

At a nondegenerate point, the duality identification sends \(\sigma_0\) to a local coefficient \(\delta/J\), while \(\tau_0\) has coefficient \(\delta\). Their product is, up to the common orientation convention,

\[
\frac{\delta^2}{J}
=\frac{(\operatorname{tr}Dv)^2}{\det Dv},
\qquad v=B\partial_x-A\partial_y.
\]

The product argument needs its nonvanishing, not a positivity assertion about this complex residue.

Since \(N[C_0]=0\), the resulting isomorphism \(\omega_{C_0}\simeq N|_{C_0}\) gives

\[
\boxed{
g(C_0)=1,
\qquad
N|_{C_0}\simeq\mathcal O_{C_0},
\qquad
C_0\text{ is everywhere Kupka}.
}
\tag{13}
\]

The local product description at a Kupka point makes the singular ideal a complete intersection and the foliation tangent sheaf locally free. Thus the punctual sheaf \(T\) has no support on \(C_0\).

This argument does not apply to a nonreduced saddle-node component by replacing it with its reduction. The section \(\sigma\) lives on the full nonreduced curve, whereas a restriction to the reduction need not generate the dualizing line of that reduced curve. Nor does it apply at intersections of different curve components, where dualizing sheaves acquire additional corrections.

## Remaining issue

The unconditional advance is a nonzero pure-curve class whose generic support is Kupka. The Bott and persistent-singularity descriptions identify the same scheme-theoretic obstruction and retain its nonreduced multiplicity.

No argument above forces every generic curve component to be Kupka, smooths the pure singular curve, or compares the punctual lengths in (12). The subsequent decomposition note controls the positive arithmetic contribution even for nonsimple nonreduced curves. The remaining numerical obstruction is the point defect \(\lambda\); neither note establishes a global transverse structure or resolves the Hodge-bound question.
