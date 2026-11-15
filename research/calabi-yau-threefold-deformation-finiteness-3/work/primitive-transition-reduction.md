# Primitive reduction and transported Cartier index

Date: 2026-11-01. Status: a global reduction and a proved local limitation; the unrestricted deformation-finiteness proposition remains open. New deductions in this note await independent review.

## Starting point

The predecessor [status](../../calabi-yau-threefold-deformation-finiteness-2/status.md), pinned at `a874b1c`, leaves the uniform bound for \(\eta(X)=\min\{L^3:L\text{ integral nef and big}\}\) unresolved. The [cache attempt](https://github.com/ACACIA0047/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261028-remarked-lc-threshold/ATTEMPT.md), pinned at `e2eebb6`, controls fixed-seed sectors with bounded optimized Chern cost, but supplies neither that bound for every seed nor bounded representatives across all birational classes. These are inherited starting points, not re-audited claims.

## Global reduction

Gross calls a smooth CY threefold *primitive* if no birational contraction has a smoothing in another deformation class, and *birationally primitive* if every minimal model is primitive. His Theorem 3.4, assuming fourfold terminal \(\mathbf Q\)-factorializations and flops, places every terminal \(\mathbf Q\)-factorial CY threefold birationally over a canonical degeneration of a smooth birationally primitive CY threefold. It does not preserve a specified original resolution. See [Gross, arXiv:alg-geom/9512002v1, Definition 2.4 and Theorem 3.4](https://arxiv.org/pdf/alg-geom/9512002v1), pp. 19, 23–24.

For a fixed smooth seed and transported ample class \(H\), condition (3.5) asks for one \(r\) such that every allowed \(\mathbf Q\)-Cartier relatively ample extension has \(rH\) Cartier. Gross uses this to place the resulting models in a fixed Hilbert scheme; arbitrary degenerations first undergo base change and birational modification. The missing index bound is distinguished from existence of those modifications. See the same source, pp. 24–25.

The accepted [generalized minimal-model theorem](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), version `1581d4c`, Theorem `thm:main` and Corollary `cor:ordinary`, provides birational endpoints with the stated discrepancy inequalities. Its statement supplies no common Cartier multiple for arbitrary transported divisors across a collection of degenerations. The local construction below shows that such a multiple cannot follow just from dimension, terminal Gorenstein total space, and canonical Gorenstein central fibre.

The global questions therefore separate into bounded primitive representatives, control of their degeneration data, and control of smooth models over the resulting singular representatives. Neither the reduction nor a transition identifies its two smooth endpoints under the problem's deformation relation.

## Local index obstruction

**Proposition.** For every integer \(m\ge2\), there is a flat affine family \(f_m:\mathcal Y_m\to\mathbf A^1\) with isolated terminal Gorenstein total space, canonical Gorenstein central fibre, and smooth connected general fibre with trivial canonical bundle, together with a prime Weil divisor \(D_m\) whose local Cartier index at the singular point is exactly \(m\). Its restriction to every nonzero fibre is Cartier.

**Construction.** Let \(\mu_m\) act on \(\mathbf A^4\) by

\[
\zeta\cdot(x_1,x_2,x_3,x_4)
=(\zeta x_1,\zeta^{-1}x_2,\zeta x_3,\zeta^{-1}x_4).
\]

Set

\[
\mathcal Y_m=\mathbf A^4/\mu_m,
\qquad f_m=x_1x_2+x_3x_4,
\qquad D_m=\operatorname{image}\{x_1=0\}.
\]

The polynomial defining \(f_m\) is invariant. Its invariant coordinate ring is a torsion-free \(\mathbf C[t]\)-module, with \(t\) acting by this polynomial, hence is flat over \(\mathbf C[t]\). Taking invariants commutes with the fibre quotient in characteristic zero.

Every nonidentity group element fixes only the origin. For \(1\le j<m\), its age on the four-dimensional tangent space is

\[
\frac jm+\left(1-\frac jm\right)
+\frac jm+\left(1-\frac jm\right)=2.
\]

The quotient is therefore terminal by the quotient-discrepancy criterion; the determinant is one, so it is Gorenstein. The action is free away from the origin. The criterion used here is the standard cyclic quotient criterion in [Reid, *Young person's guide to canonical singularities*, §4](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf).

For \(t\ne0\), the affine quadric \(x_1x_2+x_3x_4=t\) is smooth and connected, misses the fixed origin, and has a free \(\mu_m\)-action. Its residue three-form is invariant, so it descends to a nowhere-vanishing canonical form on the quotient fibre. Smoothness makes \(D_m|_{f_m=t}\) Cartier.

The central cover is the ordinary threefold node. Its quotient is klt, since the quotient map is quasi-étale and the cover is klt. The residue form is again invariant, making the quotient Gorenstein; integral discrepancies then make it canonical. After the coordinate change \((y_1,y_2,y_3,y_4)=(x_1,x_3,-x_4,x_2)\), it is the standard hyperconifold \(C_{m,1}\). In particular it even has a projective crepant local resolution, by [Davies, arXiv:1309.6778v1, Theorems 3.1 and 4.3](https://arxiv.org/pdf/1309.6778v1).

It remains to compute the index, rather than merely an upper bound. The invariant function \(x_1^m\) has divisor \(mD_m\), so the index divides \(m\). Conversely, if \(rD_m\) were Cartier near the quotient origin, pull back a local defining rational function. Since the quotient is unramified in codimension one, its divisor upstairs is \(r\{x_1=0\}\). In the regular local ring of \(\mathbf A^4\), that function equals \(x_1^r u\) for a unit \(u\). Invariance gives

\[
g(u)=\zeta^{-r}u.
\]

Evaluation at the fixed origin, where \(u(0)\ne0\), forces \(\zeta^r=1\), hence \(m\mid r\). Thus

\[
\operatorname{ind}_0(D_m)=m.
\]

**Scope.** This disproves a dimension-only bound for these local transported indices, even with the displayed smoothing and local crepant resolution. The family is affine, its generic fibre varies with \(m\), and no compact strict CY realization of arbitrary \(m\) has been supplied. The divisor is not a selected polarization from one fixed compact deformation class. Accordingly, this is neither a counterexample to Gross's fixed-seed condition nor to the target finiteness proposition. A compact bound may use global extension constraints, a different polarization, or a different birational degeneration model.

## Transition count

There is a useful conditional alternative to controlling all degenerations at once. Direct each allowed inverse transition from its smooth smoothing class to its smooth resolution class. Suppose a finite set of seed deformation classes reaches every target by these arrows, each arrow strictly decreases \(h^{2,1}\), and each reached class has finitely many immediate successors. Then there are only finitely many reached classes: every path has length at most the largest seed \(h^{2,1}\), and induction on that length proves finiteness. No separate bound for \(h^{1,1}\) or path length is needed. This is an elementary counting lemma, not a claim that the three hypotheses hold universally.

The local index example also identifies a limitation of any height argument. For an actual compact hyperconifold transition satisfying the factoriality and projectivity assumptions of Davies, Theorem 4.7 gives

\[
\bigl(h^{1,1}(X_{\rm res})-h^{1,1}(X_{\rm sm}),
h^{2,1}(X_{\rm res})-h^{2,1}(X_{\rm sm})\bigr)
=(m-1,-1).
\]

Thus one unit of this height does not by itself bound the exceptional rank or local cyclic order. All \(m\) occur in the local construction; their occurrence in compact transitions is an additional requirement. Bounded depth and finite branching are distinct inputs.

The next global target is consequently a bound for *realizable* local index or transition data after optimizing the polarization and degeneration model of a bounded seed. The example identifies the information that must enter such a bound; it does not rule out that bound.
