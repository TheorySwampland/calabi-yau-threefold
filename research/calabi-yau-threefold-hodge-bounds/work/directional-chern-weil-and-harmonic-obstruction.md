# Directional Chern–Weil identity and harmonic obstruction

Status: batch32 exploration; complete deductions below are pending independent review. No endpoint rank bound is claimed.

This note tests whether \(c_2(X)\cdot D=0\) supplies the parallel geometry missing from the batch31 abelian argument. It gives three concrete results:

1. A semipositive harmonic representative of a nonzero square-zero class on a compact Ricci-flat Kähler manifold is parallel. Consequently the simply connected compact Calabi–Yau source \(X\) in the endpoint admits no such representative for any Ricci-flat metric.
2. A directional Chern–Weil identity measures curvature in a proposed kernel line by pairing \(c_2\) with the complementary rank-two orthogonal projection.
3. Harmonic intersection identities give an \(O(t)\) projection error in normalized \(L^2\), provided the harmonic representative of \(D\) is semipositive. Combining this with an explicit curvature-concentration estimate makes the directional curvature vanish asymptotically.

The last statement is a conditional analytic bridge. Neither harmonic semipositivity nor the required curvature-concentration control has been derived from the endpoint assumptions.

## Setting

Work on the smooth crepant model \(X\), explicitly assumed to be simply connected, with pullbacks of the accepted classes. The exclusion of a parallel flat factor below uses this assumption; the conditions \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\) alone do not provide it. Write

\[
W=\mathbb RD\oplus R,\qquad
AB=Q(A,B)D^2,\qquad Q(D,D)=1,
\]

where \(Q\) has signature \((1,r)\), \(D^3=0\), \(D^2\ne0\), and \(c_2(X)\cdot W=0\). Let \(H\) be an ample class and set

\[
\beta_t=D+tH,\qquad
\omega_t=\operatorname{CY}(\beta_t),\qquad
F_t=\beta_t^3,
\]

\[
a=D^2H>0,\qquad b=DH^2>0,\qquad c=H^3>0.
\]

Thus

\[
F_t=3at+3bt^2+ct^3,\qquad
V_t=\operatorname{Vol}(X,\omega_t)=F_t/6.
\]

The normalized measures \(d\mu=dV_{\omega_t}/V_t\) are independent of \(t\), because all Ricci-flat volume forms are proportional to the same holomorphic volume form. Tensor norms below still depend on \(\omega_t\).

## Harmonic square-zero class

**Proposition.** Let \((X,\omega)\) be compact Ricci-flat Kähler. If a nonzero real harmonic \((1,1)\)-form \(\eta\) is semipositive and \([\eta]^2=0\), then \(\eta\) is parallel.

Indeed, positivity and

\[
\int_X\eta^2\wedge\omega^{n-2}=0
\]

give pointwise rank at most one. Harmonicity and the Kähler identities make \(\Lambda_\omega\eta\) a constant \(s>0\). Hence \(\eta\) has rank one everywhere, with nonzero eigenvalue \(s\). Put \(p=\eta/s\). As an endomorphism relative to \(\omega\), \(p\) is a smooth orthogonal complex rank-one projection.

The form

\[
\omega'=\omega-2p
\]

is closed and is the fundamental form of an orthogonal almost complex structure \(J'\) for the same Riemannian metric: reverse the original complex structure on the image of \(p\), keeping it on the orthogonal complement. Thus \((g,J',\omega')\) is a compact almost-Kähler Einstein manifold with scalar curvature zero.

Sekigawa's theorem makes it Kähler, so \(J'\) is parallel. Since the original \(J\) is parallel, \(p\), and therefore \(\eta\), is parallel. The required external result is the theorem in §1 of Sekigawa, [*On some compact Einstein almost Kähler manifolds*](https://www.jstage.jst.go.jp/article/jmath1948/39/4/39_4_677/_pdf), J. Math. Soc. Japan 39 (1987), 677–684.

**Consequence for the simply connected endpoint source.** A parallel complex line distribution on a simply connected compact Ricci-flat manifold would split off a complete flat complex line on its universal cover, contradicting compactness. Therefore no nonzero boundary class \(L\in W\), with \(L^2=0\), has a semipositive harmonic representative for any Ricci-flat metric on this simply connected \(X\). This exclusion is not asserted for Calabi–Yau threefolds defined only by \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\).

This does not rule out smooth semipositive representatives which are not harmonic. It does rule out an exact positive harmonic lift of the Lorentz cone, even at negative rank at most three. A successful current construction must therefore use nonharmonic representatives, singular limits, or a genuinely degenerating estimate.

## Harmonic Gram identity

Let \(\eta_t(A)\) denote the \(\omega_t\)-harmonic representative of \(A\in W\). Put

\[
\ell(A)=Q(D,A),\qquad h(A)=AH^2.
\]

The trace and the Hodge-star formula on a Kähler threefold give

\[
\Lambda_t\eta_t(A)=\frac{3A\beta_t^2}{F_t}
=\frac{3(2ta\ell(A)+t^2h(A))}{F_t},
\]

\[
*\eta_t(B)=-\eta_t(B)\wedge\omega_t+
\frac{\Lambda_t\eta_t(B)}2\omega_t^2.
\]

Consequently

\[
\int_X\langle\eta_t(A),\eta_t(B)\rangle\,dV_t
=-taQ(A,B)
+\frac{3}{2F_t}
(2ta\ell(A)+t^2h(A))(2ta\ell(B)+t^2h(B)).
\]

After division by \(V_t\),

\[
\int_X\langle\eta_t(A),\eta_t(B)\rangle\,d\mu
\longrightarrow
4\ell(A)\ell(B)-2Q(A,B).
\]

The limiting bilinear form is positive definite on \(W\). Thus the harmonic representatives retain a nondegenerate normalized \(L^2\) Gram matrix during collapse. This supplies no pointwise positivity; the preceding proposition shows why it cannot be interpreted that way.

## Directional curvature identity

At a point of a Ricci-flat Kähler threefold, take a unitary coframe with

\[
\omega=e_1+e_2+e_3,\qquad
e_j=i\,dz_j\wedge d\bar z_j,\qquad
dV=e_1e_2e_3.
\]

Let \(\mathcal C=(i/2\pi)F_\nabla\) be the normalized curvature of the tangent Chern connection, with coefficients \(\mathcal C_{i\bar j}\). Use the convention

\[
c_2(\nabla)=-\tfrac12\operatorname{tr}(\mathcal C\wedge\mathcal C).
\]

The trace curvature and its contraction vanish:

\[
\operatorname{tr}\mathcal C=0,\qquad
\mathcal C_{1\bar1}+\mathcal C_{2\bar2}+\mathcal C_{3\bar3}=0.
\]

Write

\[
U=\sum_{a,b\leq2}\|\mathcal C_{a\bar b}\|^2,\quad
M=\sum_{a\leq2}\|\mathcal C_{a\bar3}\|^2,\quad
N=\|\mathcal C_{3\bar3}\|^2.
\]

Direct expansion gives

\[
\frac{c_2(\nabla)\wedge\omega}{dV}
=\tfrac12(U+2M+N),
\]

\[
\frac{c_2(\nabla)\wedge e_3}{dV}
=\tfrac12(U-N).
\]

Subtracting yields the useful identity

\[
\boxed{\quad
c_2(\nabla)\wedge(\omega-e_3)
=\sum_{i=1}^3\|\mathcal C_{i\bar3}\|^2\,dV.
\quad}
\]

Thus pairing with a rank-two orthogonal projection is nonnegative and measures curvature in its kernel line. For the tangent connection, Kähler curvature symmetry identifies the vanishing on the right with vanishing of curvature components involving that line.

The orthogonal-projection hypothesis matters. The Chern–Weil form need not pair nonnegatively with an arbitrary semipositive \((1,1)\)-form.

For example, consider the Ricci-flat algebraic Kähler curvature tensor determined by

\[
R_{1\bar1 1\bar1}=-2,\qquad
R_{2\bar2 2\bar2}=R_{3\bar3 3\bar3}=-1,
\]

\[
R_{1\bar1 2\bar2}=R_{1\bar1 3\bar3}=1,
\]

their Kähler symmetries, and all other independent entries zero. Its Ricci contraction vanishes. Ignoring the common positive normalization factor, its second Chern form has pairings

\[
(c_2\wedge e_1,\ c_2\wedge e_2,\ c_2\wedge e_3)
=(-1,4,4)\,dV.
\]

Hence \(c_2\wedge(e_1+\varepsilon e_2)<0\) for \(0<\varepsilon<1/4\), despite that test form being semipositive of rank two. This is a pointwise algebraic counterexample to a positivity inference, not a global Calabi–Yau counterexample.

## Total energy does not vanish on average

The preceding normalization gives

\[
\int_X\|\mathcal C_t\|^2\,dV_t
=2c_2(X)\beta_t=2t\,c_2(X)H.
\]

Although total energy is \(O(t)\), the volume is also \(O(t)\), and

\[
\int_X\|\mathcal C_t\|^2\,d\mu
=\frac{12t\,c_2(X)H}{F_t}
\longrightarrow\frac{4c_2(X)H}{a}.
\]

For the simply connected compact Calabi–Yau source \(X\), this limit is positive. Passing to volume-one metrics makes total \(L^2\) energy \(O(t^{2/3})\), but does not supply a noncollapsing estimate, a diameter bound, or critical curvature control in real dimension six.

Thus \(c_2D=0\) alone gives no conclusion that transverse curvature tends to zero. The directional identity is needed to isolate the components relevant to a kernel.

## Conditional projection estimate

Suppose, as an additional hypothesis, that the harmonic representative

\[
\eta_t=\eta_t(D)
\]

is semipositive along a sequence \(t\downarrow0\). Its cube vanishes pointwise because its cube is nonnegative and integrates to \(D^3=0\). Its rank is therefore at most two, and its constant trace is

\[
s_t=\frac{3(2at+bt^2)}{F_t}.
\]

Choose a measurable rank-two orthogonal projection \(p_t\) whose image contains that of \(\eta_t\). On the rank-two locus it is uniquely determined; on the rank-one locus choose any additional orthogonal direction. Pointwise,

\[
\|\eta_t-p_t\|^2=\|\eta_t\|^2-2s_t+2.
\]

The harmonic Gram formula gives the exact integrated defect

\[
\int_X\|\eta_t-p_t\|^2\,d\mu
=s_t^2-2s_t+2-\frac{6ta}{F_t}
\]

\[
=\frac{t^4(9b^2-6ac+6bct+2c^2t^2)}{F_t^2}
=O(t^2).
\]

Let \(\mathcal V_t\) be the sum of squared curvature components in the kernel line of \(p_t\), as in the directional identity. Since \([c_2(\nabla_t)]=c_2(X)\) and \([\eta_t]=D\),

\[
\int_Xc_2(\nabla_t)\wedge\eta_t=0.
\]

Consequently

\[
0\leq\int_X\mathcal V_t\,d\mu
\leq C\int_X
\|\mathcal C_t\|^2\|\eta_t-p_t\|\,d\mu.
\]

For example, Hölder's inequality yields

\[
\int_X\mathcal V_t\,d\mu
\leq C\|\mathcal C_t\|_{L^4(\mu)}^2
\|\eta_t-p_t\|_{L^2(\mu)}
=O\!\left(t\|\mathcal C_t\|_{L^4(\mu)}^2\right).
\]

Thus the additional estimate

\[
t\|\mathcal C_t\|_{L^4(\mu)}^2\longrightarrow0
\]

would force normalized directional curvature energy to vanish. Uniform normalized \(L^4\) curvature control is one sufficient condition. The known normalized \(L^2\) bound does not imply this: curvature can concentrate where the projection defect is concentrated.

Even this directional-energy conclusion is not yet a parallel subbundle. Passing from a measurable family \(p_t\) to a global holomorphic distribution requires derivative control, convergence compatible with the collapsing metrics, and control near the singular set.

## Numerical obstruction to the additional hypothesis

The semipositivity assumption in the previous section is itself restrictive. If the nonnegative eigenvalues of \(\eta_t\) are \(\lambda_1,\lambda_2,0\), then

\[
\int_X(\lambda_1-\lambda_2)^2\,d\mu
=s_t^2-\frac{12ta}{F_t}
=\frac{3t^4(3b^2-4ac)}{F_t^2}.
\]

Therefore semipositivity of this harmonic representative requires

\[
3(DH^2)^2\geq4(D^2H)(H^3).
\]

If equality holds, the two nonzero eigenvalues coincide everywhere. Then \(2\eta_t/s_t\) is a closed rank-two orthogonal projection form. Reversing the complex structure on its image and applying Sekigawa again makes the projection parallel. On the simply connected compact Ricci-flat source \(X\), its complementary parallel complex line is impossible. Hence harmonic semipositivity in this setting would require strict inequality.

This is a diagnostic for the proposed harmonic route, not a new inequality asserted for every nef \(D\). The endpoint assumptions have not been shown to impose it.

## What remains geometric

The calculation isolates a specific bridge:

\[
\text{semipositive harmonic }D
\quad+\quad
\text{curvature-weighted projection control}
\quad\Longrightarrow\quad
\text{vanishing kernel curvature energy}.
\]

It also shows why replacing these inputs by nefness and total Chern–Weil energy is invalid. The rational square-zero boundary classes cannot have exact semipositive harmonic representatives on the simply connected compact Ricci-flat source \(X\).

The rational face, the absence of square-null primes, and 1-ampleness have not supplied the missing positivity, concentration, or global-distribution estimates. No finite compatible current family, rigid interior class, or covering family of null curves has been constructed here.

For comparison, the batch31 abelian conclusion can be sharpened without any analytic estimate: its elliptic-quotient alternative pulls back curves from the projective quotient surface to square-null prime divisors. Therefore a nef real divisor class of numerical dimension two on an abelian threefold with no square-null prime is rigid. The present obstruction is precisely the absence of a justified parallel or algebraic kernel on the simply connected Calabi–Yau source.
