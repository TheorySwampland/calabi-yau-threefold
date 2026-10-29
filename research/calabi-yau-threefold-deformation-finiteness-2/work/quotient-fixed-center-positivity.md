# Pseudoeffectivity of the actual fixed center

Date: 2026-10-28. Status: the movable-center antecedent is weakened to pseudoeffectivity in the presence of a nontrivial actual free action. The original-model nefness and fibration deduction is complete and awaits independent review. Existence of a pseudoeffective center remains unproved. All earlier packets remain frozen.

## Precise positive result

Work in the cubic-zero residual sector with infinite actual subgroup \(B=B_E\), using the frozen [fixed-center construction](quotient-free-core-reflection.md#one-common-subgroup-contains-every-equality-action). Thus

\[
 V=N^1(Y)_{\mathbb Q}=E\oplus U,
 \qquad U=V^B,
 \qquad F(E,U,U)=0,
 \tag{1}
\]

where \(Y\) is a smooth projective strict Calabi–Yau threefold, \(E\) is the rational envelope of the actual non-elementary Lorentz core \(L\), and \(F|_E=0\). Write \(s:V\to U\) for the actual fixed projection. For a rational ample \(H\), its rational center \(D=s(H)\) satisfies

\[
 H-D\in E,\qquad
 D^2E=0,\qquad HD^2=D^3,
 \qquad \gamma D>0,
 \qquad c_2(Y)D=c_2(Y)H>0.
 \tag{2}
\]

These are inherited identities, not positivity assumptions.

**Theorem.** Suppose \(D\) is pseudoeffective and \(B\) contains a nontrivial finite subgroup acting freely on \(Y\). Then \(D\) is nef on the **original** model and

\[
 D^2=0,\qquad \nu(D)=1.
 \tag{3}
\]

It defines a K3 fibration numerically, through an actual semiample rational representative. Every finite free quotient by a subgroup of \(B\) admits a K3 fibration on its original smooth quotient model.

Thus, for the equality reflection actions contained in \(B_E\), pseudoeffectivity of one rational center is enough. Neither a finite effective real representative of \(D\), rationality of its Zariski coefficients, nor a nef model reached by flops is assumed. The theorem does not prove the antecedent for any unspecified source.

## The negative prime has actual surface geometry

Write

\[
 D=P_\sigma(D)+N_\sigma(D)
 =P+\sum_i a_iR_i,
 \qquad a_i>0.
 \tag{4}
\]

The [prime companion](quotient-center-prime.md) proves the following chain, including singular and nonnormal primes.

First, the whole actual group \(B\) stabilizes every \(R_i\). Equivariance of the finite negative support initially gives only a finite orbit. Its finite-index stabilizer has no invariant vector in \(E\), so \([R_i]\in U\). The whole group then fixes its numerical class. Subadditivity of divisorial asymptotic multiplicity gives

\[
 a_i=\sigma_{R_i}(D)
 \le a_i\sigma_{R_i}(R_i)\le a_i,
 \tag{5}
\]

so \(\sigma_{R_i}(R_i)=1\). A distinct effective prime with that numerical class would have \(\sigma_{R_i}=0\), a contradiction. Numerical fixation therefore becomes fixation of the actual prime. The same equivariance places \(P\) in \(U_{\mathbb R}\).

Second, every \(R_i\) is uniruled. Apply [Boucksom–Broustet–Pacienza, arXiv:0902.1142v2, Theorem B(i), p. 2](https://arxiv.org/pdf/0902.1142v2) to the pseudoeffective line bundle \(\mathcal O_Y(R_i)\): the smooth source has \(-K_Y\) nef, and (5) makes \(R_i\) a divisorial component of its diminished base locus. This source requires no bigness of that line bundle or effectivity of the original center.

Let \(S_i\) be the minimal resolution of the normalization of \(R_i\). The actual group action lifts through these functorial maps. Restriction of divisor classes satisfies

\[
 j(x)j(y)=R_i xy=(\gamma R_i)q(x,y)
 \quad(x,y\in L).
 \tag{6}
\]

If \(\gamma R_i>0\), this injects the nef Lorentz core into the surface divisor space. An actual loxodromic element then gives positive entropy on the uniruled smooth surface \(S_i\). A ruled surface over a positive-genus curve preserves its nef isotropic fiber class and has no such automorphism. Hence \(S_i\) is rational.

The free finite subgroup stabilizes \(R_i\), and its lifted action on \(S_i\) is free: any fixed point upstairs would map to a fixed point on \(Y\). This is impossible on a rational surface, whose holomorphic Lefschetz number for \(\mathcal O_{S_i}\) is one. It follows that

\[
 \gamma R_i=0\quad\text{for every negative-part prime}.
 \tag{7}
\]

This argument does not use smooth adjunction on a nonnormal prime, a sign assertion for discrepancies, or the withdrawn Type-III Chern bound. The companion separately records the conductor-corrected adjunction formula; it is not the uniruledness input.

## The remaining support cannot obstruct nefness

Equation (6) with zero scalar makes the restriction of \(L\) totally isotropic in the surface intersection form. Such an image has dimension at most one. Irreducibility of the actual \(L\), of dimension at least three, makes the restriction zero. Its rational kernel then contains \(E\). Consequently

\[
 EC=0\quad\text{for every curve contained in }\operatorname{Supp}N_\sigma(D).
 \tag{8}
\]

This includes curves in singular and conductor loci, by projection from the resolved normalization.

Choose a nef timelike \(\alpha\in L\) whose minimal rational envelope is \(E\). Because \(P\in U_{\mathbb R}\), (1) gives \(\alpha P^2=0\). The frozen [fixed-curve inequality](quotient-movable-null-limit.md#a-quantitative-fixed-curve-inequality) therefore implies

\[
 PC<0\quad\Longrightarrow\quad\alpha C=0
 \quad\Longrightarrow\quad EC=0.
 \tag{9}
\]

If a curve with \(DC<0\) is contained in the negative support, use (8). Otherwise the effective negative part has nonnegative degree on it, so \(PC<0\), and use (9). In both cases \(H-D\in E\) gives

\[
 DC=HC>0,
\]

a contradiction. Thus \(D\) is nef on the original source and its negative part vanishes.

The infinite actual group \(B\) fixes \(D\), so \(D\) is not big by the frozen fixed-big-class argument. Hence \(D^3=0\), and (2) gives \(HD^2=0\). The nef square has zero degree against an ample divisor, so \(D^2=0\). Since \(\gamma D>0\), it is nonzero, proving (3).

Apply [the accepted numerical-semiampleness paper, October 3, 2026, Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex) to \((Y,0)\) and the rational nef class \(D\). The resulting semiample representative has one-dimensional image. Its positive Chern degree distinguishes K3 general fiber from abelian general fiber. A norm multiple for any finite free subgroup of \(B\) descends with its genuine linearization; the quotient class remains nef of numerical dimension one and has positive Chern degree. The same accepted theorem gives the asserted original-model quotient fibration.

The retained bounded fibered sector therefore controls these quotients. For a bounded-source family, this antecedent must hold on the relevant common geometric generic sources of the genuine actual-action strata when invoking the existing spreading/deformation bridge. Positivity checked only on selected special fibers is not substituted for that generic hypothesis.

## The positive part and the remaining projection question

The independent [cone companion](quotient-center-cone.md) gives additional control before the free action is used. In (4), a nonzero movable positive part is already nef with \(P^2=0\) on the original model. Its proof uses the movable Hodge-index form on \(U\), together with the actual signs \(HP^2\ge0\) and \(HPN\ge0\); it does not assume orthogonality of a threefold Zariski decomposition. For a rational center the resulting nef ray is rational. Thus a nonzero positive part itself supplies a fixed rational curve-fibration class; the potentially purely fixed case is addressed by the prime argument above in the presence of freeness.

What remains is the existence of a suitable center. The question involves the actual cones

\[
 \mathcal A=s(\operatorname{Amp}(Y))\subset U_{\mathbb R},
 \qquad
 \mathcal K=\overline{\operatorname{Eff}}(Y)\cap U_{\mathbb R}.
 \tag{10}
\]

No result here proves that their intersection contains the center of a rational ample class. The cone companion gives an exact separation obstruction when the real cones are disjoint: a nonzero actual numerical curve class

\[
 \lambda\in\overline{\operatorname{NE}}(Y),
 \qquad\lambda E=0,
 \qquad\lambda u\le0\quad(u\in\mathcal K).
 \tag{11}
\]

It is fixed by \(B\); the negative of its restriction to \(U\) is a limit of restrictions of strongly movable curve combinations. This does not make \(-\lambda\) a global effective curve or make \(\lambda\) rational. A thin real intersection also need not contain a rational center. These are actual-cone questions, not conclusions drawn from a formal cubic or positive Riemann–Roch data.

The new positive result is therefore precise: **a rational pseudoeffective center suffices for the actual free-action problem in this sector**. Finding such a center, or excluding its actual-cone obstruction, remains open. No further extension is asserted in this batch.

## Source boundary

The frozen fixed splitting, field/core representation and fixed-curve inequality are used at their recorded research evidence status. The new primary geometric input is the exact diminished-base-locus uniruledness theorem of Boucksom–Broustet–Pacienza. The actual surface action and holomorphic Lefschetz argument exclude its positive-degree primes. Accepted rational numerical semiampleness is invoked only after original-model nefness and rationality have been established. No effective representative of the center, arithmetic-conjugacy replacement, arbitrary nef attainment, or withdrawn Type-III bound is used.
