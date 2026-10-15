# The middle profile of a TC3 triangle

Date: 2026-10-16, batch 34. Consider a zero-outer component on the complementary TC3 side of the H6 cut. Suppose this component has exactly three special points: the original finite boundary \(K=WD\), one retained conifold \(C\), and a node separating the original MUM point \(T\) together with the other two conifolds. Its outer boundary phase is one and its middle Hodge weight at \(K\) is \(5/6\).

There are precisely two possible integral middle profiles with quasi-unipotent third monodromy and retained nontrivial \(C\):

| Integral norm | Middle node | Middle node weight | Middle energy \(b\) | Remaining TC2 energy if the total is \(5/6\) |
| ---: | --- | ---: | ---: | ---: |
| \(1\) | Finite order four | \(1/4\) | \(1/12\) | \(3/4\) |
| \(3\) | Negative unipotent, positive square | \(1/2\) | \(1/3\) | \(1/2\) |

In the second case, the opposite zero-outer component must lose the nilpotent part on the negative-eigenvalue plane: its node limit is \(-I\) there. The degree calculation itself excludes neither row. This note gives the exact middle quotient and necessary profiles; it does not establish compatible gluing or classify the remaining TC2 tree.

## The exact middle quotient

Use the symplectic form \(\omega(x,y)=x^tJy\) and \(\tau_u=I+uu^tJ\). The finite plane

\[
F=\langle w,d\rangle,\qquad \omega(w,d)=1,
\]

is unimodular in the integral lattice. In its ordered basis,

\[
J_F=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad
K_F=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\tag{1}
\]

The complement \(E=F^\perp\) is fixed by \(K\). Write the transported integral conifold vector as

\[
u=u_F+u_E,\qquad u_F=pw+qd,
\qquad p=\omega(u,d),\quad q=-\omega(u,w)\in\mathbf Z.
\tag{2}
\]

If \(u_E\ne0\), this vector is fixed by both \(K\) and \(\tau_u\). The symplectic quotient \(u_E^\perp/\mathbf R u_E\) identifies with \(F\), and the induced conifold is exactly \(\tau_{u_F}\): for \(v\in F\), the difference between \(\tau_u v\) and \(\tau_{u_F}v\) is \(u_E\omega(u_F,v)\). If \(u_E=0\), the same decomposition is already a direct sum.

Thus the semisimple root has the rank-two middle representation

\[
(K_F,C_F),\qquad
C_F=\tau_{(p,q)}
=\begin{pmatrix}1-pq&p^2\\-q^2&1+pq\end{pmatrix},
\tag{3}
\]

and a trivial real plane. For \(u_F\ne0\), the middle representation is irreducible: a nontrivial transvection has only one invariant real line, which the nonreal finite rotation \(K_F\) cannot preserve.

The top Hodge line is flat when the outer arrow is zero. Its characters at \(K\) and \(C\) are both one, so the product relation also makes its node character one. Hence the node's nontrivial finite eigenvalues belong to the middle pair.

The third middle matrix is

\[
L=(K_FC_F)^{-1},\qquad
\operatorname{tr}L=1-Q(p,q),\qquad
Q(p,q)=p^2-pq+q^2.
\tag{4}
\]

The eigenvalues of a polarized peripheral matrix have absolute value one. Consequently \(0<Q\le3\). Since

\[
4Q=(2p-q)^2+3q^2,
\]

the integer possibilities are \(Q=1,3\); \(Q=2\) has no integer solution. Their respective solutions form the \(K_F\)-orbits of \((1,0)\) and \((1,-1)\). Indeed the bound gives \(|p|,|q|\le2\), and the two sets are

\[
\begin{aligned}
Q=1:&\quad \pm(1,0),\ \pm(0,1),\ \pm(1,1),\\
Q=3:&\quad \pm(1,-1),\ \pm(1,2),\ \pm(2,1).
\end{aligned}
\tag{5}
\]

There is no positive-unipotent middle node: trace two would require \(Q=-1\). If \(u_F=0\), the conifold disappears in the semisimplification and the third middle matrix is finite order six; this cannot give the infinite node under consideration.

## Signed representatives

For \(Q=1\), take \(u_F=w\). Then

\[
C_F=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
L_4=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{6}
\]

With the polarization convention \(S_F=-J_F\), the middle Hodge line satisfies \(iS_F(z,\bar z)>0\). The vector \((1,-i)^t\) has this sign and is an \(i\)-eigenvector of \(L_4\). Its period-action Hodge weight is therefore \(1/4\), rather than \(3/4\). The same calculation for \(K_F\), using \((1,e^{-\pi i/3})^t\), gives its prescribed middle weight \(5/6\).

For \(Q=3\), take \(u_F=w-d\). Then

\[
C_F=\begin{pmatrix}2&1\\-1&0\end{pmatrix},
\qquad
L_-=\begin{pmatrix}-1&0\\3&-1\end{pmatrix}
=-\tau_d^3,
\qquad
L_-^2=\tau_d^6.
\tag{7}
\]

Its square is a positive conifold. All representatives in (5) have these same signed classes because conjugation by powers of \(K_F\) preserves the symplectic form and \(K_F\).

The finite-order statement in the first row concerns the middle quotient and the pure root limit. If \(u_E\ne0\), the exact rank-four node can additionally carry a nonsplit block at eigenvalue one. Its disappearance or exclusion is a separate issue.

## Sharp parabolic degree

Let \(M=E^{2,1}\), let \(b=\operatorname{pardeg}M\), and let \(\eta\) be the middle node weight. Since the retained conifold has weight zero,

\[
b=\deg M+\frac56+\eta.
\tag{8}
\]

The nontrivial conifold forces a nonzero middle Higgs arrow and \(b>0\). On a three-punctured projective line its logarithmic target has parabolic difference degree \(1-2b\).

At a finite point with source weight \(a\), target weight \(1-a\), and ordinary logarithmic vanishing order \(k\), the parabolic zero length is \(k+1-2a\). Holomorphic extension after the finite cover gives the least allowed length \(1/3\) at \(a=5/6\), attained by \(k=1\). At the finite order-four node \(a=1/4\), the least length is \(1/2\), attained by \(k=0\). At the negative-unipotent node, both weights are \(1/2\), and its nonzero residue gives length zero.

Thus (8) and the divisor bounds give

\[
\begin{array}{c|c|c|c}
\eta & b\pmod{\mathbf Z} & 1-2b\text{ is at least} & b\\ \hline
1/4 & 1/12 & 1/3+1/2 & 1/12\\
1/2 & 1/3 & 1/3 & 1/3
\end{array}
\tag{9}
\]

with no other positive possibilities. In both rows the ordinary Deligne middle lines have degree \(-1\), and the ordinary logarithmic Higgs divisor is exactly the finite \(K\)-point. There are no additional zeros. The parabolic Hodge chain with these two line bundles and this single zero satisfies the corresponding degree and stability inequalities: its only generic invariant line has parabolic degree \(-b<0\). In particular the sharp local divisor calculation supplies no further contradiction.

For comparison, a positive-unipotent node would have \(\eta=0\), so \(b\equiv5/6\pmod{\mathbf Z}\), while the \(K\)-zero already gives \(b\le1/3\). It is excluded independently by the degree calculation.

## Forced loss on the opposite side

The opposite orientation of the negative node is

\[
L_-^{-1}=-\tau_d^{-3},\qquad
\log\bigl((L_-^{-1})^2\bigr)=-6N_d,
\qquad N_d=dd^tJ_F.
\tag{10}
\]

Its primitive form \(S_F(-6N_d)\) is nonzero negative semidefinite. A nontrivial rank-one logarithm in the middle pair of a polarized zero-outer CY-type variation has the positive conifold sign. Real symplectic conjugation preserves this sign, and negative semidefiniteness is closed under matrix convergence.

The outer node phase is one on the opposite component as well, so the negative-eigenvalue plane belongs entirely to its middle pair. It cannot move into the outer unitary plane. If its nilpotent part survived in a polarized component limit, (10) would have the forbidden sign. Therefore

\[
\boxed{L_{\mathrm{opposite}}^{\mathrm{limit}}\bigm|_{\text{negative plane}}=-I.}
\tag{11}
\]

This conclusion permits independent component normalizations and loss of the Jordan block. It does not assert that the two limiting matrices are inverse in one common limiting frame.

Under the stated total TC3 middle energy \(5/6\), subtracting (9) leaves \(3/4\) or \(1/2\) on the TC2 subtree. The analysis of that subtree and of actual collar gluing is separate.

## Certificate

The new [exact certificate](period-tc3-middle-triangle.py) checks the integral projection, both exhaustive norm classes, their signed matrix representatives and eigenvectors, the positive and negative primitive forms, and the parabolic-degree arithmetic. It passed with

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-tc3-middle-triangle.py

No previous certificate was rerun.
