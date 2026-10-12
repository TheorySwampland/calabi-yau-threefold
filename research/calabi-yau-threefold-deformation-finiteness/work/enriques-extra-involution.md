# The additional-involution criterion on the minimal Picard stratum

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\), equipped with a K3 fibration over \(\mathbb P^1\). Write \(S=X_K\), where \(K=\mathbb C(\mathbb P^1)\), and suppose that \(S\) has a free Enriques involution \(\epsilon\) defined over \(K\).

As proved in [enriques-lattice.md](enriques-lattice.md#result),

\[
\operatorname{Pic}(S)=\mathbb Z h
\]

for a primitive ample \(h\), whose square belongs to the nine-value set recorded there.

Impose the additional condition

\[
\operatorname{NS}(\overline S)
=\operatorname{NS}(\overline S)^\epsilon
\cong E_{10}(2),
\qquad E_{10}=U\oplus E_8(-1).
\tag{1}
\]

Thus the geometric generic K3 has the smallest Picard lattice compatible with a free Enriques involution. This condition holds for a very general Enriques K3 cover.

**Theorem.** Under (1), an additional nonfree non-symplectic involution of \(S\) defined over \(K\) exists if and only if \(h^2=4\). For each of the other eight possible degrees,

\[
h^2\in\{8,12,20,24,36,40,60,84\},
\tag{2}
\]

the only non-symplectic involution of \(S\) defined over \(K\) is the original free \(\epsilon\).

This gives an exact limitation on the additional-involution strategy. It is stronger than saying that a particular construction fails to descend: no construction can supply another such involution over the original generic field on the stratum (1).

The restriction occurs on actual compact rank-two seeds. Very general members of the sixteen-point degree-eight complete-intersection family in [enriques-involution.md](enriques-involution.md#the-zero-divisor-case-is-real) satisfy (1). Consequently their generic K3 has no nonfree non-symplectic involution over \(K\), even though that particular compact family has a controlled birational orbit by its separate global presentation.

No infinite absolute flop orbit is constructed here. The theorem does not settle absolute finiteness in (2); it identifies precisely why the previously successful fixed-surface involution argument cannot cover their minimal geometric Picard stratum.

## A finite congruence subgroup restriction

Put \(E=E_{10}\), and let

\[
W=W(E),\qquad
W(2)=\ker\bigl(W\longrightarrow O(E/2E)\bigr).
\tag{3}
\]

The positive orthogonal group of \(E\) is \(W\), as used in the preceding lattice note. A primitive positive vector arising there is conjugate to a finite vertex of its fundamental chamber. Its stabilizer is the corresponding finite rank-nine parabolic group \(W_J\).

The relevant new input is [Dolgachev–Kondō, Enriques Surfaces II, Proposition 8.6.1, printed pages 180–181](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesTwo.pdf#page=193): every nontrivial finite subgroup of \(W(2)\) has order two, and its generator is conjugate to

\[
\operatorname{id}_U\oplus(-\operatorname{id}_{E_8(-1)}).
\tag{4}
\]

In particular its minus-one eigenspace has rank eight.

The intersection

\[
K_J=W_J\cap W(2)
\]

is normal in \(W_J\). If nontrivial, Proposition 8.6.1 makes it an order-two subgroup. Its nonidentity element must therefore be central in \(W_J\), and must have a rank-eight minus-one eigenspace.

The eight finite parabolics corresponding to (2) have the following center behavior. This uses their types from [enriques-lattice.md](enriques-lattice.md#coxeter-calculation), without a new numerical enumeration.

| Parabolic type | Possible nonidentity central element |
|---|---|
| \(D_9,A_9,E_6+A_3,D_5+A_4,A_5+A_4\) | None |
| \(E_7+A_2\) | Minus identity on the \(E_7\) factor, with minus-one rank seven |
| \(A_8+A_1,A_6+A_2+A_1\) | Minus identity on the \(A_1\) factor, with minus-one rank one |

None has the required rank eight. It follows that

\[
\boxed{W_J\cap W(2)=\{1\}}
\qquad\text{for all eight degrees in (2).}
\tag{5}
\]

The exceptional degree-four parabolic \(E_8+A_1\) does contain (4). The distinction therefore agrees with the double-quadric case already solved.

This argument does not assume that the finite Galois image is the whole parabolic. It uses the entire stabilizer of \(h\), so it applies to every allowed Galois subgroup with the same rank-one invariant line.

## A non-symplectic involution on the K3 lattice

Let \(\tau\) be a non-symplectic involution of \(S\) defined over \(K\), and assume (1). Work with the K3 lattice of a complex realization; equivalently, spread the generic surface over a complex base and use its integral cohomology lattice. Let

\[
M=\operatorname{NS}(\overline S)=E(2),\qquad
T=M^\perp
\]

inside the unimodular K3 lattice \(\Lambda\).

Because \(\tau\) acts by minus one on the holomorphic two-form, its rational plus-one eigenspace has pure Hodge type \((1,1)\). The Lefschetz \((1,1)\) theorem places that eigenspace in \(M\otimes\mathbb Q\). It follows that

\[
\tau|_T=-\operatorname{id}_T.
\tag{6}
\]

This argument does not require the transcendental Hodge structure to have only the scalar Hodge isometries. It applies to every non-symplectic involution.

For primitive orthogonal complements in a unimodular lattice, the discriminant groups of \(M\) and \(T\) are canonically anti-isometric. The restrictions of an isometry of \(\Lambda\) have compatible actions on those groups. Since

\[
A_M=M^*/M\cong E/2E
\]

is two-elementary, minus identity acts trivially on it. Thus (6) implies

\[
\tau|_M\in W(2).
\tag{7}
\]

Every \(K\)-automorphism preserves the ample primitive generator of \(\operatorname{Pic}(S)=\mathbb Z h\). Therefore \(\tau|_M\) lies in the finite stabilizer \(W_J\) as well. For the degrees (2), equation (5) forces

\[
\tau|_M=\operatorname{id}_M.
\tag{8}
\]

The original free involution \(\epsilon\) acts identically on \(M\) and by minus identity on \(T\). Equations (6) and (8) show that \(\tau\) and \(\epsilon\) agree on \(\Lambda\otimes\mathbb Q\), hence on \(\Lambda\). The action of the automorphism group of a K3 surface on its second integral cohomology is faithful, so

\[
\tau=\epsilon.
\tag{9}
\]

This proves the exclusion in all eight degrees. In degree four, [enriques-lattice.md](enriques-lattice.md#the-degree-four-absolute-consequence) constructs the nonfree double-quadric deck involution over \(K\), proving the converse and completing the theorem.

## An actual compact degree-eight stratum

The theorem is not merely a statement about an abstract lattice. Its degree-eight hypothesis occurs for actual smooth projective rank-two Calabi–Yau threefolds with sixteen isolated fixed points.

Use the compact family already constructed in [enriques-involution.md](enriques-involution.md#the-zero-divisor-case-is-real). Split \(V=V_+\oplus V_-\), with \(\dim V_\pm=3\), and let \(\epsilon\) act by \(+1\) and \(-1\) on the two summands. Put

\[
\mathcal Q=\operatorname{Sym}^2 V_+^*\oplus
\operatorname{Sym}^2 V_-^*,\qquad \dim\mathcal Q=12.
\]

The equations are

\[
q_0(x)=0,\qquad
s a_1(x)+t b_1(x)=0,\qquad
s a_2(x)+t b_2(x)=0,
\tag{10}
\]

in \(\mathbb P^1_{[s:t]}\times\mathbb P^5\), where all five quadrics belong to \(\mathcal Q\). For general choices, the total space is smooth, strict, simply connected, and has Picard number two. The involution fixes sixteen isolated points and is free on the generic K3. Those assertions are the established compact construction; only the minimal-Picard assertion is added here.

Let \(U\subset\operatorname{Gr}(3,\mathcal Q)\) be the open set of nets whose K3 complete intersection is smooth and avoids the two fixed planes. Such nets give K3 covers of ample Cossec–Verra polarized Enriques surfaces. Conversely, [Cossec–Dolgachev–Liedtke, Enriques Surfaces I, Theorems 3.4.1 and 3.4.5, printed pages 341–345](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=356) describe the K3 cover as the intersection of three individually invariant quadrics with three-dimensional positive and negative eigenspaces. The ample case gives an embedding, so the invariant-net description covers that moduli space.

This polarized Enriques moduli space is smooth, geometrically irreducible, and ten-dimensional in characteristic zero; see [Enriques Surfaces I, Theorem 5.11.8(1), printed page 614](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=629). The dimension also matches

\[
\dim\operatorname{Gr}(3,12)
-\dim\bigl((\operatorname{GL}_3\times\operatorname{GL}_3)/\mathbb G_m\bigr)
=27-17=10.
\]

Fix a base point \(t_0\in\mathbb P^1\). Evaluation of the five coefficients in (10) at \(t_0\) is surjective onto ordered triples of invariant quadrics. Thus the fiber-net map is dominant. The smooth total spaces form a nonempty open subset of this coefficient space: invariant quadrics are basepoint-free, and Bertini applies to the two \((1,2)\) divisors on \(\mathbb P^1\times Q^4\). Restricting the evaluation map to this nonempty open subset preserves dominance. Hence smooth compact members realize a very general polarized Enriques cover at \(t_0\).

For a very general such cover, its K3 Picard lattice is exactly \(E_{10}(2)\). The period description identifies the additional algebraic classes with countably many proper period hyperplanes; see [Enriques Surfaces I, Example 5.2.14 and Theorem 5.3.9, printed pages 540 and 545–546](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/EnriquesOne.pdf#page=555).

Choose coefficients so that the smooth fiber at \(t_0\) has this minimal Picard lattice. Specialization injects the geometric generic Néron–Severi lattice into that of this fiber, so its rank is at most ten. The free generic involution supplies the primitive rank-ten lattice \(E_{10}(2)\), forcing equality. Thus the geometric generic fiber satisfies (1).

The hyperplane bundle on this generic complete intersection has square eight. It is the primitive generator over \(K\): a nontrivial integral multiple would have square at most two, whereas every square in \(E_{10}(2)\) is divisible by four. Therefore this is precisely the degree-eight stratum of the theorem.

In particular the original generic field has no nonfree non-symplectic involution on these compact seeds. This conclusion requires neither the automorphism classification of a generic Enriques surface nor a separate generic-transcendental Hodge-isometry assumption.

## Consequence for the global search

For the minimal geometric Picard stratum, the degree-four fixed-surface mechanism is now sharp: among the nine allowable primitive degrees, it is exactly the degree that admits the necessary additional involution over the original field.

A linear-system construction on the same generic K3 cannot bypass (9). A birational involution of a smooth K3 is already regular, and any non-symplectic involution over \(K\) would be covered by the proof. Absolute flops that retain the same generic function field cannot create an additional automorphism of that field either.

The argument does not exclude a different fibration on a birational model, a geometric Picard jump, or a global chamber-control mechanism using no involution. It also does not assert that the compact family (10) has an infinite orbit; that family is already controlled by its separate complete-intersection geometry.

The remaining absolute finiteness problem therefore cannot be reduced uniformly to finding another nonfree involution on the given minimal-Picard generic K3. A further argument must either exploit a genuinely different global structure or handle the eight-degree stratum without that fixed-surface input.
