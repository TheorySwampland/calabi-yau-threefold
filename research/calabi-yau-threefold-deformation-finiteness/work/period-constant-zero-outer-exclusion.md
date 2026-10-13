# A rank-one collar excludes the constant-side zero-outer tree

Date: 2026-10-14. Status: an analytic exclusion of the specific three-component [zero-outer pattern](period-constant-zero-outer.md) as a limit of actual polarized horizontal period maps. The new input is the uniform finite-annulus [rank-one collar estimate](period-rank-one-collar.md). It supplies the missing control across the escaping unipotent transition; no bounded transition matrix or unproved continuity of compact-dual flags is assumed. The finite-edge Hodge assignment uses the separate [node Hodge-holonomy argument](period-node-hodge-holonomy.md).

Continuation: [all zero-outer roots](period-zero-tree-reduction.md) now reduce to one retained conifold and a four-conifold branch, whose [indefinite collar](period-indefinite-collar.md) cannot be the longest internal collar. The remaining subdivided branch includes an [actual null-radical Hurwitz cut](period-null-radical-braid.md) with a regular MUM edge. The rank-one theorem here does not apply to that exact MUM edge merely because its semisimplified boundary has rank one.

## A surviving rank-one direction

Let

\[
S_L=\{z=x+iy:0<y<L\},\qquad A_L=S_L/(z\sim z+1).
\]

Consider a sequence of actual polarized horizontal maps \(\Phi_j:S_{L_j}\to D\), with \(L_j\to\infty\), equivariant for

\[
T_j=I+N_j,\qquad N_j=\sigma v_jv_j^tJ,
\qquad 0\ne v_j\in\mathbf R^4,\quad\sigma\in\{1,-1\}.
\tag{1}
\]

The polarization is fixed. Choose the root frame so that the flags \(\Phi_j(i)\) equal a reference flag. Its Hodge metric is then a fixed Euclidean metric. It would also suffice to keep these flags in a fixed compact subset of \(D\).

Assume the following component behavior.

* On each fixed compact subset near the end \(y=1\), the normalized period maps converge to a component map whose top Hodge line is the constant polarized line \(L_0\).
* In a frame normalized at the opposite end \(y=L_j-1\), the monodromy has a nonidentity limit. Equivalently, the Hodge norm of \(v_j\) at that endpoint is bounded below by a positive constant.

Then every accumulation point \(a\) of the unit real vectors

\[
a_j=\frac{v_j}{\|v_j\|_{h_j(i)}}
\]

satisfies

\[
\boxed{\ Q(a,L_0)=0.\ }
\tag{2}
\]

Since \(a\) is real, it is orthogonal to both \(L_0\) and \(\overline{L_0}\). Thus the limiting vanishing-cycle direction must lie in the symplectic complement of the root's outer real plane. The conclusion remains meaningful when \(T_j\to I\) in the root frame.

## Polynomial comparison of Hodge norms

All comparisons in this section use the same flat frame along the radial segment \(x=0\). They do not compare arbitrarily chosen lifts of markings across the node.

Let \(h_j(y)\) be the Hodge metric in that flat frame. The harmonic-bundle decomposition is

\[
\nabla=D_{h_j}+\theta_j+\theta_j^{\dagger}.
\]

For a nonzero flat vector \(u\), metric compatibility of \(D_{h_j}\) gives

\[
\left|\frac{d}{dy}\log\|u\|_{h_j(y)}\right|
\le C\,\|\theta_j(\partial_y)\|.
\tag{3}
\]

The same constant works for every flat vector. The horizontal Schwarz lemma bounds the right side by a constant times the complete annulus density

\[
\lambda_L(y)=\frac{\pi}{L\sin(\pi y/L)}.
\tag{4}
\]

Its radial integral is explicit:

\[
\int_1^t\lambda_L(y)\,dy
=\log\frac{\tan(\pi t/(2L))}{\tan(\pi/(2L))}.
\tag{5}
\]

For \(1\le t\le L/2\), this is at most \(C+\log t\). For \(t=L-1\), it is at most \(C+2\log L\). Consequently there are fixed constants \(C,k>0\) such that

\[
C^{-1}t^{-k}\|u\|_{h_j(1)}
\le\|u\|_{h_j(t)}
\le Ct^k\|u\|_{h_j(1)},
\qquad 1\le t\le L_j/2,
\tag{6}
\]

and the same endpoint comparison holds with a possibly larger power of \(L_j\) between \(1\) and \(L_j-1\). Because (3) is uniform in \(u\), these are comparisons of the full positive quadratic forms. Real symplectic Hodge-normalizing matrices along this chosen radial lift therefore have operator norms and inverse norms bounded by the corresponding powers.

Applying the endpoint comparison to the invariant flat vector \(v_j\), the nonidentity monodromy at the opposite end gives

\[
\boxed{\ \|v_j\|_{h_j(1)}\ge C^{-1}L_j^{-k}.\ }
\tag{7}
\]

This lower bound does not require bounded twisting. A different crossing arc can insert \(T_j^m\), and its full matrix can be very large, but \(T_j^m v_j=v_j\). Equivalently, the Hodge norm of this invariant flat vector at the opposite endpoint is independent of that choice of lift. The argument does not claim a polynomial bound for every transition matrix associated to an arbitrary lifted marking.

## Top-line propagation to the center

Let \(\alpha_j\) be the outer Higgs arrow. The rank-one collar theorem gives

\[
|\alpha_j(x+iy)|_{h_j}\le Ce^{-cy},
\qquad R_0\le y\le L_j/2.
\tag{8}
\]

Use a unit vector in the top Hodge line and a unit vector in the adjacent middle Hodge line, both measured in \(h_j(y)\). Modulo the top line, their flat derivative is precisely the outer arrow. Equation (6) compares their lengths with the fixed root metric, so their projective derivative, measured by the Fubini–Study metric of that root frame, is at most

\[
C y^k|\alpha_j(iy)|_{h_j}
\le C y^k e^{-cy},
\tag{9}
\]

after increasing \(k\). Therefore, uniformly in \(j\),

\[
\operatorname{dist}_{\mathrm{FS}}
\bigl(\Phi_j^3(iY),\Phi_j^3(iL_j/2)\bigr)
\le C\int_Y^{L_j/2}y^k e^{-cy}\,dy
\le C'e^{-c'Y}.
\tag{10}
\]

For each fixed \(Y\), component convergence and the zero outer arrow give \(\Phi_j^3(iY)\to L_0\). First let \(j\to\infty\) in (10), then let \(Y\to\infty\). This proves

\[
\boxed{\ \Phi_j^3(iL_j/2)\longrightarrow L_0
\quad\text{in the root flat frame}.\ }
\tag{11}
\]

The estimate is stronger than an energy argument: it survives the polynomial change of the Hodge metric along the entire root half of the collar. It does not transport a small error in the far component's top line through an uncontrolled transition.

## The contact estimate retains the direction

At the central point choose a top vector \(\Omega_j\) of unit Hodge norm. The contact-square estimate in the rank-one collar theorem is invariant under real symplectic changes of frame and gives

\[
|Q(v_j,\Omega_j)|\le Ce^{-cL_j}.
\tag{12}
\]

Changing the constants absorbs the halving of the collar width and the square root in that theorem. Equation (6), now applied to \(\Omega_j\) as a vector in the flat fiber, implies

\[
\|\Omega_j\|_{h_j(1)}\ge C^{-1}L_j^{-k}.
\tag{13}
\]

Divide (12) by the lower bounds in (7) and (13). With

\[
\omega_j=\frac{\Omega_j}{\|\Omega_j\|_{h_j(1)}},
\]

we obtain

\[
|Q(a_j,\omega_j)|\le C L_j^{2k}e^{-cL_j}\longrightarrow0.
\tag{14}
\]

The unit vectors \(a_j\) have real unit subsequential limits. By (11), the unit vectors \(\omega_j\), after phases and a subsequence, tend to a nonzero vector spanning \(L_0\). Equation (14) proves (2).

The same proof works if the far-end hypothesis is replaced directly by a polynomial lower bound for \(\|v_j\|\) at either endpoint or at the center. Without such a lower bound, division in (14) is unavailable. That limitation is explicit, rather than hidden in an assumed identification of limiting flags.

## Application to the three-component tree

The component tuples of the constant side are

\[
(W,D,A^{-1}),\qquad(S,U,V,R),\qquad(A,R^{-1},Q),
\]

where \(A=WD\), \([A,R]=I\), and \(Q=A^{-1}R\). The limiting root in the proposed zero-outer pattern is

\[
(A_0,I,A_0^{-1}),
\tag{15}
\]

with \(A_0\) of order six. Its nonreal eigenplane is \(F\), and its one-eigenspace is the nondegenerate plane \(F^\perp\).

The pair leaf has a nonconstant elliptic summand on \(F\), in the middle Hodge positions, and a trivial outer summand. Its top-line character at \(A^{-1}\) is therefore one. The actual finite-edge matching supplied by the [node Hodge-holonomy argument](period-node-hodge-holonomy.md#root-hodge-assignment) forces the root top-line character at \(A_0\) to be one. Hence its constant polarized top line \(L_0\) satisfies

\[
L_0\subset\ker(A_0-I)_\mathbf C,
\qquad
\ker(A_0-I)_\mathbf R
=(L_0\oplus\overline{L_0})_\mathbf R.
\tag{16}
\]

At the unipotent edge, the triple-leaf limit retains the nonidentity transvection \(R\), so it supplies the far-end hypothesis. This retention is automatic for the displayed triple-leaf component: its exact representation is the semisimple sum of the irreducible level-three rank-two system on \(E=\langle r,s\rangle\) and the trivial system on \(E^\perp\). A semisimple component limit of its fixed character is isomorphic over \(\mathbf C\) to that representation, and in particular has the same nonzero rank of \(R-I\).

Write the node matrix in the normalized root frame as \(I- v_jv_j^tJ\). The sign is negative because the root sees \(R^{-1}\); the collar theorem permits either sign. The commuting finite factor satisfies

\[
A_jv_j=v_j,
\qquad A_j\longrightarrow A_0.
\tag{17}
\]

Indeed the original vector \(r\) lies in the one-eigenspace of \(A\), and simultaneous conjugation preserves that identity. Any unit subsequential limit \(a\) of \(v_j\) therefore belongs to \(\ker(A_0-I)\). Equations (2) and (16) say that this nonzero real vector in the root outer plane is orthogonal to its polarized top line. It is then orthogonal to its conjugate as well. The plane is nondegenerate, so this is impossible.

Thus:

\[
\boxed{\text{The displayed three-component zero-outer pattern cannot be an actual VHS degeneration.}}
\tag{18}
\]

This removes the conditional flag-continuity premise from the earlier [gluing-defect calculation](period-constant-gluing-defect.md) for this tree. Its componentwise polarized variations and its prelimit flat gluing remain valid constructions. What fails is simultaneous realization by actual horizontal period maps on the plumbing collars.

The conclusion concerns this specific tree and its stated component restrictions. It does not classify all possible constant-side stable trees or exclude every representation sharing the same peripheral conjugacy classes. The general result available for further use is (2): an anchored rank-one node whose root top line becomes flat can only disappear in a limiting direction in the root middle plane.
