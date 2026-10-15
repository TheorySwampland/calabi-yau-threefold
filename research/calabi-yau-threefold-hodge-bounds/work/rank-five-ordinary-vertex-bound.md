# Degree bound for an ordinary rank-five vertex intersection

Date: 2026-10-16. Status: new deduction, pending separate independent review. This note handles a specified nonreduced finite vertex intersection. It does not assume that every finite rank-five vertex intersection has this form.

## Result

Let $X\subset\mathbf P^{r-1}$ be a smooth strict complex projective Calabi–Yau threefold in the complete embedding of a primitive very ample divisor $H$, with $\operatorname{Pic}(X)=\mathbf ZH$. Put

$$
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2d+c}{12}.
$$

Suppose a containing quadric $Q$ has rank five, and its vertex meets $X$ in a nonempty finite scheme supported at $N$ points. Assume that at each support point the local ideal of this intersection, in analytic regular parameters $x,y,z$ on $X$, is

$$
I=(z,x^2,xy,y^2).
\tag{1}
$$

Call these ordinary rank-five vertex points for the purposes of this note. Each has scheme length three and Samuel multiplicity four. If $c\ge2d$, then

$$
\boxed{d\le92,\qquad N\le22.}
\tag{2}
$$

More precisely, projection from the vertex is dominant onto a smooth quadric threefold $Q^3$. If its generic degree is $e$, then

$$
d=4N+2e,\qquad e\ge2,\qquad N+e\le24.
\tag{3}
$$

The bound is deliberately not optimized for additional integrality constraints. Here $N$ is the number of support points, while the length of the vertex scheme is $3N$ and its total contribution to the intersection of three general projection hyperplanes is $4N$.

## Tangent restriction and local form

At a vertex point, the image of the affine tangent space of $X$ in the nondegenerate five-dimensional quadratic quotient is isotropic, hence has dimension at most two. Thus a rank-five vertex cannot have a clean reduced isolated intersection with $X$.

There is a stronger local statement at tangent rank two. Write the restricted quadric equation as

$$
xv_1+yv_2+w^2=0,
$$

with $x,y$ independent local parameters. Modulo $(x,y)$, the square of $w$ vanishes in the reduced one-dimensional regular local ring, so $w\in(x,y)$. Write $w=ax+by$. Then $x(v_1+aw)+y(v_2+bw)=0$, and the Koszul relation for $x,y$ puts $v_1,v_2$ in $(x,y)$. The entire vertex ideal is therefore $(x,y)$: its germ is a smooth curve. Finite vertex intersections must instead have tangent rank at most one.

At a point satisfying (1), choose quadric coordinates with the tangent image along one isotropic coordinate, denoted $p_{12}=z$. Identify $Q^3$ with the Lagrangian Grassmannian in $\operatorname{Gr}(2,4)$, using the linear equation $p_{24}=-p_{13}$. The quadric relation is

$$
p_{12}p_{34}+p_{13}^2+p_{14}p_{23}=0.
$$

Modulo $z$, unique factorization on the regular surface and (1) allow the choices $p_{23}=x^2$, $p_{14}=-y^2$, and $p_{13}=-xy$. The remaining terms then have the exact form

$$
\begin{aligned}
p_{12}&=z, &p_{13}&=-xy+Bz,\\
p_{14}&=-y^2+Dz, &p_{23}&=x^2-Az,\\
p_{24}&=xy-Bz, &p_{34}&=2Bxy-Dx^2-Ay^2+(AD-B^2)z,
\end{aligned}
\tag{4}
$$

for local analytic functions $A,B,D$ vanishing at the point. The last expression is forced by the quadric relation. Conversely, (4) has vertex ideal (1).

The unique-factorization step can be seen directly: modulo $z$, a solution $uv=w^2$ with an isolated common zero has the form $u=a s^2$, $v=a t^2$, $w=a st$, up to signs and units. A common nonunit factor $a$ would give a curve of common zeros. The ordinary length-three assumption forces $(s,t)$ to be the maximal ideal, so $s,t$ are regular parameters and units can be absorbed analytically.

## Projection degree

The weighted blowup with weights $(1,1,2)$ on $(x,y,z)$ resolves the local projection (4); a further resolution may be taken for smoothness. Its exceptional divisor has underlying image

$$
\mathbf P(1,1,2)\longrightarrow Q^3,
\qquad [x:y:z]\longmapsto[z:-xy:-y^2:x^2:0].
\tag{5}
$$

This is the quadric cone surface in the hyperplane $p_{34}=0$. In particular, the global projection image has dimension at least two. If it had dimension exactly two, it would equal this cone and would lie in a hyperplane of $\mathbf P^4$. That would impose a linear relation among the five independent projection coordinates on the nondegenerate $X$. Therefore the projection is dominant onto $Q^3$.

Let $\pi:Y\to X$ be a smooth resolution of this rational map and $f:Y\to Q^3$ the resulting morphism, of generic degree $e$. Three general projection hyperplanes meet $Q^3$ in two points, away from the exceptional and nonfinite loci. Their residual intersection on $X$ consequently has length $2e$.

At a vertex point, the three general local equations form a reduction of (1) and have intersection length four. For example, $(z,x^2,y^2)$ is a reduction, since $xy$ is integral over this ideal, and its colength is four. Intersecting the three divisors in $|H|$ proves

$$
d=4N+2e.
\tag{6}
$$

Finally, $e=1$ would make $X$ birational to the rational threefold $Q^3$, contradicting the birational invariance of Kodaira dimension. Hence $e\ge2$.

## Single spinor and its local defect

Let $S$ be the globally generated rank-two spinor on $Q^3$, with determinant $\mathcal O_{Q^3}(1)$ and self-paired universal sequence

$$
0\longrightarrow S^*\longrightarrow\mathcal O_{Q^3}^4\longrightarrow S\longrightarrow0.
$$

Set $A=f^*S$ on $Y$ and let $E$ be the reflexive extension to $X$ of the spinor pullback away from the vertex. Then $\det E=\mathcal O_X(H)$.

The local extension is explicit. Put

$$
M=\operatorname{coker}\bigl(R\xrightarrow{(x,y,z)}R^3\bigr),
$$

and let $e_1,e_2,e_3$ denote its standard generators. Under its determinant trivialization,

$$
e_1\wedge e_2=z,\qquad e_1\wedge e_3=-y,\qquad e_2\wedge e_3=x.
$$

The four sections

$$
e_1,\quad e_2,\quad xe_3+Ae_1+Be_2,\quad ye_3+Be_1+De_2
\tag{7}
$$

have the six determinant coordinates (4). They therefore realize the spinor quotient on the punctured neighborhood. Since $M$ is reflexive, it is the local model of $E$ itself. Their image has quotient $k=R/(x,y,z)$, and their kernel is $M^*$. For the latter assertion, the kernel is reflexive by the depth lemma and equals $M^*$ off the point, so the isomorphism extends. Also $\operatorname{Ext}^1_R(M,R)=k$ and higher Ext vanishes.

Writing $Z$ now for the reduced support of the vertex scheme, these models give the global exact sequence and Ext sheaf

$$
\boxed{0\longrightarrow E^*\longrightarrow\mathcal O_X^4\longrightarrow E\longrightarrow\mathcal O_Z\longrightarrow0,}
\qquad
\mathcal E xt^1(E,\mathcal O_X)=\mathcal O_Z.
\tag{8}
$$

The skyscraper identifications are noncanonical, but each has length one. Both the reflexive singularity and the canonical evaluation defect occur at every support point.

Let $E'=\ker(E\to\mathcal O_Z)$. In fact,

$$
\pi_*A=E'.
\tag{9}
$$

The canonical sections give $E'\subseteq\pi_*A\subseteq E$, and the quotient $E/E'$ at one point is one-dimensional. Its generator $e_3$ cannot extend to $A$. On the arc $x=t,y=z=0$, the second and third canonical sections in (7) are a spinor frame on the lifted arc: their Plücker coordinate is $p_{23}=t^2$, which becomes nonzero in the projective limit. But

$$
e_3=\frac{s_3-Bs_2}{t}
$$

has a pole in that frame. Properness lifts the arc to any resolution, so this obstruction is independent of the resolution chosen. It excludes the only possible enlargement of $E'$ and proves (9).

## Four canonical sections

The primitive argument of [the canonical-four-section theorem](clean-vertex-canonical-section-bound.md) applies to $A$ here as well. Its proof uses a generically three-dimensional projection image and the fact that its determinant pushes down to the primitive class $H$; it does not require reduced base points or exceptional planes.

For clarity, the relevant mechanism is as follows. Since $S$ has zero third Segre number, the complete tautological image of $\mathbf P(A)$ is three-dimensional, and the corresponding family of lines is three-dimensional because $f$ is dominant. A constant section in the dual spinor kernel would force the projected Lagrangian planes to share a fixed vector, contradicting dominance. Thus $H^0(E^*)=0$. Primitive Picard rank one and generic generation then exclude a line subobject with two independent sections, so $h^0(A)=n$ gives Plücker span of dimension at least $2n-4$.

If $n\ge5$, the Segre classification used in that theorem makes the tautological image either a quadric threefold or a threefold ruled by planes. In the ruled case the Plücker images of the lines in two ruling planes span at most $\mathbf P^5$. A hyperplane containing both but not the full Plücker image pulls down to a divisor in $|H|$ containing two distinct nonzero effective divisors, contradicting primitivity. The singular quadric cases have the same plane ruling. For a smooth quadric threefold, its line variety is $\mathbf P^3$ with Plücker line bundle $\mathcal O(2)$, which would make $H$ divisible by two. These contradictions give

$$
h^0(Y,A)=h^0(X,E')=4,\qquad H^1(X,E^*)=0.
\tag{10}
$$

All divisor pullbacks in this argument may be taken away from the finite base support and then closed in $X$. Exceptional multiplicities over that support therefore do not change the primitive-divisor contradiction.

## Chern class and Serre curve

As $E^*\simeq E(-H)$, the Ext calculation in (8) gives $c_3(E)=N$. The degree-two part of (8) gives $c_2(E)H=d/2$. Riemann–Roch is consequently

$$
\chi(E)=\frac{c-d}{12}+\frac N2.
\tag{11}
$$

Put $u=h^0(E)-4$ and $b=h^1(E)$. Cohomology of $0\to E^*\to\mathcal O_X^4\to E'\to0$, Serre duality, and the injection of the canonical four sections give

$$
h^2(E)=u,\qquad h^3(E)=0,\qquad
\chi(E)=4+2u-b.
\tag{12}
$$

A general canonical section of $E$ gives

$$
0\longrightarrow\mathcal O_X\longrightarrow E\longrightarrow I_C(H)\longrightarrow0.
$$

The curve $C$ is smooth away from $Z$ by Bertini. At a point of $Z$, a general section has a nonzero value in the span of $e_1,e_2$ in the local model; quotienting $M$ by it gives the ideal of a smooth curve. Thus $C$ is smooth everywhere and contains $Z$. Its degree is $d/2>0$, so it is nonempty. Twisting by $-H$, Kodaira vanishing and (10) give $H^0(\mathcal O_C)=\mathbf C$, so it is connected.

Dualizing the section sequence gives

$$
\omega_C=\mathcal O_C(H)(Z),\qquad
h^0(C,\mathcal O_C(Z))=u+1.
\tag{13}
$$

The second equality follows either from global Ext and Serre duality or from the principal-part calculation in [the section-bound argument](clean-vertex-spinor-section-bound.md). The defect divisor here is the reduced support $Z$, not the length-three vertex scheme.

Define the positive integer

$$
k=\frac{d-2N}{4}=\frac{N+e}{2}.
$$

Its integrality follows from (11), since $r-\chi(E)=k$. The very ample $M=\mathcal O_C(H)$ then satisfies

$$
\deg M=2k+N,\qquad g(C)=k+N+1,\qquad h^0(M)=k+u+1.
\tag{14}
$$

The same elementary Clifford–Castelnuovo argument as in the section-bound note gives

$$
N\ge3u.
\tag{15}
$$

Indeed, if $u>0$, Clifford gives $N\ge2u$. Were $N\le3u-1$, write $s=k+u$ and $\alpha=N-2u$, so $0\le\alpha\le u-1\le s-2$. The complete $M$-embedding has degree $2s+\alpha$ in $\mathbf P^s$, whose Castelnuovo bound is $s+2\alpha+1$, while (14) gives genus $s+u+\alpha+1$, strictly larger. If $u=0$, (15) is automatic.

## Numerical conclusion and scope

Combining (11), (12), and (15) gives

$$
\frac{c-d}{12}+\frac N2
=4+2u-b\le4+\frac{2N}{3},
\qquad
c\le d+2N+48.
$$

If $c\ge2d$, then $d\le2N+48$. Substitution of $d=4N+2e$ gives $N+e\le24$. Since $e\ge2$, it follows that $N\le22$ and

$$
d=4(N+e)-2e\le96-4=92.
$$

This proves (2)–(3). Full global generation of the reflexive hull $E$ was not required.

The local tangent-rank-two calculation excludes isolated points in that case, but it does not bound nonordinary tangent-rank-one intersections or tangent-rank-zero intersections. Higher local multiplicity, and positive-dimensional vertex intersection, remain outside the theorem. In particular, the argument does not replace the ordinary hypothesis (1) by an assumption merely that the vertex support is finite.
