# Weak algebraization after isotrivial holonomy reduction

## Result

In the isotrivial rational genus-one branch, surviving nonlinear fiber holonomy has an additional projective consequence when the finite elliptic monodromy has order \(3\), \(4\), or \(6\). The analytic flow reduction in [Isotrivial holonomy and analytic flow](isotrivial-holonomy-flow.md) makes the strong saddle-node holonomy analytically normalizable. The transverse saddle-node is therefore analytically orbitally equivalent to its zero-residue normal form, and its weak separatrix converges.

The resulting smooth weak surface germ either has algebraic closure or forces the ambient foliation to be a rational pullback from a variety of dimension at most two. This algebraization argument uses the reduced elliptic curve inside the smooth weak surface; it does not assume that the foliation singular scheme restricts to a reduced curve on that surface.

If the pullback alternative has been excluded, there is thus an invariant algebraic weak surface. When the strong normal torsion order is greater than one, this surface is distinct from the original rational strong surface. These deductions are complete under the hypotheses below and remain pending independent review. They do not prove abundance of the ambient nef normal bundle.

## Hypothesis

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a codimension-one foliation. Assume the strong-separatrix and rational-pencil setting of [the genus-one pencil note](kupka-genus-one-pencil.md):

* \(C\) is a compact smooth elliptic everywhere-Kupka saddle-node component.
* The strong surface germ algebraizes to an invariant prime surface \(A\), whose normalization resolution \(T\) is rational.
* The distinguished lift \(C_s\subset T\) has torsion normal bundle of exact order \(r\), and generates the genus-one pencil \(f:T\to\mathbf P^1\).
* After deleting finitely many vertical fibers containing the boundary, singularities, and multiple fibers, the remaining surface \(T_U\) immerses into the regular foliation locus and satisfies \(g^*N_{\mathcal F}|_F\simeq\mathcal O_F\) on every fiber.
* The pencil is isotrivial, with elliptic monodromy image of order \(d\in\{3,4,6\}\), and the full foliation holonomy along a smooth fiber is nontrivial.

The integer \(d\) is the order of the linear monodromy on \(H_1(F,\mathbf Z)\). It is different from the multiple-fiber index \(r\) and from the saddle-node multiplicity \(k+1\).

No assertion for \(d=2\) is included: the companion flow reduction leaves a possible nonconvergent formal generator in that case. The trivial-fiber-holonomy branch is treated instead by [the parabolic-period argument](kupka-parabolic-period.md) and its multiple-fiber extension.

## Strong holonomy and the normal form

The companion flow result supplies a convergent one-variable vector-field germ

\[
V=v(s)\frac{\partial}{\partial s},\qquad
\operatorname{ord}_0v=k+1\ge2,
\qquad
\operatorname{Res}_0\frac{ds}{v(s)}=0,
\tag{1}
\]

such that the fiber holonomy lies in its flow. Every holonomy germ that centralizes a nontrivial fiber element and is tangent to the identity is of the form \(\exp(tV)\).

A small meridian around the reduced strong curve \(C_s\), taken in its smooth surface germ, centralizes the nearby fiber group. This can be seen after trivializing the torsion normal bundle by a finite étale cover of \(C_s\): the meridian is the circle in the punctured normal-disc factor, whereas the fiber loops lie in the elliptic factor. The meridian also has trivial action on the fiber's first homology; translations possibly involved in the multiple-fiber quotient act trivially there. Its foliation holonomy \(h_s\) is a nontrivial parabolic germ, by the transverse saddle-node model. Consequently

\[
h_s=\exp(t_0V),\qquad t_0\ne0.
\tag{2}
\]

The residue-zero condition in (1) permits an explicit analytic normalization. Integrating the meromorphic differential gives a single-valued meromorphic primitive

\[
w(s)=\int\frac{ds}{v(s)}
=a s^{-k}(1+O(s)),\qquad a\ne0.
\]

After multiplying by a constant and taking the holomorphic \(k\)-th root of its unit factor, an analytic coordinate \(u\) makes \(V\) a nonzero constant multiple of \(u^{k+1}\partial_u\). Thus (2) is analytically conjugate, after scaling \(u\), to the strong holonomy of

\[
v_0=x\frac{\partial}{\partial x}
+y^{k+1}\frac{\partial}{\partial y},
\qquad
\omega_0=x\,dy-y^{k+1}\,dx.
\tag{3}
\]

Indeed, following a positive strong meridian amounts to time \(2\pi i\) for the vector field \(y^{k+1}\partial_y\).

The analytic conjugacy class of the strong holonomy determines the analytic orbital class of a saddle-node. The primary reference is [Martinet–Ramis, *Problèmes de modules pour des équations différentielles non linéaires du premier ordre*, Chapter V, Theorem 3.2 and Corollary 3.3, pp. 137–138](https://www.numdam.org/item/PMIHES_1982__55__63_0.pdf#page=76). Therefore the transverse saddle-node along \(C\) is analytically orbitally equivalent to (3). In the usual formal expression \(x(1+\alpha y^k)\partial_x+y^{k+1}\partial_y\), this says in particular that \(\alpha=0\): the dual of the strong-holonomy generator is proportional to \((y^{-k-1}+\alpha y^{-1})dy\), whose residue vanishes by (1)–(2).

In particular, its weak separatrix is convergent. Its weak meridian holonomy is the identity: on \(x\ne0\), the leaf equation of (3) is

\[
\frac{dx}{x}=\frac{dy}{y^{k+1}},
\]

and the right-hand side has zero residue. This last observation is a local property of the weak branch; it does not imply that all holonomy along the compact elliptic curve is trivial.

## Smooth weak surface and its thickened boundary

The unique formal weak branch is now analytic in each Kupka product chart. Its uniqueness and distinction from the strong eigenline make the local weak branches agree on overlaps. They glue to a smooth invariant surface germ \(W\) along \(C\). After shrinking, its set-theoretic intersection with the foliation singular locus is exactly \(C\).

Its curve normal line is the weak eigenline:

\[
N_{C/W}\simeq L_w,
\qquad L_w^{\otimes k}\simeq\mathcal O_C,
\qquad L_w\simeq L_s^{-1}.
\tag{4}
\]

These are the normal-jet torsion calculation and Calabi–Yau curve adjunction already established in [the strong-separatrix note](kupka-strong-separatrix.md). In particular \(N_{C/W}\) has exact order \(r\).

The singular scheme must be kept separate. In the normal form (3), the foliation singular ideal is \((x,y^{k+1})\). Its restriction to \(W=\{x=0\}\) is

\[
I_{\operatorname{Sing}(\mathcal F)}\mathcal O_W=(y^{k+1}).
\tag{5}
\]

Thus the singular intersection on \(W\) is thickened. We do not apply a smooth-singular-intersection assertion to (5). The argument below starts directly with the smooth reduced curve \(C\subset W\) and its torsion normal bundle.

## Algebraization from the reduced curve

We use the following form of the Ueda argument.

**Lemma.** Let \(X\) be a smooth projective threefold carrying a codimension-one foliation \(\mathcal F\). Let \(W\subset X\) be a smooth invariant analytic surface germ along a compact smooth connected curve \(C\), and suppose \(N_{C/W}\) is torsion. Then either the Zariski closure of \(W\) is an invariant algebraic surface, or \(\mathcal F\) is a rational pullback from a projective variety of dimension at most two.

This statement concerns the reduced embedded curve \(C\). It puts no condition on the scheme obtained by restricting the foliation singular ideal to \(W\).

**Proof.** The torsion condition gives \(C^2=0\). Ueda's neighborhood theorem has two relevant possibilities here: a proper local fibration of a neighborhood of \(C\), with central fiber supported on \(C\), or arbitrarily small strictly pseudoconcave neighborhoods of \(C\). The additional dense-unitary alternative requires a nontorsion normal line and is excluded. These inputs, including the torsion distinction, are stated in [Pereira, *Closed meromorphic 1-forms*, Theorem 7.10 and Remark 7.12](https://arxiv.org/html/2206.09745#S7.SS6).

Assume \(W\) has no algebraic surface closure. Its closure must then be all of \(X\), so restriction of rational functions embeds \(\mathbf C(X)\) in the meromorphic function field of \(W\). The latter field has transcendence degree at least three. Strict pseudoconcavity would instead bound that degree by the surface dimension two, by the Andreotti theorem stated as [Pereira, Theorem 7.11](https://arxiv.org/html/2206.09745#S7.SS6). Therefore the proper-fibration alternative holds.

The compact fibers of this local fibration are analytic curves in projective \(X\), hence algebraic. They lie inside the invariant surface germ, so they are tangent to \(\mathcal F\). Take the Zariski closure \(Z\) of the corresponding analytic parameter germ in the Hilbert scheme. Tangency to \(\mathcal F\) is a closed condition, so the universal family over \(Z\) still consists generically of tangent curves. Its image contains \(W\), and is therefore dense in \(X\). Thus a covering algebraic family of positive-dimensional subvarieties is tangent to \(\mathcal F\).

[Loray–Pereira–Touzet, *Singular foliations with trivial canonical class*, Lemma 2.4](https://w3.impa.br/~jvp/canonicalv3.pdf#page=9) then realizes \(\mathcal F\) as a rational pullback from a variety of dimension at most two. Taking a projective model and resolving the base gives the stated alternative. This completes the proof.

This is the mechanism of Pereira's proof of Theorem 7.13, applied directly to \(C\subset W\). Its use here does not discard the thickening in (5): that thickening is simply absent from the hypotheses of the surface-neighborhood and Hilbert-family arguments.

Applying the lemma to (4) proves the weak algebraization-or-pullback alternative.

## Distinct weak closure

Suppose the rational-pullback alternative has been excluded and write

\[
B=\overline W^{\mathrm{Zar}}.
\tag{6}
\]

Then \(B\) is an invariant prime algebraic surface. It may in principle equal \(A\): that is precisely the returning weak-branch possibility already identified in the normalization analysis.

If \(r>1\), equality is impossible. The strong and weak lifts in the rational normalization of \(A\) would give two distinct smooth multiple fibers of multiplicity \(r\), contradicting the rational genus-one multiple-fiber calculation in [the pencil note](kupka-genus-one-pencil.md). Hence

\[
\boxed{r>1\quad\Longrightarrow\quad A\ne B.}
\tag{7}
\]

In this case the two invariant algebraic surfaces meet along \(C\), and their distinguished strong and weak branches are smooth and transverse there. This is a statement about those branches; no claim is made that both global surfaces are everywhere normal or smooth.

For \(r=1\), the weak closure can still be the original surface with a second normalized lift of \(C\). This note does not exclude that case.

## Remaining scope

The finite-monodromy assumption has produced analytic weak convergence and a projective algebraization alternative, beyond the punctured-neighborhood affine structure alone. It has not globalized that affine structure across all vertical boundary components or over \(X\). The order-two and trivial elliptic-monodromy cases remain separate. The presence of two invariant algebraic surfaces in (7) does not by itself give sections of a positive power of \(N_{\mathcal F}\), an Euler sign, or a bound on the Hodge numbers.
