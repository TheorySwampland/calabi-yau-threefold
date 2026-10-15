# An orthogonal two-conifold cluster retains MUM content

Date: 2026-10-16. Batch 36. Status: a complete exact-algebra statement under an explicit orthogonality hypothesis. This extends the [positive-MUM calculation](period-tc2-positive-mum.md) by excluding every other pure polarized CY-threefold type for an orthogonal pair. Without orthogonality, positive rank-one counterexamples exist for arbitrarily large \(n\).

## Orthogonal two-conifold theorem

Use \(Q(x,y)=x^tJy\), \(S=-Q\), \(\tau_v=I+vv^tJ\), and

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},\qquad
T_n=\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix},\qquad n>0.
\tag{1}
\]

Let \(v,w\in\mathbf Z^4\) be primitive, assume \(Q(v,w)=0\), and suppose

\[
B=T_n\tau_v\tau_w
\tag{2}
\]

is unipotent and admits a polarized weight-three nilpotent orbit with Hodge numbers \((1,1,1,1)\). Then

\[
\boxed{v,w\in\{e_1,-e_1\},\qquad
B=T_n\tau_{e_1}^2,\qquad
(B-I)^3=4n^2e_1e_1^tJ.}
\tag{3}
\]

In particular, its cubic integral content is \(4n^2\). The conclusion concerns the original-marking product orientation in (2).

The [pure-type criterion](period-node-sign.md#nilpotent-criterion), in precisely this convention, allows only the identity; rank one with \(S\log B\ge0\); rank-two square-zero with \(S\log B\le0\); and regular MUM with \(S(\log B)^3\ge0\). The two nonzero semidefinite forms in the first two nilpotent cases have ranks one and two respectively. The regular positive case is already classified in the cited positive-MUM calculation. The new argument below excludes the nonregular cases. It holds over the reals until the last appeal to that integral classification.

## A nonregular endpoint forces both vectors into the canonical hyperplane

For every real vector \(a\), the original cubic and the rank-one determinant update give

\[
(T_n-I)^3=4n^2e_1e_1^tJ,
\qquad
\det(T_n\tau_a-I)=4n^2Q(e_1,a)^2.
\tag{4}
\]

Indeed, for \(R=T_n-I\), one has \(\operatorname{adj}R=-R^3\), and \(T_ne_1=e_1\).

Suppose \(B\) is unipotent and nonregular. The symplectic Jordan partitions imply \(\operatorname{rank}(B-I)\le2\), so both its determinant and its adjugate vanish. A rank-one update therefore gives

\[
\det(B\tau_w^{-1}-I)=0.
\]

As \(B\tau_w^{-1}=T_n\tau_v\), equation (4) implies \(Q(e_1,v)=0\). The Hurwitz identity

\[
\tau_v\tau_w=\tau_w\tau_{\tau_w^{-1}v}
\tag{5}
\]

allows the same argument with \(w\) first. Thus

\[
v=(x,y,0,t)^t,\qquad w=(p,q,0,s)^t.
\tag{6}
\]

This reduction does not require the orthogonality hypothesis. In particular, all three factors now fix \(e_1\).

## The orthogonal pair lies in the canonical plane

On \(W=e_1^\perp/\mathbf R e_1\), in the basis \((\bar e_2,\bar f_2)\), put

\[
Q_2=\bar B=\begin{pmatrix}1&0\\1&1\end{pmatrix}
\tau_{(y,t)}\tau_{(q,s)},\qquad m=ys-tq=Q(v,w).
\]

Direct multiplication gives

\[
f:=\operatorname{tr}Q_2-2
=y^2+q^2-m^2+myq,
\qquad (Q_2)_{12}=m^2+f.
\tag{7}
\]

Unipotence gives \(f=0\). Orthogonality gives \(m=0\), hence \(y^2+q^2=0\). Consequently

\[
\boxed{v=xe_1+tf_2,\qquad w=pe_1+sf_2.}
\tag{8}
\]

Set \(A=x^2+p^2\), \(H=xt+ps\), and \(C=t^2+s^2\). The full matrix is

\[
B=\begin{pmatrix}
1&2nC-H&A-2nH&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1-C&H-2n&1
\end{pmatrix},
\qquad
(B-I)^3=4n^2(1-C)e_1e_1^tJ.
\tag{9}
\]

Nonregularity forces \(C=1\). For this value, write \(R=B-I\). Then

\[
R^2=0,\qquad
SR=-JR=
\begin{pmatrix}
0&0&0&0\\
0&0&2n-H&0\\
0&2n-H&A-2nH&-2n\\
0&0&-2n&0
\end{pmatrix}.
\tag{10}
\]

The principal minor on the coordinates \((f_1,f_2)\) is

\[
\det\begin{pmatrix}A-2nH&-2n\\-2n&0\end{pmatrix}
=-4n^2<0.
\tag{11}
\]

Thus \(R\) has rank at least two, and \(R^2=0\) forces rank at most two. Its primitive form has one positive and one negative direction. This excludes the identity, the positive rank-one case, and the negative semidefinite rank-two case simultaneously.

Only positive regular MUM remains. The [previous exact classification](period-tc2-positive-mum.md#classification) gives (8) with \(t^2+s^2<1\). Integrality forces \(t=s=0\), and primitivity gives \(x,p\in\{1,-1\}\). Equation (9) then proves (3).

## A stronger exclusion for the negative rank-two type

The negative semidefinite rank-two case is impossible even without \(Q(v,w)=0\). Indeed, the nonregular determinant argument still gives (6). If \(R=B-I\) is square zero and \(SR\le0\), its induced form on \(W\) is also negative semidefinite. Its lower-right entry in the basis above is \((Q_2)_{12}\), so \((Q_2)_{12}\le0\).

Equation (7), with \(f=0\), gives \((Q_2)_{12}=m^2\ge0\). Hence \(m=0\), and then \(y=q=0\). Equations (9)–(11) give the same contradiction. Thus for arbitrary real \(v,w\), an unipotent product (2) of a pure allowed type can only be positive rank one or positive regular MUM. The identity is also impossible directly because

\[
\operatorname{rank}(T_n^{-1}-I)=3,
\qquad\operatorname{rank}(\tau_v\tau_w-I)\le2.
\]

## Why orthogonality cannot be omitted

For every positive integer \(n\), take

\[
v=(n,1,0,0)^t,\qquad
w=(-n,1,0,-1)^t,\qquad
u=(-n,1,0,0)^t.
\]

All three vectors are primitive and integral, and direct multiplication gives

\[
\boxed{Q(v,w)=-1,\qquad T_n\tau_v\tau_w=\tau_u.}
\tag{12}
\]

The output is a positive primitive rank-one transvection, with integral content one. Thus quasi-unipotence, pure-type admissibility, and primitive input factors alone cannot force growing boundary content or exclude the positive rank-one type.

Moreover, the symplectic real change of frame \(D_n=\operatorname{diag}(1/n,1,n,1)\) sends \(T_n\), \(v\), and \(w\) to their fixed \(n=1\) representatives. A common bounded frame alone therefore does not imply the needed orthogonality.

By contrast, actual simultaneous disappearance of the two conifold matrices in one common frame gives

\[
\operatorname{tr}(\tau_v\tau_w)=4-Q(v,w)^2\longrightarrow4.
\tag{13}
\]

Since \(Q(v,w)\in\mathbf Z\), it is eventually zero. If \(T_n\) also disappears in that frame, the product tends to the identity, and integral characteristic coefficients force \(\chi_B(X)=(X-1)^4\) eventually. These are sufficient inputs for the theorem; deriving their occurrence in an actual finite cluster is a separate geometric step.

## Certificate and scope

The new [symbolic certificate](period-tc2-constant-cluster.py) verifies (4)–(12), the trace identity (13), square-zero rank two in (10), and the unrestricted positive rank-one example. It passed with:

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-tc2-constant-cluster.py

No earlier certificate was rerun and no Batch 35 file was changed. The result proves the conditional algebra needed for a constant original-MUM cluster with two disappearing conifolds. It does not classify arbitrary mixed semisimple phases or exclude the unrestricted positive rank-one examples, and it does not alone assert global geometric realizability or a global bound on \(n\).
