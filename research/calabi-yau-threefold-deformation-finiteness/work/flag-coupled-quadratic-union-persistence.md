# The retained union persists through every global second-order deformation

Date: 2026-10-14. Status: complete targeted image calculation and vanishing of the quadratic source for the retained union. This is an unrestricted second-order result in the homogeneous global deformation problem; it is not an all-order preservation theorem.

## Result

Continuation, 2026-10-16: [the cubic source](flag-coupled-union-cubic-source.md) is now defined intrinsically modulo products with quadratic base equations. New [kappa](flag-coupled-kappa-cubic.md) and [chi–beta](flag-coupled-chi-beta-cubic.md) products still preserve the union, and [an exact free family](flag-coupled-union-formal-locus.md) includes forced quadratic heads and a cubic companion. These do not replace the present universal second-order theorem by a universal cubic or all-order result.

Let \(R\) be the integrated ring at \(t=1\), and let

\[
J=(B,C,E,z_0,\ldots,z_{18}),\qquad N=R/J.
\]

Every homogeneous global deformation of \(R\) over a local Artin base \(D\) with \(\mathfrak m_D^3=0\) admits a flat moving copy of the degree-23 union \(N\). Here the statement is conditional on existence of the given flat ambient deformation; it does not assert that arbitrary tangent vectors themselves lift to second order. The union lift is unique as a quotient of that fixed deformation, by the already established vanishing \(\operatorname{Hom}_R(J,N)=0\).

The [single-syzygy formula](flag-coupled-union-functional.md) reduces a first union departure to three coefficients of the order-two remainder of

\[
\operatorname{NF}\bigl(z_1f_{18}-z_{18}f_1\bigr),
\qquad F_{xz_i}=xz_i-f_i.
\tag{1}
\]

The new calculation determines exactly which global tangent directions can change either detecting tail \(f_1,f_{18}\), modulo ambient derivatives. None has a tangent partner of the character needed to contribute to any of the three union targets. Hence every quadratic source coefficient in (1) vanishes.

## Detecting-head image

Project the full global Hom space to its values on the two monomial generators

\[
F_{xz_1},\qquad F_{xz_{18}},
\]

and quotient by the projected ambient derivations. This image has dimension seven in exactly six characters. In the table, the Hom and derivation columns concern the full character system; the last column concerns only the two-head image.

| Character in \((u,E,z_0,z_{18},p)\) | Coefficient count | Hom dimension | Derivation rank | Detecting-image dimension |
| --- | ---: | ---: | ---: | ---: |
| \((17,1,-16,-1,-1)\) | 18 | 1 | 0 | 1 |
| \((16,1,-16,-1,0)\) | 112 | 3 | 1 | 1 |
| \((15,1,-16,-1,1)\) | 119 | 3 | 1 | 1 |
| \((0,1,0,-1,0)\) | 96 | 2 | 1 | 1 |
| \((-1,1,0,-1,1)\) | 100 | 2 | 1 | 1 |
| \((17,0,-16,-1,0)\) | 212 | 8 | 6 | 2 |

The first three rows are represented by

\[
F_{xz_1}\longmapsto Lz_0,\qquad L=E,C,B,
\tag{2}
\]

respectively, with all other tails unchanged. The next two rows have representatives

\[
\begin{array}{c|cc}
& (0,1,0,-1,0)&(-1,1,0,-1,1)\\ \hline
F_{xz_{18}}&C(v-b)&B(v-b)\\
F_{bz_{18}}&Ev&Cv\\
F_{vz_{18}}&E(v-d)&C(v-d).
\end{array}
\tag{3}
\]

The two vectors in the last row can be represented by

\[
F_{xz_1}\longmapsto yz_0
\tag{4}
\]

alone, and by the collection

\[
\begin{aligned}
F_{xz_1}&\longmapsto Az_0,\\
F_{z_0z_2}&\longmapsto-uz_0,\\
F_{z_1z_j}&\longmapsto uz_{j-1},\qquad 3\leq j\leq18.
\end{aligned}
\tag{5}
\]

All seven representatives preserve \(J\). Every other global tangent vector can be chosen to leave both detecting tails zero after subtracting a combination of these representatives and ambient derivatives.

There are 307 characters with any coefficient slot on either detecting head, totaling 23579 coefficients in their full compatibility systems. Forty-one character results were retained from earlier accepted calculations: 40 have zero Hom, and the remaining one is the known \(L=E\) vector in (2). The remaining 266 systems, with 23169 coefficients in total and at most 776 per system, were computed in one process. No character incapable of affecting the two detecting heads was enumerated.

## Complement and quadratic source

The three union-obstruction characters are

\[
w_A=(2,0,0,-1,-1),\qquad
w_B=(0,0,0,-1,1),\qquad
w_C=(1,0,0,-1,0).
\tag{6}
\]

A quadratic contribution to (1) contains at least one first-order detecting tail. Therefore it must have one factor from a character in the image table and a second tangent factor whose character is its complement in (6).

For the five image characters of \(E\)-degree one, the required complements have \(E\)-degree \(-1\), \(z_{18}\)-degree zero, and \(z_0\)-degree either zero or sixteen. The accepted complete negative-\(E\) support has only two characters with \(z_{18}\)-degree zero, namely the endpoint characters of \(r_0\) and \(s_0,t_0\); both have \(z_0\)-degree one. Hence no required complement occurs.

For the remaining image character \(\kappa=(17,0,-16,-1,0)\), the three complementary tangent systems are:

| Complement | Coefficient count | Hom dimension | Derivation rank | Tangent dimension |
| --- | ---: | ---: | ---: | ---: |
| \(w_A-\kappa=(-15,0,16,0,-1)\) | 14 | 0 | 0 | 0 |
| \(w_B-\kappa=(-17,0,16,0,1)\) | 26 | 0 | 0 | 0 |
| \(w_C-\kappa=(-16,0,16,0,0)\) | 106 | 2 | 2 | 0 |

These three new targeted calculations eliminate every remaining quadratic possibility. No actual mixed-pair solve is needed: after ambient normalization, no product of tangent parameters has both a nonzero detecting tail and the requisite target character.

The preceding argument applies to arbitrary tangent combinations, including bases without a specified torus action. The quadratic source is an equivariant bilinear expression on the character decomposition of the tangent space; its components vanish for every character pair. One may therefore specialize the resulting zero expression to any Artin base.

## Compatible normalization and extension

The quotient by all ambient derivatives in the image calculation is compatible with first straightening the moving union. Indeed, the standard quadratic monomials split

\[
R_2=N_2\oplus J_2.
\]

Split ambient linear derivations into those preserving \(J\), and translations sending discarded coordinates to core coordinates while fixing the core. On the detecting generators \(xz_1,xz_{18}\), the first kind has values in \(J_2^2\), and the second has values in \(N_2^2\). The central core relations remain in the core, so these are disjoint summands. After straightening \(J\), both the given detecting values and the selected representatives (2)–(5) lie in \(J_2^2\). Consequently the translating part of any derivative used to normalize their difference has zero detecting value. The preserving part alone performs the required normalization without moving \(J\).

In this normalization every quadratic source in (1) vanishes by the complement calculation. The single-syzygy functionals therefore kill all three possible order-two union-obstruction classes. The residual projected correction is a linear translation, which moves the union to second order; the retained standard monomials give a flat quotient with the Hilbert function of \(N\).

Thus an unrestricted first departure of this union, if one exists, starts at parameter order at least three. At later order, the detecting tails themselves can contain forced inhomogeneous corrections rather than tangent vectors. Their characters need not belong to the seven-dimensional image above. The present result neither excludes such corrections nor proves full global nonsmoothability.

## Certificate provenance

The [certificate](flag-coupled-quadratic-union-persistence-calculation.py) retains the 41 accepted character results, computes only the remaining detecting-head systems, and solves the three zero-\(E\) complements. It imports the actual integrated ring through the [beta–endpoint certificate](flag-coupled-beta-endpoint-family-calculation.py), without executing that file's family or support calculation. The complete negative-\(E\) support is retained as its explicit 38-character set.

The 266 new systems completed in about 18 seconds in one process, and the three complementary systems were then executed successfully. Their constituent records are `temp/transverse-local/detecting-head-image.json` and `detecting-head-complement.json`. After making rational coercion explicit in the projected-image elimination, the promoted certificate was executed successfully with exact fractions throughout; it retained all 41 accepted results and reproduced the same seven-dimensional image. Its combined result is `temp/section-ring/coupled-quadratic-union-persistence.json`. A full global tangent enumeration and a third-order expansion were not attempted.

## Third-order boundary

The later [explicit cubic departure](flag-coupled-union-cubic-departure.md) shows that this order bound is sharp: a flat homogeneous deformation over \(\mathbf Q[r,s,t]/(r^2,s^2,t^2)\) has union obstruction \((0,rst,0)\ne0\). Thus unrestricted second-order persistence holds, and unrestricted third-order persistence fails. The new example is over a nonreduced Artin base; it does not construct a formal arc or a smoothing.
