# Local period vanishing from a smooth tangent link

Date: 2026-11-01. Status: new local theorem with proof and primary inputs, awaiting independent review. It closes the degree-two potential obstruction at points with a smooth tangent-cone link. It does not treat a point all of whose tangent links are singular.

## Result

Let \(Z\) be a compact noncollapsed GH limit of Ricci-flat manifolds of real dimension \(n>2\), with its natural measure, and let \(p\in Z\). Suppose one tangent cone at \(p\) has a smooth compact cross-section. Then every smooth closed differential form on a sufficiently small punctured neighborhood, bounded in the actual limiting metric, has zero de Rham class there in every positive degree.

In the actual canonical analytic CY threefold realization of [metric-local-potential-class.md](metric-local-potential-class.md), this applies to the Kähler form. Consequently its local degree-two obstruction \(\kappa_p\) vanishes, and a locally Lipschitz strictly plurisubharmonic metric potential exists near \(p\).

The theorem does not assume a conical parametrization or a pre-existing potential. Colding–Minicozzi's uniqueness theorem supplies smooth annular control at every small scale. A single heat-kernel potential then supplies an actual contracting flow and transports every local cycle with area tending to zero. This is the additional homology tracking missing from bare subsequential GH cone convergence.

## Source and setting

The two principal external inputs are the following.

* [Colding–Minicozzi, *On uniqueness of tangent cones for Einstein manifolds*, arXiv:1206.4929v1, Theorem 0.3, printed p. 2](https://arxiv.org/pdf/1206.4929v1#page=2): for a noncollapsed limit of Einstein manifolds with bounded Einstein constants, one smooth tangent cross-section implies uniqueness of the tangent cone. Their discussion following Theorem 0.16, printed p. 5, and §1.2–1.4, printed pp. 8–9, records the upgrade from annular GH control to smooth Einstein control and its use for Green-function level sets. The annular regularity is also part of the retained Einstein compactness input in this unit.
* [Jiang–Li–Zhang, *Heat Kernel Bounds on Metric Measure Spaces and Some Applications*, arXiv:1407.5289v2, Theorem 1.1 and Corollary 1.1, printed p. 2](https://arxiv.org/pdf/1407.5289v2#page=2): Gaussian heat-kernel bounds and positive-time gradient bounds on \(\operatorname{RCD}^*(0,N)\) spaces.

Both are ordinary primary literature inputs. The flow and period deduction below are new deductions, not statements attributed to those papers. No singular-link uniqueness theorem or general metric Poincaré lemma is used.

Write \(g\) for the smooth Ricci-flat metric on \(Z^{\rm reg}\), \(r(x)=d(p,x)\), and \(\Delta=\operatorname{div}\nabla\). Noncollapse and Bishop–Gromov comparison give constants, for this fixed compact limit, such that

\[
c s^n\le\mu(B(x,s))\le C s^n
\qquad(0<s<s_0).
\tag{1}
\]

The space is \(\operatorname{RCD}(0,n)\), with a jointly continuous heat kernel \(P_t(x,y)\). Heat solutions are smooth on the regular region by ordinary local parabolic regularity.

## Smooth annulus at every small scale

**Lemma 1.** Under the smooth-link hypothesis, \(p\) has a punctured neighborhood contained in \(Z^{\rm reg}\). For every sequence \(r_j\downarrow0\), rescaled annuli have smooth subsequential convergence to annuli of the same cone \(C(L)\), with \(L\) smooth and compact.

**Proof.** Colding–Minicozzi's Theorem 0.3 makes \(C(L)\) the unique tangent cone. Compactness then gives GH convergence to it as the scale tends to zero, not only on the original sequence. Every compact cone annulus is regular. Einstein epsilon regularity upgrades convergence on such annuli to smooth convergence and supplies uniform scaled curvature bounds there.

If singular points \(q_j\ne p\) approached \(p\), rescale by \(r_j=d(p,q_j)\). A subsequence of \(q_j\) would approach a regular cone point at radius one. Epsilon regularity there would make \(q_j\) regular for all sufficiently large \(j\), a contradiction. The same argument applied to any hypothetical failure of a fixed scaled annular estimate proves uniform control at all sufficiently small scales. ∎

This step is where the smoothness of the entire link matters. It controls the whole annulus, including every point that a local cycle or a flow line might traverse.

## One scalar radius on the actual neighborhood

Fix \(T>0\), and define the positive truncated heat potential

\[
H(x)=\int_0^T P_t(p,x)\,dt,
\qquad x\ne p.
\tag{2}
\]

This avoids a choice of outer boundary and the additive normalization of a compact Green function. It is finite off \(p\). The heat equation gives

\[
\Delta H=P_T(p,\cdot)-\delta_p
\tag{3}
\]

distributionally, and hence \(\Delta H=P_T(p,\cdot)\) on the punctured regular neighborhood.

The Gaussian bounds, together with (1), imply

\[
c r^{2-n}\le H(x)\le C r^{2-n}
\qquad(0<r<r_0).
\tag{4}
\]

For the lower bound, integrate over \(r^2\le t\le2r^2\). For the upper bound, integrate \(C t^{-n/2}\exp(-r^2/(Ct))\) up to a fixed small time; the remaining time interval contributes a uniformly bounded quantity. The positive-time gradient estimate makes \(P_T(p,\cdot)\) bounded and Lipschitz. The estimate for a fixed pole follows also by the semigroup identity and positive-time Lipschitz regularization, so no almost-everywhere restriction on the chosen singular point \(p\) remains.

Set

\[
b=H^{-1/(n-2)}.
\tag{5}
\]

It is smooth on the punctured neighborhood and comparable to \(r\). The following stronger information is the key to the flow.

**Lemma 2.** There are constants \(0<c<C\) such that, after shrinking,

\[
c\le |\nabla b|\le C,
\qquad
\frac{\left|\operatorname{Hess}(b^2)-2|\nabla b|^2g\right|_g}{|\nabla b|^2}
\longrightarrow0
\quad\text{uniformly as }x\to p.
\tag{6}
\]

**Proof.** Take an arbitrary sequence of scales \(r_j\downarrow0\), and put

\[
g_j=r_j^{-2}g,
\qquad H_j=r_j^{n-2}H.
\]

By Lemma 1, every compact punctured cone annulus is the smooth limit of corresponding actual annuli. Equation (3) becomes

\[
\Delta_{g_j}H_j=r_j^n P_T(p,\cdot).
\tag{7}
\]

The right side tends to zero in local Hölder norms: its supremum is \(O(r_j^n)\), and its Lipschitz constant for \(g_j\) is \(O(r_j^{n+1})\). Bounds (4) and ordinary interior elliptic estimates therefore yield, after a diagonal subsequence, convergence in \(C^2\) on every compact punctured cone annulus to a positive harmonic function \(h\). It satisfies

\[
c \rho^{2-n}\le h(\rho,y)\le C\rho^{2-n}
\qquad(\rho>0,\ y\in L).
\tag{8}
\]

These bounds hold on the whole punctured cone: any fixed annulus arises inside the original neighborhood for sufficiently large \(j\).

To identify \(h\), expand in eigenfunctions of \(-\Delta_L\). An eigenmode with eigenvalue \(\lambda>0\) has radial factors \(\rho^{\alpha_+}\), \(\rho^{\alpha_-}\), where

\[
\alpha_\pm=-\frac{n-2}{2}\pm
\sqrt{\frac{(n-2)^2}{4}+\lambda}.
\]

Here \(\alpha_+>0\) and \(\alpha_-<2-n\). The upper bound in (8), applied to each Fourier coefficient, excludes the first factor at infinity and the second at zero. The zero eigenmode is \(A\rho^{2-n}+B\); the bound at infinity gives \(B=0\). The link is connected, and positivity gives \(A>0\). Thus

\[
h=A\rho^{2-n}.
\tag{9}
\]

Consequently \(b_j=r_j^{-1}b=H_j^{-1/(n-2)}\) converges in \(C^2\) to \(a\rho\), for some \(a>0\) bounded above and below independently of the subsequence. On a metric cone,

\[
|\nabla(a\rho)|=a,
\qquad
\operatorname{Hess}((a\rho)^2)=2a^2g_C.
\tag{10}
\]

The expressions in (6) are invariant under the simultaneous metric and radius rescaling. If either the gradient bound or the uniform limit in (6) failed, choose violating points and rescale by their distances from \(p\); the preceding subsequence argument would contradict (10) on the unit cone annulus. This proves (6) at every sufficiently small scale. No normalization of \(A\), flux calculation, or convergence of independently chosen Green functions is required. ∎

## Contracting flow and cycle area

Choose \(b_0>0\) so small that the compact sublevel neighborhood \(\{b\le b_0\}\) lies in the region of Lemma 2, with \(b(p)=0\), and contains no other singular point. This is possible because \(H\) is continuous and bounded away from its pole on compact subsets of \(Z\setminus\{p\}\). Put

\[
V=\frac{\nabla b}{|\nabla b|^2},
\qquad Vb=1.
\tag{11}
\]

For any \(0<t_1<t_2\le b_0\), the flow exists between the compact levels \(\Sigma_{t_1}=\{b=t_1\}\) and \(\Sigma_{t_2}=\{b=t_2\}\). It gives a product description of the whole punctured sublevel region. This is one actual flow on the neighborhood, so its identifications preserve the same local homology classes at every scale.

Let \(h_t\) be the level metric pulled back to a fixed level by this flow. For vectors tangent to the level set, differentiating the pullback metric gives

\[
\partial_t h_t
=\frac{2\operatorname{Hess}b}{|\nabla b|^2}\Big|_{T\Sigma_t}
=\frac{\operatorname{Hess}(b^2)}{t|\nabla b|^2}\Big|_{T\Sigma_t}.
\tag{12}
\]

The derivatives of the factor \(|\nabla b|^{-2}\) in \(\mathcal L_Vg\) make no contribution on tangent vectors, since \(db\) annihilates them. Therefore, for each \(\varepsilon\in(0,2)\), shrinking \(b_0\) makes

\[
\frac{2-\varepsilon}{t}h_t
\le\partial_t h_t
\le\frac{2+\varepsilon}{t}h_t.
\tag{13}
\]

Integration inward from a fixed level \(t_*<b_0\) yields

\[
h_t\le\left(\frac{t}{t_*}\right)^{2-\varepsilon}h_{t_*}
\qquad(0<t\le t_*).
\tag{14}
\]

If \(C_*\) is a compact piecewise smooth \(k\)-cycle on \(\Sigma_{t_*}\), and \(C_t\) its flow image, then

\[
\operatorname{Mass}_g(C_t)
\le\left(\frac{t}{t_*}\right)^{k(1-\varepsilon/2)}
\operatorname{Mass}_g(C_*).
\tag{15}
\]

In particular, two-cycles have area \(O(t^{2-\varepsilon})\). No summable convergence rate to the cone is needed; the positive exponent in (15) is sufficient.

## Vanishing theorem

**Theorem 3.** Under the setting above, let \(\beta\) be a smooth closed \(k\)-form on a punctured neighborhood of \(p\), where \(1\le k\le n-1\). If \(|\beta|_g\) is bounded there, then after shrinking,

\[
[\beta]=0\quad\text{in }H^k_{\rm dR}(\{0<b<b_0\}).
\tag{16}
\]

The same conclusion holds under the more general growth condition

\[
|\beta|_g\le C b^{-q},\qquad q<k.
\tag{17}
\]

**Proof.** The flow product description retracts the punctured neighborhood onto any fixed interior level \(\Sigma_{t_*}\). Hence every real homology class has a compact piecewise smooth cycle representative \(C_*\) on that level. Closedness of \(\beta\) and the compact flow cylinder between any two positive levels give

\[
\int_{C_*}\beta=\int_{C_t}\beta.
\]

Choose \(\varepsilon>0\) so small that \(k(1-\varepsilon/2)>q\). Equations (15)–(17) imply

\[
\left|\int_{C_*}\beta\right|
\le C t^{k(1-\varepsilon/2)-q}
\longrightarrow0.
\tag{18}
\]

All periods vanish. Ordinary de Rham theory on the smooth punctured neighborhood proves (16). For \(k\ge n\), positive-degree cohomology also vanishes because the neighborhood retracts onto the \((n-1)\)-dimensional compact level; thus the bounded-form assertion in the result section covers every positive degree. ∎

The argument uses neither integrality of \([\beta]\) nor a line bundle representing it. An almost-flat line-bundle approach would require a quantitative filling or trivialization mechanism and would not automatically cover an irrational real class.

## Consequence for the metric potential

**Corollary 4.** Assume the actual normal canonical analytic realization in [metric-local-potential-class.md](metric-local-potential-class.md), and suppose \(p\) has one tangent cone with smooth compact link. Then \(\kappa_p=0\). The metric form admits a single smooth potential on the regular part of a sufficiently small analytic neighborhood of \(p\), and that potential extends locally Lipschitz in the completed metric.

**Proof.** Lemma 1 makes \(p\) isolated in the metric singular set. The retained equality of analytic and metric regular loci makes it isolated analytically as well. The Kähler form has uniformly bounded norm, so Theorem 3 with \(k=2\) gives \([\omega]=0\) on a punctured metric neighborhood. Restrict to a smaller analytic neighborhood. Theorem 5 of the local potential-class note identifies this with \(\kappa_p=0\), constructs a single potential, and applies [metric-potential-removal.md](metric-potential-removal.md) to obtain its Lipschitz extension. Strict plurisubharmonicity follows from the retained lower bound by an embedding form. ∎

Thus an actual compact normal analytic realization is Kähler whenever every point outside its quotient locus has a smooth-link tangent cone. The quotient locus is already covered by the finite-quotient potential theorem, and the remaining finite set is covered by Corollary 4; the retained pluriharmonic gluing and smoothing argument then supplies the global Kähler structure. The projectivity and bounded nef-and-big selector consequences follow under their recorded sequence hypotheses.

The unresolved finite-point sector is now narrower: a nonquotient point at which every tangent link is singular. Such a point may lie on a singular curve. The present flow proof does not pass through that curve, since whole-annulus smooth control and the pointwise Hessian limit (6) are then unavailable. Zero capacity, weak Hessian convergence, and uniqueness of a singular tangent cone do not by themselves supply the two-dimensional Jacobian estimate (15).
