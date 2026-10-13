# Primitive canonical surfaces with the target Chern difference

Date: 2026-10-14. Status: an explicit unbounded family of smooth simply connected canonical surfaces, with primitive very ample canonical class and \(c_2-K^2=12\). A pencil obstruction proves that none can be a primitive ample divisor in a smooth Picard-one Calabi–Yau threefold. These are surface comparisons, not Calabi–Yau counterexamples.

## Construction

For an integer \(k\ge2\), put

\[
(a,b)=(3k+3,10k+13),\qquad
(c,e)=(9k+8,2k-1).
\tag{1}
\]

On \(Q=\mathbf P^1\times\mathbf P^1\), choose smooth transverse divisors

\[
B_1\in|\mathcal O_Q(2a,2b)|,
\qquad B_2\in|\mathcal O_Q(2c,2e)|.
\]

Let \(\pi:S_k\to Q\) be the simple bidouble cover given in the total space of \(\mathcal O_Q(a,b)\oplus\mathcal O_Q(c,e)\) by

\[
z^2=f,\qquad w^2=g,
\tag{2}
\]

where \((f=0)=B_1\) and \((g=0)=B_2\). Smoothness follows directly at a branch intersection from the local coordinates \(f=x,g=y\), for which \(x=z^2,y=w^2\). All four half-branch degrees are positive. Simple connectedness for this construction is the result recalled in [Catanese–Wajnryb, §2, p. 5, citing Catanese Proposition 2.7](https://arxiv.org/pdf/math/0405299#page=5).

Set

\[
U=a+c-2=12k+9,\qquad
V=b+e-2=12k+10=U+1.
\tag{3}
\]

The canonical bundle and cover algebra are

\[
K_{S_k}=\pi^*\mathcal O_Q(U,V),
\]

\[
\pi_*\mathcal O_{S_k}
=\mathcal O_Q\oplus\mathcal O_Q(-a,-b)
\oplus\mathcal O_Q(-c,-e)
\oplus\mathcal O_Q(-a-c,-b-e).
\tag{4}
\]

## Exact invariant

Since \(\pi\) has degree four and \((U,V)^2=2UV\),

\[
K_{S_k}^2=8UV.
\tag{5}
\]

Taking Euler characteristics in (4) gives

\[
\chi(\mathcal O_{S_k})=UV+ab+ce.
\]

The chosen parameters satisfy the exact polynomial identity

\[
ab+ce=48k^2+76k+31=UV/3+1.
\tag{6}
\]

Consequently

\[
\boxed{
\begin{aligned}
K_{S_k}^2&=8(12k+9)(12k+10)\longrightarrow\infty,\\
\chi(\mathcal O_{S_k})&=\frac43UV+1,\\
c_2(S_k)-K_{S_k}^2&=12.
\end{aligned}}
\tag{7}
\]

The last equality is Noether's formula \(c_2=12\chi-K^2\). Künneth and (4) give \(q(S_k)=0\), so \(p_g=4UV/3=K^2/6\). Thus these are exactly the numerical surface invariants of a smooth primitive divisor in the \(c_2H=12\) Calabi–Yau branch.

## Primitive canonical class

The pullback of \(\operatorname{NS}(Q)\) is primitive in \(\operatorname{NS}(S_k)\). Here is the relevant application of [Catanese, *Connected components of moduli spaces*, Lemma 4 and Corollary 7, pp. 396–398](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/028.pdf#page=2).

Factor \(\pi\) into two double covers. The intermediate surface has \(q=0\), by the two-summand analogue of (4), and both surfaces have \(H^1(-,\mathbf Z)=0\). Each cyclic group has vanishing \(H^2(G,\mathbf C^*)\). In each step, the branch divisor is smooth irreducible and its divisor class is divisible by two. For the second step, irreducibility follows because the restriction of the first double cover to \(B_2\) is branched at the nonempty transverse intersection \(B_1\cap B_2\). Hence every number \(e_i/\gcd(e_i,d_i)\) in Catanese's lemma equals one. Its corollary identifies the full-group invariant sublattice with \(\pi^*\operatorname{NS}(Q)\).

The invariant sublattice of a free integral lattice is saturated. Therefore \(\pi^*\operatorname{NS}(Q)\) is primitive. Since \(\gcd(U,V)=1\), (3) implies that \(K_{S_k}\) is primitive in \(\operatorname{NS}(S_k)\). It is primitive in integral cohomology as well: any integral divisor of its class has Hodge type \((1,1)\), and hence is a Néron–Severi class by the integral Lefschetz theorem. Simple connectedness removes torsion. This verifies primitivity for the unequal half-branch degrees in (1), without assuming that the two second bidegrees coincide.

## Very ampleness

The canonical sections split into the invariant part and two nonzero character parts:

\[
\begin{aligned}
H^0(S_k,K_{S_k})={}&H^0(Q,\mathcal O(U,V))\\
&\oplus z H^0(Q,\mathcal O(c-2,e-2))\\
&\oplus w H^0(Q,\mathcal O(a-2,b-2)).
\end{aligned}
\tag{8}
\]

The fourth summand is \(zwH^0(Q,\mathcal O(-2,-2))=0\). For \(k\ge2\), both character coefficient bundles are globally generated, and \(\mathcal O(U,V)\) is very ample.

The invariant sections separate distinct base points. Over a fixed base point, choose local nonvanishing coefficient sections in each of the two character summands and a nonvanishing invariant section. Their ratios recover nonzero scalar multiples of \(z\) and \(w\); these separate the distinct sheets, including on a branch divisor. The same ratios separate tangent directions. Away from the branch, the base coordinates suffice; at a single branch, its square-root coordinate supplies the missing tangent direction; at a branch intersection, the two ratios have independent differentials \(dz,dw\). Thus the canonical morphism is injective and immersive. It is proper, and hence a closed embedding. Therefore

\[
\boxed{K_{S_k}\text{ is primitive and very ample}.}
\tag{9}
\]

## Failure of primitive threefold extension

Compose \(\pi\) with the first projection of \(Q\). Its general fiber \(F\) is a connected bidouble cover of \(\mathbf P^1\): both square roots branch, at disjoint nonempty sets. Its divisor class is \(\pi^*\mathcal O_Q(1,0)\), and

\[
K_{S_k}F=4V,\qquad g(F)=2V+1.
\tag{10}
\]

If \(S_k\) were a smooth divisor representing the primitive ample generator of a smooth Picard-one Calabi–Yau threefold, [the divisor-pencil inequality](primitive-divisor-pencil.md) would give

\[
8UV=K_{S_k}^2\le4K_{S_k}F=16V,
\]

or \(U\le2\), contradicting \(U=12k+9\). In fact, the more general threefold inequality in that note excludes a primitive divisor extension to any smooth Picard-one threefold whose restriction of the divisor class equals \(K_{S_k}\).

This example removes a possible surface-only route to a degree bound: the Chern identity, simple connectedness, canonical primitivity and canonical very ampleness all coexist with unbounded degree. The ambient elementary transform detects additional information and excludes this family. It does not show that every candidate canonical surface carries a pencil violating the inequality, and it does not construct any new Calabi–Yau threefold.

The [small-Chern bundle comparison](primitive-small-chern-bundle.md) further equips every member with a canonical-slope-stable rank-three bundle of first Chern class zero and second Chern number twelve. Even the existence of a bundle with these restricted-tangent numerical properties does not force bounded canonical degree; the actual ambient tangent sequence remains additional information.
