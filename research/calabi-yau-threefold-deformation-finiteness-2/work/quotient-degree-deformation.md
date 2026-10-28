# Quotient nef classes under deformation

Date: 2026-10-28. Status: a rank-two nef-specialization lemma, its application to generic automorphism finiteness, and the bounded-source quotient completion, with complete arguments awaiting independent review. The global Hodge-isometry parameter space is retained from the predecessor, not claimed as new.

## Result

**Theorem.** Let \(\mathscr Y\to B\) be a smooth projective family of strict Calabi–Yau threefolds over a smooth connected germ, carrying a fiberwise free action of a fixed finite group \(G\). Write \(\mathscr X=\mathscr Y/G\). Suppose the distinguished fiber satisfies

\[
\rho(X_0)=2,
\qquad
X_0\text{ has no projective divisorial contraction},
\tag{1}
\]

and

\[
c_2(Y_0)\cdot\alpha>0
\quad\text{for every }0\ne\alpha\in\operatorname{Nef}(Y_0).
\tag{2}
\]

Then the automorphism group of a very general source fiber \(Y_b\) is finite. Equivalently, after algebraizing the germ, its geometric generic source fiber has finite automorphism group.

The key input is a more direct statement about the quotient: in a smooth family of strict Calabi–Yau threefolds of Picard rank two, a class nef on the generic fiber specializes to a nef class on any fiber satisfying (1). No compatibility between birational specialization of a source automorphism and its action on \(H^2\) is assumed.

This addresses the remaining action-position problem by testing a generic nef class on the quotient. Combined with the source-null averaging theorem, the rank-two divisorial selector and the retained finite-type action-locus argument, it gives the following result.

**Corollary.** All Picard-rank-two finite free quotients of an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds are algebraically bounded. In particular they meet finitely many smooth projective deformation classes.

The source Picard number and fundamental group are unrestricted. The proof does not bound exceptional degrees of arbitrary marked small walls or assume a bounded family of flopped sources.

## Persistence of a small wall

Let \(V\) be a smooth projective strict Calabi–Yau threefold and let

\[
f:V\longrightarrow Z
\tag{3}
\]

be a primitive small contraction, supported by an integral nef-big divisor \(P\). A sufficiently divisible multiple of \(P\) is basepoint free. Line bundles extend uniquely over the Kuranishi germ because \(H^1(\mathcal O_V)=H^2(\mathcal O_V)=0\), and cohomology and base change extend the basepoint-free system after shrinking. Thus (3) extends to a relative birational contraction. This is the construction at the beginning of [Lutz, §3.2](https://arxiv.org/html/2410.05949v3#S3.SS2).

The small flop \(V\dashrightarrow V^+\) extends to smooth Kuranishi families, compatibly with strict transform of divisors. The precise cited input is Kollár–Mori, *Birational Geometry of Algebraic Varieties*, 12.6.2, used in [Lutz, Proposition 5.4](https://arxiv.org/html/2410.05949v3#S5.SS2). The proof of Lutz's Theorem 4.15 explicitly distinguishes small central contractions as type A flops, which restrict to flops on every fiber. That persistence is also visible numerically: in the natural divisor marking,

\[
F_{V^+}-F_V=-T\ell^3,\qquad T>0,
\tag{4}
\]

where \(\ell\) is the primitive positive covector of the contracted ray. The two cubic tensors are locally constant in their smooth families. If the nearby relative flop became an isomorphism, their difference in this same marking would vanish, contrary to (4).

For Picard rank two this gives the following useful formulation. Every nearby fiber has a nontrivial contracted curve, and its class lies in \(P^\perp\), the same one-dimensional numerical curve space as the original contracted ray. A relatively ample class fixes the positive orientation. Hence

\[
\ell(D)<0
\quad\Longrightarrow\quad
D\text{ is not nef on any sufficiently nearby fiber.}
\tag{5}
\]

The compatibility in (4) is valid because the central birational map is small. It is precisely the compatibility that can fail for a family transformation whose central exceptional locus contains a divisor; that separate issue is explained below.

## Rank-two nef specialization

**Lemma.** Let \(\pi:\mathscr V\to B\) be a smooth projective family of strict Calabi–Yau threefolds over a connected germ, with \(\rho(V_b)=2\). Identify their real divisor spaces by parallel transport. Suppose \(V_0\) has no projective divisorial contraction. If a class \(D\) is nef on the generic fiber, or on very general fibers, then \(D\) is nef on \(V_0\).

**Proof.** Choose a relatively ample class \(H\). Suppose \(D\) is not nef on \(V_0\). The segment

\[
D_t=(1-t)H+tD,\qquad 0\le t\le1,
\tag{6}
\]

starts inside \(\operatorname{Nef}(V_0)\) and exits it at some \(0<t_0<1\). On a very general fiber, \(D_t\) is ample for every \(t<1\), since it is a positive sum of an ample and a nef class. Therefore

\[
D_{t_0}^3>0.
\tag{7}
\]

The cube is unchanged by parallel transport, so the first central boundary point is nef and big. The nef cone is locally rational polyhedral in the big cone. In rank two its supporting boundary ray has a primitive integral generator \(P\), which is nef and big and defines a primitive birational contraction. These local polyhedrality and contraction inputs are the retained setup in [contraction-wall transport](contraction-wall-transport.md).

By the hypothesis on \(V_0\), this contraction is small. Let \(\ell\) be its positive contracted-ray covector. Since the segment crosses its supporting line, \(\ell(D)<0\). Persistence (5) contradicts nefness of \(D\) on very general fibers. Thus \(D\) is nef on \(V_0\). ∎

The lemma allows \(D^3=0\). The positive cube needed for the contraction is the cube of the interior segment point (7), not the cube of its endpoint. It also does not assert that every irrational nef boundary ray is attained by a rational class. The rational wall used in the proof lies in the nef-big region.

For the algebraic application one can use a single trait and avoid a full marking assertion. Let \(R\) be a DVR, let \(\mathscr V\to\operatorname{Spec}R\) be smooth and projective, and let an integral generic nef class extend to a line bundle \(\mathscr D\). Smoothness over the regular ring \(R\) makes the total space regular, so such an extension exists by taking the closure of a generic Cartier divisor, after a finite extension if necessary. Cubes and mixed intersections of \(\mathscr D\) and a relatively ample \(\mathscr H\) are constant. Thus (6)–(7) hold over this trait. At a non-nef specialization, the primitive rational boundary class is a rational linear combination of \(H_0,D_0\); after clearing denominators its line bundle extends as the same combination of \(\mathscr H,\mathscr D\). The relative small-flop statement above applies by completion and base change. Its generic contraction would have an ample supporting class, a contradiction. This proves the trait version of the lemma as well.

## Infinite automorphisms force a null nef class

For clarity, the elementary implication used here is

\[
\operatorname{Aut}(Y)\text{ infinite}
\quad\Longrightarrow\quad
\operatorname{Nef}(Y)\cap\ker c_2(Y)\ne\{0\}.
\tag{8}
\]

Indeed \(c_2\) is nonnegative on the nef cone. If it is strictly positive on every nonzero nef class, the slice

\[
K_Y=\{D\in\operatorname{Nef}(Y):c_2(Y)D=1\}
\tag{9}
\]

is compact. To prove boundedness directly, an unbounded sequence in the slice, divided by its norm, would converge to a nonzero nef class annihilated by \(c_2\). Every automorphism preserves the lattice, the cone and the slice. Choosing a spanning collection of points in (9) bounds all matrix entries, so the integral numerical image of the automorphism group is finite.

The numerical kernel is finite too. It preserves the numerical class of an ample line bundle; killing the finite Picard torsion makes a fixed ample power invariant as a line bundle. Its polarized automorphism group is zero-dimensional because \(H^0(Y,T_Y)=0\), and is of finite type, hence finite. This proves (8). These are the same compact-slice and numerical-kernel arguments retained in [finite-cover descent](finite-cover-descent.md); they use actual automorphisms and no arithmeticity assumption.

## Averaging on the moving quotient

Suppose, contrary to the theorem, that the very general source fiber \(Y_b\) has infinite automorphism group. By (8) choose

\[
0\ne\alpha_b\in\operatorname{Nef}(Y_b),\qquad
c_2(Y_b)\alpha_b=0.
\]

Average over the actual free group action:

\[
\bar\alpha_b=\sum_{g\in G}g^*\alpha_b.
\tag{10}
\]

This class is nef, \(G\)-invariant and \(c_2\)-null. It is nonzero: intersection with the square of any ample class is positive on every nonzero summand. Finite étale descent identifies

\[
N^1(X_b)_{\mathbf R}\xrightarrow{p_b^*}
N^1(Y_b)_{\mathbf R}^{G},
\tag{11}
\]

and nefness descends under a finite surjective map. Thus \(\bar\alpha_b=p_b^*\beta_b\) for a nonzero nef class \(\beta_b\) with \(c_2(X_b)\beta_b=0\).

The quotient \(c_2\)-functional is nonzero. At the distinguished fiber, its value on an ample class is positive by (2) and

\[
c_2(Y_0)p_0^*L=|G|c_2(X_0)L.
\tag{12}
\]

It remains nonzero under parallel transport. Since \(\rho(X_b)=2\), its kernel is a rational line in the rank-two divisor lattice. Choose a primitive integral generator \(P\), with sign fixed by intersection with the square of a relatively ample class. Equation (10) shows that this same oriented class is nef on very general quotient fibers. The rank-two specialization lemma gives

\[
P\in\operatorname{Nef}(X_0),\qquad
c_2(X_0)P=0.
\tag{13}
\]

Pullback makes \(p_0^*P\) a nonzero nef \(c_2(Y_0)\)-null class. This contradicts (2) and proves the theorem.

No fibration theorem is needed for this contradiction. In particular neither semiampleness of the null class nor a bound on its cube is used. The only semiampleness invoked is the ordinary nef-big basepoint-free input at the first wall in (7).

## Application to an actual action locus

The predecessor's [Hodge-isometry criterion](../../calabi-yau-threefold-deformation-finiteness/work/quotient-hodge-isometry.md) already constructs the global finite algebraic space of integral \(H^3\)-Hodge isometries by Cattani–Deligne–Kaplan and proves that the reduced relative automorphism scheme maps to it by a separated étale morphism. Its local comparison explicitly covers pullbacks of arbitrary families, after taking reduced structures. These are inherited inputs here.

Fix an abstract finite group \(G\), and let \(T_G\) be the reduced space of tuples in the finite Hodge-isometry space satisfying the multiplication table and identity relation of \(G\). It is finite over the original source base \(B\). This allows nonfaithful third-cohomology representations.

The actual free-action space \(R_G\to T_G\) is separated and étale. Here is the relation check explicitly. Pull back the finite product of the retained separated étale maps \(\operatorname{Aut}_{B}(\mathscr Y)_{\mathrm{red}}\to T\) to \(T_G\). For each group relation, the corresponding word in the universal actual automorphisms has trivial third-cohomology action. It therefore maps to the kernel space

\[
\mathcal K=\ker\bigl(\operatorname{Aut}_{B}(\mathscr Y)_{\mathrm{red}}\to T\bigr),
\]

which is separated and étale over \(B\). Its identity section is both open and closed. Requiring the word to be the identity selects an open-and-closed subscheme. There are only finitely many relations. Finally, freeness is open: for each nonidentity element, the universal fixed locus is closed in the projective source family, so its image in the action parameter space is closed. Removing all those images preserves étaleness. Freeness also makes the actual action faithful, regardless of the faithfulness of its \(H^3\)-representation.

Stratify \(T_G\) into finitely many smooth integral locally closed strata. On such a stratum \(T\), the restricted map \(R_G|_T\to T\) remains separated and étale. Suppose a point of this space has a source and quotient satisfying (1)–(2). An étale neighborhood of that point carries the actual free \(G\)-action and dominates an open part of \(T\). Apply the theorem to this family. It shows that the geometric generic source over \(T\) has finite automorphism group. Consequently the geometric generic fiber of the entire \(R_G|_T\to T\), including all its branches, is finite: it consists of homomorphisms from the fixed finite \(G\) into the automorphism group of the same geometric generic source, subject to the given representation and freeness conditions.

One residual action is enough for this conclusion. Finiteness is a conclusion about the common generic source over \(T\), not just about the one action component passing through the selected point.

The predecessor's separated-étale finite-type lemma now applies on the normal integral stratum \(T\): a separated étale scheme with finite geometric generic fiber is of finite type, even if quasi-compactness was not known initially. Thus the actual action locus over this entire stratum is of finite type.

This is the new input into that global argument: a residual rank-two quotient point forces finiteness of the generic covering automorphism group on its actual Hodge-action locus. It does not infer finiteness of actual lifts merely from the finite number of Hodge-action germs.

## One trait through the residual point

Here is a fixed algebraic specialization realizing the generic-to-special argument on a higher-dimensional action stratum. Choose a smooth irreducible finite-type étale neighborhood \(U\to T\) in \(R_G|_T\), containing the residual point \(u\). Its function field is a finite extension of \(k(T)\), and it already carries the actual \(G\)-action. If \(\dim U=1\), use the local DVR at \(u\). If \(\dim U\ge2\), blow up \(U\) at \(u\) and take the local DVR at the generic point of the exceptional divisor. Its fraction field is \(k(U)\), and its residue field is an extension of \(\mathbf C\); the special source and quotient are base changes of \(Y_u,X_u\).

If the geometric generic source had infinite automorphism group, (8)–(11) would give a nef ray in the kernel of the nonzero quotient Chern functional. Rank two makes that ray rational. Choose an integral line bundle on the ray after a finite extension of the fraction field, extend the valuation to that extension, and extend the line bundle over the resulting regular smooth total space. Its nonzero specialization is detected by

\[
P_\eta\cdot H_\eta^2=P_0\cdot H_0^2>0.
\tag{16}
\]

The cubic and Chern degree remain constant; the latter also follows from Riemann–Roch and constancy of the Euler characteristic. The trait form of the nef-specialization lemma now gives a nonzero nef Chern-null class on the residual quotient, contrary to (2).

Extension of the algebraically closed ground field does not change the nef cone or the divisor lattice of the distinguished complex strict Calabi–Yau fiber. In particular the no-divisorial hypothesis remains valid: its Picard scheme is discrete, so any divisor class defining such a contraction after extension already comes from the complex fiber. Thus the residue-field extension in this construction introduces no additional geometric hypothesis. When \(\dim T=0\), generic finiteness is simply finiteness of \(\operatorname{Aut}(Y_u)\), which follows immediately from (2) and the compact-slice argument.

## Completion for a bounded source collection

Present the bounded collection by finitely many smooth projective source families over smooth finite-type bases. The retained [finite-cover theorem](finite-cover-descent.md) bounds the order of every finite subgroup of their fibers' automorphism groups, so only finitely many abstract \(G\) occur. The retained [quotient numerical-data theorem](quotient-numerical-data.md) gives finitely many integral quotient cubic and Chern tensors.

The rank-two quotients split into the following exhaustive collection:

* Those whose sources have a nonzero real nef Chern-null class are bounded by [the source-null averaging theorem](quotient-exceptional-degree.md#the-source-null-alternative), including its separately retained flat case.
* Those having a projective divisorial contraction are bounded by [the rank-two divisorial selector](contraction-wall-transport.md#rank-two-consequence), applied to the finite quotient cubic list.
* Every remaining quotient is represented by a residual action satisfying (1)–(2).

For each of the finitely many groups \(G\), form \(T_G\) and choose a finite smooth integral stratification as above. Select the strata admitting at least one residual action. There are finitely many such strata; no constructibility assertion about the set of residual points is needed. On every selected stratum the entire free-action space is of finite type, by the generic-finiteness argument. Its universal quotient is a smooth projective family: finite étale descent gives smoothness, and the tensor product of the translates of a relative source polarization has its canonical permutation linearization and descends to a relatively ample line bundle.

These finitely many finite-type quotient families contain all residual quotients. The two other sectors are already bounded. Taking their union proves the corollary. A finite smooth stratification of the quotient parameter spaces supplies the precise smooth projective deformation finiteness used in the problem.

Neither the properness of the full relative automorphism space nor the extension of each generic automorphism across every special fiber is needed. The finite-type conclusion uses only the retained separated étale map, finiteness of the generic source automorphism group on strata that actually contain a residual action, and the two bounded complementary sectors.

## Why direct source specialization is different

Matsusaka–Mumford gives birational specialization over a non-ruled smooth special fiber. It does not identify the induced strict-transform action on special-fiber divisors with the generic matrix transported in the cohomology local system. The missing terms can arise from vertical divisorial components of the limiting graph.

The precise Calabi–Yau statement is [Lutz, Proposition 6.10, equation (19)](https://arxiv.org/html/2410.05949v3#S6.SS3). For a very general deformation family, it supplies an injection

\[
\operatorname{Aut}(\mathscr Y_\eta)
\hookrightarrow W_Y^{\mathrm{sm}}\rtimes\operatorname{Aut}(Y),
\tag{17}
\]

where \(W_Y^{\mathrm{sm}}\) is generated by the reflections associated with elliptic quasi-ruled surfaces. If \(\Theta^0\) is the transported generic divisor action and \(\bar\theta\) its actual special automorphism, the formula is

\[
\bar\theta_*=w(\Theta)\circ\Theta^0,
\qquad w(\Theta)\in W_Y^{\mathrm{sm}}.
\tag{18}
\]

The correction cannot simply be omitted. The small Wilson group preserves the generic nef cone; it need not preserve the special movable cone whose \(c_2=1\) slice is compact. Thus positivity of \(c_2\) on that special movable cone does not, by itself, make the target in (17) finite.

As a valid special case, if \(c_2\) is strictly positive on the special nef cone and \(W_Y^{\mathrm{sm}}\) is finite, generic automorphism finiteness does follow. The compact-slice argument makes \(\operatorname{Aut}(Y)\) finite, and (17) has finite target. This includes the case of no elliptic quasi-ruled surfaces, when \(W_Y^{\mathrm{sm}}=1\). Equivalently, Lutz's Theorem 1.4 makes the generic nef cone a finite union of translates of the special nef cone; the small reflections preserve \(c_2\), as seen from their monodromy realization in §4.5. Taking closures preserves compactness of the \(c_2=1\) slice.

The quotient argument above requires no finiteness of \(W_Y^{\mathrm{sm}}\) on the source. Its no-divisorial hypothesis is imposed on the rank-two quotient, where a hypothetical loss of nefness would have to cross a persistent small wall. That is the distinction that makes the argument applicable to the residual free-action problem.
