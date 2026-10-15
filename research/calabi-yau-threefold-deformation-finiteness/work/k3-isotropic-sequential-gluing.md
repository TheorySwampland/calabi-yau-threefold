# Isotropic normal in sequential two-plus-one gluing

Date: 2026-10-16. Status: a mixed gluing-degree bound when both local weighted Gram matrices are fixed and the common normal has square zero. The argument applies to the residual coefficient chamber \(\alpha>\beta,\ a\le b_1\).

## Setup

Use the rank-three first restriction image in the sequential two-plus-one format. Identify it with the fixed real vector space

\[
U=\operatorname{span}(J,C_1,C_2)
\]

with its fixed K3 intersection form of signature \((1,2)\). Put

\[
n=J-C_1-C_2=C_3-H,\qquad n^2=0.
\tag{1}
\]

The vector \(n\) is nonzero because \(J,C_1,C_2\) are independent. Fix

\[
J^2=h,\qquad H^2=g,\qquad Hn=B.
\tag{2}
\]

Here \(B\ne0\), since an ample class is not orthogonal to a nonzero isotropic vector. Fixed opposite local data fix \(g\) and \(B=HC_3-g\).

Normalize an actual ample divisor on the first block by its coefficient of the original anticanonical pullback:

\[
D=J-pE_1-qE_2,\qquad
\ell=D|_S=J-pC_1-qC_2,
\qquad p\ge1,\quad0<q<p.
\tag{3}
\]

The first block's anticanonical K3 divisor is \(S=J-E_1-E_2\), so \(S|_S=n\). On the opposite block write

\[
\ell=\alpha H-\beta C_3
=\delta H-\beta n,\qquad
\delta=\alpha-\beta>0,\quad\beta>0.
\tag{4}
\]

The first local data bound \(p,q\), since

\[
0<J\ell=h-pJC_1-qJC_2.
\]

Hence the normalized restrictions lie in a fixed compact set. Every limit is nonzero: its coefficient of \(J\) in the independent basis \(J,C_1,C_2\) remains one.

## Orientation and scale

Suppose, for contradiction, that \(t=JH\to\infty\). Fixed \(H^2=g\) and \(Hn=B\) imply

\[
\frac Ht\longrightarrow\frac n{Jn}.
\tag{5}
\]

Indeed any subsequential limit has square zero, pairing one with \(J\), and pairing zero with \(n\). In a Lorentzian space a nonzero null vector orthogonal to \(n\) is proportional to \(n\). Boundedness of \(H/t\) follows by decomposing relative to the timelike vector \(J\).

Let \(\lambda_J\) denote the coefficient of \(J\) in the fixed first basis. Applying it to (4) gives

\[
1=\delta\lambda_J(H)-\beta.
\tag{6}
\]

Thus \(\lambda_J(H)>0\). If \(n\) were past oriented, then \(Jn<0\), and (5) would give

\[
\frac{\lambda_J(H)}t\longrightarrow\frac1{Jn}<0,
\]

a contradiction. Therefore \(n\) is future oriented, and \(B=Hn>0\).

Set \(E=\ell^2>0\). Equation (4) gives

\[
E=\delta^2g-2\delta\beta B,
\qquad
0<\beta<\frac{\delta g}{2B}.
\tag{7}
\]

By (5), \(\lambda_J(H)\to\infty\). Equations (6)–(7) imply

\[
1\le\delta\lambda_J(H)
<1+\frac{\delta g}{2B},
\]

so

\[
\delta\lambda_J(H)\longrightarrow1,\qquad
\delta\to0,\qquad\beta\to0.
\]

Combining this with (4)–(5) proves

\[
\ell\longrightarrow n.
\tag{8}
\]

Define

\[
P=n\ell=\delta B>0.
\]

Then \(P\to0\), and (7) gives

\[
0<E\le\frac{g}{B^2}P^2.
\tag{9}
\]

## Transverse coefficient bound

Write

\[
D=S+Z,\qquad
Z=(1-p)E_1+(1-q)E_2,\qquad
z=Z|_S=\ell-n.
\tag{10}
\]

Thus \(z\) lies in the fixed plane \(V=\operatorname{span}(C_1,C_2)\), which does not contain \(n\). Moreover

\[
nz=P,\qquad
z^2=E-2P=-2P+O(P^2).
\tag{11}
\]

Choose \(w\in V\) with \(nw=1\), and a nonzero \(v\in V\cap n^\perp\). Such choices exist because \(n^\perp\) cannot equal \(V\): otherwise \(n\in V\). Since \(v\) is not proportional to \(n\), one has \(v^2<0\). Write

\[
z=Pw+yv.
\]

Substitution in (11), followed by completing the square in \(y\), gives \(y=O(\sqrt P)\). Therefore the coefficients of \(z\), and hence those of \(Z\), satisfy

\[
\|Z\|=O(\sqrt P).
\tag{12}
\]

All constants depend only on the fixed first intersection data.

## Cubic contradiction

The sequential intersection tensor is fixed. Consequently \(Z^3=O(P^{3/2})\). Since

\[
S^3=n^2=0,\qquad
S^2Z=P,\qquad
SZ^2=z^2=E-2P,
\]

the cubic is exactly

\[
D^3=3E-3P+Z^3
=-3P+O(P^{3/2}).
\tag{13}
\]

This is negative for sufficiently small positive \(P\), contradicting ampleness of \(D\).

Therefore \(JH\) is bounded when the local data are fixed and \(n^2=0\). The argument uses the actual first-block ample cubic and the common restriction; it requires no classification of null boundary rays or lattice enumeration.
