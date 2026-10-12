# Delay of a positive transverse parameter

## Result

At the first recurrence output \(\Delta_{30}\), the untouched edge \(e=\{a_3,a_4\}\) has transverse Stanley–Reisner ring \(\mathbf k[C_{23}]\). A bounded calculation using the already saved complete global tangent basis gives a stronger restriction than the first-order calculation alone: in a torus-equivariant formal comparison, every positive ordinary-degree local parameter has image in the fourth power of the global deformation maximal ideal. There is no candidate term of parameter order one or two, and every candidate of order three contains a quadratically obstructed product.

This is an order-three statement at \(n=30\). It neither establishes an all-order nonpositive local grading nor excludes smoothing. In particular, a quadratically obstructed product can equal higher-order terms on the actual deformation base; it must not be set identically to zero.

## Chart and weight

The preparations and the first recurrence do not alter the star of \(\{a_3,a_4\}\). Localizing both coordinates gives
\[
\mathbf k[\Delta_{30}][(a_3a_4)^{-1}]
\cong \mathbf k[a_3^{\pm1},a_4^{\pm1}]
       \otimes_{\mathbf k}\mathbf k[C_{23}].
\]
After taking the projective chart, one Laurent coordinate remains. The other old \(a\)-coordinates and all preparation and recurrence coordinates vanish in the central transverse chart.

Write the polygon variables as \(b_0,\ldots,b_{22}\), with indices modulo 23. Its positive ordinary-degree tangent basis consists of
\[
\psi_{j,d}:b_{j-1}b_{j+1}\longmapsto b_j^d,
\qquad d\ge3.
\tag{1}
\]
The ordinary cotangent degree is \(d-2\). Indeed a vertex link is a zero-sphere on the two neighboring vertices, while an edge link contributes no such class. This is also the direct specialization of [Altmann–Christophersen, Theorem 4.1 and Theorem 4.6](https://arxiv.org/pdf/0901.2502).

The global tangent basis has 398 monomial classes, as proved in [flag-extension-map.md](flag-extension-map.md). A class changing the nonedge \(x_px_q\) to \(x_rx_s\) has weight
\[
w=e_r+e_s-e_p-e_q.
\]
For localization along \(e\), project this weight by discarding its \(a_3,a_4\) coordinates. Every other coordinate, including the eliminated central variables, is retained in this projection: a coefficient surviving on the transverse chart must have zero weight there.

A product of \(m\) global parameters can contribute to (1) only if the sum of its projected tangent weights equals
\[
d e_{b_j}-e_{b_{j-1}}-e_{b_{j+1}}.
\tag{2}
\]
For \(m\le3\), it suffices to test \(3\le d\le6\), because each global quadratic correction has exponent at most two at any one vertex.

## Bounded enumeration

The calculation loads the durable [flag-positive-delay-input.json](flag-positive-delay-input.json), which contains only the saved 398 weights and provenance. Its weight array was copied in its original order from `temp/section-ring/extension-map-enumeration.json`; the provenance records that exact source and its SHA-256 digest, and points to [flag-extension-map-calculation.py](flag-extension-map-calculation.py) for the original tangent enumeration and syzygy certificate. The bounded calculation does not repeat that enumeration or certificate. It tests all source multisets of size one, two, and three against (2), and then tests the full, unprojected weights of the obstruction factors described below.

| Parameter order | Candidate count | Result |
| --- | ---: | --- |
| One | 0 | No positive local target |
| Two | 0 | No positive local target |
| Three | 77 | All targets have \(d=3\); every candidate contains the unique source pair of a nonzero quadratic obstruction |

Every one of the 77 triples contains two consecutive \(a\)-cycle directions with the same \(b_j\) coefficient:
\[
\alpha:a_{i-1}a_{i+1}\longmapsto a_i b_j,
\qquad
\beta:a_i a_{i+2}\longmapsto a_{i+1}b_j.
\tag{3}
\]
The third direction changes the corresponding polygon nonedge and cancels one of the two negative \(a\)-coordinates in the sum of (3). The other negative coordinate is \(a_3\) or \(a_4\), hence becomes a Laurent coefficient on the chart. The retained JSON gives every triple, its two obstruction-factor indices, and a remote vertex certifying the obstruction.

## Quadratic obstruction

Put
\[
p=a_{i-1},\quad x=a_i,\quad y=a_{i+1},\quad q=a_{i+2},\quad b=b_j.
\]
The two deformed equations in (3) are
\[
py=sxb,\qquad xq=tyb.
\]
Their summed weight is \(2e_b-e_p-e_q\). The only possible mixed quadratic-generator correction in this weight is
\[
pq=\lambda st b^2.
\tag{4}
\]
The negative \(p,q\) coordinates force this uniqueness at the equation level. The shared-factor syzygy gives
\[
q(py-sxb)-y(pq-\lambda st b^2)
\equiv (\lambda-1)styb^2
\]
after reducing by \(xq-tyb\). Since \(yb\) is a face, flatness forces \(\lambda=1\).

For each pair in the list, there is a remote old \(a\)-vertex \(c\notin\{p,x,y,q\}\) such that \(pc\) is an unchanged nonedge and \(cb\) is an edge. The relation
\[
c(pq)-q(pc)=0
\]
then has mixed image \(\lambda stcb^2\). There is no correction of \(pc\) in the summed weight, and \(cb^2\) is a nonzero face monomial. Thus flatness also forces \(\lambda=0\). This is a nonzero cotangent obstruction.

The source-pair uniqueness is a separate finite check: among all pairs from the complete 398-class global basis, exactly one unordered pair has this full summed weight. Hence its quadratic obstruction cannot cancel against another quadratic source product of the same weight. Possible higher-order cancellation is not excluded.

## Formal interpretation and limit

Use torus-equivariant miniversal coordinates on the global graded deformation base, and write \(\mathfrak m\) for its maximal ideal. Parameter weights are the negatives of the tangent weights used above, so the weight identity (2) is precisely the condition for a monomial in the formal comparison map. The comparison may be made over the Laurent edge chart; discarding the two invertible-coordinate weights allows its Laurent coefficients.

The nonzero, uniquely supported quadratic obstruction in the preceding section gives a base relation
\[
st+O(\mathfrak m^3)=0.
\]
Consequently every one of the 77 candidate cubic products belongs to \(\mathfrak m^4\). There are no lower-order candidates. Thus the images of the local parameters (1) belong to \(\mathfrak m^4\). This concerns coefficients in an equivariant formal comparison; it is not a construction of a complete local versal family or a computation of the fourth-order comparison.

The distinction is essential. The relation above only gives \(st\in\mathfrak m^3\), not \(st=0\). Higher products, additional source parameters, and higher-order corrections can therefore still produce positive transverse terms. No all-order factorization or nonpositive-grading theorem has been proved. The result is also not extrapolated to later \(\Delta_n\), whose tangent bases have not been included in this calculation.

## Reproduction

Run the bounded calculation from the repository root:

```sh
uv run research/calabi-yau-threefold-deformation-finiteness/work/flag-positive-delay-calculation.py
```

The script reads its neighboring [input file](flag-positive-delay-input.json) and writes `temp/section-ring/flag-local-positive-order.json` under this research unit, creating the output directory if necessary. Both the script and its input are retained in `work/`, so reproduction does not require any pre-existing temporary file. The calculation completed in less than a second in the recorded run and uses only Python's standard library. It reported zero single and pair candidates, 77 triple candidates, cubic targets only, and a unique obstructed source pair in every triple. The script and saved input were subsequently promoted to these durable locations without rerunning either calculation. No Macaulay2 calculation, renewed 398-class syzygy check, or higher-order scan was performed.
