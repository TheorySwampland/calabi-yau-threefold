# Excess-two general fiber exclusion

Date: 2026-10-14. Status: new deduction, pending independent review.

## Statement

Let \(Y\) be a smooth complex Fano variety of dimension \(n\geq11\) and Picard number one. Let \(E\) be ample of rank \(r=n-3\), with \(\det E=-K_Y\). Put \(Z=\mathbb P_Y(E)\), with quotient convention and tautological class \(\xi\), so that \(-K_Z=r\xi\). Assume that

\[
D=(r+2)\xi+\pi^*K_Y
\]

is nef and defines the other elementary contraction \(\varphi:Z\to T\), whose length is \(r\). Assume that \(\pi\) is finite on every \(\varphi\)-fiber. These are the already-established comparison hypotheses for the covering degree \(\ell=r+2=n-1\).

**Deduction.** If \(\varphi\) is of fiber type, its smooth general fiber cannot have dimension \(r-1\) or \(r\). Therefore its general fiber has dimension at least \(r+1=n-2\). This deduction does not classify the three remaining dimensions \(n-2,n-1,n\).

The complementary [large-fiber exclusion](excess-two-large-fiber-exclusion.md) handles every general-fiber dimension \(f\geq r+1\). Combined with the present deduction and the lower bound \(f\geq r-1\), it follows that **\(\varphi\) is birational**, pending review of both arguments. The proofs remain separate.

The proof uses the classifications of nef bundles with first Chern class two on projective space and on a high-dimensional quadric. Its additional geometric step is that a surface in the intersection of two projected fibers already fills the relevant image in \(T\).

## Source

* Masahiro Ohno, [*Nef vector bundles on a projective space or a hyperquadric with the first Chern class small*](https://arxiv.org/pdf/1409.4191), Theorem 6.5, printed page 16 in arXiv version 3. On \(\mathbb P^f\), a nef bundle with determinant \(\mathcal O(2)\) is one of two split types, one of three explicit quotient presentations, or an exceptional type confined to \(f=3\).
* Masahiro Ohno, [*Nef vector bundles on a hyperquadric with first Chern class two*](https://arxiv.org/pdf/2312.09470), Theorem 1.1. For \(Q^f\) with \(f\geq7\), the list consists of the same two split types and three quotient presentations. Every additional spinor case has dimension at most six.
* Akihiro Kanemitsu, [*Classification of Mukai pairs with corank 3*](https://arxiv.org/pdf/1704.04995), Corollary 3.3 and proof, and proof of Proposition 6.2, Steps 2–5, in the arXiv numbering. The former supplies the rank-independent restriction argument below. The latter uses chain connectivity by projected general fibers when the base has Picard number one. The present surface argument extends its propagation step from first Chern class one to two; the classification theorem of that paper is not applied to our different rank.

The projective-space/quadric identification follows from the Kobayashi–Ochiai index characterization. The general fiber is smooth by generic smoothness, and adjunction gives \(-K_F=r\xi_F\).

## Restriction

For a smooth general fiber \(F\), write \(j=\pi|_F\) and \(A=\xi|_F\). Define

\[
B=j^*E\otimes A^{-1},\qquad G=\Omega_{Z/Y}|_F.
\]

The relative Euler sequence gives

\[
0\longrightarrow G\longrightarrow B\longrightarrow\mathcal O_F\longrightarrow0.
\]

The equality \(D|_F=0\) gives \(c_1(j^*E)=(r+2)A\), hence

\[
\operatorname{rank}B=r,\qquad \operatorname{rank}G=r-1,\qquad c_1(B)=c_1(G)=2A.
\]

On \(\mathbb P_F(B)\), a positive multiple of its tautological class is the pullback of \(D\), so \(B\) is semiample. The kernel of a trivial quotient of a nef bundle is nef; therefore \(G\) is nef as well. This is exactly the argument in the cited Corollary 3.3 and does not use its rank specialization.

Write \(\theta_F:\mathbb P_F(B)\to T\) for the base-change map followed by \(\varphi\), and put

\[
W_F=\theta_F(\mathbb P_F(B))=\varphi\bigl(\pi^{-1}(j(F))\bigr).
\]

Its image dimension equals the Iitaka dimension of the tautological class. For a bundle \(V\), write \(h_i(V)\) for the quotient-convention Segre class determined by

\[
p_*\zeta^{\operatorname{rank}V-1+i}=h_i(V),\qquad \sum_i h_i(V)=c(V^*)^{-1}.
\]

## Quadric fiber

Suppose \(\dim F=r=:f\). Then \((F,A)=(Q^f,\mathcal O(1))\), with \(f\geq8\), and \(G\) has rank \(f-1\). Ohno's theorem leaves the split types

\[
\mathcal O(2)\oplus\mathcal O^{f-2},\qquad
\mathcal O(1)^2\oplus\mathcal O^{f-3},
\]

and the presentations

\[
\begin{aligned}
&0\to\mathcal O(-1)\to\mathcal O(1)\oplus\mathcal O^{f-1}\to G\to0,\\
&0\to\mathcal O(-1)^2\to\mathcal O^{f+1}\to G\to0,\\
&0\to\mathcal O(-2)\to\mathcal O^{f}\to G\to0.
\end{aligned}
\]

The three presentations would respectively give

\[
c_f(G)=2A^f,\quad (f+1)A^f,\quad 2^fA^f,
\]

contradicting \(\operatorname{rank}G=f-1\). Thus \(G\) splits. Since \(H^1(F,G)=0\), also \(B\simeq G\oplus\mathcal O\). Its tautological class is big: the top Segre class is respectively \(2^fA^f\) or \((f+1)A^f\). Consequently

\[
\dim W_F=\dim\mathbb P_F(B)=2f-1.
\]

But \(\dim T=\dim Z-f=f+2\), a contradiction for \(f\geq8\).

## Projective-space fiber

Suppose \(\dim F=r-1=:f\). Then \((F,A)=(\mathbb P^f,\mathcal O(1))\), with \(f=n-4\geq7\). Here \(G\) has rank \(f\) and \(B\) has rank \(f+1\). The exceptional dimension-three case in Ohno's theorem is unavailable. In every remaining case, the theorem's presentation and projective-space line-bundle cohomology give \(H^1(F,G)=0\), so \(B=G\oplus\mathcal O\).

The two split types and the presentation

\[
0\to\mathcal O(-1)\to\mathcal O(1)\oplus\mathcal O^f\to G\to0
\]

all have \(h_f(G)\ne0\). They make the tautological class on \(\mathbb P(B)\) big, forcing \(\dim W_F=2f\), whereas \(\dim T=f+4\). This is impossible for \(f\geq7\).

Only the following two cases remain:

| Type | Presentation of \(G\) | Nonzero Segre class | \(\dim W_F\) |
| --- | --- | --- | --- |
| I | \(0\to\mathcal O(-1)^2\to\mathcal O^{f+2}\to G\to0\) | \(h_2(B)=A^2\), with \(h_i=0\) for \(i>2\) | \(f+2\) |
| II | \(0\to\mathcal O(-2)\to\mathcal O^{f+1}\to G\to0\) | \(h_1(B)=2A\), with \(h_i=0\) for \(i>1\) | \(f+1\) |

For example, in Type I, \(B\) is generated by \(f+3\) sections, so its tautological image has dimension at most \(f+2\); positivity of \(h_2(B)A^{f-2}\) gives equality. Type II is identical using \(f+2\) generating sections and \(h_1\). After shrinking the open set of smooth general fibers, their type is constant: the values of \(c_2(G)\) distinguish these cases and are constant in a smooth family.

## Intersection propagation

Take two fibers \(F_1,F_2\) in this open set whose images \(j(F_1),j(F_2)\) meet. Since \(Y\) is smooth of dimension \(n=f+4\) and each image has dimension \(f\), every component of their intersection has dimension at least

\[
2f-n=f-4=n-8\geq3.
\]

Choose an irreducible intersection component \(V\) and a component \(V_i\subset F_i\) of its inverse image dominating \(V\). The finite morphism \(j\) implies \(\dim V_i=\dim V=:t\). If desired replace \(V_i\) by a resolution; the pullback of \(A\) still has positive top self-intersection.

In Type I,

\[
\int_{\mathbb P(B|_{V_i})}\zeta^{f+2}\,p^*A^{t-2}
=\int_{V_i}A^t>0.
\]

Thus the image of \(\mathbb P(B|_{V_i})\) has dimension at least \(f+2=\dim W_{F_i}\). It therefore equals \(W_{F_i}\). In Type II the same argument uses \(\zeta^{f+1}p^*A^{t-1}\), whose integral is \(2\int_{V_i}A^t>0\).

Because \(V_i\to V\) is surjective, in either case this image is exactly \(\varphi(\pi^{-1}(V))\), independently of \(i\). Consequently

\[
W_{F_1}=W_{F_2}.
\]

General points of \(Y\) are connected by chains of these projected general fibers. One can use the standard chain-connectivity argument for a dominating family on a Picard-number-one variety, as in Kanemitsu's cited Step 2. More explicitly, lines in the smooth projective-space fibers project to a dominating family of rational curves on \(Y\). Their anticanonical degree is \(r+2\). The projection of such a line has degree one onto its image, because every rational curve on \(Y\) has anticanonical degree at least \(r\), whereas \(r+2<2r\). Their family is unsplit for the same degree reason. Its rational quotient has zero-dimensional base since \(\rho(Y)=1\); the open family of lines in general fibers connects general points by chains.

The equality of the \(W_F\)'s propagates along those chains. Fixing one general fiber \(F_0\), it follows that

\[
\varphi(\pi^{-1}(y))\subset W_{F_0}
\]

for every general \(y\in Y\). Properness then gives \(T=W_{F_0}\). This contradicts \(\dim T=f+4\), while \(\dim W_{F_0}\) is \(f+2\) or \(f+1\). The projective-space case is excluded.

## Birational boundary

The same hypotheses alone do not exclude birational contractions. A dominating component of the minimal-lift locus has codimension at most two. If it lies in an exceptional component of codimension \(c\), then \(c\leq2\), and the Ionescu–Wiśniewski inequality gives fiber dimension at least \(r+c-1\). The upper bound remains \(n=r+3\).

Both codimensions and the largest fiber dimension occur in elementary split examples. For a smooth cubic \(Y^n\subset\mathbb P^{n+1}\), with \(H=\mathcal O_Y(1)\), the bundles

\[
E=H^3\oplus H^{\oplus(r-1)},\qquad
E=H^2\oplus H^2\oplus H^{\oplus(r-2)}
\]

have \(\det E=(r+2)H=-K_Y\). The contraction defined by \(\xi-\pi^*H\) contracts the \(Y\)-factors in, respectively, \(Y\times\mathbb P^{r-2}\) and \(Y\times\mathbb P^{r-3}\). These exceptional loci have codimension one and two and have fibers of dimension \(n\). Thus a general large-length theorem requiring all fibers to have dimension at most \(r\) cannot settle even the expected split models. No birational classification is claimed here.
