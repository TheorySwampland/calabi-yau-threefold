# Normal weak full-restriction escape

Batch-forty-one advance: [actual negative rays](singular-weak-negative-ray-escape.md) remove the full-restriction hypothesis whenever the upstairs weak del Pezzo surface is singular, and even remove the need for an initial point contraction. All degree-five t=m−k>0 rows escape. The remaining smooth weak rows and the distinct smooth ample full-rank block are listed there.

A normal weak degree-five endpoint with full restriction rank also escapes, unless it is already a smooth ample del Pezzo surface. The proof lifts a surface Mori program to projective threefold contractions. An ordinary flop in that program can only blow down a curve in the smooth locus of the surface, so any existing ADE singularity survives until a smoothable primitive endpoint is reached.

This eliminates every anticanonical \(A_4\) model automatically. The remaining singular normal models have root rank at most three and a strict restriction defect. The earlier persistent block for a smooth degree-five surface with maximal restriction rank remains separate.

The deductions below are new research arguments pending separate mathematical review.

## Hypothesis and result

Let \(f:X\to Y\) be a projective crepant contraction from a smooth projective Calabi–Yau threefold with \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Retain the single-prime hypotheses:

1. \(E\) is the unique exceptional prime, \(f(E)=p\), and \(f^{-1}(p)=E\) set-theoretically.
2. The remaining exceptional fibres are \(N\) pairwise disjoint ordinary \((-1,-1)\)-curves over distinct nodes, disjoint from \(E\).
3. \(-E\) is \(f\)-nef and \(E^3=5\).

Let \(q:X\to Z\to Y\) be the anticanonical small factor. As in [the filtration bridge](low-degree-anticanonical-filtration-escape.md), it is enough to consider the case in which \(q\) contracts independent ordinary nodes. Cartier descent gives

\[
E=q^*\bar E,\qquad \bar E\subset Z,\qquad -K_{\bar E}\text{ ample},\qquad K_{\bar E}^2=5.
\tag{1}
\]

Assume that \(\bar E\) is normal. Let

\[
r=\rho(X/Y).
\]

The full restriction condition is

\[
r=N+\rho(E).
\tag{2}
\]

Equivalently, restriction to \(E\), together with degrees on the \(N\) old nodal curves, maps \(N^1(X)_\mathbb Q\) onto \(N^1(E)_\mathbb Q\oplus\mathbb Q^N\).

**Theorem.** If \(\bar E\) is singular and (2) holds, some smooth projective flop model of \(X\) admits an actual projective extremal transition.

More precisely:

* If \(E\) is smooth but weak, a connected two-curve small contraction already gives the transition.
* If \(E\) is singular, at most \(\rho(E)-1\le3\) ordinary flops lead to a smoothable small, primitive type-II, or primitive type-III target.

No assertion is made here that a surface-nef class extends when (2) fails.

## The normal surface and its rank

The degree-five elliptic cone is excluded by the embedding-dimension observation in [the conductor analysis](degree-five-conductor-flop-escape.md): its vertex has surface embedding dimension five, whereas \(\bar E\) is Cartier in a threefold whose only singularities are ordinary nodes. The normal classification therefore leaves a rational Gorenstein del Pezzo surface with Du Val singularities; see [Gross, the classification in the proof of Theorem 5.2](https://arxiv.org/pdf/alg-geom/9506022#page=38).

Inversion of adjunction gives a convenient way to control the surface upstairs. Since \(\bar E\) is klt and Cartier, the pair \((Z,\bar E)\) is purely log terminal near \(\bar E\). Moreover,

\[
K_X+E=q^*(K_Z+\bar E).
\tag{3}
\]

Thus \((X,E)\) is purely log terminal. Adjunction makes \(E\) normal and klt; since it is Cartier in a smooth threefold, it is Gorenstein, hence its surface singularities are Du Val. This uses the usual purely log terminal inversion of adjunction, stated for example in [Prokhorov, Theorem 1.4](https://arxiv.org/pdf/math/9810097#page=2).

The restriction \(q_E:E\to\bar E\) is crepant. Both surfaces have the same smooth minimal resolution \(T\), and \(T\) is a weak del Pezzo surface of degree five. In particular,

\[
\rho(T)=5.
\tag{4}
\]

Let \(m\) be the total ADE rank of \(\bar E\), and let \(k\) be the number of nodes of \(Z\) lying on \(\bar E\). There is one exceptional curve of \(q_E\) over each such node. Hence \(E\) has total ADE rank

\[
t=m-k,\qquad
\rho(E)=5-t=5-m+k.
\tag{5}
\]

One can obtain (5) directly from the negative-definite exceptional root lattice on \(T\): \(T\to\bar E\) contracts \(m\) root curves, and \(T\to E\) contracts \(m-k\) of them. The formula does not require choosing which component of an \(A_n\) chain is extracted.

The \(N+k\) ordinary curves of \(q\) are globally independent. The divisor \(E\) has degree zero on those curves and nonzero degree on another curve in its point fibre. Thus

\[
N+k+1\le r\le N+5-m+k.
\tag{6}
\]

The upper bound is the dimension of the total surface-plus-node curve space.

The possible nonzero root types are

\[
A_1,\quad 2A_1,\quad A_2,\quad A_2+A_1,\quad A_3,\quad A_4.
\tag{7}
\]

They are the degree-five entries in [Lubbes, Table 13, rows 10–15](https://arxiv.org/pdf/1302.6678#page=13). The ambient root lattice is \(A_4=K_T^\perp\).

## An ordinary-curve obstruction

The following elementary observation is the mechanism that keeps the surface singularities from disappearing during the argument.

**Lemma.** Let \(C\simeq\mathbb P^1\) be an ordinary \((-1,-1)\)-curve in a smooth threefold, and let \(D\) be a normal Cartier surface containing \(C\). If \(D\cdot C<0\), then

\[
D\cdot C=-1,
\]

the surface \(D\) is smooth along all of \(C\), and \(C^2_D=-1\).

**Proof.** Write \(D\cdot C=-a\), where \(a\) is a positive integer. The linear term of a defining equation of \(D\) along \(C\) is a section of

\[
N_{C/X}^{\vee}\otimes\mathcal O_C(D)
\simeq\mathcal O_{\mathbb P^1}(1-a)^{\oplus2}.
\tag{8}
\]

It cannot vanish identically: that would make \(D\) singular along the whole curve, contrary to normality. Thus \(a=1\). The two coefficients in (8) are then constants, not both zero, so the normal derivative is nowhere zero. This proves smoothness along \(C\). The normal sequence

\[
0\longrightarrow N_{C/D}\longrightarrow
\mathcal O(-1)^{\oplus2}\longrightarrow\mathcal O(-1)
\longrightarrow0
\]

has kernel \(\mathcal O(-1)\). \(\square\)

In particular, a curve of anticanonical degree one passing through a Du Val point of a normal surface cannot be an ordinary threefold curve.

Whenever a projective small contraction of such a curve is available, its target is nonordinary. With no other contracted ordinary-node fibres, Namikawa's smoothing criterion then gives an actual transition.

## What full restriction supplies

Initially, the whole exceptional curve space of \(f\) is the image of

\[
N_1(E)_\mathbb Q\oplus\mathbb Q^N.
\]

Under (2), this map is an isomorphism. Consequently every rational nef class on \(E\), with independently assigned positive degrees on the old nodal curves, is induced by a global \(f\)-nef rational divisor.

The same fact survives an ordinary flop which blows down a \((-1)\)-curve in the smooth locus of \(E\). Suppose that after \(s\) such flops the fibre over \(p\) consists of the strict surface \(E_s\) and \(s\) external curves \(B_1,\ldots,B_s\). The old nodal fibres are still present. Then

\[
\rho(E_s)=\rho(E)-s,
\]

and the natural map

\[
N_1(E_s)_\mathbb Q
\oplus\bigoplus_{i=1}^s\mathbb Q[B_i]
\oplus\bigoplus_{j=1}^N\mathbb Q[C_j]
\longrightarrow N_1(X_s/Y)
\tag{9}
\]

is surjective. Its source and target have the same dimension \(r\), so it is an isomorphism.

External curves may meet the surface or one another. This does not change the dimension argument. Their strict transforms remain outside the surface, and each new ordinary flop adds one new external curve while reducing the surface Picard rank by one.

Given a surface contraction \(E_s\to S\), pull an ample class back from \(S\), or use zero when \(S\) is a point, and prescribe positive degrees on all external and old nodal curves. Equation (9) supplies a global relative nef divisor. Relative base point freeness gives the corresponding projective contraction of \(X_s\) over \(Y\).

This is the precise extension argument used below. For a birational surface contraction, its surface exceptional locus is finite-dimensional in the curve direction, so the threefold contraction is small. For a surface ruling, the threefold contraction is divisorial to a curve. The point case contracts \(E_s\) to a point.

## The singular surface program

Assume now that \(E\) is singular. Run a \(K_E\)-negative surface Mori program, lifting each proposed contraction by the preceding construction.

All surfaces encountered before an actual transition are normal rational weak del Pezzo surfaces with exactly the original Du Val singularities.

### Birational step

A birational surface extremal contraction contracts one curve \(C\), and the lifted threefold contraction is small and primitive. If its target is nonordinary, it has a projective smoothing and the proof stops.

Otherwise it contracts an ordinary \((-1,-1)\)-curve. Since

\[
E_s\cdot C=K_{E_s}\cdot C<0,
\]

the lemma shows that \(C\) is a \((-1)\)-curve contained entirely in the smooth locus of \(E_s\).

Flopping \(C\) blows it down on the strict surface. The resulting surface \(E_{s+1}\) is smooth at the image point and has precisely the old Du Val singularities elsewhere. Its invariants change by

\[
K_{E_{s+1}}^2=K_{E_s}^2+1,\qquad
\rho(E_{s+1})=\rho(E_s)-1.
\tag{10}
\]

The weak del Pezzo property is preserved. Indeed, for the surface blowdown \(\beta\),

\[
\beta^*(-K_{E_{s+1}})=-K_{E_s}+C,
\]

which has zero degree on \(C\) and nonnegative degree on every other irreducible curve. It is big. Full restriction is preserved by (9).

### Point endpoint

If the surface Mori program reaches a point contraction, then \(\rho(E_s)=1\). The lifted map is a primitive type-II contraction with exceptional surface \(E_s\).

That surface still has a Du Val singularity. In particular it is neither \(\mathbb P^2\) nor \(\mathbb F_1\). Its anticanonical class is ample because it is nef and big on a Picard-one surface. [Gross, Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43) supplies a projective smoothing of the target.

### Curve endpoint

Suppose instead that the surface Mori program ends in a contraction

\[
E_s\longrightarrow B,\qquad \rho(E_s/B)=1.
\]

Since \(E_s\) is rational, \(B\simeq\mathbb P^1\), and \(\rho(E_s)=2\). Its lift is a primitive type-III contraction.

There can be no reducible fibre on this surface Mori fibration. Indeed, two distinct components of a reducible fibre have positive intersection, negative self-intersection, and are not numerically proportional. Equivalently, a component proportional to the full fibre would have self-intersection zero. Either description contradicts relative Picard rank one.

For a normal primitive type-III exceptional surface, the conic-bundle description in [Gross, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9512002#page=5) says that a singular fibre is either reducible and reduced, or a double line. Surface singularities on a double line are two \(A_1\) points. Since \(E_s\) remains singular and reducible fibres are excluded, its total ADE rank \(t\) satisfies

\[
t\ge2.
\tag{11}
\]

Let \(T_s\) be its smooth minimal resolution. The rational weak del Pezzo formulas give

\[
\rho(T_s)=2+t=10-K_{E_s}^2.
\]

Hence

\[
E_s^3=K_{E_s}^2=8-t\le6.
\tag{12}
\]

[Gross, Theorem 1.7](https://arxiv.org/pdf/alg-geom/9512002#page=13) therefore gives a projective smoothing of this primitive type-III target.

The program cannot continue indefinitely: each ordinary birational step lowers the surface Picard rank. Starting from a singular degree-five surface, \(\rho(E)\le4\). Thus at most three ordinary flops occur before one of these actual transitions.

## The smooth weak surface

It remains to handle the case where \(E\) is smooth while \(\bar E\) is singular.

The curves contracted by \(q_E\) are all the \((-2)\)-curves on the smooth weak del Pezzo surface \(E\). Because the ambient small factor has independent ordinary nodes, these curves are disjoint. Their root configuration is therefore \(A_1\) or \(2A_1\), the only nonzero collections of mutually orthogonal effective roots in degree five.

Use the usual marking

\[
\operatorname{Pic}(E)=
\mathbb Z h\oplus\mathbb Z e_1\oplus\cdots\oplus\mathbb Z e_4,
\qquad h^2=1,\quad e_i^2=-1.
\]

The classification permits the effective root set to be written as

\[
R=e_1-e_2
\quad\text{or}\quad
R=e_1-e_2,\ R'=e_3-e_4.
\tag{13}
\]

The class \(e_2\) is represented by an irreducible \((-1)\)-curve \(L\), and \(R\cdot L=1\).

Here irreducibility can also be checked without assuming a generic surface. Riemann–Roch makes \(e_2\) effective. It has anticanonical degree one and nonnegative intersection with every effective root in (13). If its effective representative were \(C+\sum n_iR_i\), the unique positive-degree component \(C\) would satisfy \(C^2\ge-1\) by adjunction. Disjointness of the roots and

\[
e_2\cdot R_i=C\cdot R_i-2n_i\ge0
\]

would then imply

\[
e_2^2=C^2+2\sum_i n_i(C\cdot R_i-n_i)
\ge-1+2\sum_i n_i^2,
\]

contradicting \(e_2^2=-1\) unless all \(n_i=0\).

Blow down \(L\) on the smooth surface. The image of \(R\) becomes a \((-1)\)-curve and can be blown down next. Thus there is a projective birational surface morphism contracting precisely the connected pair \(R\cup L\). Its intersection matrix is

\[
\begin{pmatrix}-2&1\\1&-1\end{pmatrix},
\tag{14}
\]

which is negative definite.

Pulling back an ample divisor from the resulting smooth surface gives a nef and big class vanishing exactly on this pair. Full restriction (2) extends it, with positive values on all old nodal fibres, to a global relative divisor.

The resulting threefold contraction is small and has a connected two-curve exceptional fibre. Both curves are ordinary individually: \(R\) is a curve of \(q\), and \(L\) lies in the smooth surface with \(K_E\cdot L=-1\). Their common small target is nonordinary and therefore smoothable.

This proves the theorem also when the weak surface is smooth.

## The reduced normal obstruction

If \(m=4\), equation (6) becomes

\[
r=N+k+1=N+\rho(E).
\tag{15}
\]

Thus every anticanonical \(A_4\) model automatically has full restriction rank and escapes by the theorem. No additional lifting hypothesis is needed for that root type.

For a singular anticanonical model with no actual transition on any projective flop model, full rank is now impossible. Equations (5) and (6) give the necessary inequalities

\[
1\le m\le3,\qquad
N+k+1\le r\le N+k+4-m.
\tag{16}
\]

Equivalently, the residual normal configurations have the following exact rank ranges:

| Root type of \(\bar E\) | Total root rank \(m\) | Remaining possible total restriction rank |
| --- | --- | --- |
| \(A_1\) | \(1\) | \(N+k+1,\ N+k+2,\ N+k+3\) |
| \(A_2\) or \(2A_1\) | \(2\) | \(N+k+1,\ N+k+2\) |
| \(A_3\) or \(A_2+A_1\) | \(3\) | \(N+k+1\) |
| \(A_4\) | \(4\) | none |

Here \(k\) counts anticanonical nodes on the surface, and \(t=m-k\) is the ADE rank still present on \(E\). These are necessary residual conditions, not existence claims and not proofs of nonsmoothability.

If \(m=0\), a Cartier smooth surface cannot pass through a threefold node, so \(k=0\) and \(E=\bar E\) is a smooth ample degree-five del Pezzo surface. The accepted [smooth degree-five rank-defect theorem](degree-five-pencil-small-escape.md) gives escape when \(r<N+5\). The distinct smooth full-rank case \(r=N+5\), including its fixed-target persistence obstruction, is unchanged.

Together with [the completed nonnormal escape](connected-conductor-one-defect-escape.md), this leaves only the smooth full-rank block and the lower-rank normal ADE rows above inside the relative-nef single-prime scope.

## Scope

The theorem uses full restriction exactly where a surface Mori contraction is lifted. Rank counting preserves that property after each ordinary flop, including the external curves created by earlier flops. No analogous extension is claimed in the remaining rows of (16).

The argument does not show that the original point target is smoothable, produce the relative-nef single-prime contraction from the general Chern selector, eliminate the remaining ADE restriction defects, or prove a uniform Picard bound.
