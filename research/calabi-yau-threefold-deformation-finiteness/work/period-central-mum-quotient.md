# Full boundary classification from the central MUM quotient

Date: 2026-10-16. Status: an exact integral symplectic classification under the stated invariant-subspace alternative. It determines every possible signed nilpotent type of the fifth boundary from the central product relation. The normal form is algebraic; its realization examples do not assert polarized VHS existence. No bound for the cubic content of the fourth boundary is proved here.

## Hypothesis and convention

Write \(k=2n>0\), use the ordered basis \((e_1,e_2,f_2,f_1)\), and set

\[
J=
\begin{pmatrix}
0&0&0&1\\
0&0&1&0\\
0&-1&0&0\\
-1&0&0&0
\end{pmatrix},
\qquad Q(x,y)=x^tJy,\qquad S=-Q.
\tag{1}
\]

The original positive MUM matrix \(T=T_n\) satisfies

\[
P:=T^{-1}=
\begin{pmatrix}
1&-k&k&0\\
0&1&0&k\\
0&-1&1&0\\
0&0&0&1
\end{pmatrix}.
\tag{2}
\]

Its canonical flag is

\[
\ell=\ker(T-I)=\mathbf Re_1,\qquad
P_0=\ker(T-I)^2=\langle e_1,f_2\rangle,\qquad
\ker(T-I)^3=\ell^\perp.
\tag{3}
\]

Suppose \(T B_4 B_5=I\) in \(\operatorname{Sp}_4(\mathbf Z)\), where

\[
U_4:=-B_4=\exp N_4
\]

is regular unipotent with negative cubic sign, and \(\det(XI-B_5)=(X+1)^4\). Thus \(U_5:=-B_5\) is unipotent and

\[
U_4U_5=P.
\tag{4}
\]

Assume that the central group preserves either \(\ell\) or \(P_0\). For square-zero logarithms, positive rank one means \(N=vv^tJ\); the corresponding primitive form is \(S(x,Ny)=-Q(x,Ny)\). Cubic signs use the coefficient of \(e_1e_1^tJ=E_{14}\), so \(T\) is positive and \(P\) negative.

## From either subspace to the full flag

The following elementary two-dimensional observation will be used twice. If \(A,B\in\operatorname{SL}_2(\mathbf R)\) are unipotent, \(A\ne I\), and \(AB\) is nonidentity unipotent, then \(A,B,AB\) have a common fixed line. If \(B=I\) this is immediate. Otherwise write

\[
A=I+a\,u u^tJ_2,\qquad B=I+b\,v v^tJ_2,
\]

with \(a,b\ne0\). Then

\[
\operatorname{tr}(AB)=2-ab\,Q_2(u,v)^2.
\]

The trace equals two, so \(u,v\) are parallel; the nonidentity product has that same fixed line. The argument applies to any two-dimensional determinant-one representation, after choosing an area form.

First assume only preservation of \(P_0\). Since \(U_4\) has a single regular Jordan block, its invariant two-plane is uniquely \(\ker N_4^2\), and its restriction to that plane is nonidentity unipotent. Restrict (4) to \(P_0\). The restriction of \(P\) is nonidentity unipotent with fixed line \(\ell\). The observation therefore forces both \(U_4,U_5\) to preserve \(\ell\), including when \(U_5|_{P_0}=I\).

Now assume preservation of \(\ell\). Both operators fix it pointwise and preserve \(\ell^\perp\). On the symplectic quotient

\[
W=\ell^\perp/\ell=\langle e_2,f_2\rangle,
\]

the induced \(U_4\) is nonidentity unipotent: for a regular symplectic Jordan block, \(\ell=\ker N_4\), \(\ell^\perp=\ker N_4^3\), and the induced block has size two. The quotient of \(P\) is

\[
\bar P=
\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]

A second application of the observation gives the common quotient fixed line \(\mathbf Rf_2\). Its inverse image is \(P_0\). Hence either initial subspace alternative forces preservation of the entire canonical flag (3).

## Integral normal form

Every unipotent integral symplectic matrix preserving this flag has the form

\[
U(a,p,q,z)=
\begin{pmatrix}
1&-ap-q&p&z\\
0&1&0&p\\
0&-a&1&q\\
0&0&0&1
\end{pmatrix},
\qquad a,p,q,z\in\mathbf Z.
\tag{5}
\]

Indeed, the quotient matrix is \(\left(\begin{smallmatrix}1&0\\-a&1\end{smallmatrix}\right)\), the middle entries of the last column are \(p,q\), and the symplectic condition determines the first-row entries displayed in (5). The top-right entry \(z\) is free. Conversely, direct pairing of columns verifies that every matrix (5) is symplectic.

The multiplication law is

\[
\begin{aligned}
&U(a,p,q,z)U(b,r,s,t)\\
&\quad=
U\bigl(a+b,\ p+r,\ q+s-ar,\
z+t-apr-qr+ps\bigr).
\end{aligned}
\tag{6}
\]

For \(M=U(a,p,q,z)-I\),

\[
M^3=-ap^2E_{14}.
\tag{7}
\]

Thus \(U\) is regular precisely when \(ap\ne0\); otherwise \(M^2=0\). Its logarithm has the same cube as \(M\). The regular negative cubic sign of \(U_4\) forces

\[
U_4=U(m,p,q,z),\qquad m\ge1,\quad p\ne0.
\tag{8}
\]

In particular the positive integral quotient width \(m\) is derived from the full regular signed orbit, not imposed as a further hypothesis.

Since \(P=U(1,k,0,0)\), equations (4) and (6) give the exact formula

\[
\boxed{
U_5=U(1-m,\ h,\ mh-q,\ \xi),
\qquad
h=k-p,\quad \xi=kq-z.
}
\tag{9}
\]

The quotient width of \(U_5\) is therefore \(1-m\le0\).

## The regular case

If \(m>1\) and \(h\ne0\), then

\[
(\log U_5)^3=(U_5-I)^3=(m-1)h^2E_{14}>0
\tag{10}
\]

in the signed rank-one sense. Consequently \(B_5\) has type \(-[4]\) with positive cubic sign.

This is the only regular possibility. If \(m=1\) or \(h=0\), equation (5) gives \((U_5-I)^2=0\). Thus there is no intermediate nilpotence index.

## The unit-width case

Suppose \(m=1\). Put

\[
x=h e_2+(h-q)f_2,\qquad N_5=U_5-I=\log U_5.
\]

Then

\[
N_5=e_1x^tJ+x e_1^tJ+\xi e_1e_1^tJ,
\qquad N_5^2=0.
\tag{11}
\]

If \(x\ne0\), its image is \(\langle e_1,x\rangle\), its rank is two, and its symmetric coefficient form in that basis is

\[
\begin{pmatrix}\xi&1\\1&0\end{pmatrix}.
\tag{12}
\]

Its determinant is \(-1\), so the primitive signature is necessarily \((1,1)\). Equivalently, the primitive form on the ambient coordinates \((e_2,f_2,f_1)\) is

\[
\begin{pmatrix}
0&0&-(h-q)\\
0&0&h\\
-(h-q)&h&\xi
\end{pmatrix},
\]

whose nonzero part is indefinite of rank two.

If \(x=0\), then \(h=q=0\), \(p=k\), and

\[
N_5=-zE_{14}.
\tag{13}
\]

This is rank one of either sign when \(z\ne0\), and zero when \(z=0\). The zero case is the exact finite boundary \(B_5=-I\).

## The larger-width square-zero case

Suppose \(m>1\) and \(h=0\). Then \(p=k\), \(N_5=U_5-I\) is square zero, and its image lies in \(\langle e_1,f_2\rangle\). The primitive form \(S(x,N_5y)\), on quotient coordinates \((e_2,f_1)\), is

\[
H_5=
\begin{pmatrix}
1-m&q\\
q&\xi
\end{pmatrix},
\qquad
\Delta:=\det H_5=(m-1)(z-kq)-q^2.
\tag{14}
\]

The first diagonal entry is strictly negative. Therefore:

* If \(\Delta>0\), then \(N_5\) has rank two and negative-definite primitive form.
* If \(\Delta<0\), then \(N_5\) has rank two and indefinite primitive form.
* If \(\Delta=0\), then \(N_5\) has rank one with negative sign.

In particular this case cannot be finite, positive rank one, or positive-definite rank two.

## Exhaustive list and integral sharpness

The resulting list concerns the nilpotent part of \(-B_5=U_5\).

| Condition | Nilpotent partition | Sign |
| --- | --- | --- |
| \(m>1,\ h\ne0\) | \([4]\) | Positive cubic |
| \(m=1,\ (h,q)\ne(0,0)\) | \([2,2]\) | Indefinite |
| \(m=1,\ h=q=0,\ z\ne0\) | \([2,1,1]\) | Sign of \(-z\) |
| \(m=1,\ h=q=z=0\) | \([1,1,1,1]\) | Exact \(B_5=-I\) |
| \(m>1,\ h=0,\ \Delta>0\) | \([2,2]\) | Negative definite |
| \(m>1,\ h=0,\ \Delta<0\) | \([2,2]\) | Indefinite |
| \(m>1,\ h=0,\ \Delta=0\) | \([2,1,1]\) | Negative |

Every row has integral algebraic realizations for each \(k=2n>0\), with \(U_4\) still regular negative. For \(m=2,p=k,q=0\), the choices \(z=1,-1,0\) give, respectively, negative-definite rank two, indefinite rank two, and negative rank one. For \(m=1,p=k,q=0\), choosing \(z=-1,1,0\) gives positive rank one, negative rank one, and the exact finite case. The remaining unit-width indefinite row is obtained from \(m=1,p=k,q=1,z=k\).

A particularly simple regular realization is

\[
U_5=T^r,\qquad U_4=T^{-(r+1)},\qquad r\ge1.
\tag{15}
\]

A particularly simple negative rank-one realization is

\[
U_5=I-q_0E_{14},\qquad
U_4=T^{-1}(I+q_0E_{14}),\qquad q_0\in\mathbf Z_{>0}.
\tag{16}
\]

The factor \(E_{14}\) commutes with \(T\), and (16) changes no cubic sign. These examples show that the central relation and invariant flag alone do not eliminate those types. They do not assert realizations by the prescribed conifold branches or by actual VHS.

If the geometric decomposition has already been contracted along every exact finite-node edge, the row \(B_5=-I\) cannot remain an external edge of a maximal finite-edge cluster. This follows from the accepted [finite-neck theorem](period-finite-neck-image.md); it is absorption into the cluster, not an algebraic contradiction. Polarization and branch-content restrictions on the other rows require separate input.
