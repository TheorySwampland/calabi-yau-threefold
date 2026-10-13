# Two braid-independent restrictions on conifold clusters

Date: 2026-10-14. These elementary restrictions concern arbitrary transported conifold factors of the [specified fourteen-puncture representation](period-conifold-factorization.md). They are subsidiary to the broader component argument: no classification of all braid images is claimed.

## Statement

Fix \(n\ge3\). Suppose a simple curve separates a proper conifold-only cluster from the unique MUM puncture, and its monodromy is quasi-unipotent.

* If the conifold cluster contains at most four punctures, its side group fixes a nonzero vector.
* If the conifold cluster contains twelve punctures, its complementary side group, containing the MUM puncture and the remaining conifold, fixes a nonzero vector. The node monodromy is then infinite-order unipotent.

These conclusions allow arbitrary Hurwitz transport of the vanishing vectors. They do not say that both side groups have invariant vectors, and by themselves leave cluster sizes five through eleven untreated.

## The invariant lattice

In the basis \((e_1,e_2,f_1,f_2)\), write

\[
a=e_1+ne_2,\quad b=e_1-ne_2,\quad c=f_1,\quad d=f_2,
\qquad N_v=vv^tJ,\quad\tau_v=I+N_v.
\]

The lattice

\[
\Lambda_n=\mathbf Za+\mathbf Zb+\mathbf Zc+\mathbf Zd
\subset\mathbf Z^4
\]

has index \(2n\). Every generator \(\tau_a,\tau_b,\tau_c,\tau_d\), its inverse, and therefore every element of the representation image preserves \(\Lambda_n\). Indeed, \(\tau_v x=x+\omega(v,x)v\), with \(\omega(v,x)\in\mathbf Z\) for integral \(v,x\).

Every transported conifold vector lies in \(\Lambda_n\). This includes general conjugation by the representation image, not merely swaps of adjacent original factors. For example, the Hurwitz move preserving the product is

\[
(\tau_v,\tau_w)\longmapsto
(\tau_w,\tau_w^{-1}\tau_v\tau_w)
=(\tau_w,\tau_{v+\omega(v,w)w}).
\]

The common fixed subspace of a collection of transvections is the symplectic orthogonal complement of the span of its vanishing vectors. Hence at most three factors automatically have a common fixed vector.

## Four factors

Let \(Q=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4}\) and \(V=(v_1\ v_2\ v_3\ v_4)\). Telescoping the product gives

\[
Q-I=WV^tJ,
\quad
W=(v_1,\tau_{v_1}v_2,
\tau_{v_1}\tau_{v_2}v_3,
\tau_{v_1}\tau_{v_2}\tau_{v_3}v_4).
\]

Each column of \(W\) equals the corresponding column of \(V\) plus a linear combination of preceding columns. Consequently

\[
\det(Q-I)=(\det V)^2.
\tag{1}
\]

If the four vectors span \(\mathbf Q^4\), their determinant is a nonzero multiple of \([\mathbf Z^4:\Lambda_n]=2n\). Thus \(\det(Q-I)\ge4n^2\). On the other hand, if all four eigenvalues of \(Q\) have absolute value one, then

\[
|\det(Q-I)|=\prod_{j=1}^4|\lambda_j-1|\le16.
\]

For \(n\ge3\) this is a contradiction. In fact this argument needs only unit-modulus spectrum, a condition weaker than quasi-unipotence. Therefore the vectors are dependent and the side group has a fixed vector.

## One conifold on the complementary side

Choose paths so that the original MUM monodromy is

\[
T=P^{-1},\qquad
P=\begin{pmatrix}
1&-2n&0&2n\\
0&1&2n&0\\
0&0&1&0\\
0&-1&0&1
\end{pmatrix}.
\]

After an overall integral symplectic conjugation, the other puncture on this side has monodromy \(\tau_v\) for a primitive integral vector \(v=(x,y,z,w)^t\). A node monodromy, up to inversion and conjugation, is

\[
M=P\tau_v^{-1}.
\]

The precise order of the two peripheral factors does not affect its spectrum. The rank-one determinant expansion gives

\[
\begin{aligned}
\det(\lambda I-M)
={}&\lambda^4+(q-4)\lambda^3
+(4n^2z^2-2q+6)\lambda^2\\
&+(q-4)\lambda+1,\\
q={}&-4nwz+2nyz-y^2.
\end{aligned}
\tag{2}
\]

With \(u=\lambda+\lambda^{-1}-2\), this becomes

\[
\lambda^{-2}\det(\lambda I-M)
=u^2+qu+4n^2z^2.
\tag{3}
\]

Quasi-unipotence places all eigenvalues on the unit circle. The two reciprocal eigenvalue pairs therefore give two real roots \(u_1,u_2\in[-4,0]\). In particular,

\[
4n^2z^2=u_1u_2\le16,\qquad
q=-u_1-u_2\ge0.
\]

For \(n\ge3\) and integral \(v\), the first inequality forces \(z=0\). Equation (2) then gives \(q=-y^2\), so the second forces \(y=0\). Conversely, \(y=z=0\) makes the characteristic polynomial \((\lambda-1)^4\), so \(M\) is unipotent by Cayley–Hamilton. We have proved the exact criterion

\[
\boxed{n\ge3:\quad
P\tau_v^{-1}\text{ is quasi-unipotent}
\Longleftrightarrow y=z=0.}
\tag{4}
\]

The fixed space of \(T\) is \(\mathbf Re_1\), and \(\tau_v\) fixes \(e_1\) exactly when \(z=0\). Thus the complementary two-puncture group has a common fixed vector whenever (4) holds.

## Node type in the surviving case

For \(v=(x,0,0,w)^t\), set \(K=M-I\). Direct multiplication gives

\[
K^4=0,\qquad K^3=4n^2(w^2-1)E_{13}.
\tag{5}
\]

The entry \(M_{23}=2n\) shows that \(M\ne I\), so this unipotent is never finite order. If \(w^2\ne1\), it is regular, and for \(S=-J\),

\[
S(\log M)^3=4n^2(w^2-1)E_{33}.
\]

Its primitive cubic form is positive when \(|w|>1\), and negative at the remaining integer possibility \(w=0\). If \(w=\pm1\), then \(K^2=0\), \(\operatorname{rank}K=2\), and the restriction of \(SK\) to the coordinate plane \(\langle f_1,f_2\rangle\) is

\[
\begin{pmatrix}-2nwx-x^2&2n\\2n&0\end{pmatrix},
\qquad \det=-4n^2.
\]

This is the indefinite rank-two type excluded in both orientations by [the primitive-sign criterion](period-node-sign.md). The other cases illustrate why a fixed-vector conclusion should not be replaced by a claim that every node matrix is locally nonpolarizable.

All formulas above follow from the displayed matrices and determinant identities; no classification of mapping-class orbits or external finiteness theorem is used.
