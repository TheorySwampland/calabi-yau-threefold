# A compact Picard-rank-one comparison with Stenzel bubbling

Date: 2026-10-14. Status: an explicit construction and a proved application of a published metric theorem. This gives an actual compact degeneration with Picard rank one, \(b_3=44\), and unbounded Stenzel neck depth. It does not give a sequence in the unresolved \(c_2H=12\), primitive very ample, degree-tending-to-infinity stratum.

## Result

There is a projective polarized smoothing \((X_t,H_t)\), \(0<|t|<\varepsilon\), of a threefold with exactly one ordinary double point, such that

\[
K_{X_t}\simeq\mathcal O_{X_t},\qquad
h^1(X_t,\mathcal O_{X_t})=h^2(X_t,\mathcal O_{X_t})=0,
\]

\[
\operatorname{Pic}(X_t)/\operatorname{tors}=\mathbf Z[H_t],\qquad
H_t^3=1,\qquad c_2(X_t)H_t=10,
\tag{1}
\]

and

\[
(h^{1,1},h^{2,1})=(1,21),\qquad b_3=44.
\tag{2}
\]

Along a positive real smoothing ray, the Ricci-flat Kähler metrics in \(c_1(H_t)\) have a smooth Stenzel bubble on \(T^*S^3\), at a length scale comparable to \(t^{1/3}\). Their volume is \(1/6\), their total \(L^2\) curvature energy is constant, and their total \(L^3\) curvature energy tends to infinity. Their neck depth is unbounded.

The construction below is an explicit application of the metric theorem, not an assertion that this particular one-node quotient family was constructed in its source.

This comparison proves that Picard rank one, the bound \(b_3\le74\), fixed volume, and fixed total \(L^2\) curvature do not exclude exact Stenzel bubbles or bound neck depth. Its primitive polarization has only one section and is not very ample. Thus it does not contradict the remaining degree problem or its vanishing-energy normalization. The stronger two-period exclusion in [primitive-two-period-bubble.md](primitive-two-period-bubble.md) is consistent with this example: the Stenzel Kähler form is exact.

## An equivariant nodal quintic

Let \(\zeta\) be a primitive fifth root of unity. On \(\mathbf P^4\), let \(G\simeq\mathbf Z/5\mathbf Z\) act by

\[
g[z_0:z_1:z_2:z_3:z_4]
=[z_0:\zeta z_1:\zeta^2z_2:\zeta^3z_3:\zeta^4z_4].
\tag{3}
\]

Every nonidentity element has five distinct eigenvalues, so its projective fixed points are precisely the coordinate points. Consider

\[
F_0(z)=\sum_{j=0}^4z_j^5-5z_0z_1z_2z_3z_4.
\tag{4}
\]

This polynomial is \(G\)-invariant, and its hypersurface avoids all coordinate points. The action is therefore free, including at its singular points.

The singular locus consists of \(125\) points. Indeed, the gradient equations first imply that every coordinate is nonzero. In the chart \(z_0=1\), they become

\[
z_j^5=1\quad(1\le j\le4),\qquad z_1z_2z_3z_4=1.
\tag{5}
\]

There are \(5^3\) solutions. At any such point, replacing each affine coordinate by its value there times a new coordinate identifies the local equation with the one at \((1,1,1,1)\). The affine Hessian there is

\[
25I_4-5J_4,
\tag{6}
\]

where \(J_4\) is the all-ones matrix. Its eigenvalues are \(25,25,25,5\), so all singularities are ordinary double points. The quotient initially has \(25\) nodes.

## Retaining exactly one quotient node

Set

\[
M_0=z_0^5,\qquad M_1=z_0^3z_1z_4,\qquad
M_2=z_0^2z_1^2z_3,
\qquad f=M_1+M_2-2M_0.
\tag{7}
\]

These are invariant quintic polynomials. At a node normalized by \(z_0=1\), put

\[
a=z_1z_4,\qquad b=z_1^2z_3.
\]

Both are fifth roots of unity. The pair \((a,b)\) separates the \(G\)-orbits of nodes. To check this, suppose two nodes have the same pair and write \(\lambda_j\) for their coordinate ratios. The equalities give

\[
\lambda_4=\lambda_1^{-1},\quad
\lambda_3=\lambda_1^{-2},\quad
\lambda_2=\lambda_1^2.
\]

Since \(\lambda_1^5=1\), these ratios describe exactly the action (3).

The value of \(f\) is \(a+b-2\). Because \(|a|=|b|=1\), this vanishes precisely when \(a=b=1\). Thus \(f\) vanishes at the orbit of \(p=(1,1,1,1)\), and is nonzero at all other node orbits.

In the chart \(z_0=1\), the implicit function theorem and (6) give a unique critical point \(p(s)\) of \(F_0+s f\) near \(p\), varying holomorphically with \(s\). Define its compensating critical value by

\[
A(s)=-\bigl(F_0+s f\bigr)(p(s)),\qquad
F_s=F_0+s f+A(s)M_0.
\tag{8}
\]

Here \(M_0=1\) in the chosen chart, so adding \(A(s)M_0\) does not change the critical point. It makes its critical value zero. We have \(A(0)=A'(0)=0\). More explicitly, \(\nabla f(p)=(3,0,1,1)\) and \((25I_4-5J_4)^{-1}=(I_4+J_4)/25\), which give

\[
A(s)=\frac{18}{25}s^2+O(s^3).
\tag{9}
\]

At any other original node \(q\), the analogous critical value is

\[
s f(q)+O(s^2),
\]

which is nonzero for sufficiently small nonzero \(s\). Hence those nodes smooth. The critical point near \(p\) remains Morse, as do its four translates. There are no new singular points elsewhere: the complement of small neighborhoods of the original finite singular locus is compact, and smoothness persists there under small coefficient perturbations.

Choose a sufficiently small fixed \(s_*\ne0\). The quintic \(Y_*=(F_{s_*}=0)\) has exactly five nodes forming one free \(G\)-orbit. It still avoids the coordinate points. Therefore

\[
X_*=Y_*/G
\]

has exactly one ordinary double point.

Finally, use the algebraic pencil

\[
Y_t=\{F_{s_*}+tM_0=0\},\qquad X_t=Y_t/G.
\tag{10}
\]

At each remaining node, \(M_0=1\), so this smoothing is transverse. For sufficiently small \(t\ne0\), \(Y_t\) and \(X_t\) are smooth. The parameter-dependent holomorphic Morse lemma identifies the quotient family near its one node with

\[
\{w_1^2+w_2^2+w_3^2+w_4^2=t\}\longrightarrow\mathbb D,
\tag{11}
\]

after an invertible analytic parameter change and a harmless sign change. Thus no extension of a single-node metric theorem to simultaneous nodes is needed.

## Polarization and topology

The natural \(G\)-linearization of \(\mathcal O_{\mathbf P^4}(1)\) descends its restriction to the free quotient family. Denote the descended ample line bundle by \(H_t\). The quotient is projective; flatness follows either from the local free quotient or from exactness of taking invariants in characteristic zero.

The determinant of (3) is \(\zeta^{10}=1\). Since all defining quintics are invariant, the residue holomorphic three-form is invariant as well. Relative adjunction upstairs and descent therefore give a trivial relative canonical bundle downstairs. The central ordinary double point is normal and canonical.

For a smooth quintic \(Y_t\), let \(h=c_1(\mathcal O_{Y_t}(1))\). The tangent sequence gives

\[
c(TY_t)=\frac{(1+h)^5}{1+5h},\qquad
\int_{Y_t}h^3=5,
\]

so \(c_2(Y_t)=10h^2\) and \(\chi(Y_t)=-200\). The quotient map has degree five and is étale. Consequently

\[
H_t^3=1,\qquad c_2(X_t)H_t=10,\qquad \chi(X_t)=-40.
\tag{12}
\]

Lefschetz gives \(h^{1,1}(Y_t)=1\), and the quotient has \(h^{1,1}(X_t)=1\). Its \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) vanish by pullback to the quintic. It follows that \(h^{2,1}(X_t)=21\) and \(b_3(X_t)=44\).

The exponential sequence identifies \(\operatorname{Pic}(X_t)\) with \(H^2(X_t,\mathbf Z)\), so the Picard group modulo torsion has rank one. If \(H_t\equiv kL\) for a positive primitive generator \(L\), then \(1=H_t^3=k^3L^3\). Integrality forces \(k=1\). Finally, Kodaira vanishing and Riemann–Roch give

\[
h^0(X_t,H_t)=\frac{H_t^3}{6}+\frac{c_2(X_t)H_t}{12}=1.
\tag{13}
\]

Thus the polarization is primitive and ample, and is not very ample.

## The metric theorem and its application

The primary metric source is [Benabida, *Asymptotics for resolutions and smoothings of Calabi–Yau conifolds*, Theorem C, Example 1.4, and Section 5.3.2](https://arxiv.org/html/2503.16702v3), published in [*Communications in Mathematical Physics* 407, article 71 (2026)](https://doi.org/10.1007/s00220-026-05578-5).

The relevant hypotheses are a projective polarized smoothing with trivial relative canonical bundle; a local affine smoothing compatible with positive cone weights; and an AC Calabi–Yau model that is \(i\partial\bar\partial\)-exact outside a compact set. Theorem C gives a polyhomogeneous family whose rescaled restriction at the new boundary face is the AC metric. Section 5.3.2 constructs the family in the polarization class and then makes potential corrections.

For (11), the coordinate weights are \(3/2\), the parameter weight is \(3\), and the Stenzel metric has a global Kähler potential. Example 1.4 explicitly verifies these model hypotheses. The compact conical metric and its expansion follow from the paper's Theorem A and the conical-metric result stated as Theorem 3.21. None of these hypotheses requires simple connectedness.

The family (10) satisfies the remaining algebraic hypotheses by the preceding construction. Applying the theorem to its quotient, and rescaling the conventional \(2\pi c_1(H_t)\) normalization by \(1/(2\pi)\), gives Ricci-flat forms \(\omega_t\in c_1(H_t)\) and embeddings from every fixed compact subset of the Stenzel manifold for which

\[
\lambda(t)^{-2}g_t\longrightarrow g_{\mathrm{St}},
\qquad \lambda(t)\asymp t^{1/3},
\tag{14}
\]

smoothly along a positive real parameter ray. The comparison constant absorbs the local volume-form normalization and the analytic parameter change.

Equation (12) gives

\[
\operatorname{Vol}(X_t,g_t)=\frac16,\qquad
\int_{X_t}|\operatorname{Rm}_{g_t}|^2\,dV_{g_t}
=10C_{\mathrm{CW}},
\tag{15}
\]

where \(C_{\mathrm{CW}}>0\) is the universal Chern–Weil constant for the chosen curvature norm.

## Curvature and neck depth

Let \(g_C=dr^2+r^2h\) be the Stenzel asymptotic cone, with link \(Y\simeq S^2\times S^3\). Put

\[
B_p=\int_Y |\operatorname{Rm}_{g_C}|_{r=1}^{p}\,dV_h>0.
\]

Cone homogeneity gives the exact identities

\[
\int_{r<\rho<R}|\operatorname{Rm}_{g_C}|^2\,dV
=\frac{B_2}{2}(R^2-r^2),
\qquad
\int_{r<\rho<R}|\operatorname{Rm}_{g_C}|^3\,dV
=B_3\log(R/r).
\tag{16}
\]

The [Conlon–Hein Stenzel asymptotic-rate result, Section 5.4](https://arxiv.org/abs/1205.6347), gives rate \(-3\) in complex dimension three, with derivative estimates. Consequently, on the complete Stenzel model,

\[
\int_{\{r\le R\}}|\operatorname{Rm}|^2\,dV
=\frac{B_2}{2}R^2+O(1),
\qquad
\int_{\{r\le R\}}|\operatorname{Rm}|^3\,dV
=B_3\log R+O(1).
\tag{17}
\]

Every fixed large model annulus is present in (14) for all sufficiently small \(t\). Taking successively larger model annuli proves unbounded neck depth. Since \(L^3\) curvature is scale invariant in real dimension six, (14) and (17) also prove

\[
\lim_{t\to0}\int_{X_t}|\operatorname{Rm}_{g_t}|^3\,dV_{g_t}=+\infty.
\tag{18}
\]

This implication uses only convergence on each fixed compact model subset: given any proposed upper bound, first choose a model truncation whose \(L^3\) energy exceeds it, and then take \(t\) sufficiently small. It does not assume uniform convergence on expanding domains.

## Why the Euler number does not control the neck

On any six-dimensional metric cone,

\[
R(\partial_r,\cdot)=0.
\]

In a frame with first vector \(\partial_r\), the curvature matrix has a zero radial row and column. Every term in its Euler Pfaffian therefore vanishes. Thus the Euler six-form, or equivalently the top Chern form in the Kähler setting, is identically zero on the exact cone. This holds while the second integral in (16) grows logarithmically.

For an AC metric with derivative decay rate \(-\nu<0\), the curvature error is \(O(r^{-2-\nu})\). Since the cone Pfaffian is zero and the Pfaffian is cubic in curvature, the Euler density is \(O(r^{-6-\nu})\). Its absolute tail is integrable, with bound \(O(R^{-\nu})\) beyond radius \(R\). In particular, even the absolute Euler-density integral on the Stenzel model stays finite as the truncation radius tends to infinity. A bound on \(b_3\), or on the Euler characteristic, supplies no critical-curvature bound through this characteristic form.

## The vanishing three-period

For the local smoothing \(Q_\tau=\{\sum_{j=1}^4z_j^2=\tau\}\), choose the residue normalization

\[
\Omega_\tau=\operatorname{Res}_{Q_\tau}
\frac{dz_1\wedge dz_2\wedge dz_3\wedge dz_4}{\sum z_j^2-\tau}.
\]

For positive \(\tau\), its restriction to the real sphere of radius \(\sqrt\tau\) is, up to orientation, \(1/(2\sqrt\tau)\) times the Euclidean volume form. Therefore

\[
\left|\int_{S^3_{\sqrt\tau}}\Omega_\tau\right|=\pi^2\tau.
\tag{19}
\]

This constant depends on the chosen normalization of the residue; only its nonzero linear dependence on \(\tau\) is used. The dilation \(D_a:z\mapsto az\) satisfies \(D_a^*\Omega_{a^2}=a^2\Omega_1\). Compatibility of the Calabi–Yau volume forms makes the corresponding metric scale by \(a^{4/3}\), so the core length scale is \(\tau^{1/3}\) and its calibrated three-volume scales cubically in that length.

Unlike the integral Kähler two-period in [primitive-two-period-bubble.md](primitive-two-period-bubble.md), a holomorphic three-form period is a continuously varying complex number. In the actual compact family above, a nonzero vanishing period tends to zero while the integral middle-cohomology rank remains \(44\). Thus small fixed \(b_3\) gives no positive lower bound for this period.

## The boundary of the comparison

The Stenzel manifold retracts onto \(S^3\), so \(H^2(T^*S^3,\mathbf R)=0\). Its Kähler form is exact, and it has infinite total \(L^2\) curvature by (17). It therefore occupies exactly the branch left open by the nonzero-two-period argument.

For a local scaled Stenzel cap of length scale \(\lambda\), truncated at physical radius \(\rho\gg\lambda\), (17) gives

\[
E_2=\frac{B_2}{2}\rho^2+O(\lambda^2),\qquad
E_3=B_3\log(\rho/\lambda)+O(1).
\tag{20}
\]

Consequently an energy budget of size \(d^{-1/3}\) bounds a nonflat neck's outer radius at order \(d^{-1/6}\), but provides no lower bound for its inner scale. The purely local choice \(\rho=\kappa d^{-1/6}\), \(\lambda=\rho e^{-L_d}\) permits arbitrary \(L_d\to\infty\). This last calculation is not a construction of a compact sequence with \(d\to\infty\).

The compact family proved above has \(d=1\), \(c_2H=10\), and a primitive polarization that is not very ample. All its smooth fibers belong to one smooth deformation family. It refutes neither deformation finiteness nor the desired bound in the \(c_2H=12\) stratum. It shows that an exclusion of the remaining exact bubble must use additional information from that stratum; Picard rank one, small \(b_3\), and fixed-energy conifold topology do not provide it.
