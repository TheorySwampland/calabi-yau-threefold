# Prepared compensation for a contained flop

Date: 2026-10-27. Status: relative preparation maximizes the actual weighted ancestral charge; logarithmic surface positivity supplies a geometric class where that maximum is nonnegative; and the selected relative history forces an ordered mixed-sign correction after coalescence. Necessary contained flops cannot generally be removed. The general weighted charge inequality remains open. These deductions await independent mathematical review.

## The actual weighted maximum

Use the scalar first wall and the rank-ten ancestral sheaf of [the component certificate](general-scalar-coalescence-compensation.md). Assume in this section that the adjacent \(\mathbb Q\)-factorial target \(Y^+\) has only isolated singularities. On a smooth crepant model write

\[
f:X\to Y^+,
\qquad L=f^*B=P+M,
\qquad M=N_\sigma(L),
\qquad J=-\operatorname{ch}_2(\mathcal W).
\tag{PC1}
\]

Here \(B\) is rational, big and effective movable, and \(\mathcal W\) is the reflexive transform of the actual scalar-source bundle. Consider a preparatory flop over \(Y^+\) directed by \(P\). The total pullback \(L\) is trivial on its old curve \(C\), so

\[
MC=-PC>0.
\tag{PC2}
\]

The rank-ten coefficient \(\kappa\ge0\) gives

\[
\boxed{
J^{\mathrm{new}}M^{\mathrm{new}}-JM
=\kappa(MC)\ge0.
}
\tag{PC3}
\]

Thus relative preparation improves the initial weighted charge, even though individual component rows can move in either direction. All models where \(P\) is nef over \(Y^+\) have the same value of \(JM\): their remaining comparisons are \(P\)-trivial, and also \(L\)- and \(M\)-trivial. Every other relative crepant model reaches such a model by a \(P\)-directed preparation. Consequently the prepared value is the maximum of \(JM\) among the finite relative crepant-model list.

This is a statement about the actual coefficient vector transported with \(B\). It does not identify \(M\) with the selected wall's relative fixed divisor \(R\).

There is no extra compensation hidden in this improvement. If an absolute history is chosen by first preparing and then continuing, its costs satisfy

\[
C_{\mathrm{old}}=C_{\mathrm{prep}}+C_{\mathrm{new}},
\qquad
(JM)_{\mathrm{new}}=(JM)_{\mathrm{old}}+C_{\mathrm{prep}}.
\tag{PC4}
\]

The sum of initial charge, subsequent cost and endpoint remains unchanged. At a prepared model it is

\[
\boxed{
15\widehat c_2(Y^+)B
=(JM)_{\mathrm{prepared}}+C_{\mathrm{abs}}+H,
\qquad C_{\mathrm{abs}},H\ge0.
}
\tag{PC5}
\]

In particular a negative target class requires even this maximal weighted charge to be strictly negative. It is insufficient to exhibit one adverse component on an arbitrary unprepared model.

## A logarithmic surface criterion

Let \(E_i\) be a final transformed prime which is smooth, and assume the full reduced ancestral boundary is simple normal crossing near it. Put

\[
D_i=(E-E_i)|_{E_i},
\qquad b_i=JE_i.
\tag{PC6}
\]

The [contained-cotangent calculation](general-contained-cotangent-charge.md) proves

\[
\boxed{
\frac{b_i}{15}
=e(E_i\setminus D_i)
-\frac13(K_{E_i}+D_i)^2.
}
\tag{PC7}
\]

Indeed the restriction of the logarithmic rank-three sheaf is an extension of \(\Omega_{E_i}^1(\log D_i)\) by \(\mathcal O_{E_i}\); determinant-normalized third symmetry gives the rank-ten expression. Earlier transforms may have been nonnormal: only the final restriction used in (PC7) needs the stated smoothness and crossing hypotheses.

If some positive multiple of \(K_{E_i}+D_i\) is effective, [Langer, *Logarithmic orbifold Euler numbers of surfaces with applications*, Theorem 0.1](https://arxiv.org/pdf/math/0012180#page=2), gives \(b_i\ge0\). This is the theorem's effective-multiple hypothesis; no replacement by bare numerical pseudoeffectivity is made. If \(D_i=\varnothing\), rationality of the transformed plane gives

\[
b_i=180-20K_{E_i}^2\ge0,
\tag{PC8}
\]

since a smooth rational surface has \(K^2\le9\).

Therefore an isolated target has whole-closed-movable Chern positivity whenever one smooth crepant model has the stated crossing structure and every component has either empty boundary or an effective multiple of its log canonical class. For a particular prepared \(M\), only its positive-coefficient components need pass this test. The proof is (PC5), with \(JM=\sum_i m_i b_i\).

A surviving negative class thus requires, on every prepared model, a positive-coefficient component where the smooth/SNC restriction fails or where the boundary is nonempty and

\[
\kappa(E_i\setminus D_i)=-\infty.
\tag{PC9}
\]

Equation (PC9) is a restriction on an actual final surface pair, not an abstract incidence lattice. It does not classify its threefold neighborhood or imply a hypersurface cover.

## The direction of coalescence

The [relative-history note](general-contained-relative-history.md) adds a constraint specific to the selected canonical wall. Use a genuinely directed comparison for the relative moving divisor

\[
P_{\mathrm{rel},0}=L-R,
\qquad R=\sum_i r_iE_i,
\qquad P_{\mathrm{rel},r}=L^+,
\tag{PC10}
\]

with old directed degrees \(\delta_j=-P_{\mathrm{rel},j}C_j>0\), cubic flop coefficients \(\eta_j>0\), and incidences \(v_{ij}=E_{i,j}C_j\). The isolated endpoint gives the exact specialization of cubic transport

\[
\boxed{
\sum_j\eta_j\delta_jv_{ij}v_{kj}
=9r_i\,\delta_{ik}.
}
\tag{PC11}
\]

For different primes the sum is zero. Their first incidence, starting from disjoint planes, is created by a positive-positive step. The ordering argument in the companion note then forces a later mixed-sign step. Thus an actual coalesced incidence needs a later operation contained in one prime and having positive degree against another. If \(r_i=0\), the diagonal equation forces \(v_{ij}=0\) at every step, so that old plane remains untouched.

The weights in (PC11) are \(\eta_j\delta_j\). The cotangent row uses \(\kappa_j\):

\[
b_i=\sum_j\kappa_jv_{ij}.
\tag{PC12}
\]

They are not interchangeable. The forced mixed-sign operation can have zero rank-ten charge. Consequently (PC11) supplies an actual ordered constraint, but does not yet prove the required sign in (PC12) or its \(M\)-weighted sum.

This distinction already excludes one tempting source of a counterexample. The companion restriction note has an actual toric ancestral history with final rows \((-5,25,25)\). For one pair of its primes, the incidence product is zero at every step except one, where it is positive. It therefore cannot satisfy the off-diagonal equation (PC11) with positive directed degrees. Its common contraction also has relative rank three and a divisorial part. The example disproves unrestricted componentwise ancestry positivity; it is not an isolated selected-first-wall counterexample. Its actual anti-nef weighted cone has nonnegative total charge as well.

## Necessary contained operations have a budget

Removing every contained flop is not a general remedy. At a step with no old curve contained in a given divisor, its new normalization admits a birational morphism to the old normalization. The companion note proves this by descent from the normalized surface graph. A history without contained centers would therefore make every final exceptional normalization dominate its original plane.

In the already established scalar-to-node-modulo-involution first wall, the final prime is \(\mathbb P^1\times\mathbb P^1\). It cannot admit a birational morphism to \(\mathbb P^2\): a pulled-back line would have square one, whereas every divisor square on the quadric is even. Its crepant resolution has no relative small flop that removes this obstruction. This is an actual selected wall, so some contained operation is necessary. The argument alone does not force its charge to be nonzero when intermediate boundaries are singular.

On a smooth SNC portion, the cotangent calculation identifies the cost rather than discarding it. Suppose an ordinary adverse center is a \((-1)\)-curve \(C\subset E_i\), and write

\[
D_i=\epsilon C+D_0,
\qquad\epsilon\in\{0,1\},
\qquad d=D_0C,
\tag{PC13}
\]

with simple contacts and SNC pairs before and after the surface blowdown. Its exact debit in the \(i\)-th row is

\[
\boxed{
15\left[(1-\epsilon)(2-d)-\mathbf1_{d=0}\right]
+5(1+\epsilon-d)^2.
}
\tag{PC14}
\]

For a single smooth boundary and an isolated \((-1)\)-curve this is twenty. Two point blow-ups of a plane add forty and the subsequent \((-1)\)-blowdown to a quadric subtracts twenty, leaving the favorable row twenty. Boundary incidence changes (PC14), and the companion sheaf calculation retains width, height and any finite nonfree defect at the target. A splitting type or the word “contained” alone is not a universal charge bound.

## The remaining comparison

The unresolved isolated branch is now a negative **maximal weighted charge**, supported on actual log-negative or nonsmooth boundary geometry, arising through the ordered relative cancellations in (PC11). Its size must still pay the fixed first-wall gap, as in the exact adjacent ledger. A general relation between that weighted row and the absolute transport plus endpoint has not been proved.

The completed [finite-LCI-cover theorem](general-cotangent-hull-compensation.md) now removes every isolated finite complete-intersection quotient, without requiring a crepant resolution of the cover. It also supplies strict initial compensation over genuinely singular complete-intersection covers; real zero limits retain only the smooth-cover quotient sector in that class. Thus no isolated point with such a cover can support the negative adjacent-target class.

A possible further route is an actual two-term presentation of the target symmetric cotangent modules using the one-dimensional fibers of the old scalar contraction. Such a presentation would need the subquartic multiplicity bound and the exact target cokernel required by [the fixed-module theorem](general-cotangent-relation-compensation.md). A presentation over the common base, a derived equivalence, or a perverse object does not establish these properties on the new regular curve. The known stack flop theorem of [Abramovich–Chen, Proposition 1.3.1](https://arxiv.org/pdf/math/0304354#page=2), concerns terminal canonical-covering stacks and is not a theorem for the present nonterminal scalar quotient stack. No such presentation is asserted here.

If the initial adjacent target has singular curves, its ADE term must still be subtracted in the target identity. The isolated formulas (PC5), (PC7) and (PC11) are not an automatic orbifold-positivity theorem for that case. The general scalar-adjacent closure and unrestricted deformation-finiteness problem remain open.
