# Singular incidence over a cDV contraction point

Date: 2026-10-14. Status: new deduction and explicit local obstruction, pending independent review.

## Result

Let \(q:Y\to W\) be a projective small crepant birational contraction of normal threefolds over \(\mathbf C\). Suppose \(p\in W\) is cDV, and write

\[
F=q^{-1}(p)_{\mathrm{red}}=C_1\cup\cdots\cup C_t,
\qquad t\ge1.
\]

Then

\[
\boxed{C_i\not\subset\operatorname{Sing}Y,
\qquad \#(C_i\cap\operatorname{Sing}Y)\le3.}
\tag{1}
\]

There is also a bound on distinct intersection points for the entire fibre:

\[
\boxed{\#(F\cap\operatorname{Sing}Y)\le t+2.}
\tag{2}
\]

If a Du Val hyperplane section at \(p\) is of type \(A_n\), the bounds improve to \(2\) in (1) and \(t+1\) in (2). These count points, not singular branches through one point, transverse ADE ranks, or intersection multiplicities.

Consequently, a small crepant contraction which contracts an entire curve in \(\operatorname{Sing}Y\) must have a **non-cDV** target point. The existence of a transverse ADE product structure on the source does not prohibit a small contraction meeting that stratum: the family below realizes two such incidence points with arbitrarily large ADE ranks.

## Du Val section

Choose a local Cartier section \(H\subset W\) through \(p\) which is Du Val. [Reid, *Minimal Models of Canonical 3-Folds*, Theorem 1.14(iii), printed p. 142](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=12), says that \(H'=q^*H\) is normal and \(H'\to H\) is a crepant partial resolution. Section 1.13 identifies such a partial resolution with contraction of a subset of the curves in the minimal Du Val resolution.

Only part (iii) is used here. Reid's historical use of “small” in that paper means that every fibre has dimension at most one; it does not mean the absence of exceptional divisors required of \(q\) in this note.

Let \(\Gamma\) be the ADE tree of the minimal resolution of \(H\). Let \(S\) be the set of vertices whose curves survive on \(H'\); these correspond exactly to \(C_1,\ldots,C_t\). Write \(A\) for the complementary vertex set. Each connected component of the subgraph on \(A\) is contracted to one Du Val point of \(H'\).

Since \(H'\) is a normal surface, its singular locus is finite. Also

\[
\operatorname{Sing}Y\cap H'\subset\operatorname{Sing}H'.
\]

Indeed, a smooth Cartier section through a point of a threefold forces the ambient local ring to be regular: lifting generators of its maximal ideal modulo the local equation gives embedding dimension at most three. This proves that no \(C_i\) is contained in \(\operatorname{Sing}Y\).

A singular point of \(H'\) lies on \(C_i\) only if its contracted component of \(A\) meets the corresponding surviving vertex. Different such components require different adjacent edges of \(\Gamma\). Every ADE vertex has valency at most three, and every \(A_n\) vertex has valency at most two. This proves (1).

For (2), let \(e_S\) be the number of edges with both endpoints in \(S\), and let \(b\) be the number of connected components left after deleting \(S\) from \(\Gamma\). Counting vertices and edges in this forest gives

\[
b=1-t+\sum_{v\in S}\deg_\Gamma(v)-e_S.
\]

An ADE tree has at most one vertex of valency three, with all other valencies at most two. Hence \(b\le t+2\); for an \(A_n\) chain, \(b\le t+1\). Every point of \(F\cap\operatorname{Sing}Y\) comes from one of these components, proving the total bound. If \(A\) is empty, there are no singular points and the conclusion is immediate.

## Consequence of a smooth crepant cover

Suppose additionally that \(Y\) is \(\mathbf Q\)-factorial and admits a projective crepant morphism \(g:Z\to Y\) with \(Z\) smooth. Then the terminal locus of \(Y\) is smooth. Indeed, crepancy prohibits exceptional divisors over that locus. A projective small birational morphism to a \(\mathbf Q\)-factorial target must be an isomorphism: a relatively ample divisor on the source is the pullback of its \(\mathbf Q\)-Cartier pushforward, since their difference would have to be exceptional divisorial, contradicting positive degree on a contracted curve.

In particular, every isolated singular point of \(Y\) is non-cDV, because isolated Gorenstein cDV points are terminal by [Reid, Theorem 1.1, printed pp. 138–139](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=8). If \(p\in W\) is an isolated cDV point, then \(Y\) is smooth along \(F\): terminality pulls back under the crepant \(q\), and the previous argument applies to \(g\).

There is a second useful formulation. [Reid, Proposition 1.7, printed p. 140](https://scispace.com/pdf/minimal-models-of-canonical-3-folds-3ae4q7zekq.pdf#page=10), excludes a crepant divisor whose centre is a cDV point. Thus any prime of \(g\) whose image is a curve contracted by \(q\), or whose image is a point in \(F\), forces \(p\) to be non-cDV. This identifies the precise obstruction when a small step converts a curve-centred crepant divisor into a point-centred one.

## Actual family with unbounded ADE rank

Fix integers \(r,s\ge2\), and set

\[
W=\{BC=a^r d^s\}\subset\mathbf A^4_{a,d,B,C}.
\]

Define a closed subvariety of \(W\times\mathbf P^1_{[u:v]}\) by

\[
Y=\{Bv=a^r u,\quad d^s v=Cu\},
\]

and let \(q:Y\to W\) be the projection. This gives a family of actual projective contractions, rather than a numerical configuration.

On the chart \(v=1\), with \(t=u\), the equations reduce to

\[
Ct=d^s,\qquad B=a^r t.
\]

Thus this chart is \(\mathbf A^1_a\times A_{s-1}\). On \(u=1\), with \(t'=v\), they reduce to

\[
Bt'=a^r,\qquad C=d^s t',
\]

giving \(\mathbf A^1_d\times A_{r-1}\). On the overlap, \(t'=1/t\), \(B=a^rt\), and \(C=d^s/t\). Both charts are normal, Gorenstein, canonical and \(\mathbf Q\)-factorial: each is the cyclic quotient \(\mathbf A^3/\tfrac1n(1,-1,0)\) for the appropriate \(n\).

The matrix

\[
\begin{pmatrix}
-a^r&B\\
-C&d^s
\end{pmatrix}
\]

has determinant zero on \(W\), and has rank zero only at the origin. Away from the origin its kernel specifies a unique point of \(\mathbf P^1\). Therefore \(q\) is an isomorphism away from the origin, and its reduced exceptional fibre is one \(\mathbf P^1\). It is projective by its defining closed immersion into \(W\times\mathbf P^1\), and primitive because this one curve generates the relative curve space.

The target is cDV: the section \(d=a\) is the Du Val surface \(BC=a^{r+s}\), of type \(A_{r+s-1}\). The hypersurface \(W\) has trivial canonical divisor, and smallness gives \(K_Y=q^*K_W\sim0\). Thus \(q\) is crepant.

The singular locus of \(Y\) consists of two disjoint lines:

\[
\{C=t=d=0\}\quad\text{in the first chart},
\qquad
\{B=t'=a=0\}\quad\text{in the second}.
\]

Their transverse ADE types are constant, respectively \(A_{s-1}\) and \(A_{r-1}\). The exceptional \(\mathbf P^1\) meets each line once. In the first chart its parameter is \(t\), while the singular line has parameter \(a\); in the second chart the parameters are \(t'\) and \(d\). Hence these are transverse incidences at points of the ordinary ADE product strata, with no source singularity enhancement there.

A smooth projective crepant cover \(g:Z\to Y\) is obtained by repeatedly blowing up the reduced singular locus. Locally these operations are products with \(\mathbf A^1\) of the point blowup of an \(A_n\) surface. Such a blowup is crepant and leaves at most an \(A_{n-2}\) singularity; \(A_1\) and \(A_2\) resolve at the first step. The two singular lines are disjoint, so the local constructions agree with the identity on the smooth overlap. The resulting resolution extracts

\[
(r-1)+(s-1)=r+s-2
\]

prime divisors over these two lines.

This family attains the two-point incidence bound for a single exceptional curve over a cA point, while the transverse ADE rank sum and the number of crepant exceptional primes grow without bound. The target embedding dimension stays equal to four. Thus incidence count and embedding dimension alone do not bound this local singularity cost.

The family is projective over an affine base and is noncompact. No absolutely projective Calabi–Yau completion, global Chern-null nef class, or realization after removal of all numerically trivial prime surfaces is asserted. Accordingly, it obstructs an argument using only local ADE geometry; it does not settle the global reduced-model question.

## A null singular curve need not give a small ray

For any projective small birational contraction to a canonical target, every irreducible contracted curve has rational normalization. Indeed, the target is klt, and [Hacon–McKernan, Corollary 1.6, p. 2](https://arxiv.org/pdf/math/0504330#page=2), makes every fibre rationally chain connected. Each component of a one-dimensional fibre must then be rational: a chain through a general point of that component has a rational curve dominating it.

Consequently, a singular curve whose normalization has positive genus cannot itself be contracted to a point by such a small contraction, even if a nef class \(D\) has degree zero on it. This does not exclude other rational curves in the face \(D^\perp\), but it prevents replacing the missing extremality and contraction argument by the mere existence of a \(D\)-null singular curve.

For the reduced canonical model, the usable conclusions are therefore conditional incidence bounds over cDV targets, exclusion of contained singular curves in that case, and the rationality obstruction above. A general implication from \(D\)-nullity of the singular locus to an actual projective small extremal ray remains unproved.
