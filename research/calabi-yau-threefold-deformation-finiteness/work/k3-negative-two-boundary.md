# A positive boundary parameter at normal square minus two

Date: 2026-10-14. Status: a complete exclusion of \(\lambda>0\) for the higher-genus perpendicular boundary with \(n^2=-2\). The new finite calculation treats the higher-genus-heavy interior, while an effective conic extends the superunit argument to one rational companion. The remaining parameter-zero pencils and their approach rates are treated in the companion pencil note.

## Result and local hypothesis

Work in the projective, normal-matched, smooth-total-space Picard-one Fano gluing format. On a block with one smooth higher-genus center \(C\) and \(l\ge1\) disjoint smooth rational centers \(A_j\), put

\[
J=-K_V|_S=iH,\quad h=J^2,\quad d=JC,
\quad c=C^2\ge2,\quad r_j=JA_j,
\]

\[
n=J-C-\sum_jA_j,\qquad n^2=-2,
\qquad d+\sum_jr_j<h.
\tag{1}
\]

The restriction classes \(J,C,A_1,\ldots,A_l\) are independent, as forced by the Picard-one restriction-rank formula and the common ample class. In particular,

\[
0<c<d,
\qquad
2d^2>c\left(2h+\sum_jr_j^2\right).
\tag{2}
\]

Let normalized actual ample divisors converge in the fixed intersection tensor to

\[
D=\widetilde J-b\mathcal C-\sum_ja_j\mathcal A_j,
\qquad f=D|_S\ne0,
\qquad b,a_j\ge0,
\]

with \(f\) future isotropic and \(nf=0\). The limiting Hodge-index argument gives

\[
D^3=0,
\qquad D^2=\lambda DS,
\qquad\lambda\ge0,
\]

and \(Q_D(U,V)=DUV\) has at most one positive direction.

Then

\[
\boxed{\lambda=0.}
\tag{3}
\]

This extends the positive-parameter exclusions beyond the previous \(-n^2\ge4\) range. It is a local statement about perpendicular limits, independent of the genus of the opposite block's center.

## Previously established parameter cases

The [unit-parameter exclusion](k3-unit-boundary-parameter.md) uses only \(-n^2>0\), so it already excludes \(\lambda=1\) under (1).

For \(0<\lambda<1\), the [rational-heavy proof](k3-higher-genus-positive-boundary.md) likewise uses no lower bound \(-n^2\ge4\) in its exclusion of a rational heavy center. Its inputs are the scalar exceptional equations, the at-most-one-positive-direction condition, the strict local Gram inequality (2), the Fano volume list, and the effective residual conic. Thus it applies unchanged at \(n^2=-2\).

For clarity, its last contradiction can be shortened as follows. The volume argument leaves only \(V=\mathbf P^3\) and a heavy conic \(A_0\), with \(r_0=8\). Put \(s^2=1-\lambda\), \(p=1-b\), and \(x=a_0-1\). Its Gram estimate gives

\[
p<p_*:=\frac{x(1+s^2)+2s^2}{2x+1+s^2},
\qquad x>s,
\]

so

\[
x-p_*=
\frac{2(x^2-s^2)}{2x+1+s^2}>0.
\tag{4}
\]

Equation (2), \(c\ge2\), and divisibility of \(d\) by four give \(d\ge16\). The effective residual plane conic \(B=H-A_0\) would then satisfy

\[
4fB=32-db-16a_0-\sum_{j\ne0}r_ja_j
\le32-16(b+a_0)=16(p-x)<0,
\tag{5}
\]

contrary to being a limit of ample restrictions.

## Superunit parameter with one companion

The [superunit argument](k3-superunit-boundary-parameter.md) already treats every \(l\ge2\) using only \(-n^2>0\). Here is an extension which also treats \(l=1\).

For \(\lambda>1\), its scalar identities give

\[
t=\lambda-1\in(0,1),\qquad
p=1-b>0,\qquad x_j=a_j-1>0.
\]

The positive normal-square deficit \(-n^2=2\) forces a selected rational center with

\[
p<p_*:=\frac{x(1-t)-2t}{2x+1-t},
\qquad
H_j>\frac{4r_j^3}{(r_j-2)^2}\ge54,
\tag{6}
\]

where every volume contribution \(H_j\) is positive. These steps of the earlier proof do not require a second rational companion. The Fano volume and index divisibility again leave only projective space and selected degree eight.

Now

\[
x-p_*=
\frac{2(x^2+t)}{2x+1-t}>0.
\tag{7}
\]

As before, (2) gives \(d\ge16\). The effective residual conic yields exactly (5), a contradiction. Thus \(\lambda>1\) is excluded for every \(l\ge1\) with \(-n^2>0\), including the new \(n^2=-2,l=1\) case.

## Higher-genus-heavy interior

Only \(0<\lambda<1\) with the higher-genus center heavy remains. Put

\[
\sigma=1-\lambda\in(0,1),
\qquad y=b-1>0,\qquad u_j=1-a_j.
\]

The necessary local equations are

\[
0<\sigma<u_j<\sqrt\sigma<1,
\qquad
0<y<\frac{d-c}{d+c},
\tag{8}
\]

\[
2=\sum_j(r_j+2)u_j-(d-c)y
=2\sum_ju_j^2-cy^2,
\tag{9}
\]

\[
\sigma=
\frac{(d+c)y^2+cy}{d-c-cy}
=\frac{(r_j-2)u_j^2+2u_j}{r_j+2-2u_j}.
\tag{10}
\]

Equation (9) implies \(l\ge2\). The total center-count bound, with at least one center on the opposite block, gives \(l\le18\).

The [exact certificate](k3-high-genus-k2-heavy-center.py) enumerates the standard Fano volume list, positive index-divisible degrees, and positive even \(c<d\), subject to

\[
d+\sum_jr_j<h,
\quad
2=2d+2\sum_jr_j-h-c+2l,
\quad
2d^2>c\left(2h+\sum_jr_j^2\right),
\quad 2\le l\le18.
\tag{11}
\]

The degree condition makes the enumeration finite without an additional search cutoff. Nondecreasing degree partitions leave exactly twenty-five candidates:

| \(i\) | \(h\) | \(d\) | \(c\) | Rational degree list |
| --- | --- | --- | --- | --- |
| 1 | 16 | 6 | 2 | \((1,1)\) |
| 1 | 18 | 7 | 2 | \((1,1)\) |
| 1 | 22 | 7 | 2 | \((1,1,1)\) |
| 1 | 22 | 8 | 2 | \((1,2)\) |
| 1 | 22 | 9 | 2 | \((1,1)\) |
| 1 | 22 | 10 | 4 | \((1,1)\) |
| 2 | 24 | 8 | 2 | \((2,2)\) |
| 2 | 32 | 10 | 2 | \((2,4)\) |
| 2 | 32 | 12 | 2 | \((2,2)\) |
| 2 | 40 | 10 | 2 | \((2,2,2,2)\) |
| 2 | 40 | 12 | 2 | \((2,6)\) |
| 2 | 40 | 12 | 2 | \((4,4)\) |
| 2 | 40 | 14 | 4 | \((2,2,2)\) |
| 2 | 40 | 14 | 2 | \((2,4)\) |
| 2 | 40 | 16 | 2 | \((2,2)\) |
| 2 | 40 | 18 | 6 | \((2,2)\) |
| 3 | 54 | 15 | 2 | \((3,9)\) |
| 3 | 54 | 15 | 2 | \((6,6)\) |
| 3 | 54 | 18 | 4 | \((3,3,3)\) |
| 3 | 54 | 18 | 2 | \((3,6)\) |
| 3 | 54 | 21 | 2 | \((3,3)\) |
| 3 | 54 | 24 | 8 | \((3,3)\) |
| 4 | 64 | 20 | 4 | \((4,4,4)\) |
| 4 | 64 | 20 | 2 | \((4,8)\) |
| 4 | 64 | 24 | 2 | \((4,4)\) |

There are eighteen uniform-degree rows and seven mixed-degree rows. Every mixed-degree row has exactly two rational centers.

## Exact scalar elimination

For one light root \(u\) of degree \(r\), define

\[
T_r(u)=(r-2)u^2+2u,
\qquad V_r(u)=r+2-2u.
\]

Then \(\sigma=T_r(u)/V_r(u)\), with \(V_r(u)>0\) on (8). Equal degrees have equal light roots: for fixed \(\sigma\), the derivative of the scalar quadratic at \(0<u<1\) is

\[
2\bigl((r-2)u+1+\sigma\bigr)>0.
\]

For a uniform row with \(l\) centers of degree \(r\), eliminate \(y\) using

\[
y=\frac{l(r+2)u-2}{d-c}.
\]

The remaining norm and higher-genus scalar equations give the rational polynomials

\[
N=2lu^2-cy^2-2,
\]

\[
G=\bigl((d+c)y^2+cy\bigr)V_r(u)
-(d-c-cy)T_r(u).
\tag{12}
\]

After clearing their constant denominators, the certificate computes their polynomial gcd over \(\mathbf Q\). It is one for seventeen rows. For the sole remaining row

\[
(i,h,d,c;r_1,r_2)=(3,54,24,8;3,3),
\]

the monic gcd is \(u-1\). This forces \(u=1\), contrary to (8). Equivalently, (10) gives \(\sigma=1\), \(\lambda=0\), and \(y=1/2\): precisely the known quadric genus-five pencil endpoint, rather than a positive-parameter interior point.

For a mixed row with degrees \(r,r'\), use roots \(u,w\) and eliminate

\[
y=\frac{(r+2)u+(r'+2)w-2}{d-c}.
\]

Use the polynomial \(G\) from (12), together with

\[
N=2u^2+2w^2-cy^2-2,
\]

\[
A=\bigl((r'-2)w^2+2w\bigr)V_r(u)
-(r'+2-2w)T_r(u).
\tag{13}
\]

For each of the seven mixed rows, the exact Gröbner basis of \((N,G,A)\) over \(\mathbf Q[w,u]\) is \([1]\). Thus there is no common solution, even before the strict inequalities (8) are imposed.

The only divisions used to obtain these necessary polynomial equations are by \(d-c>0\) and by \(V_r(u)>0\). Constant-denominator clearing introduces no loss of solutions. No division by \(u\), \(y\), or \(\sigma\) is needed.

This exhausts the higher-genus-heavy interior. Together with the preceding parameter cases, it proves (3).

## Certificate and consequence

The new certificate uses exact rational polynomial arithmetic with SymPy. One final execution succeeded with

```sh
uv run --with sympy research/calabi-yau-threefold-deformation-finiteness/work/k3-high-genus-k2-heavy-center.py
```

It reports twenty-five coarse candidates, seventeen unit gcds, seven unit Gröbner bases, and the unique endpoint factor \(u-1\). No earlier certificate is rerun or needed for this new exhaustion.

Thus the only perpendicular boundary rays at \(n^2=-2\) have \(D^2=0\). Their actual-pencil geometry and approach rates, including the quadric genus-five pencil, are recorded in [k3-positive-genus-pencil.md](k3-positive-genus-pencil.md). This supplies the remaining negative-normal-square boundary input for gluing configurations with higher-genus centers on both blocks; local boundedness and the gluing graph argument remain separate steps.
