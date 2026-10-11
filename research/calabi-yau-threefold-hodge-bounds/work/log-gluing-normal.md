# Normal bundle obstruction for the Bini–Favale boundary

Date: 2026-10-12. Status: explicit normal-bundle calculation and a conditional obstruction to a two-component projective semistable gluing. This calculation does not classify arbitrary degenerations or arbitrary modifications of the boundary.

## Source datum

Use the notation of [Bini–Favale, *An unbounded family of log Calabi–Yau pairs*, equation (9), equation (10), and Lemma 8](https://ems.press/content/serial-article-files/39900), printed page 627. The second blowup has exceptional divisor \(E\simeq\mathbb F_1\), with negative section \(r\) and fiber \(f\). The paper gives

\[
r^2=-1,\qquad r\cdot f=1,\qquad f^2=0,
\qquad E|_E=-r-(n+1)f.
\]

The smooth threefold \(Y_n\) is a double cover \(\beta:Y_n\to X_2\), and its K3 boundary is \(D_n=\beta^*E=-K_{Y_n}\). Restriction gives a double cover

\[
\rho:D_n\longrightarrow E\simeq\mathbb F_1
\]

branched along a smooth curve of class \(4r+6f=-2K_{\mathbb F_1}\). These source identities fix the signs in the calculation below.

## Normal bundle and polarization

Since \(D_n=\beta^*E\), restriction of the divisor line bundle gives

\[
N_{D_n/Y_n}
=\rho^*\mathcal O_{\mathbb F_1}\bigl(-r-(n+1)f\bigr)
=L_n^{-1},
\qquad
L_n:=\rho^*\mathcal O_{\mathbb F_1}\bigl(r+(n+1)f\bigr).
\]

For \(n\ge1\), the divisor \(r+(n+1)f\) is ample on \(\mathbb F_1\): it has positive intersection with \(r\) and \(f\), the two extremal curve classes. A finite pullback preserves ampleness. Thus the normal bundle of \(D_n\) in \(Y_n\) is antiample.

Writing \(R=\rho^*r\) and \(F=\rho^*f\), intersection on the double cover gives

\[
R^2=-2,\qquad R\cdot F=2,\qquad F^2=0,
\]

and

\[
L_n=R+(n+1)F,\qquad
L_n^2=4n+2,\qquad
L_n\cdot R=2n,\qquad L_n\cdot F=2.
\]

In particular, this is a genus \(2n+2\) polarization. The degree grows although the displayed rank-two K3 intersection lattice does not.

The covering formula \(\rho_*\mathcal O_{D_n}=\mathcal O_{\mathbb F_1}\oplus K_{\mathbb F_1}\) also makes the linear system explicit. Set \(H_n=r+(n+1)f\). Since

\[
H_n+K_{\mathbb F_1}=-r+(n-2)f
\]

has negative intersection with a fiber, it has no section. Consequently

\[
H^0(D_n,L_n)=H^0(\mathbb F_1,H_n),
\qquad h^0(D_n,L_n)=2n+3.
\]

The map defined by \(|L_n|\) factors as the double cover \(\rho\) followed by the embedding of \(\mathbb F_1\) as the rational normal scroll \(S(n,n+1)\), of degree \(2n+1\). Thus these polarizations are hyperelliptic K3 polarizations, rather than embeddings of \(D_n\).

## Same-family gluing

For a simple normal crossing central fiber \(Y_n\cup_\varphi Y_m\) with two smooth components and K3 double locus, a smoothing with smooth total space requires

\[
N_{D_n/Y_n}\otimes\varphi^*N_{D_m/Y_m}\simeq\mathcal O_{D_n}.
\]

Both factors on the left are antiample for \(n,m\ge1\), for every algebraic isomorphism \(\varphi:D_n\to D_m\). Their tensor product is antiample and cannot be trivial. Therefore gluing two unchanged Bini–Favale components fails the normal-bundle condition for semistability; changing the K3 identification cannot repair it.

## Obstruction to a complementary component

Suppose a smooth projective threefold \(Z\) contains a smooth anticanonical divisor \(D\simeq D_n\), and suppose that its normal bundle supplies the inverse required for gluing:

\[
D\in|-K_Z|,\qquad N_{D/Z}\simeq L_n.
\]

These hypotheses force \(Z\) to be weak Fano. Indeed:

* If an irreducible curve \(C\) lies in \(D\), then \(D\cdot C=\deg(L_n|_C)>0\).
* If \(C\) is not contained in \(D\), the effective Cartier divisor \(D\) restricts to an effective divisor on the normalization of \(C\), so \(D\cdot C\ge0\).

Thus \(D=-K_Z\) is nef. Its top self-intersection is

\[
(-K_Z)^3=D^3=c_1(N_{D/Z})^2=L_n^2=4n+2>0,
\]

so it is also big.

[Jiang–Zhang–Zou, *A canonical Fano threefold has degree at most 72*, Theorem 1.1(1)](https://arxiv.org/html/2510.06856v1#S1) applies directly to every canonical weak Fano threefold, hence to this smooth \(Z\), and gives

\[
4n+2\le72,\qquad n\le17.
\]

Therefore no such smooth projective complementary component exists for \(n\ge18\). The same proof applies if \(Z\) is normal with canonical singularities, provided \(D\) is Cartier and \(D\sim-K_Z\). There is no need to assume at the outset that the complement is Fano, or to identify its anticanonical model: nefness and bigness follow from the ample boundary normal bundle, and the cited theorem already covers weak Fano varieties. This is only a necessary bound; existence of complements for \(n\le17\) is not asserted.

## A projective bundle does not close the boundary

The elementary neighborhood model

\[
W=\mathbb P_{D_n}(\mathcal O\oplus L_n)
\]

has two disjoint sections \(D_-\) and \(D_+\), with normal bundles \(L_n^{-1}\) and \(L_n\). Since \(K_{D_n}=0\), the projective-bundle formula gives

\[
K_W+D_-+D_+=0.
\]

The positive section can match the negative normal on \(Y_n\), but the other section remains as a boundary with negative normal. Inserting such a two-boundary component transfers the need for a complementary cap to the other end. It does not itself provide the one-boundary anticanonical complement required above.

## Scope

The proven obstruction covers unchanged Bini–Favale components glued to one smooth projective anticanonical complement, and the canonical Cartier-boundary extension just stated. It also rules out naive same-family doubling. More complicated central fibers, birational modifications that change the normal class, complements outside those hypotheses, and smoothings whose total space is singular require a separate analysis. No assertion about all Tyurin degenerations, or the unrestricted Calabi–Yau Hodge problem, follows from this calculation alone.
