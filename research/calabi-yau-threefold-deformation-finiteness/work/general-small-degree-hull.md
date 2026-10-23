# A bound from a small-degree fourfold hull

Date: 2026-10-23. Status: a uniform projective-geometric bound, a stronger Cohen–Macaulay variant, and a further consequence for complete quasi-étale double maps. These deductions await independent review. Existence of the required hull is not asserted for every quadratic deficit, and unrestricted deformation finiteness remains unresolved.

Subsequent update: [integral section algebra and deformation](general-double-map-integral-selection.md) bounds the free residual normalization module by six quadratic generators, and proves that all Perazzo obstruction algebras below are smoothable. Artin smoothability therefore does not supply the missing hull. Double maps with nontrivial deck action on third cohomology can instead leave degree two under deformation; cohomologically trivial involutions remain possible.

## Uniform hull theorem

Let \(X\) be a smooth projective threefold with \(q(X)=0\) and \(\rho(X)=1\). Let \(H\) be an ample line bundle generating the free numerical Picard lattice. Suppose its complete rational map has three-dimensional image

\[
\varphi_H:X\dashrightarrow V\subset\mathbb P^{s-1},
\qquad s=h^0(X,H),
\qquad a=\deg V.
\tag{1}
\]

Suppose an integral fourfold \(W\) in the same projective space contains \(V\), and put

\[
r=s-4,
\qquad e=\deg W.
\]

**Theorem.** If, for an integer \(k\ge0\),

\[
a>e,
\qquad e\le r+k,
\tag{2}
\]

then

\[
s\le4k+9.
\tag{3}
\]

Neither normality nor the Cohen–Macaulay property of \(W\) is required. The map in (1) may have a base locus and need not be birational. The source need not have trivial canonical bundle.

The proof handles all degree excesses \(k\) at once. Its ingredients are a general linear curve section, normalization, Hartshorne's self-intersection theorem on a smooth surface, and the completeness and primitivity of (1).

### Curve section and normalization

Suppose, to the contrary, that \(s>4k+9\). Thus

\[
r>4k+5,
\qquad r\le e\le r+k<2r-1.
\tag{4}
\]

The lower bound for \(e\) is the degree-codimension inequality. A general codimension-three linear section

\[
\overline C=W\cap\mathbb P^r
\]

is an integral nondegenerate curve of degree \(e\). General hyperplane sections remain nondegenerate: the ideal restriction sequence and \(H^1(\mathcal I_T)=0\) for an integral projective variety \(T\) give this successively. In the range (4), the Castelnuovo bound reads

\[
p_a(\overline C)\le e-r\le k.
\tag{5}
\]

We need the geometric genus and the codimension-one normalization defect, rather than an assumption that this curve is already smooth. Let

\[
\nu:W^\nu\longrightarrow W,
\qquad Q=\nu_*\mathcal O_{W^\nu}/\mathcal O_W.
\]

Write \(D_i\) for the divisorial components of the nonnormal locus, with generic lengths \(\delta_i\ge1\) in \(Q\). Remove a closed subset of dimension at most two so that \(W\) is Cohen–Macaulay, \(W^\nu\) is smooth, and \(Q\) is Cohen–Macaulay on its divisorial support over the remaining locus. This is possible because the local rings at generic divisorial points are one-dimensional domains, and the corresponding finite-length normalization quotients are Cohen–Macaulay. Openness and generic freeness give the stated removal.

The general three hyperplanes avoid that removed subset and form a regular sequence on the modules involved. Tensoring the normalization sequence therefore gives

\[
0\longrightarrow\mathcal O_{\overline C}
\longrightarrow(\nu_C)_*\mathcal O_C
\longrightarrow Q|_{\overline C}
\longrightarrow0,
\tag{6}
\]

where \(C\) is smooth and is the normalization of \(\overline C\). Consequently

\[
p_a(\overline C)-g(C)
=\sum_i\delta_i\deg D_i\le k.
\tag{7}
\]

In particular, no divisorial component of the nonnormal locus can contain \(V\): it has degree at most \(k\), whereas \(a>e>k\). The remaining bad locus has dimension at most two. Thus \(V\) meets the normal smooth locus of \(W\), and has a well-defined strict transform on a resolution

\[
\pi:Z\longrightarrow W^\nu\longrightarrow W,
\qquad L=\pi^*\mathcal O_W(1).
\tag{8}
\]

Choose the resolution to be an isomorphism over that smooth locus. Then \(L\) is globally generated, nef and big, \(L^4=e\), and the strict transform \(\widetilde V\) satisfies \(L^3\widetilde V=a\). The rational map from \(X\) lifts to \(Z\) at its generic point.

### A ruled surface section

Take a smooth general ladder

\[
Z\supset T\in|L|\supset S\in|L|_T\supset C\in|L|_S.
\tag{9}
\]

Its final curve is the smooth normalization used above, and

\[
C^2_S=e>4k+5\ge4g(C)+5.
\tag{10}
\]

[Hartshorne, *Curves with high self-intersection on algebraic surfaces*, Theorem 4.1](https://www.numdam.org/item/PMIHES_1969__36__111_0.pdf#page=13) says that a smooth curve satisfying the strict inequality in (10) is a section of a geometrically ruled surface after a birational modification which is an isomorphism near the curve. The same statement is recorded as Theorem 2.5 in [Ciliberto–Dedieu, *Extensions of curves with high degree with respect to the genus*, published version](https://arxiv.org/pdf/2304.01851v4#page=6).

It follows that \(S\) is ruled with base genus

\[
g:=g(C)=q(S),
\]

and a general ruling curve \(\gamma\) has \(L\gamma=C\gamma=1\). Birational modifications away from \(C\) do not change this intersection.

Kawamata–Viehweg vanishing and Serre duality along the first two steps of (9) give

\[
H^1(Z,\mathcal O_Z)\simeq H^1(T,\mathcal O_T)
\simeq H^1(S,\mathcal O_S),
\qquad q(Z)=g.
\tag{11}
\]

Indeed, for a smooth ladder member of dimension at least three, the two needed groups \(H^1(\mathcal O(-L))\) and \(H^2(\mathcal O(-L))\) are dual to positive-degree cohomology of \(K+L\) and vanish. The same argument with holomorphic one-forms identifies the induced Albanese map up to isogeny.

### The irregular alternative

Suppose \(g>0\). The Albanese image of \(S\) is a curve. By (11), its map to \(\operatorname{Alb}(Z)\) is an isogeny on Albanese varieties. The Albanese image of \(Z\) must also be a curve: a general complete-intersection surface for the free big system \(L\) would otherwise have Albanese image of dimension two. This can be checked on the open locus where (8) is an isomorphism, by general linear sections.

Let

\[
f:Z\longrightarrow B
\]

be the Stein factorization of this Albanese map. Its general fiber \(F\) is smooth, with \(L|_F\) globally generated and big. Two general members of \(|L|_F\) have smooth connected intersection: successive divisor sequences and Kawamata–Viehweg vanishing give connectedness. Hence \(f|_S\) has connected general fibers. Since the Albanese pencil of the ruled surface \(S\) is its ruling, its general fiber is \(\gamma\). Therefore

\[
L^3F=L\cdot(S\cap F)=L\gamma=1.
\tag{12}
\]

Resolve the rational lift \(X\dashrightarrow Z\). Its composition with the Albanese map is constant, because irregularity remains zero under resolution and a variety of irregularity zero has no nonconstant map to an abelian variety. Thus \(\widetilde V\) is contained in a fiber of \(f\). All fibers have total \(L^3\)-degree one by (12); nefness makes the degree of each component nonnegative. But \(L^3\widetilde V=a>e\ge1\), a contradiction.

This uses the actual Albanese map of the fourfold resolution. It does not infer that a ruling on one surface section automatically extends to a ruling of the fourfold.

### The rational alternative and completeness

It remains that \(g=0\), so every variety in the ladder (9) has irregularity zero. Restriction in the sequences

\[
0\longrightarrow\mathcal O\longrightarrow\mathcal O(L)
\longrightarrow\mathcal O_{\text{next}}(L)\longrightarrow0
\]

is then surjective on sections. Since \(C\simeq\mathbb P^1\) and \(\deg L|_C=e\),

\[
h^0(Z,L)=e+4.
\tag{13}
\]

Completeness on \(X\) forces

\[
H^0(Z,L)\hookrightarrow H^0(X,H).
\tag{14}
\]

For clarity, the map in (14) also works when \(|H|\) is not free. A primitive complete system with at least two sections has no fixed divisor, since every member is integral. Outside its codimension-two base locus, the map to \(W\) lifts to \(W^\nu\): the component of the finite fiber product dominating this normal open subset of \(X\) is finite birational and hence an isomorphism. Sections of \(L\), which descend to \(W^\nu\), pull back to regular sections of \(H\) there and extend across codimension two on \(X\). If a nonzero section restricted to zero, its divisor on \(W^\nu\) would contain the strict transform of \(V\), although its degree is \(e<a\). This proves injectivity.

The original ambient linear forms already give \(s\) independent sections of \(L\). Thus (13)–(14) give \(s=e+4\), and \(W\) has minimal degree in \(\mathbb P^{s-1}\).

The primitive ruling restriction from the [earlier hull lemma](general-quasietale-deficit.md#small-quadratic-deficit-hull) now gives \(s\le8\). Explicitly, on a rational normal fourfold scroll each positive coordinate-block degree is at most one: a coordinate hyperplane containing several general ruling fibers would pull back to a reducible primitive \(H\)-divisor. The cone over the Veronese surface and the quadric alternatives have ambient dimension at most seven as well. This contradicts \(s>4k+9\), and proves (3).

## A Cohen–Macaulay strengthening

There is also a shorter, sharper module argument when \(W\) is arithmetically Cohen–Macaulay. It is independent of the normalization and ruled-surface proof.

Suppose

\[
a_2(W)=\binom r2-j,
\qquad r>j+1,
\qquad j\ge2,
\qquad a>2j-2.
\tag{15}
\]

The elementary quadric inequality [Park, equation (1.1)](https://arxiv.org/pdf/1909.04859v1#page=2) gives \(e\le r+j\). The nonnegative Hilbert numerator of the Cohen–Macaulay coordinate ring \(R\) starts with \((1,r-1,j)\), whose sum is already \(r+j\). Hence

\[
\operatorname{HS}_R(t)=\frac{1+(r-1)t+jt^2}{(1-t)^5}.
\tag{16}
\]

Canonical-module duality gives

\[
\operatorname{HS}_{\omega_R(3)}(t)
=\frac{j+(r-1)t+t^2}{(1-t)^5}.
\tag{17}
\]

In particular \(h^0(W,\omega_W(3))=j\). The canonical module is torsion-free of rank one. Any nonzero degree-zero section therefore injects \(R\) into \(\omega_R(3)\), with cokernel \(Q_u\) of Hilbert series

\[
\operatorname{HS}_{Q_u}(t)
=\frac{(j-1)(1+t)}{(1-t)^4}.
\tag{18}
\]

The depth lemma makes this cokernel Cohen–Macaulay of dimension four as a graded module. Its projective support is consequently pure of dimension three, with cycle degree

\[
b=2j-2.
\tag{19}
\]

Take two independent sections \(u,v\). No nonzero linear combination can have cokernel supported on \(V\), because \(a>b\). Thus each such section generates the canonical module at the generic point of \(V\). The residue of \(v/u\) in \(\mathbb C(V)\) is nonconstant: otherwise \(v-\lambda u\), for a constant \(\lambda\), would fail to generate there, making \(V\) a cokernel component.

The corresponding pencil of cokernel cycles therefore cuts a covering family of surfaces on \(V\). On an open neighborhood of its generic point this is simply the zero locus of \(v/u-\lambda\), where \(u\) trivializes the rank-one sheaf. Each such surface lies in an integral threefold of degree at most \(b\), spanning at most \(\mathbb P^{b+2}\). Its pullback contains a prime divisor of \(X\). Restricting the complete primitive section space to that divisor has kernel of dimension at most one, so

\[
s\le b+4=2j+2.
\tag{20}
\]

The rank-one canonical-module argument does not require normality or a Cartier canonical divisor. It also resolves the possible disjointness of a single small adjoint divisor and \(V\): the pencil and the degree inequality force a nonconstant restriction, rather than assuming that two arbitrary divisors intersect.

## Application to the double-cover residual

Use the notation of the [complete quasi-étale double-cover calculation](general-quasietale-deficit.md):

\[
d=H^3,\qquad c=c_2(X)H,\qquad
k=10-c/4\in\{0,\ldots,10\},\qquad r=s-4.
\]

The image \(V\) has

\[
a=\deg V=3r+k+2,
\qquad a_2(V)=\binom r2-j,
\qquad 0\le j\le k.
\tag{21}
\]

Whenever there is an integral fourfold \(W\supset V\) with the same quadratic equations, the quadric inequality gives \(e\le r+j\) once \(r>j+1\). In particular \(a>e\), and the uniform hull theorem applies. Allowing the small values of \(r\) separately gives

\[
s\le4k+9,
\qquad
d=6s-c/2\le294-\frac{13}{2}c.
\tag{22}
\]

Thus a hull-existence theorem for the whole remaining bounded-deficit range would give \(d\le294\) for all the primitive rank-one complete quasi-étale double maps. This is a conditional consequence, not the current unconditional conclusion.

The exact available source has a smaller scope. [Park, Theorem 1.4](https://arxiv.org/pdf/1909.04859v1#page=3) produces the required hull only for \(j\in\{0,1,2,3\}\), with the stated codimension and degree hypotheses. For \(j=3\), those are \(r\ge6\) and \(a\ge2r+9\). They hold if \(c=28\), \(k=3\), and \(s>21\). Then (3) contradicts \(s>21\). We obtain the unconditional additional bound

\[
\boxed{c_2(X)H=28\quad\Longrightarrow\quad H^3\le112.}
\tag{23}
\]

Together with the earlier \(c=40,36,32\) bounds, a hypothetical unbounded double-map sequence now satisfies \(c\le24\). More generally, in such a sequence the actual quadric deficit must satisfy \(j\ge4\): a fixed \(j\le3\) would provide a hull and (22) would bound the whole subsequence.

## Divisorial nonnormality disappears at large degree

The special double-cover geometry gives an additional restriction without assuming a hull.

**Proposition.** In (21), if \(r>k+1\), the normalization map \(Y\to V\) is an isomorphism in codimension one.

Take two general hyperplanes. Their inverse image \(C\subset Y\) is smooth: the singular locus of the canonical quotient has dimension at most one, so the complete intersection avoids it. Adjunction and restriction of the complete section space give

\[
K_C=2A|_C,
\qquad \deg A|_C=a=3r+k+2,
\qquad g(C)=a+1,
\qquad h^0(C,A|_C)=r+2.
\tag{24}
\]

Its image \(\overline C\subset\mathbb P^{r+1}\) is integral and nondegenerate, and \(C\) is its normalization. In the range \(r>k+1\), the Castelnuovo division has quotient three and remainder \(k+1\). Hence

\[
p_a(\overline C)\le3r+3k+3,
\qquad
\delta(\overline C)=p_a(\overline C)-g(C)\le2k.
\tag{25}
\]

Let \(D_{\mathrm{red}}\) be the reduced divisorial inverse image in \(Y\) of the nonnormal locus of \(V\). General hyperplanes meet only the generic divisorial strata and avoid all the higher-codimension bad loci. At a singular point \(z\) of the resulting curve, the number \(b_z\) of geometric branches satisfies \(\delta_z\ge b_z-1\). Since \(\delta_z\ge1\), this implies \(b_z\le2\delta_z\), including the unibranch case. Counting the preimages on \(C\) therefore gives

\[
A^2D_{\mathrm{red}}\le2\delta(\overline C)\le4k.
\tag{26}
\]

This uses only the reduced divisorial support and the elementary branch-count inequality. It does not assume that the image curve is Gorenstein or identify a conductor exponent with its delta invariant.

If \(D_{\mathrm{red}}\ne0\), its pullback under the finite quasi-étale map \(f:X\to Y\) is a nonzero effective integral Cartier divisor on the smooth \(X\). Primitivity and Picard rank one give \(f^*D_{\mathrm{red}}\equiv mH\) for some integer \(m\ge1\). The degree-two projection formula yields

\[
A^2D_{\mathrm{red}}
=\frac12H^2f^*D_{\mathrm{red}}
=ma\ge a.
\tag{27}
\]

But \(a=3r+k+2>4k\) when \(r>k+1\), contradicting (26). Thus no divisorial nonnormality remains. This does not prove normality in codimension two, the \(S_2\) property of \(V\), or normal generation of \(A\).

## A limit of the Gorenstein Hilbert data

The need for geometric input persists even if one adds standard generation and the Cohen–Macaulay and Gorenstein properties to the formal Hilbert numerator. There are nonreduced graded algebras with

\[
h=(1,r,r+k,r,1)
\tag{28}
\]

for every \(k\in\{4,\ldots,10\}\) and arbitrarily large \(r\), whose quadratic zero locus after a polynomial extension has projective dimension only three.

Here is an explicit apolar construction. For \(m\ge3\), use variables \(y_1,\ldots,y_m\) and \(x_I\) indexed by three-element subsets of \(\{1,\ldots,m\}\), and set

\[
F_m=\sum_{|I|=3}x_I\prod_{i\in I}y_i.
\tag{29}
\]

Its apolar algebra is standard graded Artinian Gorenstein of socle degree four. The independent first derivatives give \(r_m=\binom m3+m\). The second derivatives split into two independent spaces: the \(\binom m2\) squarefree quadratic monomials in the \(y_i\), and the \(\binom m2\) sums \(\sum_{k\notin\{i,j\}}x_{\{i,j,k\}}y_k\). Their monomial supports distinguish all members of the second set. Therefore the Hilbert vector is

\[
\left(1,\binom m3+m,2\binom m2,\binom m3+m,1\right).
\tag{30}
\]

For \(m=7\), this has \((r,h_2-r)=(42,0)\); for \(m=5\), it has \((15,5)\). The squarefree monomial quartic in four variables has \((r,h_2-r)=(4,2)\). Taking sums of these forms in disjoint sets of variables adds their Hilbert functions in degrees one, two and three, while the degree-zero and socle dimensions remain one. Every integer from four to ten is a nonnegative combination of two and five. Adding arbitrarily many \(F_7\) blocks then gives (28) with unbounded \(r\).

Every variable occurs with exponent at most one in the resulting quartic. Thus its annihilator contains the square of every dual variable. The common affine zero locus of all its quadrics is the origin. If \(A_F\) is its apolar algebra, the polynomial extension

\[
R=A_F[t_0,t_1,t_2,t_3]
\tag{31}
\]

is a standard graded Cohen–Macaulay Gorenstein ring with Hilbert series

\[
\operatorname{HS}_R(t)
=\frac{1+rt+(r+k)t^2+rt^3+t^4}{(1-t)^4}.
\tag{32}
\]

It has the same formal degree \(3r+k+2\) and quadric count \(\binom r2-k\) as the double-map image data. But the common projective zero locus of its quadrics is just the linear \(\mathbb P^3\) in the four \(t\)-coordinates. There is no four-dimensional hull at all.

These rings are nonreduced and are not domains. They are not Calabi–Yau examples or counterexamples to the desired geometric hull statement. They show precisely why integrality, the actual cover algebra, or other source geometry cannot be discarded in a purely Hilbert-function argument.

## Remaining hull question

The structural progress is the uniform treatment of every existing small-degree hull, including nonnormal and non-Cohen–Macaulay ones, together with the removal of divisorial nonnormality from the large double-map image. The remaining issue is existence of a hull for the actual integral images with \(4\le j\le k\le10\).

The more recent [Han–Kwak–Lee, *Hierarchical structure of graded Betti numbers in the quadratic strand*, arXiv:2512.14454v2, Definition 1.2, Conjecture 1.4 and Theorem D](https://arxiv.org/pdf/2512.14454v2#page=4) still states the relevant Eisenbud–Harris/Petrakiev containment assertion as a conjecture. Its applicable higher-hierarchy condition includes degree greater than \(2^r\) in our codimension notation. The degree in (21) grows only linearly with \(r\), so that theorem does not supply the missing hull here.

Neither the full containment conjecture nor a general near-Castelnuovo pencil conjecture is assumed. The uniform hull bound and (23) are unconditional deductions under their stated geometric hypotheses; the number 294 in (22), when asserted for every complete double map, remains conditional on a new hull-existence result.
