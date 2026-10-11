# Conic model and bounded link topology

Date: 2026-10-12. Status: derived theorem for the precise smooth-K3 chain class below. This closes the arbitrary-internal-link gap left in [link-topology-projectivity.md](link-topology-projectivity.md); it is not a boundedness theorem for all Calabi–Yau threefolds.

## Statement

Consider proper analytic semistable degenerations with smooth total space, reduced SNC central fiber, and strict projective Calabi–Yau threefold as smooth fiber. Assume that every central component is a smooth projective threefold, every connected double surface is a smooth K3 surface, there are no triple intersections, and on every component \(V\) its reduced double boundary \(D_V\) satisfies

\[
K_V+D_V\sim0.
\]

Suppose one component is a Bini–Favale block \(Y_n\), \(n\ge1\), with its single anticanonical K3 boundary and normal \(-L_n\). Then the Hodge pairs of all such smooth fibers lie in a finite set, even when the internal components are arbitrary smooth log Calabi–Yau links and the number of components is unrestricted.

The result also allows ordinary blowups of smooth curves in the distinguished block's boundary: these curves enter the same effective normal budget and have bounded total topological contribution.

The proof uses four established inputs within this research unit:

* The central fiber is a chain; its internal links are birational to a K3 surface times \(\mathbb P^1\), and the two boundary K3 surfaces are isomorphic. See [multicomponent-link.md](multicomponent-link.md).
* Each internal link has an effective integral normal defect, and zero defect characterizes a split \(\mathbb P^1\)-bundle. See [link-topology-projectivity.md](link-topology-projectivity.md).
* The terminal cap has normal \(L_n+E\) for an effective divisor \(E\), so \(n\le17\). See [multicomponent-gluing.md](multicomponent-gluing.md).
* These terminal cap varieties form a bounded family. See [cap-boundedness.md](cap-boundedness.md).

The additional argument here constructs a conic model for every link and proves a uniform cohomological bound for its smooth \(K\)-equivalent models.

## Conic model

Let \(V\) be a smooth projective threefold with disjoint smooth K3 divisors \(D_0,D_\infty\), satisfying \(K_V+D_0+D_\infty\sim0\). Identify both boundaries with \(S\) through the birational ruling. Put

\[
N_0=N_{D_0/V},\qquad N_\infty=N_{D_\infty/V}.
\]

The torus action and its two open Białynicki–Birula cells give

\[
U_0=\operatorname{Tot}(N_0),\qquad
U_\infty=\operatorname{Tot}(N_\infty).
\]

Their generic fiber coordinates satisfy \(uv=f\), where \(f\) is a rational section of \(N_0\otimes N_\infty\) with divisor \(-E\), for an effective integral divisor \(E\). Thus

\[
N_0\otimes N_\infty\simeq\mathcal O_S(-E).
\]

Choose the resulting identification so that \(f=1/s_E\), where \(s_E\) is the canonical section of \(\mathcal O_S(E)\). Define

\[
X_E=\{xy=s_Ez^2\}
\subset
\mathbb P_{S,\mathrm{lines}}
\bigl(N_0^{-1}\oplus N_\infty^{-1}\oplus\mathcal O_S\bigr).
\tag{1}
\]

The projective bundle in (1) parametrizes lines. Equivalently it is the quotient-convention bundle \(\mathbb P_{S,\mathrm{quot}}(N_0\oplus N_\infty\oplus\mathcal O_S)\). This convention fixes the signs of both end normals.

On the chart \(x\ne0\), set \(u=z/x\). Then \(u\) is a fiber coordinate in \(N_0\), and \(y/x=s_Eu^2\); this entire chart is \(\operatorname{Tot}(N_0)\). The chart \(y\ne0\) is likewise \(\operatorname{Tot}(N_\infty)\), with \(v=z/y\). Their overlap is exactly the punctured line bundle above \(S\setminus\operatorname{Supp}E\), and the transition is \(uv=1/s_E\).

The same is true for the two cells in \(V\). The transition agrees on the generic fiber and therefore on its domain by separatedness. On any intersection of the cells, the identity \(s_Euv=1\) excludes points over \(E\). Conversely, over \(S\setminus E\), inversion gives morphisms between the punctured cells, which agree with their inclusions into \(V\) by separatedness. Thus \(V\) and \(X_E\) share an open neighborhood of the **entire union of their two boundary divisors**.

The conic \(X_E\) is normal and Gorenstein. Away from the two smooth end charts, its local equation is

\[
xy=g(s,t)
\]

with \(g\ne0\). This is an integral hypersurface, and its singular locus has codimension at least two, so the Cohen–Macaulay and regular-in-codimension-one criterion gives normality. Write \(B_E\) for its two end sections. The residue construction, or adjunction, gives

\[
K_{X_E}+B_E\sim0.
\tag{2}
\]

More precisely, the rational form which on an end chart is \(\beta\wedge du/u\), with \(\beta\) the K3 two-form, has divisor \(-B_E\). On the chart \(z=1\), its expression is, up to sign, the hypersurface residue \(\beta\wedge dx/x\), which generates the dualizing sheaf away from the end boundary.

## Crepant comparison

**Lemma.** The smooth link \(V\) is \(K\)-equivalent to \(X_E\).

**Proof.** Use the same rational logarithmic volume form on their common function field, so that

\[
K_V=-D_0-D_\infty,\qquad K_{X_E}=-B_E
\]

as actual Cartier divisors. On a common smooth resolution

\[
p:W\longrightarrow V,\qquad q:W\longrightarrow X_E,
\]

the boundary pullbacks agree. Indeed, a divisorial valuation has center in one boundary if and only if it has center in the corresponding boundary on the other model: both models contain the same open neighborhoods of their entire boundaries, and proper separated models give a unique center. In those common neighborhoods the boundary ideals are identical, so their valuation orders agree. All remaining valuations have boundary order zero on both sides. Hence

\[
p^*(D_0+D_\infty)=q^*B_E,
\qquad p^*K_V=q^*K_{X_E}.
\tag{3}
\]

This is \(K\)-equivalence. In particular \(X_E\) is canonical: its discrepancies equal those of the smooth model \(V\). No assertion that the rational map \(V\dashrightarrow X_E\) is a morphism is needed. \(\square\)

## Cohomological comparison

**Lemma.** Let \(X\) be a normal projective canonical variety over \(\mathbb C\), and let \(R\to X\) be any smooth projective resolution. If \(V\) is a smooth projective variety \(K\)-equivalent to \(X\), then

\[
b_i(V)\le b_i(R)\qquad (i=2,3).
\tag{4}
\]

**Proof.** Write

\[
K_R=q^*K_X+A_R,
\qquad A_R\ge0.
\]

Suppose a prime divisor \(F\) on \(V\) does not occur as a prime divisor on \(R\). It is then exceptional over smooth \(R\), so its ordinary discrepancy satisfies \(a(F,R)\ge1\). Effectivity of \(A_R\) gives

\[
a(F,X)=a(F,R)+\operatorname{ord}_F(A_R)\ge1.
\]

But \(K\)-equivalence gives \(a(F,X)=a(F,V)=0\), a contradiction. Therefore the inverse of \(R\dashrightarrow V\) extracts no divisors. There is a common smooth open set \(U\) such that

\[
\operatorname{codim}_V(V\setminus U)\ge2.
\]

Local cohomology with supports in complex codimension at least two vanishes in degrees below four. Consequently

\[
H^2(V,\mathbb Q)\simeq H^2(U,\mathbb Q),
\qquad
H^3(V,\mathbb Q)\hookrightarrow H^3(U,\mathbb Q).
\]

For either smooth projective compactification \(V\) or \(R\), the image of its degree-\(i\) cohomology in \(H^i(U,\mathbb Q)\) is exactly the weight-\(i\) part \(W_iH^i(U,\mathbb Q)\). This is [Deligne, *Théorie de Hodge II*, Corollary 3.2.17, printed page 39](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=36). Thus the image from \(R\) has dimension \(b_i(V)\), proving (4). \(\square\)

This proof does not identify \(b_2\) with the Picard number. The transcendental part of K3 cohomology is included in the weight-filtration argument.

**Corollary.** Smooth projective varieties \(K\)-equivalent to members of a bounded projective canonical family have uniformly bounded \(b_2\) and \(b_3\).

To see this, stratify the parameter space into finitely many locally closed subsets over which resolutions can be spread to smooth projective families. Resolve the generic fiber, spread the resolution to a dense open subset, and continue over its closed complement by Noetherian induction. The construction is given explicitly in [Abramovich–Hassett, *Stable varieties with a twist*, proof of Lemma A.2.1, arXiv pages 28–29](https://arxiv.org/pdf/0904.2797#page=28). Proper smooth families have constant Betti numbers on each connected stratum, so their resolution fibers have uniformly bounded Betti numbers. Apply (4).

## Bounded conic parameter

In the chain, use the final cap \(Z\) and its anticanonical K3 divisor \(S\). Cap boundedness also bounds the pairs \((Z,S)\): after smooth stratification of a bounded family of \(Z\), the relative anticanonical linear systems form finite-type parameter spaces, and the smooth-divisor condition is open. Choose a bounded very ample polarization on these cap families and restrict it to \(S\), calling the restriction \(H\).

Put \(M=\mathcal O_S(S)\). There is a uniform integer \(B\) with

\[
0<H\cdot M\le B.
\tag{5}
\]

Transport every boundary class and every link defect to this final \(S\). If the left cap is unchanged, the positive classes encountered along the chain are

\[
P_j=L_n+E_1+\cdots+E_j,
\qquad
P_k=M,
\tag{6}
\]

where every \(E_j\) is effective. Since \(L_n\) is globally generated and ample, it has an effective representative. Hence every \(P_j\), every \(E_j\), and every partial sum in (6) has \(H\)-degree at most \(B\). This choice of \(H\) comes from the final cap; arbitrary gluing automorphisms do not change (5) or effectivity of the transported summands.

For clarity, bounded degree suffices here even for nonreduced divisors. If \(F=\sum m_aC_a\ge0\) is a Cartier divisor on a polarized K3 surface with \(H\cdot F\le B\), then

\[
\sum m_a\le B,\qquad
C_a^2\ge-2,\qquad C_a\cdot C_b\ge0\quad(a\ne b).
\]

Therefore

\[
-2B^2\le F^2\le\frac{B^2}{H^2}.
\tag{7}
\]

The upper bound is the Hodge index theorem. The Hilbert polynomial of \(F\) as a subscheme of \(S\) is

\[
\chi(\mathcal O_F(tH))=t(H\cdot F)-\frac12F^2.
\tag{8}
\]

Equations (7)–(8) leave finitely many possibilities. Since the polarized K3 surfaces \((S,H)\) already belong to a bounded family, relative Hilbert schemes parameterize all required effective Cartier divisors in finite type.

An internal link has normals \(P_{j-1}\) and \(-P_j\), and defect \(E_j=P_j-P_{j-1}\). Choose one effective representative for \(L_n\); then the divisors representing all \(P_j\) may be chosen as the nested sums in (6). Thus the line bundles and sections entering (1) belong to a finite-type family as well. The resulting conics \(X_{E_j}\) form a bounded projective family. The preceding corollary gives uniform bounds on \(b_2(V_j)\) and \(b_3(V_j)\) for every arbitrary smooth internal link occurring in these chains.

## Chain length and smoothing topology

Every nonzero defect consumes at least one unit of the integral degree \(H\cdot\sum E_j\le B\). There are therefore at most \(B\) non-bundle internal links. Zero-defect links are split bundles, whose insertion contributes zero to both smoothing Hodge numbers by the restriction-map calculation in [link-topology-projectivity.md](link-topology-projectivity.md).

One can eliminate these bundle contributions directly from the cohomological formula. This does not require asserting that the shortened central fiber itself admits a smoothing. After this algebraic cancellation, at most \(B\) internal links remain.

The original Bini–Favale cap has \(1\le n\le17\), hence lies in a bounded family, while the final cap is bounded by the cap theorem. Every remaining internal link has bounded \(b_2,b_3\). All these components have \(b_1=0\) and \(b_5=0\), so their Euler characteristics

\[
e(V)=2+2b_2(V)-b_3(V)
\]

are bounded as well. For a chain with \(m\) edges, the semistable smoothing formulas are

\[
h^{1,1}(X_t)=\sum_i b_2(V_i)-\operatorname{rank}\delta-m,
\qquad
e(X_t)=\sum_i e(V_i)-48m,
\]

where \(\delta\) is the difference-of-restriction map on full rational \(H^2\). After bundle cancellation, every term ranges over a finite set. Since

\[
h^{2,1}(X_t)=h^{1,1}(X_t)-\frac12e(X_t),
\]

the smoothing Hodge pairs form a finite set.

If the distinguished block was modified by ordinary boundary-curve blowups, their transported centers are additional effective summands in (6). Their number is at most \(B\), and adjunction plus the Hodge index theorem bounds their total genus by \(B+B^2/(2H^2)\). The standard blowup formulas therefore bound their additional \(b_2\) and \(b_3\), proving the stated extension.

## Scope

This theorem rules out unbounded Hodge growth within the specified Bini–Favale completion mechanism, including arbitrary smooth internal links, arbitrary gluing isomorphisms, and arbitrarily many pure bundle insertions. It gives a qualitative bound; no numerical maximum for the smoothing Hodge sum is extracted.

The argument depends on smooth K3 double surfaces, absence of triple intersections, the componentwise log Calabi–Yau relation, and a proper semistable smoothing with strict projective Calabi–Yau general fiber. It neither supplies such a smoothing nor reduces every projective Calabi–Yau threefold to this class. Singular boundary, triple-locus, and unrelated construction mechanisms remain outside the theorem.
