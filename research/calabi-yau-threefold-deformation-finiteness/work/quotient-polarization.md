# A very ample Chern-number obstruction to infinite fundamental group

Date: 2026-10-12. Status: derived proposition using the established type A/type K classification. This gives a necessary condition for a hypothetical smooth Calabi–Yau realization of a candidate Hilbert polynomial; it does not construct such a realization.

## Proposition

Let \(X\) be a smooth connected projective threefold with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), and let \(L\) be a very ample line bundle.

If \(\pi_1(X)\) is infinite, then either

\[
c_2(X)\cdot L=0
\]

or

\[
c_2(X)\cdot L\ge18.
\]

Consequently, the condition \(c_2(X)\cdot L=12\) forces \(\pi_1(X)\) to be finite. No Picard-number hypothesis is needed. The lower bound \(18\) is not claimed to be attained.

## Source input

Use the classification already recorded in [the fundamental-group reduction](quotient-reduction.md). For type K, write its minimal splitting cover as

\[
q:S\times E\longrightarrow X=(S\times E)/G,
\qquad
G=H\rtimes\langle\iota\rangle,
\qquad |G|=2|H|.
\]

Here \(S\) is a projective K3 surface and \(E\) an elliptic curve. The subgroup \(H\) acts symplectically on \(S\) and faithfully by translations on \(E\). Every element of \(G\setminus H\) acts on \(S\) as a fixed-point-free Enriques involution. The possibilities for \(H\) are

\[
C_1,\ C_2,\ C_2^2,\ C_3,\ C_4,\ C_5,\ C_6,\ C_2\times C_4.
\]

These action statements are [Hashimoto–Kanazawa, Proposition 3.3](https://arxiv.org/html/1409.7601v3#S3); the completed list is their Theorem 1.1/3.1, with the spurious \(C_3^2\) case excluded by Theorem 3.20. Their Theorem 2.8 records that every nonidentity finite-order symplectic K3 automorphism has a fixed point.

## Pullback and Chern number

Set \(\widetilde L=q^*L\). Every line bundle on \(S\times E\) splits as an external product

\[
\widetilde L\simeq p_S^*A\otimes p_E^*M.
\]

For completeness, restrictions of \(\widetilde L\) to the elliptic fibers define a morphism \(S\to\operatorname{Pic}^b(E)\), for a fixed integer \(b\). Since the Albanese variety of a K3 surface is zero, this morphism is constant. Twisting by the inverse pullback of the resulting \(M\), the see-saw principle identifies the remainder with \(p_S^*A\). Thus the factorization is available for the actual pullback line bundle and does not assume independent descent of either factor.

Let \(b=\deg M>0\). Equivalently, \(b\) is the degree of \(\widetilde L\) on any \(\{p\}\times E\), which is constant as \(p\) varies.

Because \(q\) is étale and \(T_E\) is trivial,

\[
q^*c_2(X)=c_2(S\times E)=p_S^*c_2(S).
\]

Since \(\int_Sc_2(S)=24\), projection and intersection give

\[
|G|\,c_2(X)\cdot L
=\int_{S\times E}p_S^*c_2(S)c_1(\widetilde L)
=24b.
\]

Hence

\[
c_2(X)\cdot L=\frac{12b}{|H|}.
\tag{1}
\]

Only the degree on the elliptic factor enters this identity.

## An embedded elliptic curve

Let \(k\) be the maximum order of an element of \(H\). If \(H\ne C_1\), choose \(h\in H\) of order \(k\) and \(p\in S^h\). Such \(p\) exists by the fixed-point fact above. If \(H=C_1\), put \(k=1\) and choose any \(p\in S\).

Write

\[
G_p=\{g\in G:g(p)=p\}.
\]

All elements of \(G\setminus H\) are fixed-point-free on \(S\), so \(G_p\subset H\). Its action on \(E\) is therefore by translations, and is faithful. Also \(\langle h\rangle\subset G_p\) when \(H\ne C_1\), giving \(|G_p|\ge k\); the same inequality holds in the trivial case.

Consider the reduced image

\[
C_p=q(\{p\}\times E)\subset X.
\]

This is a smooth embedded elliptic curve, isomorphic to \(E/G_p\). Indeed, the full inverse image of \(C_p\) is the union of the mutually disjoint fibers \(\{g(p)\}\times E\). Quotienting this invariant union by the free action of \(G\) identifies it with \(E/G_p\). Since \(q\) is finite étale, the embedding and smoothness can be checked on that disjoint inverse image. In particular, no normalization-versus-image ambiguity arises.

The restricted quotient map \(E\to C_p\) has degree \(|G_p|\). Consequently,

\[
b=|G_p|\deg(L|_{C_p}).
\tag{2}
\]

The restriction of a very ample line bundle to a closed subvariety is very ample. A very ample line bundle on a smooth elliptic curve has degree at least \(3\): degree \(1\) has only one section, while degree \(2\) has only two sections and cannot embed an elliptic curve in \(\mathbf P^1\). Thus (2) gives

\[
b\ge3|G_p|\ge3k.
\]

Combining with (1),

\[
c_2(X)\cdot L\ge\frac{36k}{|H|}.
\tag{3}
\]

One need not identify the full stabilizer \(G_p\), prove it cyclic, or assume that \(\widetilde L\)'s two factors descend separately.

## Group-by-group consequence

| Symplectic subgroup \(H\) | Maximum element order \(k\) | \(|H|/k\) | Necessary lower bound for \(c_2(X)\cdot L\) |
| --- | ---: | ---: | ---: |
| \(C_1,C_2,C_3,C_4,C_5,C_6\) | \(|H|\) | \(1\) | \(36\) |
| \(C_2^2\) | \(2\) | \(2\) | \(18\) |
| \(C_2\times C_4\) | \(4\) | \(2\) | \(18\) |

Thus every type K threefold satisfies \(c_2(X)\cdot L\ge18\).

For type A, take a finite étale cover \(p:A\to X\) by an abelian threefold. Since \(T_A\) is trivial,

\[
(\deg p)c_2(X)\cdot L=c_2(A)\cdot p^*L=0.
\]

Hence \(c_2(X)\cdot L=0\). Together with the type A/type K classification, this proves the proposition.

## Application and limitation

If the proposed Stanley–Reisner smoothing actually produced a smooth projective member of the research class with a very ample hyperplane bundle \(L\) and \(c_2(X)\cdot L=12\), this proposition would force its fundamental group to be finite. This conclusion is independent of any claim that \(\rho(X)=1\), and does not assert simple connectedness.

Very ampleness is essential to the proof. Mere ampleness only gives \(\deg(L|_{C_p})\ge1\), which replaces the bound \(18\) by \(6\) in the two noncyclic cases and does not rule out Chern number \(12\). Accordingly, the proposition must not be invoked for an arbitrary ample class.
