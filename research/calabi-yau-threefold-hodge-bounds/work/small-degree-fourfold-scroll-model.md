# Small-degree fourfold scroll model

Date: 2026-10-23. Status: geometric reduction with the bundle and normalization details included; pending separate mathematical review. No linear normality or normality assumption is imposed on the fourfold.

## Result

Let $b\ge17$, and let

$$
U\subset\mathbf P^{b+3}
$$

be an integral nondegenerate fourfold of degree $k$ satisfying $3k\le4b-5$. Then there are a smooth projective curve $B$, a rank-four vector bundle $E$ on $B$, and a subspace

$$
W\subseteq H^0(B,E),\qquad \dim W=b+4,
$$

which generates $E$, such that the induced morphism

$$
\mu:\mathbf P_B(E)\longrightarrow U\subset\mathbf P(W^*)
$$

is birational and restricts to a linear isomorphism on every fibre. Here $\mathbf P_B(E)$ parametrizes one-dimensional quotients. Moreover,

$$
\boxed{
\deg E=k,\qquad
g(B)\le k-b,\qquad
0\le h^0(B,E)-(b+4)\le k-b.
}
\tag{1}
$$

The conclusion permits contractions of sections, intersections of ruling spaces, and an incomplete ambient series. In particular, $k\le b+4$ satisfies the degree hypothesis for $b\ge17$, and then both the base genus and the deficiency of the ambient series are at most four. This specialization applies to a nondegenerate integral fourfold component of the endpoint quadratic hull whose degree is at most $b+4$.

## Surface section and line incidence

Put $N=b+3$. Nondegeneracy gives $k\ge N-4+1=b$. A general curve section $C_0$ of $U$ is integral and nondegenerate in $\mathbf P^{N-3}=\mathbf P^b$. Since $b\le k\le(4b-5)/3<2b-1$, the classical Castelnuovo bound gives

$$
p_a(C_0)\le k-b.
\tag{2}
$$

Take a general codimension-two linear section $Y$ of $U$, resolve it by $\sigma:\widetilde Y\to Y$, and put $A=\sigma^*\mathcal O_Y(1)$. The pulled-back ambient system is free and birational, $A$ is nef and big, and a general member is smooth and maps birationally onto $C_0$. Therefore

$$
A^2=k,\qquad
g(A)\le k-b,\qquad
\dim|A|\ge N-2=b+1\ge18.
\tag{3}
$$

[Ciliberto–Russo, *Varieties with minimal secant degree and linear systems of maximal dimension on surfaces*, Theorem 7.3 and the definition in §1.12](https://www.iris.unict.it/retrieve/dfe4d227-0ee7-bb0a-e053-d805fe0a78d9/Advances.pdf) bounds $\dim|A|$ by $3g(A)+5+\epsilon$, unless the polarized surface is an $h$-scroll with $h\le1$. If $g(A)\ne1$, that upper bound is at most $3(k-b)+5\le b$, contradicting (3); for genus one its upper bound is nine, also a contradiction. Hodge index excludes $h=0$, because $A$ is nef and big. Thus the surface has a covering family of smooth rational curves $F$ with $F^2=0$ and $AF=1$. The ambient system restricts to a free subsystem of $H^0(\mathbf P^1,\mathcal O(1))$, necessarily the complete one, so their images are projective lines on $Y$. The covering assertion also follows directly from $N_{F/\widetilde Y}\cong\mathcal O_{\mathbf P^1}$ and the unobstructed one-dimensional family of its deformations.

The Grassmannian $G$ of codimension-two planes in $\mathbf P^N$ has dimension $2N-2$. For a fixed line $\ell$, the subvariety of $G$ consisting of planes containing $\ell$ has dimension $2N-6$. If a component $\mathcal F$ of the Fano scheme of lines on $U$ has dimension $a$, its incidence with these planes consequently has dimension

$$
a+2N-6.
$$

For general $Y$, at least one of the finitely many Fano components supplies a one-dimensional family of lines covering $Y$. Such a component covers $U$: the general codimension-two section of a proper closed subset of $U$ has dimension at most one and cannot contain $Y$. Its incidence dominates $G$ with fibre dimension at least one. Hence

$$
a+2N-6\ge(2N-2)+1,
\qquad a\ge5.
\tag{4}
$$

The general-dimensional Segre theorem is stated in [Mezzetti–Portelli, *On threefolds covered by lines*, introduction, pp. 1–2](https://arxiv.org/pdf/math/0003213): on an integral $d$-fold a maximal covering component of lines has dimension at most $2d-2$; equality forces a linear space, and dimension $2d-3$ forces a quadric or a scroll by $\mathbf P^{d-1}$ over a curve. The quoted statement has no smoothness, normality, or generic reducedness assumption; the later main theorem of that paper has additional hypotheses and is not being used here. For $d=4$, (4) leaves the linear, quadric, and $\mathbf P^3$-scroll cases. Nondegeneracy in $\mathbf P^N$ with $N\ge20$ excludes the first two. Thus $U$ is swept out by a one-dimensional family of $\mathbf P^3$'s.

## Bundle and birationality

Take the closure of this ruling curve in $\operatorname{Gr}(4,N+1)$ and normalize it to obtain $B$. Pull back the universal subbundle and dualize it; this gives a rank-four quotient

$$
W\otimes\mathcal O_B\twoheadrightarrow E,
\qquad W=H^0(\mathbf P^N,\mathcal O(1)).
\tag{5}
$$

The resulting map $\mu:\mathbf P_B(E)\to\mathbf P(W^*)$ has image $U$, and every fibre maps isomorphically onto its ruling $\mathbf P^3$. Nondegeneracy makes the induced map $W\to H^0(B,E)$ injective.

Here is an elementary justification of birationality, avoiding an implicit convention about the word scroll. If a general point of $U$ lay on at least two ruling spaces, the incidence of triples $(s,t,x)$ with $s\ne t$ and $x\in\Lambda_s\cap\Lambda_t$ would dominate $U$. Distinct $\mathbf P^3$'s intersect in dimension at most two. A dominating incidence of dimension at least four therefore dominates the two-dimensional parameter space $B\times B$, and its general intersection has dimension two. By closedness, the ruling spaces meet pairwise in at least a plane.

A one-dimensional irreducible family of distinct $\mathbf P^3$'s meeting pairwise in a plane either lies in a fixed $\mathbf P^4$ or contains a fixed $\mathbf P^2$. To see this, fix two general members, let $K$ be their intersection plane and $M\cong\mathbf P^4$ their span. Any further member not contained in $M$ has intersection of dimension at most two with $M$; its plane intersections with the two chosen members must coincide and equal $K$. The parameter curve is thus the union of the two closed loci of members contained in $M$ and members containing $K$, and irreducibility forces one alternative. The first alternative makes $U$ linear. In the second, any two general members meet exactly in the fixed $K$, so a general point outside $K$ lies on a unique member, contradicting the proposed multiple coverage. Thus $\mu$ is birational.

Writing $\xi=\mathcal O_{\mathbf P(E)}(1)$, the projective bundle formula and birationality now give

$$
\deg E=\int_{\mathbf P(E)}\xi^4=\deg U=k.
\tag{6}
$$

## Base genus and incomplete series

Three general sections from the generating space $W$ are linearly independent in every fibre of $E$. Indeed, at a fixed point of $B$, rank at most two for a $4\times3$ matrix has codimension two; the additional one-dimensional choice of the point still leaves a proper incidence locus of triples. Consequently these sections fit into

$$
0\longrightarrow\mathcal O_B^3\longrightarrow E
\longrightarrow M\longrightarrow0,
\tag{7}
$$

with $M$ a line bundle. Their common zero locus as sections of $\xi$ on $\mathbf P(E)$ is precisely $\mathbf P(M)\cong B$. Its image is a general codimension-three linear section $C_0$ of $U$. Since $\mu$ is birational, this restriction is birational; the smooth proper curve $B$ is therefore the normalization of $C_0$. Equations (2) and (6) yield

$$
g(B)\le p_a(C_0)\le k-b.
\tag{8}
$$

Finally $\deg M=\deg E=k$, and a degree-$k$ line bundle on a smooth curve has at most $k+1$ sections. Equation (7) gives

$$
b+4=\dim W\le h^0(B,E)
\le3+h^0(B,M)\le k+4.
\tag{9}
$$

This proves the deficiency bound in (1). All three conclusions follow from the ambient generating subspace; replacing it silently by the complete space of sections is unnecessary.
