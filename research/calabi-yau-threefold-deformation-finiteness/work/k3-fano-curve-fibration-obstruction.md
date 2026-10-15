# A curve-fibration obstruction to irrational gluing

Date: 2026-10-16. Status: a complete exclusion of the remaining irrational gluing limit whenever the first block carries a nonzero rational nef divisor whose square vanishes. In particular, the first intermediate Fano threefold cannot have an extremal contraction onto a curve in a hypothetical escaping sequence. Contractions onto a surface are not covered by this argument.

## Setup

Use the notation and the residual hypotheses of [the negative-normal reduction](k3-negative-normal-gluing-reduction.md). On the first block \(X\), the anticanonical K3 divisor is \(S\), its normal class is \(n=S|_S\), and

\[
k=n^2<0.
\tag{1}
\]

Restriction identifies the rational divisor space with a rank-three K3 subspace with pairing \(G\). Its rational plane \(U=n^\perp\) has no rational isotropic ray. An escaping limit has restriction \(f\in U\) and lift \(D_0\), with

\[
f^2=0,\qquad Jf>0,\qquad
D_0^2=\lambda D_0S,\qquad \lambda>0.
\tag{2}
\]

The cubic tensor has the form

\[
\mathcal T(zS+w)=kz^3+Q(w)\bigl(3z+L(w)\bigr),
\qquad Q(w)=G(w,w),\qquad
\lambda=\frac23L(f),
\tag{3}
\]

where \(L\) is rational and linear on \(U\). The [fixed-fiber transfer](k3-fixed-fiber-nef-limit.md) realizes \(D_0\) as an actual nef class on one marked smooth block. The argument below only needs the limiting intersection tensor and the Hodge signature of the additional nef class.

## A nef square-zero class

Suppose that \(N\ne0\) is a rational nef divisor on this block and that

\[
N^2=0\quad\text{in }N_1(X)_{\mathbb R}.
\tag{4}
\]

Write

\[
N=zS+w,\qquad w\in U,\qquad kz=nN.
\tag{5}
\]

Here and below, pairings with \(n,f\) denote K3 pairings of restrictions. Since \(N^2S=0\),

\[
Q(w)=-kz^2.
\tag{6}
\]

We have \(z\ne0\): otherwise the nonzero rational restriction of \(N\) would give a rational null vector in \(U\). Thus \(Q(w)>0\).

The derivative of the cubic at \(N\) is zero by (4). For every \(x\in U\), differentiating (3) gives

\[
2G(w,x)\bigl(3z+L(w)\bigr)+Q(w)L(x)=0.
\tag{7}
\]

Setting \(x=w\), and using \(Q(w)>0\), yields \(L(w)=-2z\). Substitution into (7), followed by (6), then yields

\[
L(x)=\frac{2G(w,x)}{kz}.
\tag{8}
\]

The restriction of \(N\) is a nonzero rational nef isotropic K3 class. It cannot lie on the irrational ray of \(f\), so the Lorentzian pairing gives

\[
u=fN>0.
\tag{9}
\]

As \(nf=0\), equations (3), (5), and (8) imply

\[
\lambda=\frac{4u}{3nN}.
\tag{10}
\]

In particular \(nN>0\), because \(\lambda>0\).

## Hodge contradiction

For a nef divisor \(N\) on a smooth projective threefold, the form \(Q_N(A,B)=NAB\) has at most one positive eigenvalue: approximate \(N\) by ample classes and apply the Hodge index theorem. On the span of \(D_0,S\), equations (2), (9), and (10) give its matrix as

\[
\begin{pmatrix}
D_0^2N&D_0SN\\
D_0SN&S^2N
\end{pmatrix}
=
\begin{pmatrix}
\lambda u&u\\
u&nN
\end{pmatrix}.
\tag{11}
\]

Both diagonal entries are positive, while its determinant is

\[
\lambda u(nN)-u^2
=\frac13u^2>0.
\tag{12}
\]

This is a positive-definite two-dimensional restriction, contradicting the Hodge signature. Therefore no rational nef divisor satisfying (4) can coexist with the irrational residual limit.

## Intermediate Fano consequence

The first intermediate blowup \(Z=\operatorname{Bl}_{C_1}V\) is Fano by the negative-normal reduction. If its other extremal contraction were a morphism

\[
\varphi:Z\longrightarrow B
\]

onto a curve, the pullback of any ample divisor on \(B\), and then its pullback to \(X=\operatorname{Bl}_{C_2}Z\), would give a nonzero integral nef divisor \(N\) with \(N^2=0\). The preceding contradiction excludes this case.

This also applies directly to a varying sequence. Write the contraction class as \(N=a\mathcal J-bE_1\). The fixed equation \(N^2\mathcal J=ha^2-d_1b^2=0\) leaves only finitely many projective numerical rays, so one can pass to a subsequence and normalize a single fixed rational \(N\). Its Hodge signature holds on every corresponding block and hence for the limiting tensor. No transfer of a particular contraction to a prescribed fiber is required.

Consequently the second contraction of an intermediate Fano block supporting a hypothetical escaping sequence must be birational or have a surface as target. The proof uses the actual nef contraction class and the exact cubic factorization; it does not assume that an irrational nef limit is semiample.
