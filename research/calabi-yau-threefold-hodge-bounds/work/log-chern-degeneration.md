# Logarithmic Chern budget for a degeneration

Research date: 2026-10-12. This note gives a new restriction on smooth log Calabi–Yau degenerations, including triple curves and quadruple points. The specialization and counting statements are deductions here. Their positivity and equality inputs are published theorems of Chi Li and Iwai. No uniform Hodge bound for arbitrary Calabi–Yau threefolds is claimed.

The subsequent [toric logarithmic localization](toric-log-hodge-localization.md) identifies the exact Hodge correction of the full-boundary toric components with degree-two cohomology of their dual complex and its actual log-form local system. Graph-shaped toric clusters have no positive correction, including graphs with cycles; contractible clusters give restriction isomorphisms. General local-system cohomology, the cohomology of non-toric components, and interface maps remain. Thus the zero-component issue is now localized more precisely than the charge count alone.

For positive-charge components formed by the stated disjoint smooth boundary-curve blowups of a toric threefold, [toric-curve-charge.md](toric-curve-charge.md) identifies the Chern class with a sum of actual exceptional sections and bounds individual logarithmic cohomology by $q-1$ and $(q^2+5q)/2$. These estimates require very ample component restrictions and do not absorb gluing cohomology on a reducible union.

## Result

Let \(\pi:\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space. Write its reduced simple normal crossing central fiber as

\[
X_0=\bigcup_{i\in I}V_i,\qquad
B_i=\left(\bigcup_{j\ne i}V_j\right)|_{V_i}.
\]

Assume every component is a smooth log Calabi–Yau pair:

\[
K_{V_i}+B_i\sim0.
\tag{1}
\]

Let \(\mathcal H\) be an integral line bundle on the total space, put \(H_i=\mathcal H|_{V_i}\), and suppose every \(H_i\) is nef. Let \(H_t=\mathcal H|_{X_t}\) and

\[
c=c_2(X_t)\cdot H_t.
\]

Define the component contribution

\[
q_i=c_2\bigl(T_{V_i}(-\log B_i)\bigr)\cdot H_i.
\]

Then

\[
\boxed{q_i\in\mathbb Z_{\ge0},\qquad c=\sum_iq_i.}
\tag{2}
\]

In particular, at most \(c\) components have \(q_i>0\). If \(H_i\) is ample and \(q_i=0\), then \((V_i,B_i)\) is a toric fiber bundle over a finite étale quotient of an abelian variety. If also \(B_i\ne\varnothing\) and \(H^1(V_i,\mathcal O_{V_i})=0\), then \((V_i,B_i)\) is a smooth toric variety with its full toric boundary.

There is a second bound when all the \(H_i\) are very ample. For each connected double surface \(S\), let \(C_S\) be its reduced triple-curve boundary and define

\[
Q(S,C_S)=c_2\bigl(T_S(-\log C_S)\bigr)=e(S\setminus C_S).
\]

Then

\[
\boxed{Q(S,C_S)\in\mathbb Z_{\ge0},\qquad
\sum_{\text{double }S}Q(S,C_S)\le2c.}
\tag{3}
\]

Thus a relatively very ample model at \(c=12\) has at most twelve components with positive logarithmic second-Chern contribution, and total double-surface logarithmic charge at most twenty-four. The remaining components and double surfaces have the structure described by the equality theorem; the number and gluing of those pieces are not bounded by (2)–(3).

## Published input

For a smooth projective log Calabi–Yau pair \((V,B)\), with \(B\) reduced and simple normal crossing, [Chi Li, *On the stability of extensions of tangent sheaves on Kähler–Einstein Fano/Calabi–Yau pairs*, Theorem 1.14, PDF p. 6](https://sites.math.rutgers.edu/~cl1412/papers/logMY.pdf#page=6), proves

\[
c_2\bigl(T_V(-\log B)\bigr)\cdot L^{\dim V-2}\ge0
\tag{4}
\]

for every nef line bundle \(L\). Theorem 1.5 gives the corresponding semistability. Reduced boundary coefficients equal to one are included.

For ample \(L\), equality together with \(c_1(T_V(-\log B))=0\) is characterized by [Iwai, *On the structure of a log smooth pair in the equality case of the Bogomolov–Gieseker inequality*, Corollary 1.6, AIF 75 (2025), p. 52](https://aif.centre-mersenne.org/item/10.5802/aif.3651.pdf#page=5): the pair is an analytically locally trivial toric fiber bundle over a finite étale quotient of an abelian variety. The toric boundary on each fiber is the restriction of \(B\).

The hypotheses above fit these theorems because (1) gives \(c_1(T_{V_i}(-\log B_i))=0\). Applying (4) gives the nonnegativity in (2), and its surface case gives the nonnegativity in (3).

## Specialization

The relative logarithmic cotangent bundle

\[
\mathcal E=
\Omega^1_{\mathcal X}(\log X_0)/
\pi^*\Omega^1_\Delta(\log0)
\]

is locally free of rank three. In a semistable chart \(t=x_1\cdots x_r\), its local presentation has the single relation

\[
\frac{dt}{t}=\frac{dx_1}{x_1}+\cdots+\frac{dx_r}{x_r}=0.
\]

On \(X_t\), it restricts to \(\Omega^1_{X_t}\). On \(V_i\), it restricts to \(\Omega^1_{V_i}(\log B_i)\): the displayed relation eliminates the logarithmic differential normal to \(V_i\).

Specializing the intersection number \(c_2(\mathcal E)c_1(\mathcal H)\) to the reduced central fiber gives

\[
c_2(X_t)\cdot H_t
=\sum_i c_2\bigl(\Omega^1_{V_i}(\log B_i)\bigr)\cdot H_i.
\]

Dualization preserves the second Chern class, proving the equality in (2). Since the bundles and \(H_i\) are integral, every summand is an integer.

An explicit formula makes the triple correction visible. If \(B_i=\sum_\alpha D_{i,\alpha}\), then

\[
c_2\bigl(T_{V_i}(-\log B_i)\bigr)
=c_2(V_i)-c_1(V_i)B_i
+\sum_\alpha D_{i,\alpha}^2
+\sum_{\alpha<\beta}D_{i,\alpha}D_{i,\beta}.
\]

Since \(c_1(V_i)=B_i\), this reduces to

\[
q_i
=H_i\cdot\left(c_2(V_i)
-\sum_{\alpha<\beta}D_{i,\alpha}D_{i,\beta}\right).
\tag{5}
\]

Every connected triple curve appears in three components. Therefore

\[
c=\sum_i c_2(V_i)\cdot H_i
-3\sum_{\text{triple }C}\deg(\mathcal H|_C).
\tag{6}
\]

The separate terms on the right of (6) have a subtraction; the nonnegative summands are the grouped expressions (5).

## Equality component

Iwai's theorem immediately proves the asserted structure when \(H_i\) is ample and \(q_i=0\). To obtain the toric conclusion under \(H^1(V_i,\mathcal O_{V_i})=0\), write the resulting toric bundle as \(f:V_i\to A'\). A smooth complete toric fiber has no higher structure-sheaf cohomology, so

\[
H^1(V_i,\mathcal O_{V_i})=H^1(A',\mathcal O_{A'}).
\]

If \(B_i\ne\varnothing\), the toric fiber has positive dimension, hence \(\dim A'\le2\). A positive-dimensional finite étale abelian quotient of dimension one has irregularity one. In dimension two its structure-sheaf Euler characteristic is zero, so

\[
q(A')=1+p_g(A')\ge1.
\]

Thus the assumed vanishing forces \(A'\) to be a point. This proves the toric-pair statement without imposing rationality on \(V_i\) in advance.

## Double-surface budget

For a boundary component \(S\subset B_i\), the logarithmic residue sequence is

\[
0\longrightarrow\Omega_S^1(\log C_S)
\longrightarrow\Omega_{V_i}^1(\log B_i)|_S
\longrightarrow\mathcal O_S
\longrightarrow0.
\]

Consequently

\[
c_2\bigl(T_{V_i}(-\log B_i)\bigr)\cdot S
=Q(S,C_S).
\tag{7}
\]

For completeness, the equality with the Euler characteristic follows directly from the logarithmic Chern formula. Adjunction gives \(K_S+C_S=0\). On each irreducible boundary curve \(C_\alpha\),

\[
K_{C_\alpha}
+\sum_{\beta\ne\alpha}(C_\alpha\cap C_\beta)=0.
\]

Thus the sum of the Euler characteristics of the boundary curves equals twice the number of boundary nodes. Inclusion–exclusion and the Chern formula both give \(e(S)-\#\{\text{boundary nodes}\}\).

Now assume \(H_i\) is very ample and embed \(V_i\) by its complete linear system. The exterior Euler sequence makes \(\Omega^3_{\mathbb P^N}(4)\) globally generated. Its quotient \(K_{V_i}+4H_i\) is consequently globally generated and nef. Apply (4) to this nef divisor. Using \(K_{V_i}=-B_i\) gives

\[
c_2\bigl(T_{V_i}(-\log B_i)\bigr)\cdot B_i
\le4q_i.
\]

Summing (7) over all components counts every connected double surface twice. Hence

\[
2\sum_S Q(S,C_S)\le4\sum_iq_i=4c,
\]

which proves (3).

## Stratum identity

The following unweighted identity is useful even without a polarization. Let \(p\) be the number of quadruple points, counted across all connected strata. Then

\[
\boxed{\sum_S Q(S,C_S)
=12\sum_S\chi(\mathcal O_S)-14p.}
\tag{8}
\]

To see this, let \(C\) be a connected triple curve, and let \(P_C\) be the divisor of quadruple points on it. Adjunction gives

\[
K_C+P_C=0.
\tag{9}
\]

Thus \(C\) is elliptic with no quadruple point, or rational with exactly two quadruple points. In particular, triple curves cannot introduce unbounded genus.

Since \(X_0\) is a fiber, its associated line bundle restricts trivially to \(C\). If the three components containing \(C\) are \(V_i,V_j,V_k\), this says

\[
N_{C/S_{ij}}\otimes N_{C/S_{ik}}\otimes N_{C/S_{jk}}
\simeq\mathcal O_C(-P_C).
\tag{10}
\]

Each quadruple point lies on four triple curves and gives one boundary node in each of six double surfaces. Therefore

\[
\sum_S C_S^2
=-\sum_C\deg P_C+2(6p)
=8p,
\qquad
\sum_S e(C_S)=6p.
\]

Noether's formula on every double surface, together with \(K_S^2=C_S^2\), proves (8).

If the smooth fiber is strict Calabi–Yau, then \(\chi(\mathcal O_{X_t})=0\). The normalization complex for \(X_0\) and flatness give

\[
0=\sum_i\chi(\mathcal O_{V_i})
-\sum_S\chi(\mathcal O_S)
+\sum_C\chi(\mathcal O_C)-p.
\]

By (9), \(\sum_C\chi(\mathcal O_C)=2p\). Hence (8) also reads

\[
\boxed{\sum_S Q(S,C_S)
=12\sum_i\chi(\mathcal O_{V_i})-2p.}
\tag{11}
\]

This is an identity for a semistable model, not a separate positive contribution from every quadruple point.

## No quadruple point

Suppose there are no quadruple points. A double surface with nonempty boundary has disjoint elliptic boundary curves. It is either rational or birationally ruled over an elliptic curve.

Indeed, \(K_S=-C_S\) has negative intersection with an ample class, so the smooth projective surface classification makes \(S\) birationally ruled. Some boundary component dominates its ruling base because \(C_S\) has intersection two with a general ruling fiber. That component is elliptic, so the base has genus at most one.

A double surface with empty boundary has trivial canonical bundle, and is a K3 or an abelian surface. Let \(r\) count the rational double surfaces and \(k\) the K3 double surfaces. Their structure-sheaf Euler characteristics are respectively one and two; the other two kinds have Euler characteristic zero. Formula (8) gives

\[
\sum_SQ(S,C_S)=12r+24k.
\tag{12}
\]

For a model satisfying the very-ampleness hypothesis of (3), this yields

\[
\boxed{6r+12k\le c.}
\tag{13}
\]

In particular, at \(c=12\) there can be at most two rational double surfaces, or one K3 double surface. The counts here are counts of connected surfaces, so disconnected pairwise intersections are included correctly.

For exactly three rational double surfaces meeting along a single elliptic curve, (10) gives

\[
\sum_{\ell=1}^3(C^2)_{S_\ell}=0.
\]

Since \(e(S_\ell)=12-(C^2)_{S_\ell}\) and \(\rho(S_\ell)=e(S_\ell)-2\),

\[
\boxed{\sum_{\ell=1}^3 e(S_\ell)=36,\qquad
\sum_{\ell=1}^3\rho(S_\ell)=30.}
\tag{14}
\]

Each individual Picard rank is therefore at most twenty-eight. A relatively very ample smoothing of this configuration has \(c\ge18\), so it cannot realize \(c=12\). The explicit projective triple-elliptic construction in [triple-elliptic-budget.md](triple-elliptic-budget.md) belongs to this configuration.

## Remaining limitation

The polarization hypotheses are substantive. A very ample class on the smooth fiber may pull back to a merely nef class on components introduced by semistable resolution. Equation (2) still holds for that nef extension, but Iwai's equality classification requires an ample class on the component. The double-surface estimate (3) was proved here when each restriction is very ample. No assertion that every prescribed polarization admits such a semistable model is being made.

Even under the stronger hypothesis, the bounds count logarithmic Chern contribution, not every component or every divisor class. Smooth toric pairs can have arbitrarily many boundary components and large Picard rank while their logarithmic tangent bundle is trivial. The formulas alone do not prove that an arbitrarily large configuration of such pieces contributes no new cohomology to the smoothing.

Nor does a bound on double-surface rank bound all possible curves on those surfaces. On a fixed rational surface with an elliptic anticanonical curve, classes orthogonal to that curve can have large square when its self-intersection is negative. A further degree or gluing argument is needed before such curves can be excluded as sources of growing threefold topology.

The resulting precise target is therefore to control the topology carried by the pieces with zero logarithmic contribution and by the at most \(c\) pieces with positive contribution. The present note supplies the integer budget, the equality classification under the stated polarization hypothesis, and a concrete obstruction for triple-rational interfaces. It does not supply that final topological control.
