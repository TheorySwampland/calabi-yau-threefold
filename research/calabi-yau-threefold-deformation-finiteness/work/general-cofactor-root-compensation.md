# Closed-root compensation for a nilpotent shear

Date: 2026-10-27. Status: an exact weak regularity lemma for a continuous shear direction, and a justified annihilation passage from its Bedford–Taylor root. Finite root mass supplies the needed \(L^2\) mixed coefficients after partial regularization; no trace \(L^2\) estimate is assumed. The general weak holomorphic-line problem remains open, including removal of the zero-coefficient set without the additional inverse-coefficient criterion below. Independent mathematical review remains pending.

The [differential-inclusion note](general-cofactor-differential-inclusion.md) exhibited an exact Ricci-flat degeneration with limiting direction
\(\partial_z+\overline w\,\partial_u\).
Its intrinsic antiholomorphic defect tends to zero, but its root mass diverges. The result below explains how a finite positive closed root obstructs that mode, including when the proposed shear coefficient is only continuous.

## The setting

Use coordinates \((z,w,u)\) on a polydisk in \(\mathbf C^3\), and write \(y=(z,u)\). Let

\[
V=\partial_z+a(w,\overline w)\partial_u,
\qquad a\in C^0(\Delta_w).
\tag{RC1}
\]

The independence of \(a\) from \(z,u\) is an essential hypothesis. Let

\[
\beta=i\partial\overline\partial\phi\ge0,
\qquad \phi\in C^0,
\tag{RC2}
\]

be a positive closed current with finite local mass. First assume the full annihilation equation

\[
\iota_V\beta=0
\quad\text{as a matrix-valued measure.}
\tag{RC3}
\]

This equation is well defined because \(V\) is continuous. A later section derives it under precise additional assumptions from the root and cofactor equations, without multiplying arbitrary coefficient measures.

For any partial mollification in \(y\), followed by a nonnegative compactly supported average in \(y\), let \(C_\psi(w)\) denote the resulting averaged \(u\overline u\) coefficient. Then

\[
\boxed{
a\text{ is holomorphic on every open set }\{C_\psi>0\}.
}
\tag{RC4}
\]

The proof obtains \(a\in W^{1,2}_{\rm loc}\) on that open set before using the weak Cauchy–Riemann equation.

## Partial regularization preserves the constraint

Shrink the polydisk and choose a smooth nonnegative mollifier \(\kappa_\varepsilon(y)\) supported within the available \(y\)-margin. Set

\[
\phi_\varepsilon=\phi*_{y}\kappa_\varepsilon,
\qquad
\beta_\varepsilon=i\partial\overline\partial\phi_\varepsilon.
\tag{RC5}
\]

The potential is still continuous and psh. It is smooth in \(y\); its derivatives in \(y\) are continuous in \(w\) and locally bounded. Since the translations used in this convolution preserve \(V\), positivity, closedness, and (RC3) are all preserved exactly.

Write the relevant coefficient measures as

\[
\begin{aligned}
C&=(\beta_\varepsilon)_{u\overline u},&
A&=(\beta_\varepsilon)_{z\overline u},&
E&=(\beta_\varepsilon)_{z\overline z},\\
D&=(\beta_\varepsilon)_{w\overline u},&
Q&=(\beta_\varepsilon)_{w\overline z},&
N&=(\beta_\varepsilon)_{w\overline w}.
\end{aligned}
\tag{RC6}
\]

The coefficients \(C,A,E\) are continuous locally bounded functions, with \(C,E\ge0\). Annihilation gives

\[
A=-aC,\qquad E=|a|^2C,\qquad
\overline Q+a\overline D=0.
\tag{RC7}
\]

The coefficient \(N\) is only a positive Radon measure. Nevertheless matrix positivity gives

\[
D,Q\in L^2_{\rm loc},
\qquad
|D|^2\le C N_{\rm ac},
\qquad
|Q|^2\le E N_{\rm ac}
\quad\text{almost everywhere.}
\tag{RC8}
\]

To justify this for measures, dominate the coefficient matrix by its trace measure. On its singular part the \(u\overline u\) and \(z\overline z\) entries vanish because \(C,E\) are functions. Positivity then makes the corresponding mixed singular entries vanish. On the absolutely continuous part, the usual positive-matrix inequalities apply. In particular,

\[
\int_K(|D|^2+|Q|^2)
\le
\bigl(\|C\|_{L^\infty(K)}+\|E\|_{L^\infty(K)}\bigr)
\,N(K).
\tag{RC9}
\]

Only the first root-mass moment occurs on the right. This is the compensation absent from a direct conversion of the intrinsic twist norm.

## The averaged weak equation

Fix \(\psi\in C_c^\infty(\Delta_z\times\Delta_u)\), \(\psi\ge0\), and put

\[
C_\psi(w)=\int C(w,y)\psi(y)\,dy,
\qquad
A_\psi(w)=\int A(w,y)\psi(y)\,dy.
\tag{RC10}
\]

Both functions are continuous. Commutation of distributional Hessian derivatives and integration by parts only in the regularized variables give

\[
\begin{aligned}
\partial_wC_\psi&=-\int D\,\partial_u\psi,&
\partial_{\overline w}C_\psi&=-\int\overline D\,\partial_{\overline u}\psi,\\
\partial_wA_\psi&=-\int D\,\partial_z\psi,&
\partial_{\overline w}A_\psi&=-\int\overline Q\,\partial_{\overline u}\psi.
\end{aligned}
\tag{RC11}
\]

Equation (RC8) and Cauchy–Schwarz in \(y\) imply

\[
A_\psi,C_\psi\in W^{1,2}_{\rm loc}(\Delta_w).
\tag{RC12}
\]

For example, on an interior product box the squared \(L^2_w\) norm of every derivative in (RC11) is bounded by a constant depending on \(\psi\), times the right side of (RC9) on a slightly larger box.

On a compact subset of the open set \(\{C_\psi>0\}\), continuity gives \(C_\psi\ge c>0\). Since

\[
A_\psi=-aC_\psi,
\tag{RC13}
\]

the Sobolev quotient rule yields \(a\in W^{1,2}\) there. The final equation in (RC7) now combines with (RC11) to give

\[
\partial_{\overline w}A_\psi
=-a\,\partial_{\overline w}C_\psi.
\tag{RC14}
\]

Differentiating (RC13) by the valid Sobolev product rule and comparing with (RC14) proves

\[
C_\psi\,\partial_{\overline w}a=0
\quad\text{almost everywhere on }\{C_\psi>0\}.
\tag{RC15}
\]

Thus \(\overline\partial a=0\) in distributions there. The Weyl lemma gives a holomorphic representative, which agrees with the original continuous coefficient. This proves (RC4).

A fixed partial mollification suffices. There is no passage to a limit in products of an unbounded root coefficient and an uncontrolled derivative of \(a\): the shear coefficient is unchanged by the mollification, while the mixed coefficients become \(L^2\).

## Annihilation from the cofactor equation

Here are sufficient hypotheses for (RC3) which match the exact nilpotent model and permit a rough scalar cofactor density. Assume, in addition to (RC1)–(RC2),

\[
T=\frac{\beta^2}{2},
\qquad
\beta^3=0,
\qquad
S_T=\rho\,V\otimes\overline V,
\qquad
\rho\in L^1_{\rm loc},\quad \rho>0\text{ almost everywhere}.
\tag{RC16}
\]

The matrix \(S_T\) is the cofactor representation using the standard holomorphic volume form. All root powers in (RC16) are Bedford–Taylor products. An \(L^r\) density with \(r>2\) is allowed, but not needed for this argument. The almost-everywhere positivity is an assumption on a local shear box, not a conclusion about the actual general limit.

Closedness of \(T\), applied to the \(z\)-column of its cofactor matrix and its conjugate, gives

\[
V\rho=0,\qquad \overline V\rho=0
\quad\text{in distributions.}
\tag{RC17}
\]

For each fixed \(w\), use the holomorphic affine coordinates

\[
b=u-a(w,\overline w)z.
\tag{RC18}
\]

After shrinking, the map
\((w,z,b)\mapsto(z,w,b+a(w,\overline w)z)\)
takes a product box into the original domain. It is continuous, and on each fixed-\(w\) fiber it has complex Jacobian one. Fubini therefore permits this change of variables without differentiating \(a\). Equation (RC17) says that the transformed density is independent of \(z\):

\[
\widetilde\rho(w,z,b)=r(w,b).
\tag{RC19}
\]

The root equation supplies the well-defined identity

\[
dd^c(\phi T)=0.
\tag{RC20}
\]

When tested against a smooth function, it reads
\(\int\phi\,\rho\,V\overline V(\text{test})=0\), up to a fixed harmless normalization. It does not require an ordinary coefficient product \(\beta S_T\).

In the fiber coordinates (RC18), this becomes

\[
r(w,b)\,\partial_z\partial_{\overline z}
\phi\bigl(z,w,b+a(w,\overline w)z\bigr)=0
\tag{RC21}
\]

in the distributional, parameterwise sense. The use of these tests is legitimate: their dependence on \(w\) is continuous and their \(z,u\) derivatives are continuous; smoothing only their \(w\)-dependence approximates every derivative appearing in (RC20) uniformly on a smaller compact box.

For each parameter \((w,b)\), the function in (RC21) is continuous and subharmonic in \(z\), being the restriction of a psh function to a holomorphic affine line. Its Laplacian masses on smaller disks are uniformly bounded by the local bound for \(\phi\). Positivity, Fubini, and \(r>0\) almost everywhere show that these restrictions are harmonic for almost every \((w,b)\). Continuity of \(\phi\) and \(a\) upgrades the conclusion to every parameter, by uniform convergence on compact disks along a sequence of good parameters.

The vertical coefficient matrix of \(\beta\), with indices \(z,u\), disintegrates into the Hessian currents of the slices \(\phi(w,\cdot)\). This follows directly by applying its distributional derivatives only in \(z,u\) and using Fubini; the slice masses are locally uniformly bounded. Harmonicity of the restrictions just proved gives

\[
\beta(V,\overline V)=0
\quad\text{as a positive measure.}
\tag{RC22}
\]

Since \(V\) is continuous, this contraction is well defined. Pointwise positivity with respect to the trace measure of \(\beta\) then implies full annihilation (RC3), including every mixed coefficient and the singular part of the root.

Thus (RC16) supplies the required annihilation by a Bedford–Taylor identity, fiberwise transport, and positivity. No undefined multiplication of \(\rho\) with the singular root measure is used.

## Coverage and the nilpotent model

Let \(\mathcal O\subset\Delta_w\) be the union of the active sets \(\{C_\psi>0\}\), over partial mollifications and nonnegative vertical tests on interior boxes. It is open, and \(a\) is holomorphic on \(\mathcal O\).

If the retained absolutely continuous root has rank two almost everywhere in the box, then \(\mathcal O\) has full planar measure. Indeed, annihilation by \(V\) and rank two make the transverse \((w,u)\) block positive definite almost everywhere, hence its \(u\overline u\) coefficient is positive almost everywhere. Fubini and partial regularization give positive averaged coefficients for almost every \(w\). This rank condition holds on the positive-density set in [the actual cofactor compactness theorem](general-cofactor-holomorphic-selection.md); the assumption \(\rho>0\) almost everywhere in (RC16) therefore provides it when that theorem is also available.

Full measure is not full coverage. A continuous function holomorphic off a closed planar null set need not automatically extend holomorphically across that set. These hypotheses alone do not supply removability for \(\Delta_w\setminus\mathcal O\); the next section gives an additional sufficient condition. In particular, a transverse root coefficient can vanish while its determinant remains nonzero through compensation by another unbounded coefficient; the active-set argument does not rule this out.

For the exact limiting nilpotent shear \(a(w)=\overline w\), the conclusion is already decisive. This function is holomorphic on no nonempty open subset. Hence every active set must be empty, so the vertical \(u\overline u\) coefficient of the root vanishes. Positivity and annihilation by \(V\) then also annihilate \(\partial_u\) and \(\partial_z\); the closed root is locally pulled back from the single \(w\)-variable and has square zero. It cannot have the nonzero cofactor prescribed in (RC16).

This gives a weak closed-root obstruction to that nilpotent limit using finite root mass, even though the approximating intrinsic energy, scalar curvature bounds, and cofactor convergence alone permit it.

## An inverse-coefficient removability criterion

There is a precise sufficient condition for removing a zero set in this model. Take \(\psi=\eta^2\), with \(\eta\) smooth and compactly supported in the vertical variables, and abbreviate \(C_\psi\) to \(c\). Positivity and (RC11) give a stronger weighted derivative estimate:

\[
\int_K\frac{|\nabla_wc|^2}{c}\,dA(w)
\le C_{\rm test}\,\operatorname{mass}(\beta_\varepsilon)
\tag{RC23}
\]

on interior boxes, with the integrand set to zero where \(c=0\). Indeed, \(|\partial\psi|^2\le C\psi\), so Cauchy–Schwarz in \(y\) and \(|D|^2\le C N_{\rm ac}\) give
\(|\partial_wc|^2\le Cc\int_{\operatorname{supp}\psi}N_{\rm ac}\,dy\).
The conjugate derivative has the same bound. This estimate still uses only finite root mass.

Suppose now that the extra condition

\[
c^{-1}\in L^1_{\rm loc}(\Delta_w)
\tag{RC24}
\]

holds. Then \(c>0\) almost everywhere, and (RC23) implies

\[
\int_K|\nabla_w\log c|
\le
\left(\int_K\frac{|\nabla_wc|^2}{c}\right)^{1/2}
\left(\int_K\frac1c\right)^{1/2}<\infty.
\tag{RC25}
\]

The local boundedness of \(c\) and (RC24) also give \(\log c\in L^1\). Applying the Sobolev chain rule first to \(\log(c+\epsilon)\), then using dominated convergence for its gradient, proves \(\log c\in W^{1,1}_{\rm loc}\).

Consequently the closed set \(\{c=0\}\) has zero local \(W^{1,1}\) capacity. Explicitly, after a harmless rescaling of \(c\), the continuous Sobolev cutoffs

\[
\theta_L=
\min\left\{1,\frac{(-\log c-L)_+}{L}\right\}
\tag{RC26}
\]

equal one on a neighborhood of the zero set and tend to zero in \(W^{1,1}\) locally after multiplication by a fixed spatial cutoff. Their gradient cost is at most \(L^{-1}\|\nabla\log c\|_{L^1}\), and their \(L^1\) norm tends to zero.

Since \(a\) is bounded and holomorphic where \(c>0\), testing its Cauchy–Riemann equation with \((1-\theta_L)\) times a compactly supported test and passing to the limit gives \(\overline\partial a=0\) throughout the parameter disk. Thus (RC24) removes this particular zero set without a trace \(L^2\) hypothesis.

One geometric sufficient condition for (RC24) is a uniform lower bound \(\det G\ge\delta>0\) almost everywhere for the absolutely continuous transverse \((w,u)\) block of the root. Positive partial convolution preserves that lower bound by concavity of \(\det^{1/2}\). Let \(m=\int\psi>0\), and let \(N_\psi=\int N_{\rm ac}\psi\,dy\) for the partially regularized root. The same concavity under averaging gives

\[
cN_\psi
\ge
\det\begin{pmatrix}
N_\psi&D_\psi\\
\overline D_\psi&c
\end{pmatrix}
\ge\delta m^2,
\qquad
\frac1c\le\frac{N_\psi}{\delta m^2}\in L^1_{\rm loc}.
\tag{RC27}
\]

Finite root mass supplies the last integrability. This is a sufficient condition on the pointwise absolutely continuous root block. It must not be inferred from a lower bound for the Bedford–Taylor cofactor density unless equality of that density with the pointwise absolutely continuous square has independently been justified.

Condition (RC24) is additional. Neither positive cofactor density almost everywhere nor the available positive \(L^r\) moment has supplied this inverse averaged-root estimate. The argument does not infer removability from full measure alone.

## The remaining compensation problem

The argument lowers the needed root moment from \(L^2\) to finite mass in a specific differential configuration. Its mechanism is explicit: regularize variables along which the coefficient \(a\) is invariant, use positivity to put the mixed coefficient measures in \(L^2\), then commute weak Hessian derivatives to obtain (RC15).

The actual general measurable direction is not known to admit the shear form (RC1), and its coefficients are not known to be continuous. Without invariance under the partial convolution, the exact annihilation equation acquires a commutator. No estimate here controls that commutator in the topology needed for the root–derivative pairing. Moreover, the passage (RC16)–(RC22) uses a local box with positive density almost everywhere and the explicit fiberwise holomorphic affine flow.

The lemma therefore proves a genuine special-case weak pairing, not the unrestricted holomorphic selector. Extending its cancellation to arbitrary nilpotent concentration, and treating the remaining zero-coefficient set, are still required.
