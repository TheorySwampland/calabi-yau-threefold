# Chern-null transport through a del Pezzo smoothing

Date: 2026-10-14. Status: new deduction, pending independent review. This note separates line-bundle transport from existence of a smoothing. It does not assume that a collection of individually contractible surfaces has a simultaneous projective contraction.

Scope correction: 2026-10-27. The theorem's normal Du Val hypothesis is unchanged. Its application to the active paired configuration is restricted to primes whose normality is established; the [corrected active-facet theorem](chern-null-active-facet.md#double-ruling) does not prove normality for every pair.

## Statement

Let $X$ be a smooth strict projective Calabi–Yau threefold and let

\[
f:X\longrightarrow Z
\]

be a projective crepant birational morphism, an isomorphism outside finitely many disjoint normal rational Gorenstein del Pezzo surfaces $E_i$, each mapped to a point. Assume the $E_i$ have only Du Val singularities. Let $D$ be a nonzero nef Cartier divisor with

\[
D|_{E_i}\equiv0\quad\text{for every }i.
\tag{1}
\]

Then $\mathcal O_X(D)$ descends to a line bundle $L$ on $Z$, without taking a positive power. If $Z$ admits a projective smoothing to smooth strict Calabi–Yau threefolds $Y_t$, then, after shrinking the base and taking an étale or analytic local base change if necessary, $L$ extends to a line bundle $\mathcal L$ on the family. On a very general smooth fiber,

\[
L_t\text{ is nef},\qquad
\nu(L_t)=\nu(D),\qquad
L_t^3=D^3,\qquad c_2(Y_t)L_t=c_2(X)D.
\tag{2}
\]

If every positive power of $\mathcal O_X(D)$ has no section, the same is true of $L_t$ on one common very general smooth fiber:

\[
H^0(Y_t,L_t^{\otimes m})=0\qquad(m>0).
\tag{3}
\]

Thus an actual del Pezzo contraction–smoothing carries a non-effective Chern-null nef divisor to another such divisor of the same numerical dimension. It does not turn this residual divisor into an effective one merely by removing its orthogonal surfaces.

The descent statement applies in particular to the normal Du Val paired del Pezzo surfaces in [chern-null-active-facet.md](chern-null-active-facet.md). It is not an automatic application to every paired prime. The smoothing hypothesis is substantial, especially for normal degree eight; see [the ruling obstruction](degree-eight-ruling-obstruction.md).

## Integral descent

Fix one exceptional surface $E$. Its minimal resolution $q:\widetilde E\to E$ is a smooth rational surface. The numerically trivial line bundle $q^*\mathcal O_E(D)$ is trivial: the Picard group of a smooth rational surface is a torsion-free intersection lattice, and numerical equivalence detects it. Since $q_*\mathcal O_{\widetilde E}=\mathcal O_E$, the projection formula then gives

\[
\mathcal O_E(D)\simeq\mathcal O_E.
\tag{4}
\]

Adjunction in the smooth threefold gives

\[
\mathcal O_E(E)\simeq\omega_E.
\]

Let $E_m$ denote the closed subscheme defined by $\mathcal O_X(-mE)$, so that $E_1=E$. The successive ideal quotients are

\[
\mathcal I_E^m/\mathcal I_E^{m+1}
\simeq\mathcal O_E(-mK_E).
\tag{5}
\]

For every $m\ge0$,

\[
H^1(E,\mathcal O_E(-mK_E))=0.
\tag{6}
\]

For example, pull back to the crepant minimal resolution. There $-(m+1)K_{\widetilde E}$ is nef and big, so Kawamata–Viehweg vanishing applied to $K_{\widetilde E}-(m+1)K_{\widetilde E}$ gives the vanishing. Rational singularities and projection formula transfer it back to $E$.

The exact sequence of units for $E_m\subset E_{m+1}$ has kernel the additive sheaf in (5). Equation (6) says that a line bundle trivial on $E_m$ is trivial on $E_{m+1}$. It also allows compatible trivializations: units on $E_m$ lift to $E_{m+1}$. Starting with (4) gives a trivialization of $\mathcal O_X(D)$ on the formal completion along $E$.

The $E$-adic completion is the same formal neighborhood as completion along the scheme-theoretic fiber over $p=f(E)$: the two ideals have the same radical and their powers are cofinal. The theorem on formal functions therefore identifies the completed stalk of $f_*\mathcal O_X(D)$ with that of $f_*\mathcal O_X=\mathcal O_Z$. The sheaf $f_*\mathcal O_X(D)$ is consequently locally free of rank one near $p$, and the evaluation map

\[
f^*f_*\mathcal O_X(D)\longrightarrow\mathcal O_X(D)
\tag{7}
\]

is an isomorphism there, because its formal completion is an isomorphism. Faithful flatness of completion detects this assertion. Away from the exceptional locus, (7) is already an isomorphism. Repeating at each disjoint $E_i$ proves the integral descent with

\[
L=f_*\mathcal O_X(D).
\]

This use of formal functions is the standard proper coherent-sheaf statement; see [Stacks Project, Theorem 69.22.5](https://stacks.math.columbia.edu/tag/08AU). The vanishing needed for the formal trivialization is proved above, rather than inferred from numerical triviality on a nonreduced fiber.

The descended $L$ is nef. For an irreducible curve on $Z$, use its strict transform on $X$; its degree against $L$ equals the degree of $D$ against that strict transform. Points replacing the exceptional surfaces introduce no additional curves on $Z$.

## Extension and very general nefness

The canonical target has rational singularities. Thus

\[
Rf_*\mathcal O_X=\mathcal O_Z,\qquad
H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0.
\tag{8}
\]

The obstruction to extending a line bundle lies in $H^2(\mathcal O_Z)$, while its infinitesimal variation lies in $H^1(\mathcal O_Z)$. The relative Picard space is therefore étale near $[L]$, and $L$ extends on an analytic or étale neighborhood of the central smoothing parameter. A representative line bundle exists after this local base change. This is the same Picard argument used for small transitions in [integral-small-transition.md](integral-small-transition.md); the general source is [Kleiman, *The Picard Scheme*, Theorem 5.11 and Proposition 5.19](https://arxiv.org/pdf/math/0504020).

An ample line bundle $A$ on $Z$ also extends, and its extension remains relatively ample after shrinking. Work over a connected irreducible smoothing curve or a small disk with smooth general fiber.

There are countably many relative Hilbert components parametrizing curves. On each connected component, degree against $\mathcal L$ is constant. If that degree is negative, properness prevents the component from dominating the smoothing base: a specialization to the central fiber would give an effective one-cycle with negative degree against the nef $L$. Thus all negative-degree curves on smooth fibers occur over a countable union of proper closed algebraic or analytic subsets. Outside that union, $L_t$ is nef.

This argument uses the projective smoothing and the central nef line bundle. It makes no assertion that nefness holds on every nearby fiber.

## Numerical invariant

Write $B=f^*A$, a nef and big line bundle on $X$. Flatness and extension of both line bundles give the mixed intersection identities

\[
L_t^jA_t^{3-j}=D^jB^{3-j}\qquad(0\le j\le3).
\tag{9}
\]

For a nef class $D$ and a big nef class $B$, these mixed products detect the numerical dimension of $D$. To see positivity in the critical degree, write $B\equiv\varepsilon H+F$ with $H$ ample, $\varepsilon>0$, and $F$ effective. Successively replacing a factor $B$ by $\varepsilon H+F$ gives

\[
D^jB^{3-j}\ge\varepsilon^{3-j}D^jH^{3-j}.
\]

Each discarded term is the intersection of nef classes with an effective divisor and is nonnegative. The reverse zero assertion follows from the definition of numerical dimension for nef classes. Since $A_t$ is ample and $L_t$ is nef on the chosen very general fiber, (9) proves preservation of numerical dimension and nontriviality.

Projection formula, rational singularities, and flatness give, for all integers $m$,

\[
\chi(Y_t,L_t^{\otimes m})
=\chi(Z,L^{\otimes m})
=\chi(X,\mathcal O_X(mD)).
\tag{10}
\]

Apply the smooth Calabi–Yau Riemann–Roch formula on the two ends:

\[
\chi(X,\mathcal O_X(mD))
=\frac{m^3D^3}{6}+\frac{m\,c_2(X)D}{12}.
\]

Equality of polynomial coefficients in (10) proves both the cubic and second-Chern identities in (2). There is no need to assign the singular target an ordinary tangent-bundle second Chern class.

## Persistence of non-effectivity

By descent and $f_*\mathcal O_X=\mathcal O_Z$,

\[
H^0(Z,L^{\otimes m})
=H^0(X,\mathcal O_X(mD)).
\tag{11}
\]

Suppose the right side vanishes for every $m>0$. Upper semicontinuity makes the nonvanishing locus for $H^0(Y_t,L_t^{\otimes m})$ a proper closed subset excluding the central parameter. Exclude these loci for every positive integer $m$, together with the preceding negative-curve loci. Their countable union still leaves very general smooth parameters, and (3) holds there.

In particular, no positive multiple of $L_t$ is effective or semiample. Even if some other line bundle makes the smoothing fibered, this specific divisor has retained the original effectivity obstruction. Conversely, a proposed argument making this transported divisor effective on every very general smoothing would contradict (11) and upper semicontinuity and therefore obstruct the asserted smoothing itself.

## Research consequence

The paired-surface contraction route has three separate steps: a simultaneous projective contraction, a global projective smoothing, and control of the resulting smooth model. This note resolves the line-bundle step once the first two exist. It does not preserve rational polyhedrality, absence of small contractions, extremality of $D$, or simple connectedness of the source. None of these follows from the intersection and Riemann–Roch identities alone.

For a single low-degree normal Du Val paired surface, the separate smoothing construction can therefore carry the Chern-null residual to a lower-Picard smooth model. For normal degree eight, a single paired surface is already excluded by the global ruling obstruction, despite its locally smoothable quotient-node germ. Paired primes outside the normal hypothesis have no transport or smoothing conclusion from this note. Consequently one cannot remove all active double-ruling primes one at a time and assume that the original finite-cone argument repeats on smooth Calabi–Yau threefolds.
