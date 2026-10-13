# A global independent equation with bounded twist

Date: 2026-10-14. Status: a new global construction closing the uncontrolled target-twist gap in [the prolongation argument](primitive-prolongation-obstruction.md). It does not bound the primitive degree or exclude the characteristic-foliation alternative.

Subsequent result (2026-10-14): [finite-characteristic termination](primitive-characteristic-termination.md) bounds the primitive coprime-symbol branch without using a target-twist or branch estimate. The construction here remains an independent global refinement; its stated limitation concerns this construction alone.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, with \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\), \(H\) very ample, and \(c_2(X)H=12\). Assume that second-jet evaluation has rank nine everywhere and that its quadratic symbol has generic tensor rank three. Write

\[
\mathcal P:H\longrightarrow H^{a+1}\otimes T,
\qquad a\in\{1,2\},\quad T\text{ torsion},
\]

for the global order-two annihilator of \(V=H^0(X,H)\).

Then there is a global differential operator

\[
\boxed{
\mathcal Q:H\longrightarrow H^M\otimes T',
\qquad T'\text{ torsion},
}
\tag{1}
\]

annihilating every section in \(V\), of order \(m\), such that its principal symbol is not divisible by that of \(\mathcal P\) over \(\mathbf C(X)\), and

| Symbol twist \(a\) | Independent order \(m\) | Target exponent \(M\) |
| --- | --- | --- |
| One | \(3\le m\le8\) | \(M\le1665\) |
| Two | \(3\le m\le5\) | \(M\le326\) |

The constants are deliberately coarse. Their significance is that they control an actual global target line bundle, independently of \(H^3\), rather than merely the order of an operator with rational coefficients. The principal symbol of \(\mathcal Q\) consequently belongs to

\[
H^0\!\left(X,\operatorname{Sym}^mT_X\otimes H^{M-1}\otimes T'\right).
\tag{2}
\]

## Universal generation of twisted jets

For any smooth projective variety embedded by a very ample line bundle \(H\), and any \(k\ge1\),

\[
\boxed{J^k(H)\otimes H^{2k-1}\text{ is globally generated}.}
\tag{3}
\]

Here is a proof retaining the dependence on \(k\) and avoiding a regularity bound depending on the embedding dimension. Let \(X\subset\mathbf P^N\) be the embedding. The natural restriction of ambient principal parts surjects onto the intrinsic principal parts, so it suffices to prove that

\[
J^k_{\mathbf P^N}(\mathcal O(1))\otimes\mathcal O(2k-1)
\]

is globally generated. Its jet filtration has successive quotients

\[
\operatorname{Sym}^j\Omega^1_{\mathbf P^N}(2k),
\qquad 0\le j\le k.
\tag{4}
\]

Each is globally generated: \(\Omega^1_{\mathbf P^N}(2)\) is globally generated, and (4) is its \(j\)-th symmetric power tensored by \(\mathcal O(2k-2j)\). In addition,

\[
H^1\!\left(\mathbf P^N,\operatorname{Sym}^j\Omega^1_{\mathbf P^N}(2k)\right)=0
\qquad(j\le k).
\tag{5}
\]

For completeness, apply the symmetric Euler sequence

\[
0\longrightarrow\operatorname{Sym}^j\Omega^1(2k)
\longrightarrow\operatorname{Sym}^j W^*\otimes\mathcal O(2k-j)
\longrightarrow\operatorname{Sym}^{j-1}W^*\otimes\mathcal O(2k-j+1)
\longrightarrow0,
\]

where \(W\) is the underlying \((N+1)\)-dimensional vector space. The map on global sections is the polarization map moving one factor from the first symmetric power to the second. It is surjective when \(2k-j\ge j-1\): the Pieri decomposition of the target contains precisely the two-row summands with second row at most \(j-1\), all present in the source, and polarization is nonzero on each. This proves (5); the case \(j=0\) is ordinary projective-space cohomology. Inductively, global sections of each lower jet quotient lift through the next filtration step, while the kernel is globally generated. This proves (3).

## The whole annihilator sheaf

Put \(n_k=\binom{k+3}{3}\), and let

\[
A_k=\ker\left[(J^k(H))^*\longrightarrow V^*\otimes\mathcal O_X\right].
\tag{6}
\]

This is the sheaf of order-at-most-\(k\) operators with scalar target annihilating the complete section space, before choosing a target twist. It is reflexive: it is the kernel of a map between locally free sheaves, whose image is torsion-free. Let \(r_k>0\) be its rank, and write

\[
\det A_k=H^{-e_k}\otimes T_k,
\qquad T_k\text{ torsion}.
\]

Then

\[
\boxed{r_k\le e_k\le n_k.}
\tag{7}
\]

Indeed, \((J^k(H))^*\otimes H\) has a filtration with quotients \(\operatorname{Sym}^jT_X\). Ricci-flat holonomy makes these quotients polystable of slope zero, so the jet dual is semistable of slope \(-H^3\). Its rank-\(r_k\) subsheaf \(A_k\) therefore has \(-e_k/r_k\le-1\), giving the first inequality. If \(B_k\) is the image of the map in (6), then \(B_k\) embeds in a trivial bundle. A nonzero maximal minor makes \((\det B_k)^*\) effective, and hence \(c_1(B_k)\equiv-b_kH\) for \(b_k\ge0\). Taking determinants in

\[
0\longrightarrow A_k\longrightarrow(J^k(H))^*\longrightarrow B_k\longrightarrow0
\]

gives \(e_k=n_k-b_k\le n_k\). This argument allows arbitrary higher-jet rank-drop loci.

Dualizing the inclusion in (6) gives a map \(J^k(H)\to A_k^*\) which is surjective at the generic point. By (3), the sheaf

\[
A_k^*\otimes H^{2k-1}
\]

is generated at its generic point by global sections. Wedge \(r_k-1\) such sections. On the locally free locus of \(A_k\), the usual identity

\[
\bigwedge^{r_k-1}A_k^*
\simeq A_k\otimes(\det A_k)^*
\]

shows that the resulting global sections span, generically,

\[
A_k\otimes L_k,
\qquad
L_k=(\det A_k)^*\otimes H^{(r_k-1)(2k-1)}.
\tag{8}
\]

These sections extend across the complement of the locally free locus because the target is reflexive. Thus they are genuine global annihilating differential operators \(H\to L_k\). Their common target has numerical exponent

\[
M_k=e_k+(r_k-1)(2k-1)
\le n_k+(r_k-1)(2k-1).
\tag{9}
\]

In particular, any proper rational subspace of the generic annihilator misses at least one of these global operators. This is the global ingredient absent from the earlier choice of an arbitrary rational equation.

## Applying minimal independent order

The determinant argument in [primitive-prolongation-obstruction.md](primitive-prolongation-obstruction.md) gives an annihilator outside the left ideal \(\mathscr D_{\mathbf C(X)}\mathcal P\) by order eight or five. Let \(m\) be its least possible order. Then \(m\ge3\), and through order \(m-1\) the only annihilators are left multiples of \(\mathcal P\). Therefore

\[
\operatorname{rank}(j^{m-1})=m^2.
\]

Jet truncation gives \(\operatorname{rank}(j^m)\ge m^2\), so

\[
r_m\le n_m-m^2.
\tag{10}
\]

Choose from the generically spanning global operators in (8) one lying outside the rational left-multiple subspace. It has order exactly \(m\). If its symbol were divisible by the quadratic symbol of \(\mathcal P\), subtracting a rational left multiple would produce an independent operator of smaller order, contradicting minimality. Thus (1)–(2) have the asserted symbolic independence.

Combining (9)–(10) yields

\[
\boxed{
M\le n_m+(n_m-m^2-1)(2m-1).
}
\tag{11}
\]

For the relevant orders, the right side is

| Order \(m\) | Three | Four | Five | Six | Seven | Eight |
| --- | --- | --- | --- | --- | --- | --- |
| Bound in (11) | \(70\) | \(161\) | \(326\) | \(601\) | \(1030\) | \(1665\) |

The table proves the bounds in the result. No assumption of constant higher-jet rank was used.

## What this changes

The two symbol equations are now global equations in the projectivized cotangent bundle, of classes

\[
2\xi+aH,
\qquad m\xi+(M-1)H,
\]

up to torsion. Their generic intersection still has length \(2m\). Consequently the characteristic cover is cut out inside a globally specified complete intersection whose relative degrees and base twists are bounded independently of \(d\).

This does not automatically make that intersection finite or normal over all of \(X\), nor control the singular foliation produced from its characteristic components. The ambient polarization still has unbounded cube, and all bounds here are multiples of that polarization. Thus the result closes the target-twist gap and supplies concrete global data for a subsequent ramification or foliation argument; it does not turn the conditional finite-rank bound into an unconditional one.
