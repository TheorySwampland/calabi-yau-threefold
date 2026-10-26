# Exact compensation for a plane germ

Date: 2026-10-27. Status: an exact local calculation for every reduced plane-curve germ pulled back through two opposite coordinates on the ordinary node. It supplies zero-cost divisors with arbitrary plane singularities, nonreduced exceptional normal cones and genuinely higher normal terms. This is a family of actual reduced divisors on the ordinary flop neighborhood; no compact realization with prescribed fixed weights is asserted. The deductions await independent mathematical review.

## Result

Let

\[
Y=\{uz=vw\}\subset\mathbb C^4,
\]

and let \(X\dashrightarrow X^+\) be its two small resolutions, with exceptional curves \(C,C^+\). Let \(h\in\mathbb C\{v,w\}\) be a reduced nonunit plane-curve germ satisfying \(h(0,0)=0\). Let \(E\) and \(E^+\) be the strict transforms of the divisor

\[
\{h(v,w)=0\}\subset Y.
\tag{1}
\]

Set

\[
r=\operatorname{mult}_0h,\qquad
\tau(h)=\dim_{\mathbb C}
\frac{\mathbb C\{v,w\}}{(h,h_v,h_w)},
\tag{2}
\]

\[
\varepsilon_v=
\begin{cases}1,&v\mid h,\\0,&v\nmid h,\end{cases}
\qquad
\varepsilon_w=
\begin{cases}1,&w\mid h,\\0,&w\nmid h.\end{cases}
\tag{3}
\]

Use the central residue multiplicities \(z_-,z_+\), the noncentral contact \(m\), and the cost \(\kappa\) of the [contained-contact identity](general-contained-contact-compensation.md#result). Then

\[
\boxed{
a=b=r,\qquad
z_-=z_+=\tau(h),\qquad
m=2\tau(h)+\varepsilon_v+\varepsilon_w.
}
\tag{4}
\]

Consequently

\[
\boxed{
\kappa=2-\varepsilon_v-\varepsilon_w\ge0.
}
\tag{5}
\]

In particular, \(\kappa=0\) if and only if both coordinate axes are components of the plane germ. Neither homogeneity nor reducedness of the normal cone is required.

## Reducedness and the absolute central residue

The divisor in (1) is reduced at the generic point of every component. For a plane component different from the coordinate axes, its generic point has \(vw\ne0\); the node projection to the \((v,w)\)-plane is then a smooth \(\mathbb C^*\)-bundle. A coordinate-axis component pulls back to two distinct planes, each with multiplicity one, because \(uz=0\) on that axis and the axis occurs with multiplicity one in \(h\). The strict transforms on the smooth small resolutions have the same divisorial multiplicities: the small exceptional loci contain no divisor. A Cartier divisor on a smooth space has no embedded associated component, so these generic multiplicity-one statements imply reducedness. Thus \(E,E^+\) are actual reduced divisors near the whole exceptional curves.

On a standard old chart, the node coordinates are

\[
(u,v,w,z)=(x,tx,y,ty),
\]

so the local equation is

\[
f(t,x,y)=h(tx,y).
\tag{6}
\]

At the generic point of \(C\), the parameter \(t\) is a nonzero element of \(\mathbb C(t)\), and \((v,w)=(tx,y)\) is an invertible change of the two normal coordinates. Hence the center multiplicity is \(a=r\). Its absolute Jacobian ideal is

\[
(f,f_x,f_y,f_t)
=\bigl(h(tx,y),\,t h_v(tx,y),\,h_w(tx,y),\,x h_v(tx,y)\bigr).
\tag{7}
\]

Because \(t\) is a unit, the last generator is redundant, and the length of this quotient is exactly \(\tau(h)\). Thus \(z_-=\tau(h)\). This uses the full ambient Jacobian; the base derivative has been included and explicitly eliminated.

On a standard new chart,

\[
(u,v,w,z)=(x,y,tx,ty),
\]

so the equation is \(h(y,tx)\). The same argument, with the normal coordinates interchanged, gives

\[
b=r,\qquad z_+=\tau(h).
\tag{8}
\]

There is no line-bundle extension issue: both equations are pullbacks of the single holomorphic function in (1). In particular, \(EC=b-a=0\).

## The complete noncentral residue

After shrinking the representative of the plane germ, its only possible singular point is the origin. Cover \(Y\setminus\{0\}\) by the four coordinate charts.

On \(u\ne0\), the coordinates \((u,v,w)\) identify the equation with the product of the plane germ and the \(u\)-direction. Its only singular curve meeting the origin is the \(u\)-axis, and the residue coefficient there is \(\tau(h)\). On \(z\ne0\), the same argument gives the \(z\)-axis with coefficient \(\tau(h)\). When \(h\) is smooth, this coefficient is zero and those axes do not occur in the residue cycle.

It remains to inspect the loci with \(u=z=0\). On \(v\ne0\), use coordinates \((u,z,v)\) and substitute

\[
w=\frac{uz}{v}.
\]

If \(w\nmid h\), the divisor misses the generic point of the \(v\)-axis. If \(w\mid h\), reducedness gives

\[
h(v,w)=w\,g(v,w),\qquad g(v,0)\not\equiv0.
\]

At the generic point of the \(v\)-axis, the factor \(g(v,uz/v)/v\) is a unit. The equation is therefore a unit times \(uz\), and its residue coefficient is one. Thus the \(v\)-axis occurs with coefficient \(\varepsilon_w\). Similarly, the \(w\)-axis occurs with coefficient \(\varepsilon_v\).

These charts exhaust the punctured node. Hence, near the origin, the complete noncentral residue cycle is

\[
Z_{\mathrm{rem}}
=\tau(h)[A_u]+\tau(h)[A_z]
+\varepsilon_w[A_v]+\varepsilon_v[A_w],
\tag{9}
\]

where \(A_u,A_v,A_w,A_z\) denote the strict transforms of the four coordinate axes on either small resolution.

The common blow-up is the blow-up of the vertex of the node, with exceptional quadric \(Q\). The strict transform of each coordinate axis is a radial line meeting \(Q\) transversely at one point. Equivalently, every coordinate axis has order one against the vertex ideal. Therefore (9) gives

\[
m=Q\widetilde Z_{\mathrm{rem}}
=2\tau(h)+\varepsilon_v+\varepsilon_w.
\tag{10}
\]

Combining (8) and (10) with \(a=b\) proves (4) and (5).

## Zero cost with a nonreduced normal cone

For integers \(s\ge2\) and \(N\ge1\), take

\[
h_{s,N}(v,w)
=vw\bigl((v-w)^s-v^{s+N}\bigr).
\tag{11}
\]

The factor in parentheses is reduced: in the coordinates \((v,L=v-w)\), it is \(L^s-v^{s+N}\), whose irreducible factors are distinct in characteristic zero. Neither \(v\) nor \(w\) divides it. Thus (11) is a reduced plane germ, and (1) is a reduced divisor on the actual flop neighborhood. If \(\gcd(s,N)=1\), the factor in parentheses is irreducible.

Its lowest homogeneous term is

\[
vw(v-w)^s.
\tag{12}
\]

On the exceptional quadric, this gives the four coordinate fibers together with \(s\) copies of the \((1,1)\)-curve cut out by \(v-w\). The normal cone is therefore nonreduced. The next term in (11) has normal degree \(s+N+2\), so its distance from the leading normal degree \(s+2\) can be arbitrarily large.

Nevertheless, the exact result gives

\[
a=b=s+2,\qquad
z_-=z_+=\tau(h_{s,N}),\qquad
m=2\tau(h_{s,N})+2,\qquad
\boxed{\kappa=0.}
\tag{13}
\]

More generally, every reduced plane germ \(h=vw\,g\), with \(g\) reduced and divisible by neither coordinate, gives zero cost. Thus zero cost can carry arbitrary plane singularities and genuine higher normal terms. Equality cannot, by itself, force a homogeneous divisor, a reduced exceptional normal cone, or simple normal crossings.
