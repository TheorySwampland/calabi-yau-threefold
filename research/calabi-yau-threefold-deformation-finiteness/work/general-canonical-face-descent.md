# Descent of a Chern-zero face

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: exact constrained-face descent, an actual example of strict face enlargement across a null-preserving flop sequence, and a one-flop Chern compensation lemma. New claims remain subject to mathematical review. General canonical-target positivity and deformation finiteness remain unresolved.

The [history continuation](general-exceptional-history-compensation.md) now excludes the ordinary double-contact deficit after any finite history of smooth single-curve flops, under its stated endpoint hypotheses. The [product-cover selector](general-product-cover-selection.md) separately preserves every null curve, so its rational class can be transported through the entire preceding null-flop sequence. A finite abelian or K3-product cover remains an explicit hypothesis of that selector.

Subsequent update: [general plane compensation](general-canonical-compensation-selection.md) allows reducible flopping fibers, obtains the directed history for rational effective initial classes, and proves Chern nonnegativity on the entire closed movable cone of a single-plane target. Separately, [orbifold Euler selection](general-orbifold-euler-selection.md) yields a rational nef selector preserving every null curve in its isolated-quotient branch. Multiple fixed exceptional components and general canonical continuation remain.

## Result

Write \(F_X=\operatorname{Nef}(X)\cap c_2(X)^\perp\) for a smooth strict projective Calabi–Yau threefold. The [full-nullity theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) makes every negative-Chern prime trivial for the restriction of every class of \(F_X\). Its directed contraction can therefore preserve the whole face, rather than only one selected irrational class.

There is nevertheless a distinction between preserving the original face and identifying it with the entire Chern-zero face on the new model. After a negative-prime sequence of at most two flops followed by a divisorial contraction

\[
X\dashrightarrow Z\xrightarrow{\ f\ }Y,
\]

the original face is rationally identified with

\[
F_Y\cap\Gamma_1^\perp\cap\cdots\cap\Gamma_s^\perp,
\qquad s\le2,
\qquad
F_Y=\operatorname{Nef}(Y)\cap c_Y^\perp,
\tag{1}
\]

where the \(\Gamma_i\) are effective curve classes on \(Y\), and

\[
c_Y(D)=c_2(Z)f^*D.
\tag{2}
\]

These are the images of curves traced from the inverse flops; zero images are omitted. The intersection in (1) is a rationally exposed subface of \(F_Y\). It can be proper even when \(Y\) has only isolated singularities. Thus the extra curve constraints cannot in general be replaced by annihilation of the singular curves alone.

A second result addresses exceptional fixed multiplicity directly. If a pullback \(L=f^*D=P+aE\), for a contracted plane \(E\simeq\mathbb P^2\), has movable part \(P\) which becomes nef after one transverse Atiyah flop, then \(c_2(X)L\ge0\). This compensation statement allows a nonzero exceptional fixed part. It does not extend the old false assertion that crepant pullback preserves movability.

## Exact descent through a flop

Let \(X\dashrightarrow X^+\) be a smooth projective flop, with contracted numerical rays \(R\) and \(R^+\). Under strict transform,

\[
F_X\cap R^\perp
=F_{X^+}\cap(R^+)^\perp.
\tag{3}
\]

Indeed, a nef class annihilating the contracted ray descends to the common contraction target and pulls back nef on the other model. Conversely the same argument applies to the inverse flop. The Chern correction is a multiple of the degree on the flopped ray, so it vanishes on this common hyperplane. The identification is rational and preserves the cubic and numerical dimension there.

For an \(E\)-negative flop with \(c_2(X)E<0\), every class of \(F_X\) annihilates \(R\): the curves lie in \(E\), and the full-nullity theorem applies. Thus (3) becomes

\[
F_X
\longleftrightarrow
F_{X^+}\cap(R^+)^\perp.
\tag{4}
\]

It does not assert equality with all of \(F_{X^+}\). A new Chern-zero nef class can have positive degree on \(R^+\), and its inverse strict transform is then not nef.

The constraints can be retained through a finite sequence without turning them into abstract signed functionals. Suppose a constraint is represented by an effective curve \(C\) before the next flop. If \(C\) is contracted, its constraint is already included in the contracted-ray condition. Otherwise take its effective strict transform \(C^+\). On the common ray-annihilator, the two curve degrees agree: both are degrees of the same descended class on their common image. Thus the old constraint is represented by \(C^+\) after imposing the new inverse-ray constraint. Repeating gives an intersection of effective-curve annihilators on the last smooth model.

This argument works for arbitrary finite sequences which preserve the original face. A single negative-prime directed sequence needs at most two flops, so at most two curve constraints are required for that step.

## Exact descent through a divisorial contraction

Let \(f:Z\to Y\) be the final divisorial contraction, with negative-Chern exceptional prime \(E_Z\). Every class in the entire current face \(F_Z\), including any classes introduced by preceding flops, is trivial on \(E_Z\). Therefore

\[
F_Z=f^*F_Y.
\tag{5}
\]

For one inclusion, descend a nef class annihilating the contracted ray and use (2). For the other, nef pullback and (2) apply directly. The target is projective canonical and the morphism is crepant. The functional (2) is the intrinsic linear term of Cartier Riemann–Roch, as established in [the canonical-target comparison](general-canonical-null-selection.md#the-intrinsic-riemannroch-functional).

For each effective curve constraint \(C_i\) on \(Z\), projection formula gives

\[
(f^*D)C_i=Df_*C_i.
\tag{6}
\]

The pushforward is either zero or a positive multiple of an effective curve on \(Y\). Combining (4)–(6) proves (1). Since all the constraints are nonnegative on the nef cone, their intersection is the zero face of their sum. The source and constrained target faces have exactly corresponding rational points.

The [singular-curve Chern correction](general-canonical-null-selection.md#the-singular-curve-correction) still makes every class of \(F_Y\) annihilate every singular curve of \(Y\). The curves in (1) are additional constraints. A traced inverse-flop curve can meet an exceptional divisor without being contained in it; after contraction it then becomes a curve through a singular point or through a point of a singular curve, rather than a component of the singular locus.

## Strict enlargement on an actual Calabi–Yau threefold

Let \(A=E_\zeta^3\), where \(E_\zeta=\mathbb C/(\mathbb Z+\mathbb Z\zeta)\) and \(\zeta^3=1\), \(\zeta\ne1\). Let

\[
p:Z\longrightarrow Q=A/\langle\zeta I\rangle
\]

be the smooth crepant resolution used in [the tangent-envelope construction](general-tangent-envelope-geometry.md#the-quotient-model). There are twenty-seven exceptional planes \(E_{ijk}\), and \(c_2(Z)=2\sum_{ijk}\ell_{ijk}\), with \(\ell_{ijk}\) a line in the corresponding plane.

Among the twenty-seven coordinate rational curves on \(Z\), choose the nine curves \(C_{jk}\) coming from the first elliptic factor, with the other two coordinates fixed by \(\zeta\). They are disjoint curves with normal bundle \(\mathcal O_{\mathbb P^1}(-1)^{\oplus2}\). Each plane \(E_{ijk}\) meets exactly one of these nine curves, transversely at one point. The curve description and normal bundles are recorded in [Filippini–Garbagnati, *A rigid Calabi–Yau 3-fold*, §1.3 and §4](https://arxiv.org/pdf/1102.1854).

Their simultaneous flop is projective. To see the required contraction, take the big semiample divisor whose map \(m_1\) contracts all twenty-seven coordinate curves, and add the pullback of an ample divisor from the quotient of the second and third elliptic factors. This second summand has degree zero on the chosen nine curves and positive degree on the other eighteen. The sum is big and semiample and contracts exactly the nine chosen curves. The map \(m_1\) and its ordinary double points are established in Proposition 3.3 and Remark 3.5 of the same source.

Denote the flopped model by \(X\) and the inverse curves by \(C^-_{jk}\). It is again smooth projective strict Calabi–Yau. Every plane transforms into

\[
E^-_{ijk}\simeq\operatorname{Bl}_{\mathrm{pt}}\mathbb P^2\simeq\mathbb F_1,
\qquad
c_2(X)E^-_{ijk}=-6+2=-4.
\tag{7}
\]

Its exceptional section is the inverse flop curve \(C^-_{jk}\). This description follows from the common blowup of the Atiyah flop: a surface transverse to the original curve is blown up at its intersection point, and the resulting exceptional curve maps onto the inverse flop curve.

The full-nullity theorem now forces every class of \(F_X\) to have degree zero on all \(C^-_{jk}\). Thus the reverse flop preserves all of \(F_X\), and (3) gives exactly

\[
F_X
\longleftrightarrow
F_Z\cap\bigcap_{j,k}C_{jk}^\perp.
\tag{8}
\]

The containment is strict. Since \(c_2(Z)=2\sum\ell_{ijk}\), a nef class is Chern-zero exactly when it is trivial on the exceptional planes, hence descends to \(Q\). On the abelian cover, these classes are represented by positive semidefinite Hermitian matrices \(M\). The degree on any \(C_{jk}\) is a positive fixed multiple of \(M_{11}\). Therefore (8) is precisely the matrix face

\[
\{M\succeq0:M e_1=0\},
\tag{9}
\]

inside the larger cone \(\{M\succeq0\}\). Here \(M_{11}=0\) is equivalent to \(M e_1=0\) for a positive semidefinite matrix.

The matrix \(\operatorname{diag}(0,1,1)\) gives a nonzero rational numerical-dimension-two class in the original face. The identity matrix instead gives a rational big Chern-zero nef class on \(Z\), but has positive degree on every \(C_{jk}\); its strict transform on \(X\) has negative degree on every inverse curve. Thus the failure to identify the two full faces occurs while the original face is nonzero.

Finally contract the twenty-seven planes by \(p:Z\to Q\). The target has only isolated singularities, so its singular-curve annihilator is all of \(N^1(Q)_{\mathbb R}\). The original face nevertheless retains the nontrivial constraints imposed by the images \(p(C_{jk})\). A rational big Chern-zero class on \(Q\) can therefore fail to give a nef class on the original \(X\), even though there are no singular-curve constraints to violate.

This example does not obstruct rational selection inside (9), which has many rational points. It proves that discarding the traced curve constraints changes the problem. Both threefolds in the example are already fibered; no finiteness counterexample is obtained.

## Chern compensation after one transverse flop

The following local birational argument supplies a positive case of constrained Chern positivity without requiring movable crepant pullback.

Suppose \(f:X\to Y\) contracts a plane \(E\simeq\mathbb P^2\) with normal bundle \(\mathcal O_E(-3)\). Let

\[
L=f^*D=P+aE,
\qquad a\ge0,
\tag{10}
\]

and suppose that \(P\) becomes nef after the Atiyah flop of a curve \(C\) meeting \(E\) transversely at one point. Assume \(PC=-u<0\); denote the transformed classes by \(P'\) and \(E'\), and the inverse curve by \(C'\). Then

\[
c_2(X)L\ge0.
\tag{11}
\]

Indeed, \(L|_E\equiv0\) gives \(P|_E=3a h\). On \(E'\simeq\mathbb F_1\), with \(h\) the pullback of a line and \(e\) the exceptional section, the common-blowup calculation gives

\[
P'|_{E'}=3a h-u e,
\qquad E'|_{E'}=-3h+e,
\qquad c_2(X')E'=-4.
\tag{12}
\]

Nefness of \(P'\) forces \(0<u\le3a\). Also

\[
P'C'=u,\qquad E'C'=-1,
\qquad c_2(X)P=c_2(X')P'+2u.
\tag{13}
\]

If \(u\ge a\), set \(t=(3a-u)/2\ge0\). The class \(Q=P'+tE'\) is nef: outside \(E'\), adding an effective divisor to \(P'\) preserves nonnegative curve intersections; on \(E'\), its restriction is

\[
Q|_{E'}=\frac{3(u-a)}2(h-e),
\]

which is nef. Hence \(c_2(X')P'\ge4t=2(3a-u)\). Equations (10) and (13), together with \(c_2(X)E=-6\), give

\[
c_2(X)L=c_2(X')P'+2u-6a\ge0.
\]

If \(u\le a\), the class \(Q=P'+uE'\) is nef by the same curve check, since \(Q|_{E'}=3(a-u)h\). Equation (13) makes it \(C'\)-trivial, so it flops back to the nef class \(P+uE\). Adding \((a-u)E\) yields \(L\), which is nef: it is nonnegative outside \(E\) and trivial on \(E\). Nef Chern positivity again proves (11).

Thus the Chern contribution of the movable part pays for the negative contribution \(-6a\) of the exceptional fixed part in this one-flop situation. The argument uses a nef completion on the transformed exceptional surface. A general sequence of flops does not yet have such a controlled completion.

## The constrained continuation

For the canonical target in (1), rational selection must take place in the retained exposed subface. Its classes annihilate the singular curves automatically, but the traced inverse-flop curves add independent conditions in general. The theorem gives exact rational-point equivalence with the source; it does not establish positivity on arbitrary movable classes satisfying those conditions.

For a movable target class whose crepant pullback has decomposition \(f^*D=P+N\), the relevant missing inequality is \(c_2(P)\ge-c_2(N)\), rather than vanishing of \(N\). The one-flop lemma proves a concrete instance. General compensation, preservation of a usable prime bound on the canonical target, and rational selection in the retained face remain open.

Continuation on 2026-10-27, thirty-seventh batch: The [full-face null-curve theorem](general-smooth-euler-zero-selector.md) now shows that, under its no-fully-null-prime hypothesis, every selected nef class in the entire Chern-zero face preserves every actual original null curve, including backward transport through a finite null-flop history. The [simultaneous prime shift](general-simultaneous-chern-zero-prime.md) uses this to retain the constraints when all zero primes are made fully null at once.
