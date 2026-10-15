# An indefinite rank-two collar requires a larger degeneration scale

Date: 2026-10-14. This gives a uniform analytic estimate for actual horizontal CY-type period maps on finite annuli with square-zero rank-two monodromy of indefinite primitive sign. Its second singular value is exponentially small in conformal depth. Integral pairings then show that such a neck cannot be the longest neck inside a subtree whose original conifold vectors span the full rank-four space. In particular, the two-component constant-side pattern with node \(D R^{-1}\), and no further degeneration inside its four-conifold branch, cannot occur.

## Annulus statement

Continuation, 2026-10-16: [the outer-arrow estimate](period-indefinite-outer-decay.md) gives exponential decay of the outer Higgs arrow itself. The corresponding semidefinite estimate requires information beyond a finite annulus; [two original infinite conifold cusps](period-two-cusp-disk-anchor.md) supply it for their terminal branch. A regular MUM collar instead has an [actual three-cusp polynomial model](period-mum-eisenstein-leaf.md).

Let

\[
S_L=\{z=x+iy:0<y<L\},\qquad A_L=S_L/\mathbf Z,
\]

and let \(\Phi:S_L\to D\) be a polarized horizontal holomorphic map of weight three and Hodge numbers \((1,1,1,1)\), with

\[
\Phi(z+1)=(I+N)\Phi(z),\qquad
N^2=0,\qquad \operatorname{rank}N=2.
\tag{1}
\]

Use \(Q(u,v)=u^tJv\), polarization \(S=-J\), and suppose the real symmetric form \(SN=-JN\) has nonzero inertia \((1,1)\). Denote the two nonzero singular values of \(N\), in the Hodge metric at \(\Phi(z)\), by \(\sigma_1\ge\sigma_2>0\).

There are constants depending only on this fixed period domain such that, for \(R=\min(y,L-y)\) sufficiently large,

\[
\boxed{\sigma_2(N)\le Ce^{-cR},\qquad
\|\Lambda^2N\|\le Ce^{-cR}.}
\tag{2}
\]

No integral structure or lower bound on either singular value is assumed in (2). The statement permits one direction of the indefinite operator to become extremely small; it does not alone forbid an annulus carrying (1).

## Small monodromy and periodic untwisting

Normalize the flag at \(z_0\) to a reference flag whose Hodge metric is Euclidean. The horizontal Schwarz estimate gives

\[
d_D(\Phi(z_0),(I+N)\Phi(z_0))\le C/R.
\tag{3}
\]

The whole matrix \(N\) is consequently \(O(1/R)\). Here is the square-zero version of the shear calculation in the [rank-one collar theorem](period-rank-one-collar.md#small-displacement-controls-the-whole-logarithm). The image of \(N\) is Lagrangian because

\[
Q(Nu,Nv)=-Q(u,N^2v)=0.
\]

A compact symplectic change of orthonormal basis puts \(N\) in the form of a shear with a real symmetric two-by-two matrix. Diagonalizing that matrix gives two elementary shears of sizes \(n_1,n_2\). The singular values of \(I+N\) are

\[
e^{\pm\operatorname{arsinh}(|n_1|/2)},\qquad
e^{\pm\operatorname{arsinh}(|n_2|/2)}.
\]

Projection to \(\operatorname{Sp}_4(\mathbf R)/\mathrm U(2)\), together with (3), proves

\[
\|N\|\le C/R.
\tag{4}
\]

Put \(u=z-z_0\). On the fundamental rectangle \(0\le\operatorname{Re}u\le1\), \(|\operatorname{Im}u|\le aR\), the Schwarz estimate puts \(\Phi(z_0+u)\) in a fixed small neighborhood of the reference flag, once \(a>0\) is chosen sufficiently small and \(R\) sufficiently large. Equation (4) keeps \(e^{-uN}\) uniformly close to the identity on the same rectangle. Hence

\[
\Psi(u)=e^{-uN}\Phi(z_0+u)
\]

has its top line in one fixed affine chart. It is exactly one-periodic. Its uniquely normalized affine top vector \(b(u)\) is therefore bounded and periodic on the full horizontal strip of height \(2aR\). The Fourier estimate from the [uniform affine-chart argument](period-rank-one-collar.md#uniform-affine-chart-after-untwisting) gives

\[
\|b'(0)\|\le Ce^{-cR}.
\tag{5}
\]

The actual top vector is \(\Omega(u)=e^{uN}b(u)\). Writing \(b(0)=\Omega_*\), horizontality gives

\[
N\Omega_*+b'(0)\in F_*^2.
\]

Thus the distance of \(N\Omega_*\) from \(F_*^2\) is exponentially small. The next elementary estimate converts this approximate horizontality into (2).

## Algebraic estimate at one Hodge flag

Choose a real Hodge-orthonormal symplectic basis in which

\[
J=\begin{pmatrix}J_2&0\\0&J_2\end{pmatrix},
\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\]

\[
\Omega_*=(1,i,0,0)^t,\qquad
\eta_*=(0,0,1,-i)^t,\qquad
F_*^2=\langle\Omega_*,\eta_*\rangle.
\tag{6}
\]

The signs in (6) give the required opposite polarization signs on the outer and middle Hodge planes. A harmless fixed normalization of \(\Omega_*\) does not affect any estimate.

Set \(K=-JN\), which is real symmetric, and write

\[
K=\begin{pmatrix}A&B^t\\B&C\end{pmatrix}.
\]

The exact infinitesimal condition \(N\Omega_*\in F_*^2\) is equivalent to

\[
A=aI_2,\qquad
B=B_0=\begin{pmatrix}p&q\\q&-p\end{pmatrix}.
\tag{7}
\]

Indeed the forbidden outer component of \(J_2A(1,i)^t\) is its coefficient along \((1,-i)^t\), which vanishes exactly when \(A\) is scalar. The forbidden middle component of \(J_2B(1,i)^t\) vanishes exactly when \(B\) is symmetric and trace-free.

Put \(b=\sqrt{p^2+q^2}\), so \(B_0^2=b^2I_2\). The identity \(N^2=0\) is equivalent to \(KJK=0\). Under (7), its upper-left and upper-right blocks are

\[
(a^2-b^2)J_2,\qquad
B_0J_2(C-aI_2).
\tag{8}
\]

If \(a=0\), then \(b=0\) and the lower-right block forces \(\det C=0\), so \(K\) has rank at most one. If \(a\ne0\), then \(b=|a|\), \(B_0\) is invertible, and \(C=aI_2\). In that case the eigenvalues of \(K\) are \(2a,2a,0,0\): its rank-two primitive form is semidefinite, not indefinite. This proves the exact algebraic obstruction.

For the quantitative version, assume \(\|K\|\le1\), \(KJK=0\), and

\[
\operatorname{dist}(N\Omega_*,F_*^2)\le\varepsilon.
\]

The linear calculation giving (7) supplies

\[
A=aI_2+E,\qquad B=B_0+F,
\qquad \|E\|+\|F\|\le C\varepsilon.
\tag{9}
\]

The exact upper-left and upper-right equations now imply

\[
|a^2-b^2|\le C\varepsilon,\qquad
\|B_0J_2(C-aI_2)\|\le C\varepsilon.
\tag{10}
\]

All constants are uniform on \(\|K\|\le1\).

If \(|a|\ge\varepsilon^{1/3}\), then, for sufficiently small \(\varepsilon\), \(b\ge|a|/2\). Equations (10) give

\[
|b-|a||+\|C-aI_2\|\le C\varepsilon/|a|.
\]

Therefore \(K\) is within \(C\varepsilon^{2/3}\) of the semidefinite matrix

\[
\begin{pmatrix}
aI_2&(|a|/b)B_0\\
(|a|/b)B_0&aI_2
\end{pmatrix}.
\]

A symmetric rank-two matrix with one positive and one negative eigenvalue has its smaller nonzero singular value bounded by its distance to any semidefinite matrix. Hence \(\sigma_2(K)\le C\varepsilon^{2/3}\).

If \(|a|<\varepsilon^{1/3}\), (10) gives \(\|A\|+\|B\|\le C\varepsilon^{1/3}\). The lower-right equation in \(KJK=0\) is

\[
(\det C+\det B)J_2=0.
\]

Thus \(|\det C|\le C\varepsilon^{2/3}\). Removing the eigenvalue of \(C\) with smaller absolute value changes it by at most \(C\varepsilon^{1/3}\) and leaves rank at most one. Consequently \(K\) is within \(C\varepsilon^{1/3}\) of a rank-one matrix, giving the same bound for \(\sigma_2(K)\).

Since multiplication by the orthogonal matrix \(J\) preserves singular values, these two cases prove

\[
\boxed{\sigma_2(N)\le C\varepsilon^{1/3}.}
\tag{11}
\]

Equations (4), (5), and (11) prove (2), after changing the positive exponential constant. The proof uses exact square-zero monodromy and the indefinite primitive sign. It does not assert (2) for a permitted rank-two semidefinite nilpotent.

## An integral minor supplies a lower bound

Consider a degenerating subtree of bounded topological type whose original conifold monodromies have transported integral vectors \(u_1,\ldots,u_s\) spanning the full real rank-four space. It suffices that they span a finite-index sublattice; unimodularity of their span is unnecessary.

Let \(L_{\max}\ge2\) be the maximum conformal modulus of the internal plumbing collars in this subtree. Suppose the limiting component cores remain in fixed compact charts, as they do after extracting a stable limit. In a Hodge-normalized frame at a component core or collar center, there are constants such that

\[
\|u_i\|\le C L_{\max}^{k}.
\tag{12}
\]

To justify this independently of lifted twists, choose geometric arcs within the subtree that cross each relevant annulus with bounded angular increment. The complete annulus density integrates to \(O(\log L_{\max})\) along such a crossing. A peripheral loop reached along these arcs therefore has hyperbolic length \(O(1+\log L_{\max})\). Schwarz bounds its period-domain displacement; the rank-one shear formula bounds the norm of its transvection vector by a power of \(L_{\max}\). The resulting generators are a geometric marking of the same integral representation. If the boundary monodromy is the inverse product of the conifolds, their span is the intrinsic vanishing lattice \(\sum_{\gamma}(\gamma-I)L\), so changing this marking preserves its full rank.

Let \(M\) be any integral operator of rank \(r\), written in this normalized frame. The matrix

\[
\bigl(Q(u_i,Mu_j)\bigr)_{i,j}
\]

has integer entries and rank \(r\), since the vectors span \(V\). Some \(r\)-by-\(r\) minor is a nonzero integer. The exterior-power pairing estimate gives

\[
1\le
\|\Lambda^rM\|
\,\|u_{i_1}\wedge\cdots\wedge u_{i_r}\|
\,\|u_{j_1}\wedge\cdots\wedge u_{j_r}\|.
\]

Using (12),

\[
\boxed{\|\Lambda^rM\|\ge C^{-1}L_{\max}^{-2rk}.}
\tag{13}
\]

This is a bound on the actual conjugated integral operator; it does not presume a compact family of transported lattices.

## Scale restriction and the constant side

Apply (13) with \(r=2\) and \(M=T_e-I\) at the center of an internal edge whose exact node has the indefinite type (1). If its conformal modulus is \(L_e\), equation (2) gives

\[
C^{-1}L_{\max}^{-4k}
\le\|\Lambda^2(T_e-I)\|
\le C e^{-cL_e}.
\]

Therefore

\[
\boxed{L_e\le C_1\log L_{\max}+C_2.}
\tag{14}
\]

In particular, an indefinite rank-two edge cannot be a longest degenerating edge. This statement is local to the specified subtree: its proof uses only paths among its component cores and original conifolds. A longer collar outside that subtree does not enter \(L_{\max}\).

For the fixed constant group \(H=\langle W,D,S,U,V\rangle\), the five original conifold vectors span the index-three lattice in the [constant-group calculation](period-crossing-congruence.md#group-invariant). Thus (14) applies using only internal collars of the constant six-puncture side, independently of the exterior \(Q\)-collar.

Consider in particular the two-component split

\[
(Q,W,P),\qquad (D,S,U,V,P^{-1}),
\qquad P=DR^{-1}=I+N_d-N_r.
\tag{15}
\]

The isotropic vectors \(d,r\) are independent, so \(P-I\) has rank two, square zero, and indefinite primitive form. If neither component subdivides further, its only internal collar has \(L_e=L_{\max}\to\infty\), contradicting (14). Thus (15) cannot be the actual stable constant-side limit of polarized CY-type period maps.

The [zero-outer root theorem](period-root-zero-exclusion.md) and [four-branch classification](period-zero-outer-branch-rank.md#four-conifold-node) show that the indefinite form in (15) is forced for every remaining four-conifold zero-outer root, after arbitrary internal changes of marking. Thus its attachment edge always satisfies (14); this is not limited to the displayed original tuple.

If the four-conifold branch subdivides, its rank-two attachment collar must therefore be at most logarithmic in the longest internal collar. The [internal-edge classification](period-zero-outer-branch-rank.md#every-internal-edge-of-the-four-conifold-branch) leaves terminal pair and triple leaves. In particular a null radical permits an independent triple with an exact regular MUM node; its semisimplification may retain only a rank-one node. Estimate (2) concerns the exact square-zero indefinite operator and cannot be applied to that regular MUM edge. Neither this hierarchy nor the full ten-puncture parameter is excluded here.
