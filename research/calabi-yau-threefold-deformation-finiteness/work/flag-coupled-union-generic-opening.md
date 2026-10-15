# Sparse dual tests at the actual generic fiber

Date: 2026-10-16. Status: two bounded exact row-span tests, both inconclusive for the global opening map.

## Result and scope

Two bounded dual neighborhoods do not decide whether global homogeneous first-order deformations can open the singularity on the actual generic fiber of the [four-parameter family](flag-coupled-union-r0-family.md). Neither constant opening functional was certified to vanish. This is an inconclusive row-span test: a nonzero remainder from selected compatibility rows does not establish a nonzero global tangent image.

All four parameters are specialized to \((1,1,1,1)\), using their independent torus characters. At the point

\[
z_0=z_1=1,\qquad B=\frac12,
\]

with all other homogeneous coordinates zero, the accepted \(B\)-unit chart has local complete-intersection equations

\[
q=yD-xW,\qquad g=yC,
\]

where \(D=B-\tfrac12\) and \(W=w-1\). For a global quadratic tail cochain \(h\), the local deformation classes are represented by

\[
F=h_{yB}-h_{xz_1},\qquad G=h_{yC}.
\]

In particular, the two constant evaluations tested here are

\[
\ell_q(h)=(h_{yB}-h_{xz_1})(P),\qquad
\ell_g(h)=h_{yC}(P).
\]

Each evaluation uses the six standard quadratic monomials supported on \(B,z_0,z_1\). Thus the first neighborhood starts from eighteen coefficient slots, across three heads.

## Exact selected-row construction

The scripts specialize the accepted closed formulas, add the \(r_0\) tail to \(yB\), and construct the actual reduction syzygies at this fiber. They do not use the central multigraded tangent matrices. A scalar compatibility row is selected when it has a nonzero coefficient on a requested slot. Every selected row retains its complete support, including all non-target columns. Exact rational elimination then tests the requested functionals against these rows.

The first calculation uses the eighteen evaluation slots. The second uses precisely the twelve surviving slots of the first \(\ell_q\) reduction to select one additional neighborhood. It applies those rows to both saved constant remainders, without recomputing the first neighborhood.

| Calculation | Selected scalar rows | Full support columns | Nonzero entries | Row rank |
| --- | ---: | ---: | ---: | ---: |
| First neighborhood | 1,831 | 4,236 | 38,605 | 1,088 |
| Second neighborhood | 1,477 | 5,242 | 42,306 | 1,001 |

The first reductions leave 12 coefficients for \(\ell_q\) and 372 for \(\ell_g\). The second reductions leave 12 and 532, respectively. The number of remaining coefficients can grow under elimination; it is not an invariant or an estimate of the global image dimension. These successive reductions are also not a complete elimination against the union of the two row spaces.

For reproducibility, the final twelve-term remainder of the first constant functional is

\[
\begin{aligned}
&-\tfrac12[h_{AE}]_{C^2}
-[h_{Ac}]_{cz_0}-[h_{Ac}]_{cz_1}
-\tfrac12[h_{bz_{18}}]_{Cz_{18}}\\
&\quad-\tfrac12[h_{xz_{18}}]_{Bz_{17}}
-[h_{xz_{18}}]_{z_8z_9}
-2[h_{xz_{18}}]_{z_9^2}
-[h_{xz_{18}}]_{z_9z_{10}}\\
&\quad-\tfrac12[h_{xd}]_{Bd}
-\tfrac12[h_{xd}]_{Cx}
+\tfrac12[h_{z_0d}]_{Cz_0}
+\tfrac12[h_{z_0d}]_{Cz_1}.
\end{aligned}
\]

Here \([h_a]_m\) denotes the coefficient of the standard quadratic monomial \(m\) in the tail on head \(a\). The exact larger remainder is retained in the data file.

## Two additional local linear targets

Without selecting any additional compatibility rows, the second row space was also applied to the coefficient of \(C\) in \(F\) and of \(x\) in \(G\). Their expressions in standard quadratic tail coordinates are

\[
\begin{aligned}
F_C&=[h_{yB}-h_{xz_1}]_{Cz_0}
+[h_{yB}-h_{xz_1}]_{Cz_1}
+\tfrac12[h_{yB}-h_{xz_1}]_{BC},\\
G_x&=[h_{yC}]_{xz_0}+[h_{yC}]_{Az_0}
+[h_{yC}]_{Az_1}+\tfrac12[h_{yC}]_{xB}
+\tfrac12[h_{yC}]_{AB}.
\end{aligned}
\]

These direct functionals leave 95 and 5 coefficients, respectively. They were tested only against the second selected row space, so these results also decide no global image question. Constant-image vanishing alone would be insufficient for persistence: the local perturbation \((q-\epsilon C,g-\epsilon x)\) already gives a smoothing direction with zero constant terms.

## Files and executed scope

* [First-neighborhood calculation](flag-coupled-union-generic-opening-calculation.py): the exact neighborhood and its two constant reductions were executed once. Afterwards, output handling was extended to retain complete rows and partial witnesses on future runs; the unchanged mathematical calculation was not repeated merely to populate that cache.
* [Second-neighborhood calculation](flag-coupled-union-generic-opening-second-calculation.py): the one authorized second neighborhood and all four reductions were executed once. Complete rows, reduction syzygies, pivots, and partial witnesses are retained in `temp/section-ring/coupled-union-generic-opening-second.pickle`, with readable functionals and witnesses in the corresponding `.json`.
* The original first-stage results remain in `temp/section-ring/coupled-union-generic-opening.json`. In particular, the first-stage full-row cache does not yet exist from an executed run.

No full tangent kernel, broad multigraded scan, or repeated flatness certificate was performed. The global-to-local tangent image at this actual generic fiber remains unresolved by these tests.

The separate [exact \(\chi\)-extension](flag-coupled-union-chi-family.md) supplies a nonzero class in the full local module, namely \(-\rho C^2 e_q/(rB)\). It proves that the full local image is nonzero, while leaving the four particular targets tested here unresolved. Its quadratic local term is invisible to these constant and selected linear evaluations.

To reproduce the two neighborhoods in their required order:

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-generic-opening-calculation.py
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-generic-opening-second-calculation.py
~~~
