# A monodromy kernel forces an interior Higgs zero

Date: 2026-10-12. Status: a derived exclusion using Filip's log-Anosov theorem. This narrows the inverse-monodromy problem; it gives no bound on the integer parameter.

Continuation: [the collar argument](period-unipotent-neck.md) shows that an unbounded realizable subsequence must also have a shrinking essential geodesic with an infinite-order unipotent monodromy part. It does not identify that geodesic with the previously excluded node.

## Result

For every positive integer \(n\), a polarized real variation of Hodge structure realizing the prescribed representation \(\rho_n\) cannot have a nowhere-vanishing middle logarithmic Higgs map. Combining this with [the parabolic-pairing calculation](period-parabolic.md) reduces the necessary Hodge degree from

\[
a\in\{1,2,3,4,5\}
\quad\text{to}\quad
a\in\{1,2,3,4\}.
\tag{1}
\]

The middle Higgs divisor must therefore have degree at least two, and the normalized Higgs energy is at most \(17\). The statement holds for every marked fourteen-punctured projective line, including arbitrarily degenerating sequences of such bases.

This does not contradict [the global real construction](period-higgs-realization.md): that construction still supplies variations for all five degrees. Its degree-five variations have faithful monodromy, so their representations cannot be any \(\rho_n\).

## Primary theorem and a kernel consequence

Let \(U\) be a smooth hyperbolic curve of finite type, with its complete finite-area hyperbolic metric, and let \(\mathbb V\) be a polarized real VHS of weight three and Hodge numbers \((1,1,1,1)\). Suppose its middle map on the extended Hodge lines is an isomorphism:

\[
\theta_{2,1}:E^{2,1}\xrightarrow{\sim}
E^{1,2}\otimes\Omega^1_{\overline U}(\log\Sigma).
\tag{2}
\]

This is Assumption A in [Filip, *Uniformization of some weight 3 variations of Hodge structure, Anosov representations, and Lyapunov exponents*, Definition 2.1.9](https://arxiv.org/html/2110.07533v2#S2.SS1). His [Theorem 2](https://arxiv.org/html/2110.07533v2#S1) gives constants \(\epsilon>0\) and \(c>0\) such that

\[
\mu_1(\rho(\gamma))-\mu_2(\rho(\gamma))
\geq\epsilon\,d_{\mathbb H}(x_0,\gamma x_0)-c
\quad\text{for every }\gamma\in\pi_1(U),
\tag{3}
\]

where \(\mu_1\geq\mu_2\geq0\) are the nonnegative logarithmic singular values. The hypothesis is precisely the logarithmic isomorphism (2), not merely that the middle arrow be generically nonzero.

Here is the consequence needed in this note. The deck action of \(\pi_1(U)\) is discrete and torsion-free. For each nontrivial \(\gamma\), its iterates satisfy

\[
d_{\mathbb H}(x_0,\gamma^k x_0)\longrightarrow\infty.
\]

This follows directly whether \(\gamma\) is hyperbolic or parabolic. If \(\rho(\gamma)=I\), the left side of (3) for \(\gamma^k\) is zero, a contradiction. Thus (2) forces \(\rho\) to be faithful. More generally, no nontrivial element of this surface group can have finite-order image under such a representation.

## An explicit kernel element

Use the ordered period-action tuple from the previous notes:

\[
\bigl(T_{0,n},A_n,C,B_n,C,B_n,C,B_n,C,B_n,C,B_n,C,D\bigr),
\tag{4}
\]

where

\[
A_n=\tau_{e_1+ne_2},\qquad
B_n=\tau_{e_1-ne_2},\qquad
C=\tau_{f_1},\qquad D=\tau_{f_2}.
\]

Let \(\gamma_0,\ldots,\gamma_{13}\) be the corresponding peripheral generators, with their single product relation. The element

\[
\kappa=\gamma_2\gamma_4^{-1}
\tag{5}
\]

has nonzero image \(e_2-e_4\) in

\[
H_1(U,\mathbb Z)=
\mathbb Z^{14}/\mathbb Z(1,\ldots,1).
\]

Hence \(\kappa\ne1\), and in fact \(\kappa\) has infinite order. But the two matrices at those positions in (4) coincide, so \(\rho_n(\kappa)=I\). The same conclusion holds if the flat-monodromy convention uses inverse matrices or inverse transposes: equality at the two positions is preserved.

Thus every \(\rho_n\) has a nontrivial kernel. This argument is independent of the locations of the punctures. Changing a marking precomposes the representation with an automorphism of the fundamental group and cannot remove its kernel.

## Degree and energy consequence

Any hypothetical realization of \(\rho_n\) already has extended Hodge lines

\[
E^{3,0}=\mathcal O(a),\qquad
E^{2,1}=\mathcal O(a+1),\qquad
E^{1,2}=\mathcal O(-a-1),\qquad
E^{0,3}=\mathcal O(-a),
\]

with \(1\leq a\leq5\). Since \(\Omega^1_{\mathbf P^1}(\log\Sigma)=\mathcal O(12)\), its nonzero middle arrow is a section

\[
\beta\in H^0\bigl(\mathbf P^1,\mathcal O(10-2a)\bigr).
\tag{6}
\]

It is nonzero at every puncture; its entire zero divisor lies in \(U\). If \(a=5\), (6) is a nonzero section of \(\mathcal O\), so (2) holds. The preceding kernel contradicts (3). This proves (1).

The remaining possibilities, using the energy identity already derived in the global construction, are:

| \(a\) | \(\deg E^{2,1}\) | \(\deg\operatorname{div}(\beta)\) | \(\mathcal E\) | \(h^{2,2}(H^1_{\mathrm{par}})\) |
| --- | --- | --- | --- | --- |
| 1 | 2 | 8 | 5 | 8 |
| 2 | 3 | 6 | 9 | 6 |
| 3 | 4 | 4 | 13 | 4 |
| 4 | 5 | 2 | 17 | 2 |

All zero-divisor degrees count multiplicity. In particular, this proves the existence of an interior zero, but need not give two distinct zero points.

## Remaining question

Filip's estimate cannot simply be applied after deleting the zeros of \(\beta\). At a deleted zero, the extended logarithmic middle map still fails to be an isomorphism, and its local monodromy is trivial. Thus this operation does not establish Assumption A on a larger punctured curve.

The four remaining real Higgs families still have to be compared with the prescribed integral representations. The bounded energy and the forbidden node in [the previous note](period-higgs-realization.md#a-nodal-partition-and-its-hodge-obstruction) remain useful necessary information, but no compactness argument forcing that node has been obtained. There is still no global VHS realization of a prescribed \(\rho_n\), no bound on \(n\), and no construction of a Calabi–Yau family from this route.
