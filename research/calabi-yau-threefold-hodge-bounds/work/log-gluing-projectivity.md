# Projectivity in K3 gluing

## Status

This note records the exact smoothing and projectivity conditions relevant to the Bini–Favale route, and two elementary obstructions to repairing a failed gluing. It does not construct an unbounded projective Calabi–Yau family. The boundary-normal computation and the complementary weak-Fano volume obstruction are recorded in [log-gluing.md](log-gluing.md).

## Smoothing criterion

Let \(V_1,V_2\) be smooth projective threefolds, with smooth connected anticanonical K3 divisors \(S_i\), and let \(\phi:S_1\to S_2\) be an isomorphism. Set \(X_0=V_1\cup_\phi V_2\). A usable form of the Kawamata–Namikawa criterion is:

* \(H^1(V_i,\mathcal O_{V_i})=0\).
* There are ample \(A_i\in\operatorname{Pic}(V_i)\) with \(A_1|_{S_1}\simeq\phi^*(A_2|_{S_2})\).
* \(N_{S_1/V_1}\otimes\phi^*N_{S_2/V_2}\simeq\mathcal O_{S_1}\).

Then \(X_0\) has a semistable smoothing to a projective threefold \(X_t\) with trivial canonical bundle and \(H^1(\mathcal O_{X_t})=H^2(\mathcal O_{X_t})=0\). This is the two-component specialization in [Lee, Theorem 7.1 and the following discussion](https://arxiv.org/html/math/0604596v4#S7).

The compatible ample bundles glue to an ample bundle on \(X_0\). Its extension to a small smoothing follows from \(H^2(X_0,\mathcal O_{X_0})=0\), and ampleness persists. The vanishing can be checked directly: \(0\to\mathcal O_{V_i}(K_{V_i})\to\mathcal O_{V_i}\to\mathcal O_{S_i}\to0\), Serre duality, and \(H^1(\mathcal O_{V_i})=0\) give \(H^2(\mathcal O_{V_i})=0\); then use \(0\to\mathcal O_{X_0}\to\mathcal O_{V_1}\oplus\mathcal O_{V_2}\to\mathcal O_S\to0\).

For such a smoothing, write \(k\) for the rank of the combined restriction map to \(H^2(S,\mathbb Z)\). Then

\[
h^{1,1}(X_t)=b_2(V_1)+b_2(V_2)-k-1,\qquad
h^{1,2}(X_t)=21+h^{1,2}(V_1)+h^{1,2}(V_2)-k,
\]

and \(e(X_t)=e(V_1)+e(V_2)-48\). See [Lee, Corollary 7.2](https://arxiv.org/html/math/0604596v4#S7).

The normal-bundle condition is an equality in \(\operatorname{Pic}(S)\), not merely equality of self-intersection numbers. The ample-bundle condition is separate. Equality of the ranks of two restriction lattices does not prove that their ample cones meet.

## Non-Kähler comparison

[Hashimoto–Sano](https://arxiv.org/html/1902.01027), Theorem 2.6 and Remark 2.7, permit smoothing when the components are projective even though their union is nonprojective; this does not ensure projective fibres. Their Theorem 1.1 gives simply connected examples with \(b_2=a+3\) and \(e=-256a^2+32a-224\).

Their Lemma 3.14 supplies a useful obstruction: if a two-component SNC Calabi–Yau with projective components and simply connected Calabi–Yau double locus has a projective smooth fibre, its central fibre admits a big line bundle effective on both components. Proposition 3.18 shows this cannot occur for their examples: compatible effective bundles are supported in the elliptic-fibration direction and have insufficient section growth. Hence every smooth fibre in their construction is nonprojective; Proposition 3.19 gives algebraic dimension one for very general fibres. The failure is stronger than absence of an ample line bundle on the central fibre.

The August 2026 [Lee survey, Section 5](https://arxiv.org/html/2608.07694v1#S5), still identifies simultaneous projectivity and \(d\)-semistability as the unresolved obstacle to producing infinitely many Kähler topological types by this method. Its unbounded-\(b_2\) discussion concerns the preceding non-Kähler examples.

## Fixed-polarization blowup obstruction

The following argument is a deduction, not a theorem attributed to the cited papers.

Start with fixed projective pairs \((V_i,S_i)\) as above, and perform successive blowups along smooth connected curves in the boundary. Blowing up a Cartier divisor of the surface \(S_i\) leaves that surface unchanged. If the centres, transported to the original surface, sum to the effective divisor \(C_i\), the new normal bundle is

\[
N_i'=N_i\otimes\mathcal O_{S_i}(-C_i).
\]

Consequently \(d\)-semistability of the modified gluing forces

\[
[C_1]+\phi^*[C_2]=c_1(N_1)+\phi^*c_1(N_2).
\tag{1}
\]

Suppose fixed ample integral classes \(H_i\) on \(S_i\) satisfy \(\phi^*H_2=H_1\). Intersecting (1) with \(H_1\) gives a fixed budget

\[
\sum_j H_1\cdot C_{1,j}+\sum_j H_2\cdot C_{2,j}
=H_1\cdot c_1(N_1)+H_2\cdot c_1(N_2)=:d.
\]

Every summand is a positive integer. Thus there are at most \(d\) blowup centres. For each centre \(C\) on a K3 surface with ample class \(H\), adjunction and the Hodge index theorem give

\[
g(C)=1+\frac{C^2}{2}
\le 1+\frac{(H\cdot C)^2}{2H^2}
\le 1+\frac{d^2}{2H^2}.
\]

A curve blowup changes \(b_2\) by one and \(b_3\) by \(2g(C)\). Therefore this fixed polarized setup bounds the Betti numbers of both modified blocks, and the smoothing formulas above bound the Hodge numbers of their projective smoothings. Repeating the same centre is also covered: it consumes the same positive degree again.

This conclusion assumes fixed \(H_i\) and preservation under the gluing. It is not a uniform bound for arbitrary changing polarizations, arbitrary initial blocks, or all Tyurin degenerations. Infinite-order K3 automorphisms can increase the normal-bundle budget by moving a polarization; projectivity must then be established anew. One cannot assume the required compatible ample classes exist.

## Ruled bridge limitation

Let \(S\) be a projective K3 surface and \(L\in\operatorname{Pic}(S)\). In the quotient convention for \(P=\mathbb P_S(\mathcal O_S\oplus L)\), put \(\xi=c_1(\mathcal O_P(1))\). Its two disjoint sections have divisor classes \(\xi\) and \(\xi-p^*L\), normal bundles \(L\) and \(L^{-1}\), and

\[
K_P=-2\xi+p^*L,\qquad K_P+S_++S_-=0.
\]

This produces a projective two-boundary bridge with any desired inverse normals. It is not a one-boundary anticanonical cap. If a Bini–Favale boundary has normal \(L^{-1}\) with \(L\) ample, the section with normal \(L\) can match it, but the remaining section again has normal \(L^{-1}\). A chain of these bridges merely transports the original need for an ample-normal cap. Automorphisms preserve ampleness and the square \(L^2\), so they do not change this conclusion.

For the Bini–Favale normal class \(L=p^*(\gamma+(n+1)f)\), \(L^2=4n+2\). Any smooth projective one-boundary cap \(V\) with \(S\in|-K_V|\) and \(N_{S/V}\simeq L\) is weak Fano: \(-K_V=S\) is nonnegative on every curve outside \(S\), positive on every curve in \(S\), and has positive cube \(L^2\). The degree bound \( (-K_V)^3\le72\) from [Jiang–Zhang–Zou, Theorem 1.1](https://arxiv.org/html/2510.06856v1#S1) forces \(n\le17\). Thus a ruled bridge cannot rescue the unbounded family in this form.

This argument does not exclude arbitrary multicomponent degenerations whose neighbouring block has additional boundary components, nor modifications of the original boundary normal bundle. A candidate of either kind must supply its full log-canonical relation, all normal-bundle matching relations, and compatible ample classes; these are presently missing construction data.
