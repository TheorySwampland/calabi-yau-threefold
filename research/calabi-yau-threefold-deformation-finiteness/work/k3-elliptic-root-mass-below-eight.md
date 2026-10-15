# Elliptic root coefficient mass below eight

Date: 2026-10-16. Status: proved. This note extends the nonzero nef-part case of [the mass-below-seven theorem](k3-nef-part-root-mass.md). The earlier file is unchanged. The integral-coefficient case uses the new [mass-below-eight root lemma](k3-root-mass-below-eight.md), while the fractional-coefficient argument is given below.

## Statement

Let \(S\) be a projective complex K3 surface. Let \(J\) be an integral ample class and \(N\in\operatorname{NS}(S)\) an integral pseudoeffective class with Zariski decomposition

\[
N=P+R,
\qquad
P\ne0,
\qquad
P^2=0,
\qquad
R=\sum_{i=1}^r a_i\Gamma_i.
\tag{1}
\]

Here \(P\) is nef, the \(a_i\) are positive rational numbers, the \(\Gamma_i\) are distinct smooth rational curves with negative-definite intersection matrix, and \(P\Gamma_i=0\). Suppose that the class \(A=J+N\) has a reduced effective representative.

**Theorem.** If

\[
t=\sum_i a_i<8,
\tag{2}
\]

then

\[
A^2\ge J^2>0.
\tag{3}
\]

The empty negative part follows immediately from \(A^2=J^2+2JP\). No degree restriction or basepoint-freeness assumption is imposed on \(J\). The proof does not assume that \(N\) or its negative part has an effective integral representative.

## Fractional estimate

Write

\[
C_{ih}=-\Gamma_i\Gamma_h,
\qquad
a=u+v,
\qquad
v_i=\lfloor a_i\rfloor,
\qquad
0\le u_i<1,
\tag{4}
\]

and first assume \(u\ne0\). Define

\[
\begin{gathered}
U=N-\sum_i v_i\Gamma_i
=P+\sum_i u_i\Gamma_i,\\
q=Cu,\qquad p=Cv,\qquad j_i=J\Gamma_i,\\
k_0=u^TCu=-U^2,
\qquad t_0=\sum_i u_i,
\qquad M=\sum_i v_i.
\end{gathered}
\tag{5}
\]

The class \(U\) is integral. Consequently, \(k_0\) is a positive even integer and each \(q_i=-U\Gamma_i\) is integral. Since

\[
q_i=2u_i-\sum_{h\ne i}(\Gamma_i\Gamma_h)u_h<2,
\]

we have

\[
q_i\le1,
\qquad
2\le k_0=\sum_i u_iq_i\le t_0.
\tag{6}
\]

The actual reduced divisor \(A\) satisfies \(A\Gamma_i\ge-2\), so

\[
j_i\ge1\ge q_i,
\qquad
j_i\ge q_i+p_i-2.
\tag{7}
\]

These two inequalities give

\[
p_i+2q_i-2j_i
\le\min(p_i,4-p_i)\le2.
\tag{8}
\]

Put

\[
\begin{aligned}
\Delta
&=-N^2-2JN\\
&=k_0-2JU+
\sum_i v_i(p_i+2q_i-2j_i)\\
&\le k_0-2JU+2M.
\end{aligned}
\tag{9}
\]

The number \(\Delta\) is an even integer, and \(A^2=J^2-\Delta\). Thus it suffices to prove \(\Delta\le0\).

If \(k_0\ge4\), then \(t_0\ge4\), while \(t_0+M<8\) implies \(M\le3\). Since \(JU=JP+\sum_i u_i j_i\ge JP+t_0\), equation (9) gives

\[
\Delta\le k_0-2JP-2t_0+6
\le2-2JP<2.
\tag{10}
\]

Evenness of \(\Delta\) gives \(\Delta\le0\). Only \(k_0=2\) remains.

## The degree-five residue

Assume \(k_0=2\). Since \(U\) is integral, \(U^2=-2\), and \(JU>0\), K3 Riemann–Roch gives an effective integral divisor \(E\) of class \(U\). Write \(P=cF\), where \(F\) is primitive integral nef isotropic and \(c>0\) is rational. The class \(F\) defines a genus-one fibration with no multiple fiber. Because \(FE=0\), the divisor \(E\) is vertical.

Recall the fiberwise Zariski decomposition from the earlier theorem. On each fiber, write

\[
F_b=\sum_h m_{bh}\Theta_{bh},
\qquad
E_b=\sum_h z_{bh}\Theta_{bh},
\qquad
\alpha_b=\min_h\frac{z_{bh}}{m_{bh}}.
\tag{11}
\]

Then

\[
E_b=\alpha_bF_b+
\sum_h(z_{bh}-\alpha_bm_{bh})\Theta_{bh}.
\tag{12}
\]

The residual has proper fiber support and is negative definite. Summing (12) over the fibers therefore gives the Zariski decomposition of \(E\); its negative part is exactly \(\sum_i u_i\Gamma_i\), by uniqueness.

A fractional residual coefficient forces some \(\alpha_b\) to be nonintegral. For that fiber, \(\alpha_b>0\), every integral coefficient \(z_{bh}\ge1\), and some fiber multiplicity \(m_{bh}>1\). Such a nonmultiple fiber has at least five components, as proved by the intersection-matrix argument in the earlier note. Consequently,

\[
JU=JE\ge5.
\tag{13}
\]

Equations (6) and (2) give \(M\le5\). Hence (9) gives \(\Delta\le2\). If \(\Delta>0\), its evenness forces \(\Delta=2\), and equality throughout forces

\[
JU=5,
\qquad M=5,
\qquad
p_i+2q_i-2j_i=2
\quad\text{whenever }v_i>0.
\tag{14}
\]

The degree equality \(JE=5\) has a precise geometric consequence. The divisor \(E\) is exactly the sum, with coefficient one, of the five components of a single nonreduced fiber, and each component has \(J\)-degree one. There can be no additional component, no higher coefficient, and no larger component degree, because integral ampleness would make \(JE>5\).

## Five-component fiber

We determine this fiber using only its intersection matrix. Let \(B\) be the adjacency matrix of the component graph. The negative intersection matrix is \(2I-B\); it is positive semidefinite with one-dimensional kernel spanned by the positive primitive fiber multiplicity vector. Its proper principal submatrices are positive definite, so every edge is simple.

The graph is connected and has spectral radius two. If it contains a cycle, it must be exactly that cycle: any additional vertex or edge would increase the spectral radius strictly. A cycle has constant primitive multiplicities, all equal to one, contrary to the nonreduced fiber. The graph is therefore a tree.

A five-vertex tree with maximum degree at most two is a path and has no positive kernel for \(2I-B\). If its maximum degree is three, its three arms have lengths \(1,1,2\). At the degree-three vertex let the positive multiplicity be \(m\). The two short arms have multiplicity \(m/2\); the two vertices of the long arm have multiplicities \(2m/3\) and \(m/3\). The equation at the central vertex would then give

\[
2m=\frac m2+\frac m2+\frac{2m}{3}
=\frac{5m}{3},
\tag{15}
\]

which is impossible. Thus the tree is the four-arm star. Its primitive multiplicities are two at the center and one at each outer component. Denote these components by \(Z,E_1,E_2,E_3,E_4\). Then

\[
F_b=2Z+\sum_{h=1}^4E_h,
\qquad
U\sim E=Z+\sum_{h=1}^4E_h,
\tag{16}
\]

and the Zariski decomposition is

\[
P=\frac12F,
\qquad
\sum_i u_i\Gamma_i=\frac12\sum_{h=1}^4E_h.
\tag{17}
\]

This is the \(I_0^*\) fiber, but no Kodaira classification table has been used.

## Excluding the equality

For every root \(\Gamma_i\) in the original negative support, \(q_i=-U\Gamma_i\). Equations (16)–(17) give

\[
-UE_h=1,
\qquad -UZ=-2.
\tag{18}
\]

For any other \(\Gamma_i\), effectivity of \(E\) and absence of \(\Gamma_i\) from its support give \(-U\Gamma_i=-E\Gamma_i\le0\). Therefore \(q_i=1\) is possible only at the four outer components.

Equality in (8) forces \(p_i=2\) and \(q_i=j_i=1\). By (14), these conditions hold wherever \(v_i>0\). Hence \(v\) is supported on the four outer components. These components are pairwise disjoint, so on that support \(p_i=(Cv)_i=2v_i\). Thus every positive \(v_i\) equals one, giving

\[
M=\sum_i v_i\le4.
\tag{19}
\]

This contradicts \(M=5\) in (14). Consequently \(\Delta\ne2\), and its evenness gives \(\Delta\le0\). This completes the fractional-coefficient proof.

## Integral coefficient and scope

If \(u=0\), then all coefficients of \(R\) are integral and \(t<8\) implies \(t\le7\). The integral-coefficient section of [the mass-below-eight root lemma](k3-root-mass-below-eight.md) gives

\[
\Delta_R=-R^2-2JR\le0.
\tag{20}
\]

Its argument uses the same actual reduced divisor \(A\), the inequalities \(A\Gamma_i=j_i-(Ca)_i\ge-2\), and the intersection consequences when root curves are forced to be components of \(A\). These inputs are unchanged by \(P\Gamma_i=0\); a reduced representative of \(J+R\) is not required. Thus

\[
A^2=J^2+2JP-\Delta_R\ge J^2+2JP>0.
\tag{21}
\]

This proves the theorem in every case. The nonzero nef part is excluded whenever a surrounding argument supplies \(A^2\le0\) and \(t<8\). The vanishing-nef-part equality configuration and any bound allowing \(t=8\) are separate questions.
