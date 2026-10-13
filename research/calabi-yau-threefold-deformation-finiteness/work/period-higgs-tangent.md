# The logarithmic base direction in the symplectic Higgs complex

Date: 2026-10-12. Status: an exact calculation of a summand of the logarithmic Higgs deformation complex. Its application to a tame isomonodromic Hodge locus requires a logarithmic deformation-theoretic comparison not proved here. It gives neither finiteness of the prescribed integral representations nor their Hodge realization.

Continuation: [period-filtered-rigidity.md](period-filtered-rigidity.md) supplies that comparison for the fixed-integral-monodromy polarized Hodge locus, using logarithmic filtered deformation theory and the relative polarized flag space. Every realization of the displayed chain is locally isolated. The global finiteness and Hodge-realization questions remain open.

## Result

Use the chain constructed in [period-higgs-realization.md](period-higgs-realization.md): on \(C=\mathbf P^1\), with fourteen marked points \(\Sigma\), put

\[
K_{\log}=K_C(\Sigma)=\mathcal O_C(12),\qquad
E=L\oplus M\oplus M^{-1}\oplus L^{-1},
\qquad L=\mathcal O_C(a),\quad M=\mathcal O_C(a+1).
\]

Here \(1\le a\le5\), and the consecutive Higgs arrows are \(\alpha,\beta,\alpha\), where

\[
\alpha\in H^0(ML^{-1}K_{\log}),\qquad
\beta\in H^0(M^{-2}K_{\log}).
\]

Their divisors have disjoint support: \(\alpha\) vanishes at the thirteen conifold points, and \(\beta\) vanishes only in the open curve. Consider the full logarithmic symplectic Higgs complex

\[
\mathcal C^\bullet=
\bigl[\mathfrak{sp}(E)\xrightarrow{[\theta,-]}
\mathfrak{sp}(E)\otimes K_{\log}\bigr].
\tag{1}
\]

The contraction by \(\theta\) defines a morphism from \(T_C(-\Sigma)\), placed in degree zero, to (1). The resulting map

\[
H^1(C,T_C(-\Sigma))
\longrightarrow\mathbb H^1(C,\mathcal C^\bullet)
\tag{2}
\]

is injective. More precisely, it is an isomorphism onto one entire grading summand of the target, of dimension eleven. This holds for all five values of \(a\), including multiple zeros of \(\beta\).

Thus the explicit logarithmic contraction class of every nonzero pointed-base tangent vector is nonzero. The statement concerns the whole two-term complex, including its commutator differential; the middle arrow alone would lose some of these classes in ordinary bundle cohomology.

## Exact sequence

Index the Hodge lines by \(0,1,2,3\), in the displayed order. Let \(\mathfrak g_r\) denote symplectic endomorphisms which move an index by \(r\). Since \(\theta\) moves an index by one, (1) splits as the direct sum of complexes

\[
\mathcal C_r^\bullet=
[\mathfrak g_r\longrightarrow\mathfrak g_{r+1}K_{\log}].
\]

The contraction morphism lands in \(\mathcal C_1^\bullet\). With the symplectic pairing of the earlier construction,

\[
\mathfrak g_1=ML^{-1}\oplus M^{-2}
=\mathcal O_C(1)\oplus\mathcal O_C(-2a-2),
\qquad
\mathfrak g_2=(LM)^{-1}.
\]

In a local frame, an element of \(\mathfrak g_1\) has consecutive entries \((u,v,u)\). Its commutator with \(\theta\) has the two second-diagonal entries \((\beta u-\alpha v,-\beta u+\alpha v)\). Hence this entire summand is

\[
\mathcal C_1^\bullet=
\left[
\mathcal O_C(1)\oplus\mathcal O_C(-2a-2)
\xrightarrow{\ (\beta,-\alpha)\ }
\mathcal O_C(11-2a)
\right].
\tag{3}
\]

The sections \(\alpha\) and \(\beta\) have no common zero. Therefore the following is an exact sequence of locally free sheaves:

\[
0\longrightarrow\mathcal O_C(-12)
\xrightarrow{\ (\alpha,\beta)\ }
\mathcal O_C(1)\oplus\mathcal O_C(-2a-2)
\xrightarrow{\ (\beta,-\alpha)\ }
\mathcal O_C(11-2a)
\longrightarrow0.
\tag{4}
\]

For example, where \(\beta\ne0\), a vector in the kernel is uniquely \((\alpha t,\beta t)\); where \(\alpha\ne0\), the same assertion follows using the other component. Surjectivity follows on these same two open sets. The degree check in (4) is \(1-2a-2-(11-2a)=-12\).

The first map in (4) is exactly contraction by \(\theta\), since \(T_C(-\Sigma)=K_{\log}^{-1}\). Thus it is a quasi-isomorphism

\[
T_C(-\Sigma)[0]\simeq\mathcal C_1^\bullet.
\tag{5}
\]

Taking hypercohomology and using the direct-sum grading proves (2), with

\[
\dim\mathbb H^1(C,\mathcal C_1^\bullet)
=h^1(\mathbf P^1,\mathcal O(-12))=11.
\]

No assumption that the Higgs field is regular nilpotent at every point is used. It is not regular at a conifold point or a zero of \(\beta\). Disjointness of the two zero divisors is the precise input.

## Why ordinary bundle cohomology is insufficient

Projecting contraction to the middle entry gives

\[
H^1(\mathcal O(-12))\xrightarrow{\ \beta\ }
H^1(\mathcal O(-2a-2)).
\]

This map is surjective and its kernel has dimension \(10-2a\), by the exact sequence for the zero divisor of \(\beta\). The outer entries map to \(H^1(\mathcal O(1))=0\). Consequently the map into \(H^1(\mathfrak g_1)\) alone is not injective when \(a<5\). Formula (5) shows exactly why discarding the differential in the Higgs complex gives an incorrect tangent test.

## The remaining comparison

For a smooth proper family of smooth projective varieties, Hu–Sun–Yang–Zuo identify the first-order failure of holomorphicity of the harmonic isomonodromic section with contraction of the Kodaira–Spencer class by the Higgs field. Their theorem concerns compact fibers. It cannot simply be applied to the fourteen-punctured sphere. [*Isomonodromic deformations of Higgs bundles and characterization of the non-abelian Noether–Lefschetz locus*, Proposition 1.3 and §4.3](https://arxiv.org/html/2606.18768v2#S1.SS1).

If the corresponding necessary vanishing criterion is established for our tame, zero-weight, fixed-unipotent-type logarithmic family, (2) would imply that its isomonodromic Hodge locus has no nonzero pointed-base tangent direction. Indeed, any such direction would map to zero in the appropriate deformation complex and hence in the unrestricted complex (1), contradicting injectivity. Establishing the boundary comparison is part of this conditional implication, not a consequence of (4).

Even that local rigidity would not bound the number of isolated integral Hodge realizations as their bases approach the boundary of moduli. The essential-unipotent-neck obstruction in [period-unipotent-neck.md](period-unipotent-neck.md) would remain. The calculation above removes a specific algebraic kernel from this route; it does not supply the missing global compactness theorem.
