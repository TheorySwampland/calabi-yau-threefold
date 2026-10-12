# Algebraization boundary of the toric collar

Date: 2026-10-12. Scope: the distinction between the standalone algebraic collar in [flag-collar-height.md](flag-collar-height.md), a formal neighborhood of central strata, and the bounded analytic nearby piece in [flag-degree-four.md](flag-degree-four.md). The results below give an actual algebraic obstruction to retaining the whole toric family as an algebraic chart. They do not exclude a formal or bounded analytic realization of the collar, and do not bound its length.

## Result

The algebraic collar constructed from the positive height has generic fiber \((\mathbf G_m)^3\). It cannot embed as a Zariski-open family in a projective Calabi–Yau smoothing. More strongly, it cannot map algebraically to such a smoothing with dominant generic-fiber map. The generic fiber would be unirational and would have no nonzero regular three-form.

This does not apply to an isomorphism of formal completions or to an analytic identification on a bounded neighborhood of a phase torus. Those are strictly weaker assertions. The explicit quintic family below has a primitive very ample polarization, a nonzero holomorphic volume, and a formal torus neighborhood, while its algebraic generic chart is a degree-five cover of the torus.

There is a further obstruction concerning the volume. If \(\Omega\) is a nonzero holomorphic top form on a smooth projective \(n\)-fold, then

\[
\boxed{\Omega\ne c\,d\log f_1\wedge\cdots\wedge d\log f_n}
\tag{1}
\]

for rational functions \(f_i\) and a nonzero scalar \(c\). Thus a volume-normalized formal or analytic toric coordinate system cannot have all its characters extend as rational functions. This assertion does not require the characters to generate the function field.

## Algebraic open chart

Work over a characteristic-zero field \(K\), with algebraic closure understood if necessary. Let \(X/K\) be a smooth projective geometrically integral \(n\)-fold with

\[
H^0(X,\omega_X)\ne0.
\]

There is no dominant rational map \((\mathbf G_m)^n\dashrightarrow X\). Such a map would give a dominant generically finite rational map \(\mathbf P^n\dashrightarrow X\). Properness of \(X\) makes this map regular at every codimension-one point of \(\mathbf P^n\). A nonzero regular top form on \(X\) pulls back to a nonzero regular top form on that domain of definition, since the function-field extension is separable. It extends across the remaining codimension-at-least-two set because \(\omega_{\mathbf P^n}\) is locally free and \(\mathbf P^n\) is normal. This contradicts

\[
H^0(\mathbf P^n,\omega_{\mathbf P^n})=0.
\]

Apply this with \(K=\mathbf C((t))\), or with the function field of a complex base curve. Denote by \(\mathcal T\) the standalone toric family in [flag-collar-height.md](flag-collar-height.md#toric-consequence). Removing its horizontal toric boundary and unwanted vertical components gives

\[
\mathcal T_\eta=(\mathbf G_m)^3_K.
\tag{2}
\]

If \(\mathcal T\) were a Zariski-open subscheme of a projective Calabi–Yau family \(\mathcal X\), (2) would be a dense open torus in \(X_\eta\), contrary to the preceding argument. The stronger assertion about dominant maps also excludes a direct algebraic étale chart from this entire toric family to \(\mathcal X\).

There is an additional elementary distinction for the open set used in the Cartier calculation. If

\[
\mathcal U_{\mathcal X}
=\mathcal X\setminus\bigcup_{\text{exterior central component}}D_i,
\]

then only vertical subsets have been removed, so

\[
(\mathcal U_{\mathcal X})_\eta=X_\eta.
\tag{3}
\]

Its generic fiber is still the entire proper Calabi–Yau fiber. It cannot be identified with \(\mathcal T\). Any comparison of their neighborhoods must specify completion, an étale neighborhood, or analytic shrinking; equality of their central open strata does not imply equality of these algebraic families.

Consequently gluing the displayed toric family to further algebraic pieces by open immersions, while retaining that family as an open piece, cannot produce a projective Calabi–Yau smoothing for any length. Formal gluing followed by algebraization is a different operation and is not excluded.

## Explicit projective comparison

Consider the pencil in \(\mathbf P^4\)

\[
Q_t(x)=x_0x_1x_2x_3x_4
+t(x_0^5+x_1^5+x_2^5+x_3^5+x_4^5)=0.
\tag{4}
\]

The central fiber is the Stanley–Reisner union of five coordinate \(\mathbf P^3\)'s. For \(t\ne0\), a singular point cannot have a zero coordinate: the partial derivatives would force every coordinate to vanish. At a singular point with all coordinates nonzero, multiplying each partial derivative by its coordinate gives

\[
P+5t x_i^5=0,\qquad P=\prod_i x_i.
\]

Multiplying these five equations implies \((5t)^5=-1\). Thus the generic fiber, and every sufficiently small nonzero complex fiber, is smooth. Adjunction gives a nonzero global holomorphic three-form. The hyperplane polarization is very ample and primitive; if it were divisible by an integer \(j>1\), its cube \(5\) would be divisible by \(j^3\). The usual Lefschetz theorem also gives Picard rank one.

Set \(x_4=1\), invert \(x_1x_2x_3\), and write

\[
z_i=x_i,\qquad y=x_0,\qquad
u=z_1z_2z_3,\qquad
S=z_1^5+z_2^5+z_3^5+1.
\]

The algebraic chart has coordinate ring

\[
B=\mathbf C[t,z_1^{\pm1},z_2^{\pm1},z_3^{\pm1},y]/
\bigl(uy+t(y^5+S)\bigr).
\tag{5}
\]

Its whole central fiber is the dense torus of the component \(x_0=0\). Let \(A_0=\mathbf C[z_1^{\pm1},z_2^{\pm1},z_3^{\pm1}]\). The derivative with respect to \(y\), reduced modulo \(t\), is the unit \(u\). The unique formal implicit solution is

\[
y=-\frac{S}{u}t+\frac{S^5}{u^6}t^6+O(t^{11})
\in tA_0[[t]].
\tag{6}
\]

It gives an isomorphism

\[
\boxed{\widehat B^{\,(t)}\cong A_0[[t]].}
\tag{7}
\]

This can be proved recursively from \(y=-t(S+y^5)/u\). In \(\widehat B\), the equation first gives \(y\in t\widehat B\); substitution and uniqueness then give mutually inverse maps in (7). It is also the usual formal consequence of the Jacobian criterion for an étale map; see [Stacks Project, Section 59.26](https://stacks.math.columbia.edu/tag/03PA).

By contrast, over \(K=\mathbf C((t))\), equation (5) becomes

\[
y^5+\frac ut\,y+S=0.
\tag{8}
\]

The projection to \((\mathbf G_m)^3_K\) is finite of degree five. Its defining polynomial is irreducible because the smooth projective generic quintic is geometrically integral. In particular (6) is not a rational function in \(K(z_1,z_2,z_3)\).

Thus the formal torus in (7) sits in the completion of a genuinely different algebraic generic fiber. Completion isolates the branch with \(y\to0\); it does not turn the degree-five algebraic projection into an algebraic isomorphism. After inverting \(u+5ty^4\), this is already a concrete étale neighborhood inducing an isomorphism on completions, while the generic function-field extension remains degree five.

There is an equally concrete complex analytic comparison. On any fixed compact polyannulus in the \(z_i\), the derivative \(u\) is bounded away from zero. For sufficiently small \(t\), the implicit solution with \(y\) near zero converges uniformly on a slightly smaller polyannulus. Uniqueness glues the local implicit solutions. Therefore the smooth projective quintic contains a genuine analytic torus collar, with its hyperplane line bundle trivialized by \(x_4\). The chart does not extend to the whole algebraic torus.

This example has \(c_2H=50\); its role is to distinguish the categories, not to realize the flag numerical candidate.

## Completion and generic fiber

Write \(R=\mathbf C[[t]]\). The completion appearing in (7) is the restricted Laurent-series algebra

\[
R\langle z_1^{\pm1},z_2^{\pm1},z_3^{\pm1}\rangle
=A_0[[t]].
\]

It is larger than \(R[z_1^{\pm1},z_2^{\pm1},z_3^{\pm1}]\): each coefficient of \(t^k\) has finite Laurent support, but that support need not be uniformly bounded as \(k\) grows.

Its non-Archimedean generic fiber is

\[
\operatorname{Sp}K\langle z_1^{\pm1},z_2^{\pm1},z_3^{\pm1}\rangle
=\{|z_1|=|z_2|=|z_3|=1\},
\tag{9}
\]

an affinoid domain in the analytic torus. It is not the analytification of the whole algebraic torus. This formal-torus distinction is described in [Yamaki, §1.3](https://arxiv.org/pdf/1211.0406v3); that section also describes domains obtained from bounded valuation polytopes.

Proper formal GAGA concerns the completion of a proper family together with its global compatible data. It does not identify two nonproper algebraic open neighborhoods merely because their completions agree. Equations (5)–(8) provide an explicit counterexample to that inference. A proper polarized formal scheme obtained by gluing such completions may algebraize, but the resulting algebraic open neighborhoods need not be the original standalone toric algebras.

Formal comparison is still useful for Cartier relations supported on the central fiber. For a fixed marked vertical divisor, being Cartier is detected after faithfully flat completion of its local ring. Such a comparison does not require an algebraic open immersion of the whole toric model. On the other hand, the compact differential-topological construction in [flag-degree-four.md](flag-degree-four.md) explicitly assumes a convergent analytic identification on the needed neighborhood; a purely formal identification alone has not supplied that assumption.

## Rational logarithmic volume

We prove (1). If its right-hand side is nonzero, the rational functions \(f_1,\ldots,f_n\) are algebraically independent. They determine a generically finite rational map

\[
f:X\dashrightarrow(\mathbf P^1)^n.
\]

Normalize \((\mathbf P^1)^n\) in \(K(X)\), obtaining a finite map \(q:V\to(\mathbf P^1)^n\). The birational map \(V\dashrightarrow X\) is defined at the generic point of every prime divisor of \(V\), because \(X\) is proper and \(V\) is normal.

Let \(D=\{z_1=0\}\) be a coordinate boundary divisor, and choose a prime \(F\subset V\) lying over and dominating \(D\). The generic point of \(F\) is smooth. If \(s\) is its local parameter and \(m>0\) the ramification index, then

\[
q^*z_1=s^m v
\]

with \(v\) a unit. The rational form

\[
q^*(d\log z_1\wedge\cdots\wedge d\log z_n)
\]

has residue

\[
m\,q_F^*(d\log z_2\wedge\cdots\wedge d\log z_n)
\tag{10}
\]

along \(F\). This residue is nonzero: \(F\to D\) is generically finite and separable. Thus the form has a genuine simple pole at \(F\). The rational pullback of the regular form \(\Omega\) from \(X\), however, is regular there. This contradiction proves (1).

For a complex analytic chart, equality of the two forms on a nonempty analytic open set implies equality as rational forms if all chart functions are rational. Hence the same obstruction applies to an analytic volume-normalized torus chart. It also applies to a formal chart whenever its character functions come from the generic rational function field: faithful completion then identifies the rational differential forms.

## Formal volume normalization

The quintic illustrates why the obstruction does not prevent a formal toric volume chart. Its residue form, in (5), is

\[
\Omega_t
=\frac{dz_1\wedge dz_2\wedge dz_3}{u+5ty^4}
=\frac{u}{u+5ty^4}
\,d\log z_1\wedge d\log z_2\wedge d\log z_3.
\tag{11}
\]

The coefficient is a formal unit congruent to one modulo \(t\), with expansion

\[
\frac{u}{u+5ty^4}
=1-\frac{5S^4}{u^5}t^5+O(t^{10}).
\]

In particular the rational coordinates \(z_i\) do not give a constant logarithmic coefficient. Their formal torus period, divided by \((2\pi i)^3\), is the constant Laurent coefficient

\[
c(t)=1-120t^5+O(t^{10})\in R^\times.
\tag{12}
\]

A formal change of torus coordinates, equal to the identity modulo \(t\), puts (11) into \(c(t)\,d\log w_1\wedge d\log w_2\wedge d\log w_3\). Here is a direct formal argument. The top algebraic de Rham cohomology of the torus is one-dimensional, and the class of a Laurent-polynomial multiple of the logarithmic volume is its constant Laurent coefficient. At each \(t\)-order, the remaining nonconstant Laurent polynomial \(g\) is a logarithmic divergence: for a monomial \(z^a\ne1\), choose \(a_i\ne0\) and use the vector field \(z^a z_i\partial_{z_i}/a_i\). Its divergence is \(z^a\). Exponentiating the resulting vector field multiplied by the appropriate power of \(t\) removes that order. The infinite composition converges \(t\)-adically.

Equation (1) now implies that the normalized characters \(w_i\) cannot all be rational functions on the generic quintic. Formal normalization and rational extension are separate conditions even with a primitive very ample polarization and an actual global holomorphic volume.

## Consequence for the flag construction

The positive-height result supplies a valid standalone algebraic toric model and therefore a valid formal model after completion. It does not supply an algebraic open neighborhood inside a projective Calabi–Yau family; the latter interpretation is impossible by (2). The first collar's local smoothing orders and toric equations remain valid.

The next meaningful compatibility problem is formal or analytic gluing to the exterior, together with a global polarized algebraization. Its transition functions and lifted sections may require unbounded Laurent expansions. If a proposed construction instead retains a dominant algebraic map from the whole generic torus, or makes the volume-normalized toric characters rational, the obstruction above rules it out immediately.

Neither obstruction currently forces a charge growing with \(L\). The actual flag formal attachment, its polarized algebraization, and a uniform degree bound remain unresolved.
