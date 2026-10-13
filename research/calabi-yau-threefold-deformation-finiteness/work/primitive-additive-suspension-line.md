# A finite-energy metric on the additive suspension would have no line

Date: 2026-10-14. Status: author derivation, awaiting independent review. This note records a completed reduction; it does not establish existence or nonexistence of a complete metric.

Continuation: under quartic lower volume growth, the [four-note end analysis and parallel-form theorem](primitive-additive-suspension-parallel-form.md) now force a global parallel period form. Combined with the theorem here, they exclude every complete finite-energy Ricci-flat Kähler metric with that growth on the nontrivial additive suspension. The extra growth condition is used in that continuation, not in the no-line theorem below.

## Statement

Let \(m\ge2\), let \(\Lambda\subset\mathbf C\) be a rank-two lattice, and let \(t\in\mathbf C^*\). Set

\[
Y_m=\{(x,y,z)\in\mathbf C^3:xy=z^m-1\},
\qquad
V=x^{m-1}\bigl(x\partial_z+mz^{m-1}\partial_y\bigr),
\qquad
\phi_s=\exp(sV).
\]

Consider the complex threefold

\[
Z_t=(Y_m\times\mathbf C_w)/\Lambda,
\qquad
T_\lambda(p,w)=\bigl(\phi_{t\overline\lambda}(p),w+\lambda\bigr).
\tag{1}
\]

The action is free and properly discontinuous. The surface \(Y_m\) is the simply connected \(A_{m-1}\) Milnor fiber, with \(b_2(Y_m)=m-1\). Thus \(Y_m\times\mathbf C\) is the universal cover of \(Z_t\), and \(\pi_1(Z_t)=\Lambda\cong\mathbf Z^2\).

**Proposition.** If \(g\) is a complete Ricci-flat Kähler metric on \(Z_t\) satisfying

\[
\int_{Z_t}|\mathrm{Rm}_g|^2\,dV_g<\infty,
\tag{2}
\]

then its universal Riemannian cover contains no line. In particular, its universal cover has no nonzero Euclidean de Rham factor.

A line means a complete geodesic minimizing between every pair of its points. The proposition uses neither a volume-growth hypothesis nor a prescribed Kähler class. It applies to the cases \(m\in\{2,3,4,6\}\) in [the elliptic persistence construction](primitive-elliptic-persistence-obstruction.md).

For the finite étale quotient \(U_t\) in that construction, any complete Ricci-flat Kähler metric with finite curvature energy lifts to one on \(Z_t\): completeness is preserved, and the energy is multiplied by the finite covering degree. The same conclusion therefore holds for its universal cover.

## Complex-geometric input

The additive flow is

\[
x\longmapsto x,
\qquad
z\longmapsto z+s x^m,
\qquad
y\longmapsto y+\frac{(z+s x^m)^m-z^m}{x}.
\tag{3}
\]

It fixes each of the \(m\) affine lines \(\{x=0,z^m=1\}\) pointwise. Their suspensions are divisors \(\mathbf A^1\times E\), where \(E=\mathbf C/\Lambda\). Write \(C_{j,y}\cong E\) for an elliptic slice of one such divisor.

Every compact irreducible curve of \(Z_t\) is one of these slices. Here is the obstruction needed below. The global holomorphic function \(x\) is constant on a compact curve. For \(x=c\ne0\), the locus \(\{x=c\}\) is the additive affine-line torsor over \(E\) with transition

\[
z\longmapsto z+t\overline\lambda c^m.
\]

Its class in \(H^1(E,\mathcal O_E)\) is nonzero. Indeed, an entire function with increments \(t\overline\lambda c^m\) would have constant derivative, which would require one complex multiple of \(\lambda\) to equal \(t\overline\lambda c^m\) for both lattice generators. A compact curve in this torsor would give, after normalization, a finite surjective map to \(E\) trivializing the pulled-back torsor. Pullback on \(H^1(\mathcal O)\) is injective because trace composed with pullback is multiplication by the nonzero degree. This is impossible. For \(x=0\), compact curves in \(\mathbf A^1\times E\) are exactly its elliptic slices.

Their normal bundles are also explicit. Near a fixed line with \(z=z_j\), use \((x,y)\) as surface coordinates and write

\[
V=x^{m-1}\bigl(c_j+O(x)\bigr)\partial_y,
\qquad c_j=mz_j^{m-1}\ne0.
\tag{4}
\]

For \(m=2\), the normal transition is the nontrivial unipotent matrix

\[
\begin{pmatrix}
1&0\\
2z_jt\overline\lambda&1
\end{pmatrix}.
\]

Thus \(N_{C_{j,y}/Z_t}\) is the nonsplit extension \(F_2\) of \(\mathcal O_E\) by \(\mathcal O_E\). For \(m\ge3\), the differential of the flow is the identity along the fixed line, and

\[
N_{C_{j,y}/Z_t}\cong\mathcal O_E^2.
\tag{5}
\]

These facts are compatible with the failure of a covering family: triviality of this normal bundle does not remove the higher-order obstruction in the suspension.

## Holomorphic function

**Lemma.** Every global holomorphic function on \(Z_t\) is \(F(x)\) for an entire function \(F\) on \(\mathbf C\).

Lift a function to a deck-invariant holomorphic function on \(Y_m\times\mathbf C\). Near a fixed line, expand it in the transverse coordinate:

\[
f(x,y,w)=\sum_{k\ge0}f_k(y,w)x^k.
\]

The coefficients are holomorphic for every \(y,w\in\mathbf C\); the radius of the transverse expansion need not be uniform. Put \(r=m-1\ge1\). Assume inductively that the coefficients below order \(k\) are constant in \(y,w\). The coefficient of order \(k\) in deck invariance gives

\[
f_k(y,w+\lambda)=f_k(y,w).
\]

An entire elliptic function is constant, so \(f_k\) is independent of \(w\). At order \(k+r\), equation (4) gives

\[
f_{k+r}(y,w+\lambda)-f_{k+r}(y,w)
=-c_jt\overline\lambda\,\partial_yf_k(y).
\tag{6}
\]

Terms from lower coefficients vanish by induction; terms from higher coefficients enter at higher order. Differentiating (6) in \(w\) shows that \(\partial_wf_{k+r}\) is entire and elliptic, hence constant in \(w\). Its increments are therefore a multiple of \(\lambda\). Since \(\lambda\mapsto\overline\lambda\) is not complex proportional to \(\lambda\) on the rank-two lattice, (6) forces \(\partial_yf_k=0\). This proves the induction.

Consequently \(\partial_wf=Vf=0\) near the fixed divisor, and hence everywhere by analytic continuation. On \(x\ne0\), the additive orbits are the connected fibers of \(x:Y_m\to\mathbf C\), so \(f=F(x)\) with \(F\) holomorphic on \(\mathbf C^*\). Its expansion along any fixed line extends it through \(x=0\). This proves the lemma.

**Corollary.** Every closed holomorphic one-form on \(Z_t\) has the form

\[
\alpha=a\,dw+dF(x),
\qquad a\in\mathbf C,
\quad F\in\mathcal O(\mathbf C).
\tag{7}
\]

The pullback of \(\alpha\) to the simply connected universal cover has a holomorphic primitive \(A\). Restricting \(\alpha\) to one elliptic slice shows that its periods on \(\pi_1(Z_t)=\Lambda\) are \(a\lambda\). Thus \(A-aw\) is deck invariant. Apply the lemma. Closedness is essential in this corollary; no assertion about arbitrary holomorphic one-forms is needed.

## Parallel one-form obstruction

Assume (2). The metric cannot be flat: a complete simply connected flat universal cover would be \(\mathbf R^6\), whereas \(Y_m\times\mathbf C\) has nonzero second homology.

Suppose that a nonzero parallel holomorphic one-form \(\alpha\) exists on \(Z_t\). It is closed, so (7) applies.

If \(a=0\), its periods vanish. The complete parallel real and imaginary dual vector fields give a global flat \(\mathbf C\)-factor. Equivalently, the universal-cover splitting defined by \(\alpha\) has zero deck translations in this factor, and the deck group acts only on the other factor. Thus \(Z_t\) itself is a metric product with \(\mathbf C\). Its curvature is independent of the flat coordinate, so Tonelli's theorem gives infinite curvature energy unless the other factor is flat. The latter would make \(g\) flat, which was excluded.

Suppose instead that \(a\ne0\), and put

\[
W=w+F(x)/a
\]

on the universal cover. Its differential is parallel, and its periods are exactly \(\Lambda\). Completeness gives a holomorphic isometric product

\[
\widetilde Z_t=N\times\mathbf C_W,
\qquad
T_\lambda=(\psi_\lambda,W+\lambda).
\tag{8}
\]

The fiber \(N=\{W=0\}\) is the graph \(w=-F(x)/a\), so it is biholomorphic to \(Y_m\), in particular Stein and simply connected. The product identification in (8) is the parallel-flow identification; it need not agree with the original coordinate trivialization. No assertion that \(\psi_\lambda=\phi_{t\overline\lambda}\) is made.

The flat \(W\)-plane has a full rank-two translation lattice. A fundamental parallelogram in that plane therefore gives

\[
\int_{Z_t}|\mathrm{Rm}_g|^2\,dV_g
=\operatorname{Area}(\mathbf C_W/\Lambda)
\int_N|\mathrm{Rm}_{g_N}|^2\,dV_{g_N}.
\tag{9}
\]

The second integral is finite and nonzero. This calculation does not require the action of \(\psi(\Lambda)\) on \(N\) to be proper or discrete; it uses the proper translation action on the flat factor.

The isometry group of \(N\) is compact. To prove this, let

\[
d\mu=|\mathrm{Rm}_{g_N}|^2\,dV_{g_N}
\]

and choose a compact set \(K\subset N\) with \(\mu(K)>\mu(N)/2\). Every isometry \(\sigma\) preserves \(\mu\), so \(K\cap\sigma K\ne\varnothing\). For a fixed \(o\in K\), this bounds \(d(o,\sigma o)\) by \(2\operatorname{diam}K\). Completeness makes closed bounded subsets compact, and the isometry action on a complete Riemannian manifold is proper. Hence the entire isometry group is compact.

Let \(G\) be the compact closure of the holomorphic monodromy group \(\psi(\Lambda)\). Average a smooth strictly plurisubharmonic exhaustion of the Stein manifold \(N\) over \(G\). The result is still a smooth strictly plurisubharmonic exhaustion and is \(G\)-invariant. As a function independent of \(W\), it descends through (8). Its complex Hessian is positive in the \(N\)-direction and zero in the flat direction.

Restriction to any compact holomorphic curve is subharmonic and therefore constant. Consequently every compact holomorphic curve is horizontal for (8). In particular, a surviving elliptic slice \(C_{j,y}\) is horizontal. The map

\[
W\bmod\Lambda:C_{j,y}\longrightarrow E
\]

is translation by the constant \(F(0)/a\), so it has degree one. Its lift is consequently \(\{n\}\times\mathbf C_W\), where \(n\) is fixed by **every** \(\psi_\lambda\), not merely by a finite-index subgroup. Its normal bundle is the unitary flat bundle associated with

\[
\lambda\longmapsto d\psi_\lambda|_n\in U(T_nN).
\tag{10}
\]

For \(m=2\), this contradicts the nonsplit bundle \(F_2\). A holomorphic section of a unitary flat bundle over the compact elliptic curve is parallel by the integrated Bochner identity. Thus its trivial line subbundle has a parallel orthogonal complement, and an extension of \(\mathcal O_E\) by \(\mathcal O_E\) with unitary flat structure splits.

For \(m\ge3\), the normal bundle is holomorphically trivial. A holomorphic frame of this unitary flat bundle is parallel by the same identity. Hence the representation (10) is trivial on the entire lattice. Each \(\psi_\lambda\) fixes \(n\) and has identity derivative there, so it is the identity isometry of the connected manifold \(N\). Equation (8) then gives a holomorphic product \(N\times E\), with compact elliptic curves through every point. This contradicts the confinement of compact curves to \(\{x=0\}\).

Both cases are impossible. Thus \(Z_t\) has no nonzero global parallel holomorphic one-form under the metric assumptions.

## Universal-cover line obstruction

Suppose now that the universal Riemannian cover contains a line. By the Cheeger–Gromoll splitting theorem it has a parallel real line factor; the parallel Kähler complex structure supplies a second independent parallel direction. See [Dai's Ricci-curvature notes, Theorem 2.1.5 and its splitting applications](https://web.math.ucsb.edu/~dai/Ricci-book.pdf).

The maximal Euclidean factor is complex. It cannot have complex dimension at least two: the remaining factor then has real dimension at most two and is Ricci-flat, hence flat, making the entire universal cover flat. Therefore the maximal product decomposition is

\[
\widetilde Z_t=N^4\times\mathbf C,
\tag{11}
\]

with \(N\) nonflat. Every deck transformation preserves the maximal flat factor and acts as

\[
\gamma(n,z)=\bigl(\psi_\gamma(n),a_\gamma z+b_\gamma\bigr),
\qquad |a_\gamma|=1.
\tag{12}
\]

If all \(a_\gamma=1\), the parallel form \(dz\) descends to \(Z_t\), contradicting the preceding obstruction.

Otherwise choose \(\gamma\) with \(a_\gamma\ne1\). Since the deck group is abelian, all its affine actions on \(\mathbf C\) preserve the unique fixed point of this rotation. After translating the coordinate, their common fixed point is \(z=0\), so every \(b_\gamma=0\).

In this case the projected action on \(N\) is free and proper. A projected fixed point would give a deck fixed point in \(N\times\{0\}\). Likewise, if infinitely many projected deck transformations moved a compact set into itself, the same would hold for its product with \(\{0\}\), contradicting proper discontinuity upstairs. Equivalently, a bounded-displacement infinite sequence at a fixed point of \(N\) would violate properness of the full deck action on \(N\times\{0\}\).

Thus \(B=N/\Lambda\) is a Riemannian manifold, and the quotient of (11) is a flat complex line bundle over \(B\). Its fibers are full copies of \(\mathbf C\), each with infinite Euclidean area; the rotational monodromy does not quotient the fibers by a lattice. Locally its metric is the product metric, and its curvature is pulled back from \(B\). Since \(N\) is nonflat, some relatively compact open set in \(B\) has positive curvature energy. Integration over that set and the whole flat fiber gives infinite total curvature energy by Tonelli's theorem. This contradicts (2).

Every possible deck action in (12) is therefore excluded. The universal cover contains no line, proving the proposition.

## Remaining gap

The proposition is an obstruction to a splitting construction, not a nonexistence theorem for complete Ricci-flat metrics. A line-producing theorem for this suspension under finite curvature energy and quartic volume growth would imply nonexistence immediately. Such a theorem has not been established here.

The compact elliptic slices do not currently supply the missing line. Their lifted planes have periodic induced metrics, but a geodesic minimizing in such a plane need not minimize in the ambient universal cover. Ambient minimizing segments between distant deck translates may escape every fixed neighborhood of the lifted plane.

If their Kähler areas equal a fixed \(h\), their common conformal modulus gives uniformly short representatives of both lattice generators at suitable points on each slice. In coordinates \(E=\mathbf C/(\mathbf Z+\tau\mathbf Z)\), write the induced metric as \(f(s,u)|ds+\tau du|^2\). Fubini and Cauchy–Schwarz select a horizontal and a vertical coordinate circle with lengths bounded by

\[
\sqrt{h/\operatorname{Im}\tau}
\quad\text{and}\quad
|\tau|\sqrt{h/\operatorname{Im}\tau},
\]

respectively. They intersect, so both bounds hold for generator loops based at one point. This supplies bounds at selected points escaping along the fixed divisor; it supplies neither globally bounded deck displacement nor ambient minimizing axes.

Every fundamental-group class can also be represented arbitrarily far out inside the closed divisor \(\mathbf A^1\times E\): choose the elliptic slice with its affine coordinate outside the projection of a given compact set. Thus these compact curves do not provide a class trapped in a compact region. The failure-of-loops-to-infinity mechanism in [Sormani, *On Loops Representing Elements of the Fundamental Group of a Complete Manifold with Nonnegative Ricci Curvature*](https://arxiv.org/abs/math/9904096) is not established by their presence.

No pointwise curvature decay, holonomy decay, or asymptotic torus fibration is inferred from (2). For comparison, [Niikura, *Complete Ricci flat Torus fibrations over ALE spaces*](https://arxiv.org/abs/1312.7404) assumes curvature and holonomy decay in its asymptotic-fibration result. Importing those hypotheses would change the unresolved problem.
