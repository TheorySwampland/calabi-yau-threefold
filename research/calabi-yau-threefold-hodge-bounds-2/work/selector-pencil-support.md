# The complete Hilbert component of selector pencil curves

Date: 2026-10-28. Status: new fixed-source deduction, pending separate mathematical review. For a section-atomic nef-big divisor on a strict Calabi–Yau threefold, the base curves of all its pencils form an entire smooth connected Hilbert component. Every such pencil has a general-type resolved generic surface. Thus varying the pencil or deforming its embedded base curve inside the fixed threefold cannot produce the nongeneral-type branch of the generic-fibre criterion.

## Result

Let $X$ be a smooth connected complex projective threefold satisfying

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

Let $H$ be an integral nef and big divisor, put

$$
W=H^0(X,H),\qquad r=\dim W\ge2,\qquad v=H^3>0,
$$

and impose the actual section-atomicity condition

$$
\boxed{h^0(X,H-A)\le1
\quad\text{for every nonzero effective integral divisor }A.}
\tag{1}
$$

The preceding research already supplies (1) for the actual minimum positive movable-volume selector outside its bounded alternatives; see [section atomicity](../../calabi-yau-threefold-hodge-bounds/work/section-atomicity-deformation-transport.md). The argument below uses exactly (1), nefness, bigness, and the strict Calabi–Yau hypotheses, rather than assuming minimum volume at every step.

For $U\in G:=\operatorname{Gr}(2,W)$, let $C_U$ be the scheme-theoretic common zero locus of its sections.

**Theorem.** The following statements hold for every pencil $U$.

* $C_U$ is a connected local-complete-intersection Cohen–Macaulay curve, allowing reducible and nonreduced schemes. It has

    $$
    \omega_{C_U}\simeq\mathcal O_{C_U}(2H),
    \qquad \deg(H|_{C_U})=v,
    \qquad p_a(C_U)=v+1.
    \tag{2}
    $$

* The Grassmannian family induces an isomorphism onto an open-and-closed connected component of the Hilbert scheme of curves in the fixed $X$:

    $$
    \boxed{G\xrightarrow{\sim}\mathcal H\subset\operatorname{Hilb}(X),
    \qquad U\longmapsto C_U.}
    \tag{3}
    $$

    In particular $\mathcal H$ is smooth of dimension $2(r-2)$.
* Resolve the rational pencil $X\dashrightarrow\mathbf P(U^*)$ and take Stein factorization. Its smooth connected generic surface has Kodaira dimension two. This includes special pencils and requires no normality or smoothness of their original members.

The Hilbert statement has fixed-$X$ scope. It does not restrict deformations that change the threefold itself.

## Every pencil is a complete intersection

If two independent sections had a common prime divisor $A$, dividing by its equation would produce two independent sections of $H-A$, contradicting (1). Thus their common zero scheme has no codimension-one component.

The common zero scheme is nonempty and has a codimension-two component: the intersection class is $H^2$, and $H\cdot H^2=v>0$. In each regular local ring of $X$, the two local equations have height two wherever they vanish and form a regular sequence. Consequently $C_U$ is pure of dimension one and is a local complete intersection, with no embedded point component. Its conormal and normal bundles are

$$
\mathcal I_{C_U}/\mathcal I_{C_U}^2
\simeq U\otimes\mathcal O_{C_U}(-H),
\qquad
N_{C_U/X}\simeq U^*\otimes\mathcal O_{C_U}(H).
\tag{4}
$$

These statements retain the entire scheme structure. The components of $C_U$ need not be smooth, reduced, or irreducible.

Adjunction for this regular embedding gives $\omega_{C_U}\simeq\mathcal O_{C_U}(2H)$. Its fundamental cycle is $H^2$, proving the degree formula in (2).

## Koszul cohomology

Nef-big Kawamata–Viehweg vanishing and Serre duality give

$$
H^i(X,mH)=0\quad(i>0,m>0),
\qquad H^i(X,-mH)=0\quad(i<3,m>0).
\tag{5}
$$

The twisted Koszul resolution is

$$
0\longrightarrow\mathcal O_X(-H)
\longrightarrow U\otimes\mathcal O_X
\longrightarrow\mathcal I_{C_U}(H)\longrightarrow0.
\tag{6}
$$

Its low-degree cohomology yields

$$
\boxed{H^0(X,\mathcal I_{C_U}(H))=U,
\qquad H^1(X,\mathcal I_{C_U}(H))=0.}
\tag{7}
$$

The restriction sequence then gives the exact identification

$$
\boxed{H^0(C_U,\mathcal O_{C_U}(H))=W/U.}
\tag{8}
$$

The untwisted Koszul resolution similarly gives $H^0(C_U,\mathcal O_{C_U})=\mathbf C$, so the curve is connected. Its Euler characteristic is

$$
\begin{aligned}
\chi(\mathcal O_{C_U})
&=\chi(\mathcal O_X)-2\chi(\mathcal O_X(-H))
+\chi(\mathcal O_X(-2H))\\
&=2\chi(\mathcal O_X(H))-\chi(\mathcal O_X(2H))
=-H^3=-v.
\end{aligned}
\tag{9}
$$

The last equality follows directly from Calabi–Yau Riemann–Roch: the linear second-Chern terms cancel. Thus $p_a(C_U)=v+1$, including the reducible and nonreduced cases.

Serre duality on the Gorenstein curve, together with (2) and (8), also gives

$$
h^1(C_U,\mathcal O_{C_U}(H))=r-2,
\qquad
h^0(C_U,N_{C_U/X})=h^1(C_U,N_{C_U/X})=2(r-2).
\tag{10}
$$

The possible obstruction space in (10) is generally nonzero. Smoothness of the Hilbert component below follows from the actual complete family and its tangent map, not from vanishing of that obstruction space.

## The full Hilbert component

On $X\times G$, the universal rank-two subbundle evaluates into the pullback of $\mathcal O_X(H)$. Every fibre is the regular intersection already proved. The universal Koszul complex therefore gives a flat family of curves, all with the same Hilbert polynomial for any fixed projective embedding of $X$. It defines a morphism

$$
\Psi:G\longrightarrow\operatorname{Hilb}(X).
$$

Equation (7) recovers $U$ uniquely from its curve, so $\Psi$ is injective on geometric points. At $U$, the tangent space to the Grassmannian is

$$
T_U G=\operatorname{Hom}(U,W/U).
$$

For an lci curve the Hilbert tangent space is $H^0(C_U,N_{C_U/X})$; this deformation description is recalled in [de Jong, deformation-theory lecture](https://www.aimath.org/WWN/qptsurface2/articles/html/5a/). Under (4) and (8), the differential of $\Psi$ is the natural restriction map

$$
\operatorname{Hom}(U,W/U)
\xrightarrow{\sim}
U^*\otimes H^0(C_U,\mathcal O_{C_U}(H))
=H^0(C_U,N_{C_U/X}).
\tag{11}
$$

Thus it is an isomorphism at every point, and the Hilbert tangent dimension there is $2(r-2)$.

The image has dimension $\dim G=2(r-2)$, because the morphism is injective. At each image point, the local dimension of the Hilbert scheme is at least this number and cannot exceed its tangent dimension. Equality shows that the Hilbert scheme is regular, hence smooth over $\mathbf C$, at every image point. Equation (11) then makes $\Psi$ étale there. Geometric injectivity makes it an open immersion onto its image.

Finally $G$ is projective, so its image is closed as well. Since $G$ is connected, this image is an open-and-closed connected Hilbert component. This proves (3).

Equivalently, a connected flat embedded family in the fixed $X$ which contains one $C_U$ stays in this component, and every member is the base scheme of a unique pencil of sections of $H$. The family cannot leave the complete-intersection format through a singular or nonreduced limit: all such limits inside the component are already points of the projective Grassmannian.

## The horizontal sheet of the pencil graph

The graph of the rational pencil is the blowup

$$
b:\operatorname{Bl}_{C_U}X\longrightarrow X.
$$

Because $C_U$ is a regular embedding of codimension two, its scheme-theoretic exceptional divisor is

$$
\operatorname{Proj}_{C_U}
\operatorname{Sym}(\mathcal I_{C_U}/\mathcal I_{C_U}^2)
\simeq C_U\times\mathbf P^1.
\tag{12}
$$

The pencil morphism restricts to the second projection. Formula (12) retains nonreduced structure on the base curve; the blowup itself need not be normal or smooth. Further resolution does not change the function field of its generic surface.

Thus a ruled horizontal exceptional sheet is built into every selector pencil. Its ruling base has arithmetic genus $v+1$, and its generic section is the complete base curve. Ruledness alone gives no absolute genus or pole-growth bound.

The closure of the pullback of a point of the original pencil base is a divisor in $|H|$. Since the pencil has no fixed prime, its movable trace is exactly $H$. After Stein factorization, use the finite pullback of that ample base divisor; the trace remains $H$. A sufficiently large multiple on the finite base is very ample and has trace $mH$. Since positive multiplication preserves Iitaka dimension, the exact graph theorem in [horizontal-surface-production.md](horizontal-surface-production.md) gives

$$
3=\kappa(X,H)
=1+\kappa(Y_U),
\qquad
\boxed{\kappa(Y_U)=2.}
\tag{13}
$$

This proves the third assertion of the theorem without assuming Du Val general sections or a free complete selector.

## The production obstruction

The generic canonical support of every selector pencil is therefore big. Its full support cannot satisfy the negative-semidefinite or log-valence conditions that would force Kodaira dimension at most one. Finding a high-genus or positive-valence component is compatible with the exact identities above and, by itself, gives no smaller movable divisor.

The Hilbert component theorem makes one limitation precise: embedded deformation of the complete base curve in the fixed $X$ changes only the pencil inside $H^0(X,H)$. It preserves the trace class $H$, its volume $v$, and the general-type generic-fibre conclusion. Such a deformation cannot itself yield a distinct integral movable divisor of smaller positive volume.

This does not exclude a different target-field construction, a rational system outside the selector's degree-one sections, a transition changing $X$, or a separate global argument extracting a new divisor from additional structure. None of those operations is supplied here. The unresolved production step must provide such new geometry or directly control the big-support branch; the original uniform Hodge-bound proposition remains open.
