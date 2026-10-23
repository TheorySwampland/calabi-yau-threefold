# Rank-five positive-Jacobian vertex bound

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The ordinary rank-five bound extends to every finite vertex with nonzero Jacobian, with no bound assumed on its thickness. The scope remains a primitive very ample polarization of Picard rank one. The original unrestricted Hodge-sum proposition remains unresolved.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, with $\operatorname{Pic}(X)=\mathbf ZH$ and $H$ primitive and very ample. Suppose a genuine rank-five quadric contains the complete $H$-embedding and has finite vertex scheme $Z$. Assume the differential of its five coordinate sections has positive rank at every point of $Z$. The empty scheme is allowed. Put $d=H^3$ and $c=c_2(X)H$.

At each $p\in Z$, there are completed regular local coordinates and a parameter ideal

$$
R=\mathbf C[[x,y,z]],\qquad B=\mathbf C[[y,z]],\qquad J_p=(a_p,b_p)\subset B
$$

such that the vertex ideal is

$$
\boxed{I_p=(x,J_p^2)=(x,a_p^2,a_pb_p,b_p^2).}
\tag{1}
$$

Let

$$
T=\sum_{p\in Z}\ell(B/J_p).
$$

Projection from the vertex is dominant onto a smooth quadric threefold $Q^3$. If its degree is $e$, then

$$
\boxed{e\ge2,\qquad d=4T+2e.}
\tag{2}
$$

If $c\ge2d$, then

$$
\boxed{T+e\le24,\qquad T\le22,\qquad d\le92.}
\tag{3}
$$

In particular the entire vertex scheme has length $3T\le66$, and total Hilbert–Samuel multiplicity $4T\le88$. Its support has at most twenty-two points. When $Z=\varnothing$, the same proof gives $d\le48$.

This extends [the ordinary rank-five theorem](rank-five-ordinary-vertex-bound.md), where every parameter ideal $J_p$ was the maximal ideal and $T$ was the number of support points. The proof uses the integral, possibly singular Serre-curve argument of [the positive-Jacobian spinor theorem](nonzero-jacobian-vertex-spinor-bound.md#integral-serre-curve); smoothness of that curve at a thick vertex is not assumed.

## Local parameter-square form

The five-coordinate evaluation differential has isotropic image for a nondegenerate rank-five quadratic form, so its rank is at most two. Rank two would make the vertex ideal a smooth-curve ideal: write the relation as $u_1v_1+u_2v_2+w^2=0$ with $u_1,u_2$ independent parameters. Modulo $(u_1,u_2)$, the regular quotient is reduced and hence $w\in(u_1,u_2)$. The Koszul relation then puts $v_1,v_2$ in the same ideal. This contradicts finite support. The differential therefore has rank exactly one.

Choose its nonzero isotropic coordinate as the regular parameter $x$. The quadric relation has the form

$$
xv+u^2+st=0.
\tag{4}
$$

Modulo $x$, unique factorization in $B$ gives, up to units and signs,

$$
\bar u=hab,\qquad \bar s=ha^2,\qquad \bar t=-hb^2,
\tag{5}
$$

where $a,b$ are relatively prime. To see this, divide $\bar s,\bar t$ by their greatest common divisor. Their relatively prime quotients multiply to a square, so both are squares up to units; units have square roots in the completed complex local ring. If one of $\bar s,\bar t$ were zero, equation (4) and its first $x$-coefficient would leave a principal vertex ideal modulo $x$, incompatible with finite support.

Choose lifts of $h,a,b$ in $B\subset R$. The differences between $u,s,t$ and the three expressions in (5) are multiples of $x$. Substituting into (4) shows that $\bar v$ is divisible by $h$ as well. A nonunit $h$ would therefore give a curve in the common zero locus modulo $x$. Hence $h$ is a unit, which can be absorbed into $a,b$.

One may remove the $x$-multiples in $u,s,t$ by completing the square in (4), while adjusting $v$ and fixing $x$. This is an invertible change of the five generators. The relation then forces the adjusted $v$ to vanish. Thus the entire entry ideal is $(x,a^2,ab,b^2)$. Finite support says precisely that $(a,b)$ is a parameter ideal. This proves (1).

Since $J_p$ is a two-generated complete intersection,

$$
\ell(B/J_p^2)=3\ell(B/J_p),\qquad e_B(J_p^2)=4e_B(J_p)=4\ell(B/J_p).
\tag{6}
$$

The first equality follows from $J_p/J_p^2\simeq(B/J_p)^2$. Suspension by $x$ preserves the Hilbert–Samuel multiplicity, giving the asserted length and multiplicity on $X$.

## Projection and the spinor defect

The local ideal in (1) has four minimal generators and analytic spread three. Its blowup has a two-dimensional exceptional fibre, embedded by its fibre cone in a $\mathbf P^3$ inside the projection $\mathbf P^4$. If the global projection image had dimension two, this exceptional image would equal it, forcing a linear relation among the five independent coordinates. Thus the projection image is three-dimensional and equals $Q^3$. For an empty vertex, ampleness gives the same conclusion directly.

Resolve projection by $\pi:Y\to X$ and $f:Y\to Q^3$, and write $M=f^*\mathcal O_{Q^3}(1)$. Three general projection hyperplanes have local contribution $4\ell(B/J_p)$ at $p$, since they form a general reduction of $I_p$. Their residual intersection has length $2e$. Consequently $d=4T+2e$. Degree one would make $X$ birational to the rational threefold $Q^3$, contrary to birational invariance of Kodaira dimension. This proves (2).

Let $S$ be the rank-two spinor on $Q^3$, let $A=f^*S$, and let $E$ be its reflexive extension on $X$. The local module calculation from the ordinary theorem works with the regular sequence $(a,b,x)$ in place of the coordinate sequence. Namely,

$$
E_p\simeq\operatorname{coker}\bigl(R\xrightarrow{(a,b,x)}R^3\bigr).
\tag{7}
$$

Its four canonical spinor sections have evaluation quotient $R/(x,a,b)$, and its first extension module against $R$ is also $R/(x,a,b)$. The two sheaves need not have a chosen global identification, but both have total length $T$. Therefore

$$
0\longrightarrow E^*\longrightarrow\mathcal O_X^4\longrightarrow E\longrightarrow Q\longrightarrow0,
\qquad \ell(Q)=T,
\tag{8}
$$

$$
\det E=H,\qquad c_3(E)=T,\qquad c_2(E)H=d/2,
\qquad \chi(E)=\frac{c-d}{12}+\frac T2.
\tag{9}
$$

For clarity, no assertion that the canonical evaluation image equals $\pi_*A$ is needed. The [zero-Segre extra-section argument](rank-six-complete-base-selection-obstruction.md#an-extra-zero-segre-section-produces-lower-rank) applies to $A$: its determinant is big, its third Segre number is zero, and its dual has no section because $f$ dominates $Q^3$. A fifth section would give a rank-three or rank-four relation in $H^0(Y,M)$, hence in $H^0(X,H)$ after multiplication by the fixed exceptional section. Primitive Picard rank one excludes such a relation. Thus $h^0(Y,A)=4$.

Put $E'=\operatorname{im}(\mathcal O_X^4\to E)$. The inclusions $E'\subset\pi_*A\subset E$ give $h^0(E')=4$ and $H^1(E^*)=0$. If

$$
u=h^0(E)-4,\qquad b=h^1(E),
$$

then cohomology of (8) and Serre duality give

$$
h^2(E)=u,\qquad h^3(E)=0,\qquad \chi(E)=4+2u-b.
\tag{10}
$$

## Integral Serre curve

A general canonical section gives

$$
0\longrightarrow\mathcal O_X\longrightarrow E\longrightarrow I_C(H)\longrightarrow0.
\tag{11}
$$

The curve $C$ is integral and locally a complete intersection. Here is why thickness does not obstruct the argument. On $Y$, a general section of the globally generated $A$ has a smooth nonempty zero curve. The universal spinor sequence gives $H^1(A^*)=0$; moreover $H^1(\mathcal O_Y)=0$ and $H^2(\mathcal O_Y(-M))=0$, the latter by Kawamata–Viehweg vanishing. The Koszul sequence makes this smooth zero curve connected. It meets the locus where $\pi$ is an isomorphism, since a general spinor-zero line on $Q^3$ is not contained in the finitely many exceptional image surfaces. Its image on $X$ therefore has irreducible, generically reduced support.

At a vertex, a general canonical section has a unit coefficient on one of the two free generators in (7). Quotienting by it leaves the ideal generated by two independent general combinations of the regular sequence $(a,b,x)$. This is a regular pair. Hence $C$ is locally a complete intersection, and its irreducible generically reduced support makes it integral. It need not be smooth.

Dualizing (11) gives an effective Cartier divisor $\Delta$ on $C$ with

$$
\deg\Delta=T,\qquad \omega_C\simeq\mathcal O_C(H)(\Delta),\qquad
h^0(C,\mathcal O_C(\Delta))=u+1.
\tag{12}
$$

Locally the section defining $\Delta$ is the remaining member of $(a,b,x)$ after the two curve equations have been chosen. Its zero length is $\ell(R/(a,b,x))$. The final equality follows from (8), (11), global Ext and the vanishings for $-H$, exactly as in the [integral Serre-curve argument](nonzero-jacobian-vertex-spinor-bound.md#integral-serre-curve).

Set

$$
k=\frac{d-2T}{4}=\frac{T+e}{2}.
$$

Equation (9) and Riemann–Roch for $H$ show $k=h^0(H)-\chi(E)\in\mathbf Z$, and (2) makes it positive. For the very ample line bundle $D=\mathcal O_C(H)$, equations (9) and (12) give

$$
\deg D=2k+T,\qquad p_a(C)=k+T+1,\qquad h^0(D)=k+u+1.
\tag{13}
$$

The no-zero-products section inequality on the integral curve first gives $T\ge2u$. If $u>0$ and $T\le3u-1$, set $s=k+u$ and $\alpha=T-2u$. Then $0\le\alpha\le u-1\le s-2$, and $D$ embeds $C$ with degree $2s+\alpha$ in $\mathbf P^s$. Castelnuovo's arithmetic-genus bound gives $p_a(C)\le s+2\alpha+1$, whereas (13) gives $p_a(C)=s+u+\alpha+1>s+2\alpha+1$. Thus

$$
T\ge3u.
\tag{14}
$$

Combining (9), (10), and (14),

$$
\frac{c-d}{12}+\frac T2
=4+2u-b\le4+\frac{2T}{3},
\qquad c\le d+2T+48.
$$

When $c\ge2d$, this says $d\le2T+48$. Using (2) gives $T+e\le24$ and therefore (3).

## Remaining scope

Finite rank-five positive-Jacobian vertices now have bounded total parameter-ideal colength, scheme length and Samuel multiplicity in the stated primitive very ample class. Their arbitrary higher thickness no longer forms a separate residual case. Vertices with zero differential, positive-dimensional vertex schemes, and the existence of a suitable containing quadric remain open interfaces. Extending the very ample Serre-curve argument to a free birational minimum movable polarization requires a separate treatment; it is not included in this theorem.
