# Heavy conic obstruction in projective space

Date: 2026-10-14. Status: a complete algebraic exclusion of a heavy rational conic at a normal-orthogonal isotropic nef limit. It applies with arbitrarily many disjoint rational centers, and also with an additional elliptic center on its positive-incidence branch.

## Result

In the projective-space case of [k3-rational-boundary-volume.md](k3-rational-boundary-volume.md), the unique heavy rational center cannot be a conic. The plane containing the conic gives an effective residual curve whose intersection with the proposed nef boundary class is strictly negative.

The initially proposed light-center estimate with factor one is false. A uniform estimate with factor \(2/3\) suffices, and yields an exact positive polynomial identity without a numerical approximation or finite search.

## Setting

Let \(S\subset\mathbf P^3\) be a smooth quartic K3 surface, let \(H\) be its hyperplane class, and set \(J=4H\). The centers are disjoint smooth rational curves \(R_j\). Write

\[
r_j=JR_j=4d_j,\qquad d_j=HR_j\ge1.
\]

At a perpendicular isotropic nef limit, use the notation and equations of [the volume note](k3-rational-boundary-volume.md):

\[
f=J-\sum_jc_jR_j,\qquad
s=\sqrt{1-\lambda}\in(0,1].
\]

There is one heavy coefficient \(c_0>1\); all other coefficients satisfy \(0\le c_j<1\).

Suppose the heavy center is a conic, so \(r_0=8\). Put \(t=c_0-1\). The heavy equation becomes

\[
s^2=\frac{t(3t-1)}{t+5},
\qquad
\frac13<t\le\frac53.
\tag{1}
\]

The range follows from \(0<s\le1\); in particular \(s=1\) occurs only at \(t=5/3\).

For a light rational center, put \(u=1-c\). Then

\[
I=(r+2c)(1-c)=(r+2-2u)u>0,\qquad
s^2\le u\le s.
\tag{2}
\]

The incidence identity is

\[
\sum_{j\ne0}I_j=A,\qquad
A=t(r_0+2+2t)=2t(t+5)>0.
\tag{3}
\]

## Light estimate

For every rational light center, \(r\ge4\), \(0\le c<1\), and \(u\le s\). Therefore

\[
\begin{aligned}
\frac{rc}{I}
&=\frac{r}{r+2c}\frac{1-u}{u}\\
&\ge\frac23\frac{1-s}{s}.
\end{aligned}
\tag{4}
\]

Indeed,

\[
\frac{r}{r+2c}\ge\frac{r}{r+2}\ge\frac23,
\qquad
\frac{1-u}{u}\ge\frac{1-s}{s}.
\]

Since \(d=r/4\), summing (4) and using (3) gives

\[
\boxed{\sum_{j\ne0}d_jc_j\ge
\frac{A(1-s)}{6s}.}
\tag{5}
\]

This bound does not depend on the number or degrees of the light centers.

## Residual plane curve

The smooth conic \(R_0\) lies in a plane. Intersecting that plane with \(S\) gives an effective residual class

\[
G=H-R_0.
\]

Disjointness of the centers gives

\[
\begin{aligned}
fG
&=4H(H-R_0)-c_0R_0(H-R_0)
 -\sum_{j\ne0}c_jR_j(H-R_0)\\
&=8-4c_0-\sum_{j\ne0}d_jc_j\\
&\le4(1-t)-\frac{A(1-s)}{6s}.
\end{aligned}
\tag{6}
\]

Nefness requires \(fG\ge0\). The same requirement holds for a numerical limit on varying quartics: each quartic has its own effective residual plane curve with this fixed numerical class.

If \(1<t\le5/3\), the right side of (6) is strictly negative. At \(t=1\), equation (1) gives \(s^2=1/3\), so its second term is strictly negative. It remains to treat \(1/3<t<1\).

## Positive polynomial

For \(1/3<t<1\), strict negativity in (6) is equivalent to

\[
t(t+5)>s(t^2-7t+12).
\tag{7}
\]

Both sides are positive, since \(t^2-7t+12=(3-t)(4-t)>0\). Squaring (7), substituting (1), and multiplying by the positive factor \((t+5)/t\) reduces it exactly to

\[
Q(t):=t(t+5)^3-(3t-1)(t^2-7t+12)^2>0.
\tag{8}
\]

Expansion and regrouping give the integer-coefficient identity

\[
\begin{aligned}
Q(t)
&=-3t^5+44t^4-218t^3+652t^2-475t+144\\
&=(22t-12)^2+44t^4
  +t(1-t)(53+221t+3t^2+3t^3).
\end{aligned}
\tag{9}
\]

Every term on the last line is nonnegative for \(0\le t\le1\). On the required interval,

\[
Q(t)\ge44t^4\ge\frac{44}{81}>0.
\]

Thus (7) holds, so (6) is strictly negative throughout the full range (1). This contradicts the effectivity of \(G\) and the nefness of \(f\), and excludes the heavy conic.

## Elliptic extension

The same obstruction applies if there is also one disjoint elliptic light center \(E\), on the branch \(p=1-c_E=s>0\). Put \(q=JE=4d_E\). Its incidence and plane cost satisfy

\[
I_E=qs,\qquad
\frac{d_Ec_E}{I_E}=\frac{1-s}{4s}
\ge\frac{1-s}{6s}.
\]

The incidence sum in (3) then includes \(I_E\), while (6) includes the additional term \(-d_Ec_E\). Inequality (5), and hence the entire contradiction, remain valid.

This statement concerns the positive-incidence elliptic branch. No assumption about the negative elliptic branch is made here.

## Failed stronger bound

The proposed inequality

\[
\frac{rc}{I}\ge\frac{1-s}{s}
\]

cannot be used. The exact light-center relation implies

\[
\frac{rc}{I}=\frac{u-s^2}{u^2},
\]

and hence

\[
\frac{rc}{I}-\frac{1-s}{s}
=\frac{(s-u)((1-s)u-s^2)}{su^2}.
\tag{10}
\]

For example, take \(r=4\), \(s=1/2\), and

\[
u=\frac{\sqrt{73}-5}{8}<\frac12.
\]

This satisfies the light equation \(4u^2+5u-3=0\), but

\[
\frac{rc}{I}-1=-\frac{(u-1/2)^2}{u^2}<0.
\]

The value \(s=1/2\) is compatible with the heavy-conic range: equation (1) gives \(t=(5+\sqrt{265})/24\in(1/3,1)\).

The polynomial proposed after that stronger bound was

\[
P(t)=t(t+5)^3-(3t-1)(t^2-3t+8)^2.
\]

Its reduction and positivity are algebraically correct:

\[
P(t)=\frac{(70t-23)^2+1263}{28}
 +20t^4+66t^2(1-t)+3t^2(1-t^3)>0
\]

for \(0\le t\le1\). Its preceding light estimate was the invalid step. The valid weaker estimate (4), together with the positive identity (9), repairs the argument and proves the same geometric exclusion.
