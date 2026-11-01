# Meromorphic data and critical projective energy

Date: 2026-11-01. Status: a critical-energy extension criterion and an explicit lower-energy obstruction, awaiting independent review. No general meromorphic field or energy bound is produced.

## Result

A projective map on the regular locus need not be assumed continuous at the metric singular set if its derivative has finite strong critical energy. The harmonic-map equation improves that critical integrability locally, after which a metric Morrey argument supplies continuity. This gives a route from meromorphic data to the global map required by [the full-rank selector](metric-full-rank-map.md).

**Theorem 1.** Let \(Z\) be a compact noncollapsed GH limit of unit-volume Ricci-flat Kähler threefolds with bounded diameter. Let \(U=Z^{\rm reg}\) be its connected smooth Kähler regular locus. Suppose a meromorphic map

\[
G:U\dashrightarrow\mathbf P^N
\]

has complex rank three at some point of its holomorphic locus and satisfies

\[
\int_{U\setminus I(G)}|dG|^6\,d\mu<\infty.
\tag{1}
\]

Then \(G\) extends uniquely to a continuous map \(F:Z\to\mathbf P^N\) that is holomorphic on all of \(U\). The proof first gives local gradient integrability in \(L^{12}\), hence a Hölder extension, and the retained harmonic-coordinate argument then makes it Lipschitz. Consequently the full-rank selector applies, with its stated ordinary Sun–Wang–Zhang dependency. Finite \(L^p\) energy for any \(p>6\) is a special case, since \(Z\) has finite volume.

There is no assumption that \(Z\) already carries an analytic-space structure at its metric singularities. The hypothesis is finite energy of one map on one limit, not a uniform energy bound across all possible limits.

## Capacity and the weak harmonic equation

Write \(S=Z\setminus U\) and \(I=I(G)\). The indeterminacy locus of a meromorphic map from a smooth complex manifold to projective space has complex codimension at least two. Therefore \(I\) has metric Hausdorff dimension at most two, locally on the smooth manifold \(U\), and hence globally by a countable chart cover. The Einstein-limit singular set \(S\) also has Hausdorff dimension at most two. The union \(T=S\cup I\) is closed in \(Z\) and has zero \(2\)-capacity by [the existing cutoff argument](metric-projective-limit.md#bounded-holomorphic-functions-become-lipschitz).

Choose a smooth isometric embedding \(j:\mathbf P^N\hookrightarrow\mathbf R^M\), and put \(g=j\circ G\). Every scalar component \(g^a\) is bounded on \(Z\setminus T\), and (1) gives \(|\nabla g|\in L^6\), in particular \(L^2\). Let \(\chi_k\) vanish near \(T\), tend to one away from it, and satisfy \(\|d\chi_k\|_2\to0\). The functions \(\chi_k g^a\), extended by zero near \(T\), converge in \(W^{1,2}(Z)\):

\[
d(\chi_k g^a)=\chi_kdg^a+g^a\,d\chi_k,
\]

where the second term tends to zero in \(L^2\), while the first converges to \(dg^a\). Thus \(g\) extends as a bounded \(W^{1,2}\) vector-valued function on \(Z\), with its weak gradient still in \(L^6\). This step uses only capacity two; no zero-capacity assertion at exponent six is needed.

A holomorphic map between Kähler manifolds is harmonic. In local holomorphic coordinates its tension has mixed derivatives, which vanish by holomorphicity, and the corresponding mixed target Christoffel symbols vanish. Consequently, on \(Z\setminus T\), the Gauss formula for the isometric embedding gives

\[
\Delta g=\mathcal A(g)(\nabla g,\nabla g),
\qquad |\mathcal A|\le C_N,
\tag{2}
\]

where \(\Delta=\operatorname{div}\nabla\) is nonpositive as an operator on \(L^2\), and \(\mathcal A\) is the second fundamental form with the chosen sign convention. The right side belongs to \(L^3\).

Equation (2) extends weakly over \(T\). Test it with \(\chi_k\varphi\); the additional left-hand term is bounded by \(\|\varphi\|_\infty\|\nabla g\|_2\|d\chi_k\|_2\to0\), and dominated convergence applies to the \(L^3\) right side. Thus no singular measure is added to (2). Only this scalar-component equation is extended; a Bochner inequality for a weak harmonic map on the singular space is not assumed.

## A scalar resolvent estimate

Let \(R=(1-\Delta)^{-1}\) be the scalar resolvent on compact \(Z\). The noncollapsed \(\mathrm{RCD}(0,6)\) structure gives two-sided local volume bounds comparable to \(r^6\). [Jiang–Li–Zhang, *Heat Kernel Bounds on Metric Measure Spaces and Some Applications*, arXiv:1407.5289v2, Corollary 1.1, equation (1.2)](https://arxiv.org/pdf/1407.5289v2#page=2), gives a Gaussian gradient bound for the scalar heat kernel. Integrating it against \(e^{-t}\), and using the fixed total volume for the large-time part, yields

\[
|\nabla Rf|(x)
\le C\int_Z\bigl(1+d(x,y)^{-5}\bigr)|f(y)|\,d\mu(y).
\tag{3}
\]

For example, the small-time integral is bounded by \(C\int_0^1t^{-7/2}\exp[-d(x,y)^2/(Ct)]\,dt\le C d(x,y)^{-5}\). The weak-gradient version of (3) follows first for bounded data from the heat representation, and then by density.

The fractional-integral estimate on this doubling, six-dimensional volume space gives

\[
\|\nabla Rf\|_{6q/(6-q)}\le C_q\|f\|_q,
\qquad1<q<6.
\tag{4}
\]

One direct proof splits the kernel integral at radius \(r\). The near part is at most \(Cr\,\mathcal Mf(x)\), and Hölder bounds the far part by \(Cr^{1-6/q}\|f\|_q\), with a bounded compact-space remainder. Optimizing \(r\) and using the \(L^q\) bound for the maximal operator proves (4). This is also the unweighted \(\gamma=1/6\) case of [Kairema, *Sharp weighted bounds for fractional integral operators in a space of homogeneous type*, Theorem 3.7](https://arxiv.org/pdf/1202.6587v2#page=7). We use only \(q=3,4\), not an endpoint or a differential-form resolvent estimate.

## The critical drift bootstrap

Fix \(x\in Z\). Since \(|\nabla g|\in L^6\), a sufficiently small ball around \(x\) has arbitrarily small \(L^6\)-norm of this gradient. On that ball rewrite (2) as

\[
-\Delta g=B_0\cdot\nabla g,
\qquad |B_0|\le C_N|\nabla g|,
\]

where \(B_0\) is a matrix of cotangent fields. Extend a restriction of it by zero to obtain \(B\), supported on a small ball. Choose a Lipschitz cutoff \(\eta\), equal to one on a smaller ball, whose support lies where \(B=B_0\), with bounded gradient and bounded weak Laplacian. Such cutoffs are supplied by [Mondino–Naber, Lemma 3.1](https://cvgmt.sns.it/media/doc/paper/2420/RectifiabilityRevised.pdf#page=13).

For \(u=\eta g\), the weak product rule gives

\[
(1-\Delta)u=B\cdot\nabla u+f,
\qquad
f=\eta g-2\langle\nabla\eta,\nabla g\rangle
-g\Delta\eta-B\cdot(g\,d\eta).
\tag{5}
\]

All components of \(f\) belong to \(L^6\): \(g\) is bounded, the cutoff derivatives are bounded, and \(B,\nabla g\in L^6\). Since \(\nabla u\in L^6\), the full right side of (5) belongs to \(L^3\subset L^2\). The compact-space resolvent therefore identifies \(u\) with \(R(B\cdot\nabla u+f)\).

Define \(T_Bv=\nabla R(B\cdot v)\) on vector-valued cotangent fields. Hölder and (4) give

\[
\|T_Bv\|_p\le C_p\|B\|_6\|v\|_p,
\qquad (p,q)=(6,3)\text{ or }(12,4),
\tag{6}
\]

where \(1/q=1/6+1/p\). Choose the supporting ball so small that both operator norms in (6) are less than \(1/2\).

The vector \(h=\nabla Rf\) belongs to \(L^{12}\), since \(f\in L^6\subset L^4\). The Neumann series on \(L^{12}\) gives a solution \(v\in L^{12}\) of \(v=T_Bv+h\). It also belongs to \(L^6\), as the total measure is finite. On the other hand, the existing gradient \(\nabla u\in L^6\) satisfies the same equation by (5). Uniqueness for the contraction on \(L^6\) identifies them. Thus

\[
\nabla g\in L^{12}\text{ on a neighborhood of }x.
\tag{7}
\]

The contraction acts on the already determined measurable coefficient \(B\); no nonlinear existence theorem is being invoked. Absolute continuity of the strong \(L^6\) integral is the input that allows both operator norms to be small.

## Continuous and holomorphic extension

The noncollapsed Ricci-limit space has a doubling measure, a weak \(2\)-Poincaré inequality, and a local lower bound \(\mu(B_r(x))\ge cr^6\). For a scalar coordinate \(g^a\), now with gradient in \(L^{12}\) locally, these properties give

\[
\fint_{B_r(x)}|g^a-g^a_{B_r(x)}|\,d\mu
\le Cr\left(\fint_{B_{\lambda r}(x)}|dg^a|^2\,d\mu\right)^{1/2}
\le C' r^{1/2}\|dg^a\|_{L^{12}(V)},
\tag{8}
\]

where the enlarged balls lie in the neighborhood \(V\) from (7). Hölder gives the last inequality. Doubling bounds differences of averages on successive dyadic balls by the right side of (8); summing the geometric series and comparing neighboring balls gives a local \(1/2\)-Hölder representative. This is the usual metric Morrey argument, whose Poincaré framework is developed in [Hajłasz–Koskela, *Sobolev met Poincaré*](https://www.math.uchicago.edu/~shmuel/QuantCourse%20/Metric%20Space/hajlasz-koskela98sobolev%20met%20poincare.pdf).

These local continuous representatives agree on overlaps because they agree almost everywhere and the measure has full support. Apply this to all coordinates of \(g\). Their continuous extension takes values in the closed subset \(j(\mathbf P^N)\), since it does so on the dense set \(Z\setminus T\). This gives the desired continuous map \(F\).

Near a point of \(I(G)\subset U\), continuity puts the image of a smaller neighborhood in one affine projective chart. Its coordinate functions are bounded and holomorphic off \(I(G)\); the usual removable-singularity theorem extends them holomorphically across \(I(G)\). They agree with the continuous extension. Thus \(F|_U\) is holomorphic and retains rank three at the original full-rank point. The continuous regular-holomorphic map satisfies the hypotheses of the [existing harmonic-coordinate Lipschitz argument](metric-full-rank-map.md#hypothesis-interface), completing the proof. ∎

For a holomorphic map between Kähler manifolds, the positive form \(G^*\Omega\) has trace proportional to \(|dG|^2\), and its norm is comparable to that trace in fixed dimension. Therefore (1) can equivalently be expressed as

\[
G^*\Omega\in L^3.
\tag{9}
\]

This is an integrability condition on the projective curvature of already existing meromorphic data. It is not the assumption that an arbitrary positive integral bundle has been produced.

## Finite lower energy does not remove indeterminacy

Consider the punctured flat Calabi–Yau quotient

\[
V^*=(\mathbf C^3/\mu_3)\setminus\{0\},
\qquad \zeta\cdot(z_1,z_2,z_3)=(\zeta z_1,\zeta z_2,\zeta z_3),
\]

where \(\zeta^3=1\). The action is free away from the vertex and has determinant one. Let \(Q=z_1^3+z_2^3+z_3^3\), and define the invariant projective map

\[
G(z)=[z_1^3:z_2^3:z_3^3:z_1z_2z_3:Q^2].
\tag{10}
\]

The displayed coordinates have no common zero away from the origin, so the map is holomorphic on all of \(V^*\). On \(z_3\ne0\), put \(a=z_1/z_3\), \(b=z_2/z_3\), and \(t=z_3\). Three of its affine coordinates are

\[
a^3,\qquad b^3,\qquad t^3(a^3+b^3+1)^2.
\]

Their Jacobian is nonzero when \(abt(a^3+b^3+1)\ne0\). Thus (10) has generic complex rank three. It nevertheless has no continuous extension at the vertex: approaching on the first and second coordinate axes gives two distinct projective limits.

If \(g\) denotes the five-component homogeneous lift in (10), then for \(0<r=|z|<1\),

\[
c r^3\le|g(z)|\le C r^3,
\qquad |dg(z)|\le C r^2.
\]

The projective differential therefore satisfies \(|dG|\le C/r\). On a fixed open angular set, its leading degree-three projective part has nonzero angular derivative, giving the matching lower bound \(|dG|\ge c/r\). Hence

\[
\int_{0<r<\varepsilon}|dG|^p<\infty
\quad\Longleftrightarrow\quad p<6.
\tag{11}
\]

In particular the map has finite ordinary Dirichlet energy and finite mass of the positive current \(G^*\Omega\), despite its nonremovable indeterminacy. Its derivative belongs to weak \(L^6\), but not strong \(L^6\). Thus the strong critical condition in Theorem 1 cannot simply be replaced by weak critical integrability. The meromorphic affine coordinate ratios also have only fixed, finite pole orders; those orders do not control the projective limit at the vertex.

Even finite projective volume is insufficient in this example. The density of \((G^*\Omega)^3\) is, up to a fixed constant, the sum of squared four-by-four minors of \((g,\partial_1g,\partial_2g,\partial_3g)\), divided by \(|g|^8\). Minors involving only the degree-three coordinates vanish by Euler's identity. Every remaining minor has homogeneous degree twelve. The numerator is therefore \(O(r^{24})\), while the denominator is bounded below by \(c r^{24}\). Thus \((G^*\Omega)^3\) has bounded density near the vertex. Together with \(|G^*\Omega|\le C r^{-2}\), this also gives finite local graph volume.

This is a local map on an actual flat quotient singularity, not an infinite compact CY family or an obstruction to choosing some different map. It shows that full rank, bounded pole orders, finite current mass, and finite graph volume do not force the particular meromorphic map to extend continuously.

## Remaining production problem

The theorem replaces continuity of the desired global map by the strong critical condition \(dG\in L^6\), equivalently \(G^*\Omega\in L^3\). It still requires global meromorphic data and this integrability. A set of merely algebraically independent meromorphic functions on the noncompact regular locus is not enough to guarantee differential rank three; functional independence must be checked.

The new critical step uses the weak extrinsic harmonic equation, scalar heat-kernel gradient bounds, fractional integration, and a small-drift resolvent argument. It does not use a Bochner inequality for singular harmonic maps or a general differential-form Riesz estimate. Finite graph volume controls a different quantity from the \(L^3\) norm in (9), as the example demonstrates. Bounded global scalar holomorphic functions, local cone functions without gluing, and finite lower projective energy do not supply the missing global map.
