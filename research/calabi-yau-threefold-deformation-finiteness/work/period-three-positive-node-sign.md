# The signed node of a positive triple

Date: 2026-10-14. This classifies the local monodromy of the three-conifold branch left by the [positive-pair root exclusion](period-constant-root-pair.md). Three independent positive integral transvections can produce a positive MUM node, a positive mixed conifold with outer weight \(1/4\), or a special positive mixed conifold with outer weight \(1/2\). Thus local signs do not exclude the remaining four-punctured root. They do reduce its necessary degree profile to the three rows at the end of this note.

The argument is elementary symplectic linear algebra. The CY sign convention is the one in the [nilpotent-sign criterion](period-node-sign.md#nilpotent-criterion), and finite weights use the period-action convention fixed in [the root-pair note](period-constant-root-pair.md#finite-weight-convention). No existence of a global VHS is asserted.

## Product formula

Let \(V\) be a real symplectic space of dimension four, with alternating matrix \(J\), form \(\omega(x,y)=x^tJy\), and polarization \(S=-J\). Write

\[
N_v=vv^tJ,\qquad \tau_v=I+N_v.
\]

Let \(u,v,w\) be linearly independent, and set

\[
P=\tau_u\tau_v\tau_w,\qquad
a=\omega(u,v),\quad b=\omega(v,w),\quad c=\omega(u,w),
\]

\[
D=a^2+b^2+c^2+abc,\qquad r=bu-cv+aw.
\tag{1}
\]

The letter \(c\) in this note is a pairing, not an outer Hodge weight. Put \(B=(u\ v\ w)\) and

\[
G=B^tJB=
\begin{pmatrix}
0&a&c\\-a&0&b\\-c&-b&0
\end{pmatrix},
\qquad
C=
\begin{pmatrix}
1&a&c+ab\\0&1&b\\0&0&1
\end{pmatrix}.
\]

Direct multiplication gives

\[
P-I=BCB^tJ,
\qquad
P|_{\langle u,v,w\rangle}=I+CG,
\tag{2}
\]

\[
\chi_P(X)=(X-1)^2\bigl(X^2-(2-D)X+1\bigr).
\tag{3}
\]

Because \(B\) is injective, \(B^tJ\) is surjective, and \(C\) is invertible, \(P-I\) has rank three. The three-dimensional span cannot be isotropic. Its radical is therefore the nonzero line \(\mathbf Rr\), and this is also \(\ker(P-I)\).

For \(\rho=(b,-c,a)^t\), one has \(G\rho=0\), \(B\rho=r\), and

\[
C^{-1}=
\begin{pmatrix}
1&-a&-c\\0&1&-b\\0&0&1
\end{pmatrix},
\qquad
\rho^tC^{-1}\rho=D.
\tag{4}
\]

The identity

\[
CGCGC+D\,CGC+D\,C=\rho\rho^t
\]

gives a useful invariant polynomial identity:

\[
(P-I)\bigl(P^2-(2-D)P+I\bigr)=N_r.
\tag{5}
\]

If the pairings are integral and \(P\) is quasi-unipotent, then

\[
D\in\{0,1,2,3,4\}.
\tag{6}
\]

Indeed the nontrivial reciprocal pair in (3) has integral trace \(2-D\) in \([-2,2]\). Every trace in that list gives roots of unity. The same list covers the real problem when that trace is stipulated to be one of these integers; arbitrary real quasi-unipotent products can also have other rational-angle traces.

## Positive unipotent block

Suppose \(D>0\). Choose \(y\in V\) satisfying

\[
B^tJy=D^{-1}C^{-1}\rho.
\]

Then (2) and (4) give

\[
\omega(r,y)=1,\qquad Py=y+D^{-1}r,\qquad Pr=r.
\tag{7}
\]

Thus \(E=\langle r,y\rangle\) is an invariant symplectic plane, and the logarithm of \(P|_E\) is \(D^{-1}N_r|_E\). Its primitive form is positive:

\[
S(x,D^{-1}N_rx)=D^{-1}\omega(r,x)^2.
\tag{8}
\]

This sign holds for all real pairings with \(D>0\); it does not require integrality. It is the correct sign for a CY conifold in the root orientation \(P\). The detached branch sees \(P^{-1}\), with the opposite sign.

For \(D=1,2,3\), the other invariant symplectic plane is finite of order \(m=6,4,3\), respectively. Hence

\[
P^m=I+\frac mD N_r,
\tag{9}
\]

with coefficients \(6,2,1\), respectively. These are nontrivial positive conifold powers.

## Rotation sign

Assume \(0<D<4\), and write

\[
\theta=\arccos(1-D/2)\in(0,\pi).
\]

On \(W=\langle u,v,w\rangle\), consider the symmetric quadratic form

\[
H(x)=S(x,Px).
\]

It descends to the symplectic plane \(W/\mathbf Rr\). If a symplectic basis on that plane has \(\omega\)-matrix \(hJ_2\), and the induced matrix of \(P\) is \(M\), the determinant of the matrix of \(H\) is

\[
h^2\left(1-\frac{(\operatorname{tr}M)^2}{4}\right)
=h^2\frac{D(4-D)}4>0.
\tag{10}
\]

Consequently \(H\) is definite on the quotient. Direct evaluation gives

\[
H(u)=D-b^2,\qquad H(w)=D-a^2.
\tag{11}
\]

If \(z=x+iy\) is an eigenvector with eigenvalue \(e^{i\theta}\), then

\[
Px=\cos\theta\,x-\sin\theta\,y,
\qquad
i^3 S(z,\bar z)=2\omega(x,y),
\qquad
H(x)=\sin\theta\,\omega(x,y).
\]

The outer \((3,0)\) line therefore has period-action weight

\[
\eta=
\begin{cases}
\theta/(2\pi),&H>0,\\
1-\theta/(2\pi),&H<0.
\end{cases}
\tag{12}
\]

There is a simple real criterion. For fixed \(a,b,D\), the discriminant of the quadratic equation for \(c\) is

\[
(a^2-4)(b^2-4)+4(D-4).
\]

Since \(D<4\), every pair of \(a^2-4,b^2-4,c^2-4\) has the same strictly nonzero sign. Thus either all three absolute pairings are less than two, or all are greater than two. In the first case \(H>0\): for example,

\[
D-a^2=b^2+c^2+abc
\ge(1-|a|/2)(b^2+c^2),
\]

and one can choose a nonradical basis vector if this expression vanishes. In the second case (11) gives \(H<0\).

Both rotation classes really occur over \(\mathbf R\). For example \((a,b,c)=(0,0,\sqrt D)\) has the smaller weight. Taking

\[
a=b=3,\qquad c=\frac{-9+\sqrt{9+4D}}2
\]

gives the larger weight, while preserving the positive conifold sign (8). Thus it is integrality, not positivity of the unipotent block, that forces the smaller weights below.

## Integral small trace

There is no integral solution with \(D=3\). Modulo four, three odd entries give \(D\equiv0\) or \(2\); exactly two odd entries also give \(0\) or \(2\); exactly one gives \(1\); and no odd entries give \(0\).

For \(D=k\in\{1,2\}\), the complete integral possibilities are

| \(D\) | Absolute pairing multiset and sign | Outer weight \(\eta\) |
| ---: | --- | ---: |
| \(1\) | \(\{1,0,0\}\) | \(1/6\) |
| \(2\) | \(\{1,1,0\}\) | \(1/4\) |
| \(2\) | \(\{1,1,1\}\), with \(abc=-1\) | \(1/4\) |

Here is an integer descent proving completeness. If \(abc\ge0\), the sum of squares is at most \(k\), giving the zero-product rows immediately. Otherwise put \(1\le x\le y\le z\) equal to the absolute pairings, so

\[
x^2+y^2+z^2-xyz=k.
\tag{13}
\]

If \(x=1\), the right-hand expression is \(1+y^2+z(z-y)\), so the only possibility is \(k=2\) and \((x,y,z)=(1,1,1)\). If \(x=2\), it is \(4+(y-z)^2\), which is impossible. For \(x\ge3\), the polynomial

\[
f(T)=T^2-xyT+x^2+y^2-k
\]

has

\[
f(y)=x^2-(x-2)y^2-k\le x^2(3-x)-k<0.
\]

Its other integral root \(z'=xy-z\) satisfies \(0<z'<y<z\). Replacing \(z\) by \(z'\) preserves (13). The new coordinate cannot be one or two by the preceding small-coordinate cases, so this gives another solution with every coordinate at least three and strictly smaller maximum. Infinite descent excludes it.

All surviving pairings have absolute values less than two, so (12) selects the smaller angle. In particular, the integral order-six node has weight exactly \(1/6\); its real conjugate class with weight \(5/6\) cannot arise here.

## The negative eigenvalue

Let \(D=4\). The complement of the plane \(E\) in (7) has characteristic polynomial \((X+1)^2\). Set

\[
N=P^2-I=BQB^tJ.
\]

Then \(N^2=0\), \(N=\log P^2\), and, after using \(D=4\),

\[
Q=CGC+2C=
\begin{pmatrix}
b^2-2&-a-bc&-c\\
-a-bc&c^2-2&-ac-b\\
-c&-ac-b&a^2-2
\end{pmatrix}.
\tag{14}
\]

The nonzero inertia of \(SN\) equals that of \(Q\), because

\[
SN=(B^tJ)^t Q(B^tJ)
\]

and \(B^tJ\) is surjective. Equation (7) already supplies a positive primitive direction.

The \(-1\) plane is semisimple exactly when \(N\) has rank one. In that case (7) forces \(N=N_r/2\), equivalently \(2Q=\rho\rho^t\). Comparing the diagonal and off-diagonal entries gives

\[
|a|=|b|=|c|=2,\qquad abc=-8.
\tag{15}
\]

Conversely (15) gives \(Q=\rho\rho^t/2\) directly. This special case is a positive mixed conifold with outer eigenvalue \(-1\), hence outer weight \(\eta=1/2\).

In every other case, \(N\) has rank two. Its primitive form cannot be negative definite, because of the positive direction from (7). Thus it fails the CY requirement for partition \([2,2]\). More precisely, the principal two-by-two minors of (14), in index pairs \((1,2),(2,3),(1,3)\), are

\[
a^2-4,\qquad b^2-4,\qquad (ab+c)^2-4.
\tag{16}
\]

The nonzero inertia is \((2,0)\) if one absolute pairing exceeds two, and \((1,1)\) if all are at most two and (15) fails. To see the dichotomy, the discriminant at \(D=4\) is \((a^2-4)(b^2-4)\); cyclically, this places the pairings in the compact region with all absolute values at most two or the other region with all at least two. If two pairings lie on the boundary, the equation forces the third onto it. Away from (15), a principal minor in (16) detects the stated sign. Neither rank-two signature is a CY signature.

## The MUM value

For \(D=0\), equation (3) says that \(P\) is unipotent. Since \(P-I\) has rank three, it has a single Jordan block of size four. Put \(A=P-I\). Equation (5) becomes

\[
A^3=N_r.
\]

With

\[
N=\log P=A-\tfrac12A^2+\tfrac13A^3,
\]

one has \(N^3=A^3=N_r\). Therefore

\[
S(x,N^3x)=\omega(r,x)^2.
\tag{17}
\]

The primitive cubic form is positive, which is precisely the required CY MUM sign. In particular, every independent positive triple with \(D=0\) passes this local sign test. The integral pairing triple \((a,b,c)=(3,3,-3)\) gives a concrete example.

## Remaining root profile

The [four-punctured root calculation](period-constant-root-pair.md#remaining-root) gives \(B_{\mathrm H}=1\), with the middle Higgs arrow an isomorphism. It leaves \(A_{\mathrm H}=5/6\) for a MUM node, and

\[
\eta>1/6,\qquad A_{\mathrm H}=\eta-1/6
\]

for a mixed node. Combining this with the classification above gives exactly these locally admissible alternatives:

| \(D\) | Node type | Pairing condition | \(A_{\mathrm H}\) | \(B_{\mathrm H}\) |
| ---: | --- | --- | ---: | ---: |
| \(0\) | Positive MUM | \(a^2+b^2+c^2+abc=0\) | \(5/6\) | \(1\) |
| \(2\) | Positive mixed conifold, \(\eta=1/4\) | The two \(D=2\) rows above | \(1/12\) | \(1\) |
| \(4\) | Positive mixed conifold, \(\eta=1/2\) | \(|a|=|b|=|c|=2\), \(abc=-8\) | \(1/3\) | \(1\) |

The \(D=1\) case lands at the excluded endpoint \(A_{\mathrm H}=0\); \(D=3\) has no integral realization; and the remaining \(D=4\) cases fail the nilpotent-sign criterion.

These three local types are not merely formal sign assignments. In a standard integral symplectic basis \((e_1,e_2,f_1,f_2)\), the vectors

\[
u=e_1,\qquad v=e_2+a f_1,\qquad w=e_2+c f_1+b f_2
\]

are primitive and independent for \(b\ne0\), with the required pairings. Taking \((a,b,c)=(3,3,-3),(1,1,0),(2,2,-2)\) realizes the three rows as integral positive-transvection products. These representatives alone do not establish an actual branch in the fixed six-puncture representation or a global polarized VHS on the root.

A subsequent [eleven-move braid construction](period-root-low-pair.md) does realize a positive MUM branch in the fixed representation. Its retained conifold pairing has absolute value two, and the same note constructs a nontrivial kernel in that root's own fundamental group, excluding its positive-outer-energy CY realization. Thus an actual MUM branch is now known, but that example does not furnish a surviving global root.

The [212-move mixed-node braid](period-root-two-transvection.md) also realizes the \(D=2\) row in the fixed representation, with retained pairing \(-3\), an irreducible root representation, outer node weight \(1/4\), and necessary outer degree \(1/12\). That construction establishes neither an additional kernel word nor a VHS realization. Consequently actual branches are known for \(D=0\) and \(D=2\); the \(D=4\) row here still has only the abstract local representative above.

## Certificate

The accompanying [symbolic certificate](period-three-positive-node-sign.py) verifies the characteristic polynomial on the three-dimensional span, the radical and cubic identities, the rotation-form minors, the \(D=4\) formula, and the three primitive integral representatives. It ran successfully with

```text
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-three-positive-node-sign.py
```

The integer descent and the finite-weight interpretation are proved in the text; they are not inferred from a bounded search.
