# Low degree canonical fibres and field descent

Date: 2026-10-28. Starting state: `d178348`. Status: new globalization of geometric deck groups and a cyclic-quartic boundedness alternative, pending separate mathematical review. These results apply to specified low-degree generic canonical maps in the zero-irregularity cubic investigation; their hypotheses have not been produced for every residual source.

The detailed proofs and exact quartic limitation are in [low-degree-generic-map-descent.md](low-degree-generic-map-descent.md). The boundedness inputs are the inherited finite birational quotient theorem and bounded-generic-surface-volume theorem. Geometric Galoisness is not assumed to imply that deck transformations already act over the generic base field.

## The actual generic surface

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Consider an actual rational fibration onto a curve, with geometrically connected generic surface over $k=\mathbf C(B)$. Let $S$ be its geometric minimal model, of general type.

Assume the **complete canonical map** of $S$ is generically finite onto a geometrically uniruled surface and is geometrically Galois. Let $D$ be its geometric deck group. The action of $D$ on $H^0(S,K_S)$ is scalar through a nontrivial character

$$
\chi:D\longrightarrow\mu_{|D|}.
\tag{1}
$$

Scalarity follows because the deck group fixes the nondegenerate canonical image pointwise. Nontriviality follows because invariant canonical forms descend to the quotient, while a smooth model of the uniruled image has geometric genus zero.

## A geometric cubic group becomes a source-field group

For $\sigma\in\operatorname{Gal}(\bar k/k)$ and $g\in D$, the canonical character satisfies

$$
\chi(\sigma g\sigma^{-1})=\sigma(\chi(g))=\chi(g),
\tag{2}
$$

because all roots of unity lie in $\mathbf C\subset k$. If $\chi$ is faithful, (2) fixes each deck element individually. Every geometric deck automorphism therefore descends over $k$ and becomes an actual element of $\operatorname{Bir}(X)$.

In particular, if $D=C_3$, its nontrivial character is automatically faithful. Writing $R$ for the generic canonical image field, including $k$, one obtains

$$
\boxed{\mathbf C(X)/R\text{ is genuinely cyclic of degree three}.}
\tag{3}
$$

The quotient has geometrically uniruled generic surface and hence is uniruled. The inherited finite birational quotient theorem gives a uniform Hodge bound for $X$. The same argument works for any prime-degree geometric Galois canonical map with the stated uniruled image; it does not require a chosen geometric generator to be defined over $k$ in advance.

For an optimized degree-three rationally connected subfield whose old normal closure is of general type, (3) is an actual improvement. Outside the already bounded infinite-fundamental-group source class, the new uniruled target is rationally connected by the inherited Kollár–Larsen reduction. Its degree stays three, but its normal closure is $\mathbf C(X)$ itself and has canonical volume zero. Thus the positive secondary minimum cannot persist in this geometric cyclic-cubic sector.

## A free canonical cyclic quartic is bounded

Suppose $D=C_4$ and the geometric minimal surface has base-point-free $|K_S|$. The nontrivial character (1) has order four or two.

If it has order four, it is faithful and the same argument descends the entire group. The uniruled quotient then gives the inherited Hodge bound.

If it has order two, let $g$ generate $C_4$, put $p=p_g(S)\ge3$ and $q=q(S)$. Freeness forces $\det(dg)=-1$ at every fixed point. Order four excludes fixed curves; the only isolated tangent types are $(i,i)$ and $(-i,-i)$. Their contributions to the holomorphic Lefschetz number of $\mathcal O_S$ are purely imaginary. Taking real parts gives

$$
\operatorname{Re}\operatorname{Tr}(g\mid H^1(\mathcal O_S))=1-p.
$$

Since the trace is a sum of $q$ roots of unity,

$$
q\ge p-1,
\qquad
\boxed{\chi(\mathcal O_S)\le2,\qquad K_S^2\le18.}
\tag{4}
$$

The second inequality is Bogomolov–Miyaoka–Yau. The intrinsic generic-surface volume is therefore bounded, so [generic-fibre-support-production.md](generic-fibre-support-production.md) gives a uniform Hodge bound for $X$. The base curve is rational because $H^1(X,\mathcal O_X)=0$.

Consequently the **entire free-canonical geometric cyclic-quartic sector with uniruled image is bounded**, without an assumption on the generic surface's irregularity. Either the whole deck group globalizes or the generic canonical volume is at most eighteen. The second branch does not assert that the generator descends.

This freeness concerns the canonical system of the actual generic minimal surface. It is not a consequence of zero irregularity of a threefold normal closure.

## The quartic twist has a genuine residual obstruction

For a Klein-four canonical cover, the nontrivial character has an order-two kernel. Its kernel involution always descends, but fixes the source Calabi–Yau volume form. The inherited regularization makes its quotient canonical with trivial Cartier canonical divisor, so that quotient is nonuniruled. This automatic involution alone does not supply the required uniruled lower field.

The two other involutions can still be exchanged by base-field monodromy. Different traces in some pluricanonical degree would exclude the exchange. However, if $q(S)=0$ and $|K_S|$ is free, the detailed Lefschetz calculation gives, for both involutions $b,c$,

$$
\operatorname{Tr}(b\mid H^0(S,mK_S))
=\operatorname{Tr}(c\mid H^0(S,mK_S))
=(-1)^m(2m-1)(p_g(S)-1),\qquad m\ge2.
\tag{5}
$$

The degree-zero and degree-one traces also agree. Thus the full graded character cannot distinguish the possible exchange in that scope. This does not establish that a geometric exchange or a nontrivial arithmetic twist exists; it identifies a precise limit of character-based descent.

For a non-Galois quartic canonical map with dihedral geometric normal closure, the unique geometric deck involution likewise descends, but its index-two invariant field need not be the uniruled index-four canonical image. No degree-two rationally connected replacement follows from the normalizer calculation alone.

## Relation to the residual minimum selector

These results close geometric cyclic-cubic and the stated cyclic-quartic generic canonical-map branches through actual source-field actions or a bounded intrinsic generic volume. They do not force the canonical map of an arbitrary zero-irregularity $S_3$ orbit surface to be Galois or to have uniruled image.

The actual generic orbit surface must also remain distinct from a general section of a free birational minimum movable-volume selector $H$. Such an $H$-section has birational complete canonical map: restriction of the birational $|H|$ map is the canonical map of the section. Its degree is one, so the deck-group argument supplies no involution there. No identification of that minimum-selector surface with a degree-three or degree-four orbit surface is made.

No bound for the free/no-Francia residual $\lambda=\delta$ is obtained from the character criterion, and no field change at an arbitrary non-klt half-branch centre is proved. The non-Galois generic cubic, the unresolved quartic twists, and the birational canonical-image branch remain the relevant gaps.
