# A period obstruction to curvature bubbles in Picard rank one

Date: 2026-10-14. Status: proved period and ALE-bubble exclusions, a conditional compactness and degree theorem, and an actual global comparison outside Picard rank one. No unconditional degree bound is obtained.

Update, 2026-10-14: [the two-period argument](primitive-two-period-bubble.md) excludes every nonexact nonflat-cone AC bubble and sharpens the remaining scale. [The exact-bubble note](primitive-exact-bubble-obstruction.md) supplies a conditional quotient-collar obstruction, while [an actual compact Stenzel comparison](stenzel-compact-comparison.md) demonstrates unbounded neck depth outside the target very ample low-Chern stratum.

Further continuation: [integral cubic transport](primitive-collapse-support.md) proves, for every smooth Kähler rescaling limit of unbounded primitive degree, that the map \(H_c^2\to H^2\), the Kähler square and the ordinary real second Chern class all vanish. It excludes every compact complex divisor without a scale or curvature-energy bound. The free ALE smoothing quotients remain compatible with these restrictions.

## Result

Let \(X_i\) be smooth projective threefolds with

\[
K_{X_i}\simeq\mathcal O_{X_i},\qquad
h^1(X_i,\mathcal O_{X_i})=h^2(X_i,\mathcal O_{X_i})=0,
\qquad
\operatorname{Pic}(X_i)/\operatorname{tors}=\mathbf Z[H_i],
\]

where \(H_i\) is ample and primitive. Put \(d_i=H_i^3\), and normalize the Ricci-flat Kähler form by

\[
[\omega_i]=\frac{c_1(H_i)}{d_i^{1/3}},\qquad
\int_{X_i}\omega_i^3=1,
\qquad
\operatorname{Vol}(X_i,g_i)=\frac16.
\tag{1}
\]

Every smooth pointed Kähler limit of shrinking rescalings \((X_i,r_i^{-2}g_i)\), with \(r_i\to0\), satisfies

\[
[\omega_\infty]^2=0\quad\text{in }H^4(M,\mathbf R).
\tag{2}
\]

In particular, such a limit contains no compact complex surface and cannot be a nonflat Ricci-flat ALE Kähler threefold. This conclusion does not require \(d_i\to\infty\), a curvature-energy bound, a diameter bound, or a deformation theorem for exceptional divisors.

A consequence is the following conditional bound. For fixed \(D,\Lambda<\infty\), the family satisfying

\[
\operatorname{diam}(X_i,g_i)\le D,
\qquad
\int_{X_i}|\operatorname{Rm}_{g_i}|^3\,dV_{g_i}\le\Lambda
\tag{3}
\]

has uniformly bounded full curvature and only finitely many diffeomorphism types. Therefore its primitive degrees \(d_i\) are bounded. The hypotheses in (3), especially the critical \(L^3\) bound, are additional inputs; fixed \(c_2\cdot H=12\) does not supply them.

## Integral period

The exponential sequence and the two structure-sheaf vanishings give

\[
\operatorname{Pic}(X_i)\simeq H^2(X_i,\mathbf Z).
\]

Integral Poincaré duality consequently identifies

\[
H_4(X_i,\mathbf Z)/\operatorname{tors}
=\mathbf Z\operatorname{PD}(c_1(H_i)).
\]

For every integral four-cycle \(Z\), write

\[
[Z]=m\operatorname{PD}(c_1(H_i))+\operatorname{tors},
\qquad m\in\mathbf Z.
\]

Then

\[
\int_Z\omega_i^2=m d_i^{1/3}.
\tag{4}
\]

Thus every nonzero four-dimensional period has absolute value at least \(d_i^{1/3}\ge1\). No holomorphicity of \(Z\) is used.

For an effective divisor \(A\equiv mH_i\), positivity gives \(m\ge1\), so its calibrated volume is

\[
\operatorname{Vol}_{g_i}(A)=\frac12\int_A\omega_i^2
=\frac{m}{2}d_i^{1/3}.
\tag{5}
\]

In particular, when \(d_i\to\infty\), every nonzero effective divisor has volume tending to infinity. Equation (4) is stronger than (5): it applies to the transported topological cycle of a limiting complex surface even when that transported cycle is not holomorphic on \(X_i\).

## Smooth bubble

Assume there are basepoints \(x_i\), numbers \(r_i\to0\), a pointed complete Kähler manifold \((M,g_\infty,J_\infty,x_\infty)\), and smooth embeddings from an exhaustion of \(M\) into \(X_i\) such that

\[
\phi_i^*(r_i^{-2}g_i)\longrightarrow g_\infty,
\qquad
\phi_i^*J_i\longrightarrow J_\infty
\]

smoothly on compact subsets. In particular,

\[
\phi_i^*(r_i^{-2}\omega_i)\longrightarrow\omega_\infty.
\tag{6}
\]

Take any integral four-cycle \(Z\) in \(M\), represented by a finite piecewise smooth singular cycle. Its support lies in one compact subset, so \(\phi_i(Z)\) is defined for all sufficiently large \(i\). If

\[
c=\int_Z\omega_\infty^2\ne0,
\]

then (4) and (6) imply

\[
m_i d_i^{1/3}
=\int_{\phi_i(Z)}\omega_i^2
=r_i^4(c+o(1)).
\tag{7}
\]

The right side is nonzero and tends to zero. The left side, when nonzero, has absolute value at least one. This is impossible. All periods of \(\omega_\infty^2\) therefore vanish. Integral homology spans real homology, and the de Rham pairing gives (2).

A compact complex surface \(E\subset M\), including a singular irreducible analytic surface, has an integral fundamental class and

\[
\int_E\omega_\infty^2>0.
\]

It is consequently excluded. The proof transports a homology cycle through smooth convergence; it never attempts to deform \(E\) as a holomorphic subvariety.

## ALE exclusion

Here ALE means asymptotic to \(\mathbf C^3/\Gamma\), with \(\Gamma\) finite and acting freely away from the origin, with a positive decay rate and its standard derivative control. The isolation of the quotient singularity is part of this hypothesis.

Suppose a nonflat Ricci-flat ALE Kähler threefold \(M\) occurred as the smooth bubble above. [Hein–Răsdeaconu–Şuvaina, Corollary B](https://math.vanderbilt.edu/rasdear/ALE_K_arxiv_submitted_v2.pdf#page=2) identifies its given complex structure biholomorphically with a resolution

\[
\pi:M\longrightarrow Y=\mathbf C^3/\Gamma.
\]

The conclusion is a holomorphic resolution, not merely a topological identification. [Joyce, Proposition 3.1](https://arxiv.org/pdf/math/9905041#page=5) says that a Ricci-flat ALE Kähler resolution is crepant and that \(\Gamma\subset\mathrm{SU}(3)\).

For this application, the crepancy assertion can also be read directly from the volume form. The normalized parallel holomorphic volume forms on the compact threefolds have, after a choice of phase and passage to a subsequence, a nonzero parallel limit on \(M\). Its asymptotic constant value implies \(\Gamma\subset\mathrm{SU}(3)\). The quotient volume form pulls back to a holomorphic three-form because \(Y\) has canonical singularities. Dividing it by the nowhere-zero form on \(M\) gives a holomorphic function whose zero divisor is the discrepancy divisor. The function descends through \(\pi_*\mathcal O_M=\mathcal O_Y\), and has no zero on \(Y\setminus\{0\}\). A nonzero holomorphic function on a normal three-dimensional germ cannot have an isolated zero. Hence the discrepancy divisor is zero.

The group \(\Gamma\) is nontrivial. Otherwise the asymptotic volume ratio is one, and equality in Bishop–Gromov makes the complete Ricci-flat manifold Euclidean, contrary to nonflatness.

It remains to justify that this crepant resolution has a compact exceptional surface. Choose \(1\ne\gamma\in\Gamma\), and write its eigenvalues as

\[
e^{2\pi i a_1},\ e^{2\pi i a_2},\ e^{2\pi i a_3},
\qquad 0<a_j<1.
\]

The strict inequalities follow from the free action outside the origin. Since \(\det\gamma=1\),

\[
\operatorname{age}(\gamma)=a_1+a_2+a_3\in\{1,2\},
\qquad
\operatorname{age}(\gamma^{-1})=3-\operatorname{age}(\gamma).
\]

Thus \(\Gamma\) has a junior element. [Ito–Reid, Theorem 1.4](https://arxiv.org/pdf/alg-geom/9411010#page=2) supplies a crepant exceptional divisorial valuation over \(Y\). Its center on the smooth crepant resolution \(M\) must be a divisor: if its center had codimension at least two, smoothness of \(M\) would give positive discrepancy over \(M\), and crepancy would give the same positive discrepancy over \(Y\). This contradicts its discrepancy zero.

Therefore \(M\) contains an exceptional prime divisor \(E\). Since the quotient singularity is isolated, \(\pi(E)=\{0\}\); properness of \(\pi\) makes \(E\) compact. The resulting positive period \(\int_E\omega_\infty^2\) contradicts (2). This proves the ALE exclusion, including the compact-surface step.

## Critical-energy compactness

Assume (3). Bishop–Gromov and (1) give a number \(\kappa(D)>0\) such that

\[
\operatorname{Vol}_{g_i}B(x,s)\ge\kappa(D)s^6
\qquad (0<s\le D+1)
\tag{8}
\]

for every point. One can use \(\kappa(D)=1/[6(D+1)^6]\), comparing with a ball of radius \(D+1\) containing the manifold.

Suppose the full curvature were unbounded. Let

\[
Q_i=\max_{X_i}|\operatorname{Rm}_{g_i}|\longrightarrow\infty,
\qquad
r_i=Q_i^{-1/2},
\]

and choose a maximum point \(x_i\). The rescaled metrics \(g_i'=Q_i g_i\) have \(|\operatorname{Rm}_{g_i'}|\le1\), with equality at \(x_i\). Equation (8) gives a uniform lower volume bound on every fixed-radius ball in the rescaled manifolds, for all sufficiently large \(i\). The curvature bound, the injectivity-radius estimate from local noncollapse, and elliptic derivative estimates for Ricci-flat metrics yield pointed smooth convergence to a complete smooth Ricci-flat limit \((M,g_\infty,x_\infty)\), with

\[
|\operatorname{Rm}_{g_\infty}|(x_\infty)=1.
\]

The parallel complex structures also converge after passage to a subsequence, so this is Kähler convergence. The volume bound passes to the limit at every radius, while scale invariance and Fatou give

\[
\operatorname{Vol}_{g_\infty}B(x_\infty,s)\ge\kappa(D)s^6
\quad(s>0),
\qquad
\int_M|\operatorname{Rm}_{g_\infty}|^3\,dV_{g_\infty}\le\Lambda.
\tag{9}
\]

The Ricci-flat ALE theorem of Bando–Kasue–Nakajima applies to precisely these two bounds. It is [Theorem 1.5 in their original paper](https://doi.org/10.1007/BF01389045); its complete statement is also reproduced as [Buzano–Yudowitz, Theorem 2.7](https://link.springer.com/article/10.1007/s00209-023-03272-z#Sec2). It gives an ALE end, of order six in the Kähler case. The nonflat smooth ALE limit contradicts the preceding exclusion. Thus

\[
\sup_{X_i}|\operatorname{Rm}_{g_i}|\le C(D,\Lambda).
\tag{10}
\]

Now (8), (10), and the diameter bound give a uniform injectivity-radius bound and smooth compactness up to diffeomorphism. In particular there are only finitely many underlying diffeomorphism types. On a manifold with \(H^2/\operatorname{tors}\simeq\mathbf Z\), the absolute cubic self-intersection of a primitive generator is a diffeomorphism invariant. That invariant equals \(d_i\), proving the asserted bound on primitive degree.

This compactness argument uses no prequantum line bundle for the normalized form. It also avoids assuming a full bubble-tree theorem: rescaling at a global curvature maximum already produces one smooth bubble, and (9) makes it ALE.

## Small Chern degree and its limitation

Return to the branch with \(c_2(X_i)\cdot H_i=12\). With a fixed curvature-norm convention, Chern–Weil gives a universal positive constant \(C_{\mathrm{CW}}\) such that

\[
\int_{X_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
=C_{\mathrm{CW}}\,c_2(X_i)\cdot[\omega_i]
=12C_{\mathrm{CW}}d_i^{-1/3}.
\tag{11}
\]

The Ricci-flat Chern–Weil identity and the difference between the dimension-two and higher-dimensional compactness hypotheses are recorded in [Tosatti, Section 3](https://arxiv.org/pdf/0710.4579#page=8).

Thus an unbounded degree sequence has normalized \(L^2\) curvature tending to zero. In real dimension six this does not control the critical integral in (3). Under a length rescaling by \(r\), an \(L^2\) curvature contribution scales by \(r^2\), whereas the \(L^3\) integral is unchanged. A small region can therefore retain nontrivial geometry while its \(L^2\) contribution tends to zero.

The period obstruction excludes ALE bubbles, but does not prove that every possible curvature concentration has an ALE model. For example, the small resolution of the three-dimensional ordinary double point has the topology of \(\mathcal O_{\mathbf P^1}(-1)^{\oplus2}\), retracts onto \(\mathbf P^1\), and has \(H^4=0\). Its asymptotic cone is not a flat isolated quotient, so neither (2) nor the ALE exclusion rules out that kind of model.

Consequently, an unbounded-degree sequence in this primitive branch must escape every region where both normalized diameter and critical \(L^3\) curvature are bounded. The separate [diameter obstruction](analytic-route.md) already shows why an all-member diameter bound is unavailable even in a fixed Picard-one quintic deformation class. A degree proof along this route would need simultaneous control of (3), perhaps after choosing one representative in each deformation class, or a different argument excluding the remaining non-ALE concentration. No such control is proved here.

## A global comparison outside Picard rank one

The previously constructed [low-Chern polarization ray](low-chern-polarization.md) gives one fixed smooth projective rigid threefold \(X\), with \(\rho(X)=4\), finite fundamental group, and very ample line bundles for all sufficiently large integers \(m\):

\[
H_m=L+mB,
\qquad
c_2(X)\cdot H_m=12,
\qquad
d_m=H_m^3=2(3m+1)^3-8.
\]

Here \(B=f^*D\) for the resolution \(f:X\to Y=A/G\) of a flat torus quotient, with \(B^3=54\). The exceptional locus consists of three planes \(E_j\), and

\[
B|_{E_j}=0,\qquad H_m|_{E_j}=\mathcal O_{\mathbf P^2}(2).
\]

Let \(\omega_m\) be the normalized Ricci-flat form. Its classes satisfy

\[
[\omega_m]=\frac{H_m}{d_m^{1/3}}
\longrightarrow\frac{B}{54^{1/3}}.
\tag{12}
\]

Fix any Ricci-flat reference form \(\omega_0\) on this same complex manifold. The quantities \(\int_X\omega_0^2\wedge\omega_m\) are bounded by (12). [Tosatti, Theorem 3.1](https://arxiv.org/pdf/0710.4579#page=6) therefore bounds the diameters uniformly. Together with total volume \(1/6\), Bishop–Gromov gives uniform noncollapse. His Theorem 1.1 additionally gives smooth convergence away from the exceptional divisor to the pullback of the flat quotient metric.

Nevertheless, (11) gives

\[
\int_X|\operatorname{Rm}_{g_m}|^2\,dV_{g_m}\longrightarrow0,
\qquad
\operatorname{Vol}_{g_m}(E_j)
=\frac12\int_{E_j}\omega_m^2
=\frac{2}{d_m^{2/3}}\longrightarrow0.
\tag{13}
\]

This is an actual global noncollapsed Ricci-flat example with \(c_2\cdot H_m=12\), not a local metric model. Its restricted holonomy is \(\mathrm{SU}(3)\): finite fundamental group and trivial canonical bundle exclude a torus factor on the universal cover, and an irreducible three-dimensional Calabi–Yau factor is the only remaining decomposition. The failure of Picard rank one permits the shrinking exceptional four-cycles in (13).

No global Gromov–Hausdorff identification is needed for this comparison. In particular, a convergence theorem stated only for simply connected Calabi–Yau manifolds is not being applied directly to this example with \(\pi_1(X)\simeq(\mathbf Z/3)^2\).

## Scope

The new unconditional information is the topological restriction (2) on every smooth shrinking Kähler bubble, together with its exclusion of all nonflat Ricci-flat ALE threefolds. The extra critical-energy hypothesis turns that restriction into a concrete compactness and primitive-degree theorem. It does not follow from the known low-Chern identity.

The normalized class \(H/d^{1/3}\) is generally not an integral polarization. Consequently the existence of this normalized Ricci-flat metric does not by itself allow application of a uniform polarized projective-embedding theorem. The argument above needs no such substitution, but also does not furnish the missing bounds in (3) or a uniform first defective jet order.

## Diameter-only degree bound

The [later flat-limit argument](primitive-diameter-escape.md) removes the critical-curvature hypothesis for degree boundedness when \(0<c_2H\le C\). Bounded normalized diameter alone then gives a non-effective primitive-degree bound. The stronger full-curvature compactness statement above retains its original hypotheses.
