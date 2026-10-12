# Null-curve transition

This note records a topological consequence of the residual rank-four configuration. It explains why local contraction and conifold smoothing do not return to the projective deformation-finiteness problem, even when the contraction and smoothing exist.

## Setting

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), finite fundamental group, and \(b_2(X)=4\). Put

\[
c=c_2(X)\ne0,\qquad
W=\ker\bigl(c:H^2(X,\mathbb R)\longrightarrow\mathbb R\bigr).
\]

Assume that the cubic intersection form vanishes identically on \(W\). These hypotheses hold in the residual configuration of [the null-curve note](quotient-null-curve.md), where the cubic factors as \(F=cQ\).

A common-null curve has homology class \(a\,\operatorname{PD}(c)\) for a positive real number \(a\). The formal-neighborhood argument in [the thickening note](quotient-null-thickening.md) restricts the normal bundle of every such curve to \((-1,-1)\), \((0,-2)\), or \((1,-3)\). That restriction alone does not assert a contraction. Here we consider disjoint curves of the first type.

## Proposition

Suppose that \(C_1,\ldots,C_r\subset X\) are pairwise disjoint common-null curves with

\[
N_{C_i/X}\simeq\mathcal O_{\mathbb P^1}(-1)^{\oplus2}.
\]

If \(r\ge2\), their analytic contraction admits a simultaneous smoothing \(M\). Every such smoothing has

\[
H^2(M,\mathbb R)\simeq W,
\qquad
\alpha^3=0\quad\text{for every }\alpha\in H^2(M,\mathbb R).
\tag{1}
\]

In particular the underlying smooth manifold of \(M\) admits no symplectic structure and therefore no Kähler structure. It has trivial canonical bundle, the same fundamental group as \(X\), and

\[
b_2(M)=3,\qquad
b_3(M)=b_3(X)+2r-2,\qquad
e(M)=e(X)-2r,\qquad
c_2(M)=0\ \text{in }H^4(M,\mathbb R).
\tag{2}
\]

In the Euler-zero residual case, \(b_3(X)=10\), so \(b_3(M)=2r+8\) and \(e(M)=-2r\).

### Contraction and smoothing

A \((-1,-1)\)-curve has an analytic neighborhood modeled on the zero section of \(\mathcal O(-1)^{\oplus2}\), which contracts to an ordinary double point. The disjoint local contractions glue to a compact analytic contraction of \(X\). Since \([C_i]=a_i\operatorname{PD}(c)\) with all \(a_i>0\), for \(r\ge2\) there is a relation

\[
\sum_i\lambda_i[C_i]=0
\quad\text{with every }\lambda_i\ne0.
\]

Friedman's smoothing criterion, together with unobstructedness, gives the asserted smoothing. A convenient primary account is Friedman–Picard–Suan, [§2.2, especially Theorem 2.6](https://arxiv.org/pdf/2404.11840), which also states triviality of the canonical bundle of the smoothing. No projectivity of the contracted analytic space or of its smoothing is being assumed.

### Cohomology and cubic

Take disjoint closed tubular neighborhoods \(U_i\) of the \(C_i\), and let

\[
V=X\setminus\bigcup_i\operatorname{int}(U_i).
\]

The local conifold surgery replaces the disk bundle \(U_i\), which retracts to \(S^2\), by a Milnor neighborhood \(U_i'\), which retracts to \(S^3\). Their common boundary is diffeomorphic to \(S^2\times S^3\). Thus \(M\) is obtained by gluing the \(U_i'\) to the same complement \(V\).

The Thom exact sequence for the real codimension-four submanifolds \(C_i\subset X\) gives

\[
H^2(X,\mathbb R)\xrightarrow{\sim}H^2(V,\mathbb R).
\]

The degree-two Mayer–Vietoris sequence for \(M=V\cup\bigcup_iU_i'\) gives

\[
H^2(M,\mathbb R)
\simeq
\ker\left(H^2(V,\mathbb R)
\longrightarrow
\bigoplus_i H^2(\partial U_i,\mathbb R)\right).
\]

Under the preceding identification, the \(i\)-th restriction is evaluation on \([C_i]\). The kernel is therefore exactly \(W\), proving the first part of (1).

Any class in this kernel has a closed differential-form representative on \(V\) that vanishes near its boundary: its restriction to the boundary is exact, and a collar cut-off removes that exact form. Extend this representative by zero into the \(U_i\) and into the \(U_i'\). Its cubic integral is the same on \(X\) and on \(M\). Hence the cubic on \(H^2(M,\mathbb R)\) is the restriction of the cubic of \(X\) to \(W\), which is zero.

A symplectic form on a compact six-manifold has nonzero cubic integral. Thus (1) excludes every symplectic structure on the underlying smooth manifold, independently of its complex structure.

### Remaining invariant

Removing an embedded real codimension-four submanifold does not alter the fundamental group, and the boundary and both local replacement pieces are simply connected. Van Kampen therefore gives \(\pi_1(M)\simeq\pi_1(X)\).

Each replacement changes Euler characteristic by \(e(S^3)-e(S^2)=-2\). Together with \(b_1=0\), Poincaré duality and \(b_2(M)=3\), this proves the Betti-number and Euler formulas in (2).

Finally, the tangent bundles agree up to homotopy on the common complement. A degree-two class in \(H^2(M,\mathbb R)\) can be represented by a form supported in the interior of \(V\), as above. The first Pontryagin pairing is consequently unchanged. Since both canonical bundles are trivial, \(p_1=-2c_2\), and therefore

\[
c_2(M)\cdot\alpha
=
c_2(X)\cdot\alpha
=
0
\qquad(\alpha\in W).
\]

Poincaré duality proves the last assertion of (2).

## Consequence for the research route

Even the favorable \((-1,-1)\) local model does not produce new projective Calabi–Yau threefolds by this transition. The obstruction is stronger than lack of a known polarization: every degree-two class on the resulting smooth manifold has zero cube.

The proposition is conditional on the stated disjoint curves. It neither proves that common-null curves exist nor supplies a contraction for a \((1,-3)\)-curve. For that local distinction, see Hua–Keller, [the introduction and Theorem C](https://arxiv.org/pdf/1810.00749): rigidity is weaker than formal contractibility. The new thickening constraint must still be connected to an appropriate contraction criterion if that route is pursued.
