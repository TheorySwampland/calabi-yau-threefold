# A small escape from a lifted degree-five pencil

Batch-thirty-six closure: [the persistent-point obstruction](persistent-point-curve-obstruction.md) proves that the full-rank nonprimitive rank-four curve target has no projective smoothing. More generally this holds for every crepant partial model over the fixed degree-five point target whose fibre there has dimension at most one. It does not exclude factors retaining the discrepancy-zero divisor or prove a global compact-big escape.

Date: 2026-10-16. Status: new deduction from the completed degree-five restriction criterion and the nodal-coloop theorem; pending independent mathematical review. The new mechanism is a four-curve small contraction supplied by a lifted conic pencil. It applies to a smooth degree-five del Pezzo exceptional surface, not to an arbitrary prime with the same Euler characteristic and cube.

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold, and let

\[
f:X\longrightarrow Y
\]

be a projective crepant contraction. Suppose its exceptional locus is the disjoint union of a smooth degree-five del Pezzo surface \(E\), contracted to a point, and \(N\) ordinary \((-1,-1)\)-curves \(C_j\), contracted to distinct other points. Assume that \(Y\) has no other singularities.

Retain the restriction map from the [degree-five pencil criterion](degree-five-global-pencil-obstruction.md):

\[
V=H^2(E,\mathbb Q)\oplus\mathbb Q^N,\qquad
W=\operatorname{im}\left[
H^2(X,\mathbb Q)\longrightarrow V
\right],
\]

where a divisor maps to its restriction to \(E\) and its degrees on the \(C_j\). Put

\[
r=\dim W=\rho(X/Y),\qquad
\delta=5+N-r.
\tag{1}
\]

**Escape theorem.** If \(\delta>0\), there is a projective factor

\[
X\longrightarrow Z\longrightarrow Y
\]

whose target has a projective Calabi–Yau smoothing \(Z\rightsquigarrow X_{\mathrm{new}}\), with

\[
\boxed{
h^{2,1}(X_{\mathrm{new}})-h^{2,1}(X)=\delta>0.
}
\tag{2}
\]

There are two constructions. If none of the five conic-pencil vectors \((F_i,0)\) lies in \(W\), the factor contracts \(E\) to its point and retains precisely the appropriate nodes. This is the preceding restriction criterion after removing nodal coloops. If a pencil vector does lie in \(W\), a new small contraction replaces the surface contraction and gives the same gain (2).

Consequently, absence of an actual transition through these factors forces

\[
\boxed{W=H^2(E,\mathbb Q)\oplus\mathbb Q^N.}
\tag{3}
\]

In this residual case, all \(N\) nodes are coloops relative to the surface. They can be omitted from the contracted set, leaving a projective point contraction of \(E\) of relative Picard number exactly five. This is a relative-rank conclusion, not a bound on \(\rho(X)\).

The proof of the new small branch follows. No new assertion about the completed local discriminant or boundary-period argument is needed.

## Four disjoint section curves

Write

\[
E=\operatorname{Bl}_{p_1,\ldots,p_4}\mathbf P^2,\qquad
K_E=-3H+e_1+\cdots+e_4.
\]

By the symmetry among the five conic pencils, consider

\[
F=H-e_1.
\]

Its three reducible fibres are

\[
e_j+(H-e_1-e_j),\qquad j=2,3,4.
\tag{4}
\]

There are also four pairwise disjoint \((-1)\)-sections:

\[
S_0=e_1,\quad
S_1=H-e_2-e_3,\quad
S_2=H-e_2-e_4,\quad
S_3=H-e_3-e_4.
\tag{5}
\]

The complementary divisor

\[
A_E=-K_E-F=2H-e_2-e_3-e_4
\tag{6}
\]

is nef and has square one. Its complete linear system contracts exactly the four curves in (5) and maps \(E\) birationally onto \(\mathbf P^2\). This is also immediate from the quadratic plane transformation based at \(p_2,p_3,p_4\). The remaining six \((-1)\)-curves have degree one against \(A_E\).

In particular,

\[
\ker\left[
H^2(E,\mathbb Q)\longrightarrow\mathbb Q^4,\quad
D\longmapsto(DS_0,\ldots,DS_3)
\right]=\mathbb Q A_E.
\tag{7}
\]

Indeed, the four disjoint section classes are linearly independent, and \(A_E\) is orthogonal to them. Notice that the pencil itself contracts the six intersecting fibre components in (4). The new divisor (6) instead contracts the four disjoint sections; these give ordinary nodes.

## Projective small contraction

Suppose that \((F,0)\in W\). Choose a rational divisor \(B\) on \(X\) with

\[
B|_E=F,\qquad BC_j=0.
\]

The divisor

\[
L=-E-B
\tag{8}
\]

then satisfies

\[
L|_E=A_E,\qquad LC_j=0.
\]

It is nef relative to \(f\). After clearing denominators, relative base-point-freeness applies: \(f\) is birational, so the needed relative bigness is automatic. Adding a sufficiently positive pullback of an ample divisor on \(Y\) gives a global projective factor

\[
h:X\longrightarrow Z_0\longrightarrow Y.
\tag{9}
\]

Its contracted curves are exactly

\[
S_0,S_1,S_2,S_3,C_1,\ldots,C_N.
\tag{10}
\]

All are disjoint. For a section \(S_a\), the normal-bundle sequence is

\[
0\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow N_{S_a/X}
\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow0,
\]

and the extension splits because \(H^1(\mathbf P^1,\mathcal O)=0\). Hence these are ordinary \((-1,-1)\)-curves. The target \(Z_0\) has precisely \(N+4\) ordinary double points and is smooth elsewhere. In particular, this is a small projective contraction of a smooth threefold, even though its construction used a divisor that was exceptional for \(f\).

## Exact relation count

The curve-class rank in (10) is the rank of the composite map

\[
H^2(X,\mathbb Q)\longrightarrow W
\longrightarrow\mathbb Q^{4+N},
\]

where the last map evaluates the surface component on the \(S_a\) and retains the nodal coordinates. By (7), its kernel on \(V\) is exactly

\[
\mathbb Q(A_E,0).
\]

This line belongs to \(W\), because both \((K_E,0)\) and \((F,0)\) belong to \(W\). Therefore

\[
\operatorname{rank}\langle[S_a],[C_j]\rangle=r-1,
\qquad
(N+4)-(r-1)=\delta.
\tag{11}
\]

Thus every failure of surjectivity of the original restriction map becomes an actual linear relation among the exceptional curves of a nodal contraction.

Apply the [maximal smoothable nodal factor construction](nodal-coloop-flop-obstruction.md), based on [Namikawa's nodal smoothing criterion, Theorem 2.5](https://archive.mpim-bonn.mpg.de/3412/1/preprint_1995_6.pdf). Delete precisely those node curves that are coloops. If \(k\) curves are deleted, the retained contraction has

\[
n=N+4-k,\qquad
q=r-1-k,\qquad
n-q=\delta.
\tag{12}
\]

When \(\delta>0\), a nonempty retained set remains. Its relation space has a vector nonzero at every retained coordinate, so its projective nodal target is smoothable. The usual conifold-transition formula gives

\[
\Delta h^{1,1}=-q,\qquad
\Delta h^{2,1}=n-q=\delta.
\]

This proves (2) in the lifted-pencil case. The factor after removing coloops is still a factor of \(f\); the construction requires no preliminary flop.

If no pencil lifts, the preceding degree-five criterion supplies a smoothable factor after deleting the original nodal coloops. Deleting \(k\) such nodes replaces \((N,r)\) by \((N-k,r-k)\), leaving \(5+N-r=\delta\) unchanged. Its Hodge formula therefore gives exactly the same gain. Together the two branches prove the escape theorem.

## The maximal-rank residual

Suppose now that (3) holds. Numerically, the exceptional curve cone splits as

\[
\overline{\operatorname{NE}}(X/Y)
\cong
\overline{\operatorname{NE}}(E)\oplus
\mathbb R_{\geq0}^{\,N}.
\tag{13}
\]

Here the map from \(N_1(E)\) is injective, and the nodal classes are independent of that whole image and of one another. In particular, every \(C_j\) is a coloop relative to \(E\).

Choose a divisor restricting to zero on \(E\) and positively on each \(C_j\). Relative semiampleness gives

\[
X\longrightarrow Y_E\longrightarrow Y
\]

contracting just \(E\), with

\[
\rho(X/Y_E)=5,\qquad \rho(Y_E)=\rho(X)-5.
\tag{14}
\]

If the original \(Y\) has Picard number one, then

\[
\rho(X)=N+6,\qquad \rho(Y_E)=N+1.
\tag{15}
\]

The possibly unbounded number \(N\) has therefore not disappeared from the global problem.

Every small factor of \(f\) on this original model is an independent nodal contraction. To see this, its nef restriction to \(E\) either vanishes on no curve or contracts a disjoint collection of \((-1)\)-curves. A square-zero nef restriction would contract the whole surface onto a curve and would not be a small morphism. The disjoint surface curves are independent in \(N_1(E)\), and (13) makes them independent of the additional nodes. Thus the new escape theorem is sharp as a statement about small factors on the original model.

The four section curves may be flopped projectively in the maximal-rank case. They become four exterior ordinary curves meeting the strict transform

\[
E^+\cong\mathbf P^2
\]

at four points in general position. Numerically,

\[
(E^+)^3=5+4=9,\qquad
c_2(X^+)E^+=2-8=-6.
\tag{16}
\]

Over \(Y\), the cone is then generated by the line class in \(E^+\), those four exterior curve classes, and the \(N\) old nodal classes; these \(N+5\) classes are independent. The line ray gives a primitive contraction of the \(\mathbf P^2\). This is one of the familiar nonsmoothable primitive type-II cases. The original contraction of the degree-five surface, of relative rank five, was not primitive.

## What happens to the type-III factor

The lifted pencil still gives an actual contraction of \(E\) onto \(\mathbf P^1\). In the maximal-rank case, the other nodes can be left uncontracted. The six fibre components in (4) span a four-dimensional curve space: the only displayed pairwise-sum constraints identify their three sums with the general fibre class. Consequently this curve contraction has relative Picard number four, not one.

Select one component from each of its three reducible fibres. These three curves are disjoint. A blowdown on \(E\) and a divisor lifting its supporting nef class give a projective small contraction of exactly these curves on \(X\). Flop them. The strict transform \(E'\) is the surface obtained by blowing down the three selected components, so

\[
(E')^3=8,\qquad
E'\cong\mathbf F_0\ \text{or}\ \mathbf F_1.
\tag{17}
\]

The conic pencil becomes a smooth ruling on \(E'\). Each remaining component in a formerly reducible fibre becomes the whole smooth fibre; the three flopped curves lie outside \(E'\) and meet it over the three former special points.

The surface part of the vertical curve space has successively dropped from dimensions four to three, two, and one. The full relative rank over the original curve target stays four, because each removed surface direction is replaced by an exterior flopped curve. On the last model, the ruling class is an extremal ray, and it gives a primitive type-III contraction of \(E'\). It is the rational smooth-ruled case of cube eight, which is nonsmoothable by the [completed rational-scroll calculation](elliptic-scroll-smoothing-neutrality.md).

Thus simply resolving the three reducible fibres until the contraction becomes primitive does not produce a positive transition. It ends in the nonsmoothable degree-eight case. Nor does nonsmoothability of that primitive partial model by itself prove nonsmoothability of the original rank-four curve target: a deformation of the latter need not lift through the intervening partial resolution.

This distinction is why the four-section small contraction is the useful new mechanism. Before maximal rank is reached, it produces an actual positive transition immediately. At maximal rank, the obvious primitive type-III route supplies no further escape.

## Realization and remaining problem

The maximal-rank surface block is realized by Gross's smooth Weierstrass example over a degree-five del Pezzo base, discussed in [the strict Chern note](strict-chern-exceptional-prime.md) and [Gross, Example 4.1](https://arxiv.org/pdf/alg-geom/9506022#page=31). The section restricts to the base identically, so restriction onto its Picard group is surjective. Its point contraction has relative Picard number five and is globally nonsmoothable. The example is fibered and also realizes the four-section flop to a \(\mathbf P^2\) model.

It remains a genuine obstruction to extracting a transition solely from the local degree-five surface and the fixed point target. It is not a counterexample to escape under the hypothesis that every nonzero movable class is big.

For a Chern-selected contraction satisfying the surface and node hypotheses above, the unresolved pencil alternative is now reduced to the explicit maximal-rank configuration (13)–(15). Any restriction rank defect gives the positive gain (2). What remains is to exclude or escape from the rank-five surface block globally, or to control a smoothing of its nonprimitive curve factor. None of the divisors constructed here is forced to have volume zero: each supporting divisor is made big by adding a pullback from \(Y\).

Finally, this result does not bridge a possibly singular or nonnormal point-exceptional prime with \(\chi(\mathcal O_E)=1\) and \(1\leq E^3\leq5\) to the smooth del Pezzo setting. That surface-classification issue remains separate.
