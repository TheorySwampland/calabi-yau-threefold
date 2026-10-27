# Surface duality in the smooth Chern-null face

Date: 2026-10-27. Status: a rational selector when the cubic vanishes on the minimal rational envelope, including the proportional-square rank-two branch; preservation of actual null curves throughout the full Chern face when no prime is fully null; and an exact quadratic description of the prime-free face. The argument uses actual surface positivity and movable-curve duality. It does not require a nonzero tensor Euler index. The new deductions await independent mathematical review; the general smooth Euler-zero selector and unrestricted deformation finiteness are not proved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. Suppose \(0\ne\alpha\) is nef of numerical dimension two, \(c_2(X)\alpha=0\), and

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,\qquad c_2(X)\ne0.
\tag{SZ1}
\]

Let \(W\subset N^1(X)_{\mathbb R}\) be the minimal rational linear envelope of \(\alpha\), and let \(H\) be a rational ample class.

Equation (SZ1) already excludes negative-Chern prime divisors: nefness gives \(c_2(X)E=\kappa^{-1}\alpha^2E\ge0\) for every effective prime \(E\). By linearity and continuity, \(c_2(X)\) is nonnegative on the entire pseudoeffective cone. Every use of that nonnegativity below is justified by this consequence of (SZ1).

**Cubic-zero selector.** If the cubic intersection form vanishes identically on \(W\), then rational nef Chern-zero classes span \(W\). More precisely, the open cone

\[
\mathcal P_{\alpha,H}(W)
=\{u\in W:Hu^2>0,\ H\alpha u>0\}
\tag{SZ2}
\]

is contained in \(\overline{\operatorname{Eff}}(X)\). It contains \(\alpha\), so it supplies rational pseudoeffective directions in a whole neighborhood of \(\alpha\) relative to \(W\). The established small-fixed-part theorem then gives the rational nef span, retaining every rational curve equation that vanishes on \(\alpha\).

If, moreover, \(c_2(X)E>0\) for every prime divisor \(E\), every class in (SZ2) is itself nef. In that case the conclusion is a relative open subset of the nef cone, and rational nef classes are dense there.

The theorem does not use \(c_3(X)=0\), full holonomy, or the ample-section hypothesis. It therefore applies in particular to the smooth Euler-zero proportional-square residual. It also closes its rational-rank-two subcase: \(\dim W\le2\) automatically gives the required cubic identity, as proved below.

The stronger premise \(W^2\subset\mathbb Rc_2(X)\) is not assumed. It follows here from (SZ1), minimal rationality, and \(W^3\equiv0\). By contrast, (SZ1) alone does not justify transferring a quadratic identity from \(\alpha\) to every vector in \(W\).

## A surface positivity lemma

Let \(S\) be a smooth projective surface, let \(a\) be a big nef real divisor class, and let \(u\) satisfy

\[
u^2>0,\qquad au>0.
\tag{SZ3}
\]

Then \(u\) is big. Indeed, the surface Hodge index form has signature \((1,\rho(S)-1)\). Conditions (SZ3) put \(u\) in the same positive component as \(a\), hence give \(uA>0\) for an ample class \(A\). For rational \(u\), surface Riemann–Roch and

\[
h^2(S,\mathcal O_S(nu))
=h^0(S,\mathcal O_S(K_S-nu))=0
\quad(n\gg0)
\]

give quadratic section growth with positive leading coefficient. This proves bigness for rational classes. Every real point of the open positive component is a positive convex combination of nearby rational points in that component, which proves the real statement as well.

In particular, \(uA'>0\) for every ample class \(A'\) on \(S\). This is a positivity statement on the actual surface; a positive threefold cube is not being used as a substitute for pseudoeffectivity.

## A cone from one-dimensional products

The next lemma needs no Calabi–Yau assumption.

**Lemma.** Let \(X\) be a smooth projective threefold, \(\alpha\) nef of numerical dimension two, and \(V\subset N^1(X)_{\mathbb R}\) a real linear subspace containing \(\alpha\). Suppose

\[
uv\in\mathbb R\alpha^2
\quad\text{for every }u,v\in V.
\tag{SZ4}
\]

For an ample class \(H\), define \(\mathcal P_{\alpha,H}(V)\) as in (SZ2). Then

\[
\boxed{
\mathcal P_{\alpha,H}(V)
\subseteq\overline{\operatorname{Eff}}(X).
}
\tag{SZ5}
\]

The subspace \(V\) need not be rational for this geometric inclusion. Rationality becomes essential only when extracting rational points from its relative open cone.

**Proof.** Fix \(u\in\mathcal P_{\alpha,H}(V)\). Evaluating (SZ4) on \(H\) gives positive constants \(a,b\) with

\[
u^2=a\alpha^2,\qquad
\alpha u=b\alpha^2,\qquad a,b>0.
\tag{SZ6}
\]

Consider any birational morphism \(p:Z\to X\) from a smooth projective threefold and any very ample divisors \(A,B\) on \(Z\). A general member \(S\in|A|\) is a smooth surface. The divisor class \(p_*A\) is big: sections of multiples of \(A\) inject into sections of the corresponding multiples of \(p_*A\), by identifying the rational functions on the common birational open set. Consequently

\[
(p^*\alpha|_S)^2
=\alpha^2p_*A>0.
\tag{SZ7}
\]

For the last inequality, write a big class as an ample class plus an effective real divisor and use nefness and \(\nu(\alpha)=2\). Thus \(p^*\alpha|_S\) is big and nef. The projection formula and (SZ6) give

\[
(p^*u|_S)^2=a\alpha^2p_*A>0,
\qquad
(p^*\alpha|_S)(p^*u|_S)
=b\alpha^2p_*A>0.
\tag{SZ8}
\]

The surface lemma makes \(p^*u|_S\) big. Hence

\[
u\,p_*(AB)
=(p^*u|_S)(B|_S)>0.
\tag{SZ9}
\]

These are all strongly movable generators. The pseudoeffective cone is dual to their closed cone by [Boucksom–Demailly–Păun–Peternell, Definition 1.3(v) and Theorem 2.2](https://arxiv.org/pdf/math/0405285#page=6). Equation (SZ9) therefore proves (SZ5). \(\square\)

The use of arbitrary modifications in (SZ7)–(SZ9) is necessary. Testing only complete-intersection curves on \(X\) itself would give a weaker dual cone and would not establish pseudoeffectivity.

## From a zero cubic to one-dimensional products

Return to (SZ1), and assume \(W^3\equiv0\). Consider

\[
q_\alpha(u,v)=\alpha uv.
\tag{SZ10}
\]

As a limit of ample Hodge forms, \(q_\alpha\) has one positive direction and all its other eigenvalues nonpositive. The positive direction exists because \(\alpha H^2>0\). Modulo its radical it is Lorentzian. The vector \(\alpha\) is isotropic but not radical, since \(\alpha^3=0\) and \(\alpha^2H>0\).

The zero cubic, polarized on \(W\), says \(q_\alpha|_{W\times W}=0\). A totally isotropic subspace of a Lorentzian space has dimension at most one. Since the image of \(W\) contains the nonzero image of \(\alpha\), it follows that

\[
W\subseteq\mathbb R\alpha+\operatorname{rad}(q_\alpha).
\]

Thus

\[
\alpha w\in\mathbb R\alpha^2
\quad(w\in W).
\tag{SZ11}
\]

Now let \(D\) be any rational class in \(c_2(X)^\perp\). Equations (SZ1) and (SZ11) imply

\[
D\alpha w=0\quad(w\in W).
\tag{SZ12}
\]

Choose a rational basis \(w_1,\ldots,w_d\) of \(W\). For each \(i\), the functional \(w\mapsto Dw_iw\) is rational and vanishes at \(\alpha\). By the defining minimality of \(W\), it vanishes on all of \(W\). Therefore \(Duv=0\) for every \(u,v\in W\). Rational classes span the rational hyperplane \(c_2(X)^\perp\), so

\[
\boxed{
uv=\frac{Huv}{c_2(X)H}\,c_2(X)
\quad(u,v\in W).
}
\tag{SZ13}
\]

This is the valid rational-envelope step. It applies a rational linear functional to \(\alpha\) only after the Hodge argument has supplied (SZ11). It does not infer (SZ13) directly from the single quadratic equation (SZ1).

Combining (SZ13) with the preceding lemma proves (SZ2). Since \(H\alpha^2>0\), that cone contains a relative open neighborhood of \(\alpha\). The form \(Huv\) on \(W\) has Lorentzian signature by the ordinary ample Hodge index theorem, but the proof needs only the displayed positive component.

## Rational selection and retained constraint

Rational points in the relative open cone (SZ2) span \(W\). They are pseudoeffective by (SZ5), and their Chern degrees vanish because the rational functional \(c_2(X)\) vanishes on the minimal rational envelope of \(\alpha\).

For completeness, the transition from a rational pseudoeffective span to a nef span uses the existing [small-fixed-part criterion](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class). Choose finitely many rational pseudoeffective classes spanning \(W\), and a bounded relative open set of their positive combinations. Their divisorial negative parts have one finite union of prime supports. Recurrence of the line \(\mathbb R\alpha\) in the rational torus of \(W\) supplies integral classes

\[
L_j=t_j\alpha+\epsilon_j u_j,
\qquad t_j\to\infty,\quad\epsilon_j\downarrow0,
\tag{SZ14}
\]

where the \(u_j\) lie in that bounded open set. Subadditivity of divisorial asymptotic multiplicities and \(N_\sigma(\alpha)=0\) bound every negative coefficient of \(L_j\) by a constant times \(\epsilon_j\). The cited integral criterion makes \(L_j\) nef for large \(j\). Their rational span contains their normalized limit \(\alpha\), so minimal rationality makes that span all of \(W\).

If every prime has strictly positive Chern degree, the step is even more direct and works for real classes. For \(u\) in (SZ2), the decomposition \(u=P_\sigma(u)+N_\sigma(u)\) has both terms pseudoeffective. The Chern functional is nonnegative on that cone and \(c_2(X)u=0\). Strict positivity on primes forces \(N_\sigma(u)=0\); the [smooth closed-movable Chern-zero theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) makes \(u\) nef.

Every rational curve functional vanishing at \(\alpha\) vanishes on \(W\). The construction therefore retains all original null curves and all rational equations transported from an earlier null-flop history. No projection of an ambient effective approximation onto an irrational face is used.

If \(X\) has no fully \(\alpha\)-null prime and the accepted numerical-semiampleness input is used, the rational span also supplies the established product-cover endpoint. Take a positive sum \(D\) of finitely many selected nef classes spanning \(W\). A prime fully null for \(D\) is fully null for every summand, hence for \(\alpha\), which is impossible. Also \(\nu(D)=2\): its square cannot vanish while those of all real combinations include \(\alpha^2\ne0\), and \(D^3=0\) on \(W\). The [equidimensional Chern-cover theorem](general-equidimensional-chern-cover.md#result) then gives positive augmented irregularity. Thus the full-\(\mathrm{SU}(3)\), no-fully-null-prime residual cannot satisfy \(W^3\equiv0\).

## Rational rank two

Under (SZ1), the tangent equation is automatic:

\[
\alpha^2W=\kappa c_2(X)W=0.
\tag{SZ15}
\]

If \(\dim W=1\), the nef ray already contains a rational class. If \(\dim W=2\), write the restricted cubic as a homogeneous binary cubic with rational coefficients. Equation (SZ15) makes the projective point \([\alpha]\) a multiple zero. Minimality of the two-dimensional envelope makes this point irrational.

A nonzero rational binary cubic cannot have an irrational multiple zero: the minimal polynomial of that zero has degree at least two and would occur with multiplicity at least two, requiring degree at least four. A transcendental zero is impossible for a nonzero polynomial. Hence the binary cubic is identically zero. The theorem applies.

This closes the proportional-square scalar branch left in [the rank-two dichotomy](general-rank-two-null-selection.md#result). It does not alter that note's different branch in which the square ray itself is irrational and a negative-Chern prime is present.

## Actual null curves throughout the full face

Continue to assume (SZ1), and suppose that no prime divisor is fully \(\alpha\)-null. Set

\[
F=\operatorname{Nef}(X)\cap c_2(X)^\perp,
\qquad U=\operatorname{span}_{\mathbb R}F.
\]

Then

\[
\boxed{
\alpha C=0\quad\Longrightarrow\quad uC=0
\quad\text{for every curve }C\subset X\text{ and every }u\in U.
}
\tag{SZ16}
\]

In particular, a rational nef selector may leave the minimal rational envelope \(W\) while retaining every actual \(\alpha\)-null curve, provided it stays in the full Chern-zero face. No absence of a rational selector is assumed in this statement.

Here is the proof. The full-face product theorem gives (SZ4) on \(U\), so for every \(u\in U\), both

\[
\alpha+\epsilon u,\qquad \alpha-\epsilon u
\tag{SZ17}
\]

lie in the positive cone \(\mathcal P_{\alpha,H}(U)\), and hence are pseudoeffective, for all sufficiently small \(\epsilon>0\). Each class in (SZ17) has Chern degree zero. Its divisorial Zariski decomposition has a nef movable part and a negative part supported only on Chern-zero primes: both parts are pseudoeffective, the Chern functional is nonnegative on that cone by (SZ1), and a movable Chern-zero class is nef.

Let \(E\) be a Chern-zero prime. On a resolution \(\mu:S\to E\) of its normalization, put \(a=\mu^*(\alpha|_E)\) and \(v=\mu^*(u|_E)\). The hypothesis on fully null primes makes \(a\ne0\), while (SZ1) gives \(a^2=0\). The full-face products give

\[
av=\alpha uE=0,\qquad v^2=u^2E=0.
\]

The surface Hodge index theorem makes \(v\) a real multiple of \(a\). Thus, if an \(\alpha\)-null curve \(C\) lies in any Chern-zero prime, then \(uC=0\).

If \(C\) lies in no Chern-zero prime, each negative part in (SZ17) has nonnegative degree on \(C\), as does its nef movable part. Evaluating the two classes on \(C\) gives \(\epsilon uC\ge0\) and \(-\epsilon uC\ge0\). Therefore \(uC=0\) in this case as well, proving (SZ16).

This applies in particular to the zero-prime classes used in [simultaneous reduction](general-simultaneous-chern-zero-prime.md#result). The arbitrary-prime theorem puts every such class in \(U\): it is either nef itself or a scalar multiple of the difference between two nef Chern-zero classes. Consequently the simultaneous shift there preserves every original actual null curve.

The same preservation extends backward through any finite history of \(\alpha\)-null smooth flops. A selected nef class vanishes on each current flopping curve by (SZ16), so it descends to the common contraction and pulls back nef to the preceding model. Equal pullbacks transfer vanishing on all earlier actual null curves; iterate along the finite history. This conclusion concerns curves present on one of those models. It does not automatically preserve an arbitrary rational equation that was retained only as an abstract marking after a deformation.

## The whole prime-free face

Assume now that \(c_2(X)E>0\) for every prime divisor. Write

\[
F=\operatorname{Nef}(X)\cap c_2(X)^\perp,
\qquad U=\operatorname{span}_{\mathbb R}F.
\]

There is an exact converse to the proportional-square condition:

\[
\boxed{
F=\{0\}\ \cup\
\left\{
u\in c_2(X)^\perp:
u^2\in\mathbb R_{\ge0}c_2(X),\ H^2u>0
\right\}.
}
\tag{SZ18}
\]

The right side is specified by rational quadratic equations and rational inequalities. Its definition does not require prior knowledge of the irrational space \(U\).

To prove the reverse inclusion, first suppose \(u^2=\lambda c_2(X)\) with \(\lambda>0\). Then \(q_\alpha(u,u)=0\) and \(q_\alpha(\alpha,u)=0\). The Lorentzian Hodge form \(q_\alpha\) is negative semidefinite on \(\alpha^2{}^\perp\), with radical there equal to \(\mathbb R\alpha+\operatorname{rad}q_\alpha\). Consequently

\[
\alpha u=b\alpha^2.
\]

The ordinary ample Hodge form \(q_H\) has signature \((1,\rho(X)-1)\). The inequalities \(Hu^2>0\) and \(H^2u>0\) put \(u\) in the same positive component as the ample class \(H\), and hence as \(\alpha\). Thus \(H\alpha u>0\), so \(b>0\). The two-dimensional real space spanned by \(\alpha,u\) satisfies (SZ4). Equation (SZ5) makes \(u\) pseudoeffective. Strict prime positivity, followed by the movable Chern-zero theorem, makes \(u\) nef.

If \(u^2=0\) and \(u\ne0\), the same Hodge argument gives \(\alpha u=b\alpha^2\) with \(b>0\): a nonzero null vector with \(H^2u>0\) pairs positively with the positive vector \(\alpha\). For every \(t\ge0\), the class \(\alpha+tu\) has square \((1+2bt)\alpha^2\), has zero Chern degree, and satisfies the required orientation. The already proved case makes \(\alpha+tu\) nef. Dividing by \(t\) and taking a limit proves nefness of \(u\). The forward inclusion in (SZ18) is the full-face product theorem for numerical dimension two, and the vanishing square for numerical dimension one.

The same argument gives a precise cone shape in its actual real span:

\[
\boxed{
F=\overline{\mathcal P_{\alpha,H}(U)}^{\,U}.
}
\tag{SZ19}
\]

Indeed, the full-face product theorem gives (SZ4) on \(U\). Its open positive cone is pseudoeffective by (SZ5) and nef by prime positivity. Conversely every nonzero nef class has nonnegative \(H\)-square and pairs positively with \(\alpha\) under \(q_H\), placing it in the closure of that positive component. Thus \(F\) is exactly one closed Lorentz cone in \(U\). If \(\dim U\ge2\), all its nonzero boundary classes have numerical dimension one; its relative interior consists of classes of numerical dimension two.

Neither (SZ18) nor (SZ19) makes \(U\) rational. A system of rational polynomial equations can have an isolated irrational real projective solution, as the existing norm-cubic example already demonstrates. The conclusion identifies the actual geometric face with its positive square fiber; it does not replace the remaining rational-point problem by an assertion of rationality.

## The precise remaining cubic

The [full-face product theorem](general-full-chern-face-selection.md#the-full-face-product-structure) proves one-dimensional products on

\[
U=\operatorname{span}_{\mathbb R}
\bigl(\operatorname{Nef}(X)\cap c_2(X)^\perp\bigr).
\tag{SZ20}
\]

It does not say that \(U\) is rational, or that it contains \(W\). The geometric lemma (SZ5) applies to \(U\) as a real space, but its open cone can contain no rational direction if \(U\) is sufficiently irrational. Replacing \(U\) by \(W\) at this point would discard the needed premise.

Consequently, a surviving proportional-square smooth residual must have

\[
\boxed{
\dim W\ge3,\qquad
F_W(u)=u^3\not\equiv0,\qquad
dF_W|_\alpha=0.
}
\tag{SZ21}
\]

Its Hessian at \(\alpha\) is \(6q_\alpha|_W\), which is negative semidefinite because \(W\subseteq\alpha^2{}^\perp\). Thus the remaining envelope is a rational cubic with an irrational singular point of this Hodge sign. The [ambient norm-cubic model](general-tangent-cubic-selection.md#ambient-hodge-signature) already satisfies these formal conditions with \(\alpha^2\) on a nonzero rational ray; neither that proportionality nor the pointwise Hodge signature alone forces a zero cubic. The model supplies no Calabi–Yau variety or effective cone. The present argument neither constructs such a smooth Calabi–Yau example nor proves that the actual geometry excludes it. Establishing \(W^3=0\) from further geometry, constructing a rational positive direction in the square fiber \(\{u\in W:u^2\in\mathbb R c_2(X)\}\), or leaving \(W\) while preserving the required null equations would supply a further step.

## Why the singular quotient modification does not copy to a smooth target

The preceding [elliptic normal-bundle selector](general-conic-rational-face-geometry.md#an-elliptic-normal-bundle-selector) uses a genuine quotient between the ordinary cotangent symmetric power and a larger reflexive sheaf. On a smooth target the symmetric cotangent bundle is already locally free. If

\[
0\longrightarrow E\longrightarrow M\longrightarrow Q\longrightarrow0
\tag{SZ22}
\]

has \(E\) locally free, \(M\) torsion-free of the same rank, and \(Q\) supported in codimension at least two, then \(Q=0\). Indeed, the common identification outside that support identifies \(M^{**}\) with \(E\) by reflexive extension; the inclusions \(E\subseteq M\subseteq M^{**}=E\) force equality.

Likewise, on the smooth projective bundle \(\mathbb P(\Omega_X^1)\), the dual ideal of a subscheme of codimension at least two is just the structure sheaf. A rational function regular away from that subscheme extends across it by normality. Thus inserting a fiber over a curve or a point does not create the positive torsion-free enlargement used at a singular target. Higher derived Ext terms can exist, but their cohomological shifts require a new argument; they are not the actual positive quotient in (SZ22).

This is a structural obstruction to copying that specific mechanism, not a claim that all derived or mixed-Schur constructions are ineffective. The surface-duality selector above avoids it entirely, and isolates the nonzero restricted cubic as the remaining algebraic boundary.

Continuation on 2026-10-27: [the entire square fiber](general-square-fiber-rationality.md) is the linear face span and equals the Hessian radical on the Chern hyperplane. The [definition-field theorem](general-chern-face-number-field.md) gives one real embedding, an exponential degree bound in transverse Hessian rank, and exact rational-point detection. Transverse ranks two and [three](general-rank-three-chern-face.md) leave only one irrational direction modulo the rational part. The surviving norm forms remain geometric obstructions, not constructed Calabi–Yau examples.
