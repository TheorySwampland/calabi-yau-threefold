# Two sequential centers against an ample normal class

Date: 2026-10-14. Status: a uniform bound for the mixed polarization degree and all center numerical data in the two-intersecting-center versus unblown-block format. The numerical lemma is stated more generally, so that its opposite ample class need not come from an unblown Fano. The proof uses the strict proximity inequality, two positivity inequalities on the sequential blowup, and an integral binary norm equation. It does not use the earlier disjoint-center boundary certificates.

## Result

Fix positive integers \(h,g\). Let \(V\) be a smooth Picard-one Fano threefold, with anticanonical divisor \(J=-K_V\) and \(J^3=h\), and let \(S\in|J|\) be a smooth K3 surface. Use the same letter \(J\) for its restriction to \(S\).

Let \(C_1,C_2\subset S\) be distinct smooth connected curves with independent classes and \(C_1C_2>0\). Blow up \(C_1\), then the corresponding curve \(C_2\) on the strict K3 transform, and call the resulting threefold \(Y\). Let \(E_1,E_2\) be the total-transform exceptional classes.

Suppose there is an integral ample class \(K\in\operatorname{Pic}(S)\) such that

\[
K^2=g,
\qquad
C_1+C_2=J+K,
\tag{1}
\]

and an actual ample real divisor

\[
L=a\pi^*J-b_1E_1-b_2E_2,
\qquad
L|_S=a_2K,
\tag{2}
\]

with \(a,a_2>0\) and \(b_1>b_2>0\). The coefficient inequalities follow from ampleness and the order of the intersecting centers in the [sequential-center calculation](k3-sequential-center.md#strict-proximity-inequality).

Then

\[
\boxed{JK\text{ is bounded in terms of }h,g.}
\tag{3}
\]

The degrees \(JC_i,KC_i\), the genera of \(C_i\), and the intersection number \(C_1C_2\) are consequently bounded as well. In particular, the first center satisfies the explicit estimate

\[
\boxed{JC_1\le h+2\max(h,g)-1.}
\tag{4}
\]

When \(h,g\le64\), this gives \(JC_1\le191\). The proof below establishes a uniform bound for the remaining data by excluding every unbounded sequence; it does not assign a numerical value to the bound in (3).

## Coefficient normalization

Set

\[
t=JK,\qquad d=JC_1,\qquad c=C_1^2.
\]

Substituting (1) into the common restriction equation gives

\[
(a-b_2)J-(b_1-b_2)C_1=(a_2+b_2)K.
\]

Put

\[
\delta=b_1-b_2>0,
\qquad
x=\frac{a-b_2}{\delta},
\qquad
y=\frac{a_2+b_2}{\delta},
\qquad
z=\frac{b_2}{\delta}.
\]

Then

\[
C_1=xJ-yK,
\qquad
C_2=(1-x)J+(1+y)K,
\qquad
0<z<y.
\tag{5}
\]

Pairing the first equation with \(J\) gives

\[
d=hx-ty>0,
\tag{6}
\]

so \(x>0\). Replacing \(L\) by the positive scalar multiple \(L/\delta\), its coefficients become

\[
L=(x+z)\pi^*J-(1+z)E_1-zE_2,
\qquad
L|_S=(y-z)K.
\tag{7}
\]

The ample classes \(J,K\) are independent. Otherwise (1) and (2), together with independence of \(C_1,C_2\), would force \(b_1=b_2\). The Hodge index theorem therefore gives

\[
t^2>hg.
\tag{8}
\]

Since \(y>0\), equation (5) also makes \(J,C_1\) independent. Thus

\[
\Delta:=d^2-hc>0.
\tag{9}
\]

## Bound for the first center

Equation (6) gives \(y<hx/t\). Positivity of \(KC_2\), using (5), gives

\[
t(1-x)+g(1+y)>0.
\]

Combining the two inequalities and using (8),

\[
0<x<\frac{t(t+g)}{t^2-hg}.
\tag{10}
\]

Let \(M=\max(h,g)\). If \(t\le2M\), positivity of \(JC_2=h+t-d\) gives

\[
d<h+t\le h+2M.
\]

If \(t>2M\), then

\[
t^2-gt-2hg
\ge t^2-Mt-2M^2
=(t-2M)(t+M)>0.
\]

Consequently the upper bound in (10) is less than two, so

\[
d<hx<2h\le h+2M.
\]

Integrality proves (4). Adjunction on the K3 surface and (9) also give

\[
-2\le c<\frac{d^2}{h},
\qquad c\in2\mathbf Z.
\tag{11}
\]

Therefore \((d,c)\) ranges over a finite set depending only on \(h,g\).

## Two positivity identities

Write \(k=C_1C_2\), \(d_2=JC_2\), and \(c_2=C_2^2\). Equations (5) give

\[
\begin{aligned}
d&=hx-ty,&
d_2&=h+t-d,\\
c&=hx^2-2txy+gy^2,&
c_2&=h(1-x)^2+2t(1-x)(1+y)+g(1+y)^2,\\
k&=hx(1-x)+t\bigl(x(1+y)-y(1-x)\bigr)-gy(1+y).
\end{aligned}
\tag{12}
\]

The pullback \(\pi^*J\) is big and nef, and \(L\) is ample. Hence

\[
L^2\pi^*J>0,
\qquad L^3>0.
\]

The total-transform intersection tensor gives

\[
L^2\pi^*J
=h(x+z)^2-d(1+z)^2-d_2z^2.
\]

Substituting (12) simplifies this to

\[
\boxed{L^2\pi^*J=hx^2-d+t(2yz-z^2)>0.}
\tag{13}
\]

The exact [sequential cubic](k3-sequential-center.md#exact-intersection-tensor), including its intersection correction, is

\[
\begin{aligned}
L^3={}&h(x+z)^3
-3(x+z)\bigl(d(1+z)^2+d_2z^2\bigr)\\
&+(d+c)(1+z)^3+(d_2+c_2)z^3
+kz^2\bigl(3(1+z)-z\bigr).
\end{aligned}
\]

Using (12), this becomes

\[
\boxed{L^3=-(1-x)(hx^2-d)+gy^2(1+y)-g(y-z)^3>0.}
\tag{14}
\]

Both boxed polynomial identities were checked once by exact symbolic expansion. No finite-case enumeration is involved.

## Consequence of an escaping mixed degree

Suppose that \(t\) is unbounded. Pass to a sequence with \(t\to\infty\), and use (4) and (11) to fix \(d,c\). Thus \(\Delta>0\) is fixed as well.

Eliminating \(x\) from (6) and the formula for \(c\) in (12) gives

\[
hc=d^2-(t^2-hg)y^2.
\]

Since \(y>0\),

\[
y=\frac{\sqrt\Delta}{\sqrt{t^2-hg}},
\qquad
x=\frac{d+ty}{h}
\longrightarrow
x_0:=\frac{d+\sqrt\Delta}{h}>0.
\tag{15}
\]

In particular, \(y=O(t^{-1})\), and \(0<z<y\) gives \(z=O(t^{-1})\). Equation (10) implies \(x_0\le1\).

Set \(A=hx^2-d\) and \(A_0=hx_0^2-d\). From (13),

\[
A>-t(2yz-z^2),
\qquad t(2yz-z^2)=O(t^{-1}),
\]

so \(A_0\ge0\). Taking the limit in (14) gives

\[
-(1-x_0)A_0\ge0.
\]

There are only two possibilities:

* If \(x_0<1\), then \(A_0=0\), so \(d=hx_0^2\). The limiting form of (12) gives \(c=2dx_0-hx_0^2=d(2x_0-1)\). Therefore \(x_0=(c+d)/(2d)\) is rational, and \(\sqrt\Delta=hx_0-d\) is rational.
* If \(x_0=1\), equation (15) gives \(\sqrt\Delta=h-d\), an integer.

In both cases \(\Delta\) is a positive integer whose square root is rational. Hence

\[
\boxed{\Delta=s^2\quad\text{for some }s\in\mathbf Z_{>0}.}
\tag{16}
\]

This conclusion uses the actual ample divisor on the final sequential blowup. It does not assume a fixed nef cone, semiampleness of a limiting class, or a classification of pencil limits.

## Integral norm obstruction

The integral class \(K\) lies in the rational span of \(J,C_1\). Put

\[
e=KC_1\in\mathbf Z.
\]

The determinant of the Gram matrix of \(J,C_1,K\) vanishes. Equivalently,

\[
(he-dt)^2-\Delta t^2=-hg\Delta.
\tag{17}
\]

After (16), this factors over the integers:

\[
\boxed{(he-dt-st)(he-dt+st)=-hgs^2.}
\tag{18}
\]

The product is fixed and nonzero, so there are only finitely many ordered integer pairs of factors. Their difference is \(2st\), which permits only finitely many values of \(t\). More explicitly, the factors have opposite signs and positive difference; writing them as \(-p,q\) with \(p,q\in\mathbf Z_{>0}\),

\[
pq=hgs^2,
\qquad
2st=p+q\le hgs^2+1.
\tag{19}
\]

This contradicts \(t\to\infty\), proving (3).

## Remaining numerical datum

Since \(t\) and \(d\) are bounded,

\[
JC_2=h+t-d
\]

is bounded. Hodge index and adjunction bound both \(c_i=C_i^2\), hence both genera. Also

\[
c_1+c_2+2k=(C_1+C_2)^2=h+g+2t,
\]

so

\[
0<k\le\frac{h+g+2t+4}{2}.
\]

Finally, the positive integral degrees \(KC_i\) have bounded sum

\[
KC_1+KC_2=g+t.
\]

Thus the entire weighted center Gram matrix and both polarization-degree lists range over finite sets.

## Unblown opposite block

Suppose the opposite component is an unblown smooth Picard-one Fano \(V_2\), with anticanonical restriction \(J_2\). In the projective, normal-matched, smooth-total-space Picard-one gluing format, normal matching and the common ample restriction give (1)–(2) with \(K=J_2\). Center independence and strict proximity are supplied by the [sequential-center rank and coefficient arguments](k3-sequential-center.md).

The anticanonical squares of both Fano blocks are at most 64. The lemma therefore bounds \(J_1J_2\) and all center data. Writing \(J_i=\iota_iH_i\), it also bounds the K3 gluing graph degree

\[
H_1H_2=\frac{J_1J_2}{\iota_1\iota_2}.
\]

Consequently, in the projective, normal-matched, smooth-total-space semistable Picard-one Calabi–Yau format with two intersecting sequential centers on the first block and an unblown opposite block, only finitely many smoothing deformation classes occur. The bounded center degrees and genera give bounded marked-block families; taking the two relative blowups in their prescribed order accommodates intersecting centers. The bound on \(J_1J_2\) bounds the gluing graph degree. The accepted [finite-type graph and polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph) then supplies the finite-type gluing and smoothing families and the stated deformation finiteness.
