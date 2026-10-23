# Numerical obstruction at a residual ruled divisor

Date: 2026-10-23. Status: new deduction concerning the established residual branch. The first part gives actual cohomological identities on a Calabi–Yau threefold. The second part is an abstract lattice construction showing that an explicitly listed collection of numerical constraints permits unbounded volume. It is not a family of Calabi–Yau threefolds and does not assert geometric realization of its cone.

## Actual divisor calculation

Let $X$ be a smooth strict projective Calabi–Yau threefold in the high-volume nonfibred minimum-selector branch. Retain the polarization through the permitted smooth flops and deformations, and write

$$
H^3=V\ge730,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},\qquad c\le2V+24.
$$

Suppose an exposed primitive type-III contraction over the full-ring model has exceptional divisor $E$, with rational image $p:E\to C\simeq\mathbf P^1$, and

$$
d=E^3\in\{7,8\},\qquad H|_E=p^*\mathcal O_C(a).
\tag{1}
$$

This includes a normal rational divisor of degree seven or eight and the rational nonnormal degree-seven divisor. In all three cases the exceptional conic bundle is Gorenstein with connected arithmetic-genus-zero fibres, and $\chi(\mathcal O_E)=1$. Adjunction, relative duality and Riemann–Roch give

$$
H^2E=0,\qquad HE^2=-2a,\qquad c_2(X)E=12-2d,
\tag{2}
$$

$$
p_*\omega_E=0,\qquad R^1p_*\omega_E=\omega_C=\mathcal O_C(-2),
\qquad p_*\mathcal O_E=\mathcal O_C,\qquad R^1p_*\mathcal O_E=0.
\tag{3}
$$

The [minimum-selector restriction theorem](minimum-selector-positive-prime-degree.md) gives

$$
h^0(X,H-E)\le1,\qquad a\ge r-2.
\tag{4}
$$

Put $\epsilon=h^0(X,H-E)\in\{0,1\}$. The restriction sequence for $H$ and nef-big vanishing give the exact identities

$$
\boxed{
\begin{aligned}
h^0(X,H-E)&=\epsilon,\\
h^1(X,H-E)&=a+1-r+\epsilon,\\
h^2(X,H-E)&=h^3(X,H-E)=0,\\
\chi(X,H-E)&=r-a-1.
\end{aligned}}
\tag{5}
$$

In the saturated case $a=r-2$, nonnegativity of the second line forces $\epsilon=1$ and $h^1(X,H-E)=0$. Thus saturation produces exactly one section of $H-E$. It does not produce a nonzero moving linear system.

For addition, use

$$
0\longrightarrow\mathcal O_X(H)\longrightarrow\mathcal O_X(H+E)
\longrightarrow\omega_E\otimes p^*\mathcal O_C(a)\longrightarrow0.
$$

Since $a\ge r-2\ge120$, (3) and vanishing on $X$ yield

$$
\boxed{
h^0(X,H+E)=r,\qquad h^1(X,H+E)=a-1,\qquad
h^2(X,H+E)=h^3(X,H+E)=0.
}
\tag{6}
$$

More generally,

$$
\boxed{h^0(X,H+kE)=r\quad(k\ge0).}
\tag{7}
$$

Indeed, $\mathcal O_E(H+kE)$ has negative degree on every component of a general conic fibre for $k\ge1$, hence has no nonzero global section; induction in the divisor restriction sequence proves (7). The full linear system has fixed divisor at least $kE$. Consequently adding $E$ supplies no extra section with which to construct another minimum-volume selector. The large first cohomology in (6) accounts exactly for the Riemann–Roch discrepancy.

There is also a uniform sign calculation for subtraction. From (2) and (4),

$$
(H-E)^3=V-6a-d\le12-d-\frac c2.
\tag{8}
$$

The full-ring model has a singular curve because $E$ is exceptional over it. Its [orbifold charge and centre-degree inequalities](minimum-selector-exceptional-curve-rank.md) give

$$
c\ge\frac32(r-2),\qquad
c\ge\frac{2V-24}{7}.
\tag{9}
$$

This uses the degree of a singular curve on the full-ring model, not an identification of that curve with the possibly covering primitive centre $C$. Combining (8)–(9) gives

$$
\boxed{(H-E)^3\le\frac{96-7d-V}{7}<0.}
\tag{10}
$$

A negative ordinary cube does not imply that an arbitrary nonnef divisor is not big. The useful obstruction here is (4): $H-E$ has at most one section, so this subtraction supplies no movable system. Equation (10) additionally prevents treating its ordinary self-intersection as a smaller positive nef volume.

## An unbounded numerical package

For every integer $k\ge244$, let $\Lambda=\mathbf ZH\oplus\mathbf ZE$ and prescribe the integral symmetric cubic and linear functional $\gamma$ by

$$
H^3=3k,\qquad H^2E=0,\qquad HE^2=-2(k-2),\qquad E^3=8,
\tag{11}
$$

$$
\gamma(H)=6k,\qquad\gamma(E)=-4.
\tag{12}
$$

Thus the marked values are

$$
V=3k,\qquad c=6k=2V,\qquad r=k,\qquad a=k-2=r-2,
\qquad j=3r-V=0.
\tag{13}
$$

The $E$-restriction data are those of $\mathbf F_0$: formally take $H|_E=af$, $E|_E=K_{\mathbf F_0}$, so (11) has precisely the ruled adjunction intersections in (2). Mark one rational singular curve of degree $a$, one exceptional prime, and generic transverse type $A_1$, with trivial monodromy. The corresponding residual orbifold Chern value is positive:

$$
\widehat c= c-\frac32a=\frac{9k+6}{2}>0.
\tag{14}
$$

This satisfies the centre lower degree, the generic ADE-rank and exceptional-prime bounds, the zero genus and ramification bounds, and the Chern ceiling. The free numerical row $j=0$, with base loss zero, is also compatible with the [canonical-image defect inequalities](primary-canonical-image-scroll-exclusion.md). No free system is being constructed.

Riemann–Roch integrality holds for every lattice class. For $D=mH+nE$ define the numerical Euler polynomial by $\chi_{\mathrm{num}}(D)=D^3/6+\gamma(D)/12$. Then

$$
\boxed{
\chi_{\mathrm{num}}(mH+nE)
=\frac k2(m^3+m)-(k-2)mn^2+\frac{4n^3-n}{3}\in\mathbf Z.
}
\tag{15}
$$

Both divisibilities are elementary: $m^3+m$ is even, and $n^3-n$ is divisible by three. In particular $\chi_{\mathrm{num}}(H)=r$ and $\chi_{\mathrm{num}}(E)=\chi_{\mathrm{num}}(H-E)=1$. The marked exceptional Chern value $-4$ obeys the negative-prime floor. Moreover every integral lattice class $D$ with $H^2D>0$ has

$$
H^2D=mV\ge V\ge r-3.
\tag{16}
$$

Thus the positive-prime degree floor places no additional restriction on this package, regardless of which positive-degree integral classes might eventually be represented by primes.

## A cone with a growing integral cubic minimum

The numerical package can also model the immediate lattice consequences of a positive integral minimum. Set

$$
\mathcal C=\{xH-yE:x\ge2y\ge0\}.
\tag{17}
$$

This is a specified rational cone, with no assertion that it is the nef or movable cone of a variety. For a nonzero $D=xH-yE\in\mathcal C$, one has $x>0$, $0\le y\le x/2$, and

$$
\begin{aligned}
D^3&=3kx^3-6(k-2)xy^2-8y^3\\
&\ge\left(\frac V2+2\right)x^3>0,\\
\gamma(D)&=6kx+4y>0.
\end{aligned}
\tag{18}
$$

For an integral point with $x=1$, necessarily $y=0$, so the point is $H$. Every other nonzero integral point has $x\ge2$ and hence

$$
D^3\ge4V+16>V.
\tag{19}
$$

Therefore $H$ is the unique integral cubic minimizer on $\mathcal C$, of minimum $V=3k\to\infty$. It is primitive and cannot be written as a sum of two nonzero integral points of $\mathcal C$. The cone contains no nonzero zero-cubic class, even over $\mathbf R$.

The Hodge-index signature requirement also holds throughout this cone. In the basis $(H,E)$, the bilinear form obtained by intersecting with $D$ is

$$
B_D=
\begin{pmatrix}
3kx&2(k-2)y\\
2(k-2)y&-2(k-2)x-8y
\end{pmatrix}.
\tag{20}
$$

Its upper-left entry is positive and its determinant is strictly negative. Thus its signature is $(1,1)$. At the marked boundary $H$, the exceptional subspace has the required negative form $HE^2=-2a<0$.

## Scope of the obstruction

Equations (11)–(20) prove that ruled adjunction, integral Riemann–Roch, the stated Chern and centre-degree budgets, positive-prime degree, the Hodge-index signature, and an integral cubic-minimum condition on a specified cone do not themselves force a bound for $V$.

The construction supplies no threefold, no section ring, no effective divisor theory and no actual nef or movable cone. It does not establish the nonfibred hypothesis, deformation theory, an ample-model morphism, or realizability of the marked singular curve. In particular, a positive cubic minimum on $\mathcal C$ is not being substituted for the actual birational minimum of a Calabi–Yau threefold. Global geometric restrictions linking the actual cone to effective divisors may exclude this package.

The actual identities (5)–(10) explain why the immediate $H\pm E$ calculation does not supply such an exclusion. The saturated restriction gives one fixed section; addition preserves the original section count; subtraction has no movable system. A volume bound for the residual degree-seven/eight endpoint therefore requires an additional global geometric mechanism beyond these particular inequalities. No counterexample to the Hodge-bound problem is claimed.

The [even-scroll cover reduction](even-scroll-cover-reduction.md) supplies one additional geometric hypothesis with real force: an actual Picard-group square root of a normal degree-eight prime yields a smooth strict Calabi–Yau cover with carried Chern pairing at most thirty-six, forces the original null prime to be unique, and gives a small ample model on the cover. The [restriction-index calculation](residual-ruled-restriction-index.md) does not supply that global square root. This conditional cover reduces the remaining class but does not yet bound its volume or Hodge sum.
