# An enumerative bound on low-degree flop contributions

Date: 2026-10-22. Status: a general geometric estimate derived from coefficientwise flop invariance of Gromov–Witten invariants and the preceding cohomology calculation. The unrestricted finiteness problem remains open. The new deduction has not undergone independent review.

The class is the smooth strict projective Calabi–Yau threefolds in the input problem. This continues [the dual-contact and cohomology note](general-flop-cohomology-bound.md). The result applies to finite birational automorphism groups as well as infinite ones.

## Result

Fix a smooth polarized seed \((Z,H)\), with \(H\) ample and integral. Let \(X\) be any smooth birational model, let \(\phi:X\dashrightarrow Z\) be any birational identification, and put \(D=\phi^*H\), where pullback means strict transform.

There is a finite number \(B_1(Z,H)\), defined below from the seed's positive degree-one numerical genus-zero Gromov–Witten invariants, such that

\[
\boxed{
c_2(X)D-c_2(Z)H
\le 2B_1(Z,H)+4h^1(X,D),
}
\tag{1}
\]

\[
\boxed{
h^1(X,2D)\le B_1(Z,H)+10h^1(X,D).
}
\tag{2}
\]

The constants are uniform when the polarized seeds range over a bounded finite-type family. Thus a bound on the **first** twist's cohomology now suffices for the earlier Chern-height/finiteness bridge. This estimate controls unit contributions even when they occur inside the base locus after higher-weight flops; it does not assume bounded intermediate ample embeddings.

More generally, for each integer \(Q\ge1\), the seed has a finite low-degree budget \(B_Q(Z,H)\). For the directed-flop Chern correction

\[
S=\frac{c_2(X)D-c_2(Z)H}{2},
\]

one has

\[
\boxed{
S\le B_Q(Z,H)+
\frac{6h^1(X,D)}{Q(Q+2)}.
}
\tag{3}
\]

Consequently, in any sequence over fixed or bounded polarized seeds with \(S_n\to\infty\),

\[
\frac{h^1(X_n,D_n)}{S_n}\longrightarrow\infty.
\tag{4}
\]

An escaping Chern correction cannot be carried by increasingly many flops of uniformly bounded transported degree. Actual high-degree curve contributions must appear. Equations (1)–(4) are geometric restrictions on the escape mechanism, not an assertion that \(h^1(X,D)\) is bounded.

## Numerical curve count

On a strict Calabi–Yau threefold \(Y\), all degree-two cohomology classes are divisor classes, so numerical equivalence of integral curve classes loses only torsion. We use the common free curve lattice

\[
\Lambda=H_2(Y,\mathbb Z)/\operatorname{tors}
\]

under the divisor-dual identifications associated with flops. For a nonzero numerical class \(\beta\), define

\[
N_Y(\beta)=
\sum_{A\bmod\operatorname{tors}=\beta}
\operatorname{GW}^{Y}_{0,A}.
\tag{5}
\]

This is a finite torsion sum. It is zero when no effective curve class has numerical class \(\beta\). No positivity is assumed for unrestricted seed invariants.

Two established facts are needed.

* **Coefficientwise invariance off an exceptional line.** Under a smooth projective threefold flop, \(N_Y(\beta)\) is unchanged if \(\beta\) is outside the one-dimensional subspace spanned by the flopping numerical ray. This is an equality of coefficients, not merely an equality after analytic continuation. [Li–Ruan, *Symplectic surgery and Gromov–Witten invariants of Calabi–Yau threefolds*, Theorem A, Corollary A.1, and Proposition 2.9](https://arxiv.org/pdf/math/9803036) give the transformation and reduction of general flops to local disjoint \((-1,-1)\)-curves. The algebraic standard-flop formula is also [Liu–Yau, Theorem 3.1.1](https://arxiv.org/pdf/math/0505084).
* **Positivity on a contracted ray.** For a Type I contraction, local virtual curve multiplicities \(n(B)\) are nonnegative, not all zero, and the exceptional genus-zero invariant is obtained by the multiple-cover formula
\[
\operatorname{GW}_{0,A}=\sum_{kB=A}\frac{n(B)}{k^3}.
\tag{6}
\]
The relevant numerical aggregation, including torsion, is [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Proposition 2.1 and its proof](https://arxiv.org/pdf/alg-geom/9707008). These \(n(B)\) are the same local multiplicities entering the cubic and Chern transformation laws.

The exceptional-ray generating function requires its own transformation. We never apply off-ray coefficient invariance to that ray.

## A ray is crossed at most once

Make \(D\) nef by a \(D\)-directed sequence from \(X\) to its ample model \(Z\), then read the sequence backwards:

\[
(Z,H)=(X_0,D_0)\dashrightarrow
(X_1,D_1)\dashrightarrow\cdots
\dashrightarrow(X_r,D_r)=(X,D).
\tag{7}
\]

At each reverse step, \(D_i\) is positive on the contracted ray. Under the common lattice identification, every local virtual curve contribution \(\beta\) has positive integral weight

\[
q=H\beta=D_i\beta>0.
\tag{8}
\]

**Lemma.** No positive numerical ray occurs twice among the contracted rays in (7).

**Proof.** Immediately after a ray \(R\) is flopped, the positive classes in \(R\) pair negatively with an ample divisor on the new model: the new effective exceptional ray is \(-R\). Thus no positive class in \(R\) is effective there, and all its numerical Gromov–Witten invariants are zero.

Suppose \(R\) subsequently recurs, and take its first recurrence. Every intervening flop is on a different numerical ray, so off-ray coefficient invariance keeps all those invariants zero. At the recurrence, however, positivity of the local exceptional multiplicities supplies a positive exceptional Gromov–Witten invariant on \(R\), a contradiction. A crossing of the opposite half-ray cannot intervene, because its \(H\)-degree would be negative, contrary to (8). \(\square\)

This is a statement about the marked curve lattice and directed sequence. It does not identify all models that happen to be isomorphic.

For a virtual class \(\beta\) at its unique crossing, every earlier ray is different. Therefore

\[
N_{X_i}(\beta)=N_Z(\beta).
\tag{9}
\]

If the local multiplicity \(n_i(\beta)\) is positive, (6) gives

\[
0<n_i(\beta)\le N_{X_i}(\beta)=N_Z(\beta).
\tag{10}
\]

For \(H\beta=1\), equality holds in (10): a nontrivial multiple cover would give \(1=k(HB)\) with \(k>1\) and \(HB\) a positive integer. Thus unit contributions come, with their full multiplicities, from positive numerical degree-one invariants of the original seed, even if the current curve lies inside a complicated base locus.

## The low-degree budget

Define

\[
B_Q(Z,H)=
\sum_{\substack{\beta\in\Lambda\\0<H\beta\le Q}}
(H\beta)\max\{N_Z(\beta),0\}.
\tag{11}
\]

Only finitely many summands are nonzero. To see this, embed \(Z\) by a multiple of \(H\). Stable maps of \(H\)-degree at most \(Q\) form a proper finite-type union inside the corresponding bounded-degree stable-map space of projective space. A connected component has constant homology class, and there are finitely many connected components. Any nonzero invariant requires a nonempty stable-map space.

The positive part in (11) is necessary. Seed curve counts can have either sign, while every local contribution in a flopping contraction is nonnegative.

By the no-repeat lemma, different steps contribute on distinct numerical rays. Applying (10) class by class gives

\[
\boxed{\sum_{j:q_j\le Q}q_j\le B_Q(Z,H),}
\tag{12}
\]

where the \(q_j\) list includes virtual multiplicity. In particular the total number of unit contributions is at most \(B_1(Z,H)\).

For the remaining weights, \(q_j\ge Q+1\) implies

\[
q_j^3-q_j\ge Q(Q+2)q_j.
\]

The [exact first-cohomology formula](general-flop-cohomology-bound.md#exact-vanishing-on-a-movable-divisor) therefore gives

\[
\sum_{j:q_j>Q}q_j
\le
\frac{6h^1(X,D)}{Q(Q+2)}.
\tag{13}
\]

Adding (12) and (13) proves (3). Taking \(Q=1\) yields

\[
S\le B_1(Z,H)+2h^1(X,D).
\tag{14}
\]

Finally use

\[
c_2(X)D-c_2(Z)H=2S,\qquad
h^1(X,2D)=S+8h^1(X,D)
\]

to obtain (1) and (2).

## Uniformity and coercivity

Under smooth polarized deformation, parallel transport preserves \(H\), the numerical curve lattice and the Gromov–Witten coefficients. Hence each \(B_Q\) is constant on a connected smooth polarized family. One may view the support as a finite set on a reference fiber: a class with nonzero coefficient on another fiber must have that same nonzero coefficient on the reference fiber.

A bounded polarized collection can be covered by finitely many smooth connected strata of finite-type bounding families. Taking the maximum of their finitely many \(B_Q\) values gives a uniform constant for each fixed \(Q\). This is an existential bound; no explicit expression for \(B_Q\) from the Hilbert polynomial is computed here.

For a sequence with \(S_n\to\infty\), (3) gives, for each fixed \(Q\),

\[
\liminf_{n\to\infty}
\frac{h^1(X_n,D_n)}{S_n}
\ge\frac{Q(Q+2)}6.
\]

Since \(Q\) is arbitrary, (4) follows. Equivalently, with \(G_n=\operatorname{vol}(D_n)-D_n^3=6h^1(X_n,D_n)+S_n\),

\[
\frac{G_n}{S_n}\longrightarrow\infty.
\tag{15}
\]

This excludes geometrically realized escape with bounded average squared virtual degree. The earlier formal weight inequalities alone allowed \(G=S\) with arbitrarily many unit contributions; the enumerative budget rules that out over a bounded polarized seed.

If every weight in a directed sequence is at most \(Q\), (12) immediately gives \(S\le B_Q\), and hence bounds the number of steps and Chern correction. No polarization on an intermediate model enters this assertion.

## Consequence after minimizing

For each smooth model \(X\), choose a marking minimizing \(h^1(X,\phi^*H)\), and write

\[
\alpha_H(X)=\min_{\phi:X\dashrightarrow Z}h^1(X,\phi^*H).
\]

Equations (1)–(2) imply

\[
\lambda_H(X)\le2B_1(Z,H)+4\alpha_H(X),
\]

\[
\beta_H(X)\le B_1(Z,H)+10\alpha_H(X),
\tag{16}
\]

for the minimized Chern excess and doubled cohomology from the preceding note. Conversely \(h^1(X,D)\le h^1(X,2D)/8\) for every marking, so bounded doubled cohomology bounds \(\alpha_H\).

Thus a uniform first-twist bound is sufficient for the full smooth-model finiteness conclusion, including the finite-\(\operatorname{Bir}\) case. The estimate, rather than an assumption about bounded intermediate varieties, supplies the passage to the second twist.

If \(\lambda_H(X_n)\to\infty\), every marking has \(S_n\ge\lambda_H(X_n)/2\). Applying (3) uniformly therefore forces \(\alpha_H(X_n)/\lambda_H(X_n)\to\infty\). In particular the reduced dual/nonbig contact pair of the preceding note can occur only together with unbounded first-twist cohomology and unbounded transported degrees. Integrality has not excluded the contact pair, but its geometric realization is now more constrained.

## An elementary unit-only estimate

There is also a direct geometric proof for the special case \(h^1(X,D)=0\), when every virtual weight equals one. Here assume \(H\) very ample.

Each connected exceptional fiber is a single degree-one curve of length one. One route to this local statement uses positivity for restricted ADE roots: [Nabijou–Wemyss, Corollary 3.1](https://www.maths.gla.ac.uk/~mwemyss/GVGW171123.pdf) says that the nonzero local GV classes are precisely the restricted positive roots. The highest root has positive coefficient on every surviving exceptional component. All its positive integral degrees can sum to one only if there is one component of degree one. For an irreducible curve, [Toda, Definition 2.4 and the positivity statement in §2.1](https://arxiv.org/pdf/1411.1505) then exclude length greater than one. Width greater than one remains allowed.

Inductively, all these unit modifications are along pairwise disjoint \(H\)-lines on \(Z\). After disjoint modifications, the base locus of the transformed \(|H|\) consists of the old replacement curves, each of degree \(-1\). A new positive degree-one center cannot be one of them. If it met that base locus, all restricted sections would vanish at a point of its normalization, leaving moving degree at most zero. This would make its map to the seed constant. Outside the old centers the map is an isomorphism, so that is impossible. The new center is therefore disjoint from the old centers and maps to a new \(H\)-line.

Toda's local Hilbert-scheme description identifies the width \(n_1\) of such a line with the length at its isolated point in

\[
F_1(Z,H)=\operatorname{Hilb}^{t+1}(Z).
\]

Writing \(b(Z,H)\) for the sum of lengths of all isolated points of this line scheme gives

\[
S=h^1(X,2D)\le b(Z,H).
\tag{17}
\]

This is uniform in a bounded relatively very ample family: the relative quasi-finite locus in its scheme of lines is quasi-compact, and its fiber degrees are uniformly bounded by [Stacks, Lemma 29.58.9](https://stacks.math.columbia.edu/tag/03J3).

The elementary proof is useful because it locates the unit geometry directly. The enumerative proof above is stronger: it also controls unit contributions mixed with arbitrary higher-weight steps.

## Why disjointness does not extend to a mixed chain

A genuine local geometry explains why (17) alone could not establish the general estimate. Take the smooth small resolutions of

\[
W=\{xy=(z-t)z(z+t)\}\subset\mathbb A^4.
\tag{18}
\]

These are ordered-factor resolutions with two transverse \((-1,-1)\)-curves; see [Smith–Wemyss, §3.1](https://link.springer.com/article/10.1007/s00029-023-00828-z). For initial relatively very ample degrees \((a,1)\), \(a\ge1\), the three adjacent-factor swaps have degree evolution

\[
(a,1)\longrightarrow(-a,a+1)
\longrightarrow(1,-a-1)
\longrightarrow(-1,-a).
\tag{19}
\]

Thus their positive reverse weights are \(a,a+1,1\). After the first flop, every section vanishes on its replacement curve of degree \(-a\). The second flop is an isomorphism at that curve's generic point, so every transformed section still vanishes there although its degree is now \(1\). It is the final unit center.

Therefore a unit flop can be activated **inside** the current stable base locus by earlier higher-weight flops. This local example is not asserted to be a global strict Calabi–Yau counterexample to any bound. It shows precisely why a proof for mixed chains must track the enumerative class or another geometric quantity, rather than assume every unit center stays disjoint from the old base locus.

## Remaining gap

The low-degree enumerative budget is uniform for bounded seeds and is independent of the birational automorphism group. It controls all unit and bounded-degree contributions, and proves that a first-twist bound would suffice.

What is still missing is an upper bound for \(h^1(X,\phi^*H)\) after choosing a birational marking, or an independent bound on the high-degree positive classes that can become flopping rays. The fixed section ring does not supply that bound: the explicit selfmap sequence in [the preceding note](general-flop-cohomology-bound.md#a-fixed-seed-obstruction-for-arbitrary-marking) already has unbounded first-twist cohomology for arbitrary markings. In the finite-group case there is no available selfmap reduction removing the high-degree contact escape.

Finally, even a complete solution for all models of bounded polarized seeds would not produce bounded seeds covering every deformation sector. The Picard-rank-one primitive ample-volume problem remains outside the flop correction.
