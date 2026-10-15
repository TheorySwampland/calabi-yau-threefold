# Negative-character extensions and the secondary local map

Date: 2026-10-16. Status: a new finite mixed second-order calculation. At the selected central \(b\)-germ, every actual homogeneous global second-order lift whose first tangent lies in the 60-dimensional space specified below is locally trivial through second order. Existence of those global lifts, unrestricted higher-order local triviality, and the tangent restriction at a general member of the polynomial family are not asserted.

## Result and the known first-order map

The [complete central localization calculation](flag-coupled-local-deformation.md) already proves that the entire homogeneous global tangent maps to zero in the full local \(T^1\) module of

\[
R_b^{\wedge}=\mathbf Q[[c,L,E,v,x]]/(cL,E(L+vx)),
\qquad L=A-x+\frac12y.
\tag{1}
\]

It includes all 343 characters which can enter that local module. Thus no additional first-order global class changes this germ at the central fiber. That accepted calculation was not repeated here.

Let \(V\) be the span of the three directions \(\kappa_A,\eta,\zeta_W\) in the [polynomial departure family](flag-coupled-union-formal-departure.md), where \(W=A+y/2\). Let \(N_-\) be the complete 57-dimensional negative-\(E\) tangent space from [the transverse-support calculation](flag-coupled-transverse-support.md). The new mixed secondary local map vanishes on

\[
V\times N_-.
\tag{2}
\]

Together with the accepted constant \(b\)-chart on the polynomial family and a simple character argument for \(N_-\times N_-\), this gives the following stronger formulation:

> Every actual flat homogeneous deformation through parameter order two whose first-order class lies in \(V\oplus N_-\) restricts to a constant deformation of (1) through that order, after a local coordinate change.

The statement is conditional on an actual global lift. It does not say that all vectors or pairs in this 60-dimensional space are globally unobstructed.

## Directions and notation

To avoid confusing tangent labels with the three coefficients \(r,s,t\) of the polynomial family, write the negative directions as \(R_j,S_j,T_j\), \(0\le j\le18\). Their nonzero additive tail corrections are

| Direction | Corrections |
| --- | --- |
| \(R_j\) | \(yB\mapsto Lz_j\), reduced to the central monic normal form |
| \(S_j\) | \(aE\mapsto uz_j,\ uE\mapsto cz_j\) |
| \(T_j\) | \(BE\mapsto Cz_j\) |

Their characters in the lattice \((u,E,z_0,z_{18},p)\) are respectively

\[
\deg z_j+(2,-1,0,0,-2),\qquad
\deg z_j+(1,-1,0,0,-1),\qquad
\deg z_j+(1,-1,0,0,-1).
\]

The three seed characters are

\[
\deg\kappa_A=(17,0,-16,-1,0),\quad
\deg\eta=(-18,0,17,1,0),\quad
\deg\zeta_W=(1,0,-1,-1,1).
\]

All these first-order representatives leave the heads \(bz_j\) unchanged and have zero corrections after setting every \(z_j=0\). Consequently their first-order restrictions to the \(b=1\) chart have a simultaneous literal trivialization. In particular, no unrecorded first-order local coordinate change contributes to the mixed coefficient considered below.

## Exhaustive support reduction to six pairs

Let \(P\) denote the accepted intrinsic conormal restriction followed by reduction in the entire local \(T^1\) module. Up to multiplication by a unit, its only equation inputs are

\[
(2-v)\bigl(h(cA)+\tfrac12h(cy)\bigr)a
+\bigl(h(yE)+(2-v)E h(vx)\bigr)b,
\tag{3}
\]

with the exact coefficient actions and module normal form given in the localization note. The letters \(a,b\) in (3) are the two conormal-dual module generators.

For each of the \(3\cdot57=171\) seed/negative pairs, add its two characters and inspect every quadratic correction slot in that character. For 165 pairs, every such slot has zero image under (3). This excludes their local mixed image without solving a global compatibility system. It does not claim that those 165 pairs lift globally.

Exactly six pairs survive this support test:

| Pair | Companion character | Full coefficient slots | Slots with nonzero raw local image |
| --- | --- | ---: | ---: |
| \(\kappa_A,R_2\) | \((3,-1,0,0,-2)\) | 211 | 6 |
| \(\kappa_A,S_2\) | \((2,-1,0,0,-1)\) | 283 | 9 |
| \(\kappa_A,T_2\) | \((2,-1,0,0,-1)\) | 283 | 9 |
| \(\zeta_W,R_{17}\) | \((2,-1,0,0,-1)\) | 283 | 9 |
| \(\zeta_W,S_{17}\) | \((1,-1,0,0,0)\) | 266 | 5 |
| \(\zeta_W,T_{17}\) | \((1,-1,0,0,0)\) | 266 | 5 |

Thus there are only three distinct companion systems, with 760 coefficient slots in total. No pair involving \(\eta\) survives the support reduction.

For each of these six pairs, direct reduction of the new mixed critical remainder gives zero before adding any companion. The zero companion is therefore a global flat mixed lift, and its local class is zero. The three full companion matrices were treated together with their respective right-hand sides; their ranks are 204, 271, and 256 in the table's character order. No new global tangent-support enumeration was performed.

Any two mixed companions for the same lower deformation differ by a central global ideal homomorphism. Its entire intrinsic local image is zero by the accepted first-order theorem. Therefore every companion has the same zero local class. This proves (2), including lifts with additional characters in their highest-order coefficients.

## Why the 60-dimensional formulation follows

The first-order local trivializations above make the forced second-order local coefficient quadratic in the first-order tangent. Its polarization separates three types of terms.

* On \(V\times V\), the accepted exact polynomial family supplies a locally constant simultaneous lift. Every other second-order companion has the same local class by central tangent-image vanishing.
* On \(V\times N_-\), the 171-pair support reduction and the six zero mixed remainders prove vanishing.
* On \(N_-\times N_-\), the correction character has \(E\)-coordinate \(-2\). The first three heads \(cA,cy,vx\) in (3) have \(E\)-degree zero and the last head \(yE\) has \(E\)-degree one. All homogeneous coordinates have nonnegative \(E\)-degree. Hence there is no quadratic coefficient slot on any of these four heads in an \(E\)-character \(-2\), so its local image is zero before imposing global compatibility.

These arguments also apply when different pairs share a character and their global obstruction terms cancel: every supported mixed source above is already zero, while the excluded characters have zero restriction on their entire cochain space. They establish the stated local conclusion for any actual global second-order lift with first-order class in \(V\oplus N_-\).

This is a second-order conclusion at the central fiber. It does not make the global-to-local morphism constant at all orders and does not exclude a transverse local deformation at a noncentral point of the polynomial family. The new merger and its \(rst\)-dependent endpoint motion make such higher-order or noncentral questions distinct from the calculation here.

## Certificate and retained output

The [new certificate](flag-coupled-union-negative-secondary-calculation.py) reuses the accepted negative representatives, central equations, and exact local restriction formula. It computes only the finite support test and six new mixed compatibility problems. The executed run completed in about three seconds and retained pair labels, all counts, the zero companions, and the 165 support exclusions in <code>temp/section-ring/coupled-union-negative-secondary.json</code>.

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-negative-secondary-calculation.py
~~~

Neither the old 343-character localization calculation nor any unchanged 6821-pair family certificate was rerun.
