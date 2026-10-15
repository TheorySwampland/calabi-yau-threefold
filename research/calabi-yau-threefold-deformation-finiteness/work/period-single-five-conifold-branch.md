# A single five-conifold branch has two possible shapes

Date: 2026-10-16. Batch 36. In the remaining [single-carrier configuration](period-single-carrier-global-reduction.md#count-the-remaining-positions), a five-conifold branch has total outer degree one and total middle degree \(B\in[3/2,2]\). This note proves \(B=2\), identifies its external boundary as positive regular MUM, and reduces its entire stable tree to two possible shapes. It does not assert that either shape is realizable.

## Setting and conclusion

Let \(Z\) be the component of the branch incident to its external attachment. The branch has five original positive primitive conifold markings and

\[
\sum_v a_v=1,\qquad
B=\sum_v b_v\in\left[\frac32,2\right],
\qquad
a_v=\operatorname{pardeg}E_v^{3,0},\quad
b_v=\operatorname{pardeg}E_v^{2,1}.
\tag{1}
\]

Every positive-outer component is absolutely irreducible. We use the accepted [small-branch outer vanishing](period-exterior-k-zero-outer.md#a-small-conifold-branch-has-trivial-top-character), [generic four-conifold profile](period-four-conifold-generic-filter.md#filter-for-the-full-ten-puncture-family), and [Jordan and sign retention](period-carrier-lattice-compactness.md#rank-and-jordan-retention). All markings may be transported, and the initial tree may subdivide arbitrarily.

Exactly the following necessary alternatives remain:

| Root marking | Root degree \((a_Z,b_Z)\) | Attached subtree | Total \(B\) |
| --- | --- | --- | ---: |
| Five original conifolds and the external node | \((1,2)\) | None | \(2\) |
| Two original conifolds and two nodes | \((1,1)\) | One unsplit zero-outer C3 component with \(b_3=1\) | \(2\) |

In both rows the external node on \(Z\) is unipotent positive regular MUM. In the second row the node on \(Z\) facing the C3 child is also positive regular MUM; the child sees its inverse, a negative regular MUM.

## No positive descendant remains

A proper child containing positive outer energy must contain at least four original conifolds. It cannot contain all five: its complement would be a stable tree with only two external ends. Thus it is a C4 child, and there is at most one such child. Its complement has exactly three external ends, so it consists of the single root \(Z\), retaining one original conifold.

If \(a_Z=0\), the generic C4 profile gives total outer degree at most \(1/2\), contradicting (1). Hence \(a_Z>0\).

Suppose the C4 child is positive. Write its degree as \((a_4,b_4)\). The root is three-pointed, with logarithmic canonical degree \(\kappa_Z=1\). The retained conifold supplies an outer-arrow zero, while the middle-arrow divisor is effective. Therefore

\[
1+b_Z-a_Z\ge1,\qquad 1-2b_Z\ge0.
\tag{2}
\]

Since \(a_Z=1-a_4\ge1/2\), both inequalities force

\[
a_Z=b_Z=\frac12,\qquad
(a_4,b_4)=\left(\frac12,\frac32\right).
\tag{3}
\]

This is the C4 profile with scalar semisimple part \(-I\) and positive regular MUM unipotent part. Its inverse, as seen on \(Z\), has negative regular MUM sign. Both positive components are absolutely irreducible, so the exact Jordan type and sign are retained on both sides. The negative MUM is forbidden on the polarized root. This excludes a positive C4 child.

Consequently every proper child is zero outer and

\[
a_Z=1.
\tag{4}
\]

## The root budget

Let \(r\) be the number of retained original conifolds and \(q\) the number of children of \(Z\). Its external attachment supplies one further special point, so

\[
\kappa_Z=r+q-1.
\]

Write \(\delta_{\alpha,i},\delta_{\beta,i}\) for the nonnegative parabolic orders at a child node, and use the subscript \(\mathrm{ext}\) for the external node. The two divisor bounds give

\[
\kappa_Z+b_Z-1
\ge r+\sum_i\delta_{\alpha,i}+\delta_{\alpha,\mathrm{ext}},
\qquad
\kappa_Z-2b_Z
\ge\sum_i\delta_{\beta,i}+\delta_{\beta,\mathrm{ext}}.
\tag{5}
\]

Adding the first to half the second leaves the total local contribution at child and external nodes at most

\[
\sum_i\left(\delta_{\alpha,i}+\frac12\delta_{\beta,i}\right)
+\delta_{\alpha,\mathrm{ext}}+\frac12\delta_{\beta,\mathrm{ext}}
\le\frac{r+3q-5}{2}.
\tag{6}
\]

Every C2 child on an irreducible positive root contributes at least one to the left side. For a dependent pair the local orders are at least \((1,0)\); for the surviving independent finite order-six pair they are at least \((5/6,1/3)\). The other independent pair types are excluded by their signs. This is the [pair contribution proved in the C5 root lemma](period-five-conifold-root-reduction.md#a-positive-root-has-a-nonzero-outer-boundary-residue), including arbitrary subdivision of the small children.

The complete list of immediate child sizes is therefore:

| Child size | \(r\) | \(q\) | Upper bound in (6) | Consequence |
| --- | ---: | ---: | ---: | --- |
| None | 5 | 0 | \(0\) | Possible |
| \(2\) | 3 | 1 | \(1/2\) | Excluded by the pair contribution |
| \(3\) | 2 | 1 | \(0\) | Possible |
| \(4\) | 1 | 1 | \(-1/2\) | Impossible |
| \(2,2\) | 1 | 2 | \(1\) | Excluded by two pair contributions |
| \(2,3\) | 0 | 2 | \(1/2\) | Excluded by the pair contribution |

In the unsplit row, (5) forces \(b_Z=2\). In the C3 row it forces \(b_Z=1\). Every child and external order in (5) is zero in both rows, so both Higgs residues at each such node are nonzero.

At a C3 node the top character is one by small-branch holonomy. The other original markings also have top weight zero. Since \(a_Z=1\), the parabolic degree congruence makes the external top weight zero as well. The two nonzero residues at each node force all four weights there to agree and the nilpotent Higgs chain to have length four. Thus the relevant exact nodes on \(Z\) are unipotent positive regular MUM.

## The C3 child is terminal and has middle degree one

In the remaining split row, let the product of its three transported original conifolds be

\[
P=\tau_u\tau_v\tau_w,\qquad
a=\omega(u,v),\quad b=\omega(v,w),\quad c=\omega(u,w).
\]

Here \(b\) is an integral pairing, distinct from the Hodge degree \(b_3\). The root sees \(P\), and the child sees \(P^{-1}\). The exact matrix \(P\) is positive regular MUM by the preceding section and Jordan retention.

Since \(\operatorname{im}(P-I)\subseteq\langle u,v,w\rangle\) has dimension three, these vectors are independent. The [three-transvection product formula](period-three-positive-node-sign.md#product-formula) gives

\[
\chi_P(X)=(X-1)^2\left(X^2-(2-D)X+1\right),
\qquad
D=a^2+b^2+c^2+abc=0.
\tag{7}
\]

Every absolute pairing is at least three. If \(a=0\), (7) forces all pairings to vanish, which would make a three-dimensional subspace isotropic in symplectic dimension four. If \(|a|=1\), then \(1+b^2+c^2\pm bc>0\). If \(|a|=2\), then \(D=4+(b\pm c)^2>0\). The same argument applies to the other pairings.

A further stable subdivision of this four-point child would isolate a pair of original conifolds. Choose a transported marking adapted to that pair. Its triple product remains conjugate to \(P\), so (7) still applies and the selected pair has integral pairing \(m\) with \(|m|\ge3\). Its nontrivial reciprocal-plane trace is

\[
2-m^2\le-7.
\tag{8}
\]

This pair product is hyperbolic and cannot supply a quasi-unipotent node. Inversion or finite base change does not change this obstruction. Hence the C3 child is unsplit. This excludes admissible subdivision; a purely topological cut with hyperbolic holonomy is not an admissible node.

On the unsplit child, the three original peripheral matrices and the external matrix \(P^{-1}\) all have semisimple eigenvalues one. Thus all parabolic weights vanish and \(b_3\) is an integer. The outer arrow is zero and \(\kappa_3=2\), so

\[
0\le b_3\le1.
\tag{9}
\]

The value \(b_3=0\) would make both Higgs arrows zero and the limiting period map constant, with compact unitary monodromy. However, any pair word has full rank-four trace

\[
\operatorname{tr}(\tau_u\tau_v)=4-m^2\le-5.
\tag{10}
\]

The independently normalized component matrices converge, and this trace survives simultaneous conjugation and passage to their limit. A compact unitary rank-four representation has real trace in \([-4,4]\), contradicting (10). Therefore

\[
\boxed{b_3=1,\qquad \Delta_3=2-2b_3=0.}
\tag{11}
\]

This is an unsplit terminal Markov triple. Since \(b_3=1\) and \(\kappa_3=2\), its middle arrow has zero divisor degree and is nowhere zero as a parabolic Higgs map. All four punctures consequently have nonzero positive rank-one residues on the limiting middle plane. The exact attachment is nevertheless regular MUM of displacement rank three. The middle-plane statement does not authorize a rank-one collar anchor estimate at that edge. The argument uses only convergence within the child component; no comparison of frames across its infinite MUM edge is required.

## Consequence and scope

Combining \(b_Z=1\) with (11), or using the unsplit value \(b_Z=2\), proves \(B=2\) and the two-row conclusion above. The necessary root peripheral displacement ranks are respectively

\[
(3,1,1,1,1,1)
\qquad\text{or}\qquad
(3,1,1,3).
\tag{12}
\]

Both sums equal eight. Absolute irreducibility and the accepted [parabolic index formula](period-global-tc3-budget.md#boundary-rank-budget) give \(H^1_{\mathrm{par}}(Z,V)=0\) for the standard rank-four local system. This is not an assertion of rigidity for its endomorphism local system.

The result classifies the branch shape and degree under (1), but does not construct either root, match its infinite attachment to the original-MUM cluster, or bound the global parameter. No numerical search or earlier certificate rerun is used.
