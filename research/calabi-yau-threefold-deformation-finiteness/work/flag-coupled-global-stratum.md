# A global gamma merger and a new third-order continuation

Date: 2026-10-14. Status: an exact projective gamma family, a full calculation in three specified tangent characters at its nonzero fiber, and a third-order lift of one new global tangent. A projective smoothing has not been constructed. The subsequent [closed integration](flag-coupled-rational-integration.md) extends the 44-term direction algebraically and determines its remaining local components.

## Fiber

Use the coordinates
\[
(u,a,y,A,B,C,E,c)=(a_0,a_1,a_2,a_3,a_4,a_5,a_6,a_7),
\qquad (v,b,x,d)=(b_0,b_1,b_2,b_{22}),
\]
and retain \(p,q,T\) and the long path \(z_i=b_{i+3}\), \(0\le i\le18\). Start with the apex-\(u\) long scroll of [flag-resonant-scroll.md](flag-resonant-scroll.md). Apply the rolling change with parameter \(s=1\):
\[
Ty=va+vp,\quad yq=Td+vT,\quad
 yc=T(u-v)+bT,\quad uy=Ta+pT.
\tag{1}
\]
Replace the short path by
\[
AC=(b-v)B,\qquad AE=(b-v)C,\qquad BE=C^2.
\tag{2}
\]
Since \(uB=uC=0\), these equations also describe the apex
\[
\Delta=u-v+b.
\]
All other equations are inherited from the coupled scroll fiber. In particular, this definition specifies the whole projective quadratic ideal, including its exterior equations; it does not specify only the affine \(b\)-chart.

The new exact gamma family changes just two more equations:
\[
vx=pT-gbA,\qquad xd=aT+gAv.
\tag{3}
\]
Its homogeneous coordinate ring is free over \(\mathbf Z[g]\), with the same standard monomial basis as the original quadratic initial ideal. The [calculation](flag-coupled-global-stratum-calculation.py) uses a weight order in which every retained head exceeds its tail and directly reduces all \(6821\) shared-factor S-pairs over \(\mathbf Z[g]\) to zero. Disjoint heads satisfy Buchberger's product criterion. Thus (3) is an exact flat projective continuation, with constant Hilbert function in every characteristic.

This family makes an actual geometric merger. On the endpoint coordinates \((A,b,v,d,x)\), it replaces the old quadric together with an adjacent component by the cubic scroll
\[
bd+v^2=gbA+vx=xd-gAv=0
\qquad(g\ne0).
\tag{4}
\]
The detailed projective divisibility argument in [flag-coupled-endpoint-divisibility.md](flag-coupled-endpoint-divisibility.md) applies to this new scroll. It proves that every global quadratic tangent still restricts to zero at the equation \(yE\) on the endpoint scroll. In particular, this merger does not itself make the local beta-unit smoothing direction available globally.

## New tangent calculation

Set \(g=1\). The remaining independent character coordinates are
\[
(u,E,z_0,z_{18},p).
\]
The full degree-zero companion problem, with all quadratic corrections on all equations allowed, gives the following dimensions. The derivation column is the image of all ambient linear coordinate derivations of that character.

| Character | Quadratic unknown | \(\dim\operatorname{Hom}(I,R)\) | Derivation rank | \(\dim T^1\) |
|---|---:|---:|---:|---:|
| \(0\) | 776 | 75 | 71 | 4 |
| \(E-u\) | 231 | 13 | 10 | 3 |
| \(2u-E-p\) | 283 | 12 | 12 | 0 |

These are full calculations in the displayed characters, rather than a computation of the full character support. The second row contains the degree of a potential alpha-unit coefficient, and the third contains the degree of a potential beta-unit coefficient. More specifically, the full homogeneous solution spaces force the coefficient of \(bE\) in \(\phi(cA)\), and of \(bv\) in \(\phi(yE)\), to vanish. All companions are free in these single-coefficient tests. This gives a direct global obstruction to those particular unit jets; it does not classify every possible later local smoothing mechanism.

Three of the zero-character representatives have respectively five, two, and five terms. They change a rolling coefficient, move the short apex toward \(d\), and change the central factor \(u-v\) by a multiple of \(T\). The fourth is the new 44-term representative \(\phi\) displayed below. Its class survives the quotient by all ambient derivations.

A table entry \(g\mapsto h\) means that the right-hand side of the equation with original quadratic head \(g\) is augmented by \(t h\). Every omitted correction is zero.

| Head | Correction \(\phi(g)\) |
|---|---|
| \(bd\) | \(vb\) |
| \(vx\) | \(-pT+bx\) |
| \(cp\) | \(-b^2+vb\) |
| \(cd\) | \(vq\) |
| \(AT\) | \(-vp-av+up\) |
| \(Aq\) | \(-dT-vT+uT\) |
| \(Ap\) | \(xp-yp\) |
| \(Ac\) | \(-bT+vT+cx-uT\) |
| \(AE\) | \(Ex\) |
| \(AC\) | \(Cx\) |
| \(yc\) | \(vT\) |
| \(aq\) | \(-T^2+vd+v^2\) |
| \(ab\) | \(vp\) |
| \(ac\) | \(2T^2-ub\) |
| \(aA\) | \(ax-ay\) |
| \(uv\) | \(vb-v^2\) |
| \(uE\) | \(Eb-Ev\) |
| \(uC\) | \(Cb-Cv\) |
| \(uB\) | \(Bb-Bv\) |
| \(uA\) | \(-pT+Ab-Av-aT+ux\) |
| \(uy\) | \(yb-yv\) |

In particular,
\[
pc=ub+t(bv-b^2)+O(t^2),\qquad
uv=T^2+t(bv-v^2)+O(t^2).
\tag{5}
\]
The correction changes the central equations and several endpoint relations simultaneously. Consequently it is not restricted to preserving the old endpoint test surface. The prior endpoint-divisibility theorem alone cannot decide its later behavior.

## Third-order lift

The new direction admits a complete global quadratic lift through order three:
\[
f_g(t)=g-\operatorname{tail}_g
-t\phi(g)-t^2\psi_2(g)-t^3\psi_3(g)
\pmod {t^4}.
\tag{6}
\]
At each order every quadratic companion of the required zero character is allowed. The exact rational row reduction yields:

| Order | Obstruction entry before correction | Nonzero correction term | Result |
|---|---:|---:|---|
| 2 | 148 | 29 | All S-pairs reduce to zero modulo \(t^3\) |
| 3 | 131 | 28 | All S-pairs reduce to zero modulo \(t^4\) |

Only pairs whose original syzygy contains a changed generator need to be reconsidered. The calculation uses an order that first increases parameter order and then decreases the original monomial weight. It therefore terminates over the truncated parameter ring even when a new quadratic correction increases the old weight. Vanishing of all critical remainders proves freeness over \(\mathbf Q[t]/(t^4)\), with the original standard monomial basis.

The complete 29-term and 28-term companions are generated by the reproducible script and saved, together with all three tangent bases, to `temp/section-ring/coupled-global-stratum.json`. As a short check on signs and parameter order, equation (5) extends to
\[
pc=ub+t(bv-b^2)-t^2bv+t^3bv\pmod {t^4},
\]
while
\[
uv=T^2+t(bv-v^2)+t^2v^2-t^3v^2\pmod {t^4}.
\]
The computation fixes the free higher-order homogeneous solutions to zero in a chosen row-reduction normal form. Its success proves existence of this lift; it is not a calculation of the universal hull.

## Local comparison and remaining step

The exact gamma merger has the local codimension-three Gorenstein chart
\[
\frac{\mathbf k[p,c,v,x,Y,E]}
{(pv-cY^2,\ c(xY-p^2),\ c(cpY-vx),\ pE,\ YE)}
[\delta^{-1}],\qquad \delta=pc-v+1.
\tag{7}
\]
The flat five-slot family in [flag-coupled-pfaffian-escape.md](flag-coupled-pfaffian-escape.md) gives a separate precise local continuation. Opening only its \(\rho,\kappa,\sigma\) slots retains a transverse crossing. With \(\beta=0\), constant \(\rho\alpha\sigma\ne0\) gives a smooth integral affine fiber. Its accompanying Macaulay2 certificate verifies flatness and the Pfaffian identities. These local directions are not thereby available as global projective deformations.

At the stage recorded here, no all-order algebraic family or generic-fiber singularity analysis had been obtained for the new zero-character direction in (6). A finite-order lift has no generic fiber over a punctured parameter curve. The subsequent task was to integrate this actual global direction and examine whether it changes the projective divisibility mechanism. The [closed integration](flag-coupled-rational-integration.md) now supplies an exact flat family; its [generic local chart](flag-coupled-integrated-chart.md) has five components and remains singular. The finite-order calculation recorded here remains the starting point for that construction.

To reproduce the new calculations from this file's directory:

```sh
uv run python flag-coupled-global-stratum-calculation.py --gamma-only
uv run python flag-coupled-global-stratum-calculation.py
```

The first command checks the exact \(\mathbf Z[g]\) family. The second recomputes the three displayed tangent characters and the selected third-order lift. It does not repeat the earlier 99/395 character-triple searches or the old generic attachment-image calculations.
