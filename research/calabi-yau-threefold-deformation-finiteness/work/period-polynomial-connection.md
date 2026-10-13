# Polynomial connection condition for the ten puncture candidate

Date: 2026-10-14. Status: explicit necessary algebraic normal forms for any polarized realization with the Hodge profile \((a,b)=(1,3)\). The two forms incorporate the canonical Deligne bundle, relative Griffiths transversality, all nine conifold residue ranks, and the regular-nilpotent residue at the MUM point. They give a finite accessory-parameter problem, but do not solve its prescribed-monodromy equations or bound the parameter \(n\).

## Setup

Put the unique MUM point at \(\infty\), write the nine conifold points as distinct \(a_1,\ldots,a_9\in\mathbf C\), and set

\[
Q(z)=\prod_{i=1}^9(z-a_i).
\tag{1}
\]

The [filtered tangent and bundle calculation](period-new-filtered-tangent.md) leaves exactly two possibilities for the Lagrangian Hodge subbundle \(F^2\):

\[
F^2\simeq\mathcal O(3)\oplus\mathcal O(1)
\quad\hbox{or}\quad
F^2\simeq\mathcal O(2)^{\oplus2},
\qquad V\simeq F^2\oplus(F^2)^*.
\tag{2}
\]

The splitting can be chosen symplectically. Given any holomorphic complement to \(F^2\), its failure to be isotropic is corrected by a holomorphic map from the complement to \(F^2\); over \(\mathbf C\), subtracting half its skew pairing gives an isotropic complement. Thus the standard constant symplectic matrices below are legitimate.

For a splitting \(V=\bigoplus_i\mathcal O(k_i)\), choose the finite-chart frame and write

\[
\nabla=d+\frac{P(z)}{Q(z)}\,dz.
\tag{3}
\]

The frame at infinity is obtained by multiplying its \(i\)-th vector by \(z^{k_i}\). Therefore the logarithmic condition at infinity is exactly

\[
\deg P_{ij}\le8+k_i-k_j.
\tag{4}
\]

If \(P_{ij}[r]\) denotes the coefficient of \(z^r\), put \(B_{ij}=P_{ij}[8+k_i-k_j]\). In the infinity frame the residue is

\[
N_\infty=-\left(B+\operatorname{diag}(k_i)\right).
\tag{5}
\]

The sign follows from \(dz/z=-dw/w\), \(w=1/z\). The finite residue at \(a_i\) is \(P(a_i)/Q'(a_i)\).

## Split Hodge flag

Suppose \(F^2=\mathcal O(3)\oplus\mathcal O(1)\). Its subbundle \(F^3=\mathcal O(1)\) can be taken to be the second summand: an injection with zero component into that summand would be a section of \(\mathcal O(2)\) and would vanish somewhere, contradicting the subbundle condition; a shear removes the remaining component. Order the symplectic splitting by Hodge degree, with

\[
(k_1,k_2,k_3,k_4)=(1,3,-3,-1),
\qquad Q_V(e_1,e_4)=Q_V(e_2,e_3)=1.
\]

Griffiths transversality and the symplectic condition first give a numerator of the form

\[
\begin{pmatrix}
h&b&c&d\\
r&f&g&c\\
0&s&-f&-b\\
0&0&-r&-h
\end{pmatrix}.
\tag{6}
\]

The outer logarithmic Higgs divisor contains all nine conifolds, so \(r=Q\ell\), with \(\ell\) of degree at most one. The middle numerator \(s\) has degree at most two and is nonzero at each \(a_i\). At a conifold, the residue of (6) has rank one and its \((3,2)\) entry is nonzero. Its last row forces \(h(a_i)=0\). Since \(\deg h\le8\), all nine zeros imply \(h=0\). Thus every realization in this case admits

\[
\boxed{
P(z)=
\begin{pmatrix}
0&b&c&d\\
Q\ell&f&g&c\\
0&s&-f&-b\\
0&0&-Q\ell&0
\end{pmatrix},
}
\tag{7}
\]

with the bounds

\[
\deg(b,c,d,f,g,s,\ell)\le(6,12,10,8,14,2,1).
\tag{8}
\]

The finite rank-one conditions are precisely

\[
\boxed{
f^2+gs\equiv0,\qquad
bf+cs\equiv0,\qquad
b^2+ds\equiv0\pmod Q,
\qquad s(a_i)\ne0.
}
\tag{9}
\]

Indeed, at a zero of \(Q\), the third row \((0,s,-f,-b)\) is nonzero; the first and second rows must respectively be \(b/s\) and \(f/s\) times this row. This gives exactly (9). Conversely (9) makes all rows proportional and gives rank one. A rank-one symplectic endomorphism is nilpotent, so no additional finite nilpotence equation is necessary.

Write \(u_j=u[j]\) for a coefficient. Equations (5) and (7) give

\[
-N_\infty=
\begin{pmatrix}
1&b_6&c_{12}&d_{10}\\
\ell_1&f_8+3&g_{14}&c_{12}\\
0&s_2&-f_8-3&-b_6\\
0&0&-\ell_1&-1
\end{pmatrix}.
\tag{10}
\]

The MUM residue condition is

\[
\operatorname{tr}(N_\infty^2)=
\operatorname{tr}(N_\infty^4)=0,
\qquad \ell_1s_2\ne0.
\tag{11}
\]

For a symplectic \(4\times4\) matrix, the two trace equations make the characteristic polynomial equal to \(x^4\). The lower-subdiagonal product in (10) is nonzero, so the cube is nonzero and the nilpotent is regular. Thus (11) is an explicit pair of polynomial equations and two nonvanishing conditions. The extra outer zero is \(q=-\ell_0/\ell_1\); the two middle zeros are the roots of \(s\).

The sparse form also gives a direct scalar-equation construction. For the finite-chart generator \(e_1\) of \(F^3\),

\[
\nabla_{\partial_z}e_1=\ell e_2,
\qquad
\det\left(e_1,\nabla_{\partial_z}e_1,
\nabla_{\partial_z}^2e_1,\nabla_{\partial_z}^3e_1\right)
=-\frac{\ell^4s^2}{Q^2}.
\tag{12}
\]

To obtain the determinant, use the successive new components \(1,\ell,\ell s/Q,-\ell^2s/Q\). Hence \(e_1\) is cyclic away from the zeros of \(Q\ell s\), and solving the resulting four-by-four linear system gives its scalar fourth-order equation. Extra scalar singularities introduced by this cyclic presentation occur only at the outer and middle Higgs zeros; they are not extra singularities of the rank-four connection.

## Nonsplit Hodge flag

Suppose \(F^2=\mathcal O(2)^{\oplus2}\). The subbundle \(F^3=\mathcal O(1)\) is given by two independent linear forms, since they have no common zero. A constant change of frame puts its finite-chart generator in the form

\[
u(z)=\binom z1,
\qquad w(z)=\binom1{-z},\qquad w^tu=0.
\tag{13}
\]

Use the standard symplectic splitting \(F^2\oplus(F^2)^*\). The numerator is

\[
P=\begin{pmatrix}A&B\\C&-A^t\end{pmatrix},
\qquad B=B^t,\quad C=C^t,
\qquad \deg A\le8,\quad\deg B\le12,\quad\deg C\le4.
\tag{14}
\]

The condition \(\nabla F^3\subset F^2\otimes K_{\log}\) says \(Cu=0\). Polynomial symmetry then forces

\[
C=s(z)w(z)w(z)^t,\qquad \deg s\le2.
\tag{15}
\]

At every conifold, \(s(a_i)\ne0\), and the rank-one residue annihilates \(F^3\). Therefore \(A(a_i)u(a_i)=0\). The vector polynomial \(Au\) has degree at most nine and vanishes at all nine roots of \(Q\), whence

\[
\boxed{\quad A(z)u(z)=Q(z)v,\qquad v\in\mathbf C^2\ \hbox{constant}.\quad}
\tag{16}
\]

In particular,

\[
\nabla_{\partial_z}\binom u0=
\binom{(1,0)^t+v}{0},
\qquad
\ell(z)=1+v_1-v_2z
\tag{17}
\]

is the outer-arrow numerator after cancelling \(Q\). The MUM condition requires \(v_2s_2\ne0\).

For a fully polynomial parametrization, put \(Q_0=Q(0)\), \(R(z)=(Q(z)-Q_0)/z\), and take an arbitrary vector polynomial \(t(z)\) of degree at most seven. Then all matrices satisfying (16) and \(\deg A\le8\) have the form

\[
A(z)=v\,(R(z),Q_0)+t(z)(1,-z).
\tag{18}
\]

Let \(a(z)\) be its first column. At a root of \(Q\), equation (16) makes \(A=a\,w^t\). The remaining finite rank-one conditions are exactly the three entries of the symmetric congruence

\[
\boxed{\quad sB+aa^t\equiv0\pmod Q,\qquad s(a_i)\ne0.\quad}
\tag{19}
\]

Indeed the corresponding residue numerator is

\[
\begin{pmatrix}
a w^t&-aa^t/s\\
sww^t&-wa^t
\end{pmatrix}
=\binom a{sw}\,(w^t,-a^t/s),
\]

which has rank one and square zero.

At infinity, let \(A_8\) and \(B_{12}\) be the leading coefficient matrices and let \(E_{22}\) be the two-by-two matrix with only its lower-right entry equal to one. Then

\[
N_\infty=-
\begin{pmatrix}
A_8+2I_2&B_{12}\\
s_2E_{22}&-A_8^t-2I_2
\end{pmatrix}.
\tag{20}
\]

Impose the same two nilpotence equations in (11), together with \(v_2s_2\ne0\). With the Hodge flag at infinity, these two nonzero Higgs arrows again make the nilpotent regular.

## Scope of the Riemann–Hilbert test

Equations (7)–(11), or (14)–(20), are finite polynomial equations, divisibility tests, and nonvanishing conditions in the marked points and connection coefficients. On a curve a meromorphic connection has no additional curvature equation. A solution therefore supplies a logarithmic symplectic connection with the displayed bundle and flag and the required complex residue types. It does not by itself supply a real polarized variation, the prescribed integral lattice, or monodromy equal to \(\rho_n\).

The matrices \(T_n\) in the candidate are all conjugate over \(\mathbf Q\), and hence over \(\mathbf C\); their distinction is integral cubic content. Accordingly these normal-form equations, which record complex local conjugacy types, contain no coefficient that grows with \(n\). A large-\(n\) exclusion cannot follow from these local-type equations alone. It would require controlling the accessory coefficients through the full prescribed monodromy equations, or an additional integral/global obstruction.

For an independently computable condition on the actual isomonodromic Deligne bundle, [period-malgrange-jet.md](period-malgrange-jet.md) derives the first cohomology-obstruction matrix and sixth-order vanishing of its determinant. Its determinant may vanish identically; a proper Malgrange divisor is not assumed in rank four.

All displayed normal-form identities are derived above from the already established bundle splitting, polynomial degree bounds, symplectic linear algebra, and residue ranks. No new external classification theorem or symbolic certificate is used in this note.
