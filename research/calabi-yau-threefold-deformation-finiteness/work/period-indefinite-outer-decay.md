# Exponential outer decay on an indefinite rank-two collar

Date: 2026-10-16. This strengthens the [indefinite collar estimate](period-indefinite-collar.md): the outer Higgs arrow itself is exponentially small at large conformal depth. The argument uses the inertia of the exact logarithm, in addition to its approximate horizontality. It does not assume zero outer energy on either endpoint component. It supplies no corresponding estimate for a regular MUM logarithm or a semidefinite square-zero logarithm.

## Statement

Let a polarized horizontal CY-type period map on the period-one strip

\[
S_L=\{z=x+iy:0<y<L\}
\]

have monodromy \(I+N\), with

\[
N^2=0,\qquad \operatorname{rank}N=2,
\qquad -JN\text{ of nonzero inertia }(1,1).
\]

Let \(\alpha\) be its outer Higgs arrow, measured in the Hodge metric and against the coordinate \(dz\). Put \(R=\min(y,L-y)\). Uniformly over all such maps, monodromies, and strip lengths,

\[
\boxed{\|\alpha(z)\|\le Ce^{-cR}}
\tag{1}
\]

for sufficiently large \(R\), with constants depending only on the fixed period domain. The dual outer arrow has the same estimate.

The [positive rank-two finite-annulus model](period-positive-rank-two-collar.md) shows why the indefinite inertia is essential: for that different inertia, outer decay can be only polynomial.

## A stronger algebraic estimate

Use a real Hodge-orthonormal symplectic basis with

\[
J=\operatorname{diag}(J_2,J_2),\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\]

\[
\Omega=(1,i,0,0)^t,\qquad
\eta=(0,0,1,-i)^t,\qquad
F^2=\langle\Omega,\eta\rangle.
\]

Write

\[
K=-JN=\begin{pmatrix}A&B^t\\B&C\end{pmatrix},
\qquad \|K\|\le1,
\qquad KJK=0.
\]

Suppose \(K\) has rank two and inertia \((1,1)\), and

\[
\operatorname{dist}(N\Omega,F^2)\le\varepsilon.
\]

Then

\[
\boxed{\|N\Omega\|\le C\sqrt\varepsilon.}
\tag{2}
\]

Here and below \(\varepsilon\) is sufficiently small. To prove this, the linear horizontality calculation gives

\[
A=aI_2+E,\qquad
B=B_0+F,\qquad
B_0=\begin{pmatrix}p&q\\q&-p\end{pmatrix},
\qquad \|E\|+\|F\|\le C_0\varepsilon.
\tag{3}
\]

Set \(b=(p^2+q^2)^{1/2}\). The two indicated blocks of the exact identity \(KJK=0\) give

\[
|a^2-b^2|\le C_1\varepsilon,
\qquad
\|B_0J_2(C-aI_2)\|\le C_1\varepsilon.
\tag{4}
\]

These are the block identities already used in the [square-zero calculation](period-indefinite-collar.md#algebraic-estimate-at-one-hodge-flag). The new step uses the number of positive and negative eigenvalues.

If \(|a|\le A\sqrt\varepsilon\), for any fixed sufficiently large \(A\), (4) immediately gives \(b\le C\sqrt\varepsilon\). Otherwise choose \(A\) large enough that \(b\ge|a|/2\). Since both singular values of \(B_0\) equal \(b\), equations (4) imply

\[
|b-|a||+\|C-aI_2\|\le C\varepsilon/|a|.
\]

Consequently \(K\) is within \(C_2\varepsilon/|a|\) of

\[
K_a=
\begin{pmatrix}
aI_2&(|a|/b)B_0\\
(|a|/b)B_0&aI_2
\end{pmatrix}.
\tag{5}
\]

The eigenvalues of \(K_a\) are \(2a,2a,0,0\). If \(a>0\), its second-largest eigenvalue is \(2a\), while the second-largest eigenvalue of the rank-two indefinite matrix \(K\) is zero. If \(a<0\), apply the same argument to \(-K_a,-K\). The eigenvalue perturbation inequality therefore gives

\[
2|a|\le\|K-K_a\|\le C_2\varepsilon/|a|.
\tag{6}
\]

Thus \(a^2\le C\varepsilon\) in this case as well. Equations (3) and (4) now yield

\[
\|A\|+\|B\|\le C\sqrt\varepsilon.
\tag{7}
\]

Only the blocks \(A,B\) act on \(\Omega\), so (7) proves (2). In particular, a large allowed component of \(N\Omega\) inside \(F^2\) cannot survive when the forbidden component is tiny: it would require two eigenvalues of the same sign in \(K\).

## Application to the actual period map

At a point of depth \(R\), normalize its Hodge flag to the reference flag above. The [small-displacement and periodic-untwisting argument](period-indefinite-collar.md#small-monodromy-and-periodic-untwisting) gives

\[
\|N\|\le C/R.
\]

On a fundamental rectangle of height proportional to \(R\), the untwisted top line has a uniquely normalized bounded periodic lift \(b(u)\), with

\[
b(0)=\Omega,
\qquad
\|b'(0)\|\le Ce^{-cR}.
\tag{8}
\]

The actual top lift is \(e^{uN}b(u)\). Horizontality says

\[
N\Omega+b'(0)\in F^2,
\]

so its forbidden component has size at most the right side of (8). Estimate (2) then gives

\[
\|N\Omega\|\le Ce^{-c'R}.
\]

The entire top derivative \(N\Omega+b'(0)\) is exponentially small. Its projection to \(F^2/F^3\), with the fixed normalization of \(\Omega\), is precisely the outer Higgs coefficient. This proves (1).

## Scope for a stable tree

For the residual attachment node \(P=DR^{-1}\), (1) applies directly to the exact rank-four logarithm \(P-I\). It does not rely on the rank or Hodge type of a semisimplified component boundary. It can therefore control top-line variation on this attachment collar in addition to the existing exterior-power estimate.

The theorem still does not identify independently normalized top flags on an entire tree. Transporting estimates to an endpoint involves Hodge-norm comparison, and comparing vanishing directions can require a lower bound before dividing by their norms. In a hierarchy where another collar is exponentially longer, those losses cannot be omitted. The [integral scale restriction](period-indefinite-collar.md#scale-restriction-and-the-constant-side) remains valid; no exclusion of every regular-MUM residual tree follows from (1) alone.

This proof is a new inertia argument using the established block identities. No previous symbolic certificate was rerun.
