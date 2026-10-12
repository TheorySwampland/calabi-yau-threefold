# The degree-ten component of the Tp fiber

## Result

Normalize the nonzero \(Tp\) parameter in [flag-nonbinomial-direction.md](flag-nonbinomial-direction.md) to one. The full projective threefold has exactly

\[
186\text{ coordinate }\mathbf P^3\text{ components},\qquad
1\text{ rank-three quadric component},\qquad
1\text{ integral toric component of degree }10.
\tag{1}
\]

This identifies the larger component produced by that partial merger. A correction \(ac=u\ell\) supported on distant polygon variables can merge exterior planes while leaving the degree-ten component present. The calculation below does not give an integral full fiber or a smoothing.

## Restricted ring

Use

\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,\quad
d=b_{22},\quad x=b_2,\quad y=a_2,
\]

with preparation vertex \(p\) and final stellar vertex \(T\). The full fiber has the nine changed equations

\[
\begin{gathered}
ab=up,\quad pd=va,\quad Tx=up,\quad Ty=va,\\
uv=Tp,\quad uy=ap,\quad vx=p^2,\quad bd=Tp,\quad dx=ap,
\end{gathered}
\tag{2}
\]

and all other nonfaces of \(\Delta_{30}\) unchanged. Setting every variable outside \(\{a,p,u,v,T,b,d,x,y\}\) to zero leaves precisely (2). Write \(I\) for this ideal in the polynomial ring \(R\) on these nine variables.

The preceding monic Gröbner basis restricts to this ring: every nonzero tail is still supported on the nine retained variables. Its squarefree initial ideal consists of the nine left-hand quadratic nonfaces in (2). The corresponding nine-vertex complex has

\[
f=(9,27,32,13),\qquad h=(1,5,6,1,0).
\]

Thus \(R/I\) is reduced and has Hilbert series

\[
\operatorname{Hilb}_{R/I}(z)
=\frac{1+5z+6z^2+z^3}{(1-z)^4}.
\tag{3}
\]

It is not prime. Its dense torus closure has two additional relations:

\[
aT=ud,\qquad by=p^2.
\tag{4}
\]

## Exact decomposition

An exact rational-coefficient saturation and minimal-prime calculation gives

\[
I=J\cap Q\cap P,
\tag{5}
\]

where

\[
\begin{aligned}
J&=I+(aT-ud,\;by-p^2),\\
Q&=(d,T,u,a,\;p^2-vx),\\
P&=(y,x,b,v,p).
\end{aligned}
\tag{6}
\]

Here \(J\) is the saturation of \(I\) by the product of its nine variables. To see that it is prime over \(\mathbf C\), localize (2) at that product. All coordinates are determined by the four independent invertible coordinates \(a,p,u,v\):

\[
b=\frac{up}{a},\qquad d=\frac{va}{p},\qquad
T=\frac{uv}{p},\qquad x=\frac{p^2}{v},\qquad
y=\frac{ap}{u}.
\tag{7}
\]

This is a four-dimensional torus. Its closure is irreducible and its kernel is the saturated monomial-map ideal. The exact calculation identifies that kernel with \(J\) in (6); it does not infer primeness from a Hilbert series.

The calculation gives

\[
\operatorname{Hilb}_{R/J}(z)
=\frac{1+5z+4z^2}{(1-z)^4}.
\tag{8}
\]

Hence \(Z=\operatorname{Proj}(R/J)\) is the degree-ten component. The ideal \(Q\) defines the irreducible rank-three quadric \(p^2=vx\) in \(\mathbf P^4_{p,v,x,b,y}\), and \(P\) defines \(\mathbf P^3_{a,u,T,d}\). Their degrees add to \(10+2+1=13\), as required by (3).

The symbolic calculation is retained in [flag-tp-component-calculation.m2](flag-tp-component-calculation.m2). The discovery used two bounded Macaulay2 calls, each finishing in less than \(0.6\) seconds with a \(15\)-second limit. The second computed the saturation Hilbert series and the complete minimal-prime list over \(\mathbf Q\). The durable script was promoted without rerunning it; no earlier tangent enumeration was repeated.

## Full fiber

Every right-hand monomial in (2) is supported either at \(p\) or on the edge \(\{v,a\}\). A coordinate facet survives exactly when it contains neither \(p\) nor this edge: a facet containing \(p\) fails \(vx=p^2\), while one containing \(\{v,a\}\) fails \(pd=va\).

The star of \(p\) has ten tetrahedra, the star of \(\{v,a\}\) has four, and their intersection has two. Directly applying the two preparatory subdivisions and the first distinguished-edge subdivision gives these counts. Therefore exactly

\[
198-(10+4-2)=186
\tag{9}
\]

coordinate facets remain. The component \(P\) in (6) is already one of them. Both \(Z\) and \(Q\) are subschemes of the full fiber, obtained by setting all outside coordinates to zero.

The full fiber is reduced and Cohen–Macaulay by its squarefree Cohen–Macaulay initial sphere. It is pure of projective dimension three. The components displayed above have total degree

\[
186+10+2=198.
\tag{10}
\]

This exhausts the degree, proving (1).

## Persistent open part

The open set \(ap\ne0\) of the affine cone is exactly the torus (7); projectivization removes one diagonal scaling. Indeed, \(p\) kills every outside variable; the relations \(uy=ap\), \(vx=p^2\), and the remaining equations then make all nine retained coordinates invertible. The smaller condition \(p\ne0\) alone does not isolate \(Z\), since the quadric \(Q\) also meets that open set.

Let \(c=a_7\), and let \(\ell\) be a linear combination of \(b_j\) for \(3\le j\le20\). The products \(pc\) and \(pb_j\) remain nonfaces. If a further family changes only \(ac=0\) to \(ac=u\ell\), all these variables still vanish on (7), and its equations remain unchanged. Consequently its closure \(Z\) persists as a full component. The exact family and its exterior component count are proved in [flag-exterior-opening.md](flag-exterior-opening.md); another deformation is still needed to reach an integral threefold.
