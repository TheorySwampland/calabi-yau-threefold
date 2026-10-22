# A singular quadric forced by a nonbig nef face

Date: 2026-10-22. Status: new geometric deductions from Hodge index and the accepted semiampleness input, pending independent review. The argument applies to the actual intersection cubic. It introduces neither a formal cone example nor a nonabundant rational nef divisor.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $V=N^1(X)_{\mathbf R}$ and $F(v)=v^3$, and let $Z$ be a convex subcone of $\operatorname{Nef}(X)$ such that every class in $Z$ has cube zero. Set

$$
W=\operatorname{span}_{\mathbf R}Z,\qquad d=\dim W.
$$

If $d\ge2$, there is a nonzero curve class $\gamma\in N_1(X)_{\mathbf R}$ and a nondegenerate quadratic form $Q$ on $W$, of signature $(1,d-1)$, such that

$$
\boxed{uv=Q(u,v)\gamma\quad(u,v\in W),\qquad
\gamma(W)=0.}
\tag{1}
$$

Here $Q(u,v)$ denotes the associated symmetric bilinear form. The positive choice of $\gamma$ belongs to the closed Mori cone. The cone $Z$ lies in one closed positive component of $Q$, but equality with that component is not asserted.

It follows that the projective intersection cubic has the singular subvariety

$$
\boxed{
\{[w]\in\mathbf P(W):Q(w,w)=0\}
\subseteq\operatorname{Sing}\{F=0\}.}
\tag{2}
$$

This is a nondegenerate quadric of dimension $d-2$; at $d=2$ it consists of two distinct real points. Its projective linear span contains smooth points of the cubic, since a relative-interior class of $Z$ has nonzero square. Moreover every nonzero isotropic $w\in W$ satisfies

$$
\operatorname{rank}(w\cdot-\cdot-)\le\rho(X)-d+1.
\tag{3}
$$

The resulting restriction is particularly concrete for the Chern-null face

$$
Z_X=\operatorname{Nef}(X)\cap c_2(X)^\perp.
$$

For $\rho(X)>36$, this whole face is nonbig, so (1)–(3) apply whenever its dimension is at least two. If $s$ is the dimension of the geometric singular locus of the projective cubic, with $s=-1$ for the empty locus, then

$$
\boxed{\dim Z_X\le s+2.}
\tag{4}
$$

There are stronger conclusions under simple, checkable singular-locus hypotheses:

* If every geometric irreducible component of the singular locus is linear, then $\dim Z_X\le2$.
* If the entire singular locus is one linear subspace, or is empty, then $\dim Z_X\le1$.
* In the nonfibred class, if the singular locus consists of at most two geometric points, then $\dim Z_X\le1$.

No general bound on the singular-locus dimension, and hence no unconditional absolute bound on $\dim Z_X$, is obtained here.

## Why the Chern-null face is nonbig in high rank

Suppose $\rho(X)>36$ and that $\alpha\in Z_X$ is big. The nef cone is locally rational polyhedral in the big cone. This standard input, with its primary source, is recorded in [high-rank-cubic-boundary.md](high-rank-cubic-boundary.md#why-a-nonfibred-boundary-forces-infinitely-many-walls).

Intersect a local rational polyhedral description with the rational hyperplane $c_2(X)^\perp$. Rational points are dense in the resulting face, so there is a rational nef class $\beta$ arbitrarily close to $\alpha$, with $c_2(X)\beta=0$. Bigness is open, so $\beta$ may also be chosen big.

The birational $c_2$-contraction classification then gives $\rho(X)\le36$, in the exact scope recorded in [nef-lattice-budget.md](nef-lattice-budget.md#geometry-of-the-null-face). That record separately handles infinite fundamental group, where the rank bound is smaller. This contradicts the hypothesis. Thus every real class of $Z_X$ is nonbig. This deduction does not assume that $Z_X$ is rational or that $X$ is nonfibred.

## One curve ray for every product

Fix an ample class $H$. The Hodge-index form

$$
q_H(u,v)=Huv
$$

has signature $(1,\rho-1)$. Nonzero nef classes lie in the closure of its positive component. Since $d\ge2$, some class $\alpha$ in the relative interior of $Z$ has $H\alpha^2>0$. Indeed, if two independent nef classes both have square zero, their $q_H$ pairing is strictly positive, so their sum has positive square. A small positive combination with further generators puts such a class in the relative interior.

The polynomial $F$ vanishes on the relative interior of $Z$, hence identically on $W$. Polarization gives

$$
uvw=0\qquad(u,v,w\in W).
\tag{5}
$$

Consider $q_\alpha(u,v)=\alpha uv$ on the full space $V$. It has at most one positive eigenvalue, being the limit of the Lorentzian forms $q_{\alpha+\epsilon H}$. The image of $W$ in the nondegenerate quotient by $\operatorname{rad}q_\alpha$ is totally isotropic by (5), and therefore has dimension at most one. It has dimension exactly one, since $\alpha^2\ne0$ makes the image of $\alpha$ nonzero. Consequently

$$
\alpha W\subseteq\mathbf R\alpha^2.
\tag{6}
$$

Every relative-interior $\beta\in Z$ also has $H\beta^2>0$. One way to see this is to write $\beta=\epsilon\alpha+\delta$ with $\epsilon>0$ and $\delta\in Z$, using relative interior; mixed nef intersections give $H\beta^2\ge\epsilon^2H\alpha^2>0$. Applying (6) to $\beta$ gives

$$
\alpha\beta\in\mathbf R\alpha^2\cap\mathbf R\beta^2.
$$

This mixed product is nonzero, because $H\alpha\beta>0$ by the ample Hodge-index form. Thus $\beta^2$ is a positive multiple of $\alpha^2$. The polynomial map $w\mapsto w^2\bmod\mathbf R\alpha^2$ vanishes on the relative interior of $Z$; it vanishes identically on $W$. Polarizing once more shows that every product in $W\cdot W$ lies in the line generated by

$$
\gamma:=\alpha^2.
$$

The form in (1) is therefore given explicitly by

$$
Q(u,v)=\frac{Huv}{H\alpha^2}.
\tag{7}
$$

The restriction of $q_H$ to $W$ is nondegenerate Lorentzian: it contains the positive vector $\alpha$, and its orthogonal complement to $\alpha$ inside $W$ is negative definite. This proves the signature assertion. Equation (5) gives $\gamma(W)=0$. Finally, $\gamma$ is a closed effective curve class because it is the square of a nef class, approximated by squares of ample classes. This proves (1).

## The forced singular quadric

The gradient of the homogeneous cubic at $w$ is the covector $3w^2$. Equation (1) gives

$$
\nabla F(w)=3Q(w,w)\gamma\qquad(w\in W),
$$

which proves (2), also after complexification. The quadric is nondegenerate because $Q$ is. For an isotropic nonzero $w$, equation (1) also gives

$$
W\cap w^{\perp_Q}\subseteq\operatorname{rad}q_w.
$$

The space on the left has dimension $d-1$, proving (3). The dimension inequality (4) is immediate.

These equations concern the singular locus of the **projective intersection cubic**, not singularities of the smooth threefold $X$ itself.

## Linear singular component

Suppose $d\ge3$. The nondegenerate quadric in (2) is geometrically irreducible and spans $\mathbf P(W)$. If every geometric irreducible component of $\operatorname{Sing}\{F=0\}$ is linear, the quadric lies in one such component $\mathbf P(U)$. Its span then gives $W\subseteq U$. But every vector of $U$ has square zero, while $\alpha^2\ne0$. This is a contradiction. Thus $d\le2$.

If the entire singular locus is a single linear subspace, the same argument also excludes $d=2$: both points of its nondegenerate isotropic quadric lie in that subspace, so their span $\mathbf P(W)$ lies there too. The empty singular locus excludes $d\ge2$ directly.

For $d=2$ and a singular locus with several linear components, the two isotropic points must lie in distinct components; otherwise their spanning line would again be singular. The conclusion does not claim that either isotropic ray belongs to $Z$. They are boundary rays of the enclosing Lorentz cone, and $Z$ may be a proper subcone.

## A rationality criterion from the actual singular locus

Assume that $X$ is nonfibred and that $Z=Z_X$ is nonbig. If $W\ne0$ is rational, a nonzero rational point of the relative interior of $Z$ exists by density in $W$. It is nef and nonbig, so accepted semiampleness gives a fibration, a contradiction. Thus every nonzero residual $W$ is irrational.

This observation turns certain singular-locus descriptions into an actual exclusion. If $d\ge3$ and the quadric in (2) is defined over $\mathbf Q$, its projective span is defined over $\mathbf Q$, making $W$ rational. Therefore such a quadric cannot occur as the face quadric in the nonfibred residual.

For example, let the singular locus have dimension $s\ge1$ and a unique geometric irreducible component of dimension $s$. If $d=s+2$, the forced quadric is that component: it is irreducible and has the same dimension. Uniqueness makes it invariant under the absolute Galois group, hence defined over $\mathbf Q$ because the cubic is rational. Thus in this situation the nonfibred residual satisfies the sharper bound

$$
\boxed{d\le s+1.}
\tag{8}
$$

Likewise, if the geometric singular locus consists of at most two points and $d=2$, those points must be precisely the two points in (2). The singular locus is defined over $\mathbf Q$, so their spanning line is rational. This again contradicts nonfibredness. Hence the third subcase in the result has $d\le1$.

These are geometric tests on the actual cubic. They do not presume that an arbitrary component of its singular locus is defined over $\mathbf Q$, or that the real face automatically fills a rational component.

## Positive-entropy action on a two-dimensional face

There is an additional consequence when $Z=Z_X$ is nonbig, $d=2$, and $X$ admits a regular automorphism $g$ whose numerical action has spectral radius greater than one. The nef Perron eigenvectors of $g$ and $g^{-1}$, denoted $\alpha_+$ and $\alpha_-$, are independent and Chern-null; their construction is recalled in [birational-unipotent-fibration.md](birational-unipotent-fibration.md#a-restriction-from-the-shape-of-the-chern-null-face). They therefore lie in $Z_X$ and span $W$.

The multiplication identity (1) makes the action on $W$ conformal for $Q$: since $g^*$ preserves $W$ and its one-dimensional product space, there is $s>0$ with

$$
g^*\gamma=s\gamma,
\qquad Q(g^*u,g^*v)=sQ(u,v).
\tag{9}
$$

Write $g^*\alpha_+=\lambda\alpha_+$ and $g^*\alpha_-=\mu^{-1}\alpha_-$, with $\lambda,\mu>1$. Their positive mixed $Q$ pairing gives $s=\lambda\mu^{-1}$. If $Q(\alpha_+,\alpha_+)>0$, equation (9) would also give $s=\lambda^2$, forcing $\lambda=\mu^{-1}$, impossible. The same argument applies to $\alpha_-$. Hence

$$
\alpha_+^2=\alpha_-^2=0.
\tag{10}
$$

They are exactly the two boundary rays of the positive Lorentz cone in $W$. Since $Z_X$ is convex, contains both rays, and lies in that cone, it now equals the whole closed positive component. Thus saturation by the Lorentz cone follows in this specific dynamic two-dimensional case; it was not assumed in proving (1).

In particular, a positive-entropy regular action in this face-shape sector has two nef square-zero eigenrays lying at the two singular points forced by (2). If the actual cubic fails to supply those points in the permitted components, this dynamic alternative is excluded. Nothing here supplies such an automorphism from small-wall accumulation.

## Low Picard number

Assume explicitly that $X$ is nonfibred and that every class of $Z_X$ is nonbig; no hypothesis $\rho>36$ is imposed in this section. The Chern functional is nonzero, because otherwise $Z_X$ would contain an ample class. Its kernel is a rational hyperplane. If $\rho\ge2$ and $d=\rho-1$, then $W=\ker c_2(X)$ is a nonzero rational subspace, contradicting the preceding rationality argument. Therefore

$$
\boxed{d\le\rho-2\quad(\rho\ge2),\qquad d=0\quad(\rho=1).}
\tag{11}
$$

In particular, $\rho\le3$ gives $d\le1$, so [the finite-automorphism corollary](birational-unipotent-fibration.md#a-restriction-from-the-shape-of-the-chern-null-face) applies:

$$
\boxed{\rho(X)\le3,\quad X\text{ nonfibred},\quad Z_X\text{ nonbig}
\quad\Longrightarrow\quad\operatorname{Aut}(X)\text{ finite}.}
\tag{12}
$$

Equivalently, a strict Calabi–Yau threefold with $\rho\le3$ and infinite regular automorphism group lies either in the fibred class or in the class admitting a big rational Chern-null nef divisor. Indeed, a real big point of $Z_X$ gives a rational one by the local rational-polyhedral argument above, which does not use high rank. The second alternative is covered by the classified birational $c_2$-contraction branch, together with the separately bounded infinite-fundamental-group branch, as recorded in [nef-lattice-budget.md](nef-lattice-budget.md#geometry-of-the-null-face) and [geometric-reduction.md](geometric-reduction.md). Both alternatives have uniformly bounded Hodge numbers. This does not bound the low-rank residual with finite automorphism group.

## Remaining production problem

The general Chern-null nef face is now constrained by a rank-one multiplication law, a Lorentz form, and an actual singular quadric with the Hessian-rank bound (3). When the singular locus is linear, the face has dimension at most two; when it has the rationality properties above, some of these remaining cases are excluded as well.

The separate [Wilson-reflection argument](wilson-affine-pair-fibration.md#infinite-small-wilson-group) closes the full infinite-small-Wilson-group branch in every Picard rank: a rational two-dimensional invariant plane, or an integral unipotent leading term, produces an integral nef zero-cube divisor on a very general deformation. It does not require rationality of the Chern-null face considered here, and it does not extend the low-rank conclusion above to arbitrary infinite regular automorphism groups.

Meyer's theorem cannot be applied directly to $Q$ in the residual case: its vector space $W$ is not known to have a rational structure compatible with the divisor lattice, and general nefness has not been shown to fill its Lorentz cone. Rational points on an ambient quadratic or cubic hypersurface do not resolve either issue. These are the remaining precise gaps after the new geometric restriction; no integral nonbig movable class or uniformly bounded-Chern selection is produced in the unrestricted residual.
