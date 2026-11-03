# Ten-variable rational section through an ample class

Date: 2026-11-01. Status: a new reduction assembling the retained core hypotheses for an auxiliary ten-variable cubic, awaiting independent review. The separate [localized counting theorem](core-localized-count.md) and [rank consequence](core-localized-rank.md) use this reduction.

## Result

Let \(Z\) be an accessible canonical core of rank \(n\ge10\), and let

\[
V=N^1(Z)_{\mathbf Q},\qquad F(v)=v^3,\qquad
C=\operatorname{Amp}(Z),\qquad K=\overline C.
\]

Fix a rational ample class \(e\), choose any rational subspace \(W\subset V\) of dimension ten containing \(e\), and put

\[
f=F|_W,\qquad C_W=C\cap W_{\mathbf R},\qquad
Y_W=\{f=0\}\subset\mathbf P(W).
\tag{1}
\]

The auxiliary cubic \(f\) has all of the following properties.

* Its ample slice \(C_W\) is a full connected component of \(\{f>0\}\). Its closure is a pointed convex cone, and its nonzero boundary contains no rational vector.
* It is geometrically integral and nonconical. It has no rational singular point and contains no rational projective line.
* It is GIT-semistable and good in Davenport's arithmetic sense.
* Its projective Gauss map is birational; its Hessian is nonsingular on a dense open subset of \(Y_W\), including points on every smooth real open boundary patch.
* Its singular-hyperplane loci satisfy exactly the ten-variable bounds
  \[
  \dim\operatorname{Sing}Y_W\le4,\quad
  \dim B_4\le3,\quad\dim B_5\le2,\quad B_6=\varnothing,
  \quad B_4(\mathbf Q)\text{ finite},\quad B_5(\mathbf Q)=\varnothing.
  \tag{2}
  \]
* Its Fourier zero-count error has the second-moment bound of [core-binary-fiber.md](core-binary-fiber.md) on every fixed rational codimension-two frequency space. Its ordinary dual contribution has the conditional cube-free transfer of [core-dual-count.md](core-dual-count.md).

Thus it is enough to establish the required local rational approximation theorem in exactly ten variables for this inherited package. There is no need to obtain an asymptotic uniformly over all ranks from ten to fourteen, or to realize \(W\) as the divisor space of another variety.

## Cone and rational zero

Write \(\Phi\) for the symmetric polarization of \(F\), and put \(q_e(u,v)=\Phi(e,u,v)\). The [rational-section argument](core-null-line.md#retained-interface-and-rational-section) already proves

\[
\overline{C_W}=K\cap W_{\mathbf R},\qquad
\partial_{W_{\mathbf R}}C_W\subset\partial C,
\tag{3}
\]

and that \(C_W\) is the complete positive component through \(e\). The restriction of \(q_e\) to \(W\) has signature \((1,9)\): split off the positive vector \(e\), and use the negative-definite primitive hyperplane in \(V_{\mathbf R}\). In particular the Hessian of \(f\) at \(e\) is nonsingular. A constant cone direction would belong to its kernel, so \(Y_W\) is nonconical.

The factor-sector argument recorded in that same section makes every ample-containing rational section of dimension at least five geometrically integral. Alternatively, in the present dimension this follows from the no-rational-line condition: a rational linear factor gives a rational hyperplane contained in the zero locus, while a rationally irreducible but geometrically reducible cubic is a product of three conjugate linear factors, whose common rational kernel has codimension at most three and contains a rational projective line.

The [null-line theorem](core-null-line.md#result) excludes a rational projective line in the original cubic, hence also in its section. It also gives, for every nonzero rational zero \(u\in W\),

\[
q_e(u,u)<0.
\tag{4}
\]

A rational singular point of \(Y_W\) would satisfy \(q_e(u,u)=0\), because \(e\in W\); therefore no such point exists.

## Semistability and goodness

There is a short semistability proof in the present range. Suppose that \(f\) is unstable. The rational Hilbert–Mumford statement fixed in [core-cubic-semistability.md](core-cubic-semistability.md#weight-reduction) gives rational coordinates with weights such that every occurring monomial has nonnegative weight, but the sum of the weights is negative.

The negative-weight coordinate subspace is rational and null. The no-rational-line condition makes it one-dimensional. Write its coordinate as \(x\), with weight \(-a<0\); all other weights \(b_i\) are nonnegative and obey

\[
\sum_i b_i<a.
\tag{5}
\]

Neither \(x^3\) nor any term \(x^2y_i\) can occur: the latter would require \(b_i\ge2a\), contrary to (5). If \(u\) is the rational coordinate vector on the \(x\)-axis, then \(f(u)=0\) and \(\Phi(u,u,W)=0\). In particular \(q_e(u,u)=0\), contradicting (4). This proves semistability without imposing any geometric interpretation on the section.

The [full-tangent-space proof of goodness](core-null-line.md#full-tangent-space-and-hessian-rank) uses only the two properties just retained: the absence of a rational two-dimensional null subspace, and (4). Apply that proof to the reduced Hessian rank loci of \(f\) inside \(W\). At each rational point of exact rank \(r\), their full tangent dimension is at most \(r\). Rational linear Noether normalization of the union of the components of dimension at most \(r\) then gives

\[
\#\{u\in\mathbf Z^{10}:|u|\le B,\ \operatorname{rank}\operatorname{Hess}f(u)=r\}
\ll_f B^r.
\tag{6}
\]

Coordinates and denominators are fixed once and for all. No uniformity over choices of \(W\) is needed.

## Gauss map and real support

The ordinary [BBGW existence theorem](https://arxiv.org/html/2610.08226v2#S1) gives a rational point on \(Y_W\). It is smooth by (4). Geometric integrality and nonconicality now give unirationality, hence Zariski density of rational points, by the precise Kollár input fixed in [core-gauss-map.md](core-gauss-map.md#rational-point-and-zariski-density).

The remainder of that note's Gauss-map proof uses only these properties and the absence of a rational line. It therefore applies to \(Y_W\): a positive-dimensional generic Gauss fiber at a rational general point would descend to a rational linear space on the cubic. The Gauss map must instead be birational, and its differential has kernel equal to the full affine Hessian kernel. Consequently

\[
\det\operatorname{Hess}f|_{Y_W}\not\equiv0.
\tag{7}
\]

The full-dimensional pointed cone \(\overline{C_W}\) has a boundary of real dimension nine. The affine singular locus of a geometrically integral cubic has dimension at most eight, so some nonzero boundary point is smooth. Near that point, the positive side of the smooth zero sheet belongs to the full component \(C_W\), and the zero sheet lies in the actual boundary. A smooth real open patch is Zariski dense. It therefore meets the full-Hessian-rank locus in (7) and every other specified nonempty Zariski-open subset.

In particular one may choose a smooth nonzero real zero \(x_0\) and a sufficiently small fixed real neighborhood \(\mathcal B\) such that

\[
\det\operatorname{Hess}f(x_0)\ne0,
\qquad
\mathcal B\cap\{f=0\}\subset\partial C_W\setminus\{0\}.
\tag{8}
\]

A rational zero in \(\mathcal B\) would violate (3). A localized asymptotic with positive leading constant and nonnegative weight supported in \(\mathcal B\) would therefore rule out the original core of rank at least ten.

## Remaining arithmetic interface

Semistability and the no-rational-line theorem allow [core-restricted-cubic.md](core-restricted-cubic.md) to supply (2), including its arbitrary rational restriction step. Geometric integrality and nonconicality, together with the nonzero restriction to every rational binary plane, allow [core-binary-fiber.md](core-binary-fiber.md) to supply the fixed-space second moment. The birational Gauss map supplies the geometrically integral dual hypersurface needed by [core-dual-count.md](core-dual-count.md).

These inherited inputs enter the separate [frequency-stratification transfer](core-frequency-stratification.md), which supplies the complete prime and prime-square partition and the unchanged weighted cube-free bound. The [localized counting assembly](core-localized-count.md) supplies the mixed-modulus argument and positive local main term. Their combination turns (8) into the contradiction recorded in [core-localized-rank.md](core-localized-rank.md), giving rank at most nine for accessible cores. Neither a universal ample Cartier degree bound nor deformation finiteness follows.
