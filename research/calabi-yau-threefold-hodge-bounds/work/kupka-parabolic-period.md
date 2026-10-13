# Parabolic holonomy and transverse elliptic deformation

## Result

Trivial full holonomy along the elliptic fibers changes the deformation problem left by [the genus-one pencil note](kupka-genus-one-pencil.md). In the presence of a holomorphic Calabi–Yau volume form, the symplectic period of a nearby leaf is a holomorphic transverse one-form invariant under the strong saddle-node meridian. A nontrivial parabolic germ preserves no nonzero holomorphic one-form. Therefore this period vanishes to every order.

In complex surface dimension two, vanishing of that period suffices for actual compact elliptic curves to persist in the nearby leaves. A local Moser argument, the real Lagrangian neighborhood theorem, and an explicit elliptic implicit-function argument prove this without compactness of the leaves or an ambient semiregularity theorem. The resulting curves cover an analytic neighborhood.

The full deduction below is new within this exploration and remains pending independent review. Its decisive hypothesis is trivial **full** fiber holonomy. Trivial linear Bott holonomy alone does not suffice, as the [symplectic suspension example](kupka-symplectic-suspension.md) demonstrates.

## Local hypothesis

Let \(X\) be a complex threefold carrying a nowhere vanishing holomorphic three-form \(\Omega\), and let \(\mathcal F\) be a codimension-one holomorphic foliation. Assume that an embedded strong surface germ \(A_0\subset X\) has a proper smooth holomorphic fibration

\[
q:A_0\longrightarrow\Delta_t
\tag{1}
\]

whose fibers \(F_t\) are connected elliptic curves. Assume also:

* \(C=F_0\) consists entirely of Kupka points with transverse saddle-node type.
* \(A_0\) is the strong separatrix, and \(\mathcal F\) is regular along \(A_0\setminus C\).
* For \(t\ne0\), the holonomy representation of \(\pi_1(F_t)\) in the transverse one-variable biholomorphism germs of \(\mathcal F\) is trivial.

The conclusion is that a neighborhood of any sufficiently nearby \(F_t\), \(t\ne0\), is covered by embedded compact elliptic curves lying in regular leaves of \(\mathcal F\).

Hypothesis (1) describes an ordinary smooth distinguished fiber. In the notation of the pencil note, this is the case \(r=1\). The proof below does not claim that a multiple distinguished fiber has already been reduced to this setting.

The compact rational normalization is not needed after these local hypotheses are available. Its role in the proposed application is to produce the pencil and, through nonisotrivial monodromy, the full-holonomy condition. That separate input must be established before applying this note.

## First integral and leafwise period

Choose a small \(t_*\ne0\). Trivial full holonomy along \(F_{t_*}\) gives a holomorphic first integral

\[
s:U\longrightarrow\Delta_s,\qquad ds\ne0,
\qquad A_0\cap U=\{s=0\}
\tag{2}
\]

on a neighborhood of \(F_{t_*}\). One constructs it by continuing a local transverse coordinate around the compact curve. A sufficiently small neighborhood of \(F_{t_*}\) inside the central leaf retracts onto \(F_{t_*}\), so its only possible monodromy is precisely the assumed fiber holonomy.

Write \(S_s\) for the nearby surface pieces given by (2). The volume form induces their nowhere degenerate holomorphic two-forms

\[
\sigma_s=\left.\frac{\Omega}{ds}\right|_{S_s}.
\tag{3}
\]

Here division means the canonical relative form: locally \(\Omega=ds\wedge\widetilde\sigma\), and the restriction of \(\widetilde\sigma\) to a fiber is independent of its choice. Each \(\sigma_s\) is closed, because it is a holomorphic top form on a complex surface.

After shrinking, smooth trivializations of (2) near the compact curve provide a transported real two-cycle

\[
\Gamma_s\subset S_s,\qquad \Gamma_0=F_{t_*}.
\]

The local period

\[
P(s)=\int_{\Gamma_s}\sigma_s
\tag{4}
\]

is holomorphic. This is the usual local differentiation of periods of a relative closed holomorphic form; it only involves compact cycles, so properness of the full leaf is unnecessary. The chosen surface neighborhoods can be taken to retract onto \(\Gamma_s\). In particular their second real cohomology is one-dimensional, detected by integration over \(\Gamma_s\).

The complex curve \(F_{t_*}\) is isotropic for \(\sigma_0\), so \(P(0)=0\). The next step proves the much stronger assertion \(P\equiv0\).

## Parabolic continuation

Move \(t_*\) once around a small circle about \(0\) in the base of (1). Cover this loop by finitely many simply connected bands. A compact band of fibers over a contractible base disc retracts onto its elliptic fiber. Consequently its fundamental group is the fiber fundamental group, and the full-holonomy hypothesis makes a local transverse coordinate single valued after analytic continuation throughout that band. A finite cover and uniform shrinking give a genuine submersion on a neighborhood of the compact portion of the band. This is continuation of regular-foliation first integrals along a compact subset; it does not treat the elliptic curve as a full leaf or invoke Reeb stability for that curve.

On overlaps the first integrals are related by

\[
s_j=g_{ij}(s_i).
\]

Since the ambient volume form is the same, the relative two-forms satisfy

\[
\sigma_i=g'_{ij}(s_i)\,\sigma_j
\tag{5}
\]

after identifying the leaf pieces. The compact torus cycles transport through these overlaps. Returning around the loop preserves their oriented fundamental class: the central smooth elliptic fibration extends across \(t=0\), and its monodromy on the top homology of a fiber is the identity. The same topological identification holds for the nearby transported cycles after shrinking the transverse disc.

Let \(h\) be the resulting transverse holonomy germ of this loop. Integrating (5) around the bands therefore gives

\[
P(h(s))\,h'(s)=P(s).
\tag{6}
\]

Equivalently, the one-form \(P(s)\,ds\) is invariant under \(h\). This transformation rule uses the ambient volume, not merely the flat normal line bundle.

Because \(C\) is a smooth fiber of (1), the chosen loop is a strong meridian around the Kupka curve. A transverse saddle-node has nontrivial parabolic strong holonomy. Thus, in a transverse coordinate,

\[
h(s)=s+c\,s^m+O(s^{m+1}),
\qquad c\ne0,\quad m\ge2.
\tag{7}
\]

This is the strong-meridian holonomy discussed in [the strong-separatrix note](kupka-strong-separatrix.md); its first nonidentity term comes from the nonzero saddle-node jet. Its multiplier is one because the weak transverse eigenvalue is zero.

Suppose \(P(s)=a s^\ell+O(s^{\ell+1})\), with \(a\ne0\) and \(\ell\ge0\). Then the first nonzero term of the difference in (6) is

\[
P(h(s))h'(s)-P(s)
=ac(\ell+m)s^{\ell+m-1}
 +O(s^{\ell+m}).
\tag{8}
\]

Its coefficient is nonzero, a contradiction. Therefore

\[
\boxed{P(s)\equiv0.}
\tag{9}
\]

This is an exact analytic vanishing statement, not just a vanishing of the first derivative or of a finite collection of obstruction classes.

## Local period criterion

The following independent fact turns (9) into curves.

**Lemma.** Let \(S_s\) be a smooth local family of complex surface neighborhoods of a compact elliptic curve \(F\subset S_0\), equipped with smoothly varying holomorphic symplectic forms \(\sigma_s\). Transport the fundamental class of \(F\) in this family. If

\[
\int_{[F]}\sigma_s=0
\quad\text{for every sufficiently small }s,
\tag{10}
\]

then the nearby surfaces contain compact embedded elliptic curves near \(F\). These curves, allowing their intrinsic deformation parameter as well as \(s\), cover a neighborhood of \(F\) in the total family.

Only a neighborhood of \(F\) is involved. No compactness assumption on \(S_s\) occurs.

### Real symplectic identification

Use a smooth trivialization to work on a fixed differentiable tubular neighborhood \(V\) of \(F\), with \(V\) retracting onto \(F\). Set

\[
\eta_s=\operatorname{Re}\sigma_s,\qquad
\beta_s=\operatorname{Im}\sigma_s.
\]

Both are closed real symplectic forms. Condition (10) says that their de Rham classes on \(V\) are zero, because \(H^2(V,\mathbf R)\simeq H^2(F,\mathbf R)\) and the integral detects this group.

The local parametric Moser argument identifies \(\eta_s\) with \(\eta_0\). Explicitly, along a parameter path choose a smooth primitive

\[
d\lambda_\tau=\frac{d}{d\tau}\eta_{\tau s},
\]

and solve

\[
\iota_{V_\tau}\eta_{\tau s}=-\lambda_\tau.
\tag{11}
\]

The resulting local flow gives \(\Phi_s^*\eta_s=\eta_0\). Compactness of \(F\) ensures that this flow exists on a common smaller neighborhood for small parameters. Replace the other forms and complex structures by their pullbacks as well. From now on the real symplectic form is fixed, whereas \(\beta_s\) and the complex structures vary.

Since \(F\) is a complex curve in \(S_0\), it is Lagrangian for \(\eta_0\). The real Lagrangian neighborhood theorem identifies a neighborhood of it with a neighborhood of the zero section in \(T^*F\), with its canonical real symplectic form. This is the standard theorem of [Weinstein, *Symplectic manifolds and their Lagrangian submanifolds*](https://doi.org/10.1016/0001-8708(71)90020-X).

### Scalar elliptic equation

Choose a metric in the conformal class of the complex structure \(J\) on \(F\). Let \(\alpha\) range over the harmonic real one-forms on \(F\), and let \(u\) be a real function of mean zero. The graph

\[
L_{\alpha,u}=\operatorname{graph}(\alpha+du)\subset T^*F
\tag{12}
\]

is Lagrangian for the fixed real symplectic form. Define

\[
\mathcal Q(s,\alpha,u)
=\left.\beta_s\right|_{L_{\alpha,u}},
\tag{13}
\]

pulled back to \(F\) by its graph parameterization. This is a real two-form on \(F\).

Its integral is zero for every sufficiently small triple \((s,\alpha,u)\). Indeed, each graph is homologous to the zero section in the tubular neighborhood, and condition (10) gives

\[
\int_F\mathcal Q(s,\alpha,u)=0.
\tag{14}
\]

At \((s,\alpha,u)=(0,0,0)\), the value of (13) is zero. Its linearization in \(u\) is particularly simple. If \(V\) is the normal variation determined by \(du\), the graph convention identifies \(\iota_V\eta_0|_F\) with \(du\), up to a fixed overall sign. Since \(\sigma_0=\eta_0+i\beta_0\) is complex bilinear,

\[
\left.\iota_V\beta_0\right|_F
=-du\circ J
\tag{15}
\]

with the same harmless sign convention. Cartan's formula and \(d\beta_0=0\) give

\[
D_u\mathcal Q(0,0,0)(u)
=-d(du\circ J)
=dd^c u,
\tag{16}
\]

where \(d^cu=-du\circ J\).

On a compact connected Riemann surface, \(dd^c\) is an isomorphism

\[
C^{j+2,\theta}(F,\mathbf R)_0
\longrightarrow
\left\{\gamma\in C^{j,\theta}\Omega^2(F,\mathbf R):
\int_F\gamma=0\right\},
\tag{17}
\]

for \(j\ge1\) and \(0<\theta<1\); the subscript denotes mean zero. This is the scalar Laplace equation with its constant kernel removed.

The nonlinear map (13) is a smooth map between these Banach spaces. Equations (14) and (17) allow the implicit-function theorem to solve uniquely for a small \(u=u(s,\alpha)\). Its resulting graph is isotropic for both \(\eta_0\) and \(\beta_s\).

### Complex curve and covering

A real two-plane in a complex symplectic surface which is isotropic for both the real and imaginary parts of the holomorphic symplectic form is a complex line. Indeed, if \(v,w\) form a real basis, then \(\sigma_s(v,w)=0\); the complex symplectic orthogonal of the nonzero vector \(v\) in complex dimension two is exactly \(\mathbf C v\). Hence \(w\in\mathbf C v\), and the real plane is invariant under the complex structure.

Thus the graphs just constructed are complex curves for the pulled-back complex structures. Returning through the Moser identification produces compact embedded holomorphic curves in \(S_s\). They are topologically tori, hence elliptic. The solutions are smooth by elliptic regularity; equivalently, their complex tangency identifies them locally with holomorphic submanifolds. The real and imaginary isotropy characterization is also [Hitchin, *The moduli space of complex Lagrangian submanifolds*, Proposition 1](https://arxiv.org/pdf/math/9901069).

Finally, these curves cover a neighborhood. The harmonic parameter \(\alpha\) has two real dimensions. At the origin,

\[
D_\alpha\mathcal Q(0,0,0)(\alpha)
=-d(\alpha\circ J)=0,
\]

because a harmonic one-form on a Riemann surface is both closed and coclosed. Therefore the derivative of \(u(s,\alpha)\) in the harmonic direction vanishes at the origin. The infinitesimal curve displacement in that direction is the normal vector corresponding to \(\alpha\).

On an elliptic curve, the two-dimensional real space of harmonic one-forms evaluates isomorphically onto the real cotangent space at every point: it is spanned by the real and imaginary parts of a nowhere vanishing holomorphic one-form. Thus the evaluation map for the family has:

* two real tangent directions from a point moving on \(F\);
* two real normal directions within \(S_0\) from \(\alpha\);
* two real directions transverse to \(S_0\) from the complex parameter \(s\).

Its derivative is an isomorphism at the central curve. The ordinary inverse-function theorem implies that the union of these compact holomorphic curves contains an open neighborhood of \(F\). This proves the lemma.

## Consequence for a nef normal bundle

Apply the lemma to the period vanishing (9). The resulting compact elliptic curves lie in the regular surface leaves supplied by the first integral. The foliation normal line bundle restricts trivially to each such curve: \(ds\) is a nowhere vanishing local conormal section on its whole neighborhood. In particular,

\[
N_{\mathcal F}\cdot F'=0
\tag{18}
\]

for every curve \(F'\) in the constructed family.

If \(X\) is projective, these compact analytic curves are algebraic. If \(N_{\mathcal F}\) is nef with maximal nef dimension \(n(N_{\mathcal F})=3\), an open set covered by the curves (18) is impossible. A very general point of that open set would lie on a curve of zero degree, contrary to the defining property of the nef reduction when its general fiber is a point.

One may equivalently extract a global covering family. All the nearby curves are isotopic to the original fiber, so have the same homology class, degree, and arithmetic genus. In a fixed projective embedding they therefore have a fixed Hilbert polynomial. The corresponding Hilbert scheme has finitely many irreducible components. Select those containing members of the local elliptic family. The union of their universal-family images contains the analytic open set just obtained. These images are closed algebraic subsets of \(X\), so at least one of the selected components dominates \(X\). That component contains a smooth elliptic member, hence has a dense open set of smooth elliptic members, all of zero \(N_{\mathcal F}\)-degree.

Consequently the local hypotheses in this note exclude such a maximal-nef-dimension residual configuration. In the rational genus-one route, proving trivial full fiber holonomy now supplies the required transverse deformation step for an ordinary distinguished fiber.

## Scope

The new conclusion is stronger than normal-sequence splitting: it produces actual elliptic curves transverse to the original invariant surface and an open set covered by them. The proof does not infer unobstructedness from the two trivial end terms of a normal sequence.

The remaining inputs are substantial. This note assumes full fiber holonomy is trivial, assumes an ordinary smooth distinguished fiber, and uses an everywhere-Kupka saddle-node curve. It does not address a multiple distinguished fiber, an isotrivial pencil whose fiber holonomy may survive, or exceptional non-Kupka points. It also does not establish the global reduction from arbitrary projective Calabi–Yau threefolds to this configuration, and therefore does not prove the unrestricted Hodge bound.
