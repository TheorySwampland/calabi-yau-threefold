# A source Chern-null class and rank-two quotients

Date: 2026-10-28.

Status: a bounded-source theorem for all rank-two free quotients, using source-null averaging, nef specialization on quotients without divisorial contractions, and finite-type actual action loci. No bound on arbitrary exceptional-curve degree is assumed. The global Calabi–Yau deformation-finiteness problem remains open; independent mathematical review remains pending.

## The source-null alternative

Let \(\mathcal B\) be a bounded collection of smooth projective strict Calabi–Yau threefolds. Consider free finite quotients

\[
p:Y\longrightarrow X=Y/G,\qquad Y\in\mathcal B,\qquad \rho(X)=2.
\tag{1}
\]

The retained [quotient numerical-data theorem](quotient-numerical-data.md) gives finitely many integral cubic/Chern triples for \(X\). The [finite-cover theorem](finite-cover-descent.md) bounds \(|G|\). The flat case \(c_2(Y)\equiv0\) is the previously controlled type-A sector.

**Theorem 1.** The quotients (1) whose sources admit a nonzero real nef class \(\alpha\) satisfying

\[
c_2(Y)\alpha=0
\tag{2}
\]

are algebraically bounded. Rationality of \(\alpha\) is unnecessary.

**Proof.** Form the actual finite-group average

\[
A=\sum_{g\in G}g^*\alpha.
\tag{3}
\]

It is nef, invariant and Chern-null. It is nonzero: for an ample \(H\), each nonzero nef summand has strictly positive \(H^2\)-degree. Finite pullback identifies \(N^1(X)_{\mathbf R}\) with \(N^1(Y)_{\mathbf R}^G\), so

\[
A=p^*a
\]

for a nonzero nef \(a\in N^1(X)_{\mathbf R}\). Étaleness gives \(c_2(X)a=0\).

Outside the flat sector the Chern functional on \(X\) is nonzero. Indeed the average of an ample source class is an invariant ample class with positive source Chern degree. As \(\rho(X)=2\), the kernel of this nonzero integral functional is a rational line. Therefore the ray of \(a\) contains a primitive integral nef class \(P\).

If \(P^3>0\), it is already an integral nef-big selector. For each of the finitely many integral quotient triples \((\Lambda,F,c)\), the primitive generator of \(\ker c\) has just two signs. The positive values \(F(P)\) thus form a finite set. This uniformly bounds \(\eta(X)\) in the big case.

If \(P^3=0\), the accepted numerical-semiampleness theorem supplies a semiample numerical representative of a positive rational multiple of \(P\). Its morphism has positive-dimensional base of dimension less than three. These are actual fibered quotients, bounded by the retained fibered-CY3 theorem, in the precise scope used in [quotient cone selection](quotient-cone-selection.md#rational-escape-in-rank-two) and [the Wilson-extension note](quotient-wilson-extension.md#branch-already-covered). Taking the union with the nef-big sector proves the claim. \(\square\)

The rank-two hypothesis enters after averaging. It makes the invariant Chern-null space one-dimensional and rational, even when the original class is an irrational ray. The argument does not promote an arbitrary real nef class to a rational class.

Theorem 1 replaces the exceptional-degree problem whenever a real Chern-null nef class exists on the source. No small contraction, wall selection, or automorphism conjugation is needed in that sector.

## The positive source alternative

For a fixed source \(Y\), write

\[
\mathcal N_Y=\operatorname{Nef}(Y),\qquad
\mathcal M_Y=\overline{\operatorname{Mov}}(Y),\qquad
c_Y=c_2(Y).
\]

The retained [Chern-null movable lemma](quotient-rank-two-small.md#a-chern-zero-movable-class) states

\[
\mathcal M_Y\cap\ker c_Y
=\mathcal N_Y\cap\ker c_Y,
\qquad c_Y\ge0\text{ on }\mathcal M_Y.
\tag{4}
\]

Consequently absence of (2) is exactly strict positivity of \(c_Y\) on \(\mathcal M_Y\setminus\{0\}\).

**Lemma 2.** If \(c_Y\) is strictly positive on \(\mathcal N_Y\setminus\{0\}\), then the subgroup

\[
\operatorname{Bir}(Y)_{c_Y}
=\{g\in\operatorname{Bir}(Y):c_Y(g^*D)=c_Y(D)
\text{ for every }D\in N^1(Y)\}
\tag{5}
\]

is finite.

**Proof.** Equation (4) makes

\[
K_Y=\{D\in\mathcal M_Y:c_Y(D)=1\}
\tag{6}
\]

compact. If it were unbounded, normalize an unbounded sequence by a Euclidean norm and take a limit in the closed movable cone. The resulting nonzero vector would have Chern degree zero.

A birational map between smooth projective minimal Calabi–Yau threefolds is an isomorphism in codimension one; it acts integrally on the free divisor lattice and preserves the closed movable cone. Thus each element of (5) preserves (6). Choose finitely many linearly independent ample integral classes. Their images have fixed positive Chern degrees and lie in compact scalar multiples of (6), so there are only finitely many possible image tuples in the integral lattice. The numerical image of (5) is finite.

Its numerical kernel is finite. A birational self-map acting trivially on the free divisor lattice sends an ample line bundle to a numerically equivalent ample strict transform. The induced identification of section rings, after taking a sufficiently divisible multiple to remove the finite torsion ambiguity, makes the birational map regular. It then belongs to the finite group preserving that ample numerical class. Equivalently, an ample class cannot be moved through a nontrivial directed flop while remaining ample at both ends. This proves finiteness of (5). \(\square\)

In particular \(\operatorname{Aut}(Y)\) is finite in the positive-source alternative. Conversely, infinite \(\operatorname{Aut}(Y)\) forces the existence of a nonzero real nef Chern-null class, by the same compact-slice argument applied only to the nef cone.

**Corollary 3.** All rank-two free quotients of any one fixed strict Calabi–Yau threefold \(Y\) are algebraically bounded.

**Proof.** If \(\operatorname{Aut}(Y)\) is finite, there are only finitely many subgroups and hence finitely many quotients. If it is infinite, the preceding paragraph supplies (2), and Theorem 1 applies to the singleton bounded source collection. \(\square\)

This is a statement about actual automorphism groups and ordinary quotient varieties. It is not obtained by replacing actual conjugacy with conjugacy inside an arithmetic tensor stabilizer.

## The quotient specialization bridge

A direct specialization argument on source automorphisms is insufficient. [Lutz, arXiv:2410.05949v3, Proposition 6.10](https://arxiv.org/html/2410.05949v3#S6) places generic automorphisms in a semidirect product involving the small Wilson group. The transported generic divisor matrix can differ from the matrix of the central birational restriction by a Weyl correction. Thus Lemma 2 does not, by itself, prove generic finiteness of source automorphisms from one positive-Chern special fiber.

The correction is avoided by working on the quotient.

**Lemma 4.** Let \(\mathscr X\to\operatorname{Spec}R\) be a smooth projective family of strict Calabi–Yau threefolds over a complex geometric DVR, with quotient Picard rank two. Suppose its special fiber \(X_0\) has no divisorial contraction. A rational divisor class that is nef on the geometric generic fiber specializes to a nef class on \(X_0\).

**Proof.** After a finite extension of the DVR, represent the generic class by a line bundle and extend it over the regular total space. Write \(D\) for the resulting classes and let \(H\) be relatively ample. If \(D_0\) were not nef, the segment

\[
P_t=(1-t)H_0+tD_0,\qquad 0\le t\le1,
\tag{7}
\]

would meet its first nef boundary at some \(t_0<1\). On the generic fiber, the same class is ample for every \(t<1\). Its cubic is constant in the family, so \(P_{t_0}^3>0\). The central boundary is therefore nef and big; local rational polyhedrality makes \(t_0\) rational. Since the central fiber has no divisorial contraction, its supporting contraction is small.

A small contraction on a smooth Calabi–Yau threefold deforms as a nontrivial small flop on every nearby fiber, with its supporting class transported in the divisor local system. This is the deformation result cited in [Lutz, Proposition 5.4](https://arxiv.org/html/2410.05949v3#S5.SS2) from Kollár–Mori, Theorem 12.6.2, and used explicitly in [Lutz's proof of Theorem 4.15, case A](https://arxiv.org/html/2410.05949v3#S4). It contradicts ampleness of \(P_{t_0}\) on the generic fiber. More explicitly, the cubic change of the central flop is a nonzero \(T\ell^3\); both cubics in the smooth relative flop are locally constant in the natural marking, so the generic relative modification cannot become an isomorphism. \(\square\)

The detailed line-bundle, relative-contraction and marking formulation is in [the deformation companion](quotient-degree-deformation.md). The proof does not identify a generic source automorphism with its central divisor matrix.

## Bounded family theorem

**Theorem 5.** Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds. Then all free finite quotients \(Y/G\), with \(Y\in\mathcal B\) and quotient Picard number two, form an algebraically bounded collection.

**Proof.** There are already uniformly bounded sectors:

* Sources with a nonzero real nef Chern-null class are handled by Theorem 1, including the previously controlled flat case.
* Quotients having any divisorial contraction are handled by the finite quotient cubic list and [the rank-two divisorial selector](contraction-wall-transport.md#rank-two-consequence).

Call an action **residual** if it belongs to neither sector. Its source has strictly positive Chern functional on the nonzero nef cone, and its quotient has no divisorial contraction.

Present \(\mathcal B\) by finitely many smooth projective families over smooth finite-type complex bases \(B\). The order of \(G\) is uniformly bounded, so only finitely many abstract groups must be considered. For each such group, the retained CDK construction gives a finite reduced space

\[
T_G\longrightarrow B
\tag{8}
\]

of tuples of integral polarized \(H^3\)-isometries satisfying the group multiplication relations. Let \(R_G\) be the locally finite-type space of actual free \(G\)-actions. The morphism

\[
R_G\longrightarrow T_G
\tag{9}
\]

is separated and étale. The tuple of relative automorphism spaces is étale over the isometry tuple space by the retained local-Torelli comparison. Once a cohomological multiplication relation holds, the discrepancy between its lifts lies in the separated étale \(H^3\)-kernel. Requiring that discrepancy to be the identity is open and closed. Freeness is open. These give (9).

Take a finite smooth stratification of \(T_G\). Let \(S\) be one integral stratum admitting a residual action \(r\). An étale branch through \(r\) dominates \(S\). We claim that the geometric generic source over \(S\) has finite automorphism group.

If that automorphism group were infinite, compactness of a strictly positive Chern slice would fail, supplying a nonzero real nef Chern-null class on the geometric generic source. Average it over the generic \(G\)-action on the branch. As in Theorem 1, the quotient's rank-two invariant lattice turns this into a nonzero rational nef Chern-null class on the geometric generic quotient. The quotient divisor rank is locally constant in the strict-CY3 family; a finite marking or field extension may be made to represent its primitive null line by a line bundle.

Specialize on one geometric DVR from the generic branch to \(r\), allowing a finite extension to define that line bundle. Lemma 4 makes its central class nef. It remains nonzero because its intersection with the square of a relatively ample class is positive and constant. The Chern pairing is also constant. Pullback gives a nonzero nef Chern-null class on the residual source, a contradiction.

Thus the geometric generic source automorphism group over \(S\) is finite. It follows that (9) has finite geometric generic fiber over \(S\): there are only finitely many homomorphisms from the fixed finite group \(G\) to that generic automorphism group. The retained normalization/Zariski-Main lemma now makes \(R_G|_S\) finite type, since it is separated étale over the normal integral finite-type base \(S\).

There are finitely many strata. Select those admitting a residual action; each has just been proved to have finite-type action space. Over these spaces the universal free quotient exists, is smooth, and is projective by descent of the canonically linearized norm of a relative ample bundle. Therefore all residual quotients lie in finitely many smooth projective families of finite type. Combining them with the two bounded sectors proves the theorem. \(\square\)

The global CDK space, separated étale automorphism comparison, and normalization/Zariski-Main lemma are inherited from [the predecessor Hodge-isometry theorem](../../calabi-yau-threefold-deformation-finiteness/work/quotient-hodge-isometry.md). The new use is stratum by stratum on the finite group-action isometry loci: one residual action forces finiteness of the common generic source automorphism group on that stratum. No assumption that the entire original bounding family has finite generic automorphism group is made.

The fixed geometric DVR can be chosen after blowing up the residual point in a smooth action branch and taking the valuation at an exceptional divisor; its geometric special fiber is a field extension of the same central quotient. This keeps one specialization of the divisor data, rather than choosing unrelated markings for different automorphisms. The finite extensions used to define the generic null line do not change the central geometric no-divisorial-contraction hypothesis.

**Corollary 6.** There is a constant \(C(\mathcal B)\) such that every action in Theorem 5 preserves a genuinely \(G\)-linearized ample line bundle \(A\) on \(Y\) with

\[
A^3\le C(\mathcal B).
\tag{10}
\]

**Proof.** Boundedness of the quotients supplies ample line bundles \(L_X\) of uniformly bounded cube. Take \(A=p^*L_X\), with its canonical descent linearization. Then \(A^3=|G|L_X^3\), and the covering degree is uniformly bounded. \(\square\)

On the residual sector the proof gives more directly bounded norm-polarization data on the original finite-type source/action presentations. The corollary for the full collection uses actual quotient line bundles, so numerical invariance is not being substituted for linearization.

## Scope of the conclusion

Theorem 5 replaces the missing exceptional-degree bound for rank-two quotients. It does not assert a degree bound for every wall or every marking, and it does not assert boundedness of all flop models of a bounded source. The [all-reducible bounded-degree theorem](reducible-flop-degree.md) remains a separate geometric selector, now unnecessary for the final residual-family argument.

The theorem does not bound arbitrary Calabi–Yau threefolds, nor all free quotients in higher Picard rank. In higher invariant rank, the averaged real Chern-null class need not lie on a rational line, so the key step of Theorem 1 and of the residual generic argument is absent.

The [fixed-point companion](quotient-degree-fixed-point.md) gives an actual compact obstruction to an alternative tensor-orbit selector. The proof here uses actual automorphisms and actual quotient families; it assumes neither arithmeticity of the actual automorphism group nor geodesic convexity of a tensor-group orbit inside the ample cone.
