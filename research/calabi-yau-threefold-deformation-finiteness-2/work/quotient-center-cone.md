# Pseudoeffective fixed centers and the actual divisor cone

Date: 2026-10-28. Status: an invariant Zariski-decomposition theorem, original-model nefness of a nonzero movable positive part, and a pseudoeffective-to-nef criterion for the fixed center. A separation alternative states the remaining actual-cone obstruction. The deductions await review. Existence of a pseudoeffective center is not proved.

## Retained setup and result

Let \(Y\) be an actual smooth projective strict Calabi–Yau threefold in the cubic-zero residual of [the free-reflection theorem](quotient-free-core-reflection.md#one-common-subgroup-contains-every-equality-action). Retain its non-elementary Lorentz core \(L\), rational envelope \(E\), common curve ray \(\gamma\), and actual subgroup

\[
 B=B_E=\ker\bigl(\Gamma_0\longrightarrow\operatorname{GL}(V/E)\bigr),
 \qquad V=N^1(Y)_{\mathbb Q},
 \qquad |B|=\infty.
 \tag{1}
\]

The frozen fixed-section theorem supplies the rational decomposition and projection

\[
 V=E\oplus U,\qquad U=V^B,
 \qquad s:V\longrightarrow U,
 \qquad F(E,U,U)=0.
 \tag{2}
\]

Here \(F\) denotes the trilinear intersection form. Since the fixed complement is unique, \(s\) is this same projection when the ample class used to write its explicit formula changes.

Fix a rational ample class \(H\), normalize \(H\gamma=1\), and put

\[
 D=s(H),\qquad e=H-D\in E.
 \tag{3}
\]

Use the field map normalized by \(a_H=1\). The retained center identities give

\[
 a_D=1,\qquad \gamma D=1,\qquad
 c_2(Y)D=c_2(Y)H,\qquad
 D^2E=0,\qquad HD^2=D^3,
 \tag{4}
\]

and \(e=\tfrac12\pi_H(H)\), where \(\pi_H\) is the \(q_H\)-orthogonal projection to \(E\). These formulas are inputs here, not positivity assertions.

Assume for the next two theorems that this actual center is pseudoeffective, and write

\[
 D=P+N,
 \qquad P=P_\sigma(D),\qquad
 N=N_\sigma(D)=\sum_i n_iR_i,
 \qquad n_i>0.
 \tag{5}
\]

**Theorem A.** Both \(P\) and \(N\) lie in \(U_{\mathbb R}\), and each prime class \([R_i]\) lies in \(U\). If \(P\ne0\), then on the original source

\[
 \boxed{P\text{ is nef},\qquad P^2=0,\qquad
 \nu(P)=1,\qquad \gamma P>0.}
 \tag{6}
\]

The ray of \(P\) is rational, although the coefficient fixing this particular normalization of \(P\) is not asserted rational. Thus a nonzero positive part already supplies a rational nef class of numerical dimension one, without excluding any negative prime. The alternative \(P=0\), in which the center is entirely supported on its finite negative part, is retained.

**Theorem B.** If every prime in the negative part has zero \(\gamma\)-degree, then

\[
 \boxed{\gamma R_i=0\text{ for every }i
 \quad\Longrightarrow\quad
 D\text{ is nef},\quad N=0,\quad D^2=0.}
 \tag{7}
\]

Thus a pseudoeffective center which is not nef must have a prime in its actual \(\sigma\)-negative support with strictly positive \(\gamma\)-degree. Zero \(\gamma\)-degree of the negative part does not mean its coefficients vanish in advance; their vanishing follows from the curvewise proof below.

Since \(D\) is rational and nonzero, (7) gives an original-model curve fibration by accepted numerical semiampleness. Every finite free subgroup of \(B\) fixes \(D\); a norm multiple is genuinely linearized and descends to a numerical-dimension-one nef class on its smooth quotient. Consequently the same fibration conclusion holds for those quotients. No flop is needed in this implication.

The [prime-surface companion](quotient-center-prime.md#freeness-removes-every-positive-degree-negative-prime) proves that one nontrivial finite free subgroup of \(B\) excludes every positive-\(\gamma\) prime in this actual negative support. Under that additional actual-action hypothesis, pseudoeffectivity of the center alone therefore suffices for (7). The cone argument below keeps that prime-exclusion input separate.

## The Zariski decomposition stays in the fixed complement

Divisorial asymptotic multiplicities depend only on the numerical class and are equivariant under automorphisms. Since \(D\) is fixed by \(B\), uniqueness makes \(N_\sigma(D)\) invariant as an effective real divisor. Its support is finite, so every prime \(R_i\) has a finite \(B\)-orbit. The standard finite-support and movable-positive-part statements are [Lehmann, §2.1 and Proposition 2.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf).

The stabilizer of \(R_i\) has finite index in \(B\). Every finite-index subgroup retains the same actual core \(L\): powers of each loxodromic retain its endpoints. It has no fixed vector in \(E\), as follows by applying the core irreducibility argument and its rational conjugates. Its fixed subspace in \(V=E\oplus U\) is therefore exactly \(U\). Since the stabilizer fixes \([R_i]\), one obtains \([R_i]\in U\). Consequently \(N\in U_{\mathbb R}\), and \(P=D-N\in U_{\mathbb R}\) as well.

Every pseudoeffective class in \(U\) is nonbig. Indeed it is fixed by the infinite actual group \(B\), while the [frozen fixed-big-class argument](quotient-free-core-reflection.md#a-movable-center-closes-the-remaining-equality-case) makes the stabilizer of a big class finite. This applies to \(D\) and to its movable part \(P\). No effective representative or rationality of \(P\) is required for this observation.

## A nonzero movable fixed class has positive square-ray degree

Choose a time-like nef class \(\alpha\) in the actual endpoint cone of \(L\), with \(\nu(\alpha)=2\). It may be chosen with minimal rational envelope \(E\). Let \(0\ne M\in\overline{\operatorname{Mov}}(Y)\cap U_{\mathbb R}\).

Movable self-intersection positivity gives \(HM^2\ge0\), while pseudoeffectivity gives \(H^2M>0\). Thus \(M\) is future causal for the ample Lorentz form \(q_H\), and \(\alpha\) is future timelike. In particular

\[
 H\alpha M>0.
 \tag{8}
\]

The retained multiplication identity \(L\cdot E\subset\mathbb R\gamma\), together with (2), gives

\[
 H\alpha M=e\alpha M
 =(\gamma M)H\alpha e,
 \qquad H\alpha e=\tfrac12H^2\alpha>0.
 \tag{9}
\]

Therefore \(\gamma M>0\). This is positivity on the actual movable cone. It is not inferred from a positive value of the cubic.

We will also use the movable Hodge-index statement: \(q_M(u,v)=Muv\) has at most one positive eigenvalue for a closed movable class \(M\). The precise source is the proof of [Wilson, *Boundedness questions for Calabi–Yau threefolds*, arXiv:1706.01268v8, Lemma 3.2, p. 16](https://arxiv.org/pdf/1706.01268v8): big movable rational classes are tested on an irreducible general member and a surface resolution, and the at-most-one-positive assertion passes to the closed movable cone by continuity. This use does not impose nondegeneracy at the boundary and uses none of that paper's Type-III prime bounds.

Since \(q_M(\alpha,\alpha)=M\alpha^2>0\) and \(q_M(\alpha,U)=0\) by (2), it follows that

\[
 q_M|_{U_{\mathbb R}}\le0.
 \tag{10}
\]

## The positive part has square zero

Assume \(P\ne0\) in (5). Apply (10) to \(P\), and set

\[
 x=-P^3,\qquad y=P^2N,\qquad z=-PN^2.
 \tag{11}
\]

Negative semidefiniteness on the span of \(P,N\subset U_{\mathbb R}\) yields

\[
 x\ge0,\qquad z\ge0,\qquad y^2\le xz.
 \tag{12}
\]

Because \(H=e+P+N\) and all terms with one entry in \(E\) and two in \(U\) vanish,

\[
 HP^2=-x+y,\qquad HPN=y-z.
 \tag{13}
\]

Both are nonnegative. The first is movable self-intersection positivity. For the second, approximate \(P\) by rational linear systems without a fixed prime and choose a general member avoiding the finitely many primes of the effective divisor \(N\); their proper intersection is an effective curve cycle. Thus (13) gives \(y\ge x\) and \(y\ge z\). Combining these inequalities with (12) forces

\[
 x=y=z,\qquad HP^2=0.
 \tag{14}
\]

The ordinary square \(P^2\) lies in \(\overline{\operatorname{NE}}(Y)\). Since \(H\) is ample, its zero degree forces \(P^2=0\); in particular all three numbers in (11) are zero. The fixed class \(P\) is nonbig, and the [frozen real zero-cube criterion](quotient-movable-null-limit.md#rational-attainment-from-the-cubic-budget) makes it nef on this original model. Equation (9) makes it nonzero with numerical dimension one. This proves Theorem A.

This argument does not identify \(N_\sigma(D)|_H\) with the negative part of a surface Zariski decomposition, and uses no unproved orthogonality between the ordinary square \(P^2\) and \(N\). The needed equality is derived from the two actual intersection signs in (13).

The finite negative support also makes the nef ray rational. Equation (14) gives \(HPN=0\), and each \(HPR_i\ge0\); hence \(HPR_i=0\) for every \(i\). Put \(W=\operatorname{span}_{\mathbb Q}\{[R_i]\}\). This is a rational subspace contained in \(P^{\perp_{q_H}}\). Since \(P\ne0\) and \(HP^2=0\), the restriction of the Lorentz form to that hyperplane is negative semidefinite with radical \(\mathbb RP\).

If \(P\notin W_{\mathbb R}\), then \(q_H|_W\) is negative definite. The equations

\[
 q_H(N,w)=q_H(D,w)\qquad(w\in W)
\]

uniquely determine \(N\) as the orthogonal projection of the rational class \(D\) onto the rational subspace \(W\). Thus \(N\), and then \(P\), are rational numerical classes. If \(P\in W_{\mathbb R}\), the radical of the rational form \(q_H|_W\) is exactly \(\mathbb RP\), so that line is rational. If \(N=0\), one simply has \(P=D\). These alternatives prove the claimed rationality of the ray, without asserting rationality of its original scale in the second case.

A rational generator of this nef ray belongs to \(U\), so it is fixed by \(B\). Accepted numerical semiampleness gives a curve fibration on the original \(Y\), and norm descent gives the same conclusion for every finite free subgroup of \(B\). Thus the only pseudoeffective-center case not handled by its positive part is the purely fixed case \(P=0\); that case necessarily contains a positive-\(\gamma\) negative prime because \(\gamma D=1\).

## A null negative part cannot obstruct center nefness

Assume \(\gamma R_i=0\) for all primes in (5). Each \(R_i\) is rational and belongs to \(U\). In the retained field description,

\[
 \sigma_0(a_{R_i})=\gamma R_i=0
 \quad\Longrightarrow\quad a_{R_i}=0,
 \tag{15}
\]

because a field embedding is injective. Thus \(F(R_i,E,E)=0\). Equation (2) also gives \(F(R_i,E,U)=0\). Since \(V=E\oplus U\),

\[
 e'R_i=0\text{ in }N_1(Y)_{\mathbb R}
 \quad(e'\in E).
 \tag{16}
\]

Take the nef \(\alpha\) above with minimal rational envelope \(E\). On a resolution of the normalization of \(R_i\), its restriction is nef and has zero intersection with the pullback of the ample restriction of \(H\), by (16). The latter surface class is big and nef. Surface Hodge index forces the restricted class of \(\alpha\) to be numerically zero. This also handles nonnormal \(R_i\): a curve on it is dominated by a curve on its normalization, with positive finite degree. Consequently every curve \(C\subset\operatorname{Supp}N\) satisfies

\[
 \alpha C=0,\qquad EC=0,
 \qquad DC=(H-e)C=HC>0.
 \tag{17}
\]

Here \(EC=0\) uses minimal rationality and the rational curve-degree functional, not normality of the prime.

There is a direct proof for the other curves which is independent of the stronger positive-part result above. Since \(P\in U_{\mathbb R}\), equation (2) gives \(\alpha P^2=0\). The [frozen fixed-curve multiplicity inequality](quotient-movable-null-limit.md#a-quantitative-fixed-curve-inequality) therefore gives

\[
 PC<0\quad\Longrightarrow\quad\alpha C=0
 \quad\Longrightarrow\quad EC=0
 \quad\Longrightarrow\quad DC=HC>0.
 \tag{18}
\]

If \(C\not\subset\operatorname{Supp}N\) and \(PC\ge0\), effectivity gives \(NC\ge0\), hence \(DC\ge0\). Equations (17)–(18) cover every remaining curve. Thus \(D\) is nef.

A nef class has zero divisorial negative part, so \(N=0\). Applying the [frozen movable-center theorem](quotient-free-core-reflection.md#a-movable-center-closes-the-remaining-equality-case) now gives \(D^2=0\) and \(\nu(D)=1\). The accepted numerical-semiampleness input and the actual norm descent give the fibration statement in Theorem B. This proves (7).

The proof distinguishes two statements: \(a_N=0\) first makes the negative support invisible to \(E\); it does not remove that support by itself. Its removal uses the actual curve inequalities and nefness on the original threefold.

## The projection question concerns two actual cones

Write

\[
 \mathcal A=s\bigl(\operatorname{Amp}(Y)\bigr)\subset U_{\mathbb R},
 \qquad
 \mathcal K=\overline{\operatorname{Eff}}(Y)\cap U_{\mathbb R}.
 \tag{19}
\]

The first is an open convex cone, because \(s\) is a surjective linear projection; the second is a closed convex cone. The question of a real pseudoeffective center is exactly \(\mathcal A\cap\mathcal K\ne\varnothing\). The rational center needed for the fibration theorem additionally asks that this intersection lift to a rational ample class. A real intersection in a thin irrational section does not automatically do so. If \(\mathcal A\cap\operatorname{int}_{U_{\mathbb R}}\mathcal K\ne\varnothing\), rationality of \(s\) and density of rational ample classes do supply a rational center. Here the interior is taken in all of \(U_{\mathbb R}\), not only in the span of a lower-dimensional cone.

There is an exact alternative when the real cones are disjoint.

**Proposition 3.** The condition \(\mathcal A\cap\mathcal K=\varnothing\) is equivalent to the existence of a nonzero numerical curve class \(\lambda\) such that

\[
 \lambda\in\overline{\operatorname{NE}}(Y),\qquad
 \lambda E=0,\qquad
 \lambda u\le0\quad(u\in\mathcal K).
 \tag{20}
\]

Such \(\lambda\) is fixed by \(B\), and \(-\lambda|_U\) belongs to the closure of restrictions to \(U\) of finite nonnegative combinations of strongly movable curve classes.

**Proof.** If the cones are disjoint, separation of an open convex cone and a closed convex cone gives a nonzero functional \(\ell\in U_{\mathbb R}^\vee\) with \(\ell>0\) on \(\mathcal A\) and \(\ell\le0\) on \(\mathcal K\). Extend it by \(\lambda=\ell\circ s\). It annihilates \(E\) and is positive on every ample class. Duality with the nef cone makes it a nonzero member of \(\overline{\operatorname{NE}}(Y)\), proving (20). Since \(B\) acts trivially on \(V/E\), this curve functional is fixed.

Conversely, an ample class has strictly positive degree against every nonzero class in the closed Mori cone. Thus (20) gives \(\lambda s(H)=\lambda H>0\), while every member of \(\mathcal K\) has nonpositive degree, excluding intersection. Finally [BDPP, Definition 1.3(v) and Theorem 2.2](https://arxiv.org/pdf/math/0405285) identifies the dual of \(\mathcal K\) with the closure of the restrictions of the strongly movable curve cone. The inequality \(-\lambda|_U\ge0\) on \(\mathcal K\) proves the last assertion. \(\square\)

The restriction and closure in this statement are essential. It does not assert that \(-\lambda\) is a global effective or movable curve class, nor that \(\lambda\) is rational or represented by one irreducible curve. It is an obstruction formulated using the actual Mori and strongly movable cones of the source.

No result above asserts that \(s\) preserves the nef, movable, or pseudoeffective cone. In particular, invariance of the splitting under a noncompact actual group does not provide a positive averaging projection. The retained center has positive \(\gamma\)-degree and the same positive Chern degree as \(H\), but neither supplies membership in \(\mathcal K\).

## A real intersection under a free action leaves one nef ray

Suppose \(B\) contains one nontrivial finite free subgroup, and \(\mathcal A\cap\mathcal K\ne\varnothing\). The nefness proof in the prime companion applies to a real center \(D=s(H)\) with real ample \(H\): the negative-prime rigidity, rationality of the prime classes, surface argument, and curvewise nefness use no rationality of \(D\). The linear splitting still gives \(H-D\in E\), \(D^2E=0\), and \(HD^2=D^3\). Rationality is first needed for the subsequent numerical-semiampleness conclusion. Thus every real class in \(\mathcal A\cap\mathcal K\) is nef and has square zero.

Fix one such \(D\). For any \(k\in\mathcal K\), openness of \(\mathcal A\) gives \(D+\epsilon k\in\mathcal A\cap\mathcal K\) for all sufficiently small \(\epsilon>0\). Consequently

\[
 (D+\epsilon k)^2=0
 \quad\Longrightarrow\quad Dk=0,\qquad k^2=0.
 \tag{21}
\]

Applying this to sums of members of \(\mathcal K\) shows that their span is totally isotropic for an ample Hodge form. Its dimension is at most one. Since it contains \(D\ne0\) and the pseudoeffective cone is pointed,

\[
 \boxed{\mathcal K=\mathbb R_{\ge0}D,
 \qquad D\text{ nef},\quad D^2=0.}
 \tag{22}
\]

This ray need not be declared rational from the real intersection alone. If it is rational, choose a rational generator lying in the cone \(\mathcal A\). Its preimage under the rational projection \(s\) is a rational affine space meeting the ample cone; rational points are dense there, so a rational ample lift exists. Conversely a rational ample lift with pseudoeffective center makes this ray rational. Thus in the real-intersection case the remaining rational-center question is precisely the rationality of this one nef ray.

## Exact remaining step

The movable-center hypothesis can be weakened to pseudoeffectivity once positive-\(\gamma\) primes in its actual negative part have been excluded by the separate geometric argument. Under that hypothesis, no residual zero-\(\gamma\) negative divisor survives: the center itself is rational nef of numerical dimension one on the original source.

What remains on this projection route is to produce a rational ample \(H\) whose actual center lies in the pseudoeffective cone, or to exclude the dual obstruction (20) with enough rational control. Neither Riemann–Roch nor a positive formal cubic has been used to supply that missing cone membership. The earlier files, their evidence status, and the prime-surface analysis remain separate inputs.
