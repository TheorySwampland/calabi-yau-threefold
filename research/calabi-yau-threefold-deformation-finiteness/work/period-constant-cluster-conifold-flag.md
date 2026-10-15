# Two traces localize a collapsing conifold

Date: 2026-10-16. Batch 36. Status: a direct arithmetic consequence of a common normalization in which the original MUM and an original conifold both tend to the identity. It places each such conifold vector in the original canonical Lagrangian plane without first assuming a Jordan type for an external boundary product.

## Statement

In the standard integral symplectic basis \((e_1,e_2,f_1,f_2)\), put

\[
T_n=
\begin{pmatrix}
1&0&0&-2n\\
0&1&-2n&0\\
0&0&1&0\\
0&1&-2n&1
\end{pmatrix},
\qquad n\in\mathbf Z_{>0},
\qquad
P=\ker(T_n-I)^2=\langle e_1,f_2\rangle.
\tag{1}
\]

Let \(v_j\in\mathbf Z^4\), \(C_j=\tau_{v_j}=I+v_jv_j^tJ\), and allow \(n=n_j\) to vary. Suppose there are common real symplectic normalizations \(h_j\) such that

\[
h_jT_{n_j}h_j^{-1}\longrightarrow I,
\qquad
h_jC_jh_j^{-1}\longrightarrow I.
\tag{2}
\]

Then

\[
\boxed{v_j\in P\quad\text{for every sufficiently large }j.}
\tag{3}
\]

The vectors need not be primitive. No external node matrix or braid-attainability assumption is used.

## Two exact trace identities

Write \(v=(x,y,z,t)^t\) and \(A=T_n-I\). The transvection formula and \(\operatorname{tr}T_n^r=4\) give

\[
\operatorname{tr}(T_n^r\tau_v)-4
=v^tJT_n^rv.
\tag{4}
\]

Directly from (1),

\[
\operatorname{tr}(T_n\tau_v)-4
=y^2-2nyz+4nzt.
\tag{5}
\]

Also,

\[
A^2v=(-2ny+4n^2z,\ 0,\ 0,\ -2nz)^t,
\]

so

\[
v^tJA^2v=-4n^2z^2.
\]

Taking the second finite difference of (4) therefore gives the exact identity

\[
\boxed{
\operatorname{tr}(T_n^2\tau_v)
-2\operatorname{tr}(T_n\tau_v)+4
=-4n^2z^2.
}
\tag{6}
\]

Under (2), the two traces on the left tend to four. They are integers in the original common lattice and are consequently exactly four for all sufficiently large \(j\). Equation (6), with \(n_j>0\), forces \(z_j=0\). Equation (5) then gives \(y_j^2=0\). Thus \(v_j=x_je_1+t_jf_2\), proving (3).

## Application to a constant finite cluster

The [MUM finite-cluster theorem](period-mum-finite-cluster-constant.md) makes every pure component in the original MUM cluster constant. Its limiting monodromy lies in a compact stabilizer. An original unipotent peripheral matrix must therefore tend to the identity in its component normalization.

The [finite-neck comparison](period-finite-neck-image.md#bounded-relative-normalization) transports these convergences to a common cluster normalization. Hence (2) holds for every original conifold on that cluster, using coherent paths through its component cores and finite collars. A simultaneous integral transport first restores the displayed original form of \(T_n\), without changing the two trace identities.

It follows that every such original conifold vector lies in the same exact plane \(P\) for sufficiently large indices. In particular, any two of them have zero symplectic pairing and their transvections commute.

For the actual \(K=2,\ k=7,\ r=2,\ q=0\) row of the [single-branch reduction](period-single-carrier-global-reduction.md#count-the-remaining-positions), this yields

\[
v,w\in\langle e_1,f_2\rangle
\tag{7}
\]

before classifying the external product \(T_n\tau_v\tau_w\). It strengthens the shorter common-frame observation \(\operatorname{tr}(\tau_v\tau_w)\to4\), which only gives \(\omega(v,w)=0\). The subsequent signed boundary classification and its Hodge application are separate arguments.
