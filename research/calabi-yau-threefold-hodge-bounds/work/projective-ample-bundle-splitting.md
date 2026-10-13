# Conditional splitting over projective space

Date: 2026-10-13.

Continuation: the [minimal-lift comparison argument](ample-bundle-minimal-lift-comparison.md) subsequently proves the extra nefness for \(n\geq10\), so the conditional result below becomes unconditional in that range. This note retains the precise nef-to-splitting input.

## Result

Let \(E\) be an ample vector bundle on \(\mathbf P^n\), with

\[
\operatorname{rank}E=n-3,
\qquad
\det E\simeq\mathcal O_{\mathbf P^n}(n+1),
\]

and let \(X\) be the smooth three-dimensional zero locus of a regular section. If \(n\geq8\) and \(E(-1)\) is nef, then \(E\) splits as a sum of line bundles. Consequently, after eliminating linear equations, \(X\) is one of the five usual Calabi–Yau complete-intersection types in a single projective space. In particular,

\[
h^{1,1}(X)=1,
\qquad
h^{2,1}(X)\leq101.
\]

This is a conditional result. Ampleness of \(E\) is part of the setting; nefness of \(E(-1)\) is an additional hypothesis that has not been deduced here.

## Source

Two precise published arguments provide the reduction.

* Akihiro Kanemitsu, [*Classification of Mukai pairs with corank 3*](https://arxiv.org/pdf/1704.04995), Proposition 4.3 in the arXiv version: if \(F\) is nef on \(Y=\mathbf P^n\) or \(Q^n\), \(n\geq3\), and \(c_1(F)+\operatorname{rank}F\leq c_1(Y)\), then \(F\) is globally generated. Here Chern classes are the integer coefficients relative to the ample generator. The proposition is explicitly stated for general \(F\) satisfying this numerical inequality; its scope is broader than the rank-\(n-2\) Mukai pairs classified in the surrounding paper. Its proof uses Le Potier and Kodaira vanishing to establish regularity.
* Andrea Luigi Tironi, [*Nefness of adjoint bundles for ample vector bundles of corank 3*](https://arxiv.org/pdf/1108.4489), Corollary 2.2: a globally generated vector bundle \(V\) on \(\mathbf P^n\) with \(\operatorname{rank}V<n\) and \(c_1(V)=4\) splits if \(n\geq8\). This corollary is a statement about globally generated bundles and does not require the non-nef adjunction hypothesis of the paper's main classification theorem.

Numbering refers to the linked arXiv PDFs. These statements were checked in their complete local text, including the surrounding hypotheses.

## Deduction

Put \(F=E(-1)\). Then

\[
\operatorname{rank}F=n-3,
\qquad
c_1(F)=(n+1)-(n-3)=4,
\qquad
c_1(F)+\operatorname{rank}F=n+1.
\]

If \(F\) is nef, Kanemitsu's proposition applies with equality and gives global generation. Tironi's corollary then gives splitting for \(n\geq8\). Write

\[
F=\bigoplus_{i=1}^{n-3}\mathcal O(a_i),
\qquad
a_i\geq0,
\qquad
\sum_i a_i=4.
\]

Thus \(E=\bigoplus_i\mathcal O(a_i+1)\). Entries \(a_i=0\) give linear equations. They must be linearly independent: otherwise the remaining equations, whose number equals the remaining bundle rank, cannot cut out a scheme of the assumed codimension. Eliminating those equations leaves the positive entries of a partition of \(4\). The resulting list is therefore exhaustive under the stated hypotheses.

| Partition of \(4\) | Threefold type | Degree | Euler characteristic | \(h^{1,1}\) | \(h^{2,1}\) |
| --- | --- | ---: | ---: | ---: | ---: |
| \(4\) | \(X_5\subset\mathbf P^4\) | 5 | −200 | 1 | 101 |
| \(3+1\) | \(X_{4,2}\subset\mathbf P^5\) | 8 | −176 | 1 | 89 |
| \(2+2\) | \(X_{3,3}\subset\mathbf P^5\) | 9 | −144 | 1 | 73 |
| \(2+1+1\) | \(X_{3,2,2}\subset\mathbf P^6\) | 12 | −144 | 1 | 73 |
| \(1+1+1+1\) | \(X_{2,2,2,2}\subset\mathbf P^7\) | 16 | −128 | 1 | 65 |

The Hodge calculation follows directly from the complete-intersection tangent sequence. For multidegree \((d_1,\ldots,d_k)\) in \(\mathbf P^N\), with \(N-k=3\) and \(\sum_i d_i=N+1\),

\[
c(TX)=\frac{(1+H)^{N+1}}{\prod_i(1+d_iH)},
\qquad
\chi(X)=\frac{\prod_i d_i}{3}\left(N+1-\sum_i d_i^3\right).
\]

Lefschetz gives \(h^{1,1}=1\), and \(\chi=2(h^{1,1}-h^{2,1})\) gives the displayed values.

## Gap

Ampleness ensures that \(E|_L\) has only positive splitting summands on every line \(L\subset\mathbf P^n\). Hence \(E(-1)|_L\) is nef on every such line. This linewise conclusion alone does not establish nefness on the whole projective bundle \(\mathbf P(E(-1))\): that would require controlling all its curve classes.

Kanemitsu's Proposition 4.2 establishes the missing nefness for his rank-\(n-2\) Mukai pairs using a comparison theorem. The present rank is \(n-3\), so that proposition cannot simply be invoked. The subsequent [minimal-lift comparison note](ample-bundle-minimal-lift-comparison.md) supplies a separate argument for \(n\geq10\), and closes Hodge boundedness for this projective-space ample-zero-locus subclass. The unrestricted Calabi–Yau threefold boundedness problem remains outside that subclass conclusion.
