# Polarized Hodge-sum bound

Date: 2026-10-12. Status: complete deduction from standard intersection theory; no novelty claim. The sharper numerical input below is a cited preprint result. Neither estimate supplies an absolute bound without further geometry.

## Target and notation

Let $X$ satisfy the exact [problem statement](../input/02-calabi-yau-threefold-hodge-bounds.md). Put

\[
\rho=h^{1,1}(X),\qquad m=h^{2,1}(X),\qquad s=\rho+m,
\qquad e=\int_Xc_3(X)=2(\rho-m).
\]

The equality between the Picard number and $h^{1,1}$ follows from $H^2(X,\mathcal O_X)=0$, the exponential sequence, and the Lefschetz $(1,1)$ theorem. Hodge symmetry and Poincaré duality give

\[
b_2=\rho,\quad b_3=2+2m,\quad \sum_i b_i=4+2s,
\qquad s=2\rho-\frac e2.
\]

Thus the target is equivalent to bounding both $\rho$ above and $e$ below. An upper bound on $e$ is not the missing half. It is also equivalent to a uniform bound on total rational Betti number. These statements do not assert boundedness of deformation types, integral torsion, or fundamental groups.

## An elementary degree estimate

**Proposition.** If $H$ is any very ample line bundle on $X$, and $d=H^3$, then

\[
\boxed{s(X)\le 38d.}
\]

**Proof.** Write $c=c_2(X)\cdot H$. A general member $S\in|H|$ is a smooth surface. Weak Lefschetz gives $q(S)=0$ and an injection $H^2(X,\mathbb C)\hookrightarrow H^2(S,\mathbb C)$ preserving Hodge type. Adjunction and the tangent sequence give

\[
K_S^2=d,\qquad e(S)=d+c.
\]

Noether's formula gives $p_g(S)=(2d+c)/12-1$. It follows that

\[
\rho\le h^{1,1}(S)
=e(S)-2-2p_g(S)
=\frac{4d+5c}{6}.
\tag{1}
\]

The rank-four first-jet bundle $J=J^1(H)$ is globally generated because $H$ is very ample. Its exact sequence is

\[
0\longrightarrow\Omega_X^1\otimes H\longrightarrow J
\longrightarrow H\longrightarrow0.
\]

Using $c_1(X)=0$, the splitting principle gives

\[
c_1(J)=4H,\quad c_2(J)=6H^2+c_2(X),\quad
c_3(J)=4H^3+2Hc_2(X)-c_3(X).
\]

Schur classes of a globally generated bundle are numerically nonnegative. Applying this to $c_1(J)^2-c_2(J)$, intersected with $H$, and to $c_1(J)c_2(J)-c_3(J)$, gives respectively

\[
10d-c\ge0,\qquad20d+2c+e\ge0.
\tag{2}
\]

Consequently $\rho\le9d$ by (1), and $e\ge-40d$ by (2). Therefore $s=2\rho-e/2\le38d$. This proof does not need a classification of threefolds, a bound on the embedding dimension, or a bound on $c_2(X)$ chosen independently of $H$.

For the positivity input, see Fulton–Lazarsfeld, *Positive polynomials for ample vector bundles*, Appendix A, Lemma A.4: [author-hosted paper](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf). In the globally generated case one can also obtain the assertion directly from Schubert classes of the Grassmannian to which the bundle defines a morphism. This use requires nonnegativity, not strict positivity.

## Sharper input from the cited polarized paper

The September preprint [*Chern bounds and tangent geometry of polarized Calabi–Yau threefolds*](https://arxiv.org/html/2609.17513v1), Proposition 5.5 and Theorem 5.6, supplies both a Picard estimate and a lower bound for the Hodge difference:

\[
\rho\le\left\lfloor\frac{7d+97}{3}\right\rfloor,
\qquad
\Delta:=\rho-m\ge
L(d):=\max\left\{
\left\lceil-4d-40-\frac{200}{d}\right\rceil,
\frac{-d^2+21d-280}{2}\right\}.
\]

Combining these two inputs yields

\[
s\le2\left\lfloor\frac{7d+97}{3}\right\rfloor-L(d)
\le\frac{26d+434}{3}.
\tag{3}
\]

The last inequality uses $\Delta\ge-4d-80$. This refines the supplied baseline: there is a route from the cited paper to a **degree-dependent sum bound**. The unresolved feature is still the degree dependence. The authoritative input's assessment of the unrestricted problem remains correct.

For Picard number one, the same lower difference bound gives

\[
h^{2,1}\le1-L(d)\le4d+81,
\qquad s\le2-L(d)\le4d+82.
\]

## The exact missing geometric input

Define the intrinsic integer

\[
d_{\min}(X)=\min\{H^3:H\text{ is very ample on }X\}.
\]

It exists because $X$ is projective. The elementary proposition gives

\[
s(X)\le38d_{\min}(X).
\tag{4}
\]

Hence an absolute upper bound on $d_{\min}$ for the remaining class would prove the target. Conversely, a sequence with unbounded Hodge sum must have unbounded $d_{\min}$. The implication from large $d_{\min}$ to large $s$ has not been proved and is not used.

The distinction between $H^3$ and $d_{\min}$ matters: replacing a fixed $H$ by $kH$ makes $H^3$ arbitrarily large without changing $X$ or any Hodge number. This trivial rescaling gives neither a counterexample nor an obstruction to (4).

A uniform degree bound is stronger than what is requested and must be treated as a sufficient research route, not as an equivalent reformulation of the target. Even bounded Hodge numbers do not by themselves give a polarization of bounded degree.

## Numerical limitation

The Hodge identity alone leaves the integer sequence $(\rho,m)=(1,n)$, with $e=2-2n$, unconstrained as $n\to\infty$. This is a formal sequence, not a construction of varieties. It shows precisely why a Picard bound without a lower Euler bound cannot finish the argument. Conversely, formal pairs $(n,n)$ show why an Euler bound alone cannot finish it.

In combination with the [geometric reduction](geometric-reduction.md), the useful next question is whether simply connected threefolds outside the deformation/birational saturation of the fibered class carry a uniformly small positive line bundle, or admit another mechanism directly controlling negative Euler characteristic. No such universal mechanism has been established here.
