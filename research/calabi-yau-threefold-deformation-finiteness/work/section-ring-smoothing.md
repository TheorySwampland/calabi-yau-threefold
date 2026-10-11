# Constraint on a projective smoothing

This batch constructs no smooth projective deformation of the proposed family and proves no unrestricted nonsmoothability theorem. It establishes an all-order two-block deformation, an actual mixed obstruction, and a first-order obstruction on a particular double plane. These results do not fill the nonlinear gap identified in [section-ring-global.md](section-ring-global.md).

## Double plane

For every lexicographic complex \(K_r\), let \(\tau=\{0,1,2\}\). Its adjacent tetrahedra have fourth vertices \(a,b\ge27\) in different blocks. Thus \(x_a x_b\) is a minimal quadratic nonface. The generic node smoothing coefficient on the double plane \(\mathbb{P}^2_\tau\) is the restriction of the deformation of this quadratic generator to that plane.

A global degree-zero cotangent class can contribute only if its negative support is \(\{a,b\}\) and its quadratic numerator uses coordinates in \(\tau\). For an edge numerator \(x_i x_j\), the Altmann–Christophersen criterion requires \(\{a,b\}\in B(\operatorname{link}(ij))\). But the three edge links have lengths \(34+7r\), \(6+r\), \(34+7r\), all at least five, so their \(B\)-sets are empty. For a square numerator \(x_i^2\), the retained tetrahedron \(0145\), for \(i=0,1\), or \(1245\), for \(i=2\), supplies a facet of \(\operatorname{link}(i)\) disjoint from \(a,b\). Adding either \(a\) or \(b\) to that facet gives a four-element nonface of the two-dimensional link, contradicting the \(B\) criterion. No class contributes.

This argument covers all global first-order deformations: the polarization extends because \(H^2(\mathcal{O})=0\), and the degree-zero cotangent calculation describes the polarized tangent space. Negative supports involving inverted coordinates of \(\tau\) cannot contribute on the actual quadratic generator \(x_a x_b\).

Consequently the generic first-order node coefficient is zero. In any actual one-parameter smoothing, its transverse equation must therefore be \(uv=t^m\) with \(m\ge2\). This forces a singular, nonterminal total space along the generic double plane; it does not exclude a smoothing with such a total space. The independent geometric proof and precise total-space consequence are in [smoothing-topology.md](smoothing-topology.md#forced-thickness-on-one-double-surface).

## Joining two blocks

For \(C_n\#C_m\), \(n,m\ge6\), glued along \(0123\), put \(a=n-1\), \(b=n+m-5\), \(p=n-2\), \(q=n\). Exactly two global degree-zero tangent classes change cross-block quadratic generators:

* \(x_a x_b\) maps to \(x_0 x_2\).
* \(x_4 x_q\) maps to \(x_1 x_3\).

Only the shared diagonal edges \(02\) and \(13\) have four-cycle links; the other shared-edge links have at least six vertices. The singleton-support criterion supplies no additional cross-block class.

Replacing these two quadrics by \(x_a x_b-s x_0 x_2\) and \(x_4 x_q-t x_1 x_3\), leaving other minimal generators unchanged, is an exact flat family. Order exclusive variables before shared variables. The two changed leading terms are coprime. Every other \(S\)-polynomial residual reduces through an unchanged monomial generator by the cotangent homomorphism condition. This gives a monic Gröbner basis and hence flatness over \(\mathbb{C}[s,t]\).

The family cannot smooth: the quartic \(x_0 x_1 x_2 x_3\) remains unchanged, while every fibre has no linear relation. Its squarefree initial ideal also makes the fibres reduced. A smooth connected projective fibre would be integral, contradicting that surviving product of nonzero linear forms.

## Mixed obstruction

Combine the first joining class with the internal class of degree \(e_1+e_a-e_0-e_p\). The relevant equations are

\[
\begin{aligned}
F &= x_a x_b-s x_0 x_2,\\
T &= x_0 x_2 x_p-t x_1 x_2 x_a.
\end{aligned}
\]

The only possible mixed correction is \(G=x_p x_b+st\alpha x_1 x_2\). The unchanged cross-block generator is \(H=x_p x_q\). Modulo \((s,t)^3\), two syzygies give

\[
\begin{aligned}
x_p F-x_a G+s T &= -st(\alpha+1)x_1 x_2 x_a,\\
x_q G-x_b H &= st\alpha x_1 x_2 x_q.
\end{aligned}
\]

Both residual monomials survive, forcing incompatible values \(\alpha=-1\) and \(\alpha=0\). This is an actual nonzero mixed obstruction. For \(C_7\#C_7\) this full multidegree has only this unordered source-pair decomposition, so its quadratic Kuranishi term cannot cancel against another quadratic product.

The recorded calculation finds twelve obstructed partners for each joining class in \(C_7\#C_7\), and sixteen in \(C_6\#C_6\). However, both joining classes are compatible to second order with all eight classes changing the gluing quartic in \(C_7\#C_7\). Thus neither the joining product nor joining-versus-quartic products supply a universal quadratic barrier.

## Reproduction and gap

[section-ring-smoothing-calculation.py](section-ring-smoothing-calculation.py) preserves the already executed exact rational lcm-syzygy calculation, with its import adjusted for the permanent location. Run with `uv run` and optional argument `6` or `7`. After relocation, the root agent ran the promoted script once with \(n=6\), successfully verifying the import path and reproducing eight vertices, nine generators, \(88\) classes in \(T^1\), and obstructed-partner counts \([16,16]\).

The outstanding step is to prove that every compatible full deformation retains a factorization or singularity, or to construct an everywhere-smooth component. First-order vanishing only forces higher thickness, and finite mixed-obstruction counts do not show that every smoothing needs an incompatible parameter combination.
