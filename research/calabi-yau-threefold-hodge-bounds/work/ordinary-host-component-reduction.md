# Ordinary host component reduction

Status: 2026-10-14. Proof note pending separate review.

## Scope

This note proves that bounding the degree of one distinguished maximal-minor host component is enough for the ordinary nonsquare determinantal route. Components of the host away from the Calabi–Yau threefold do not obstruct this reduction. It also separates rank difference three, where the whole host necessarily has expected codimension, from rank difference at least four, where excess components are not excluded by the projective dimension theorem.

The note proves no uniform host-degree bound and constructs no global counterexample to such a bound. In particular, freedom of higher ambient Chern classes in a virtual \(K\)-class is not asserted to be realizable by an actual two-term bundle map with the prescribed smooth rank locus.

## Setup

Work over \(\mathbf C\). Let

\[
\varphi:E\longrightarrow F,
\qquad \operatorname{rk}E=m,
\qquad \operatorname{rk}F=m+t,
\qquad t>0,
\]

be a bundle map on \(\mathbf P^N\). Fix \(0\leq k<m\), and put

\[
a=m-k,
\qquad b=a+t,
\qquad N=ab+3.
\]

Assume that the entire scheme \(X=D_k(\varphi)\) is a nonempty smooth connected threefold of the expected codimension \(ab\). Define the maximal-minor host scheme

\[
Y=D_{m-1}(\varphi).
\]

The Calabi–Yau condition is not needed for the reductions below. The boundedness statement fixes \(a,t\), hence also \(N\); it does not assert uniformity as these integers vary.

Smoothness forces \(D_{k-1}(\varphi)=\varnothing\). Indeed, at a point of rank at most \(k-1\), every local generator of the \((k+1)\)-minor ideal has zero linear term. The Zariski tangent space of \(D_k\) would be all of the ambient tangent space, contradicting its smooth positive codimension. We use the empty-locus convention when \(k=0\).

## Distinguished component

There is a unique reduced irreducible component \(Y_X\) of \(Y\) containing \(X\). It has codimension \(t+1\), and the two schemes \(Y\) and \(Y_X\) agree on an open neighborhood of \(X\).

To prove this, fix \(x\in X\). A nonzero \(k\)-minor gives a local normal form

\[
\varphi\sim
\begin{pmatrix}
I_k&0\\
0&B
\end{pmatrix},
\qquad B\text{ a }b\times a\text{ matrix}.
\]

The \(ab\) entries of \(B\) generate the ideal of \(X\) locally. Their differentials are independent along \(X\), because \(X\) is smooth of codimension \(ab\). They therefore extend to formal coordinates, giving

\[
\widehat{\mathcal O}_{Y,x}
\simeq
\mathbf C[[u_1,u_2,u_3,z_{11},\ldots,z_{ba}]]/I_a(z).
\]

The generic maximal-minor ideal \(I_a(z)\) is prime of height \(b-a+1=t+1\). Thus the host is reduced and has only one irreducible component locally at every point of \(X\). Its local component is constant along connected \(X\), so a single global component contains all of \(X\). No other component or embedded structure meets \(X\). Removing their supports and the locus where the reduced component differs scheme-theoretically from \(Y\) gives the asserted open neighborhood.

## Intrinsic recovery

Let \(\mathcal I_{Y_X}\) be the ideal sheaf of the reduced component in \(\mathbf P^N\), and set

\[
M=\binom{a+t}{t},
\qquad
W_X=V\!\left(\operatorname{Fitt}_{M-1}(\mathcal I_{Y_X})\right)_{\mathrm{red}}.
\]

Then \(X\) is an open-and-closed connected component of \(W_X\).

Here the Fitting convention is

\[
p\in V(\operatorname{Fitt}_{r}(\mathcal M))
\quad\Longleftrightarrow\quad
\dim_{\kappa(p)}(\mathcal M\otimes\kappa(p))>r.
\]

On a sufficiently small open neighborhood \(U\) of \(X\), the local matrix maps above are smooth maps to the space of \(b\times a\) matrices, and \(Y=Y_X\). At a point of source corank

\[
j=m-\operatorname{rank}\varphi(p),
\qquad 1\leq j\leq a,
\]

the host ideal is the maximal-minor ideal of a residual \((j+t)\times j\) matrix. Its minimal number of generators is

\[
\mu(\mathcal I_{Y_X,p})=\binom{j+t}{t}.
\]

For example, this follows from the minimal Eagon–Northcott resolution; in the local generic coordinates it also follows directly from the linear independence of the maximal minors in their first nonzero homogeneous degree. The displayed binomial coefficient is strictly increasing in \(j\). Outside the host the ideal is the unit ideal, whose minimal number of generators is one, less than \(M\).

Consequently,

\[
W_X\cap U=D_k(\varphi)\cap U=X.
\]

Thus \(X\) is open in \(W_X\); it is closed because it is projective and closed in \(\mathbf P^N\). Its connectedness gives the claim. Other components of the global Fitting locus are permitted, but they are disjoint from \(X\). Only the reduced support is asserted here; no scheme-theoretic equality with the possibly nonreduced Fitting scheme is needed.

## Degree reduction

For fixed \(a,t\) and \(D\), there is a constant \(C(a,t,D)\) such that

\[
\deg Y_X\leq D
\quad\Longrightarrow\quad
\deg X\leq C(a,t,D).
\]

Indeed, reduced irreducible projective subvarieties of fixed projective space and bounded degree form a bounded embedded family; see Shuddhodan–Varshavsky, [Appendix A.2.1](https://content.algebraicgeometry.nl/2022-6/2022-6-020.pdf). Their ideal sheaves therefore have uniformly bounded presentations: after taking a finite collection of parameter spaces, both the number and the degrees of generators and first relations are bounded. Equivalently, one can use the uniform regularity bound for a bounded family and the resulting bounded graded presentations.

For fixed \(M\), taking the minors defining \(\operatorname{Fitt}_{M-1}\) in these presentations gives equations of uniformly bounded degree for the corresponding Fitting loci. Degrees of all their irreducible components are consequently uniformly bounded, by the projective Bézout bound for a fixed ambient projective space and bounded equation degree. Since \(X\) is one such component by the preceding result, its degree is bounded.

This argument does not require global expected codimension of \(Y\), a global Eagon–Northcott resolution of \(Y\), or global equality between \(X\) and the entire Fitting locus of \(Y_X\). It requires a bound for the degree of the distinguished reduced component itself. A finite set of possible pairs \((a,t)\) would also suffice by taking the maximum of the corresponding constants.

## Conditional positivity

Suppose additionally that \(\mathcal Hom(E,F)\) is globally generated. Then

\[
\deg Y_X
\leq
\int_{\mathbf P^N}c_{t+1}(F-E)H^{N-t-1}.
\]

More generally, the effective specialization below contains every expected-codimension component of \(Y\) with positive multiplicity. It does not assert a bound for components of excess dimension. Global generation is an additional hypothesis, not a consequence of the existence of the original map.

Set \(q=t+1\), and choose a general global map \(\psi\). Global generation makes the evaluation map from the space of global maps onto each matrix fiber surjective. Generic transversality to the matrix rank strata therefore makes \(D_{m-1}(\varphi+s\psi)\), for general \(s\), a locus of expected codimension \(q\), or an empty locus. Its cycle is the usual Porteous class \(c_q(F-E)\). Take the schematic closure of this general family over the parameter line after discarding any components supported over special parameter values. This closure is flat over the line, since its structure sheaf is torsion-free over the smooth parameter curve. Its fiber over zero has an effective cycle representing the same Porteous class.

To see that no expected-codimension component is lost, let \(\eta\) be the generic point of such a component in the original special fiber. The local ambient ring \(R=\mathcal O_{\mathbf P^N,\eta}\) is regular of dimension \(q\), and the original maximal-minor ideal is primary to its maximal ideal. In \(S=R[s]_{(\mathfrak m_R,s)}\), the family maximal-minor ideal \(J\) satisfies \(\operatorname{ht}(J+(s))=q+1\). The principal ideal theorem gives \(\operatorname{ht}J\geq q\), while the determinantal height bound gives \(\operatorname{ht}J\leq q\). Hence \(J\) has expected grade. Eagon–Northcott makes \(S/J\) Cohen–Macaulay of dimension one. Since its quotient by \(s\) has dimension zero, \(s\) is a nonzerodivisor. Thus the family is already flat at \((\eta,0)\), and its special component survives in the flat closure with positive multiplicity. In particular \(Y_X\) survives, the general fiber is nonempty, and its degree is bounded by the displayed effective cycle.

## Rank difference three

Suppose now \(t=3\). Every irreducible component of a maximal-minor locus has codimension at most \(t+1=4\). If a component had codimension at most three, the projective dimension theorem would force it to meet the threefold \(X\). This contradicts the local host description along \(X\), where the host has only a component of codimension four. Hence every component of \(Y\) has codimension four.

The maximal-minor ideal thus has expected grade four everywhere it is proper. Eagon–Northcott applies globally, and \(Y\) is Cohen–Macaulay. At every point of \(Y\), the residual matrix has source corank \(1\leq j\leq a\), because \(D_{k-1}(\varphi)\) is empty. Its expected-grade Eagon–Northcott resolution is minimal after passing to the local residual matrix, so

\[
\mu(\mathcal I_{Y,p})=\binom{j+3}{3}.
\]

It follows that the full host recovers \(X\) globally as a reduced Fitting support:

\[
X=
V\!\left(
\operatorname{Fitt}_{\binom{a+3}{3}-1}(\mathcal I_Y)
\right)_{\mathrm{red}}.
\]

Expected-codimension components of \(Y\) disjoint from \(X\) are not excluded, but excess components are excluded. The usual Thom–Porteous formula also applies to the entire host:

\[
[Y]=c_4(F-E)\cap[\mathbf P^N].
\]

All component multiplicities in this fundamental cycle are positive. In particular,

\[
\deg Y_X
\leq
\int_{\mathbf P^N}c_4(F-E)H^{N-4}.
\]

This supplies no numerical bound unless the fourth ambient Chern class can be controlled. Identities obtained by restricting Chern characters to the threefold do not by themselves provide that control.

For \(t\geq4\), a putative excess component may have codimension between four and \(t\), so the same intersection argument no longer excludes it. This is a limitation of the argument, not an existence claim for such components under the full Calabi–Yau hypotheses.

## Proof input

The determinantal input is the standard primeness and height theorem for a generic maximal-minor ideal, together with the expected-grade Eagon–Northcott resolution and its first module of rank \(\binom{j+t}{t}\). A reference for the Eagon–Northcott construction is Eisenbud, *The Geometry of Syzygies*, Appendix A2H, available in this [book scan](https://www-users.cse.umn.edu/~reiner/REU/REU2019notes/2005_Book_TheGeometryOfSyzygies.pdf). The other inputs are the projective dimension theorem, boundedness of reduced projective varieties of bounded degree, projective Bézout, and the expected-codimension Thom–Porteous formula. The conditional positivity statement additionally uses globally generated \(\mathcal Hom(E,F)\), generic transversality, and effective specialization; no realizability assertion for arbitrary ambient virtual classes is used.
