# A persistent point obstructs smoothing a curve target

Date: 2026-10-16. Status: new deduction, pending independent mathematical review. This closes the smoothing alternative for the nonprimitive rank-four curve target in the full restriction-rank-five degree-five block. It does not exclude that block under compactness of the big movable cone.

## Result

Retain the setting of the [degree-five small escape theorem](degree-five-pencil-small-escape.md). Thus \(X\) is a smooth projective strict Calabi–Yau threefold, and

\[
f:X\longrightarrow Y
\]

contracts a smooth degree-five del Pezzo surface \(E\) to a point \(p\), together with \(N\) ordinary curves to distinct other nodes. Suppose that the restriction image is full:

\[
W=H^2(E,\mathbb Q)\oplus\mathbb Q^N.
\tag{1}
\]

Let a lifted conic pencil give the projective factor

\[
X\xrightarrow{h} Z\xrightarrow{g}Y,\qquad
h(E)=C\cong\mathbf P^1.
\tag{2}
\]

The other nodes may either be retained or resolved in \(Z\). The morphism \(h\) has relative Picard number four on the surface block; it is not a primitive type-III contraction.

**Theorem.** The threefold \(Z\) in (2) has no projective smoothing. More generally, any projective crepant partial model \(g:Z\to Y\) satisfying

\[
\dim g^{-1}(p)\leq1
\tag{3}
\]

has no projective smoothing.

In particular, the rank-four curve target cannot evade the degree-eight primitive obstruction by a deformation that fails to lift to that primitive partial model. The proof works directly with \(Z\) and its further contraction to \(Y\); it does not assume that a smoothing lifts to the chosen smooth resolution.

## Persistence of the nonterminal point

The accepted [degree-five boundary-period criterion](degree-five-global-pencil-obstruction.md) gives more than nonsmoothability in the full-rank case. For every small global deformation of \(Y\), all five local pencil equations vanish.

Indeed, all five vectors \((F_i,0)\) lie in \(W\). Their boundary cycles bound in the exterior of the exceptional fibre. The global three-form therefore has zero period on each cycle throughout the deformation. In the local degree-five deformation base, these periods are the five discriminant equations multiplied by units. The five equations span the cotangent space of the four-dimensional local base, and their common zero is its origin.

Consequently every small global deformation of \(Y\) is analytically locally trivial at \(p\):

\[
(\mathcal Y,\sigma(\Delta))
\cong (Y,p)\times\Delta
\quad\text{near the singular section}.
\tag{4}
\]

The nodal equations vanish as well under (1). The argument below only needs (4).

This is a statement about global deformations of this particular compact \(Y\). The degree-five germ itself is locally smoothable and has a four-dimensional local deformation space. No local rigidity assertion \(T^1_{Y,p}=0\) is being made.

The point \(p\) is canonical and nonterminal. The divisor \(E\) on the smooth crepant resolution has discrepancy zero:

\[
a(E,Y)=0.
\tag{5}
\]

By (4), every nearby point \(p_t=\sigma(t)\) has the same nonterminal germ and the corresponding zero-discrepancy divisorial valuation.

## A projective blowdown lemma

The following elementary deformation step is useful because \(Z\) is singular.

**Lemma.** Let \(g:Z\to Y\) be a projective morphism between projective integral schemes with

\[
Rg_*\mathcal O_Z=\mathcal O_Y,\qquad
H^2(Z,\mathcal O_Z)=H^2(Y,\mathcal O_Y)=0.
\tag{6}
\]

If \(Z\) has a projective smoothing, then there is an actual one-parameter projective family of morphisms

\[
\mathcal G:\mathcal Z\longrightarrow\mathcal Y
\quad\text{over }\Delta,
\tag{7}
\]

whose central morphism is \(g\) and whose general source fibre is smooth. The resulting source smoothing need not be the initially chosen one.

**Proof.** [Lombardi–Tirabassi, Proposition 2.5](https://sites.unimi.it/luigilombardi/deformations-v13.pdf#page=8) gives a blowdown morphism of deformation functors under the derived-pushforward condition in (6). Its source need not be nonsingular. Equivalently, a compatible formal deformation of \(Z\) over \(\mathbb C[[t]]\) gives compatible deformations of \(Y\) and \(g\), with structure sheaf obtained by pushforward. See also the explicit construction in [Cynk–van Straten, Theorem 3.1](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/DvS-Publikationen/42.Small%20Resolutions%20and%20Non-Liftable%20Calabi-Yau%20threefolds%20-%202009.pdf#page=3).

Here one only needs to turn existence of this formal smoothing of the morphism into existence of an actual one. Choose ample line bundles on \(Z\) and \(Y\). The vanishings in (6) let them extend compatibly over the formal deformation. Take sufficiently high powers so that the bundles are very ample and their first cohomology vanishes. Bases of sections can then be lifted compatibly, giving fixed projective embeddings.

The source, target, and graph of the morphism are now parameterized by a finite-type incidence scheme inside a product of Hilbert schemes. Near the central graph, its projection to the source is an isomorphism, so this parameter space represents actual morphisms. The formal deformation defines a formal arc through its central point.

The locus where the source fibre is smooth is open. The formal arc has generic point in this open locus, because it came from a smoothing. Therefore the central point lies in its closure. Algebraic curve selection, followed by normalization and restriction to a small analytic disc, gives a genuine curve through the central point with general point in that open locus. Pulling back the universal source, target, and graph proves (7).

This argument only uses existence. It does not silently identify a formal blowdown with an analytic family, nor assert that every prescribed smoothing arc admits a chosen algebraization. \(\square\)

In our application, (6) holds. Both \(Z\) and \(Y\) are canonical and hence rational, and the morphisms from a common smooth crepant resolution give

\[
Rg_*\mathcal O_Z=\mathcal O_Y.
\]

Their coherent cohomology agrees with that of the strict Calabi–Yau resolution, so the two \(H^2\)-groups vanish.

## Birationality and crepancy on the general fibre

Apply the lemma to a hypothetical projective smoothing of \(Z\). After shrinking \(\Delta\), the families in (7) have integral fibres, and \(\mathcal Y\) is a small global deformation of \(Y\). In particular, (4) supplies the singular section \(p_t\).

The general morphism

\[
g_t:Z_t\longrightarrow Y_t
\tag{8}
\]

is birational. For an ample line bundle \(A_t\) extending a sufficiently positive polarization of \(Y\), flatness and intersection-number constancy give

\[
(g_t^*A_t)^3=(g^*A_0)^3=A_0^3=A_t^3>0.
\tag{9}
\]

The positivity forces a three-dimensional image. Thus \(g_t\) is surjective and generically finite, and (9) makes its degree one.

The nearby canonical bundles remain trivial. To spell out this standard persistence in the present setting, the central fibres are Gorenstein with trivial canonical bundle and have \(H^1(\mathcal O)=H^2(\mathcal O)=0\). After shrinking, the families remain Gorenstein and these two groups still vanish. Constancy of \(\chi(\mathcal O)=0\) gives \(h^3(\mathcal O)=1\), hence \(h^0(\omega)=1\). The relative canonical section extends the nowhere-vanishing central section and remains nowhere vanishing on a sufficiently small proper family.

The target \(Y_t\) is canonical: its old singularities are locally trivial, and the complement of their neighbourhoods remains smooth. Since \(Z_t\) is smooth, the discrepancy formula reads

\[
K_{Z_t}=g_t^*K_{Y_t}+\sum_D a_DD,\qquad a_D\geq0.
\]

Both canonical line bundles are trivial. A nonzero effective divisor on a projective variety cannot be linearly trivial, as can also be seen by intersection with the square of an ample divisor. Hence every \(a_D\) vanishes:

\[
K_{Z_t}=g_t^*K_{Y_t}.
\tag{10}
\]

Thus the general fibre of the extended morphism is a smooth crepant resolution of \(Y_t\). Crepancy of the total space of (7) is not needed.

## The fibre-dimension contradiction

Fix a general \(t\). Transport the valuation in (5) through the local isomorphism (4), and call it \(v_t\). Then

\[
a(v_t,Y_t)=0.
\tag{11}
\]

By (10), its discrepancy over \(Z_t\) is also zero. But \(Z_t\) is smooth and therefore terminal. Every divisorial valuation exceptional over a terminal variety has strictly positive discrepancy. It follows that \(v_t\) must already be represented by a prime divisor on \(Z_t\).

That prime maps to \(p_t\). Consequently

\[
\dim g_t^{-1}(p_t)\geq2.
\tag{12}
\]

On the other hand, base change (7) by the section \(\sigma:\Delta\to\mathcal Y\). The resulting morphism

\[
\mathcal G^{-1}(\sigma(\Delta))\longrightarrow\Delta
\]

is proper and has central fibre \(g^{-1}(p)\) of dimension at most one. Upper semicontinuity of fibre dimension then gives

\[
\dim g_t^{-1}(p_t)\leq1
\]

for all sufficiently small \(t\), contradicting (12). This proves the theorem.

For the curve target (2), the central fibre in this argument is exactly \(C\cong\mathbf P^1\). Its relative Picard number, its three reducible conic fibres on \(E\), and the ordinary exterior curves created by flops do not change this one-dimensional fibre. They therefore cannot remove the contradiction.

## Scope beyond the original curve factor

The argument proves a useful general obstruction: a globally persistent canonical nonterminal point cannot acquire a smooth crepant resolution in the general fibre of a projective deformation when the central partial model has only a zero- or one-dimensional fibre over that point.

In the degree-five setting, it applies to any projective factor on any crepant model over the same \(Y\) that has contracted the discrepancy-zero surface valuation to a curve or a point. It does not depend on choosing the three-component flop path used to obtain a degree-eight ruled surface.

The theorem does not assert that the entire deformation germ of \(Z\) is trivial or reduced. It excludes projective smoothings. It also does not settle every small contraction on every model over \(Y\) when the discrepancy-zero valuation remains a divisor on its target. Such a target has a two-dimensional fibre over \(p\), so the fibre-dimension contradiction does not apply.

## Consequence for the global problem

The preceding batch showed that any rank defect

\[
\delta=5+N-\dim W>0
\]

gives an actual positive transition with \(\Delta h^{2,1}=\delta\). At full rank, the present note closes the remaining proposed escape through the nonprimitive conic-pencil target: that target is globally nonsmoothable.

The full rank-five surface block therefore cannot be removed merely by contracting its pencil and searching for a smoothing component of the resulting rank-four curve target. An escape must use geometry outside that fixed point contraction, or a different mechanism retaining the discrepancy-zero divisor.

Gross's fibered Weierstrass example still realizes the full-rank block. Nothing here proves that the hypothesis “every nonzero movable class is big” excludes it. No movable class of cube zero has been constructed, and no uniform global Picard bound follows. The missing bridge from a general numerical prime with \(\chi(\mathcal O_E)=1\), \(1\leq E^3\leq5\), to the smooth del Pezzo setting also remains open.
