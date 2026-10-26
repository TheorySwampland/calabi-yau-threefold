# Rational selection from the conic deformation sheaf

Date: 2026-10-27. Status: an intrinsic virtual-Euler calculation and a rational selector for the nonempty rational \(A_1/V_4\) graph, with an extension beyond rational components. A selected-curve construction handles virtual Euler zero with an unmarked rational component. In the remaining all-elliptic case, an unstable inertia normal bundle also supplies a selector. The deductions await independent mathematical review. The result retains the same-target quotient hypothesis; it does not show that every canonical residual target has these local models.

## Result

Let \(f:X\to Y\) be a projective smooth strict Calabi–Yau crepant resolution. Assume that every singular germ of \(Y\) is a transverse \(A_1\) curve or

\[
\{uvw=t^2\}\subset\mathbb A^4,
\tag{CF1}
\]

the even-sign \(V_4\) quotient. Write \(C_i\) for the normalizations of its singular curves, \(g_i=g(C_i)\), \(r=\#\{C_i\}\), and \(v\) for the number of \(V_4\) points. Let \(d_i\) count enhancement branches on \(C_i\), including self-incidences, so that \(\sum_i d_i=3v\). Put

\[
S=\sum_i(g_i-1),\qquad
\eta_Y=\int_Y c_3^{\mathrm{vir}}(Y),\qquad
c_Y(D)=c_2(X)f^*D.
\tag{CF2}
\]

Let \(0\ne\beta\) be nef of numerical dimension two, with \(c_Y(\beta)=0\), and suppose that \(\beta\) has no fully null prime divisor on \(Y\). Alternatively, for the selection argument below, one may assume directly that \(\beta\) restricts amply to a general sufficiently ample surface. Let \(W\) be its minimal rational linear envelope. Assume that every tangent-representation Euler index of the canonical orbifold \(\mathcal Y\) vanishes:

\[
\chi\bigl(\mathcal Y,R(T_{\mathcal Y})\bigr)=0
\quad\text{for every algebraic representation }R\text{ of }\mathrm{SL}_3.
\tag{CF3}
\]

Then

\[
\boxed{
3v=-4S,\qquad
\eta_Y=-6S-8v=-\frac72v.
}
\tag{CF4}
\]

In particular, rational nef Chern-zero classes span \(W\) in either of the following cases:

* There is a \(V_4\) enhancement point, \(v>0\).
* Some singular-curve normalization is rational.

If \(v=0\), the second case follows from a positive correction attached to that one rational curve. Under (CF3), the only nonempty \(A_1/V_4\) configuration left outside these two conclusions is a disjoint union of smooth elliptic transverse-\(A_1\) curves.

In that remaining configuration, the [elliptic normal-bundle argument below](#an-elliptic-normal-bundle-selector) gives the same rational nef span if the rank-two normal bundle of any inertia curve in \(\mathcal Y\) is unstable. Thus a residual case with no such selector must have semistable normal bundles of degree zero on every elliptic inertia curve.

Every selected class annihilates all singular curves, every original \(\beta\)-null curve, and every retained rational curve functional from an earlier null-flop history. Numerical semiampleness and the established transport apply to these classes exactly as in the [full null-contraction theorem](general-full-null-contraction.md#exact-transport-of-the-rational-envelope).

For the nonempty rational graph of [rational inertia reduction](general-rational-inertia-graph.md#setup-and-result), (CF4) specializes to

\[
\boxed{
3v=4r,\qquad \eta_Y=-\frac{14}{3}r<0.
}
\tag{CF5}
\]

Thus this same-target rational quotient branch has a rational selector, including its low-valence components. Neither \(W^3\equiv0\) nor a rational point of the nef cone is assumed in this deduction. The vanishing in (CF3) concerns orbifold vector bundles; it does not imply that the virtual Euler number in (CF2) is zero.

## The actual deformation sheaf

Let \(B=\operatorname{Sing}(Y)_{\mathrm{red}}\), and put

\[
\mathcal Q=\mathcal Ext_Y^1(\Omega_Y^1,\mathcal O_Y).
\tag{CF6}
\]

This is an invertible sheaf on the reduced curve \(B\), viewed as a coherent sheaf on \(Y\). At a transverse \(A_1\) point, a hypersurface presentation \(xy-z^2=0\) gives the Jacobian quotient \(\mathcal O_B\). At (CF1), the Jacobian ideal is

\[
(vw,uw,uv,t),
\tag{CF7}
\]

whose quotient is the reduced three-axis ring

\[
\mathbb C[u,v,w]/(uv,uw,vw).
\tag{CF8}
\]

For a hypersurface, the local presentation of \(\Omega_Y^1\) identifies (CF6) with this Jacobian quotient tensored by the equation line. Consequently it is locally free of rank one over \(\mathcal O_B\). These local identifications glue because (CF6) is intrinsic; their transition maps are units of \(\mathcal O_B\). In particular, there is no additional point-supported summand or embedded structure in (CF6) at a \(V_4\) point.

Let \(\nu:\coprod_i C_i\to B\) be the normalization. The normalization quotient at (CF8) has length two: a function on the three normalized branches comes from (CF8) exactly when its three constant terms agree. This remains true when several branches have the same global label. Therefore

\[
\chi(\mathcal O_B)=\sum_i(1-g_i)-2v.
\tag{CF9}
\]

Tensoring the normalization sequence by the invertible sheaf \(\mathcal Q\) gives

\[
\chi(B,\mathcal Q)
=\sum_i\chi(C_i,\nu_i^*\mathcal Q)-2v.
\tag{CF10}
\]

## The degree on a normalized branch

Write \(\mathcal A_i=\nu_i^*\Omega_Y^1\). It is a vector bundle of rank four: in a local hypersurface presentation the differential of the defining equation vanishes identically on each singular branch. Its quotient onto \(\Omega_{C_i}^1\) has locally free kernel \(\mathcal N_i^*\) of rank three. Set

\[
J_i=\det\mathcal A_i,
\qquad
\det\mathcal N_i^*=J_i\otimes K_{C_i}^{-1}.
\tag{CF11}
\]

Locally embed \(Y\) as a hypersurface in a smooth fourfold. Adjunction and \(\omega_Y\simeq\mathcal O_Y\) identify its equation line on \(C_i\) with \(J_i^{-1}\). The local hypersurface description of (CF6) thus gives the intrinsic identification

\[
\nu_i^*\mathcal Q\simeq J_i^{-1}.
\tag{CF12}
\]

The transverse quadratic term of the defining equation is a section of \(\operatorname{Sym}^2\mathcal N_i^*\otimes J_i^{-1}\). Its Hessian determinant is therefore a section of

\[
(\det\mathcal N_i^*)^2\otimes J_i^{-3}
=J_i^{-1}\otimes K_{C_i}^{-2}.
\tag{CF13}
\]

It is nowhere zero on a transverse \(A_1\) branch away from enhancements. On the \(u\)-axis of (CF1), the transverse variables are \(v,w,t\), the quadratic form is \(uvw-t^2\), and its Hessian determinant is a nonzero constant times \(u^2\). The zero order is exactly two at every enhancement branch. If \(D_i\) is the reduced divisor of those \(d_i\) marked points on \(C_i\), then (CF12)–(CF13) prove

\[
\boxed{
\nu_i^*\mathcal Q\simeq K_{C_i}^{\otimes2}(2D_i),
\qquad
\deg\nu_i^*\mathcal Q=4g_i-4+2d_i.
}
\tag{CF14}
\]

The calculation takes place on one normalization branch at a time, so it includes global self-incidences. It also explains why the branch degree equals the ordinary exceptional Chern pairing from the [conic resolution calculation](general-conic-null-rational-selection.md#two-initial-estimates). It does not identify the whole deformation sheaf with a direct sum on the normalization: the length-two matching condition in (CF10) is essential.

Curve Riemann–Roch, (CF10), (CF14), and \(\sum d_i=3v\) now give

\[
\boxed{
\chi(B,\mathcal Q)
=\sum_i(3g_i-3+2d_i)-2v
=3S+4v.
}
\tag{CF15}
\]

## The virtual Euler identity

The cotangent sheaf of this generically smooth local complete intersection has a locally free resolution of length one. Its class is the virtual cotangent class. Its derived dual has cohomology sheaves \(T_Y\) in degree zero and \(\mathcal Q\) in degree one, and no higher cohomology sheaves. Serre duality for the perfect cotangent complex on the Gorenstein threefold with trivial canonical bundle therefore gives

\[
\chi(T_Y)-\chi(B,\mathcal Q)
=-\chi(\Omega_Y^1).
\tag{CF16}
\]

Local complete intersection Riemann–Roch, or the \(m=1,L=0\) instance of the [virtual cotangent character formula](general-adjoint-singular-selection.md#virtual-euler-estimate), gives

\[
\chi(\Omega_Y^1)=-\frac{\eta_Y}{2}.
\tag{CF17}
\]

Hence the general identity in these local models is

\[
\boxed{
\eta_Y=2\chi(T_Y)-6S-8v.
}
\tag{CF18}
\]

If \(\pi:\mathcal Y\to Y\) is the canonical orbifold, its coarse pushforward is exact in characteristic zero and \(\pi_*T_{\mathcal Y}=T_Y\). The latter equality follows on quotient charts by invariant derivations and extends reflexively across codimension two. Taking the standard representation in (CF3) therefore gives

\[
\chi(T_Y)=\chi(\mathcal Y,T_{\mathcal Y})=0.
\tag{CF19}
\]

This proves the first virtual-Euler expression in (CF4). No smoothing or global hypersurface embedding has been used. In particular, the calculation does not substitute the topological Euler number of \(Y\), the Euler number of \(X\), or an orbifold third Chern number for \(\eta_Y\).

## The representation relation

The [axis-normalizer formula](general-rational-inertia-graph.md#the-axis-normalizer-formula) applies without a rationality assumption on the \(C_i\). Every nonidentity stabilizer element in the present two local models has trace \(-1\), and the generic group is \(C_2\). The open curves have weight \(1/2\), and each \(V_4\) point has three nonidentity elements and weight \(1/4\). Its nontrivial trace coefficient is therefore

\[
\mu_{-1}
=\frac12\sum_i(2-2g_i-d_i)+\frac{3v}{4}
=\frac12\sum_i\left(2-2g_i-\frac{d_i}{2}\right)
=-S-\frac{3v}{4}.
\tag{CF20}
\]

The exact representation-index criterion makes (CF3) imply \(\mu_{-1}=0\). Thus \(3v=-4S\), and (CF18)–(CF19) give

\[
\eta_Y=-\frac72v.
\tag{CF21}
\]

If all curves are rational, \(S=-r\), yielding (CF5). More generally, if \(v=0\), then \(S=0\). Unless every \(g_i=1\), at least one \(g_i=0\); otherwise every summand \(g_i-1\) would be nonnegative and at least one would be positive. That rational component is smooth and disjoint from the other singular curves because there are no enhancement points.

Only (CF19) and (CF20) are needed from the all-index-zero hypothesis. This explicitly separates the ordinary virtual cotangent calculation from the orbifold representation calculation that supplies those two equations.

## Selection at negative virtual Euler number

Suppose \(v>0\). Equation (CF21) supplies \(\eta_Y<0\). All singularities are hypersurfaces, hence have embedding dimension four. The [null-incidence theorem](general-null-incidence-selection.md#result) supplies the ample surface restriction from the no-fully-null-prime premise. All hypotheses of the negative-Euler theorem in [adjoint selection](general-adjoint-singular-selection.md#result) are now satisfied, including its allowance for singular curves and divisorial crepant resolutions.

For clarity, its rational-point mechanism uses actual sheaves. Let

\[
F_m=\operatorname{Sym}^m\Omega_Y^1,
\qquad r_m=\binom{m+2}{2},
\qquad B_m=\frac{m(m+3)(2m+3)}{120}.
\tag{CF22}
\]

The cotangent projectivization is an integral Gorenstein fivefold; its relative Koszul resolution makes \(F_m\) an actual torsion-free sheaf with the virtual symmetric-cotangent class. The [adjoint vanishing transfer](general-dual-ideal-singular-selection.md#vanishing-transfer) gives

\[
H^{q\ge2}(Y,F_{m_j}\otimes L_j)=0
\tag{CF23}
\]

when \(L_j=t_j\beta+O(1)\), \(t_j\to\infty\), \(m_j\to\infty\), and \(m_j=o(t_j)\). For \(L\in W\), the exact Euler characteristic is

\[
\frac{\chi(Y,F_m\otimes L)}{r_m}
=\frac{L^3}{6}-B_m\eta_Y.
\tag{CF24}
\]

Indeed, both the intrinsic Chern functional and every singular-curve functional vanish on \(W\). A section of \(F_m\otimes L\) forces \(L\) to be pseudoeffective by the [tensor-section descent argument](general-adjoint-singular-selection.md#section-obstruction-without-smallness).

If the rational pseudoeffective classes did not span \(W\), bounded-error Cartier lattice approximants \(L_j=t_j\beta+O(1)\) would eventually lie outside their rational span. They would have no sections in (CF24), so (CF23) would force the Euler characteristic to be nonpositive. With \(m_j=\lfloor t_j^{3/4}\rfloor\), however, \(L_j^3=O(t_j^2)\), while \(-B_{m_j}\eta_Y\) is positive of order \(t_j^{9/4}\). This contradicts (CF24).

Thus rational pseudoeffective classes span \(W\). Pull them to \(X\) and apply [integral small-fixed-part selection](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class). It supplies integral nef Chern-zero classes whose rescaled limits approach \(f^*\beta\) and which span \(f^*W\); their nef descents span \(W\). This last step permits the actual finite exceptional support and its negative Chern charges. It does not assume that an arbitrary rational effective class in \(W\) is already movable, or that rational equations alone provide rational cone points.

## A selected curve at zero virtual Euler number

There is also a separate useful criterion without (CF3). Suppose the same ample-section and Chern-null hypotheses hold, \(\eta_Y=0\), and one smooth rational singular component \(C\) has \(d=0\) or \(d=1\). Such a component has no self-incidence. Put

\[
V=\mathbb P_Y(\Omega_Y^1),\qquad
B_C=\mathbb P_C(\Omega_Y^1|_C)\subset V.
\tag{CF25}
\]

The closed subscheme \(B_C\) is a smooth \(\mathbb P^3\)-bundle over \(C\), and is Cohen–Macaulay of codimension one in the Gorenstein fivefold \(V\). At a \(V_4\) point, take \(C\) to be the \(u\)-axis and use homogeneous cotangent coordinates \([a:b:c:d']\). The local presentation is

\[
V=\operatorname{Proj}
\frac{R[a,b,c,d']}{(vwa+uwb+uvc-2td')},
\qquad
R=\frac{\mathbb C[u,v,w,t]}{(uvw-t^2)}.
\tag{CF26}
\]

The actual ideal of \(B_C\) is \((v,w,t)\). Its quotient is \(\mathbb C[u][a,b,c,d']\), so the claimed smooth projective bundle is the scheme-theoretic quotient even at the enhancement. On every affine projective chart, the ambient local ring is Gorenstein of dimension five and the quotient is regular of dimension four. The depth lemma makes the ideal maximal Cohen–Macaulay. Intersections with the other two branch bundles do not change this quotient or introduce a conductor term into it.

For \(\mathcal I=\mathcal I_{B_C/V}\), set \(\mathcal M=\mathcal Hom_V(\mathcal I,\mathcal O_V)\). Codimension-one Gorenstein duality gives the actual exact sequence

\[
0\longrightarrow\mathcal O_V
\longrightarrow\mathcal M
\longrightarrow\omega_{B_C}(3\theta)
\longrightarrow0,
\qquad \theta=\mathcal O_V(1).
\tag{CF27}
\]

The sheaf \(\mathcal M\) is torsion-free of rank one. This is the [dual-ideal construction](general-dual-ideal-singular-selection.md#a-positive-codimension-one-fiber) applied to one chosen divisor; no union of all singular-curve inverse images is required.

Write \(\mathcal A=\Omega_Y^1|_C\), \(J=\det\mathcal A\), and \(p:B_C\to C\). Then

\[
\omega_{B_C}=p^*(K_C\otimes J)\otimes\mathcal O_{B_C}(-4\theta),
\]
\[
p_*\omega_{B_C}((m+3)\theta)
=\operatorname{Sym}^{m-1}\mathcal A\otimes K_C\otimes J,
\qquad R^{q>0}p_*=0
\quad(m\ge1).
\tag{CF28}
\]

Its cohomology in degrees at least two vanishes because it is pushed from a curve. Thus (CF23) transfers through (CF27) to \(E_m=\pi_*\mathcal M(m\theta)\). The latter is torsion-free, and restricts to \(\operatorname{Sym}^m\Omega_{Y_{\rm reg}}^1\), so the same tensor-section obstruction applies.

The exact [singular-curve correction](general-local-symmetric-defect-selection.md#hypersurface-singular-curve), together with \(\deg J=4-2d\) from (CF14), gives

\[
\boxed{
\frac{\Delta_m(C)}{r_m}
=\frac{m(m+2)}3-\frac{d\,m(m+3)}6
=\frac{(2-d)m^2+(4-3d)m}{6}.
}
\tag{CF29}
\]

Twisting by \(L\in W\) does not change this correction, since \(LC=0\). At \(\eta_Y=0\), the actual sheaf therefore satisfies

\[
\frac{\chi(Y,E_m\otimes L)}{r_m}
=\frac{L^3}{6}+\frac{\Delta_m(C)}{r_m}.
\tag{CF30}
\]

For \(d=0\) or \(1\), the correction is positive of quadratic order. Choose simultaneous Cartier lattice approximants

\[
L_j=t_j\beta+\delta_j,\qquad
t_j\to\infty,\qquad
\epsilon_j=\|\delta_j\|\to0,
\]
\[
m_j=\left\lfloor\max\{t_j^{3/4},t_j\epsilon_j^{1/4}\}\right\rfloor.
\tag{CF31}
\]

Then \(m_j\to\infty\), \(m_j=o(t_j)\), and \(L_j^3=O(t_j^2\epsilon_j)=o(m_j^2)\). If rational pseudoeffective classes failed to span \(W\), these approximants would eventually lie outside their span. The section obstruction and higher-cohomology vanishing would make (CF30) nonpositive, whereas (CF29)–(CF31) make it positive. Rational pseudoeffective classes therefore span \(W\), and the same smooth small-fixed-part argument gives a rational nef span.

Under (CF3), when \(v=0\) and not all components are elliptic, the rational component identified after (CF21) has \(d=0\), and \(\eta_Y=0\). This proves the remaining assertion in the result. The \(d=1\) calculation is an independent local criterion at virtual Euler zero; it is not needed for that all-index-zero specialization.

## A restriction on actual fixed-prime valuations

The following additional constraint uses the real residual class directly and does not depend on the Euler argument. Use the global conic resolution, put \(\alpha=f^*\beta\), and let \(A\) be a nonexceptional prime on a \(\mathbb Q\)-factorial target. Write

\[
f^*A=\widetilde A+N_A,
\qquad N_A=\sum_i m_iE_i,
\qquad m_i\ge0,
\qquad a_i=AC_i.
\tag{CF32}
\]

On a resolution of the normalization of \(\widetilde A\), the restriction of \(\alpha\) is nef and nonzero, since \(A\) is not fully \(\beta\)-null. Every restricted \(E_i\) is orthogonal to it. Surface Hodge index implies that the complete matrix \((\widetilde A E_iE_j)\) is negative semidefinite. Since

\[
f_*(E_iE_j)=0\quad(i\ne j),
\qquad f_*E_i^2=-2C_i,
\]

one obtains the necessary condition

\[
\boxed{
2\operatorname{diag}(a_i)+(N_AE_iE_j)_{i,j}\succeq0.
}
\tag{CF33}
\]

For an isolated rational \(d_i=0\) component, \(E_i^3=8\), so \(a_i\ge-4m_i\). For a rational \(d_i=1\) component whose sole enhancement has three distinct global labels \(i,j,k\), its diagonal inequality is

\[
2a_i+7m_i-m_j-m_k\ge0.
\tag{CF34}
\]

The off-diagonal entry in its row against \(j\) is \(-m_i-m_j+m_k\), so (CF33) also imposes the corresponding principal-minor inequalities. These restrictions concern valuations of an actual prime and its signed intersections with the singular curves. They are stronger than a condition on an arbitrary weighted incidence graph, but by themselves do not establish the missing Chern bound for stripping an arbitrary fixed part. The rational selector above instead supplies rational pseudoeffective directions before invoking the established small-fixed-part theorem.

## An elliptic normal-bundle selector

Retain (CF3) and all the numerical-dimension-two and ample-section hypotheses. Suppose now that \(v=0\) and every singular curve is elliptic. The curves are disjoint, \(\eta_Y=0\), and every exceptional prime has \(c_2(X)E_i=0\). In fact the ordinary Chern functional is nonnegative on every prime of \(X\): a nonexceptional prime with negative pairing would be fully \(\alpha=f^*\beta\)-null by the [negative-prime theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null), and would descend to a forbidden fully \(\beta\)-null prime. Thus, for every prime \(A\) of \(Y\), its exceptional pullback terms have zero Chern pairing and

\[
c_Y(A)=c_2(X)\widetilde A\ge0.
\tag{CF35}
\]

When \(c_2(X)\ne0\), the same [full-face theorem](general-full-chern-face-selection.md#the-full-face-product-structure) gives \(\alpha^2=\kappa c_2(X)\), hence \(\beta^2=\kappa c_Y\) downstairs. This transfers the product constraint but does not itself produce a rational point. The following cohomology argument supplies an additional geometric condition that does produce one.

Let \(\mathcal C\subset\mathcal Y\) be the reduced closed fixed substack over one elliptic component \(C\), equivalently its nonidentity inertia component. It is a \(\mu_2\)-gerbe over \(C\). Its normal bundle \(\mathcal N\) has rank two, the nontrivial \(\mu_2\) character acts on both normal directions, and adjunction gives

\[
\det\mathcal N\simeq K_C\simeq\mathcal O_C.
\tag{CF36}
\]

Here pullback to the gerbe is understood. Degree and semistability can be computed after a finite étale cover neutralizing the gerbe; the sign of a slope is independent of that choice. To justify this locally along \(C\), the [Kummer sequence](https://stacks.math.columbia.edu/tag/03PK), vanishing of the Brauer group of a smooth complex curve, and divisibility of \(\operatorname{Pic}^0(C)\) give \(H^2(C,\mu_2)=\operatorname{Pic}(C)/2\simeq\mathbb Z/2\); the curve calculation is recalled in [Feng, §2.1](https://math.stanford.edu/~conrad/Weil2seminar/Notes/L12-13.pdf#page=4). Thus the gerbe is a root gerbe of a line bundle, and an étale isogeny of even degree kills its class. Equivalently, tensor by its weight-one tautological line bundle and use the usual slope theory on \(C\). This neutralization is only over the inertia curve, not an assertion that the ambient orbifold is developable.

**Elliptic selector.** If \(\mathcal N\) is unstable, rational nef Chern-zero classes span \(W\), with all the retained null equations.

To prove this, distinguish the ordinary and orbifold symmetric cotangent sheaves:

\[
F_m=\operatorname{Sym}^m\Omega_Y^1,
\qquad
G_m=\pi_*\operatorname{Sym}^m\Omega_{\mathcal Y}^1,
\qquad
\mathcal Q_m=G_m/F_m.
\tag{CF37}
\]

The natural map \(F_m\to G_m\) is injective: \(F_m\) is torsion-free by the cotangent projectivization argument, and the map is an isomorphism on \(Y_{\rm reg}\). Hence (CF37) is an actual quotient supported on the singular curves. At \(\eta_Y=0\), (CF24) with \(L=0\) gives \(\chi(F_m)=0\), while (CF3) for the dual symmetric representation gives \(\chi(G_m)=0\). Thus

\[
\chi(Y,\mathcal Q_m\otimes L)=0
\quad\text{for every }L\in W.
\tag{CF38}
\]

Indeed, the Euler characteristic of a sheaf supported on curves changes under a line-bundle twist only by its generic lengths times the degrees on those curves, and all those degrees vanish on \(W\). This also accounts for infinitesimal support.

On \(\mathcal C\), the conormal sequence splits into its two stabilizer characters:

\[
\Omega_{\mathcal Y}^1|_{\mathcal C}
\simeq\Omega_C^1\oplus\mathcal N^*.
\tag{CF39}
\]

The first summand is invariant and the second has sign character. Exactness of tame coarse pushforward makes restriction of \(G_m\) onto the invariant part of \(\operatorname{Sym}^m(\Omega_{\mathcal Y}^1|_{\mathcal C})\) surjective. The image of \(F_m\) there is only \((\Omega_C^1)^{\otimes m}\): in transverse cover coordinates \(x,y\), the differentials of the coarse generators \(x^2,xy,y^2\) restrict to zero at \(x=y=0\). Since \(\Omega_C^1\simeq\mathcal O_C\), one obtains the actual quotient

\[
\boxed{
\mathcal Q_m\twoheadrightarrow
\bigoplus_{\ell=1}^{n}\operatorname{Sym}^{2\ell}\mathcal N^*,
\qquad n=\left\lfloor\frac m2\right\rfloor.
}
\tag{CF40}
\]

Every even symmetric power on the right has trivial stabilizer character and descends to a vector bundle on \(C\). No formal-neighborhood linearization or global quotient presentation is used in (CF39)–(CF40).

If \(\mathcal N\) is unstable, its positive Harder–Narasimhan line subbundle \(\mathcal L\) has degree \(a>0\); (CF36) makes its quotient \(\mathcal L^{-1}\). The extension splits, because

\[
\operatorname{Ext}^1(\mathcal L^{-1},\mathcal L)
=H^1(\mathcal C,\mathcal L^2)=0.
\tag{CF41}
\]

The square \(\mathcal L^2\) descends to a positive-degree line bundle on the elliptic curve, whose first cohomology vanishes. Thus \(\mathcal N\simeq\mathcal L\oplus\mathcal L^{-1}\). Project each summand of (CF40) onto its negative-degree weights. Their direct sum \(R_m\) is an honest vector bundle on \(C\), and

\[
\deg R_m
=-2a\sum_{\ell=1}^{n}\sum_{j=1}^{\ell}j
=-\frac{a\,n(n+1)(n+2)}3.
\tag{CF42}
\]

Compose (CF40) with this projection and let \(K_m\) be its kernel. Since \(LC=0\), elliptic Riemann–Roch and (CF38) give

\[
\chi(K_m\otimes L)
=-\chi(R_m\otimes L|_C)
=\frac{a\,n(n+1)(n+2)}3.
\]

The kernel is supported in dimension at most one. Therefore \(h^0(K_m\otimes L)\ge\chi(K_m\otimes L)\), and its injection into \(\mathcal Q_m\otimes L\) proves

\[
\boxed{
h^0(Y,\mathcal Q_m\otimes L)
\ge\frac{a\,n(n+1)(n+2)}3.
}
\tag{CF43}
\]

This lower bound is independent of whether the degree-zero restriction \(L|_C\) is torsion. A positive-degree quotient alone would not imply such a section bound. The negative-degree quotient in (CF42), together with the exact zero Euler characteristic of the whole quotient, is what supplies a positive-Euler kernel.

It remains to compare this local section growth with integral approximants. The [transverse big-envelope argument](general-exceptional-chern-correction.md#the-transverse-numerical-dimension-two-branch) already selects rational nef classes if \(\beta^2W\ne0\). Work in the remaining tangent case \(\beta^2W=0\). Suppose the rational pseudoeffective classes do not span \(W\), and choose simultaneous Cartier approximants

\[
L_j=t_j\beta+\delta_j\in W,\qquad
t_j\to\infty,\qquad
\epsilon_j=\|\delta_j\|\to0.
\tag{CF44}
\]

They eventually lie outside that rational span and are not pseudoeffective. The section obstruction applies to \(G_m\) as well as \(F_m\), so \(H^0(Y,G_m\otimes L_j)=0\). The exact sequence from (CF37) then injects \(H^0(\mathcal Q_m\otimes L_j)\) into \(H^1(F_m\otimes L_j)\).

Choose positive even integers \(m_j\) asymptotic to

\[
\max\{t_j^{1/2},t_j\epsilon_j\}.
\tag{CF45}
\]

Then \(m_j\to\infty\), \(m_j=o(t_j)\), and (CF23) applies. Moreover tangency gives

\[
L_j^3=3t_j\beta\delta_j^2+\delta_j^3
=O(t_j\epsilon_j^2+\epsilon_j^3)=o(m_j).
\tag{CF46}
\]

On the other hand, (CF23), (CF24), the absence of sections, and (CF43) imply

\[
-\frac{L_j^3}{6}
=\frac{h^1(Y,F_{m_j}\otimes L_j)}{r_{m_j}}
\ge
\frac{a\,n_j(n_j+1)(n_j+2)}{3r_{m_j}}
\sim\frac{a}{12}m_j.
\tag{CF47}
\]

This contradicts (CF46). Rational pseudoeffective classes therefore span \(W\), and smooth small-fixed-part selection again yields the asserted rational nef span. The proof uses the ordinary symmetric cotangent sheaf for vanishing and its orbifold hull for the section obstruction; it does not infer a global tensor from a normal-bundle decomposition on one curve.

If every \(\mathcal N\) is semistable, (CF40) supplies no negative-degree quotient of the required kind. The argument then makes no claim that a degree-zero local normal bundle produces a global product cover. Separately, the existing [uniform-ADE deformation reduction](general-deformation-inertia-reduction.md#reduction-of-the-uniform-ade-all-zero-branch) transports this all-elliptic configuration to a smooth Euler-zero representative with no fully null prime. That deformation statement is distinct from the same-target selector proved here.

## Boundary

The result closes the nonempty rational \(A_1/V_4\) all-index-zero quotient branch in numerical dimension two, and more generally the same local-model branch whenever it has an enhancement, a rational singular component, or an elliptic component with unstable inertia normal bundle. It preserves the minimal rational envelope and every retained null constraint. The enhancement-free all-elliptic configuration with semistable normal bundles, numerical dimension one without a suitable auxiliary class, and canonical targets not proved to have these quotient local models are not resolved by this note. No unconditional deformation-finiteness claim follows from this branch theorem alone.
