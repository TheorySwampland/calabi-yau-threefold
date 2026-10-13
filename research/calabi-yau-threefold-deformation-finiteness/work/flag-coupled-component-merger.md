# A global component merger detected by the obstruction module

Date: 2026-10-14. Status: exact global first-order restriction map and an exact projective two-parameter family at the integrated fiber \(t=1\). One parameter merges two plane components into a quadric cone. The completed germ on \(b=1\) remains unchanged in this family, so it is not an integral smoothing.

## Result

Retain \(R=S/I\), the component \(D\cong\mathbf P^3\), and \(M=\mathbf k[b,c,x,E]\) from the [component obstruction calculation](flag-coupled-component-obstruction.md). The full degree-zero global restriction map has rank one:
\[
\operatorname{Hom}_S(I,R)_0
\longrightarrow\operatorname{Ext}^2_R(M,M)_0\cong\mathbf k^{12}.
\tag{1}
\]
Its image is the class represented by
\[
F_{bz_0}\longmapsto Ex,
\qquad F_g\longmapsto0\quad(g\ne bz_0).
\tag{2}
\]
It has residual character
\[
w=(-1,1,-1,0,1)
\tag{3}
\]
in the lattice ordered as \((u,E,z_0,z_{18},p)\). Thus this plane component fails to lift along a genuine global deformation, already at first order. This failure occurs at its boundary \(b=0\).

An explicit tangent reaching (2), with the opposite choice of scalar, is
\[
\phi(F_{dz_0})=C(b-v),\qquad
\phi(F_{bz_0})=bC-xE,\qquad
\phi(F_{vz_0})=bC,
\tag{4}
\]
with every other value zero. It integrates with no higher correction: replace just these three original zero-product equations by
\[
dz_0=sC(b-v),\qquad
bz_0=s(bC-xE),\qquad
vz_0=sbC.
\tag{5}
\]
All other quadrics of the full projective ring remain the integrated \(t=1\) equations. Here \(z_0=b_3\) is the first long-path coordinate; it is not the coordinate numerically indexed zero in the certificate.

## Targeted global calculation

The twelve target characters are one-dimensional and pairwise distinct. Restriction to \(D\) preserves the residual grading, since \(u=b\) and \(A=x\) identify coordinates of equal character. It is therefore sufficient to solve the full global Hom systems in precisely these twelve characters. No other global tangent character can contribute to (1).

For each such system, the [certificate](flag-coupled-component-image-calculation.py) restricts every Hom basis vector to \(D\) and reduces it modulo the 120-dimensional space of linear motions of the component. This is exactly the quotient presentation of \(\operatorname{Ext}^2_R(M,M)_0\) proved in the preceding note.

| Character | Global Hom dimension | Ambient derivation rank | Global \(T^1\) dimension | Restriction rank |
| --- | ---: | ---: | ---: | ---: |
| \((-1,0,-1,0,2)\) | 0 | 0 | 0 | 0 |
| \((-1,0,0,0,1)\) | 45 | 37 | 8 | 0 |
| \((-1,1,-1,0,1)\) | 3 | 1 | 2 | 1 |
| \((-1,1,0,0,0)\) | 13 | 10 | 3 | 0 |
| \((-1,2,-1,0,0)\) | 0 | 0 | 0 | 0 |
| \((0,0,0,0,0)\) | 75 | 71 | 4 | 0 |
| \((0,1,0,0,-1)\) | 5 | 5 | 0 | 0 |
| \((1,0,-1,0,0)\) | 22 | 22 | 0 | 0 |
| \((1,0,0,0,-1)\) | 41 | 37 | 4 | 0 |
| \((1,1,-1,0,-1)\) | 0 | 0 | 0 | 0 |
| \((2,0,0,0,-2)\) | 11 | 11 | 0 | 0 |
| \((3,0,-1,0,-2)\) | 0 | 0 | 0 | 0 |

All arithmetic is over \(\mathbf Q\). The certificate records a global source representative and its restricted quotient representative in `temp/section-ring/coupled-component-image.json`.

## Exact family and component

The new tails in (5) strictly decrease the existing monomial weights. Reducing all 6821 shared-factor S-pairs over \(\mathbf Q[s]\) gives zero. The largest parameter exponent encountered in this exact reduction is one. Pairs with coprime heads satisfy the product criterion. Thus the same monic initial ideal and standard monomial basis work over \(\mathbf Q[s]\), proving flatness of the entire projective family.

Inside this family, impose
\[
u=b,\quad A=x,\quad
a=y=B=C=v=d=p=q=T=z_1=\cdots=z_{18}=0.
\tag{6}
\]
Substituting (6) in every global equation leaves exactly
\[
bz_0+sxE=0
\tag{7}
\]
in \(\mathbf k[s,b,c,x,E,z_0]\). This equality of restricted ideals is also checked by the certificate.

For \(s\ne0\), (7) is an integral rank-four quadric threefold in \(\mathbf P^4\), with vertex the point where only \(c\) is nonzero. Its dimension equals that of the projective fiber, so it is an irreducible component. At \(s=0\), it is the union of the two plane components
\[
D=V(z_0),\qquad D'=V(b)
\]
inside the linear space (6). They meet along the plane \(b=z_0=0\). The nonzero class (2) therefore records an actual merger across the \(b=0\) boundary.

## Unchanged chart

On \(b\ne0\), all long-path coordinates \(z_i\), \(i\ge1\), still vanish because their equations \(bz_i=0\) are unchanged. Equation (5) eliminates the remaining coordinate as
\[
z_0=s\left(C-\frac{xE}{b}\right).
\tag{8}
\]
The other equations involving \(z_0\) add no new condition to the old retained-coordinate ring. For example, its unchanged equations include
\[
AE=(b-v)C+xE,\qquad
vx=\tfrac12pT-bA+bx,\qquad
Ep=ET=CT=Cq=0.
\]
They give
\[
\frac{vEx}{b}=-(b-v)C,
\]
so the new \(vz_0\) equation follows after (8). Similarly, using
\[
bd=T^2-v^2+bv,\qquad xd=aT+Av,\qquad Ea=0
\]
reduces the new \(dz_0\) equation to the same identity. The unchanged products with \(p,T,q\) vanish because \(xq=uT\); all relations involving the remaining long-path coordinates vanish after their elimination.

The certificate additionally substitutes (8) and \(z_i=0\) for \(i\ge1\) in all 329 equations, clears \(b^2\), and checks every resulting polynomial by exact central normal-form reduction. Thus the entire \(b\ne0\) chart is isomorphic to its original integrated chart over \(\mathbf Q[s]\). In particular its specified completed germ remains
\[
\mathbf k[[c,W,E,v,x]]/(cW,E(W+vx)),
\tag{9}
\]
with its five branches. The new projective merger does not smooth this germ.

## Full character slice and opposite direction

The character (3) has two quotient-tangent basis vectors. In addition to (4), a second vector is
\[
\psi(F_{dz_i})=Cz_{i+1}\qquad(1\le i\le17),
\tag{10}
\]
with all other values zero. The two-parameter pencil with tails \(s\phi+r\psi\) is exactly flat, as proved in the [character-slice note](flag-coupled-component-character.md) and its [combined certificate](flag-coupled-component-character-calculation.py). There are no quadratic tail slots of character \(2w\), and the character bound makes the quadratic and cubic S-pair tests exhaustive for this slice. Both parameters leave the \(b\ne0\) chart unchanged, since every \(z_i\) appearing in (10) vanishes there.

At the opposite character \(-w\), there are two further quotient-tangent classes:
\[
\begin{array}{ll}
\theta_0(F_{aE})=uz_0,&\theta_0(F_{uE})=cz_0,\\
\theta_1(F_{BE})=Cz_0.&
\end{array}
\tag{11}
\]
All four mixed pairs \(\phi\theta_0,\phi\theta_1,\psi\theta_0,\psi\theta_1\) lift to second order. The first needs a 29-term zero-character companion; the second has the single companion \(F_{AC}\mapsto Cx\); the last two have zero mixed residual. These calculations establish no all-order integration of the four-parameter problem.

There is nevertheless an all-order nonsmoothing result for this entire selected sector. Take the exterior cocharacter
\[
\lambda=(0,1,1,0,0).
\]
It pairs to zero with both \(w\) and \(-w\), gives weight one to the local coordinate \(E\), and gives weight zero to the other four coordinates in (9). Thus any flat equivariant formal deformation over a complete noetherian base topologically generated by these four tangent parameters satisfies the hypotheses of the [mixed weight barrier](flag-coupled-mixed-weight-barrier.md). Its local equations have the form
\[
(F,EH),
\]
and \(V(F,E,H)\) is a faithfully flat singular intersection over the base. Every formal parameter branch remains singular. This assertion requires the stated all-order base-generation condition; it does not apply merely because the first derivative of an arbitrary family lies in the four-dimensional sector.

The plane component is therefore too small to persist through every global deformation, while this particular merger sector still cannot remove the singular germ.
