# Coherent fan for the ordinary-triple prism

## Result and scope

The global fan gap in the [ordinary-triple candidate](toric-prism-ordinary-triple-candidate.md) is closed by an exact rational certificate. There are projective crepant toric morphisms

\[
V\longrightarrow W\longrightarrow T_\Delta
\]

with the same 119 boundary lattice rays. The partial fan preserves the prism \(F\) and its three square faces. Its only nonregular cones of dimension at most three are those three square cones. Its only nonsimplicial maximal cones are the prism cone and three explicitly listed square-pyramid cones. The refinement over \(F\) is the required unimodular staircase.

This is an exact computer-assisted fan proof, pending separate independent review. The complementary [transition proof](toric-prism-ordinary-triple-transition.md) supplies anticanonical smoothness, global curve rank, and projective smoothability. The previous lattice and Hodge computations were not repeated as checks; the boundary points were generated as inputs to the new fan computation.

## Retained certificate

The [Sage script](prism-ordinary-triple-fan.sage) constructs the facetwise lower subdivisions over \(\mathbf Q\), checks their global support inequalities, and writes the [complete certificate](prism-ordinary-triple-fan-certificate.json). The certificate contains every ray, every height, every maximal cone grouped by original facet, and exact rational separation constants. Run it with:

    sage research/calabi-yau-threefold-hodge-bounds/work/prism-ordinary-triple-fan.sage research/calabi-yau-threefold-hodge-bounds/work/prism-ordinary-triple-fan-certificate.json

Ray indices start at zero and use lexicographic order. Heights are fixed integers. A seeded random generator only chose a candidate height vector; all claimed properties were subsequently checked exactly. No probabilistic or floating-point inference is used.

## Height and projectivity

Write \(p_i=(a_i,b_i,c_i,h_i)\) for the rays and put

\[
Q_i=(2a_i-1)^2+(2b_i-1)^2+(2c_i-1)^2+4(h_i-1)^2,\qquad
w_i=10^9Q_i+e_i.
\]

The integers \(e_i\) lie between zero and one million and vanish on \(F\). Thus the six prism vertices have equal height \(3\cdot10^9\). The full weights are

\[
w_i'=10^6w_i+f_i,\qquad
f_i=\begin{cases}a_i(b_i+2c_i),&p_i\in F,\\0,&p_i\notin F.\end{cases}
\]

The script takes the lower hull of the lifted points on each original facet. For a maximal lower cell \(C\) in a facet \(G\), let \(m_G\) be its original integral facet normal, normalized by \(m_Gp=1\) on \(G\). The rays of \(C\) span \(N_{\mathbf Q}\), giving a unique rational linear form \(L_C\) with their prescribed weights. For a nonsimplicial cell consistency is checked on every ray. The script verifies

\[
L_Cp_i\leq w_i\quad(p_i\in G),
\]

with equality exactly at the rays of \(C\). Over all cells and all rays outside their original facet, the exact maximum of

\[
\frac{L_Cp_i-w_i}{1-m_Gp_i}
\]

is bounded by \(M=33000294385\). For the full weights the bound is \(M'=33000294385000000\). Take

\[
\delta=\frac1{33000294386},\qquad
\delta'=\frac1{33000294385000001}.
\]

Then \(m_G+\delta L_C\) has value at most \(1+\delta w_i\) on every ray, with equality precisely on \(C\); outside \(G\) the inequality is strict because \(\delta M<1\). The maximum of these linear forms is a strictly convex rational support function whose maximal domains are precisely the partial cones. The same argument with primes proves projectivity of the full fan. Thus the original proposal's unspecified small perturbations have explicit rational witnesses.

The lower subdivisions cover each original facet and agree on intersections because they use the same ray heights. Their cones form complete fans. Each full maximal cell is checked to lie in a partial maximal cell of the same original facet, proving refinement. Both toric varieties are projective, so the resulting morphism is projective. Every ray lies at height one on an original facet, proving crepancy over \(T_\Delta\). No rays are added in \(V\to W\), so that morphism is small.

## Exceptional cell

Use the original labels

\[
A_0=(0,0,0,1),\quad A_1=(0,1,0,1),\quad A_2=(0,0,1,1),
\]

\[
B_0=(1,0,0,1),\quad B_1=(1,1,0,1),\quad B_2=(1,0,1,1).
\]

Their certificate indices are \(71,80,74,105,114,108\), respectively. Put \(S_{ij}=\operatorname{conv}(A_i,A_j,B_i,B_j)\). Besides \(F\), the only nonsimplicial maximal cells are:

| Square base | Additional vertex | Original facet |
| --- | --- | --- |
| \(S_{02}\) | \((0,-1,0,0)\) | \(h-b=1\) |
| \(S_{01}\) | \((1,0,-1,0)\) | \(h-c=1\) |
| \(S_{12}\) | \((0,0,1,0)\) | \(b+c=1\) |

Each square cone therefore has exactly two maximal cones containing it: the prism cone and its square-pyramid cone. Its invariant curve has these two fixed endpoints. The extra nonsimplicial maximal cones introduce no further positive-dimensional singular strata.

The full subdivision of \(F\) is exactly

\[
A_0A_1A_2B_0,\qquad A_1A_2B_0B_1,\qquad A_2B_0B_1B_2.
\]

All three determinants have absolute value one. Each square pyramid is subdivided into two tetrahedra, and every other partial maximal cone is unchanged. The square diagonals are \(A_1B_0,A_2B_0,A_2B_1\). The two interior triangles are \(A_1A_2B_0\) and \(A_2B_0B_1\); there is no interior edge. Thus the fiber over the prism fixed point has two one-dimensional components and no surface component.

## Regularity and count

For each cone of dimension at most three, the script computes the Smith elementary divisors of its primitive ray matrix. A simplicial cone is regular exactly when its nonzero elementary divisors are all one. Nonsimplicial faces are separately enumerated, so the check does not overlook a cone with too many rays.

| Cone dimension | Partial fan | Full fan |
| --- | ---: | ---: |
| 1 | 119 | 119 |
| 2 | 705 | 708 |
| 3 | 1170 | 1178 |
| 4 | 584 | 589 |

The partial fan has no nonregular cone of dimension one or two and exactly the three square cones in dimension three. Every cone of the full fan of dimension at most three is regular. Among its maximal cones, 586 have determinant one and three have determinant two. The latter are isolated quotient fixed points outside the prism chart.

Consequently the partial ambient singular locus consists of the three indicated invariant curves and possibly isolated fixed points; the full ambient singularities are isolated quotient fixed points. Whether a specified anticanonical member avoids those fixed points and meets the three curves only at their common prism endpoint is a geometric statement to check using its coefficients. This certificate supplies the ambient hypotheses needed for that argument.
