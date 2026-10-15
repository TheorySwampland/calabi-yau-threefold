# A Kähler restriction on the circle obstruction

## Result and scope

The circle obstruction in [the unwrapping note](primitive-unwrapping-circle-obstruction.md) uses a nonzero real Euler class. There is a Kähler obstruction to realizing that configuration when the reduced complex surface is compact.

**Proposition.** Let \((M^6,g,J,\omega)\) be a connected complete Kähler manifold with a free holomorphic isometric circle action. Normalize its generating vector field \(K\) to have period \(2\pi\). Assume:

* The action is Hamiltonian, with \(d\mu=-\iota_K\omega\).
* There is a constant \(c>0\) such that \(|K|_g\geq c\) everywhere.
* One reduced space \(Y=\mu^{-1}(0)/S^1\) is compact and nonempty, after translating the moment map.

Then every real number is a regular value, all reduced spaces identify with one compact complex surface, and

\[
 e=c_1\bigl(\mu^{-1}(0)\longrightarrow Y\bigr)=0
 \quad\text{in }H^2(Y,\mathbb R).
 \tag{1}
\]

The circle fiber injects into \(\pi_1(M)\). Moreover, \(H^1(M,\mathbb R)\neq0\). Thus the hypotheses cannot hold when \(H^1(M,\mathbb R)=0\).

Ricci-flatness, an upper bound for \(|K|\), and curvature bounds are not used. This proposition concerns an exact action on the complete manifold. It supplies no promotion of a local nilpotent structure, or an action for a nearby metric, to such an action.

The argument below is an author derivation. Its Kähler-reduction input is also described by Burns–Guillemin, [*Potential functions and actions of tori on Kähler manifolds*](https://arxiv.org/pdf/math/0302350), §4 and §§7–8, especially (8.13). The proof includes the required global completeness and cohomology steps rather than assuming a proper moment map or a global complexified action.

## Complete flow and fixed complex reduction

With the convention \(\omega(U,W)=g(JU,W)\),

\[
 \nabla\mu=-JK,
 \qquad
 V=\frac{\nabla\mu}{|\nabla\mu|^2}
   =-\frac{JK}{|K|^2},
 \qquad
 |V|\leq c^{-1},
 \qquad
 V\mu=1.
 \tag{2}
\]

A bounded smooth vector field on a complete Riemannian manifold is complete: over a bounded time interval every integral curve has bounded length, remains in a compact metric ball, and extends by the ordinary differential equation theorem. Let \(\Phi_t\) be the global flow of \(V\). Then

\[
 \mu(\Phi_t p)=\mu(p)+t.
 \tag{3}
\]

The action preserves \(g,J,\mu\), so \([K,V]=0\). Setting \(P=\mu^{-1}(0)\), the map

\[
 P\times\mathbb R\longrightarrow M,
 \qquad (p,t)\longmapsto\Phi_t(p)
 \tag{4}
\]

is an equivariant diffeomorphism. In particular all level sets are principal circle bundles isomorphic to \(P\to Y\). Since \(P\) is compact, this argument also proves that \(\mu\) is proper.

The identifications in (4) preserve the complex structure on the quotient. Here is a direct justification that does not require the flow of \(JK\) itself to be complete. The real distribution

\[
 \mathcal D=\operatorname{span}_{\mathbb R}\{K,JK\}
 \tag{5}
\]

is a regular holomorphic foliation. Both \(K\) and \(JK\) are real holomorphic vector fields, and they commute. For a smooth function \(f\) and a real holomorphic vector field \(A\),

\[
 (\mathcal L_{fA}J)(W)
 =-df(JW)A+df(W)JA.
 \tag{6}
\]

For \(A=JK\), the right-hand side lies in \(\mathcal D\). Thus the flow of \(V\), which is a scalar multiple of \(JK\), preserves the transverse complex structure. The simple leaf space identified by (4) with \(Y\) inherits one complex structure \(I\). Equivalently, local holomorphic coordinates transverse to the complexified circle leaves descend to the same coordinates on every reduction.

The Kähler reduction at each \(t\) is therefore a Kähler form \(\omega_t\) on this fixed compact complex surface \((Y,I)\). Positivity follows from restricting \(g\) and \(\omega\) to the \(J\)-invariant horizontal space \(\mathcal D^\perp\); closedness follows from \(d\omega=0\). Integrability follows from the transverse holomorphic coordinates just described.

## Variation of the reduced class

Use (4) to pull all tensors back to \(P\times\mathbb R\). On each level let

\[
 \theta_t=\frac{g(K,\cdot)}{|K|^2}\bigg|_{TP},
 \qquad \theta_t(K)=1.
 \tag{7}
\]

This is an invariant connection on the fixed principal circle bundle. Since \(\omega(V,W)=\theta_t(W)\) for \(W\in TP\), the pulled-back Kähler form has the exact decomposition

\[
 \omega=\pi^*\omega_t+dt\wedge\theta_t.
 \tag{8}
\]

Taking the exterior derivative gives

\[
 \pi^*(\partial_t\omega_t)=d_P\theta_t.
 \tag{9}
\]

The curvature \(d_P\theta_t\) represents \(2\pi e\) on \(Y\). Hence

\[
 [\omega_t]=a+2\pi t e,
 \qquad a=[\omega_0],
 \qquad t\in\mathbb R.
 \tag{10}
\]

This is the circle case of Duistermaat–Heckman variation. Formula (9) derives the sign and normalization used here directly. In particular \(e\) has real type \((1,1)\), because (10) is the difference of two Kähler classes on the same complex surface.

## Positivity forces the Euler class to vanish

Write intersection products on \(Y\) without an integral sign. Positivity of the two Kähler forms \(\omega_t\) and \(\omega_0\) gives

\[
 0<[\omega_t]a=a^2+2\pi t(ea)
 \qquad\text{for every }t\in\mathbb R.
 \tag{11}
\]

Therefore \(ea=0\). Positivity of the volume gives

\[
 0<[\omega_t]^2=a^2+(2\pi t)^2e^2
 \qquad\text{for every }t\in\mathbb R,
 \tag{12}
\]

so \(e^2\geq0\). The Hodge index theorem on the compact Kähler surface says that the intersection form is negative definite on the real \((1,1)\) classes orthogonal to \(a\). Thus \(ea=0\) and \(e^2\geq0\) imply \(e=0\).

One can see the last implication directly. The \(\omega_0\)-harmonic representative of a real \((1,1)\) class orthogonal to \(a\) is primitive, hence anti-self-dual. Its square integrates to minus its squared \(L^2\) norm. Nonnegative square therefore forces that representative to vanish.

## Consequence for persistent circle rank

The homotopy sequence of \(S^1\to P\to Y\) includes

\[
 \pi_2(Y)\xrightarrow{\langle e,\cdot\rangle}
 \pi_1(S^1)=\mathbb Z\longrightarrow\pi_1(P).
 \tag{13}
\]

Since the integral Euler class has zero real image, it is torsion and its evaluation on every sphere is zero. Thus the circle group injects into \(\pi_1(P)=\pi_1(M)\). A loop that traverses a fiber once cannot become null-homotopic after passing to any larger domain in \(M\).

The real Gysin sequence also gives a surjection

\[
 H^1(P,\mathbb R)\longrightarrow H^0(Y,\mathbb R),
 \tag{14}
\]

because its next map is multiplication by \(e=0\). This proves \(H^1(M,\mathbb R)\neq0\).

Consequently, in a collapse setting that actually supplies the global action in the proposition, its circle rank persists when the ambient domains grow. Combined with the other geometric hypotheses of [the rank-persistence criterion](primitive-unwrapping-rank-persistence.md), this removes that criterion's topological circle-rank obstruction. It does not by itself prove the local volume hypothesis or deal with other collapsed directions.

If \(H^1(M,\mathbb R)=0\), a holomorphic isometric circle action is automatically Hamiltonian: \(\iota_K\omega\) is closed and hence exact. Therefore a complete Kähler manifold with \(H^1(M,\mathbb R)=0\) cannot have a free such action with \(|K|\) bounded below and a compact reduction. This is stronger than merely excluding a chosen nonzero Euler class.

## Consequence for the transported four-period obstruction

The proposition also excludes this exact global symmetry from any complete local-diffeomorphism limit satisfying

\[
 [\omega^2]=0\quad\text{in }H^4(M,\mathbb R).
 \tag{15}
\]

This is stronger for the current extraction problem than requiring \(H^1(M,\mathbb R)=0\): [the unwrapped period-transport argument](primitive-unwrapped-period-transport.md) supplies (15) whenever its scale condition \(s_i^4/H_i^3\to0\) holds, without transporting the fundamental group or compact-support cohomology.

Indeed, since \(e=0\) over \(\mathbb R\), choose a closed connection one-form \(\vartheta\) on the compact level \(P\), normalized by \(\int_{S^1}\vartheta=2\pi\). To construct it, subtract from any connection the pullback of a one-form whose derivative is its exact curvature. If \(\omega^2=d\gamma\) on \(M\), then Stokes' theorem on \(P\) gives

\[
 0=\int_P\vartheta\wedge d(\gamma|_P)
   =\int_P\vartheta\wedge\pi^*\omega_0^2
   =2\pi\int_Y\omega_0^2>0,
 \tag{16}
\]

which is impossible. Thus the transported vanishing of four-periods, together with an exact global free circle action of uniformly positive length, forces every moment reduction to be noncompact. No compact holomorphic divisor or persistence of holomorphic subvarieties is used here.

## Exact Kähler form and a noncompact reduction

There is a weaker consequence without compactness of \(Y\). Retain the complete global Hamiltonian free action and \(|K|\geq c\), but now allow \(Y\) to be noncompact. The flow construction and class variation (2)–(10) still hold. Suppose in addition that

\[
 [\omega]=0\quad\text{in }H^2(M,\mathbb R).
 \tag{17}
\]

Restriction to \(P\) gives \(\pi^*[\omega_0]=0\). The Gysin sequence for the circle bundle identifies the kernel of \(\pi^*:H^2(Y,\mathbb R)\to H^2(P,\mathbb R)\) with the span of \(e\). Hence \([\omega_0]=b e\) for some real \(b\), with \([\omega_0]=0\) if \(e=0\).

If \(Y\) contained a compact complex curve \(C\), positivity in its fixed complex structure would give

\[
 0<\int_C\omega_t
   =(b+2\pi t)\langle e,[C]\rangle
 \qquad\text{for every }t\in\mathbb R,
 \tag{18}
\]

an impossibility. Thus every reduction has no compact complex curves. The same argument applies to an irreducible singular curve by integrating over its normalization.

Condition (17) is supplied by the shrinking-scale part of [period transport](primitive-unwrapped-period-transport.md), when \(s_i\to0\). This excludes reductions that are ALE resolutions carrying exceptional holomorphic curves. It leaves affine smoothing complex structures open; the Stenzel example discussed in [the noncompact-reduction note](primitive-circle-noncompact-reduction.md) has precisely that feature.

## Boundary of the conclusion

The [Tian–Yau example](primitive-unwrapping-tian-yau-obstruction.md) has compact K3 reductions in its asymptotic circle model and nonzero real Euler class. That model occupies only an end; it does not give the exact global action and complete moment flow assumed here. Its moment parameter ranges over a half-line. There is therefore no conflict with (10)–(12).

Compactness of the reduction is used essentially in the intersection argument. A noncompact hyperkähler ALE surface in a complex structure without compact holomorphic curves can admit much less restrictive variation of its Kähler class. The preceding proof supplies no contradiction there. A claimed extension must replace the compact Hodge-index step by a justified argument at infinity.

Finally, global curvature bounds on the original Ricci-flat metrics do not themselves supply the exact action assumed in the proposition. The local nilpotent actions supplied by collapse theory generally preserve nearby invariant metrics. Extending exact local Killing fields by analyticity is a different operation and cannot be applied to those approximate fields without an additional theorem.

A complementary quantitative statement for compact manifolds is proved in [the Kähler symmetry-gap note](primitive-compact-kahler-symmetry-gap.md): if a nearby metric carries a global circle action, its metric and connection errors cannot satisfy \(\sqrt a+D b\to0\). That result also records the precise pure-structure hypothesis under which a global action is available.

This result closes the compact-reduction version of the circle Euler-class obstruction under an exact global symmetry hypothesis. It does not yet construct a complete unwrapped limit from the compact primitive sequence, nor establish the very ample \(c_2\cdot H=12\), \(H^3\to\infty\) finiteness conclusion.
