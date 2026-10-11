# Split correction Chern obstruction

Date: 2026-10-12. Status: an explicit surface construction and a conditional obstruction to projective semistable smoothing, with complete calculations below. Smoothability of the glued central spaces is not asserted. The argument is exploratory and awaits independent review.

## Result

The automorphisms left conditional in [mixed-boundary-obstruction.md](mixed-boundary-obstruction.md) can be realized on a special member of its exact fifteen-point surface family. On that fixed surface there are automorphisms \(\theta_n\), fixing the anticanonical elliptic curve pointwise, and decompositions

\[
h+\theta_n^*h+T=2D_n+U,
\]

where \(U\) is a fixed smooth rational \((-2)\)-curve, \(|D_n|\) is basepoint-free, a general member is smooth and irreducible, and

\[
D_n\cdot T=0,\qquad D_n^2\longrightarrow\infty.
\]

All three curves in a correction \(C_{n,1}+C_{n,2}+U\), with distinct general \(C_{n,i}\in|D_n|\), avoid \(T\). Blowing them up successively on the same cap corrects the full rational-interface normal class. The topological formula of [mixed-boundary-topology.md](mixed-boundary-topology.md) now gives \(b_2=1\), so the earlier zero-second-Betti obstruction no longer applies.

Nevertheless any proper analytic semistable smoothing with smooth total space and Calabi–Yau nearby fiber is non-Kähler. For a nonzero class \(\delta\) spanning the nearby second cohomology, the calculation gives

\[
\boxed{\delta^3=-4D_n^2<0,\qquad c_2\cdot\delta=2D_n^2>0.}
\tag{1}
\]

On a one-dimensional second cohomology space, the sign required for positive volume therefore gives negative Chern pairing. This contradicts the Ricci-flat Chern–Weil inequality for a compact Kähler manifold with vanishing first real Chern class.

This excludes this specified reducible correction construction as a projective counterexample. It does not exclude all decompositions of the same normal class, different distributions of the centers between the caps, or different caps.

## Actual surface and automorphism

Let \(T_0\subset\mathbf P^2\) be a smooth cubic. Choose a line meeting it transversely in distinct nonflex points \(p,q,r\). For each \(a\in\{p,q,r\}\), let \(a_1,\ldots,a_4\) be the four points for which the line \(aa_j\) is tangent to \(T_0\) at \(a_j\). These fifteen points are distinct: equality of tangent points for two centers would identify the centers by the elliptic group law, while a center being another's tangent point would contradict transverse intersection by the chosen line.

The cubic involution \(\sigma_a\), fixing the two residual cubic intersection points on each line through \(a\), has base multiplicities \((2,1,1,1,1)\) at this block. It lifts to an automorphism after the five blowups and fixes the cubic pointwise. It is a local isomorphism at the other ten marked points, so it lifts to the common surface

\[
S=\operatorname{Bl}_{Z}\mathbf P^2,\qquad
Z=\bigcup_{a=p,q,r}\{a,a_1,\ldots,a_4\}.
\]

These are [Blanc, *On the inertia group of elliptic curves in the Cremona group of the plane*, Proposition 12, Corollary 7, and Lemma 17](https://arxiv.org/pdf/math/0703804). Write \(h\) for the plane class, \(e_a\) for a center exceptional class, and \(s_a=\sum_{j=1}^4e_{a_j}\). The action is

\[
\begin{aligned}
\sigma_a^*h&=3h-2e_a-s_a,\\
\sigma_a^*e_a&=2h-e_a-s_a,\\
\sigma_a^*e_{a_j}&=h-e_a-e_{a_j},
\end{aligned}
\tag{2}
\]

and the other block classes are fixed. The strict cubic is

\[
T=3h-\sum_a(e_a+s_a),\qquad T^2=-6.
\]

Restriction of the first equation in (2) to the fixed cubic gives the line-bundle identity

\[
\sum_{j=1}^4a_j\sim2h|_{T_0}-2a.
\]

Since \(p+q+r\sim h|_{T_0}\), it follows that \(Z\sim5h|_{T_0}\). The restriction sequence for the plane cubic lifts a section with zero divisor \(Z\) to a plane quintic. Its intersection with \(T_0\) is precisely the reduced set \(Z\). Thus this \(S\) is one of the complete-intersection fifteen-point surfaces required by the mixed-cap construction. General lifts to the ambient quintic give the smooth cap blowup centers used there.

The strict transform of the chosen line is

\[
U=h-e_p-e_q-e_r,
\qquad U^2=-2,
\qquad U\cdot T=0.
\]

It is a smooth rational curve, and (2) shows that every \(\sigma_a\) fixes its class. The curves \(U\) and \(T\) are disjoint.

## Growing half correction

Put \(f_a=2e_a+s_a\). On the span of \(h,f_p,f_q,f_r\), choose \(\theta\) so that its pullback is \(\sigma_p^*\sigma_q^*\sigma_r^*\). In that ordered basis its matrix is

\[
M=\begin{pmatrix}
27&8&24&72\\
-9&-3&-8&-24\\
-3&0&-3&-8\\
-1&0&0&-3
\end{pmatrix}.
\tag{3}
\]

Direct multiplication gives characteristic polynomial

\[
(x-1)(x+1)(x^2-18x+1).
\]

For positive odd \(n\), write

\[
v_n=(\theta^n)^*h=d_nh-\sum_a k_{n,a}f_a.
\]

The matrix modulo two has square the identity and sends \(h\) to \(h+f_p+f_q+f_r\). Thus every \(k_{n,a}\) is odd. Preservation of \(T\) gives \(d_n=2\sum_a k_{n,a}+1\), so \(d_n\equiv3\pmod4\). The degree sequence is explicitly

\[
d_n=\frac85(\lambda^n+\lambda^{-n})-2-\frac15(-1)^n,
\qquad\lambda=9+4\sqrt5.
\tag{4}
\]

For example \(d_0,d_1,d_2,d_3=1,27,513,9243\); the characteristic polynomial verifies (4) from these initial values. In particular the degrees tend to infinity. This is also consistent with the dynamical-degree calculation in [Blanc, *Dynamical degrees of (pseudo)-automorphisms fixing cubic hypersurfaces*, §2, Remark 2.4](https://arxiv.org/pdf/1204.4256).

Define

\[
D_n=\frac{h+v_n+T-U}{2}
=\frac{d_n+3}{2}h
-\sum_a k_{n,a}e_a
-\sum_a\frac{k_{n,a}+1}{2}s_a.
\tag{5}
\]

It is an integral divisor class. The same restriction identities give

\[
D_n|_T\simeq\mathcal O_T,
\]

because the coefficient of \(h|_T\) after restriction is \(-1\), while the remaining divisor is \(p+q+r\).

The class is nef. Indeed,

\[
2D_n=v_n+T+e_p+e_q+e_r.
\]

For any irreducible curve other than \(T,e_p,e_q,e_r\), all four terms have nonnegative intersection: \(v_n\) is nef and the other terms are effective distinct curves. Its intersection with \(T\) is zero. On a center exceptional curve, the contributions from \(T\) and that exceptional curve cancel, leaving the nonnegative intersection with \(v_n\).

Since \(v_n\cdot U=h\cdot U=1\), direct intersection gives

\[
D_n^2=\frac{d_n+1}{2}>0,\qquad
h\cdot D_n=\frac{d_n+3}{2}=D_n^2+1,\qquad
D_n\cdot U=2.
\tag{6}
\]

## Smooth center

The integral class \(D_n\), rather than just a multiple, is basepoint-free. Here is the precise anticanonical-surface input. For a nef class \(D\) with \(D\cdot T=0\) and \(D|_T\simeq\mathcal O_T\), [Harbourne, *Anticanonical Rational Surfaces*, Theorem III.1(c),(d), with Lemma III.8(b)](https://arxiv.org/pdf/alg-geom/9509001) says that either \(|D|\) is basepoint-free, or its fixed part is a smooth rational \((-2)\)-curve \(R\) and

\[
D=aC+R,\qquad a>1,\qquad C^2=K_SC=0,\qquad C\cdot R=1,
\]

where \(C\) is reduced and irreducible. The other fixed-part alternative is excluded by the trivial restriction to \(T\).

In the latter case \(C\) has arithmetic genus one and plane degree at least three: an irreducible curve of plane degree one or two has a smooth rational strict transform. Thus

\[
D_n^2=2a-2,\qquad
hD_n\ge3a,
\]

contradicting \(hD_n=D_n^2+1=2a-1\). Hence \(|D_n|\) is basepoint-free. Its positive square makes its image a surface, so a general member is smooth and irreducible by Bertini. It avoids \(T\), and its genus is

\[
g_n=1+\frac{D_n^2}{2}=\frac{d_n+5}{4}\longrightarrow\infty.
\tag{7}
\]

Choose distinct general members \(C_1,C_2\), transverse to each other and to \(U\), with no common point of all three. Their total class is

\[
C_1+C_2+U=h+v_n+T.
\tag{8}
\]

## Second cohomology

Use \(\theta_n=\theta^n\) to identify the rational interface of the mixed caps. On the first cap blow up \(C_1\), then the strict transform of \(C_2\), then the strict transform of \(U\). Each center remains smooth on the unchanged strict-transform interface \(S\). All avoid the cubic interface. Equation (8) supplies the required normal-bundle correction; it does not by itself prove analytic smoothability.

The notation of [mixed-boundary-topology.md](mixed-boundary-topology.md) gives

\[
W=\operatorname{span}_{\mathbf Q}\{2h+T,2v_n+T\}.
\]

The class \(U\) is not in \(W\). Its intersections with both generators are two. Since their squares are ten and their mutual intersection is \(4d_n+6>10\), equality of these two intersections would force an element of \(W\) to lie on the positive-square ray of their sum. That cannot describe \(U^2=-2\).

Equation (8) shows \([D_n]\equiv-[U]/2\pmod W\). Thus the three correction classes have rank one modulo \(W\). The earlier collapse calculation applies to any proper analytic semistable smoothing with smooth total space and yields

\[
b_1=0,\qquad b_2=3-1-1=1.
\tag{9}
\]

Let \(F_1,F_2\) denote the total transforms of the first two new exceptional divisors on the first cap. Their difference restricts trivially to both boundary surfaces: on \(S\) the restriction is \(C_1-C_2\sim0\), and on the cubic boundary both restrictions vanish. The trivializations can be matched along their connected intersection \(T\). Hence \(F_1-F_2\), with the trivial bundle on the other two caps, defines a line bundle on the central fiber and a class \(\delta\) on the nearby topological fiber under the collapse map.

## Blowup calculation

For a blowup \(\pi:\widetilde V\to V\) of a smooth threefold along a smooth curve \(C\), with exceptional divisor \(F\), the required formulas are

\[
F^3=-\deg N_{C/V},\quad
(\pi^*L)^2F=0,\quad
\pi^*L\,F^2=-L\cdot C,
\tag{10}
\]

and

\[
c_2(\widetilde V)\pi^*L=c_2(V)L+L\cdot C,
\qquad c_2(\widetilde V)F=-K_V\cdot C.
\tag{11}
\]

The first line follows by restricting to the projective normal bundle. For the first identity in (11), restrict to a general smooth divisor in a sufficiently positive class: its strict transform blows up one point for every intersection with \(C\), so its Euler number increases by \(L\cdot C\), while its cubic and canonical-square terms do not change. Linearity extends the identity to every divisor class. For the second identity, use \(e(F)=4-4g(C)\), the tangent sequence on \(F\), \(K_{\widetilde V}=\pi^*K_V+F\), and \(\deg N_{C/V}=-K_VC+2g(C)-2\).

Write \(m=D_n^2\), and let \(V\) be the cap before these three new blowups. Since \(C_1,C_2\) have the same class on \(S\), they have the same genus and the same intersections with divisors from \(V\). Set \(a=\deg N_{C_1/V}\). After the first blowup the normal degree of the second center is \(a-m\). Before the third blowup, (10) gives

\[
F_1^3=-a,\qquad F_1^2F_2=0,\qquad
F_1F_2^2=-m,\qquad F_2^3=-a+m.
\]

Therefore

\[
(F_1-F_2)^3=-4m.
\tag{12}
\]

Similarly, (11) gives

\[
c_2(V_2)F_1=-K_VC_1+m,\qquad
c_2(V_2)F_2=-K_VC_2-m,
\]

and hence \(c_2(V_2)(F_1-F_2)=2m\). The third blowup leaves the cube unchanged and changes this Chern pairing by

\[
(F_1-F_2)\cdot U=(C_1-C_2)\cdot U=0.
\tag{13}
\]

## Nearby Chern sign

On each of these caps the boundary has two smooth components with intersection \(T\), and \(K_V+B=0\). Thus

\[
c_2\bigl(T_V(-\log B)\bigr)=c_2(V)-[T].
\]

The class \(F_1-F_2\) has zero pairing with \(T\). Its logarithmic Chern pairing is consequently the ordinary value \(2m\) just computed.

The relative logarithmic tangent bundle is a vector bundle on the smooth total space of a semistable family and restricts to the ordinary tangent bundle on a smooth fiber. Specialization of its characteristic classes and of the fundamental class therefore computes the nearby pairing by summing over central components. The same specialization computes the cube of a central cohomology class. These are topological characteristic-class identities; no Kähler Hodge-degeneration theorem is used. Only the first cap contributes for \(\delta\), so (12)–(13) prove (1). In particular \(\delta\ne0\), and (9) makes it a generator of \(H^2(M,\mathbf R)\).

If a nearby Calabi–Yau fiber \(M\) were Kähler, write a Kähler class as \(x\delta\). Positive volume and (1) force \(x<0\), whereas

\[
c_2(M)\cdot(x\delta)=2mx<0.
\]

The Ricci-flat metric in that Kähler class has nonnegative Chern–Weil pairing, a contradiction. Thus no such smoothing has a projective nearby Calabi–Yau fiber.

The Euler formula of the preceding topology note additionally gives

\[
e(M)=-190+6-4g_n=-189-d_n,
\qquad b_3(M)=193+d_n.
\]

These are conditional smoothing invariants, not evidence of an existing smoothing. They show exactly why retaining \(b_2=1\) and obtaining growing third Betti number do not suffice: the surviving class has the wrong cubic/Chern sign for the projective target.

The subsequent [repeated-correction theorem](repeated-correction-obstruction.md) removes the order and placement restriction for these two equal numerical positive-genus centers. For arbitrary distribution between the two caps, it gives \(\delta^3=-4m-r\), \(c_2\delta=2m+2r\), where \(r\ge0\) records the relevant other intersections. It excludes a Kähler nearby fiber whenever the conditional second Betti number is one, including every placement of the present \(2D_n+U\) correction. Separately, [ample matching for arbitrary corrections](mixed-correction-ample-bound.md) excludes every nontrivial word in this actual cubic-involution subgroup when the central fiber itself is projective. Neither extension settles unrelated corrections on a nonprojective central fiber.
