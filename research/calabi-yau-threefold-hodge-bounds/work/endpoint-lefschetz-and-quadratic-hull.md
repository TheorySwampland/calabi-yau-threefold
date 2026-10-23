# Endpoint Lefschetz property and quadratic hull

Date: 2026-10-23. Status: new parameter-uniform algebraic obstruction and a geometric host exclusion, pending separate mathematical review. The first result shows that the strong Lefschetz property does not bound the endpoint Artinian embedding dimension. The second identifies a necessary failure of purity for a specific kind of general Artinian reduction of an actual endpoint model. No unbounded family of smooth Calabi–Yau threefolds is constructed.

## Result

For every integer $b\ge6$ there are concise real quartics $F$ whose complex apolar algebra $A_F$ satisfies

$$
\boxed{
h(A_F)=(1,b,b+4,b,1),\qquad
A_F\text{ has the strong Lefschetz property},\qquad
\operatorname{Ann}(F)\text{ is generated in degrees two and three}.
}
\tag{1}
$$

Moreover, their quadratic ideals define exactly $b+4$ reduced points in $\mathbf P^{b-1}$. Thus these Artinian conditions, even taken together, do not bound $b$.

There is a separate geometric restriction. Let $L$ be a free high-Chern minimum movable selector on a nonfibred smooth strict Calabi–Yau threefold, with

$$
V=L^3\ge730,\quad c_2L\ge2V,\quad
r=h^0(X,L)=b+4,
$$

and let $Z_1\subset\mathbf P^{b+3}$ be its first image. Then

$$
\boxed{
Z_1\subset U,\quad U\text{ an integral fourfold}
\quad\Longrightarrow\quad
\deg U\ge\left\lceil\frac{4b-4}{3}\right\rceil.
}
\tag{2}
$$

In particular, a fourfold of degree at most $b+4$ cannot contain $Z_1$ in the present range.

At the endpoint $c_2L=2V+24$, the [projective-normality theorem](free-endpoint-projective-normality.md) makes $Z_1=Z$ the embedded canonical Gorenstein ample model. Let $Q(Z)$ be the scheme defined by its quadratic equations. Suppose a **general** four-linear-parameter Artinian reduction $A$ has finite reduced quadratic hull of length at most $b+4$. Then

$$
\boxed{
\dim Q(Z)=4,\qquad
Z\text{ is a three-dimensional irreducible component of }Q(Z),
\qquad Q(Z)\text{ is not pure-dimensional}.
}
\tag{3}
$$

The word general is essential: a special codimension-four plane can meet a three-dimensional component even when a general one misses it. Neither (1) nor (3) proves that the displayed Artinian algebras actually occur as general reductions of an endpoint threefold.

## A uniform strong-Lefschetz construction

Choose $b+4$ real vectors $a_i\in\mathbf R^b$ whose projective classes form a set $\Pi\subset\mathbf P^{b-1}$ in linear general position. Such configurations exist for every $b$, for example from distinct real parameters on the rational normal curve. Put

$$
\ell_i(x)=a_i^{\mathsf t}x,\qquad
F(x)=\sum_{i=1}^{b+4}w_i\ell_i(x)^4,
\qquad w_i>0.
\tag{4}
$$

The points impose independent conditions on quadrics. Here is the elementary argument: to separate one point from the others, split the remaining at most $2b-2$ points into two subsets of at most $b-1$ points and take the product of hyperplanes through the two subsets that avoid the marked point. Linear general position supplies both hyperplanes. Consequently the tensors $\ell_i^2$ are linearly independent.

The quadratic catalecticant factors as

$$
\operatorname{Sym}^2(\mathbf C^b)^*
\xrightarrow{q\mapsto(q(a_i))_i}\mathbf C^{b+4}
\xrightarrow{(u_i)\mapsto\sum_iw_iu_i\ell_i^2}
\operatorname{Sym}^2\mathbf C^b.
\tag{5}
$$

The first map is surjective and the second injective. Hence its rank is $b+4$, and

$$
\operatorname{Ann}(F)_2=I_\Pi(2).
\tag{6}
$$

To prove strong Lefschetz and conciseness simultaneously, choose $v\in\mathbf R^b$ with $\ell_i(v)\ne0$ for every $i$. The vectors $a_i$ span $\mathbf R^b$, and

$$
\operatorname{Hess}F(v)
=12\sum_iw_i\ell_i(v)^2a_i a_i^{\mathsf t}
\tag{7}
$$

is positive definite. In particular $F$ is concise, so its first and third catalecticant ranks are $b$. This proves the Hilbert vector in (1).

Let $D_v$ be the linear differential operator determined by $v$, viewed as an element of $(A_F)_1$. The bilinear form

$$
(u,u')\longmapsto D_uD_{u'}D_v^2F
\tag{8}
$$

is a nonzero scalar multiple of (7). The socle pairing therefore makes multiplication by $D_v^2:(A_F)_1\to(A_F)_3$ an isomorphism. Also $D_v^4F=24F(v)>0$, so multiplication $(A_F)_0\to(A_F)_4$ by $D_v^4$ is an isomorphism. These are the two nontrivial centered Lefschetz isomorphisms for a Gorenstein algebra of socle degree four. They imply every required maximal-rank map: multiplication from degree one to two is injective because its square is injective, and multiplication from degree two to three is surjective by the dual socle pairing; the other maps follow in the same way from $D_v^4\ne0$. Thus $D_v$ is a strong Lefschetz element, over $\mathbf R$ and after complexification.

## Generator and quadratic-scheme property

The no-quartic-generator argument from [the earlier apolar construction](rank-one-minimal-degree-host-exclusion.md#an-unbounded-family-passing-the-generator-condition) applies to (4), with no special choice of pair-sum vectors. For completeness, if a quartic $G$ has every first derivative in the span of the first derivatives of $F$, conciseness gives $\nabla G=M\nabla F$ for a constant matrix $M$. Hessian symmetry and independence of the $\ell_i^2$ imply that each $a_i$ is an eigenvector of $M$. Send the first $b$ points to the coordinate points. Linear general position makes every coordinate of the next point nonzero; the coordinate eigenvectors force $M$ diagonal and this next eigenvector forces all diagonal entries equal. Hence $M$ is scalar.

Duality of differentiation and multiplication now gives

$$
\dim\{G:\nabla G\subseteq\langle\nabla F\rangle\}=1,
\qquad \beta_{1,3}(A_F)=0.
\tag{9}
$$

The subscript convention in (9) is total degree $1+3=4$. Gorenstein resolution self-duality with last shift $b+4$ excludes generators of degree at least five, as in the linked note. Thus only quadratic and cubic generators occur.

Since $b+4\le2(b-1)$ for $b\ge6$, the ideal of $\Pi$ is generated by quadrics. One primary statement is Conca–Rossi–Valla, [*Gröbner Flags and Gorenstein Algebras*, Compositio Mathematica 129 (2001), 95–121](https://doi.org/10.1023/A:1013160203998); the precise applicable theorem is also recorded by Conca in [arXiv:0903.2397v1, Theorems 2.6–2.7](https://arxiv.org/pdf/0903.2397), for at most $2N$ points in linear general position in $\mathbf P^N$. It supplies a quadratic Gröbner basis, hence in particular quadratic generation. Combining with (6) proves

$$
\operatorname{Proj}\bigl(\mathbf C[\partial_1,\ldots,\partial_b]/(\operatorname{Ann}(F)_2)\bigr)=\Pi
\tag{10}
$$

scheme-theoretically. This proves all of (1) and the additional reduced-hull assertion without a sequence of finite computations.

## A fourfold host has large degree

Suppose $U\subset\mathbf P^{b+3}$ is an integral fourfold containing $Z_1$, and put $k=\deg U$. Assume for contradiction that

$$
3k\le4b-5.
\tag{11}
$$

The complete first image is nondegenerate, so $U$ is nondegenerate and $k\ge b$. A general hyperplane cuts an integral threefold $W\subset\mathbf P^{b+2}$ containing the canonical image $\Sigma$ of a smooth general $S\in|L|$. Here

$$
p=p_g(S)=b+3,\qquad q(S)=0,\qquad
K_S^2=V=3p+3-j,\qquad0\le j\le6.
\tag{12}
$$

Since $k<V$, restriction injects $H^0(W,\mathcal O_W(1))$ into $H^0(\Sigma,\mathcal O_\Sigma(1))$, whose dimension is $p$. Ambient forms already have that dimension, so $W$ is linearly normal. The argument does not require normality of either image.

The general curve section of $W$ is an integral nondegenerate curve in $\mathbf P^b$ of degree $k$. In the interval $b\le k<2b-1$ implied by (11), Castelnuovo gives arithmetic genus at most $k-b$. Resolve a general hyperplane surface $Y$ of $W$ and pull back its hyperplane divisor to a nef big $A$ on the smooth resolution. A general member $C\in|A|$ is smooth and has

$$
A^2=k,\qquad g(C)\le k-b,\qquad \dim|A|\ge b+1.
\tag{13}
$$

[Ciliberto–Russo, *Varieties with minimal secant degree and linear systems of maximal dimension on surfaces*, Theorem 7.3](https://www.iris.unict.it/retrieve/dfe4d227-0ee7-bb0a-e053-d805fe0a78d9/Advances.pdf#page=39) gives $\dim|A|\le3g(C)+5+\epsilon$, where $\epsilon=1$ only for genus one, unless the polarized surface is an $h$-scroll with $h\le1$. If $g(C)\ne1$, (11)–(13) give

$$
3g(C)+5\le3(k-b)+5\le b<\dim|A|.
\tag{14}
$$

For genus one its upper bound is nine, also impossible. Thus the surface is such a scroll. Nef-big Hodge index excludes $h=0$, and $h=1$ supplies a covering family of rational curves mapping isomorphically to projective lines on $Y$.

The existing [line-incidence and Segre argument](primary-canonical-image-scroll-exclusion.md#sectional-genus-three-addendum) now applies without a fixed genus bound. Lines covering a general hyperplane surface produce a covering component of lines on $W$ of dimension at least three. The high ambient dimension excludes the linear-space and quadric alternatives, so $W$ is a scroll by planes.

Finally the existing coordinate-ring quartic estimate gives

$$
h_W(4)\ge20p-45,
\qquad
h_\Sigma(4)\le h^0(S,4K_S)
=19p+19-6j.
\tag{15}
$$

Since $p\ge243$, a quartic contains $\Sigma$ but not $W$. The plane-ruling, adjunction and descent argument in the same note supplies a free genus-three pencil on $S$, contrary to the accepted nonfibred selector obstruction. This contradiction proves (2). It uses the general Ciliberto–Russo theorem, rather than claiming a new case of the symmetric-position conjecture.

## A general reduced quadratic section forces nonpurity

Now impose the endpoint and let $R=\mathbf C[Z]$. Choose a general codimension-four linear subspace $\Lambda\cong\mathbf P^{b-1}$, defined by four regular linear parameters of $R$, and write $A=R/(t_1,t_2,t_3,t_4)$. Suppose the projective quadratic scheme of $A$ is finite reduced of length $s\le b+4$, with $s>0$.

Restriction of the homogeneous ideal gives exactly $I_A(2)$ in degree two. Thus

$$
Q(Z)\cap\Lambda=\operatorname{Proj}\bigl(\mathbf C[\Lambda]/(I_A(2))\bigr)
\tag{16}
$$

scheme-theoretically. Because $\Lambda$ is general for the fixed quadratic scheme, a nonempty finite intersection proves that its largest component dimension is four. The sum of degrees of its four-dimensional components, counted with their generic multiplicities, is $s$. Consequently each integral fourfold component $U$ satisfies

$$
\deg U\le s\le b+4<\frac{4b-4}{3}
\tag{17}
$$

in the large-$b$ selector range. Equation (2) says that none contains $Z$. Since $Z$ is integral of dimension three, any irreducible component of $Q(Z)$ containing it must consequently be three-dimensional and equal to $Z$. There are also four-dimensional components, proving (3).

This argument does not infer that the fourfold components contain $Z$ merely because they appear after cutting the quadratic hull. That missing implication is exactly what purity would supply. Thus an unmixed quadratic hull would exclude the displayed general-reduction branch; no such unmixedness theorem is presently available here.

## Remaining issue

The strong Lefschetz property, low middle-catalecticant excess, quadratic-and-cubic generation and a reduced small quadratic hull all coexist in arbitrary Artinian embedding dimension. Their geometric lift must respect more information: when these algebras occur as general reductions, the endpoint's quadratic hull must have the mixed dimension structure (3). The restriction that full lifted quadrics have no rank at most four is also still substantive; taking an Artinian quotient can lower quadratic rank, so that restriction cannot be imposed unchanged on (6).

Neither the existence of a threefold lift with this nonpure hull nor its exclusion is proved. The general host bound (2) applies to every free high-Chern selector independently of this algebraic construction.

## Current follow-up

The [quadratic saturation obstruction](endpoint-quadratic-saturation-obstruction.md) excludes the displayed power-sum family as a general endpoint reduction: its quadratic ring has positive depth, which lifts through the four general parameters and forces the full hull to be Cohen–Macaulay and pure. More generally, a finite quadratic section of length $s$ with $3s\le4b-5$ must have nonzero irrelevant torsion. The [component-span theorem](endpoint-quadratic-component-span.md) separately forces every degenerate integral fourfold in the full hull to span at most $\mathbf P^{\lfloor(b+10)/3\rfloor}$. These statements strengthen the geometric lifting restriction without eliminating all endpoint quartics.
