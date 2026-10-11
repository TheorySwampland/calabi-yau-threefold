# Zero charge at a polygon cone

## Result

Let \(E_n\), \(n\geq3\), denote the surface germ that is the affine Stanley–Reisner cone on an \(n\)-cycle. Every flat one-parameter smoothing of \(E_n\) has

\[
b_2(M)\geq1
\tag{1}
\]

for its actual local Milnor fiber \(M\). In particular, the potential zero-charge case \((b_1,b_2)=(1,0)\) cannot occur.

For algebraic smoothing germs, combining (1) with the established local class-group and complexity argument in [smoothing-chern.md](smoothing-chern.md#local-nonnegativity) gives

\[
\chi(M)=0
\quad\Longleftrightarrow\quad
(b_1(M),b_2(M))=(2,1)
\quad\Longleftrightarrow\quad
\text{the smoothing germ is a full-boundary toric monomial germ}.
\tag{2}
\]

The new ingredient is a nonzero period on a torus that lifts from the smooth part of one central component. The bound (1) also holds for complex analytic smoothing germs. The classification (2) is asserted here only for algebraic germs, matching the scope of the class-group and complexity input. Neither statement assumes that the total space is smooth or that the smoothing is initially toroidal.

## Period argument

Write the smoothing as

\[
f:(\mathcal Y,p)\longrightarrow(\Delta,0),
\qquad f^{-1}(0)=(E_n,p).
\]

The central germ is Gorenstein. Flatness therefore makes \(f\) a Gorenstein morphism near \(p\). Its relative dualizing sheaf is invertible there and, after shrinking the representative, admits a nowhere-zero generator \(\omega\). Its restrictions are a generator \(\omega_0\) of the central dualizing sheaf and a holomorphic two-form \(\omega_t\) on each smooth fiber. The openness and invertibility assertions are standard relative duality facts; see [Stacks, Lemma 48.25.10](https://stacks.math.columbia.edu/tag/0C02).

Choose a normalization component

\[
\nu_i:(\mathbf C^2,0)\longrightarrow(E_n,p).
\]

With coordinates \(x,y\), its conductor is the union of the two axes. The normalization formula for the dualizing sheaf gives

\[
\nu_i^*\omega_{E_n}
\simeq
\omega_{\mathbf C^2}\bigl((x=0)+(y=0)\bigr).
\tag{3}
\]

Here no reflexive-hull correction remains: \(\omega_{E_n}\) is invertible, as is its pullback to the smooth normalization. Formula (3) is the Cartier case of [Kollár, *Semi-log-canonical singularities*, formula (8.4), printed p. 7](https://web.math.princeton.edu/~kollar/book/chap3.pdf). It follows that

\[
\nu_i^*\omega_0
=u(x,y)\frac{dx\wedge dy}{xy},
\qquad u(0,0)\neq0,
\tag{4}
\]

where \(u\) is a holomorphic unit.

Fix sufficiently small positive radii \(a,b\) and the oriented product torus

\[
T_0=\{|x|=a,\ |y|=b\}.
\]

Its image is contained in the smooth locus of \(E_n\), strictly inside a fixed Milnor ball. The morphism \(f\) is smooth near this compact torus. Smooth local lifting therefore supplies embedded tori \(T_t\) in the nearby fibers, converging smoothly to \(T_0\) and remaining inside the same Milnor ball. The two-variable Cauchy formula gives

\[
\lim_{t\to0}\int_{T_t}\omega_t
=\int_{T_0}u(x,y)\frac{dx\wedge dy}{xy}
=(2\pi i)^2u(0,0)\neq0.
\tag{5}
\]

Thus the nearby periods are nonzero. A holomorphic two-form on a smooth complex surface is closed. Since \(\omega_t\) is defined on the entire local Milnor fiber, Stokes' theorem implies

\[
[T_t]\neq0\quad\text{in }H_2(M_t,\mathbf C).
\]

This proves (1). The torus is chosen in the smooth central locus and then lifted; no identification of the complete Milnor fiber with a global affine fiber is used.

## Consequence

For an algebraic smoothing germ, the established argument gives \(b_1(M)\leq2\), and its equality case identifies the smoothing analytically with a full-boundary toric monomial germ, whose actual local fiber has homotopy type \((S^1)^2\). Connected Stein surface topology gives

\[
\chi(M)=1-b_1(M)+b_2(M).
\]

If \(\chi(M)=0\), (1) forces \(b_1(M)=1+b_2(M)\geq2\); hence \((b_1,b_2)=(2,1)\). The established equality case now proves (2). Consequently every algebraic polygon-cone smoothing that is not analytically of the full-boundary toric monomial type has integer charge at least one.

This is a local classification of zero charge. It does not yet force a positive charge in each cyclic block: [smoothing-milnor-torus.md](smoothing-milnor-torus.md) constructs zero-charge toric smoothings for every \(n\geq3\), so the remaining obstruction must concern compatibility among local charts in a global smoothing. The ordinary double-crossing germ also remains distinct: on its normalization there is only one conductor branch, and the two-dimensional residue torus used above is unavailable.
