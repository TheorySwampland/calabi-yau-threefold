# Nonreduced lci vertex cycle descent

Date: 2026-10-16. Status: new deductions pending independent mathematical review. This note extends the spinor structure to an entire nonreduced lci vertex curve and proves strict descent of its weighted curve degree after adding sections. It does not establish that the new vertex remains lci, or that descent can be iterated to a finite vertex.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\operatorname{Pic}(X)=\mathbb Z[H]\), where \(H\) is primitive and very ample. Suppose the complete embedding lies on an actual rank-six quadric whose entire scheme-theoretic vertex intersection is a nonempty pure locally complete-intersection curve \(C\). The curve may be nonreduced, reducible, or disconnected. Put

\[
d=H^3,\qquad c=c_2(X)H,\qquad c\ge2d,
\qquad s=H\cdot[C]>0.
\tag{1}
\]

Here \([C]\) is the fundamental cycle with its generic scheme lengths, not the reduced support. Then

\[
\boxed{d+3s\le48\quad\text{or there is another actual rank-six quadric with }s_{\mathrm{new}}<s.}
\tag{2}
\]

The curve support of the new vertex is contained in \(C_{\mathrm{red}}\), every generic curve weight is nonincreasing, and at least one decreases. One spinor hull of the new quadric is the same globally locally free bundle used for the reconstruction. The new vertex may have isolated or embedded point structure, and its surviving curve need not be lci.

Thus a rank-six quadric minimizing weighted vertex-curve degree among all rank-six containing quadrics cannot have an entire nonempty lci vertex curve with \(d+3s>48\). In the small-degree alternative of (2), \(d\le45\), because \(s\ge1\). This is a conditional structural conclusion, not a bound for all curve vertices.

The inputs are the accepted [integral lci structure argument](integral-lci-curve-vertex-degree-bound.md) and [global-section regeneration lemma](global-section-quadric-regeneration.md). The new point is a strict local colength inequality that detects nilpotent quotient sections even when their reduced-fiber evaluation is zero.

## Structure on the entire lci curve

Write \(i:C\hookrightarrow X\) and \(I=I_C\). At every point, \(I=(a,b)\) is a regular sequence. The local normal-form proof in the [integral lci note](integral-lci-curve-vertex-degree-bound.md#normal-form-at-a-singular-point) uses

\[
\operatorname{gr}_I\mathcal O_X\simeq(\mathcal O_X/I)[U,V]
\tag{3}
\]

and regular-sequence division; it never uses reducedness of \(\mathcal O_C\). It consequently puts the six Plücker entries into \((a,b,0,0,0,0)\) here too. The regular-immersion identity (3) is the standard [Stacks Project regular-immersion lemma](https://stacks.math.columbia.edu/tag/0638).

Both spinor hulls \(E,F\) are therefore rank-two vector bundles with determinant \(H\). Their canonical images \(E',F'\) have invertible cokernels \(A,B\) on the whole scheme \(C\), and

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^4
\longrightarrow E\longrightarrow i_*A\longrightarrow0,
\]

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^4
\longrightarrow F\longrightarrow i_*B\longrightarrow0.
\tag{4}
\]

Since \(C\) is a codimension-two regular immersion and \(K_X\simeq\mathcal O_X\), adjunction and duality give

\[
A\otimes B\simeq\omega_C,
\qquad \det N_{C/X}\simeq\omega_C.
\tag{5}
\]

Moreover \(H|_C\otimes A^{-1}\) and \(H|_C\otimes B^{-1}\) are globally generated: they are the rank-one images of the canonical evaluations restricted to \(C\). These are assertions on the nonreduced scheme, rather than only on its reduction. There is no additional zero-dimensional cokernel in (4).

Set

\[
\chi_0=\chi(\mathcal O_C),\qquad
\epsilon=\chi(A),\qquad
\alpha=c_2(E)H,\qquad\beta=c_2(F)H.
\tag{6}
\]

For an invertible sheaf on this Gorenstein curve, use the degree \(\deg D=\chi(D)-\chi_0\). Duality gives \(\deg\omega_C=-2\chi_0\). The Chern-character calculation in (4), including the generic lengths of \(C\), gives

\[
\boxed{\alpha+\beta=d-s,\qquad
\beta-\alpha=2\epsilon,\qquad
\chi(E)+\chi(F)=\frac{c-d+3s}{6}.}
\tag{7}
\]

Indeed, \(\operatorname{ch}_2(i_*A)=[C]\), while \(\int_X\operatorname{ch}_3(i_*A)=\chi(A)\), because \(c_1(X)=0\). Also \(c_3(E)=c_3(F)=0\), since both are bundles of rank two. Nilpotent structure is already included in (6)–(7); no reduction of \(C\) is made in these formulas.

## Blow-up and canonical section

Let

\[
\pi:Y=\operatorname{Bl}_C X\longrightarrow X,
\qquad Z=\pi^{-1}(C),\qquad
\overline H=\pi^*H,\qquad L=\overline H-Z.
\tag{8}
\]

The integral blow-up \(Y\) can be nonnormal. Nevertheless \(Z\) is an effective Cartier divisor and

\[
Z=\mathbb P_C(I/I^2),\qquad
\mathcal O_Y(-Z)|_Z=\mathcal O_Z(1).
\tag{9}
\]

This follows from (3) and the [exceptional normal-cone description](https://stacks.math.columbia.edu/tag/0FBG). The six original sections generate \(L\) and define \(f:Y\to Q^4\). On each geometric fiber \(\mathbb P^1\) of \(Z\to C\), \(L\) has degree one, so that fiber maps to a line.

The same primitive fiber-divisor argument used in the integral note shows \(\dim f(Y)=3\). For clarity, an image of dimension at most one gives a section of \(H\) containing two distinct positive fiber divisors. If the image were a surface, a component of \(Z_{\mathrm{red}}\) must dominate it: otherwise a complete general fiber curve is disjoint from \(Z\), has \(\overline H\)-degree zero, and is not contracted by \(\pi\), contrary to ampleness. A dominating component supplies a one-parameter ruling of the nondegenerate surface by lines. The accepted ruling argument then gives a hyperplane section containing two general fiber divisors on \(X\), again contradicting the primitivity of \(H\). This reasoning concerns reduced support and does not require normality of \(Y\).

Take a smooth resolution \(\rho:\widehat Y\to Y\) through the normalization, and pull back the Cartier classes in (8). The projection formula preserves their intersection numbers. The projective-bundle calculation on the scheme \(C\) gives

\[
\overline H^2Z=0,\qquad \overline HZ^2=-s,
\qquad Z^3=-\deg N_{C/X}=2\chi_0.
\tag{10}
\]

Consequently

\[
V:=L^3=d-3s-2\chi_0>0,
\qquad b:=L^2Z=2s+2\chi_0\ge0,
\qquad d=V+s+b.
\tag{11}
\]

For rank six, \(V\ge4\), by the same nondegeneracy argument as in the integral note. The mixed-intersection inequality on \(\widehat Y\) also gives \((d-s)^2\ge dV\). Unlike the reduced connected case, \(1-\chi_0\) need not be nonnegative. No genus nonnegativity is used here.

Both hulls are stable by the accepted primitive-Picard argument: a dual section would place the Grassmannian image in a plane, contradicting its six independent coordinates; a destabilizing line would then force such a dual section. In particular they have no subpencil. Bogomolov's inequality still gives \(\alpha,\beta\ge d/4\) and \(s\le d/2\).

The canonical-section proof from the integral note applies to the pulled-back spinor bundles on \(\widehat Y\). Its numerical inputs are unchanged:

\[
c_1=L,\qquad c_2L=V/2,\qquad
\xi^4=0,\qquad \xi^3p^*L=V/2>0.
\tag{12}
\]

Their sections inject into those of the stable hulls on \(X\). The plane-family alternative contradicts the same primitive fiber-divisor argument. The remaining smooth-quadric alternative would make \(L\) divisible by two in \(\operatorname{Pic}(\widehat Y)\). To exclude this without a smooth reduced point of \(C\), push a hypothetical divisor equality \(L\sim2D\) to \(X\). Every component of the pulled-back \(Z\) maps into the codimension-two set \(C\), so this gives \(H\sim2(\pi\rho)_*D\), contrary to primitive \(H\). Thus both pulled-back spinor bundles have exactly four sections.

The canonical images inject into the direct images of these pulled-back bundles and already have the four canonical sections. Hence

\[
h^0(E')=h^0(F')=4.
\tag{13}
\]

Only this injection is needed. No equality between a direct image from the normalization and the original canonical image is asserted; normalization can enlarge an ideal.

Cohomology of (4), together with (13) and Serre duality, gives

\[
H^2(E)=H^2(F)=H^3(E)=H^3(F)=0.
\tag{14}
\]

For example, the map onto \(H^2(E')\) from \(H^1(A)\) is surjective because its dual is the injection \(H^0(F)/\mathbb C^4\hookrightarrow H^0(B)\) furnished by (13). Thus \(H^2(E)=0\); the other assertions follow by symmetry and stability.

If both hulls have exactly four sections, (7), (14), and \(c\ge2d\) give

\[
\frac{d+3s}{6}\le\chi(E)+\chi(F)\le8,
\tag{15}
\]

which is the first alternative of (2). It remains to use an extra section when one exists.

## Strict local colength descent

The following lemma distinguishes cycle weight from Samuel multiplicity.

**Lemma.** Let \((R,\mathfrak m,K)\) be a two-dimensional regular local ring with infinite residue field. Suppose a finite collection of section vectors in \(R^2\) contains four original vectors whose image is

\[
R\oplus I\subset R^2,
\tag{16}
\]

where \(I\) is a parameter ideal. Let the module generated by the full collection be \(R\oplus J\), with \(I\subseteq J\subseteq R\), using a unit vector from the original collection to split the first summand. For a general four-tuple of linear combinations of the full collection, let \(D\) be its two-by-two determinant ideal. Then

\[
\ell_R(R/D)\le\ell_R(R/I).
\tag{17}
\]

If \(J\ne I\), the inequality is strict. Length zero means \(D=R\).

**Proof.** Fix the original unit vector as the first column. Row and column elimination makes the determinant ideal of this four-tuple equal to \((q_1,q_2,q_3)\), where the other three bottom entries are general combinations of generators of \(J\).

If \(J=R\), one general bottom entry is a unit. If \(J=I\), two general bottom entries generate the parameter ideal \(I\), proving (17) for this tuple.

Suppose \(I\subsetneq J\subsetneq R\). The ideal \(J\) is \(\mathfrak m\)-primary. General \(q_1,q_2\) form a minimal reduction \(Q\) of \(J\), and

\[
\ell_R(R/Q)=e(Q)=e(J)\le e(I)=\ell_R(R/I).
\tag{18}
\]

These are the standard minimal-reduction and multiplicity facts for a Cohen–Macaulay local ring with infinite residue field; see Chapters 8 and 11 of [Swanson–Huneke, Integral Closure](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf).

If the minimal number of generators of \(J\) is at least three, then \(Q\ne J\). A general third element \(q_3\) has nonzero image in \(J/Q\), so

\[
\ell_R(R/(Q,q_3))<\ell_R(R/Q)\le\ell_R(R/I).
\tag{19}
\]

If \(J\) has two minimal generators, it is itself a parameter ideal, and two general entries generate it. Proper containment gives

\[
\ell_R(R/J)<\ell_R(R/I).
\tag{20}
\]

It remains to pass from this tuple with a fixed unit column to a general four-tuple. Every asserted upper bound on colength is an open condition in a finite jet space. More explicitly, choose \(N\) greater than the asserted bound, reduce all minors modulo \(\mathfrak m^N\), and impose the corresponding matrix-rank bound on their generated ideal. If the resulting truncated quotient has length less than \(N\), its full quotient has that same finite length: otherwise its \(\mathfrak m\)-adic filtration would have at least one nonzero factor in each of the first \(N\) degrees. Thus the constructed tuple proves the required nonempty open condition for unrestricted four-tuples. This proves the lemma. \(\square\)

In the geometric application the residue field is \(K=\mathbb C(C_i)\), but section combinations must use complex constants. This causes no loss: a nonzero polynomial in the tuple parameters with coefficients in \(K\) cannot vanish on every complex tuple. Expanding its finitely many coefficients in a complex vector-space basis gives a nonempty complex Zariski-open condition. The finitely many curve components can therefore be treated simultaneously.

For an explicit nilpotent example, take

\[
R=K[[x,y]],\qquad I=(x^2,y^2),\qquad
J=(x^2,xy,y^2)=\mathfrak m^2.
\tag{21}
\]

Adding the nonzero nilpotent class \(xy\in R/I\) enlarges the evaluation ideal. Nevertheless

\[
e(I)=e(J)=4,
\qquad \ell_R(R/I)=4,
\qquad\ell_R(R/J)=3.
\tag{22}
\]

Three general generators of \(J\) generate \(J\), so the new determinant scheme has weight three. The reduced support does not change, and Samuel multiplicity does not drop; the fundamental-cycle coefficient does drop. The relevant invariant is the colength of the determinant ideal, not its Samuel multiplicity or a module multiplicity.

## Global cycle descent

Suppose, after exchanging \(E,F\) if necessary, that \(h^0(E)>4\). By (13), an extra section has nonzero image in \(H^0(C,A)\). Since \(C\) is pure Cohen–Macaulay and \(A\) is invertible, a nonzero section cannot be supported on finitely many points. It is nonzero at a generic associated point of some irreducible component of \(C_{\mathrm{red}}\), even if its image on that component's reduced generic fiber is zero.

Let \(\eta_i\) be those finitely many generic points, and set \(R_i=\mathcal O_{X,\eta_i}\). The lci normal form gives

\[
E'_{\eta_i}=R_i\oplus I_i\subset E_{\eta_i}\simeq R_i^2,
\qquad
\mu_i=\ell_{R_i}(R_i/I_i),
\tag{23}
\]

with \(I_i\) a parameter ideal. One original section is a unit vector, so the full global evaluation image is \(R_i\oplus J_i\), where \(I_i\subseteq J_i\). At least one inclusion is strict, by the preceding nonzero generic quotient section. The local lemma therefore supplies, for a general four-tuple, weights

\[
0\le\mu_i^{\mathrm{new}}\le\mu_i,
\qquad \mu_j^{\mathrm{new}}<\mu_j
\text{ for at least one }j.
\tag{24}
\]

Intersect these nonempty open conditions with the following two generality conditions from the [regeneration note](global-section-quadric-regeneration.md).

* Stability and \(h^0(E)\ge5\) imply that a general four-dimensional section space has injective determinant map \(\bigwedge^2W\to H^0(H)\). Its six determinants define an actual rank-six quadric.
* Outside \(C_{\mathrm{red}}\), the original four sections already generate \(E\). For general four sections, the rank-at-most-one condition there has expected codimension three, so it has no curve component. Thus no new curve support appears.

All these conditions hold simultaneously on a nonempty open subset of the irreducible section-tuple parameter space. The vertex scheme is exactly the determinant zero scheme. Writing \(C_i\) for the reduced components, (24) gives

\[
s_{\mathrm{new}}
=\sum_i\mu_i^{\mathrm{new}}\,HC_i
<\sum_i\mu_i\,HC_i=s,
\tag{25}
\]

because each \(HC_i\) is a positive integer. Its canonical image has reflexive hull \(E\): the image agrees with \(E\) outside a subset of codimension at least two, and reflexive extensions across such a subset are unique. This proves the second alternative of (2).

## Boundary

The strict inequality is available at every lci generic component where the full evaluation enlarges the original image. It improves on a support-only removal criterion: a nilpotent extra section need not remove a component, but it still reduces its generic length.

After reconstruction the determinant ideal at a surviving generic point has at most three generators, because a general evaluation still has a unit column there. Three generators need not form a parameter ideal. Thus the hypothesis used in (18), namely \(e(I)=\ell(R/I)\), can fail for the next vertex. Likewise, new point structure is outside the pure-lci input of (4). No iteration theorem follows from (25) alone. The separate [stationary three-generator example](stationary-three-generator-curve-evaluation.md) exhibits this local obstruction without claiming a global Calabi–Yau realization.

For a reduced integral lci vertex, a nonzero generic quotient section instead makes \(J=R\), recovering the finite-vertex regeneration already proved in the accepted note. For a general nonreduced or reducible vertex, (25) is the exact conclusion established here. The original unrestricted absolute Hodge-sum problem remains open.
