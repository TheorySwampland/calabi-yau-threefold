# An exact smoothing of the coupled local chart

## Result

Let
\[
R=\frac{\mathbf k[p,c,v,x,Y,A,E]}
{(pv-cY^2,\;vx-cpY,\;c(xY-p^2),\;pA,\;pE,\;cA,\;YE)}.
\tag{1}
\]
This entire affine threefold has an explicit flat smoothing whose nonzero fiber is an open subset of affine three-space. The construction deforms the exterior attachment equations together with the central determinantal equations.

The ring occurs in the full coupled \(b=1\) chart, on \(\delta=pc-v+s\ne0\), with the coupling parameter \(s\ne0\), after the local contraction of the \(A\)-path. The substitutions there are \(Y=y/\delta\) and \(T=cY\). Thus the geometric chart is a localization of (1), and the smoothing below localizes with it. The global coupled family and the earlier exterior contraction are recorded in [flag-resonant-scroll-continuation.md](flag-resonant-scroll-continuation.md).

The smoothing also lifts through the local exterior contraction: the full nine-variable coupled chart has an explicit flat smoothing, given below. It does not supply a compatible deformation of the full projective threefold.

## Formula

Over \(\mathbf k[t]\), set
\[
\begin{aligned}
f_1&=pv-cY^2,&
f_2&=vx-cpY+tA,&
f_3&=cxY-cp^2+t^3,\\
f_4&=pA-t^2Y,&
f_5&=pE+ctY,&
f_6&=cA+tE,&
f_7&=YE+tv.
\end{aligned}
\tag{2}
\]
The family is
\[
\mathcal R=\mathbf k[t,p,c,v,x,Y,A,E]/(f_1,\ldots,f_7).
\tag{3}
\]
Its special fiber at \(t=0\) is exactly (1).

A Kustin–Miller presentation explains the compatible companion terms. Put
\[
M_t=\begin{pmatrix}
c&t&0&0\\
0&Y&t&0\\
t&0&x&-Y
\end{pmatrix},
\qquad
u=\begin{pmatrix}A\\E\\v\\cp\end{pmatrix}.
\tag{4}
\]
If \(\Delta_j=(-1)^{j+1}\det(M_t\text{ with column }j\text{ omitted})\), the equations \(M_tu=0\) and \(pu+\Delta=0\) are precisely the seven equations in (2), with the last sign reversed. The direct flatness proof below does not require any general exactness theorem for this format.

## Flatness proof

Give \((p,c,v,x,Y,A,E)\) the positive weights
\[
(2,1,2,4,1,2,2)
\tag{5}
\]
and regard \(t\) as a coefficient. Refine the weight comparison by any monomial order. The seven leading monomials are
\[
pv,\quad vx,\quad cxY,\quad pA,\quad pE,\quad cA,\quad YE.
\tag{6}
\]
There are nine pairs with noncoprime leading monomials. Their standard representations are
\[
\begin{aligned}
xf_1-pf_2&=-Yf_3-tf_4,\\
Af_1-vf_4&=-Y^2f_6+tYf_7,\\
Ef_1-vf_5&=-cYf_7,\\
cYf_2-vf_3&=cp f_1+tYf_6-t^2f_7,\\
Af_3-xYf_6&=-cp f_4-tx f_7+t^2f_2,\\
Ef_3-cx f_7&=-cp f_5-ct f_2+t^2f_6,\\
Ef_4-Af_5&=-tYf_6,\\
cf_4-pf_6&=-tf_5,\\
Yf_5-pf_7&=-tf_1.
\end{aligned}
\tag{7}
\]
In every row, the leading monomial of every summand on the right has strictly smaller weight than the least common multiple on the left. Every other pair satisfies the coprime criterion. Therefore (2) is a monic Gröbner basis over \(\mathbf Z[t]\).

The monomials avoiding (6) consequently form a basis over \(\mathbf Z[t]\). In particular, (3) is free, hence flat, over \(\mathbf k[t]\) in every characteristic. This proves flatness of the whole affine family, not only of its local or formal completion.

## Smooth nonzero fiber

Work over \(\mathbf k[t,t^{-1}]\). If \(p=0\), equation \(f_4=0\) gives \(Y=0\), and then \(f_3=0\) gives \(t^3=0\). Thus \(p\) is a unit. Similarly \(c\) is a unit by \(f_3=0\).

Write \(D=p^2-xY\). The equations give
\[
c=\frac{t^3}{D},\qquad
A=\frac{t^2Y}{p},\qquad
E=-\frac{ctY}{p},\qquad
v=\frac{cY^2}{p}.
\tag{8}
\]
Here \(D\) is a unit because \(cD=t^3\). Conversely, substitution of (8) satisfies every equation in (2). Hence
\[
\mathcal R[t^{-1}]
\cong
\mathbf k[t,t^{-1},p,p^{-1},x,Y,(p^2-xY)^{-1}].
\tag{9}
\]
Every nonzero fiber is therefore smooth, integral, and of dimension three.

For the actual coupled chart, also invert \(\delta=pc-v+s\). Equation (8) identifies it with
\[
\delta=s+\frac{t^3(p^2-Y^2)}{p(p^2-xY)}.
\tag{10}
\]
Its nonvanishing defines another open subset of (9). This open subset is nonempty, for example at \(p=Y=1,x=0\), where \(\delta=s\ne0\).

## Lift through the exterior contraction

Before the local contraction, the affine ring is
\[
R_{\mathrm{path}}
=\frac{\mathbf k[p,c,v,x,Y,A,B,C,E]}{J},
\tag{11}
\]
where
\[
\begin{aligned}
J=(&pv-cY^2,\ vx-cpY,\ c(xY-p^2),\\
&pA,pB,pC,pE,\ cA,cB,cC,\ YB,YC,YE,\\
&AC,AE,BE).
\end{aligned}
\tag{12}
\]
The contraction alone replaces the last three products by
\[
AC=hB,\qquad AE=h^2C,\qquad BE=hC^2.
\tag{13}
\]
For \(h\ne0\), it eliminates \(C=AE/h^2\) and \(B=A^2E/h^3\), giving (1).

To smooth (11) directly, couple (13) to (2) with \(t=h^4\), and deform all remaining exterior products by the following sixteen equations:
\[
\begin{gathered}
pv-cY^2,\qquad vx-cpY+h^4A,\qquad cp^2-cxY-h^{12},\\
pA-h^8Y,\qquad pE+ch^4Y,\qquad cA+h^4E,\qquad YE+h^4v,\\
pB+h^9Av,\qquad pC+h^{10}v,\\
cB+h^3CE,\qquad cC+h^2E^2,\\
YB+hA^2v,\qquad YC+h^2Av,\\
AC-hB,\qquad AE-h^2C,\qquad BE-hC^2.
\end{gathered}
\tag{14}
\]
At \(h=0\), the ideal is exactly (12).

These sixteen equations themselves form a monic Gröbner basis when the variable order is
\[
(v,p,c,x,Y,A,B,C,E,h)
\]
and the monomial order compares weights
\[
(4,8,4,12,4,4,9,6,4,0)
\tag{15}
\]
first, then lexicographic order in the displayed variable order. The leading monomials, in the order of (14), are
\[
pv,\ vx,\ cp^2,\ pA,\ pE,\ cA,\ YE,\ pB,\ pC,
\ cB,\ cC,\ YB,\ YC,\ AC,\ AE,\ BE.
\tag{16}
\]
The exact calculation [flag-coupled-local-smoothing-calculation.m2](flag-coupled-local-smoothing-calculation.m2) checks that the computed initial ideal equals the ideal generated by (16) and that every displayed generator is monic. Because division by these monic integral polynomials introduces no denominator, the Gröbner certificate works over \(\mathbf Z[h]\). The standard monomials give a free module over the parameter ring, proving flatness.

For \(h\ne0\), equations (13) eliminate \(B,C\). Every additional equation of (14) then follows from (2) with \(t=h^4\). For example,
\[
pC=\frac{pAE}{h^2}=-h^{10}v,
\qquad
cB=\frac{cA^2E}{h^3}=-h^3CE.
\]
Thus the full nonzero fiber is the same smooth integral open subset of affine three-space as in (9). Inverting \(\delta\) again preserves the smoothing of the actual geometric chart.

Reproduce the new-family certificate with

~~~sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-local-smoothing-calculation.m2
~~~

## Coordinate dependent parameter variant

The three off-diagonal entries of (4) can be independent parameters \(\alpha,\beta,\gamma\). The resulting equations are
\[
\begin{gathered}
pv-cY^2,\quad vx-cpY+\gamma A,\quad cxY-cp^2+\alpha\beta\gamma,\\
pA-\alpha\beta Y,\quad pE+c\beta Y,\quad cA+\alpha E,\quad YE+\beta v.
\end{gathered}
\tag{17}
\]
They are again a monic Gröbner basis under (5), with leading monomials (6), now over \(\mathbf Z[\alpha,\beta,\gamma]\). The calculation script also checks this independent-parameter statement.

Fix \(s\in\mathbf k^*\), put \(\delta=pc-v+s\), and restrict to \(\delta\ne0\). A variant useful for retaining the original coordinate degrees is
\[
\alpha=\epsilon\delta,\qquad \beta=\gamma=\epsilon.
\tag{18}
\]
Because \(\delta\) is a coordinate function, this substitution requires a flatness argument beyond ordinary base change in the parameter space.

First substitute only \(\beta=\gamma=\epsilon\) into the universal family (17), obtaining a ring \(B\) free over \(\mathbf k[\epsilon,\alpha]\). Let \(f=\alpha-\epsilon\delta\). Both \(\epsilon\) on \(B\) and \(\alpha\) on \(B/\epsilon B\) are nonzerodivisors. If \(\epsilon b=fa\), reducing modulo \(\epsilon\) gives \(\alpha\bar a=0\), so \(a=\epsilon a'\). Canceling \(\epsilon\) gives \(b=fa'\). Thus \(\epsilon\) remains a nonzerodivisor on \(B/(f)\), also after inverting \(\delta\). This proves flatness over the local parameter ring at \(\epsilon=0\), and hence formal flatness.

The entire family on this chart is flat, as follows from the explicit nonzero part. When \(\epsilon\ne0\), the equations \(pA=\epsilon^2\delta Y\) and \(c(p^2-xY)=\epsilon^3\delta\) imply that \(p,c\), and \(D=p^2-xY\) are units. Define
\[
K=pD-\epsilon^3(p^2-Y^2).
\tag{19}
\]
Elimination gives
\[
c=\frac{\epsilon^3sp}{K},\qquad
v=\frac{cY^2}{p},\qquad
\delta=\frac{spD}{K},\qquad
A=\frac{\epsilon^2\delta Y}{p},\qquad
E=-\frac{c\epsilon Y}{p}.
\tag{20}
\]
In particular \(K\) is a unit. Conversely, these substitutions satisfy all seven equations. The ring over \(\epsilon\ne0\) is exactly
\[
\mathbf k[\epsilon,\epsilon^{-1},p,p^{-1},x,Y,D^{-1},K^{-1}].
\tag{21}
\]
This is smooth over \(\mathbf k[\epsilon,\epsilon^{-1}]\). It has no torsion over the parameter ring; since \(\epsilon\) was already a nonzerodivisor, the whole ring has no \(\mathbf k[\epsilon]\)-torsion. Flatness follows because \(\mathbf k[\epsilon]\) is a principal ideal domain. Every nonzero fiber is again a smooth integral open subset of affine three-space. The point \(p=Y=1,x=0\) gives \(D=K=1\) and \(\delta=s\), so these open fibers are nonempty.

This variant is established on the contracted chart. Formula (14) is the separate, fully explicit smoothing through the uncontracted path; a globally homogeneous construction still needs compatibility with the other projective charts.

## Scope

The smoothing is affine and is not homogeneous for the original projective grading. The parameter companions \(tA,t^2Y,t^3,ctY,tE,tv\) are what remove the local obstruction to changing only the central determinantal matrix. Formula (14) lifts this construction through the local exterior configuration. Extending it over the other projective charts remains additional work.
