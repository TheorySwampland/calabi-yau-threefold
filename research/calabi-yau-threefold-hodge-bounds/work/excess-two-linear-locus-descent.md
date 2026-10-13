# Linear-locus descent in the excess-two small-contraction branch

Date: 2026-10-14.

Status: the descent lemma and the conditional exclusion below are proved here, pending review. This note alone does not close the higher-degree small-contraction branch. The subsequent [joining-line argument](excess-two-small-contraction-exclusion.md) does close it under the established contraction hypotheses, by proving generic linearity directly and using a quotient away from codimension two; it needs neither missing normality nor global equidimensionality.

## Setting

Let \(Y\) be a smooth Fano manifold with \(\operatorname{Pic}(Y)=\mathbf Z[M]\), where \(M\) is ample, and let \(E\) be ample of rank \(r\), with

\[
\dim Y=r+3,\qquad \det E=-K_Y=iM,\qquad r\ge8.
\]

Fix an unsplit covering family \(H\) of minimal free rational curves whose anticanonical degree is \(r+2\). Write \(d=M\cdot C\), so \(id=r+2\). The branch of interest has \(d>1\). Put \(Z=\mathbf P_Y(E)\), using the quotient convention, and let \(\xi=\mathcal O_Z(1)\). Assume the second extremal contraction \(\varphi\) is birational and contracts the minimal lifts. Its supporting divisor is proportional to

\[
D=d\xi-\pi^*M.
\]

In the splitting type

\[
f^*E=\mathcal O_{\mathbf P^1}(2)^{\oplus2}\oplus\mathcal O_{\mathbf P^1}(1)^{\oplus(r-2)},
\]

the minimal lifts over a member \(f:\mathbf P^1\to Y\) sweep a copy of \(\mathbf P^1\times\mathbf P^{r-3}\). Its fiber over a point of the curve is a linear \(\mathbf P^{r-3}\) in the corresponding \(\mathbf P^{r-1}\)-fiber of \(\pi\).

If an exceptional component \(A\subset Z\) containing these lifts has codimension two and dominates \(Y\), its generic fiber has dimension \(r-3\). Consequently, the linear spaces supplied by the minimal curves are full-dimensional components of its generic geometric fiber. This does not show that there is only one such component, nor that every special fiber has the generic dimension.

## Descent lemma

Let \(Y\) be an integral normal complex variety, \(E\) a vector bundle of rank \(r\), and \(A\subset\mathbf P_Y(E)\) an integral reduced closed subvariety dominating \(Y\). Suppose:

* The geometric generic fiber of \(A\to Y\) is a linear \(\mathbf P^k\).
* Every geometric fiber has dimension at most \(k\).

Then there is a locally free quotient \(E\twoheadrightarrow Q\) of rank \(k+1\) such that \(A=\mathbf P_Y(Q)\).

To prove this, view the generic plane as a rational section of the relative Grassmannian of rank-\(k+1\) quotients of \(E\), and take the reduced closure \(\Gamma\) of its graph. The universal plane over \(\Gamma\) is contained in \(A\): this holds over the generic point and hence on the closure. Therefore every closed point of \(\Gamma_y\) represents a linear \(\mathbf P^k\) contained in \(A_y\). By the dimension hypothesis, each such plane is an irreducible component of \((A_y)_{\mathrm{red}}\). There are finitely many of them. Hence \(\Gamma\to Y\) is proper and quasi-finite, so finite. It is birational, and \(Y\) is normal, so it is an isomorphism. Pull back the universal Grassmannian quotient. The resulting \(\mathbf P_Y(Q)\) and \(A\) have the same generic fiber; since both are integral closed subvarieties, they agree.

No flatness assumption on \(A\to Y\), and no reducedness assumption on its special fibers, is needed. The final finite-birational step is the standard normality criterion; see [Stacks, Lemma 33.17.3](https://stacks.math.columbia.edu/tag/0BFP).

## A sufficient normality hypothesis

Set \(k=r-3\). Suppose \(A\) is normal, every fiber has dimension \(k\), and the geometric generic fiber contains a linear \(\mathbf P^k\). Then the descent lemma applies.

Indeed, the generic fiber is normal, and over a characteristic-zero field it is geometrically normal; see [Stacks, Lemma 33.10.3](https://stacks.math.columbia.edu/tag/038O). Its geometric irreducible components are conjugate under the absolute Galois group. Since one component is a plane, they all are. Any two such planes in \(\mathbf P^{r-1}\) intersect because

\[
2(r-3)\ge r-1\qquad(r\ge5).
\]

Distinct components of a normal scheme cannot intersect. Thus there is exactly one plane.

The resulting exact sequence has the form

\[
0\longrightarrow K\longrightarrow E\longrightarrow Q\longrightarrow0,
\qquad \operatorname{rk}K=2,\quad \operatorname{rk}Q=r-2.
\]

Ampleness of \(E\) implies ampleness of \(Q\). It does not by itself imply ampleness of \(K\).

## Conditional exclusion of a compatible quotient

Suppose such a quotient exists globally and is compatible with every member of the chosen chain-connecting family \(H\), in the sense that

\[
f^*Q\simeq\mathcal O_{\mathbf P^1}(1)^{\oplus(r-2)}
\]

and its projectivization is the minimal-lift locus along \(f\). Then \(d=1\). In particular, this configuration cannot occur in the branch \(d>1\).

For the proof, take any point \(z\in\mathbf P_Y(Q)\). A member of \(H\) through \(\pi(z)\) lifts through \(z\) to a minimal section of \(\mathbf P(Q)\) and is contracted by \(\varphi\). Repeating along a chain of members of \(H\) shows that the \(\varphi\)-fiber through \(z\) projects onto \(Y\). The chosen family chain-connects \(Y\): the standard Picard-number-one argument is recalled in the proof of Proposition 1.7 of [Kanemitsu, arXiv version](https://arxiv.org/pdf/1704.04995), where chain connectedness uses only that the family is unsplit and covering and that the Picard number is one.

The restriction of \(\pi\) to a \(\varphi\)-fiber is finite, since the two contractions have distinct extremal rays. We have therefore produced a closed subvariety \(V\subset Z\), contained in a \(\varphi\)-fiber, which maps finitely and surjectively onto \(Y\).

The finite-cover argument in the proof of Kanemitsu's Lemma 1.18 now applies verbatim: although the lemma is stated for a different rank, this part of its proof only uses the finite map, simple connectedness of the Fano base, the supporting divisor, and the minimal splitting on the chosen rational curves. For completeness, over the normalization of a general member \(C\) of \(H\), every curve in the inverse image of \(C\) has \(D\)-degree zero. On \(\mathbf P(f^*E)\), these are precisely minimal sections in the \(\mathcal O(1)\)-quotient locus. The normalization of \(V\) can consequently have no branch divisor: a general minimal curve avoids the image of its singular locus, meets every nonzero divisor on the Picard-number-one base, and its inverse-image sections contradict branching by the fiber-cardinality argument in that proof. Purity and simple connectedness make the finite cover an isomorphism.

Thus \(V\) is a section of \(\pi\), corresponding to a line-bundle quotient \(E\twoheadrightarrow L\) with \(L\cdot C=1\). Writing \(L=aM\), ampleness gives \(a>0\), and

\[
ad=1.
\]

Therefore \(d=1\).

A weaker immediate numerical consequence, before using the contraction, is

\[
d\mid(r-2),\qquad d\mid(r+2),\qquad d\mid4,
\]

because \(\det Q=aM\) has degree \(r-2\) on \(C\). Thus compatible global descent already restricts \(d>1\) to \(2\) or \(4\); the finite-cover argument excludes both.

## Why the dimension argument does not complete descent

Even over a simply connected base, an integral codimension-two family can have several generic linear components and a ramified component cover. In \(\mathbf A^1_t\times\mathbf P^{r-1}\), take homogeneous coordinates containing \(x,y,z\) and set

\[
A=\{x=0,\ y^2=t z^2\}.
\]

This is integral. For \(t\ne0\), its geometric fiber is the union of the two planes

\[
\{x=0,\ y=\sqrt t\,z\}\quad\text{and}\quad
\{x=0,\ y=-\sqrt t\,z\},
\]

both of dimension \(r-3\). Over \(t=0\), the scheme-theoretic fiber is a doubled plane. The component cover is \(s^2=t\), so it is branched. This example is only a counterexample to the proposed descent inference; it is not asserted to arise from the Fano contraction under study.

Two source-based shortcuts also require additional hypotheses:

* [Höring–Novelli, Theorem 1.4](https://math.univ-cotedazur.fr/~hoering/articles/a18-relative-cms.pdf) gives a projective-bundle description after normalizing an exceptional component in the maximal-length case. The discussion on printed page 4 explicitly does not establish normality of the original general exceptional fiber in the small-contraction case. This does not supply normality of \(A\).
* [Kebekus–Kovács, Theorem 5.1](https://aif.centre-mersenne.org/item/10.5802/aif.2010.pdf) can give irreducibility of the family of minimal curves through a general point when its dimension is at least \((\dim Y-1)/2\). Our numerical dimension satisfies this bound. But Theorem 5.1 assumes Theorem 1.3, including that the entire proper covering family contains no cuspidal curve. Cusplessness has not been proved here.

The remaining targets are therefore precise: obtain unique generic linearity, control special fiber dimensions enough for the Grassmannian graph to be finite, and ensure compatibility with a chain-connecting family. Normality plus equidimensionality would suffice, but neither follows from the present dimension count.
