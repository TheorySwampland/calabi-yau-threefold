# A full tangent obstruction along the persistent quadric

## Result

Let \(X\) be a fiber of the three-term continuation in [flag-nonbinomial-continuation.md](flag-nonbinomial-continuation.md), with \(\delta\sigma\ne0\). There is a persistent quadric double locus
\[
Q=\operatorname{Proj}\mathbf k[b,d,v,T]/(bd+\delta\sigma v^2).
\]
Every global first-order projective deformation of \(X\) has zero generic smoothing coefficient along \(Q\). The proof allows arbitrary simultaneous changes to every equation, including every exterior equation. It therefore goes beyond the coefficient-format obstruction in the preceding note.

More precisely, if \(R\) is the homogeneous coordinate ring of \(X\), \(I\) its homogeneous ideal, and \(\phi:I\to R\) any module homomorphism, then
\[
\phi(ac)|_Q\in (vT^2)\subset
\mathbf k[b,d,v,T]/(bd+\delta\sigma v^2).
\tag{1}
\]
Consequently every homogeneous map of degree at most zero has zero restriction in (1). Degree \(+1\), with the necessary candidate \(ac\mapsto vT^2\), is the first degree not excluded by this argument. No compatible map of that degree is constructed here.

This is a tangent obstruction. It does not exclude a smoothing parameter whose first nonzero image occurs at higher parameter order, after other deformations have changed the fiber.

## Fiber and double locus

Use
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,\quad
c=a_7,\quad d=b_{22},\quad x=b_2,\quad y=a_2,
\]
with preparation vertices \(p,q\) and recurrence vertex \(T\). Set \(k=\delta\sigma\). The changed equations are
\[
\begin{aligned}
ab&=(u-kv)p,&pd&=va,\\
cd&=-(\rho u+\sigma v)q,&bq&=\delta vc,\\
bd&=-kv^2,&Tx&=up,&Ty&=va.
\end{aligned}
\tag{2}
\]
All other old nonedges remain zero. In particular \(ac,pc,aq,pq,uv,uy,vx\) remain zero. The flatness and Cohen–Macaulay properties of the full ring were proved in the preceding note; they are not recalculated here.

Setting every coordinate except \(b,d,v,T\) equal to zero in the full ideal leaves exactly \(bd+kv^2\). This proves that \(Q\) is a closed subscheme of the full fiber. Since \(k\ne0\), its coordinate ring
\[
A=\mathbf k[b,d,v,T]/(bd+kv^2)
\tag{3}
\]
is a domain. The surface \(Q\) is a quadric cone, with vertex \(P_T\).

On \(vT\ne0\), the full fiber has the exact affine-cone localization
\[
R[(vT)^{-1}]
\cong
\mathbf k[v^{\pm1},b^{\pm1},T^{\pm1},a,c]/(ac).
\tag{4}
\]
Indeed, \(u=0\) follows from \(uv=0\), and \(bd=-kv^2\) makes \(b,d\) units. The remaining displayed coordinates become
\[
d=-kv^2/b,\qquad p=-ab/(kv),\qquad
q=\delta vc/b,\qquad x=0,\qquad y=va/T.
\tag{5}
\]
The recurrence vertex kills every other exterior coordinate. Substitution into the full generator set leaves exactly \(ac=0\); for example \(aq,pc,cy\) become unit multiples of \(ac\). Thus \(Q\) is an ordinary double locus on this dense open subset. The value \(\phi(ac)|_Q\), up to an invertible factor, is the intrinsic first-order smoothing coefficient there. Coordinate changes contribute multiples of \(a\) or \(c\) and have zero restriction to \(Q\).

## Exterior surface

Choose the untouched vertex
\[
w=a_4.
\]
The three products
\[
pw=0,\qquad cy=0,\qquad cw=0
\tag{6}
\]
are unchanged nonedge equations. Here \(p\) has no edge to \(a_4\), while \(a_7\) has no edge to either \(a_2\) or \(a_4\).

There is a second closed subscheme of the full fiber,
\[
B=\operatorname{Proj}\mathbf k[b,d,v,w]/(bd+kv^2),
\tag{7}
\]
obtained by setting every other coordinate, including \(T\), equal to zero. The remaining pairs \(vb,vd,vw,bw,dw\) are old edges, so the only remaining equation is the displayed quadric. Its coordinate ring is again a domain. The intersection is the conic
\[
C=Q\cap B
=\operatorname{Proj}\mathbf k[b,d,v]/(bd+kv^2),
\tag{8}
\]
given by \(T=0\) in \(Q\) and \(w=0\) in \(B\). The surface \(B\) need not be a whole irreducible component; its being an actual closed subscheme with a domain coordinate ring is all the proof uses.

## Syzygy proof

Let \(\phi:I\to R\) be arbitrary. Write
\[
M=\phi(ac)|_Q,\qquad P=\phi(pc)|_Q,\qquad
N=\phi(aq)|_Q.
\]
No restriction is placed on its values on any other generator. Put
\[
G=ab-up+kvp,\qquad F=cd+\rho uq+\sigma vq,
\qquad L_0=Ty-va.
\]
The following are exact polynomial syzygies:
\[
\begin{aligned}
b(ac)-cG-(u-kv)(pc)&=0,\\
d(ac)-aF+(\rho u+\sigma v)(aq)&=0.
\end{aligned}
\tag{9}
\]
Apply \(\phi\), then restrict to \(Q\). This gives
\[
bM+kvP=0,\qquad dM+\sigma vN=0.
\tag{10}
\]
In \(A/(v)=\mathbf k[b,d,T]/(bd)\), both \(b\) and \(d\) annihilate the image of \(M\). Their annihilators are respectively \((d)\) and \((b)\), whose intersection is zero. Therefore \(M=vH\) for some \(H\in A\), and (10), using that \(v\) is a nonzerodivisor, yields
\[
P=-bH/k,\qquad N=-dH/\sigma.
\tag{11}
\]

Next apply \(\phi\) to the unchanged exterior syzygy
\[
w(pc)-c(pw)=0.
\tag{12}
\]
On \(B\), the coordinate \(c\) is zero, while \(w\) is a nonzerodivisor. Hence \(\phi(pc)|_B=0\). Restrict further to \(C\) and use (11). Since \(b\) is a nonzerodivisor in the conic coordinate ring, \(H|_C=0\). Thus
\[
H=TH_1,\qquad M=vTH_1.
\tag{13}
\]

The rolling equation supplies another exact syzygy,
\[
cL_0-T(cy)+v(ac)=0.
\tag{14}
\]
Restriction of its image under \(\phi\) to \(Q\), followed by cancellation of \(T\) in the domain \(A\), gives
\[
\phi(cy)|_Q=v^2H_1.
\tag{15}
\]
Finally use
\[
w(cy)-y(cw)=0.
\tag{16}
\]
On \(B\), \(y=0\), so (16) forces \(\phi(cy)|_B=0\). Its restriction to \(C\), together with (15), gives \(v^2H_1|_C=0\). The conic coordinate ring is a domain, so \(H_1|_C=0\). Therefore \(H_1=TH_2\), and
\[
M=vT^2H_2.
\tag{17}
\]
This proves (1). If \(\phi\) has homogeneous degree \(e\), then \(H_2\) has degree \(e-1\). For \(e\le0\), the nonnegative grading of \(A\) forces \(H_2=0\).

## Projective scope

The degree-zero conclusion covers arbitrary embedded first-order projective deformations, rather than only deformations retaining the initial ideal or equations (2). It also covers abstract first-order projective deformations of this fiber. The homogeneous ring is Cohen–Macaulay of dimension four, so
\[
H^1(X,\mathcal O_X(m))=H^2(X,\mathcal O_X(m))=0
\]
for every integer \(m\). In particular \(\mathcal O_X(1)\) extends to an arbitrary first-order deformation because its obstruction lies in \(H^2(\mathcal O_X)\), and its coordinate sections lift because \(H^1(\mathcal O_X(1))=0\). The resulting first-order embedding into the same projective space is described by a degree-zero ideal homomorphism. Equivalently, the restricted Euler sequence gives \(H^1(T_{\mathbf P^N}|_X)=0\) for the given ambient projective space.

The result is uniform in \(\rho\) and requires only \(\delta\sigma\ne0\). It prevents a first-order merger of the two branches visible in (4). It does not prove that all formal deformations preserve those branches, does not exclude higher-order appearance of a smoothing coefficient, and does not settle smoothability of the full threefold. No tangent enumeration or computer-algebra calculation is used.
