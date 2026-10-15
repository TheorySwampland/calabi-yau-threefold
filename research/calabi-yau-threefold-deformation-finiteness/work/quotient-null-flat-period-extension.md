# Flat period extension across an analytic boundary

Date: 2026-10-16. Status: a global consequence of the new [smooth flatness theorem](quotient-null-smooth-flatness.md), with a direct elliptic-meridian argument and the separate [parabolic-meridian lemma](quotient-null-parabolic-meridian.md). The actual pencil cannot be smooth and nondegenerate on the complement of a proper analytic subset. This sharpens the earlier exclusion of an already holomorphic factorization: here holomorphic factors are obtained after eliminating the monodromy of the flat real connection.

No analytic description of the actual rough locus is proved. A single smooth patch still gives a local period foliation, and its invariant saturation is flat, but the complement of that saturation is not known to be removable.

## Period geometry of a smooth patch

Use the accepted coframe equation

\[
d\alpha=\eta\wedge\alpha+\zeta\wedge\bar\alpha,
\qquad d\beta=\eta\wedge\beta+\zeta\wedge\bar\beta,
\qquad \bar\eta=-\eta,\quad \zeta\in\Omega^{1,0}.
\tag{1}
\]

The new dynamical flatness theorem proves

\[
F=d\eta-\zeta\wedge\bar\zeta=0,
\qquad G=d\zeta-2\eta\wedge\zeta=0
\tag{2}
\]

on every invariant smooth nondegenerate carrier with the actual finite, full-support invariant volume and its \((+,0,-)\) complex Lyapunov splitting. The invariant saturation of any existing smooth nondegenerate patch has these properties. Flatness is therefore available on that saturation; it is not an additional conjectural regularity premise there.

Integrating the flat \(SU(1,1)\) connection on a simply connected chart gives smooth complex functions \(a_1,a_2\), a real phase \(\theta\), and a holomorphic function \(\lambda\) with \(|\lambda|<1\), such that

\[
\alpha_j
=\frac{e^{i\theta}(da_j+\lambda\,d\bar a_j)}
 {\sqrt{1-|\lambda|^2}},
\qquad (\alpha_1,\alpha_2)=(\alpha,\beta),
\tag{3}
\]

and

\[
\zeta=\frac{e^{2i\theta}\,d\lambda}{1-|\lambda|^2}.
\tag{4}
\]

These are the flat normal form and its off-diagonal equation from [the torsion note](quotient-null-pencil-torsion.md#the-flatness-criterion). In particular,

\[
\mathcal H=\ker\zeta=\ker d\lambda
\tag{5}
\]

is a holomorphic codimension-one foliation wherever \(\zeta\ne0\). Its local first integrals change by constant disk automorphisms. The form

\[
\sigma=i\zeta\wedge\bar\zeta
=\frac{i\,d\lambda\wedge d\bar\lambda}{(1-|\lambda|^2)^2}
\tag{6}
\]

is globally defined on the smooth carrier, positive and closed, and is the pullback of the disk's Poincaré form with a fixed normalization. Actual automorphism covariance makes \(\sigma\) invariant. The recurrence result says

\[
\mathcal H=E^+\oplus E^-
\quad\text{almost everywhere on }\{\zeta\ne0\}.
\tag{7}
\]

Thus a smooth patch supplies a genuine holomorphic foliation in the stable-plus-unstable direction. It does not yet make the common center \(K\) holomorphic: \(K\) is transverse to (5) where \(\zeta\ne0\).

## A flat pencil on an analytic complement

**Theorem.** Let \(X\) be a connected smooth projective threefold with finite fundamental group. Let

\[
L:\operatorname{Sym}_2(\mathbf R)\longrightarrow
\{\text{real closed }(1,1)\text{-currents with continuous local potentials}\}
\]

be linear and positive on positive semidefinite matrices. Put

\[
P=L(I),\qquad D=[P],
\qquad D^2\cdot B>0
\quad\text{for every prime divisor }B\subset X.
\tag{8}
\]

There is no proper analytic subset \(Z\subset X\) such that on \(U=X\setminus Z\) the pencil is smooth and has independent smooth \((1,0)\)-factors \(\alpha,\beta\), locally up to common phase, and their connection (1) is flat.

The fixed global matrix parameter is essential: the formula is

\[
L(M)=i\bigl(M_{11}\alpha\wedge\bar\alpha
+M_{12}(\alpha\wedge\bar\beta+\beta\wedge\bar\alpha)
+M_{22}\beta\wedge\bar\beta\bigr).
\tag{9}
\]

The \(SU(1,1)\) bundle and its flat connection are globally well defined on \(U\). Indeed, common phase changes act on each column \((\alpha_j,\bar\alpha_j)^{\mathsf T}\) by \(\operatorname{diag}(e^{i\theta},e^{-i\theta})\). Flatness gives a genuine monodromy representation

\[
\rho:\pi_1(U)\longrightarrow SU(1,1)
\tag{10}
\]

and an equivariant holomorphic period map from the universal cover to the disk. Flat primitives have affine monodromy, with the same linear part \(\rho\) for both rows. The argument below controls that affine part where it is needed.

## Hyperbolic monodromy is impossible

At a generic point of a prime divisorial component \(B\subset Z\), take a punctured polydisc \(\Delta_z^*\times\Delta_w^2\). Restrict the period to any fixed transverse parameter \(w\). On the universal cover of the punctured disk, its equivariance has the form

\[
\lambda(t+1)=A\lambda(t),
\qquad \operatorname{Im}t>t_0,
\tag{11}
\]

where \(A\) is the projective image of the meridian monodromy. Schwarz–Pick gives

\[
d_{\mathbb D}(\lambda(t),A\lambda(t))
\le d_{\mathbb H_{t_0}}(t,t+1)\longrightarrow0
\quad(\operatorname{Im}t\to\infty).
\tag{12}
\]

A hyperbolic disk automorphism has strictly positive infimum displacement, contradicting (12). Thus only elliptic, parabolic, and projectively trivial monodromy remain.

## Nontrivial elliptic monodromy collapses the divisor

Conjugate a nonidentity elliptic element of \(SU(1,1)\) to

\[
\operatorname{diag}(\xi,\bar\xi),
\qquad \xi=e^{2\pi i\psi},\quad 0<\psi<1.
\tag{13}
\]

This includes the central element \(-I\). The flat primitives in (3) have affine monodromy \(a_j\mapsto\xi a_j+c_j\). Since \(\xi\ne1\), a constant translation removes \(c_j\) for both rows. In the same convention the period transforms by \(\lambda\mapsto\xi^2\lambda\).

The period stays uniformly inside the disk near a smaller generic divisor chart. If \(\xi^2\ne1\), write \(\xi^2=e^{2\pi i\vartheta}\), \(0<\vartheta<1\). The bounded holomorphic multivalued function \(\lambda\) has the form

\[
\lambda=z^\vartheta h(z,w),\qquad h\text{ holomorphic across }z=0,
\tag{14}
\]

by its Laurent expansion: boundedness excludes every negative integer power of \(h\). Hence \(\lambda\to0\). If \(\xi^2=1\), the period is single-valued and bounded, so it extends holomorphically across \(B\). Its extended values lie in the open disk by the maximum principle. In either case, after shrinking,

\[
|\lambda|\le q<1.
\tag{15}
\]

Equation (3) then gives a uniform comparison between the ordinary coefficient norms of \(da_j\) and \(\alpha_j\). Since the trace of the positive current \(P\) has finite mass,

\[
\int\sum_j|da_j|^2<\infty.
\tag{16}
\]

For a function on the angular circle satisfying \(a_j(s+2\pi)=\xi a_j(s)\), the shifted Fourier spectrum has no zero eigenvalue. The elementary twisted Poincaré inequality gives

\[
\int_0^{2\pi}|a_j|^2\,ds
\le C_\psi\int_0^{2\pi}|\partial_sa_j|^2\,ds.
\]

Integrating with the radial weight \(dr/r\), and then in \(w\), yields

\[
\int\frac{|a_j|^2}{|z|^2}\,dV<\infty.
\tag{17}
\]

Now define

\[
W_j=a_j+\lambda\bar a_j.
\tag{18}
\]

These functions are holomorphic: \(dW_j=(da_j+\lambda d\bar a_j)+\bar a_jd\lambda\) has type \((1,0)\). They transform by the common phase \(\xi\), and (15)–(17) imply

\[
\int\frac{|W_j|^2}{|z|^2}\,dV<\infty.
\]

Writing \(W_j=z^\psi H_j\) and using angular Parseval, a Laurent coefficient \(H_{jm}z^m\) would require

\[
\int_0^\varepsilon r^{2(m+\psi)-1}\,dr<\infty.
\]

Thus \(m+\psi>0\); since \(0<\psi<1\), all negative integer coefficients vanish. Consequently \(H_j\) extends holomorphically across \(B\) and \(W_j\to0\) uniformly on smaller charts.

The exact potential needed to read the divisorial trace is

\[
Q=\sum_{j=1}^2
\frac{|W_j|^2-\operatorname{Re}(\lambda\bar W_j^2)}
 {1-|\lambda|^2}.
\tag{19}
\]

It is single-valued under (13), and direct differentiation gives

\[
i\partial\bar\partial Q
=\frac{i}{1-|\lambda|^2}\sum_j
(dW_j-\bar a_jd\lambda)
\wedge(d\bar W_j-a_jd\bar\lambda)=P.
\tag{20}
\]

Equations (15) and (18) show that \(Q\) extends continuously with \(Q|_B=0\). Its extension is plurisubharmonic. The resulting current agrees with the actual \(P\) across \(B\): their difference is a closed order-zero current supported on \(B\), hence a multiple of \([B]\), and both continuous potentials have zero generic Lelong number. Therefore

\[
\boxed{P|_B=0}
\tag{21}
\]

generically along any divisor with nonidentity elliptic meridian monodromy.

## Parabolic monodromy also collapses the divisor

The [parabolic-meridian lemma](quotient-null-parabolic-meridian.md) proves (21) for the remaining nontrivial type. Here are the exact reductions used in the global theorem.

After a double cover if the lift is negative unipotent, normalize the period monodromy to \(\tau\mapsto\tau+1\) on the upper half-plane. The bounded function \(e^{2\pi i\tau}\) extends across the puncture with a simple zero, so it is a local defining coordinate and

\[
\tau=\frac{\log z}{2\pi i},\qquad v=\operatorname{Im}\tau.
\]

A translation of the opposite sign is incompatible with a holomorphic upper-half-plane-valued period: the bounded exponential would have negative winding. Real affine Betti holonomy gives

\[
W_j\longmapsto W_j+A_j+B_j\tau,
\qquad A_j,B_j\in\mathbf R,
\]

and hence

\[
W_j=\frac{B_j}{2}\tau^2+
\left(A_j-\frac{B_j}{2}\right)\tau+H_j(z,w).
\]

The normal trace energy is

\[
\int\frac{|\partial_\tau W_j-\operatorname{Im}W_j/v|^2}{v}\,du\,dv.
\tag{22}
\]

Its zero Fourier mode forces \(B_j=0\). The remaining real linear term is removed by a constant Betti translation, which leaves the pencil unchanged. Every negative Laurent coefficient of \(H_j\) gives exponential growth in a nonzero Fourier mode of (22), so finite trace removes those coefficients as well. Thus \(H_j\) extends holomorphically, and the potential

\[
\Psi=\frac{2\sum_j(\operatorname{Im}H_j)^2}{v}
\tag{23}
\]

extends continuously with \(\Psi|_B=0\) and \(i\partial\bar\partial\Psi=P\). This proves (21). If a double cover was used, continuous potentials ensure finite pullback trace, and vanishing of the tangential restriction descends to the original divisor.

## Global conclusion

For every prime divisor \(B\subset Z\), a nonidentity meridian under (10) is either elliptic or parabolic, since the hyperbolic case was excluded by (12). Both remaining cases give (21) on the smooth part of \(B\) outside a proper analytic subset. The [restriction lemma](quotient-null-branch-divisor.md#restriction-to-a-divisor) then gives

\[
D^2\cdot B=0,
\]

contrary to (8). Therefore every divisorial meridian has identity monodromy in \(SU(1,1)\), including its central sign.

The kernel of \(\pi_1(U)\to\pi_1(X)\) is normally generated by those meridians. This follows by moving a null-homotopy away from the strata of complex codimension at least two and making it transverse to the smooth divisor strata; the finitely many intersection points supply the meridians. Thus \(\rho\) factors through the finite group \(\pi_1(X)\).

Pass to the connected finite étale cover \(p:Y\to X\) corresponding to the kernel of that finite representation. The flat bundle on \(Y\setminus p^{-1}(Z)\) has trivial monodromy, so its period becomes a single-valued holomorphic map

\[
\lambda:Y\setminus p^{-1}(Z)\longrightarrow\mathbb D.
\]

Bounded holomorphic extension across an analytic subset extends \(\lambda\) to the compact manifold \(Y\), where it is constant. Equation (4) gives \(\zeta=0\). In a global flat frame, a constant period makes the two transverse factors single-valued closed holomorphic one-forms on \(Y\setminus p^{-1}(Z)\).

Their coefficient squares are bounded above by a constant multiple of the trace of \(p^*P\), so they are locally \(L^2\). At generic divisor points, a Laurent expansion excludes every negative power; Hartogs extension fills the remaining subset of complex codimension at least two. The factors become global holomorphic one-forms on \(Y\).

But \(Y\) is smooth projective with finite fundamental group, so

\[
H^1(Y,\mathbf C)=0,
\qquad H^0(Y,\Omega_Y^1)=0.
\]

This contradicts their independence on the original open set and proves the theorem.

**Actual corollary.** Under the accepted residual hypotheses, there is no nonempty Zariski-open subset on which the actual pencil is smooth and nondegenerate. Indeed, the full smooth nondegenerate locus is invariant under the actual automorphism group. The [smooth flatness theorem](quotient-null-smooth-flatness.md) makes its connection flat, and the theorem applies to any proposed Zariski-open subset of it. This is a conditional contradiction to such regularity, not a construction of a rough residual example.

## What a thinner boundary would require

For an analytic boundary of codimension at least two, the argument is shorter: removing it does not change \(\pi_1\), so no meridian analysis is needed. Finite fundamental group trivializes the flat bundle, the bounded period extends, and the holomorphic factors extend as above.

A single-valued bounded holomorphic period also extends across an arbitrary closed pluripolar set. The precise scalar extension theorem is [Demailly, *Complex Analytic and Differential Geometry*, Chapter I, Corollary 5.25](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf). This fact does not trivialize monodromy around that set. The analytic argument above uses a separate meridian classification and a global divisor restriction, neither of which is available for a general pluripolar carrier.

One further conditional statement is useful. Suppose on a finite étale cover of \(X\) the flat bundle is already trivial on the smooth carrier, and its closed complement has zero local \(W^{1,2}\) capacity. Then its bounded period and, after constancy, its \(L^2\) holomorphic factors extend distributionally across the complement. To see the latter, choose cutoffs \(\chi_k\) vanishing near the complement, converging to one almost everywhere, with \(\|d\chi_k\|_{L^2}\to0\). For an \(L^2\) holomorphic coefficient \(f\), the distributional error is bounded by

\[
\left|\int f\,\bar\partial\chi_k\wedge\varphi\right|
\le C_\varphi\|f\|_{L^2}\|d\chi_k\|_{L^2}\longrightarrow0.
\]

Hence \(\bar\partial f=0\) across the complement, and elliptic regularity gives a holomorphic extension. The same argument applies to the bounded period. Compactness and finite fundamental group then give the same contradiction. This formulation separates two requirements: removal of the scalar/one-form singularities and extension or trivialization of the flat monodromy.

Density or full volume of the smooth carrier alone supplies neither requirement. The actual unresolved step is obtaining a smooth carrier with a boundary to which one of these continuation arguments applies. The new flatness theorem and the present meridian analysis remove the need to assume a holomorphic center or holomorphic transverse factors in advance.

## Thirty-fourth-batch continuation

The actual flat pencil extends across a [two-variable Hartogs shell](quotient-null-hartogs-filling.md), including zero-measure rank drop, by holomorphic development and a positive closed secant-current argument. A [closed bad set of vanishing four-dimensional Hausdorff measure](quotient-null-thin-boundary.md) is also removable in a complex three-ball, without an initial growth bound on the developing functions. Thus a proper maximal compatible flat locus has locally positive four-dimensional Hausdorff measure on its complement. This does not prove that the complement is analytic. On the flat locus the [invariant period density](quotient-null-period-density.md) supplies a canonical meromorphic quadratic differential; its extension through the uncontrolled boundary remains open.
