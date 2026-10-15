# Nine components on the actual zero-endpoint chart

Date: 2026-10-16. Status: an exact presentation and prime decomposition of the generic \(z_0\ne0\) chart of the [polynomial departure family](flag-coupled-union-formal-departure.md). This gives at least fourteen global components, explicit persistent singularities, and a specific further compatibility target.

## Exact chart

Work over \(k=\mathbf Q(r,s,t)\), and put \(h=rs\). Set \(z_0=1\). The unchanged monomial equations imply

\[
b=v=d=p=q=T=0.
\]

Write

\[
w=z_1/r,\quad f=x(w-1),\quad L=f+y/2,\quad
D=u+h(w-1),\quad H=u+hw.
\]

The actual equations give \(A=xw\) and the triangular elimination

\[
\begin{aligned}
z_1&=rw,\\
z_i&=r(w-1)H D^{i-2} &&(2\le i\le17),\\
z_{18}&=r(w-1)H D^{16}+strwL.
\end{aligned}
\tag{1}
\]

Equivalently, \(Z_1=z_1-r\) and \(Z_i=z_i-hZ_{i-1}\) satisfy \(Z_i=r(w-1)D^{i-1}\) for \(1\le i\le17\). These expressions come from the actual 55 lift records, not from the shorter proposed scroll matrix.

The chart ring is exactly \(k[u,a,c,x,w,y,B,C,E]/I_h\), where

\[
\begin{aligned}
I_h=(\,&uy,uf,uB,uC,uE,\ aL,aB,aC,aE,\\
&ac-u(u+2hw),\ yB,yC,yE,cy,\ fC,fE,cf,\\
&BE-C^2,cB,cC\,).
\end{aligned}
\tag{2}
\]

The executed finite substitution checks all 329 defining equations of the actual family against (1)–(2). All their images vanish modulo \(I_h\); the triangular equations vanish identically; and the images of the original core equations generate \(I_h\). These statements give both directions of the chart-ring isomorphism. No critical-pair certificate is repeated.

## Nine prime components

The following equality of ideals was computed exactly:

\[
I_h=P_1\cap\cdots\cap P_9.
\tag{3}
\]

| Prime | Generators |
| --- | --- |
| \(P_1\) | \(y,x,B,C,E,\ ac-u(u+2hw)\) |
| \(P_2\) | \(y,w-1,B,C,E,\ ac-u(u+2h)\) |
| \(P_3\) | \(u,c,B,C,E,\ y+2x(w-1)\) |
| \(P_4\) | \(u,a,y,x,B,C\) |
| \(P_5\) | \(u,a,y,w-1,B,C\) |
| \(P_6\) | \(u,a,c,B,C,E\) |
| \(P_7\) | \(u,a,c,y,x,\ BE-C^2\) |
| \(P_8\) | \(u,a,c,y,w-1,\ BE-C^2\) |
| \(P_9\) | \(u,a,c,y,C,E\) |

Each quotient has dimension three. The displayed ideals are distinct and prime: \(P_1\) is a nondegenerate quadric threefold, \(P_2\) is a smooth integral quadric surface times an affine line, \(P_7,P_8\) are quadric cones times affine lines, and the remaining five quotients are affine three-spaces. Thus this chart is reduced and has exactly nine irreducible components.

The component \(P_1\) has one ordinary double point at \(a=c=u=w=0\). The components \(P_7,P_8\) have singular lines \(B=C=E=0\). These component singularities occur within the reducible chart; they are not claimed to be isolated singularities of the entire fiber.

The actual equation \(bz_0=0\) prevents a component meeting \(z_0\ne0\) from also meeting \(b\ne0\). The [constant b-chart](flag-coupled-union-departure-geometry.md) has five distinct components. Since both charts have dimension three, their irreducible components have distinct global closures. Consequently

\[
\boxed{\ \text{the generic projective fiber has at least fourteen irreducible components.}\ }
\tag{4}
\]

This is a lower bound, not a complete global decomposition. The smooth quartic \(S(1,1,2)\) identified in the earlier geometry note meets the b-chart and has \(z_0=0\); it is distinct from all nine components in (3). The previous merger therefore does not combine any of these nine scroll-chart components with that quartic.

## Isotriviality and explicit crossings

After inverting \(r,s\), the coordinate change

\[
U=u/h,\qquad \alpha=a/h,\qquad \gamma=c/h
\tag{5}
\]

leaves \(x,w,y,B,C,E\) unchanged and takes every generator of \(I_h\) to a unit multiple of the corresponding generator of \(I_1\). The parameter \(t\) does not occur in (2); its contribution in (1) is an endpoint graph coordinate. Thus this whole chart is a product over \(\operatorname{Spec}\mathbf Q[r^{\pm1},s^{\pm1},t]\). This local formula agrees with the [torus description](flag-coupled-union-torus-strata.md) of the parameter strata. Reparametrizing the existing three-parameter family cannot smooth its persistent chart singularities.

There are smooth integral opens on individual parts of this chart. On \(ux\ne0\), the equations force \(w=1\) and \(y=B=C=E=0\), leaving

\[
ac=u(u+2h),\qquad u,x\text{ invertible}.
\tag{6}
\]

This is smooth for \(h\ne0\). It gives an explicit smooth integral open in a fiber that is globally reducible.

Two other opens display persistent transverse crossings. If \(x(w-1)L\ne0\), equations (2) eliminate \(u,c,C,E,a\), giving exactly

\[
\frac{k[x,w,y,B,\,1/(x(w-1)L)]}{(yB)}.
\tag{7}
\]

Its two branches are \(P_6,P_9\), with a two-dimensional double locus. If instead \(a(w-1)\ne0\), they eliminate \(B,C,E\), determine \(y=-2x(w-1)\) and \(c=u(u+2hw)/a\), and leave

\[
\frac{k[a^{\pm1},w,(w-1)^{-1},u,x]}{(ux)}.
\tag{8}
\]

Changing one of these products is necessary to smooth its indicated crossing. A direction affecting (7) need not affect (8).

## Restrictions on further smoothing directions

Let \(Q=ac-u(u+2hw)\), and let \(\phi:I_h\to k[u,a,c,x,w,y,B,C,E]/I_h\) be any embedded first-order deformation of the whole chart. The syzygy

\[
BQ-a(cB)+(u+2hw)(uB)=0
\]

restricts on \(P_9\) to

\[
B\phi(Q)+2hw\phi(uB)=0\quad\text{in }k[x,w,B].
\]

Since \(B,w\) are coprime, \(\phi(Q)|_{P_9}\) is divisible by \(w\). In particular its value at the ordinary double point of \(P_1\) vanishes. Thus the constant intrinsic smoothing coefficient of that quadric node cannot occur at first order in a deformation of the entire union.

Likewise, for \(Q_E=BE-C^2\), the syzygy

\[
aQ_E-E(aB)+C(aC)=0
\]

restricts on \(P_3\) to \(a\phi(Q_E)=0\). Hence \(\phi(Q_E)|_{P_3}=0\). Both cone singular lines of \(P_7,P_8\) lie in \(P_3\), so their intrinsic first-order smoothing coefficients vanish as well. These are first-order compatibility restrictions; they do not exclude higher-order changes after other attachment equations move.

The most direct homogeneous candidates are also constrained at the original integrated fiber. The accepted negative-character record gives

\[
[yB\mapsto z_0^2]:\quad (2,-1,2,0,-3),\qquad \dim\operatorname{Hom}=0.
\]

The accepted full-image record gives

\[
[ac\mapsto z_0^2]:\quad(-2,0,2,0,0),\qquad
\dim\operatorname{Hom}=\dim\operatorname{Der}=16,
\]

so the latter character has zero \(T^1\). These are reads of existing exact records, not new scans.

A more concrete target uses the actual accepted negative-character direction

\[
\rho_0:\qquad yB\longmapsto (A-x+y/2)z_0=Lz_0,
\tag{9}
\]

with all other first-order tails zero. On the open (7), its displayed correction becomes the unit \(L\), which would smooth that crossing if it extends compatibly over the current departure directions. The [new exact four-parameter extension](flag-coupled-union-r0-family.md) resolves this compatibility question: adding only this tail is flat and merges the two branches of (7). On (8), however, \(L=0\), so this visible correction does not smooth the other crossing. No claim that \(\rho_0\) alone can eliminate all components follows from its local effect.

## Calculation record

The [portable chart helper](flag-coupled-union-zero-chart-calculation.py) constructs the accepted 55 actual lift records from the frozen closed-form family module and generates a Macaulay2 substitution and ideal-intersection calculation. It neither solves deformation matrices nor repeats the 6821 critical pairs.

~~~sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-zero-chart-calculation.py
M2 --script research/calabi-yau-threefold-deformation-finiteness/temp/section-ring/coupled-union-zero-chart.m2
~~~

The constituent calculation completed with nine prime quotients of dimension three, exact intersection equality, zero residuals for all 329 defining equations, identically zero triangular rows, and exact equality of the core image with (2). Its executed output is retained in <code>temp/section-ring/coupled-union-zero-chart-result.txt</code>. The promoted helper received a syntax check; the calculation was not repeated merely for promotion.
