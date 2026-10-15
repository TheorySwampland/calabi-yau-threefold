# Rank-one apolar block lifting obstruction

Status: 2026-10-16. New obstruction with a complete argument, pending separate review. Every positive-block member of the two explicit unbounded apolar families in [the section-algebra reduction](rank-one-section-algebra-lifting-gap.md) has no integral projective graded lift by four regular linear parameters. This excludes those algebras, not every algebra with their Hilbert vectors.

## Result

Work over \(\mathbf C\). For mutually disjoint variable blocks of dimensions \(r_1,\ldots,r_k\ge1\), set

\[
Q_r=(x_1^2+\cdots+x_r^2)^2,\qquad
F=Q_{r_1}+\cdots+Q_{r_k},\qquad
A_F=\mathbf C[\partial]/\operatorname{Ann}(F),\qquad
b=\sum_i r_i.
\]

Assume \(k\ge2\) and at least one \(r_i\ge2\). Then there is no standard graded algebra \(R\) with four regular linear forms \(t_0,\ldots,t_3\) such that

\[
R/(t_0,\ldots,t_3)\simeq A_F,
\qquad
\operatorname{Proj}(R)\subset\mathbf P^{b+3}
\text{ is an integral threefold}.
\tag{1}
\]

In particular, the following two families have no such lift for every \(s\ge1\):

| Quartic | Hilbert vector | Embedding codimension |
| --- | --- | --- |
| \(Q_5+y_1^4+\cdots+y_s^4\) | \((1,b,b+10,b,1)\) | \(b=5+s\) |
| \(Q_7+Q_3^{(1)}+\cdots+Q_3^{(s)}\) | \((1,b,2b+14,b,1)\) | \(b=7+3s\) |

Thus the obstruction rules out all integral lifts of the explicit growing algebras, including nontrivial lifts; it is stronger than the failure of the trivial polynomial extension. The cases \(s=0\) are not excluded by this argument.

## Syzygy constraint

Use the convention

\[
\beta_{p,q}(R)=\dim\operatorname{Tor}^{P}_p(R,\mathbf C)_{p+q}
\]

for a standard graded algebra over its polynomial ring \(P\). A minimal quartic ideal generator is counted by \(\beta_{1,3}\).

Let \(A\) be any standard graded Artinian Gorenstein algebra with Hilbert vector

\[
(1,b,c,b,1),\qquad b\ge2,
\]

and suppose that it has a lift as in (1), with integral projective spectrum. The regular sequence implies that \(R\) is Cohen–Macaulay and Gorenstein, of dimension four and \(a\)-invariant zero. Its minimal free resolution over the polynomial ring on \(b+4\) variables has length \(b\) and last term \(P(-b-4)\). Gorenstein self-duality therefore gives

\[
\boxed{\beta_{1,3}(A)=\beta_{1,3}(R)=\beta_{b-1,1}(R).}
\tag{2}
\]

Here the Betti numbers of \(A\) and \(R\) agree because tensoring the minimal resolution of \(R\) with \(P/(t_0,\ldots,t_3)\) remains exact and minimal. The linear forms are linearly independent, and can be included in a basis of \(P_1\).

The degree of the projective threefold is

\[
d=\dim_{\mathbf C}A=2+2b+c.
\]

If \(d\ge b+3\), the Green–Nagel–Pitteloud syzygy theorem gives

\[
\boxed{\beta_{b-1,1}(R)\in\{0,b-1\}.}
\tag{3}
\]

Indeed, nonvanishing forces the integral threefold to lie on a fourfold of minimal degree, and in that degree range the nonzero Betti number equals \(b-1\). The precise statements are [Kim–Moon–Park, *Some remarks on the \(K_{p,1}\) theorem*, Theorem 1.1(3) and equation (1.2)](https://arxiv.org/pdf/2404.03293); the numerical equality there is attributed to Nagel–Pitteloud, Theorem 3.5.

Consequently, the number of minimal quartic generators of any such integral lift's Artinian reduction must be either zero or \(b-1\). This necessary condition only uses integrality of the projective variety; smoothness, simple connectivity, Picard rank one, and an ordinary determinantal presentation are unnecessary.

The Cohen–Macaulay ring \(R\) is saturated, so its standard graded presentation is the homogeneous coordinate ring of its projective spectrum, as needed to apply the projective syzygy theorem. Also \(R_1\) has dimension \(b+4\), so that projective embedding is nondegenerate and has codimension exactly \(b\).

## Quartic generator count

For the block quartic \(F\) above,

\[
\boxed{\beta_{1,3}(A_F)=k-1.}
\tag{4}
\]

The proof has two parts.

First, for a single block \(Q_r\), let \(I_r=\operatorname{Ann}(Q_r)\) in its ring of differential operators. Then

\[
\dim\left(\mathbf C[\partial]/(I_r)_{\le3}\right)_4=1.
\tag{5}
\]

For \(r=1\), this is immediate. Suppose \(r\ge2\), and write \(q=\sum x_i^2\). The first derivatives of \(Q_r\) span \(q\langle x_1,\ldots,x_r\rangle\). By the perfect differential pairing, the dual of the quotient by \(\mathbf C[\partial]_1(I_r)_3\) in degree four consists exactly of quartics \(G\) satisfying

\[
\partial_iG=q\sum_j a_{ij}x_j
\tag{6}
\]

for constants \(a_{ij}\). Equality of mixed derivatives gives, for \(i\ne j\),

\[
2x_j\sum_\ell a_{i\ell}x_\ell+a_{ij}q
=2x_i\sum_\ell a_{j\ell}x_\ell+a_{ji}q.
\tag{7}
\]

The coefficients of \(x_i^2\) and \(x_j^2\) give

\[
a_{ij}=3a_{ji},\qquad 3a_{ij}=a_{ji}.
\]

Hence all off-diagonal entries vanish. The coefficient of \(x_ix_j\) then gives \(a_{ii}=a_{jj}\). Thus the matrix is scalar, and (6) forces \(G\) to be a scalar multiple of \(Q_r\). This proves that the quotient by the cubic annihilators already has degree-four dimension one, and proves (5).

Second, all differential monomials involving variables from two distinct blocks annihilate \(F\). The mixed quadratic generators therefore eliminate every mixed monomial in degree at least two. In each degree \(j\le3\), the nonzero images of the separate blocks under differentiation lie in disjoint positive-degree polynomial spaces. Thus every remaining annihilator of degree at most three comes from a single block. Modulo all annihilators of degrees at most three, the degree-four space is consequently the direct sum of the \(k\) one-dimensional spaces in (5).

Applying a fourth-order operator to \(F\) gives one scalar. All \(k\) surviving block classes have nonzero scalar image. Their common kernel has dimension \(k-1\); these are exactly the minimal quartic relations identifying the block socle classes. This proves (4).

## Contradiction

The apolar algebra has Hilbert vector

\[
\left(1,b,\sum_i\binom{r_i+1}{2},b,1\right).
\]

In particular \(c\ge b\), and hence

\[
d=2+2b+c\ge3b+2\ge b+3.
\]

The hypotheses \(k\ge2\) and \(b>k\) imply

\[
0<\beta_{1,3}(A_F)=k-1<b-1,
\]

contradicting (2)–(3). This proves the result.

For the first explicit family, the forbidden quartic generator count is \(s\), whereas \(b-1=s+4\). For the second it is also \(s\), whereas \(b-1=3s+6\). The contradiction holds for every positive integer \(s\), without an asymptotic estimate.

## Remaining gap

The earlier section-algebra reduction applies to the full section ring even if the original embedding is not projectively normal. This does not weaken the obstruction for the displayed algebras: each \(A_F\) is generated in degree one, so any section-ring lift with that reduction is itself generated in degree one by graded induction. Such a lift falls within the argument above.

The obstruction depends on the actual apolar algebra and its quartic generators, not just on the Hilbert vector. Other quartics with the same vector may have zero or \(b-1\) quartic generators. A deformation that changes the Artinian algebra may also change its Betti numbers. Neither possibility is excluded here, and the result is not a statement about arbitrary flat smoothings of zero-dimensional algebras.

A future graded construction or unprojection with one of the two required Hilbert vectors must pass (3). If it has no quartic generators, this argument supplies no host variety. If it has \(b-1\) quartic generators, it forces a minimal-degree fourfold host whose geometry imposes additional conditions. Obtaining a bound for all such lifts, or producing a smooth integral lift with the required ordinary determinantal presentation and Euler characteristic, remains open in this route. No one of the five rank-one branches is settled by this note.
