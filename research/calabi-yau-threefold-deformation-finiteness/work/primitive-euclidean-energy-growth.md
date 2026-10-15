# A Euclidean-growth primitive bubble has quadratic curvature energy

Date: 2026-10-16. Batch 31 exploration. Status: a new argument using the retained unpolarized flat-limit and contact-filling inputs. Independent review remains pending. No bounded-curvature, asymptotically conical or TALE hypothesis is imposed.

## Statement

Let \((M^6,g,J,\omega)\) be connected, complete and Ricci-flat Kähler, with a global parallel holomorphic volume form. Suppose that, for some \(p\in M\) and \(v>0\),

\[
\operatorname{Vol}_g B(p,R)\ge vR^6\quad(R\ge1),
\qquad
j:H_c^2(M;\mathbf R)\longrightarrow H^2(M;\mathbf R)
\text{ is zero}.
\tag{1}
\]

Write

\[
\mathcal E(R)=\int_{B(p,R)}|\operatorname{Rm}|^2\,dV.
\tag{2}
\]

**Theorem.** For each fixed lower volume constant \(v>0\), there is a constant \(\epsilon(v)>0\) such that either \(M\) is holomorphically isometric to flat \(\mathbf C^3\), or

\[
\boxed{\liminf_{R\to\infty}\frac{\mathcal E(R)}{R^2}\ge\epsilon(v)>0.}
\tag{3}
\]

In particular, finite total \(L^2\) curvature forces flatness under (1). The constant is uniform when the lower volume constant is fixed, but the argument gives no explicit numerical value and no uniform radius beyond which the bound holds.

For a smooth Kähler limit of a primitive degree-divergent compact sequence, [compact-support transport](primitive-collapse-support.md) supplies \(j=0\). The parallel normalized volume forms also pass to the limit. Thus (3) applies to every complete nonflat such limit with Euclidean lower volume growth. It strengthens [the previous two-period conclusion](primitive-two-period-bubble.md#a-consequence-without-conical-asymptotics) by removing the bounded full-curvature assumption and giving quadratic energy growth.

## Topology from Euclidean growth

We first record two consequences of the volume assumption. Bishop–Gromov gives a positive asymptotic volume ratio, independent of center. It follows that

\[
\operatorname{Vol}B(x,r)\ge vr^6
\quad(x\in M,\ r>0),
\tag{4}
\]

after decreasing \(v\) if necessary. This lower bound also holds in every constant rescaling.

The fundamental group is finite. Here is the elementary packing argument, included to avoid an assumption on the map from the end fundamental group. Let \(\widetilde M\) be the universal cover, choose a lift \(\widetilde p\), and take a measurable Dirichlet fundamental domain \(D\) based there. Up to measure-zero boundary choices,

\[
\operatorname{Vol}(D\cap B(\widetilde p,R))
=\operatorname{Vol}B(p,R).
\]

If \(d(\widetilde p,\gamma\widetilde p)\le R\), then
\(\gamma(D\cap B(\widetilde p,R))\subset B(\widetilde p,2R)\).
The interiors of these translates are disjoint. Hence, with \(\omega_6\) the Euclidean unit-ball volume,

\[
\begin{aligned}
N(R)\operatorname{Vol}B(p,R)
&\le\operatorname{Vol}B(\widetilde p,2R)
\le\omega_6(2R)^6,\\
N(R)
&:=\#\{\gamma:d(\widetilde p,\gamma\widetilde p)\le R\}
\le\frac{64\omega_6}{v}.
\end{aligned}
\tag{5}
\]

Letting \(R\to\infty\) shows that \(\pi_1(M)\) is finite. In particular \(H^1(M;\mathbf R)=0\).

The manifold has one end. Otherwise the nonnegative-Ricci splitting theorem gives a product of a line and a compact factor, whose growth is linear. This contradicts (1).

Consequently every connected compact cooriented embedded hypersurface separates \(M\) and has exactly one relatively compact complementary component. Indeed, nonseparation gives a closed curve with intersection number one and hence a nonzero real degree-one cohomology class. If both complementary components were unbounded, they would determine distinct ends.

## A complete-manifold quotient-collar obstruction

The following variant of [the compact quotient-collar lemma](primitive-diameter-escape.md#a-quotient-collar-obstruction) uses \(j=0\) instead of \(b_2=1\).

**Lemma.** Suppose a connected one-ended Kähler threefold has \(H^1(M;\mathbf R)=0\) and \(j=0\). It contains no embedded collar smoothly close, as a Kähler collar with its radial coorientation, to an outward spherical collar in \(\mathbf C^3/G\), where \(G\subset U(3)\) is nontrivial and acts freely on \(S^5\).

**Proof.** Let \(\Sigma\cong S^5/G\) be the central slice and let \(W\) be the closure of the relatively compact complementary component. Initially its boundary orientation might agree with or oppose the radial coorientation.

The collar has zero real second cohomology. Smooth closeness gives a primitive \(\beta\) of \(\omega\) there, with

\[
I:=\int_{\Sigma_{\mathrm{rad}}}\beta\wedge\omega^2>0.
\tag{6}
\]

For example, on a fixed model annulus a continuous right inverse for \(d\) gives primitives converging to the standard radial primitive. The positive sign is therefore preserved. Strict pseudoconvexity of the radial interior side and its standard contact structure are also preserved, the latter by Gray stability.

Choose a cutoff \(\chi\) on the collar inside \(W\), equal to one near \(\Sigma\) and zero near its other boundary. The form

\[
\eta=
\begin{cases}
\omega-d(\chi\beta),&\text{on }W,\\
0,&\text{off }W
\end{cases}
\tag{7}
\]

is a smooth compactly supported closed two-form on \(M\). It vanishes near \(\Sigma\). The condition \(j=0\) makes \(\eta\) exact on \(M\), and therefore makes \(\omega|_W\) exact.

Choose a primitive \(\theta\) on \(W\). On the boundary \(\theta-\beta\) is closed, so its pairing with \(\omega^2=d(\beta\wedge\omega)\) is zero. Stokes gives

\[
0<\int_W\omega^3
=\int_{\partial W}\theta\wedge\omega^2
=\int_{\partial W}\beta\wedge\omega^2.
\tag{8}
\]

By (6), the last expression can be positive only when \(\partial W\) has the radial coorientation. Thus the compact component is the strictly pseudoconvex side; this was proved rather than inferred from the geometry of an arbitrary annulus embedding.

The interior of \(W\) is 1-convex. Exact Kähler positivity excludes every positive-dimensional compact analytic subvariety, so its Remmert reduction has no exceptional set and it is Stein. A collar adjustment gives a Stein, hence Weinstein, filling of the standard contact link \(S^5/G\). [Zhou, Proposition 2.5](https://arxiv.org/html/2208.06086v3#S2.SS1), excludes such a filling in complex dimension at least three. This proves the lemma. \(\square\)

The lemma needs no control on the size or topology of the compact component beyond these hypotheses. In particular, it does not assume that a chosen smooth annulus embedding encloses a metric ball.

## A vanishing-energy blowdown

First suppose that the liminf in (3) is zero. Choose \(R_i\to\infty\) with

\[
\varepsilon_i:=R_i^{-2}\mathcal E(R_i)\longrightarrow0.
\tag{9}
\]

If the metric is already flat there is nothing to prove. Otherwise \(\mathcal E(R_i)>0\) for sufficiently large \(i\). Set

\[
A_i=\min\{\varepsilon_i^{-1/4},R_i^{1/2}\},
\qquad
s_i=R_i/A_i.
\tag{10}
\]

Then \(A_i,s_i\to\infty\) and \(A_i^2\varepsilon_i\to0\). For every fixed \(L>0\), eventually \(Ls_i\le R_i\). In the complete rescaled metric \(g_i=s_i^{-2}g\),

\[
\int_{B_{g_i}(p,L)}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
=s_i^{-2}\mathcal E(Ls_i)
\le A_i^2\varepsilon_i\longrightarrow0.
\tag{11}
\]

This intermediate scale is needed: small energy at \(R_i\) alone would not control larger fixed multiples of \(R_i\).

The uniform noncollapse (4), Ricci-flatness and pointed compactness give a subsequential pointed limit \(Y\). It is a metric cone with vertex the limiting basepoint, by the tangent-cone-at-infinity theorem; see [Colding, Theorem 2.10](https://library.slmath.org/books/Book30/files/colding.pdf#page=8). Hölder's inequality and the fixed-radius upper volume bound make the \(L^1\) curvature on every fixed ball tend to zero as well.

The retained [Chen–Donaldson Proposition 7](https://arxiv.org/pdf/1112.1594#page=13) therefore makes \(Y\) locally a Euclidean orbifold. A chart at the vertex is \(B_\delta(0)/G\); cone dilation extends it to

\[
Y=\mathbf R^6/G.
\tag{12}
\]

Parallel complex structures and norm-normalized global parallel volume forms converge on regular compact subsets. Their lifts to the regular part of the flat ball are constant and extend over the fixed loci. Descent makes them invariant under \(G\), so

\[
G\subset SU(3).
\tag{13}
\]

This is the same unpolarized tensor argument as in [the diameter theorem](primitive-diameter-escape.md#the-local-group-preserves-the-calabiyau-structure). No integral limiting polarization is assumed.

## The cone has only an isolated quotient vertex

If a nonidentity element of \(G\) fixes a nonzero vector, its fixed space is a complex line. At a generic point of such a line, the stabilizer has local model

\[
\mathbf R^2\times(\mathbf R^4/K),
\qquad
1\ne K\subset SU(2),
\tag{14}
\]

where \(K\) acts freely on \(S^3\).

Choose a positive radius fixed within this quotient chart. The codimension-four energy gap, [Chen–Donaldson Theorem 1](https://arxiv.org/pdf/1112.1594#page=1), gives a strictly positive \(L^2\) curvature lower bound on the corresponding rescaled approximating balls. They lie within one fixed ball about \(p\), contradicting (11). Thus every nonidentity element of \(G\) acts freely on \(S^5\).

The two Chen–Donaldson inputs here are local: vanishing \(L^1\) curvature gives flat orbifold charts, while closeness to a nontrivial codimension-four quotient forces a positive scale-normalized \(L^2\) integral. Their assumptions are supplied by (4) and (11).

## Excluding the nontrivial cone

If \(G\ne1\), a spherical annulus about the vertex in (12) lies entirely in the regular part of \(Y\). Smooth Einstein convergence there, including convergence of \(J\), supplies an embedded Kähler collar in \((M,g_i,J)\) close to the standard quotient collar.

The topological conclusions of (5) and the one-end argument hold on \(M\), and the compact-support map is the original map in (1). The complete-manifold quotient-collar lemma therefore excludes this collar.

It follows that \(G=1\). Volume convergence then gives asymptotic volume ratio one for \(M\). Bishop–Gromov equality makes \(M\) isometric to \(\mathbf R^6\). Its parallel complex structure is a constant orthogonal complex structure, so it is holomorphically isometric to flat \(\mathbf C^3\). This proves positivity of the liminf for each individual nonflat manifold. The following argument makes that positivity uniform.

## Uniformity at fixed lower volume ratio

Suppose the uniform assertion were false. There would be nonflat manifolds \(M_j\) satisfying (1) with the same \(v\), and numbers \(\delta_j\downarrow0\), such that

\[
\liminf_{R\to\infty}R^{-2}\mathcal E_j(R)<\delta_j.
\]

Let

\[
\vartheta_j=\lim_{R\to\infty}
\frac{\operatorname{Vol}B(p_j,R)}{\omega_6R^6},
\qquad A_j=\delta_j^{-1/4}.
\]

Then \(v/\omega_6\le\vartheta_j\le1\). Passing to a subsequence, assume \(\vartheta_j\to\vartheta>0\). The definition of the liminf gives arbitrarily large radii at which \(R^{-2}\mathcal E_j(R)<\delta_j\). Choose such a radius \(R_j\) so large that

\[
R_j>A_j^2j,
\qquad
\frac{\operatorname{Vol}B(p_j,R_j/A_j^2)}
{\omega_6(R_j/A_j^2)^6}
\le\vartheta_j+\frac1j.
\tag{15}
\]

The second condition is possible by volume-ratio convergence on each individual manifold; it makes no uniform convergence-rate assumption.

Set \(s_j=R_j/A_j\) and \(\widetilde g_j=s_j^{-2}g_j\). For every fixed \(L>0\), eventually \(A_j^{-1}\le L\le A_j\), and monotonicity gives

\[
\vartheta_j\le
\frac{\operatorname{Vol}_{\widetilde g_j}B(p_j,L)}{\omega_6L^6}
\le\vartheta_j+\frac1j,
\qquad
\int_{B_{\widetilde g_j}(p_j,L)}|\operatorname{Rm}|^2
\le A_j^2\delta_j=\sqrt{\delta_j}\longrightarrow0.
\tag{16}
\]

Take a pointed noncollapsed limit. Volume convergence and (16) make its volume ratio exactly \(\vartheta\) at every radius about the basepoint. The volume-cone theorem therefore makes it a metric cone. The same Chen–Donaldson argument as above identifies it as \(\mathbf R^6/G\), with \(G\subset SU(3)\) acting freely away from the vertex. Each approximating \(M_j\) has one end, zero first real cohomology and its own zero compact-support map. The quotient-collar lemma applies to each of them, so again \(G=1\). It follows that

\[
\vartheta_j\longrightarrow1.
\tag{17}
\]

Finally, the Ricci-flat volume gap says that a complete Ricci-flat six-manifold whose asymptotic volume ratio is greater than \(1-\varepsilon_6\), for a fixed \(\varepsilon_6>0\), is Euclidean. This is [Anderson's gap theorem, also proved by Yokota's Theorem 1.1 and stated as Theorem 1.2](https://arxiv.org/pdf/0808.0303#page=2). It applies without a full-curvature bound. Equation (17) contradicts the nonflatness of \(M_j\). This proves the uniform assertion in (3).

The scaling is essential. The normalized integral \(R^{-2}\mathcal E(R)\) tends to zero at small radii on any smooth manifold, so a lower bound at every radius would be false. What is uniform here is the asymptotic coefficient; neither a preferred nonflat scale nor the onset radius is controlled.

## Consequence for a bounded-Chern primitive sequence

Suppose \(H_i^3=d_i\to\infty\), \(0\le c_2(X_i)H_i\le C\), and normalize

\[
[\omega_i]=d_i^{-1/3}c_1(H_i).
\]

Let a rescaling \(r_i^{-2}g_i\) have a complete nonflat smooth Kähler limit \(M\) with Euclidean lower volume growth. The compact-support theorem and the parallel volume forms give (1), so (3) implies infinite total \(L^2\) curvature.

The integral two-period argument now gives

\[
\boxed{
[\omega_\infty]=0,
\qquad
r_i^2d_i^{1/3}\longrightarrow0.
}
\tag{18}
\]

For clarity, this step does not need an initially assumed \(r_i\to0\). A nonzero limit two-period \(a\) would give nonzero integers
\(m_i=r_i^2d_i^{1/3}(a+o(1))\).
Chern–Weil then bounds the entire rescaled energy by a fixed multiple of \(C|a|\), a contradiction. Conversely, if \(r_i^2d_i^{1/3}\) stayed bounded below along a subsequence, the rescaled global Chern energy would be bounded. This also contradicts the infinite limit energy. Since \(d_i\to\infty\), (18) itself implies \(r_i\to0\).

Thus the earlier exactness and scale separation hold without bounded full curvature or a conical end. Exact Stenzel-type smoothing geometry remains consistent: its nonflat cone already has quadratic energy growth. The theorem neither supplies a complete Euclidean-growth limit nor controls a collapsed limit. In particular, it does not replace the missing extraction and elliptic-persistence steps in [the quartic TALE classification](primitive-tale-closed-quotient.md).
