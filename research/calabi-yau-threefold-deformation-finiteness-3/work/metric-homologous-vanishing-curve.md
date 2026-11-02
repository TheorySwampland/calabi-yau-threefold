# Homologous local curves in a noncollapsed Ricci-flat sequence

Date: 2026-11-01. Status: explicit compact Calabi–Yau example and topological deductions, awaiting independent review. The example does not assert failure of a local primitive on the limiting metric space.

## Result

A fixed strict projective Calabi–Yau threefold with \(b_2=2\) carries a noncollapsed, bounded-diameter sequence of normalized Ricci-flat metrics for which sixteen disjoint local two-cycle generators have positive Kähler areas tending to zero. All sixteen curves represent the same primitive global homology class.

Thus local two-cycle carriers cannot each be charged as an independent contribution to global second Betti number. Their local fillings have \(H_4=0\), hence vanishing compactly supported second cohomology, while ordinary \(H^2\) and the finite-parameter Kähler periods are nonzero. This is an actual compact metric sequence, not merely a collection of possible bubble topologies.

The construction has sixteen curves on one fixed manifold. It does not produce arbitrarily many curves with fixed \(b_2\), prove a rescaled bubble limit, or estimate the individual curve diameters. Its shrinking statement concerns calibrated area.

## The complete intersection

Let \([z_0:\cdots:z_4]\) be coordinates on \(\mathbf P^4\), let \([u:v]\) be coordinates on \(\mathbf P^1\), and choose generic homogeneous quartics \(g,h\). Define

\[
X=\left\{
u z_4-v z_3=0,
\quad u g(z)+v h(z)=0
\right\}\subset\mathbf P^4\times\mathbf P^1.
\tag{1}
\]

The equations have bidegrees \((1,1)\) and \((4,1)\). The first hypersurface is smooth, and the second is a generic member of a basepoint-free ample system on it. Thus \(X\) is smooth. Adjunction gives

\[
K_X\simeq
\mathcal O(-5,-2)\otimes\mathcal O(1,1)\otimes\mathcal O(4,1)|_X
\simeq\mathcal O_X.
\tag{2}
\]

Integral weak Lefschetz, applied successively to these two smooth ample divisors, identifies

\[
H_2(X,\mathbf Z)\simeq H_2(\mathbf P^4\times\mathbf P^1,\mathbf Z)
\simeq\mathbf Z^2,
\qquad
H^2(X,\mathbf Z)=\mathbf ZH\oplus\mathbf ZF,
\tag{3}
\]

where \(H=\mathcal O(1,0)|_X\) and \(F=\mathcal O(0,1)|_X\). It also gives \(H^1(X,\mathbf Z)=0\). The degree-two classes in (3) are of type \((1,1)\), so Hodge decomposition gives

\[
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

Consequently \(X\) is strict and projective, with \(b_2(X)=\rho(X)=2\).

Projection to \(\mathbf P^4\) maps \(X\) to the quintic

\[
Y=\{z_3g+z_4h=0\}.
\tag{4}
\]

It contains the plane \(\Pi=\{z_3=z_4=0\}\). For generic \(g,h\), the singularities of \(Y\) are exactly the sixteen transverse intersection points

\[
P_1,\ldots,P_{16}\in
\Pi\cap\{g=0\}\cap\{h=0\}.
\tag{5}
\]

Indeed, the two restricted quartics meet transversely in sixteen points by Bézout. Away from \(\Pi\), genericity and Bertini give smoothness; on \(\Pi\), the normal derivatives of (4) are \(g,h\). At a point of (5), the four functions \(z_3,z_4,g,h\) are local coordinates, and the local equation is the ordinary double point \(xy+zw=0\).

The projection \(\pi:X\to Y\) is an isomorphism away from these points. Over each \(P_j\), the entire factor \(\mathbf P^1\) remains:

\[
C_j=\pi^{-1}(P_j)=\{P_j\}\times\mathbf P^1.
\tag{6}
\]

Thus \(\pi\) is a projective small crepant resolution, and the sixteen curves are disjoint. This precise complete intersection and conifold transition are also the explicit example following [Rong–Zhang, *Continuity of extremal transitions and flops for Calabi–Yau manifolds*, Theorem 1.1, printed p. 4](https://arxiv.org/pdf/1012.2940v2#page=4).

## One global class and sixteen local generators

Every curve in (6) has

\[
H\cdot C_j=0,
\qquad F\cdot C_j=1.
\tag{7}
\]

The integral basis in (3) detects all of \(H_2(X,\mathbf Z)\). Hence

\[
[C_1]=\cdots=[C_{16}]=c
\quad\text{in }H_2(X,\mathbf Z),
\tag{8}
\]

and \(c\) is primitive because \(F\cdot c=1\).

Choose pairwise disjoint small compact tubular neighborhoods \(W_j\) of the curves. Each retracts onto \(C_j\), so

\[
H_2(W_j,\mathbf Z)\simeq\mathbf Z,
\qquad H_4(W_j,\mathbf R)=0,
\qquad H_c^2(\operatorname{int}W_j,\mathbf R)=0.
\tag{9}
\]

The last assertion is Poincaré duality for the open oriented six-manifold, or Poincaré–Lefschetz duality for its compact disk-bundle truncation. In contrast, \(H^2(W_j,\mathbf R)\simeq\mathbf R\).

The actual inclusion map of the disjoint local carriers is

\[
\bigoplus_{j=1}^{16}H_2(W_j,\mathbf Z)
\longrightarrow H_2(X,\mathbf Z),
\qquad
(a_1,\ldots,a_{16})\longmapsto
\left(\sum_j a_j\right)c.
\tag{10}
\]

Its image has rank one and its kernel has rank fifteen. This is the precise obstruction to counting these local ordinary second-homology classes as independent global Betti-number expenditure. The calculation does not use a conjectural identification of metric bubbles.

## The normalized Ricci-flat family

For \(t>0\), the real class \(H+tF\) is Kähler, since it is the restriction of a product Kähler class with positive coefficients. Let \(\widehat\omega_t\) be its unique Ricci-flat representative.

The fundamental class of the complete intersection in the ambient product is

\[
[X]=(H+F)(4H+F)=4H^2+5HF.
\tag{11}
\]

Using \(F^2=0\) and \(\int_{\mathbf P^4\times\mathbf P^1}H^4F=1\), one obtains

\[
H^3|_X=5,
\qquad H^2F|_X=4,
\qquad
\int_X\widehat\omega_t^3=(H+tF)^3=5+12t.
\tag{12}
\]

Set

\[
\omega_t=(5+12t)^{-1/3}\widehat\omega_t,
\qquad
\int_X\omega_t^3=1.
\tag{13}
\]

These remain Ricci-flat Kähler forms, and their Riemannian volume is \(1/6\). Equations (7) and (13) give the exact area of every local curve:

\[
\operatorname{Area}_{\omega_t}(C_j)
=\int_{C_j}\omega_t
=\frac{t}{(5+12t)^{1/3}}>0,
\qquad
\operatorname{Area}_{\omega_t}(C_j)\longrightarrow0.
\tag{14}
\]

The limiting class \(H\) is the pullback of the ample hyperplane class on \(Y\). The quintic \(Y\) has its ordinary projective smoothing, with trivial relative canonical bundle. [Rong–Zhang, Theorem 1.1](https://arxiv.org/pdf/1012.2940v2#page=4) therefore gives Gromov–Hausdorff convergence of the Ricci-flat metrics in the classes \(H+tF\) to a compact length space, identified there as the completion of the Ricci-flat metric on \(Y^{\rm reg}\). Their diameters are consequently bounded. The normalization factor in (13) tends to the positive constant \(5^{-1/3}\), so the normalized metrics have the same bounded-diameter and compact-convergence properties after the corresponding fixed scaling of the limit.

Together with Ricci-flatness and volume \(1/6\), a diameter bound \(D\) gives uniform noncollapse by Bishop–Gromov: for \(0<r\le D\),

\[
\operatorname{Vol}_{g_t}B_{g_t}(x,r)
\ge\frac{r^6}{6D^6}.
\tag{15}
\]

Thus (14) occurs in an actual compact normalized noncollapsed Ricci-flat sequence with fixed second Betti number.

## A small positive period is still an obstruction before the limit

For every \(t>0\), the restriction of \(\omega_t\) to a neighborhood containing any \(C_j\) is nonexact. Equation (14) is already sufficient by smooth de Rham theory. The same conclusion holds for a distributional one-form primitive, including an \(L^2\) primitive.

To see the latter without restricting a weak one-form to the curve, choose a smooth compactly supported closed Thom four-form \(\tau_j\) for \(C_j\) in its tubular neighborhood. Then

\[
\int\omega_t\wedge\tau_j
=\int_{C_j}\omega_t>0.
\tag{16}
\]

If \(d\alpha=\omega_t\) held distributionally on that neighborhood, testing against \(\tau_j\) would make the left side of (16) equal to zero because \(d\tau_j=0\). Thus the positive period obstructs a weak primitive at every finite parameter, however small its value becomes.

The limit problem has different quantifiers. The cycles \(C_j\) are contained in the contracted local regions and are not fixed compact cycles in \(Y^{\rm reg}\). Their periods tending to zero is compatible with local exactness of the limiting form; the example makes no assertion to the contrary. It shows why exactness at a finite stage cannot be inferred from smallness, and why local carriers that disappear in a degeneration need not use independent global cohomology directions.

## Scope and consequence

The metric input used here is the compact convergence theorem for the stated projective conifold transition. No rescaling theorem identifying a Candelas–de la Ossa bubble has been invoked. No individual \(\operatorname{diam}_{g_t}(C_j)\) estimate is asserted, and area convergence in (14) is not substituted for such an estimate.

There are exactly sixteen carriers in this example. It does not establish that the number of shrinking regions can be unbounded while \(b_2\) stays fixed. Rather, it disproves the stronger bookkeeping premise that each local ordinary \(H_2\) generator, or each distinct local region carrying one, automatically contributes an independent global \(H_2\) class.

For the local-primitive route to [approximate polarization and the selector](metric-approximate-polarization-selector.md), a finite global Betti bound therefore needs an additional argument controlling relations and transport between local carriers. Vanishing of their compactly supported \(H^2\), and the smallness of their individual periods, do not provide that argument by themselves. The general local-primitive hypothesis remains open.

The complementary [edge-period example](metric-edge-period-escape.md) isolates loss of second homology from a regular annular core without any fourth-homology bubble. Together the examples restrict two proposed bookkeeping arguments; they do not produce infinitely many accumulating cycles in one Ricci-flat limit or a failure of its local primitive property.
