# Removal of a Hausdorff-null flat boundary

Date: 2026-10-16. Status: a local extension theorem for the actual pencil across any relatively closed set of zero four-dimensional Hausdorff measure. The proof supplies both local trivialization of the flat monodromy and extension of the holomorphic developing data. The exceptional set need not be analytic, rectifiable, or of Hausdorff dimension strictly less than four.

The result does not produce an initial smooth patch or a Hausdorff bound for its complement. Its consequence is that the maximal locus of flat continuation, if nonempty, cannot have a locally \(\mathcal H^4\)-null residual boundary.

## Flat continuation data

Use the fixed actual pencil \(\mathcal P=(U,V,C)\), whose coefficients are locally integrable functions and which has continuous local potentials. On a flat normal-form chart there are holomorphic functions

\[
\lambda\in\mathbb D,\qquad W_1,W_2,
\]

and real-analytic functions and forms

\[
a_j=\frac{W_j-\lambda\bar W_j}{1-|\lambda|^2},
\qquad
b_j=\frac{dW_j-\bar a_jd\lambda}{\sqrt{1-|\lambda|^2}},
\tag{1}
\]

such that

\[
U=i b_1\wedge\bar b_1,\qquad
V=i b_2\wedge\bar b_2,\qquad
C=i(b_1\wedge\bar b_2+b_2\wedge\bar b_1).
\tag{2}
\]

These are the accepted [flat period coordinates](quotient-null-flat-period-extension.md#period-geometry-of-a-smooth-patch). We allow \(b_1\wedge b_2\) to vanish, provided that it is not identically zero on a connected chart. Thus the chart includes its possible rank-drop set.

A **flat continuation atlas** means such charts with constant flat affine \(SU(1,1)\) transition data, with the fixed two rows in (2). This is stronger than merely saying that the pencil is smooth. It makes the period a section of a flat disk bundle and the primitives \(a_j\) sections with affine monodromy. On a simply connected domain the affine bundle trivializes, giving single-valued \(a_j,\lambda,W_j\).

Here is why the atlas glues across a rank-drop point once it arises by continuation from the actual smooth nondegenerate locus. On a nondegenerate overlap, the fixed pencil determines its two factors up to common phase. The coframe connection is unique: if two connection pairs differ by \((\delta\eta,\delta\zeta)\), then

\[
\delta\eta\wedge b_j+\delta\zeta\wedge\bar b_j=0,\qquad j=1,2.
\]

Their \((2,0)\) parts imply \((\delta\eta)^{1,0}\wedge b_j=0\) for both independent factors, hence \((\delta\eta)^{1,0}=0\). Since \(\delta\eta\) is imaginary, \(\delta\eta=0\); the remaining equations give \(\delta\zeta=0\). Flat frames therefore differ by a constant \(SU(1,1)\) matrix, and their primitives by a constant affine transformation. On each connected overlap, the resulting identities between the real-analytic developing data extend from a nonempty nondegenerate open part to the whole overlap. The transition constants therefore extend across rank drop. This argument concerns compatible continuation charts; it does not assign a flat atlas to an arbitrary smooth degenerate pencil.

## A topological null-set lemma

**Lemma.** Let \(B\subset\mathbb R^6\) be an open Euclidean ball and let \(E\subset B\) be relatively closed with \(\mathcal H^4(E)=0\). Then \(B\setminus E\) is path connected and simply connected.

**Proof.** We first record a product estimate at the critical exponent. If \(A\subset\mathbb R^m\) is bounded with \(\mathcal H^4(A)=0\), and \(K\) is a compact smooth two-dimensional parameter set, then

\[
\mathcal H^6(A\times K)=0.
\tag{3}
\]

Indeed, cover \(A\) by balls of radii \(r_i<\delta\) with \(\sum_i r_i^4<\varepsilon\). For each \(i\), cover \(K\) by at most \(C_Kr_i^{-2}\) sets of diameter at most \(r_i\). The resulting cover of \(A\times K\) has total sixth-power diameter bounded by \(C\sum_i r_i^4<C\varepsilon\). This proves (3) by taking \(\varepsilon,\delta\) to zero. The same argument works with a one-dimensional parameter set and fifth-power diameter.

Let \(\gamma:S^1\to B\setminus E\) be a piecewise smooth loop. A cone from \(\gamma\) to \(a\in B\) meets \(E\) only if

\[
(1-s)\gamma(t)+sa=x
\quad\text{for some }x\in E,\ t\in S^1,\ 0<s\le1.
\]

Equivalently, its bad center belongs to the image of

\[
(x,t,s)\longmapsto
\frac{x-(1-s)\gamma(t)}s.
\tag{4}
\]

Restrict \(s\) successively to \([1/k,1]\). On each such domain (4) is Lipschitz on every smooth segment of \(\gamma\); the other variables are bounded. Equation (3) shows that its image has zero six-dimensional measure. A countable union over \(k\) and the finitely many segments is still null. Choose \(a\in B\) outside this union. Then the entire cone avoids \(E\), including its vertex, and convexity keeps it inside \(B\). It contracts \(\gamma\) in \(B\setminus E\).

For two points \(p,q\in B\setminus E\), the same incidence argument with a constant endpoint in place of \(\gamma(t)\) shows that almost every \(a\in B\) has both segments \([p,a]\) and \([q,a]\) disjoint from \(E\). Thus the complement is path connected. Finally, every continuous loop in the open set \(B\setminus E\) is homotopic there to a piecewise smooth loop: approximate it in finitely many small convex balls whose closures miss \(E\). The preceding cone argument proves simple connectivity. \(\square\)

The zero measure hypothesis, rather than a strict dimension inequality, is exactly what makes the bad-center image null in (3)–(4).

## A scalar extension lemma

**Lemma.** Let \(B\subset\mathbb C^3\) be a ball and \(E\subset B\) relatively closed with \(\mathcal H^4(E)=0\). Every \(f\in\mathcal O(B\setminus E)\) extends uniquely to \(B\). No bound or integrability assumption on \(f\) is required.

**Proof.** Fix \(p\in E\) and choose a smaller closed ball centered at \(p\) and contained in \(B\). Radial projection to the space of complex lines through \(p\) gives

\[
x\longmapsto [x-p]\in\mathbf P^2.
\tag{5}
\]

On each annulus bounded away from \(p\), this map is locally Lipschitz, so the image of \(E\setminus\{p\}\) has zero \(\mathcal H^4\) measure. Since \(\mathbf P^2\) has positive four-dimensional volume, choose a complex line \(\ell\) through \(p\) which meets \(E\), inside the smaller ball, only at \(p\).

Take coordinates \(z=(z',w)\in\mathbb C^2\times\mathbb C\) centered at \(p\), with \(\ell=\{z'=0\}\). Choose \(r>0\) so that the circle

\[
\Gamma=\{z'=0,\ |w|=r\}
\]

lies in the smaller ball. It is compact and disjoint from \(E\). Hence, after shrinking \(\varepsilon>0\), a neighborhood of

\[
\{|z'|<\varepsilon,\ |w|=r\}
\]

is contained in \(B\setminus E\), and the whole closed product cylinder is contained in \(B\). Define, for \(|z'|<\varepsilon\) and \(|w|<r\),

\[
F(z',w)=\frac1{2\pi i}
\int_{|\zeta|=r}\frac{f(z',\zeta)}{\zeta-w}\,d\zeta.
\tag{6}
\]

This is holomorphic in all three variables. The projection of \(E\) in the product cylinder to the \(z'\)-space is \(\mathcal H^4\)-null because projection is Lipschitz. Therefore, for almost every \(z'\), the entire vertical disk misses \(E\), and the ordinary Cauchy formula gives \(F(z',w)=f(z',w)\).

The set of these transverse parameters is dense. At any point of the cylinder outside \(E\), continuity of \(f\) and \(F\), using nearby good parameters, gives the same equality. Thus \(F\) extends \(f\) near \(p\). These local extensions agree on overlaps by their equality on the dense complement of \(E\), and give the unique extension to \(B\). \(\square\)

The classical Hausdorff-null removal statement is explicitly recorded, with attribution to Shiffman, in [Stout, *Removable sets for holomorphic functions of several complex variables*, Publicacions Matemàtiques 33 (1989), p. 345](https://ddd.uab.cat/pub/pubmat/02141493v33n2/02141493v33n2p345.pdf). The direct proof above is included so that the present theorem requires no external removability hypothesis.

## Removal for the actual pencil

**Theorem.** Let \(B\subset\mathbb C^3\) be a ball and \(E\subset B\) relatively closed with \(\mathcal H^4(E)=0\). Suppose that the actual pencil on \(B\setminus E\) has a flat continuation atlas as above, with generically independent factors. Then the actual pencil on all of \(B\) is a smooth real-analytic pencil given by a flat normal form. The extended factors may drop rank.

**Proof.** The topological lemma makes \(B\setminus E\) simply connected. Trivialize the flat affine bundle there. The developing functions \(a_1,a_2\), the holomorphic period \(\lambda:B\setminus E\to\mathbb D\), and

\[
W_j=a_j+\lambda\bar a_j
\]

are single-valued. The \(W_j\) are holomorphic by the accepted flat normal form.

The scalar lemma extends \(W_1,W_2,\lambda\) holomorphically to \(B\). The extension of \(\lambda\) satisfies \(|\lambda|\le1\), by continuity from the dense complement. It cannot attain modulus one in \(B\), because the maximum principle would make it a constant of modulus one, contradicting its original values in \(\mathbb D\). Consequently \(1-|\lambda|^2\) is bounded below by a positive constant on every compact subset of \(B\).

Use (1)–(2) with the extended data to define \(\mathcal Q\) on \(B\). It is real analytic and closed. For example, for every real linear combination \(W=sW_1+tW_2\), its associated rank-one current has the potential

\[
\frac{|W|^2-\operatorname{Re}(\lambda\bar W^2)}
{1-|\lambda|^2};
\tag{7}
\]

polarization supplies all three entries. On \(B\setminus E\) it agrees with \(\mathcal P\).

Since \(\mathcal H^4(E)=0\), the set \(E\) has zero six-dimensional Lebesgue measure. Both \(\mathcal P\) and \(\mathcal Q\) have absolutely continuous order-zero coefficients. Their equality off \(E\) therefore implies equality as currents on all of \(B\). No separate secant-current argument or bound on the amplitude near \(E\) is needed.

The real-analytic rank function is nonzero somewhere because the original atlas has generic independence. Its zero set has Lebesgue measure zero, but need not be discarded from the extended chart. \(\square\)

## Consequence for a maximal continuation locus

Let \(G\) be a nonempty maximal open locus obtained by continuing an actual smooth nondegenerate flat patch using compatible charts (1)–(2). Include the rank-drop points inside each chart, and write \(E=X\setminus G\).

If a coordinate ball \(B\) satisfies \(\mathcal H^4(E\cap B)=0\), then the theorem fills that ball. The new chart agrees with the existing atlas on the connected set \(B\setminus E\); the overlap argument extends its transition identities. Maximality consequently gives \(B\subset G\). Thus

\[
\boxed{
p\in E\quad\Longrightarrow\quad
\mathcal H^4(E\cap B)>0
\text{ for every coordinate ball }B\ni p.
}
\tag{8}
\]

Here the right-hand side permits infinite measure. In particular, a nonempty residual set cannot have Hausdorff dimension strictly less than four, nor can it have zero four-dimensional measure at the critical dimension. The conclusion is local and does not use finite \(\pi_1(X)\), divisor positivity, or global monodromy control.

For the actual compact projective threefold with finite fundamental group, \(G=X\) is impossible. Indeed a global flat atlas has finite linear monodromy; on a finite étale cover its period is a global disk-valued holomorphic function and is constant. The resulting globally defined closed holomorphic one-forms vanish because that cover has finite fundamental group. This contradicts generic independence, exactly as in [the analytic-boundary argument](quotient-null-flat-period-extension.md#global-conclusion). Therefore any nonempty maximal continuation locus in the actual residual setting has a nonempty complement satisfying (8).

## Remaining geometric gap

This theorem does not prove that \(E\) is a divisor. The [shell proof](quotient-null-hartogs-filling.md#shell-extension-theorem) works unchanged for a compatible flat continuation atlas with generic rank two on the shell: the flat affine bundle trivializes there, its holomorphic data extend, and strictness of the secant current is needed only almost everywhere where the extended factors are independent. Thus the shell need not be everywhere nondegenerate. Applied to \(G\), this gives the Hartogs condition with a two-dimensional fiber shell and a one-dimensional base. In the conventions of [Pawlaschyk–Shcherbina, Definition 2.1–2.2](https://link.springer.com/article/10.1007/s10231-025-01619-3), this is Rothstein \(1\)-pseudoconvexity of \(G\), or \(1\)-pseudoconcavity of \(E\). Ordinary pseudoconvexity in complex dimension three has index \(2\), so the indices cannot be interchanged when applying a divisor recognition theorem.

Finite mass of the actual positive closed currents supplies neither locally finite \(\mathcal H^4(E)\) measure nor an identity making \(E\) the support of one of those currents. A positive closed current of bidimension \((1,1)\) with finite mass can also have zero Lelong density everywhere, so finite mass alone does not provide the positive density needed by analytic support theorems. No such density estimate has been proved for this continuation boundary.

The new obstruction is therefore precise: after an initial smooth patch is found, any surviving rough boundary must retain positive four-dimensional Hausdorff measure in every neighborhood. Obtaining finite measure plus the correct analytic continuation or density structure remains separate work.
