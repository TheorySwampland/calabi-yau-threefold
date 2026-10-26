# Holomorphicity from a smooth Calabi–Yau root

Date: 2026-10-27. Status: a complete argument for holomorphicity on the maximal-rank locus of a smooth semipositive root, a conditional extension to a continuous-potential root with smooth cofactor, and a compact example showing that global extension requires more than a smooth root and the surviving curvature-dimension inequality; independent mathematical review remains pending. The case with only an \(L^{2+\varepsilon}\) cofactor remains open in this route.

The [directed-current obstruction](general-directed-current-obstruction.md) shows that smoothness and closedness of a rank-one \((2,2)\) current do not by themselves make its direction holomorphic. A closed semipositive \((1,1)\) root on a compact manifold with trivial canonical bundle has substantially more structure. The root supplies a complete metric on each kernel leaf, and the holomorphic volume form changes the sign of its curvature relative to the transverse curvature. This forces the Bedford–Burns twist to vanish.

## Result

Let \(X\) be a compact complex manifold of dimension \(n\geq2\), with a nowhere-vanishing holomorphic \(n\)-form \(\Omega\). Let \(\beta\) be a smooth, real, closed, semipositive \((1,1)\) form satisfying

\[
\beta^n=0.
\tag{RF1}
\]

Put

\[
U=\{x\in X:\beta^{n-1}(x)\ne0\},
\qquad
Z=X\setminus U.
\tag{RF2}
\]

Then \(\ker\beta|_U\subset T_X|_U\) is a holomorphic line subbundle. Its leaves carry a canonical complete flat metric determined by \(\Omega\) and \(\beta\). In particular, every leaf is biholomorphic to \(\mathbf C\), \(\mathbf C^*\), or an elliptic curve.

For the threefold problem, this applies to a smooth root \(\beta\) of a rank-one cofactor current \(T=\beta^2\): the direction of \(T\) is holomorphic wherever \(T\ne0\). No Ricci-flat approximation, scalar covariance identity, or cohomological relation to \(c_2(X)\) is needed for this smooth conclusion. The proof does not use a Kähler metric on \(X\).

This statement does not assert that \(Z\) is analytic, or that the line extends to a saturated coherent subsheaf of \(T_X\) across \(Z\).

## Local curvature input

On \(U\), closedness of \(\beta\) makes its real kernel involutive, and type \((1,1)\) makes the kernel invariant under the complex structure. It therefore defines a smooth foliation by immersed complex curves. Locally \(\beta=\frac i2\partial\overline\partial u\), with \(u\) smooth and plurisubharmonic, so this is a locally Monge–Ampère foliation.

Fix a leaf \(L\) and ambient holomorphic coordinates \((z,w_1,\ldots,w_{n-1})\) in which a plaque of \(L\) is \(w=0\). Along this plaque let

\[
G=(u_{w_a\overline w_b})_{a,b=1}^{n-1}>0.
\]

The local identities from [Kalka–Patrizio, *Locally Monge-Ampère Parabolic Foliations*, Propositions 4.3–4.5 and equation (26)](https://arxiv.org/pdf/1311.1226#page=13) give

\[
S=\partial_z\partial_{\overline z}\log\det G
=\lVert\mathcal T(\partial_z,\cdot)\rVert_G^2\geq0,
\tag{RF3}
\]

and, wherever \(S>0\),

\[
\partial_z\partial_{\overline z}\log S
\geq\frac{2}{n-1}S.
\tag{RF4}
\]

Here \(\mathcal T\) is the Bedford–Burns twist. Its vanishing is equivalent to holomorphicity of the line distribution. Although the paper subsequently imposes parabolicity, these two identities are local: its calculation of (26) requires only holomorphic leaf coordinates, not a global covering of a leaf. The tensor \(S\,|dz|^2\) is independent of those coordinates.

## Canonical leaf metric

At a point of \(U\), choose \(v\in\ker\beta\) and lifts \(e_1,\ldots,e_{n-1}\) of a basis of \(T_X/\ker\beta\). Define

\[
h(v,v)=
\frac{|\Omega(v,e_1,\ldots,e_{n-1})|^2}
{\det\bigl(\beta(e_a,\overline e_b)\bigr)}.
\tag{RF5}
\]

In this formula the Hermitian coefficient form associated with \(\beta\) is understood; fixed factors of \(i/2\) are omitted consistently. Changing the transverse lifts or their basis leaves the quotient unchanged. Thus (RF5) defines a smooth Hermitian metric on the smooth line bundle \(\ker\beta|_U\).

Write \(\Omega=f\,dz\wedge dw_1\wedge\cdots\wedge dw_{n-1}\) in the preceding coordinates. Along the leaf,

\[
h=h_z|dz|^2,
\qquad
h_z=\frac{|f|^2}{\det G},
\qquad
\partial_z\partial_{\overline z}\log h_z=-S.
\tag{RF6}
\]

The last equality uses that \(f\) is holomorphic and nonzero. The Gaussian curvature of this metric is therefore

\[
K_h=-\frac{2}{h_z}\partial_z\partial_{\overline z}\log h_z
=\frac{2S}{h_z}\geq0.
\tag{RF7}
\]

The sign in (RF7) is essential: the normal determinant has nonpositive curvature, while the tangent metric supplied by adjunction and the holomorphic volume form has nonnegative curvature.

## Completeness at rank drop

Choose a smooth Hermitian background metric \(g\) for which \(\Omega\) has constant unit norm; a conformal rescaling of any Hermitian metric achieves this. Let

\[
\rho=\sigma_{n-1}(g^{-1}\beta),
\tag{RF8}
\]

where \(\sigma_{n-1}\) is the elementary symmetric polynomial of degree \(n-1\). This is a smooth nonnegative function on all of \(X\), and its zero set is \(Z\). On \(U\), a \(g\)-orthonormal basis diagonalizing \(\beta\) has eigenvalues \(0,\lambda_1,\ldots,\lambda_{n-1}\). Consequently,

\[
\rho=\lambda_1\cdots\lambda_{n-1},
\qquad
h=\rho^{-1}g|_{\ker\beta}.
\tag{RF9}
\]

If \(Z\ne\varnothing\), put \(r(x)=\operatorname{dist}_g(x,Z)\). Smoothness and nonnegativity of \(\rho\) imply \(d\rho=0\) on \(Z\). A uniform Taylor estimate along minimizing background geodesics gives, near \(Z\),

\[
0\leq\rho(x)\leq C r(x)^2.
\tag{RF10}
\]

Let \(\gamma\) be a curve contained in a kernel leaf. Equations (RF9)–(RF10), together with the Lipschitz property of distance, give almost everywhere

\[
\left|\frac{d}{dt}\log r(\gamma(t))\right|
\leq\frac{|\dot\gamma(t)|_g}{r(\gamma(t))}
\leq\sqrt C\,|\dot\gamma(t)|_h.
\tag{RF11}
\]

Thus a finite \(h\)-length curve cannot approach \(Z\). Also, since \(\rho\) is bounded above on compact \(X\), finite \(h\)-length implies finite \(g\)-length. Such a curve has an ambient limit. Its limit lies in \(U\), where a foliation flow box shows that the tail lies in a single plaque and converges within the same leaf. This proves that every leaf is complete for \(h\). If \(Z\) is empty, the same flow-box argument applies without (RF10)–(RF11).

No analyticity of \(Z\) was used. The decisive boundary information is the quadratic upper bound (RF10), which follows from global smoothness of the nonnegative cofactor trace.

## Vanishing of the twist

Lift the complete nonnegatively curved metric \(h\) to the universal cover of a leaf. The cover cannot be conformally the unit disk: on that disk \(2+\operatorname{Re}z\) would be a nonconstant positive harmonic function for the lifted conformal metric, contradicting [Yau's positive-harmonic Liouville theorem for complete manifolds of nonnegative Ricci curvature](https://doi.org/10.1002/cpa.3160280203). Uniformization therefore leaves only \(\mathbf C\) and \(\mathbf P^1\).

For either possibility, through every point of the leaf there is an entire holomorphic map \(F:\mathbf C\to L\) with nonzero derivative at the origin: use the covering map in the first case and an affine chart in \(\mathbf P^1\) followed by the covering map in the second. Pull back the nonnegative tensor in (RF3), and write

\[
F^*(S|dz|^2)=s(\zeta)|d\zeta|^2.
\]

Where \(s>0\), equation (RF4) gives

\[
\partial_\zeta\partial_{\overline\zeta}\log s
\geq\frac{2}{n-1}s.
\tag{RF12}
\]

For \(R>0\), compare \(s\) on \(|\zeta|<R\) with

\[
p_R(\zeta)=
\frac{(n-1)R^2}{(R^2-|\zeta|^2)^2},
\qquad
\partial_\zeta\partial_{\overline\zeta}\log p_R
=\frac{2}{n-1}p_R.
\tag{RF13}
\]

If \(s/p_R\) had a maximum greater than one, that maximum would be interior and occur where \(s>0\). At that point (RF12)–(RF13) contradict the second derivative test for \(\log(s/p_R)\). Hence

\[
s(0)\leq\frac{n-1}{R^2}.
\]

Letting \(R\to\infty\) proves \(s(0)=0\). The point was arbitrary and \(F'(0)\ne0\), so \(S\equiv0\) on every leaf. By (RF3), the kernel line is holomorphic on \(U\). By (RF7), its complete metric is flat.

A connected complete flat Riemann surface is \(\mathbf C\) modulo a discrete group of orientation-preserving Euclidean isometries acting freely. Every nontranslation such isometry has a fixed point, so the group consists of translations and has rank zero, one, or two. This gives precisely the three leaf types in the result.

## Constant-rank shortcut

When \(U=X\), completeness and uniformization can be replaced by a maximum principle. The ratio

\[
q=S/h_z
\]

is a smooth nonnegative global function, since numerator and denominator transform as leafwise Hermitian metrics. On \(q>0\), (RF4) and (RF6) yield

\[
\partial_z\partial_{\overline z}\log q
\geq\left(1+\frac{2}{n-1}\right)S>0.
\tag{RF14}
\]

A positive global maximum of \(q\) on compact \(X\) would be a maximum along its leaf and contradict (RF14). Thus \(q=0\). This also gives a direct check on the curvature sign and the role of the trivial canonical bundle.

## Failure of global extension

The extension caveat cannot be discarded for arbitrary smooth roots, even on a compact Kähler threefold with trivial canonical bundle and a smooth cofactor current.

[Koike–Uehara, *A Gluing Construction of K3 Surfaces*, Theorem 1.1 and the construction immediately following it](https://arxiv.org/pdf/1903.01444#page=1), provide a K3 surface \(S\) with Picard number zero and an open subset

\[
V\simeq\{w\in N:a<|w|_{h_N}<b\},
\tag{RF15}
\]

where \(N\) is a non-torsion unitary flat line bundle over an elliptic curve and \(h_N\) is a flat metric. On \(V\), the function \(t=\log|w|_{h_N}^2\) is globally defined and pluriharmonic, with \(\partial t\ne0\).

Choose a nonzero nonnegative smooth function \(\psi\) with compact support in \((\log a^2,\log b^2)\). The form

\[
\gamma=i\psi(t)\,\partial t\wedge\overline\partial t
\tag{RF16}
\]

is smooth, closed, semipositive, and has rank one wherever \(\psi(t)>0\). Indeed, \(d\partial t=d\overline\partial t=0\), and the derivative of \(\psi(t)\) wedges to zero with \(\partial t\wedge\overline\partial t\). Its support is compactly contained in \(V\), so extension by zero defines a smooth closed form on \(S\). Thus \(\gamma^2=0\). Also \([\gamma]\ne0\), since its integral against any Kähler form on \(S\) is positive.

Let \(E\) be an elliptic curve with Kähler form \(\omega_E\), and set

\[
X=S\times E,
\qquad
\beta=p_S^*\gamma+p_E^*\omega_E.
\tag{RF17}
\]

Then \(X\) is compact Kähler with trivial canonical bundle,

\[
\beta^3=0,
\qquad
T=\beta^2=2p_S^*\gamma\wedge p_E^*\omega_E,
\tag{RF18}
\]

and \(T\) is smooth, positive, closed, and of rank one wherever it is nonzero. All its coefficient \(L^p\) norms are finite, including \(p=\infty\). Its direction on \(\{\psi(t)>0\}\times E\) is the holomorphic line \(\ker\partial t\) in the \(S\) factor.

Nevertheless, this line cannot extend to a global coherent rank-one tangent subsheaf on \(X\). If it did, saturation and reflexive extension would give a line bundle \(\mathcal L\) with a nonzero holomorphic map

\[
\mathcal L\longrightarrow T_X=p_S^*T_S\oplus p_E^*T_E.
\]

The component in \(p_E^*T_E\) vanishes on the nonempty open set where the direction is prescribed, hence vanishes everywhere. On a slice \(S\times\{e\}\) where the remaining map is nonzero, its restriction gives a nonzero map \(\mathcal L|_S\to T_S\). Picard number zero and \(H^1(S,\mathcal O_S)=0\) give \(\mathcal L|_S\simeq\mathcal O_S\), contradicting \(H^0(S,T_S)=0\).

The scope of this counterexample is exact. The root has rank one on an open set outside its support, so it does not contradict a theorem requiring rank two almost everywhere. The threefold is nonprojective and has \(h^{1,0}=1\), so it is not an example in the original finiteness problem. Finally,

\[
[T]\in H^2(S,\mathbf R)\otimes H^2(E,\mathbf R),
\qquad
c_2(X)\in H^4(S,\mathbf R)\otimes H^0(E,\mathbf R)
\]

are nonzero classes in distinct Künneth summands, so \([T]\) is not proportional to \(c_2(X)\). The example shows only that the smooth-root theorem on \(U\) cannot be promoted to a global holomorphic line without using additional information from the actual problem.

## The surviving curvature inequality

The example also satisfies the [integrated curvature-dimension inequality](general-cofactor-holomorphic-selection.md#the-scalar-covariance-defect) with no scalar covariance defect. In fact it satisfies a stronger pointwise inequality.

Choose an \(\Omega\)-normalized Ricci-flat Kähler background \(g_0\), with volume measure \(\mu\). Let \(A\) be the real symmetric tensor corresponding to the Hermitian cofactor of \(\beta\), and write \(A=\rho P_{\mathbf R}\) on its nonzero locus. Define

\[
Lf=\operatorname{tr}(A\nabla_0^2f),
\qquad
\Gamma(f,g)=A(df,dg),
\qquad
\Gamma_2(f)=\frac12L\Gamma(f,f)-\Gamma(f,Lf).
\tag{RF19}
\]

On a kernel leaf, the canonical metric is \(h=\rho^{-1}g_0|_L\). Complex curves are minimal in the Kähler metric \(g_0\), so contraction of the ambient Hessian with \(P_{\mathbf R}\) equals the intrinsic leaf Laplacian. The conformal transformation rule in real dimension two therefore gives

\[
L|_L=\rho\,\Delta_{g_0|_L}=\Delta_h,
\qquad
\Gamma(f,f)=|d(f|_L)|_h^2.
\tag{RF20}
\]

Since \(h\) is flat, its two-dimensional Bochner identity implies

\[
\Gamma_2(f)=|\operatorname{Hess}_h(f|_L)|_h^2
\geq\frac12(Lf)^2.
\tag{RF21}
\]

At a point where \(A=0\), both terms defining \(\Gamma_2\) in (RF19) vanish, as does \(Lf\). The tensor is globally smooth, so (RF21) holds on all of \(X\). One may choose the bump \(\psi\) to be flat at the ends of its support, making the extension especially explicit.

Closedness of \(\beta^2\) is the divergence-free cofactor identity, so \(L\) is symmetric for \(\mu\). Testing (RF21) with any smooth \(\phi\geq0\) and integrating by parts gives

\[
\int_X\left[
\frac12\Gamma(f,f)L\phi
+(Lf)\Gamma(f,\phi)
+\frac12\phi(Lf)^2
\right]d\mu\geq0.
\tag{RF22}
\]

Replacing the last coefficient by \(5/6\) preserves the inequality. Since every term is quadratic in \(A=\rho P_{\mathbf R}\), this is exactly the survivor (HC30) with \(\vartheta=\rho^2\). Thus compactness, a smooth global Kähler root, an \(L^\infty\) cofactor, and even pointwise \(CD(0,2)\) do not by themselves force global extension of the holomorphic direction.

The missing Chern condition is visible numerically:

\[
\int_Xc_2(X)\wedge\beta
=\left(\int_Sc_2(S)\right)\left(\int_E\omega_E\right)
=24\int_E\omega_E>0.
\tag{RF23}
\]

Consequently this example does not satisfy the Chern-null curvature energy identity of the actual degeneration. It isolates that additional condition, or another condition with comparable global force, as essential to any extension argument that would exclude this example.

## A rough root with a smooth cofactor

There is a useful conditional improvement of the smooth-root theorem. The root need not be smooth transversely if its square and direction are smooth. The rank assumption below is explicit; it is supplied by the retained-root compactness statement in the intended application and is not derived here from a general weak Monge–Ampère equation.

Let \(U\) be an open subset of a complex threefold with a nowhere-zero holomorphic volume form \(\Omega\). Suppose that \(\beta\) is a positive closed \((1,1)\) current with continuous local potentials, and that

\[
T=\beta^2
\quad\text{is smooth, positive, and of rank one on }U,
\qquad
\beta^3=0,
\qquad
\operatorname{rank}\beta_{\mathrm{ac}}=2
\quad\text{almost everywhere on }U.
\tag{RF24}
\]

Here the last assertion refers to the coefficient matrix of the absolutely continuous part with respect to a smooth ambient volume. Let \(F=\ker T\), the smooth complex tangent line of \(T\). Let \(h_T\) be the canonical leaf metric determined by \(\Omega\) and the positive transverse top form \(T/2\), as in (RF5) with \(\det G\) replaced by the transverse density of \(T/2\).

Under (RF24), \(h_T\) has nonnegative Gaussian curvature. If \(h_T\) is flat along the leaves, then \(F\) is holomorphic on \(U\). No differentiability of the transverse coefficients of \(\beta\) is required for this implication.

### Annihilation of the entire current

Since \(T\) is smooth and closed, the Bedford–Taylor product \(\beta^3=\beta\wedge T\) is also the ordinary wedge of the current \(\beta\) with the smooth form \(T\). Locally, if \(\beta=dd^cu\), both are \(dd^c(uT)\).

Write \(\beta=H\,d\lambda\) using its positive trace measure, with \(H\) a positive semidefinite Hermitian matrix almost everywhere for \(\lambda\). For a smooth nonzero local generator \(v\) of \(F\), the equality \(\beta\wedge T=0\) says

\[
c(x)\,H(v,\overline v)\,d\lambda=0
\quad\text{with }c(x)>0.
\]

Positivity and the matrix Cauchy–Schwarz inequality imply \(Hv=0\), including on the singular part of \(\lambda\). Thus

\[
\iota_v\beta=0
\quad\text{as a current}.
\tag{RF25}
\]

For every smooth real vector field tangent to \(F\), Cartan's formula gives \(\mathcal L_v\beta=0\). Likewise, smoothness, decomposability and closedness of \(T\) give \(\mathcal L_vT=0\) and involutivity of \(F\). Its leaves are complex curves because \(F\) is invariant under the complex structure.

### A transverse matrix along almost every leaf

Use a smooth foliation chart

\[
\Phi(z,t)=(z,w(z,t)),
\]

where \(t\) parametrizes a complex transversal and \(w(z,t)\) is holomorphic in the leaf variable \(z\). Equations (RF25) and \(d\beta=0\) say that \(\Phi^*\beta\) is a transverse current \(\mathcal B(t)\), independent of \(z\). The same holds for \(T\), which is smooth.

Absolute continuity is preserved by smooth coordinate changes. The rank hypothesis in (RF24) therefore implies that, for almost every transverse parameter \(t\), \(\mathcal B_{\mathrm{ac}}(t)\) is a nondegenerate real two-form, of positive type \((1,1)\) for the complex normal structure at every point of that leaf. The last assertion first holds for almost every leaf point and then everywhere on that leaf by smooth transport. Call these the good leaves.

For a good leaf, transport of the fixed matrix \(\mathcal B_{\mathrm{ac}}(t)\) gives a positive definite Hermitian normal matrix \(G(z,t)\), smooth in \(z\). Its pointwise square and \(T\) are both invariant transverse top forms. Their ratio is consequently a positive constant along that leaf. No equality \(\beta_{\mathrm{ac}}^2=T\) is needed. The pointwise square is only used as a measurable form; no unproved integrability or current product is being asserted.

If \(\tau(z,t)\) is the smooth normal density of \(T/2\) in leaf-adapted holomorphic coordinates, then on every good leaf

\[
\partial_z\partial_{\overline z}\log\det G
=\partial_z\partial_{\overline z}\log\tau
=:S_T.
\tag{RF26}
\]

The tensor \(S_T|dz|^2\) is smooth on all of \(U\), since it is the negative leafwise logarithmic curvature of the smooth metric \(h_T\).

### The curvature identity uses only leaf data

Fix a point on a good leaf and make it \(z=0\). Choose a holomorphic transverse frame for which \(G(0)=I\), and a transverse parametrization satisfying \(w(0,t)=t\). The real linearization of leaf transport has the form

\[
D_tw(z,t)v=A(z)v+B(z)\overline v,
\qquad
A(0)=I,\quad B(0)=0,
\tag{RF27}
\]

with \(A\) and \(B\) holomorphic in \(z\).

Transport preserves the fixed positive real two-form \(\mathcal B_{\mathrm{ac}}(t)\). Type \((1,1)\) and positivity of the transported form imply

\[
Q=A^{-1}B=Q^{\mathsf T},
\qquad
I-QQ^*>0,
\qquad
\det G=|\det A|^{-2}\det(I-QQ^*)^{-1}.
\tag{RF28}
\]

One way to check (RF28) is to push forward the inverse real symplectic form. Its \((2,0)\) component vanishes precisely when \(AB^{\mathsf T}=BA^{\mathsf T}\); its \((1,1)\) component is \(AA^*-BB^*>0\). These give the displayed relations.

The holomorphic factor \(\det A\) disappears after applying \(\partial_z\partial_{\overline z}\log\). Direct matrix differentiation gives

\[
S_T
=\operatorname{tr}\!\left[
(I-QQ^*)^{-1}Q'(I-Q^*Q)^{-1}(Q')^*
\right]\geq0.
\tag{RF29}
\]

At the chosen point \(Q=0\), this is \(\operatorname{tr}(Q'(Q')^*)\). The matrix \(Q'(0)\) is the transverse antiholomorphic derivative of the normalized tangent generator, namely the Bedford–Burns twist. Hence \(S_T=0\) forces that twist to vanish on good leaves. The twist is smooth because \(F\) is smooth, and good leaves fill a set of full ambient measure. Its vanishing extends to all of \(U\). This proves the flat-metric implication in (RF24).

The same calculation also gives the curvature bound used in the compact argument. At a point normalized by \(Q=0\), write \(C=Q'\) and \(D=Q''\). Then

\[
S_T=\operatorname{tr}(CC^*),\qquad
(S_T)_z=\operatorname{tr}(DC^*),\qquad
(S_T)_{z\overline z}
=\operatorname{tr}(DD^*)+2\operatorname{tr}((CC^*)^2).
\tag{RF30}
\]

Cauchy–Schwarz and the fact that \(C\) is a \(2\times2\) matrix yield, wherever \(S_T>0\),

\[
\partial_z\partial_{\overline z}\log S_T
\geq\frac{2\operatorname{tr}((CC^*)^2)}{\operatorname{tr}(CC^*)}
\geq S_T.
\tag{RF31}
\]

Thus both (RF3) and (RF4), with \(n=3\), hold on good leaves using only smooth leaf transport and a fixed positive transverse matrix. Since \(S_T\) and its leaf derivatives are smooth, their inequalities extend to every leaf. No derivative of the merely measurable matrix \(\mathcal B_{\mathrm{ac}}(t)\) in a transverse direction occurs.

### Compact consequence and remaining scope

If \(X\) is compact with \(K_X\simeq\mathcal O_X\), \(T=\beta^2\) is smooth on all of \(X\) with rank at most one, and (RF24) holds almost everywhere on \(U=\{T\ne0\}\), then the conclusion of the original smooth-root theorem still holds on \(U\). Indeed, the smooth nonnegative trace \(\rho=\operatorname{tr}T\), interpreted as a cofactor relative to an \(\Omega\)-normalized background, gives

\[
h_T=\rho^{-1}g|_F
\tag{RF32}
\]

up to a fixed positive normalization. The completeness proof (RF10)–(RF11) uses only smoothness of \(\rho\). Equations (RF29)–(RF31) then supply precisely the nonnegative leaf curvature and negative-curvature twist inequality used in the existing uniformization argument. Therefore \(h_T\) is complete and flat, the leaves are \(\mathbf C\), \(\mathbf C^*\), or elliptic, and \(F\) is holomorphic on \(U\).

The local version is the one needed when a separate Ricci-flat curvature argument first proves flatness of \(h_T\). Smoothness of \(T\) and the almost-everywhere rank-two hypothesis remain essential premises of this addendum. Neither follows here from a mere \(L^{2+\varepsilon}\) cofactor bound. Global coherent extension across \(\{T=0\}\) is still a separate issue, as (RF15)–(RF23) demonstrate.

## Continuous-potential boundary

For a positive closed current \(\beta=\alpha+i\partial\overline\partial\varphi\) with continuous potential, the Bedford–Taylor products \(\beta^2\) and \(\beta^3\) are defined. Their existence does not supply the ingredients used above:

* A smooth kernel distribution is not supplied by continuity of \(\varphi\). The preceding addendum recovers it from a smooth nonzero rank-one square \(T\), which is an additional premise.
* Without smoothness of \(T\) and the rank condition in (RF24), the addendum does not supply a positive normal matrix along good leaves or justify the curvature inequalities (RF3)–(RF4).
* An \(L^{2+\varepsilon}\) cofactor trace does not imply the boundary estimate \(\rho\leq C\operatorname{dist}(\cdot,Z)^2\). Without a substitute, completeness of the metric \(g|_{\ker\beta}/\rho\) is unproved.
* Even if smoothness on an open set gives a holomorphic line there, extension to a coherent line sheaf across its complement needs additional information. The preceding compact example shows that it can fail for a smooth root.

This regularity distinction is substantive on Calabi–Yau manifolds. [Filip–Tosatti, *Smooth and Rough Positive Currents*, Theorem 3.3 and Theorem 3.9](https://arxiv.org/pdf/1709.05385) construct nef isotropic K3 classes with a positive current having Hölder continuous potentials but no positive representative smooth outside a proper analytic subset. Taking its pullback to a product with an elliptic curve and adding the elliptic Kähler form gives a compact threefold with trivial canonical bundle and a continuous-potential positive root \(\beta\) with \(\beta^3=0\). This observation only illustrates failure of smoothness from continuity: it is not asserted to satisfy the required \(L^{2+\varepsilon}\) cofactor hypothesis or to be a counterexample to holomorphic direction extraction under that hypothesis.

The useful remaining local target is therefore precise: recover enough regularity and a complete canonical metric for the actual Ricci-flat limit, or establish a weak form of the local curvature inequality with an admissible maximum principle. A separate global step must use the actual Chern-null and proportional-square data to exclude the extension obstruction above. The smooth square-root mechanism itself has no remaining local twist obstruction.
