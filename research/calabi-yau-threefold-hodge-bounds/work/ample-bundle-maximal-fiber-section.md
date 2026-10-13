# Maximal contraction fiber and a quotient line bundle

Date: 2026-10-14.

Status: rank-independent adaptation of a published argument, pending independent review. This supplies a restriction in the higher-degree excess-two branch.

## Statement

Let \(Y\) be a smooth complex Fano \(n\)-fold with \(\operatorname{Pic}(Y)=\mathbb Z[M]\), and let \(E\) be an ample vector bundle. Let \(\mathcal H\) be a proper covering family of minimal free rational curves, of anticanonical degree \(\ell\), and suppose that the minimum summand degree of \(E\) on a general member is one.

On \(Z=\mathbf P_Y(E)\), write \(\xi=c_1(\mathcal O_Z(1))\), and suppose

\[
D=\ell\xi+\pi^*K_Y
\]

is nef and supports a contraction \(\varphi\), with the minimal lifts of \(\mathcal H\) contracted by \(\varphi\). If an irreducible component \(V\) of a \(\varphi\)-fiber has dimension \(n\), then \(V\) is a section of \(\pi\) and corresponds to a quotient

\[
E\twoheadrightarrow L,\qquad L\cdot C=1
\]

for a general member \(C\) of \(\mathcal H\). In particular,

\[
M\cdot C=1.
\]

Thus, in the remaining excess-two branch with \(M\cdot C=d>1\), every \(\varphi\)-fiber component has dimension at most \(n-1\).

## Source and rank scope

The model is Kanemitsu, *Classification of Mukai pairs with corank 3*, [arXiv:1704.04995](https://arxiv.org/pdf/1704.04995), Lemma 1.18 and its proof, printed pages 9–10. The lemma is stated within that paper's rank-\((n-2)\) setting. Its proof of the section assertion uses finite projection, minimal sections over a rational curve, purity of the branch locus, and simple connectedness of the Fano base. None of these steps uses that rank equality.

The argument below records precisely the hypotheses needed to apply those steps here. It does not invoke the published lemma with an enlarged unstated scope.

## Finite projection and the curve restriction

Every curve in a \(\varphi\)-fiber has \(D\)-degree zero, whereas \(D\) has positive degree on every \(\pi\)-vertical curve. Hence \(\pi|_V\) has no positive-dimensional fiber. It is finite, and the dimension assumption makes it surjective onto \(Y\).

Let \(\nu:\overline V\to V\) be the normalization and \(g=\pi\circ\nu:\overline V\to Y\). This is again finite and surjective. The set

\[
S=g(\operatorname{Sing}\overline V)
\]

has codimension at least two in \(Y\).

Take a general member of \(\mathcal H\), with normalization \(f:\mathbf P^1\to C\). It avoids \(S\); one also takes the usual general smooth member of the minimal free family. Write

\[
f^*E=\mathcal O_{\mathbf P^1}(1)^{\oplus k}
\oplus\bigoplus_\alpha\mathcal O_{\mathbf P^1}(a_\alpha),
\qquad a_\alpha>1.
\]

On \(\mathbf P_{\mathbf P^1}(f^*E)\), the pullback of \(D\) is

\[
\ell\bigl(\xi_f-p^*\mathcal O_{\mathbf P^1}(1)\bigr).
\]

Every curve arising from \(V\) over \(C\) has zero intersection with this divisor. Such a curve must be a minimal section. To see this directly, twist \(f^*E\) by \(\mathcal O(-1)\). A degree-zero quotient on the normalization of a curve dominating \(\mathbf P^1\) annihilates every positive-degree summand. The curve therefore lies in

\[
\mathbf P_{\mathbf P^1}(\mathcal O^{\oplus k})
\simeq \mathbf P^1\times\mathbf P^{k-1}.
\]

The tautological degree-zero condition makes its second projection constant. Its reduced image is consequently \(\mathbf P^1\times\{q\}\). Distinct such sections are disjoint.

## Elimination of branching

Suppose \(g\) is not étale. Purity gives a branch divisor \(B\subset Y\). Since \(\rho(Y)=1\), a general member \(C\) of the covering family meets \(B\), is not contained in \(B\), and avoids \(S\).

Over \(C\), the preceding description gives disjoint degree-one sections. If their number is \(m\), the number of geometric points in a fiber of \(g\) over \(C\) is therefore at least \(m\), and equals \(m=\deg g\) over a general point of \(C\). On the other hand, over \(Y\setminus S\) the source and target are smooth, so the finite map is flat, and a branch point has fewer than \(\deg g\) geometric preimages. This contradicts the section description at a point of \(C\cap B\).

Thus \(g\) is étale. A smooth Fano manifold is simply connected, so the connected cover \(\overline V\to Y\) is an isomorphism. Its composite with \(\overline V\to V\hookrightarrow Z\) is a section of \(\pi\); its image is \(V\).

Let \(E\twoheadrightarrow L\) be the corresponding quotient line bundle. The section restricts to a minimal section over \(C\), so \(L\cdot C=1\). Write \(L=aM\). Since \(E\) is ample, \(L\) is ample and \(a>0\). Therefore

\[
1=L\cdot C=a(M\cdot C),
\]

forcing \(a=1\) and \(M\cdot C=1\).

## Consequence for the small excess-two contraction

In the present application \(n=r+3\), \(\ell=r+2\), and the second ray has length \(r\). An exceptional component of codimension two has, by the fiber-locus inequality,

\[
\dim F\geq r+1=n-2.
\]

When \(d=M\cdot C>1\), the lemma removes dimension \(n\). Hence only dimensions \(n-2\) and \(n-1\) remain. The separate argument in [excess-two-small-contraction-minimal-fiber-exclusion.md](excess-two-small-contraction-minimal-fiber-exclusion.md) removes the general fiber dimension \(n-2\) on the exceptional component swept by minimal lifts.

The later joining-line argument in [excess-two-small-contraction-exclusion.md](excess-two-small-contraction-exclusion.md) uses the upper bound \(n-1\) proved here and excludes the entire small branch for \(n\geq11\) and \(d>1\). That additional argument, rather than the maximal-fiber lemma alone, proves small-contraction exclusion.
