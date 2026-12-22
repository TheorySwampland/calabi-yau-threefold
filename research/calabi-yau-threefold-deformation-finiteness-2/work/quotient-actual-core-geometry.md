# Geometry of an actual non-elementary Chern-null core

Date: 2026-10-28. Status: a general geometric and representation-theoretic reduction in arbitrary source rank, with a bounded-source quotient consequence. The new deductions await independent review. Rational-selection implications retain the explicitly stated pending-review status of the predecessor's fixed-support small-fixed-part lemma. All earlier packets remain unchanged.

## General alternative

Let \(Y\) be a smooth projective strict Calabi–Yau threefold, so \(K_Y\simeq\mathcal O_Y\) and \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\). Consider the residual case

\[
 |\operatorname{Aut}(Y)|=\infty,\qquad
 C_0=\operatorname{Nef}(Y)\cap c_2(Y)^\perp\ne\{0\},
 \qquad C_0\cap N^1(Y)_{\mathbb Q}=\{0\}.
 \tag{1}
\]

The condition concerns the full face. Its classes are all nonbig, every infinite-order actual automorphism has positive entropy, and the actual projective action on its span is discrete with finite kernel, by the frozen [null-face reduction](quotient-null-face.md) and [hyperbolic-action theorem](quotient-irrational-cone.md).

The elementary case already gives actual virtual cyclicity and finite-subgroup conjugacy finiteness. Suppose henceforth that the action is non-elementary. Retain the actual Lorentz core and its rational envelope:

\[
 L=\operatorname{span}_{\mathbb R}
 \{\text{nef Perron endpoints of actual infinite-order automorphisms}\},
 \qquad d=\dim_{\mathbb R}L\ge3,
 \qquad E=\langle L\rangle_{\mathbb Q}.
 \tag{2}
\]

Here \(\langle L\rangle_{\mathbb Q}\) means the minimal rational subspace whose realification contains \(L\). The frozen [representation theorem](quotient-lorentz-representation.md) gives absolute irreducibility of the core and

\[
 xy=q(x,y)\gamma\quad(x,y\in L),
 \qquad
 E\subset K=\operatorname{Ann}(W_\gamma+\mathbb Qc_2(Y)),
 \tag{3}
\]

where \(q\) is Lorentzian and \(W_\gamma\) is the rational envelope of the common curve ray. Write \(F(x)=x^3\).

**Theorem 1.** In arbitrary source rank, a residual non-elementary action has the following alternative.

* If \(F|_E\ne0\), then \(d=4\) or \(d=8\). A nonreal Galois-conjugate simple constituent of \(E_{\mathbb C}\), of complex dimension \(d\), carries a Hermitian Clifford pencil that is positive on the entire future timelike cone of \(L\). Dimension four requires compact \(\mathrm{SU}(2)\) multiplicity in the visible connected algebraic image; dimension eight requires a trialitarian \(D_4\) factor as described below.
* If \(F|_E=0\), then the common product ray must be irrational, using the retained rational-square-ray selector. Every finite subgroup has the actual ample-test degeneration specified in Theorem 3 below.

In both alternatives, for every finite subgroup \(G\le\operatorname{Aut}(Y)\),

\[
 E^G=\langle L^G\rangle_{\mathbb Q},
 \qquad
 \operatorname{span}_{\mathbb R}
 \bigl(\overline{\operatorname{Eff}}(Y)\cap(E^G)_{\mathbb R}\bigr)
 \subsetneq(E^G)_{\mathbb R}.
 \tag{4}
\]

Thus a rational common square ray excludes a non-elementary action in every core dimension other than four and eight, independently of source Picard rank or the number of conjugate summands. The theorem does not assert that either exceptional pencil occurs on a compact Calabi–Yau threefold. Nor does it prove finite-subgroup conjugacy in the surviving alternatives.

The cubic restriction is proved in [the new Hodge–Clifford companion](quotient-core-cubic.md). The pseudoeffective and ample-test statements are proved in [the new geometric companion](quotient-core-pseudoeffective.md). Their mechanisms and exact limits are recorded below.

## Why the mixed cubic has only two possible core dimensions

For a timelike nef \(D\) in the relative interior of the endpoint cone in \(L\), the Hodge form

\[
 Q_D(u,v)=Duv
\]

is negative semidefinite on \(E_{\mathbb R}\). Indeed \(D\) is isotropic but not radical for the limiting Hodge form, while \(D^2E=0\) by (3). Each conjugate simple constituent \(M=\sigma L_{\mathbb C}\) also satisfies

\[
 F(M,M,E_{\mathbb C})=0.
 \tag{5}
\]

A real constituent is therefore radical for \(Q_D|_E\). This proves cubic vanishing whenever real conjugates span the envelope, with no bound on their number. A genuinely complex constituent can instead pair with its complex conjugate. The remaining block is the Hermitian pencil

\[
 B_D(v,w)=-D v\overline w\quad(v,w\in M).
 \tag{6}
\]

Pass to the subgroup \(\Gamma_0\) of actual numerical automorphisms whose positive character on \(\gamma\) is trivial. It still has core \(L\); this is proved in the companion using the commutator subgroup and connected Zariski closure. Every conjugate constituent is absolutely irreducible for \(\Gamma_0\) and has an invariant complex symmetric form. A nonzero pencil (6) is positive definite at every relative-interior nef point: positivity under the perturbations \(D\pm\epsilon x\) makes the kernel common to the whole pencil, and irreducibility eliminates it.

The connected Zariski closure on \(L\) is the full connected Lorentz group. The exact new literature input is [Di Scala–Leistner–Neukirchner, arXiv:math/0507047v1, Theorem 2, printed p. 3](https://arxiv.org/pdf/math/0507047v1). Its connectedness and irreducibility hypotheses follow after passing to finite index, which preserves all Perron endpoints by taking powers. This use of the continuous group concerns an invariant polynomial; it does not assert that the continuous group preserves the actual nef cone.

The determinant of (6) is an invariant homogeneous polynomial of degree \(d\). Consequently

\[
 \det B_D=Cq(D,D)^{d/2},\qquad C>0.
 \tag{7}
\]

Polynomial factorization forces \(d\) even. The nonvanishing determinant and connectedness then extend positive definiteness from the actual nef interior to the entire future timelike cone. After choosing \(q(h,h)=1\) and normalizing \(B_h=I\), the spatial matrices satisfy

\[
 \det(tI+B_x)=(t^2-\|x\|^2)^{d/2},
 \qquad B_x^2=\|x\|^2I.
 \tag{8}
\]

There are therefore \(d-1\) anticommuting Hermitian involutions on \(\mathbb C^d\). Repeatedly diagonalizing one and using another to exchange its eigenspaces gives

\[
 2^{\lfloor(d-1)/2\rfloor}\mid d.
 \tag{9}
\]

For even \(d\ge3\), this holds only for \(4\) and \(8\). This proves the first alternative in Theorem 1. In particular, the argument kills the mixed cubic in all odd core dimensions, rather than obtaining only another source-rank threshold.

For every loxodromic \(g\in\Gamma_0\), with core eigenvalues \(\lambda,\lambda^{-1}\), the same exceptional constituent has eigenvalue moduli only \(\lambda^{1/2}\) and \(\lambda^{-1/2}\), each with algebraic multiplicity \(d/2\). The companion proves this using the rank-\(d/2\) endpoint pencils and their positive-definite sum. Thus even the exceptional alternative has a specific spectral requirement on every such actual automorphism.

## The exceptional algebraic image

The [covariance companion](quotient-clifford-covariance.md) makes the two remaining dimensions more precise. Covariance of the normalized pencil identifies its connected normalizer as a spin lift of the Lorentz group together with a compact unitary Clifford commutant. The actual connected algebraic image projects onto the full Lorentz factor. A noncompact simple Lie algebra has no nonzero homomorphism to a compact Lie algebra, so this visible image splits at the Lie-algebra level into the Lorentz factor and a compact kernel.

For \(d=4\), the constituent must be two copies of the same Weyl module. The invariant symmetric form on the constituent pairs the alternating Weyl form with an alternating form on the two-dimensional multiplicity space. Absolute irreducibility of the full actual algebraic image then requires the whole compact \(\mathfrak{su}(2)\) multiplicity factor. The visible Lie algebra is

\[
 \mathfrak{so}(1,3)\oplus\mathfrak{su}(2).
 \tag{9a}
\]

Thus splitting the Clifford module under the Lorentz factor alone does not eliminate this case. The compact factor can mix the copies. It is a kernel in the connected algebraic closure, and need not be a kernel in the actual discrete automorphism group.

For \(d=8\), the Clifford module has multiplicity one. Its scalar unitary commutant becomes finite after imposing the invariant symmetric form, so the visible Lie algebra is \(\mathfrak{so}(1,7)\). The constituent and its complex conjugate are the two orthogonal half-spin modules. Because they are Galois conjugates of the vector core, the Galois stabilizer of the relevant complex \(D_4\) factor must act as the full \(S_3\) on the vector and two half-spin vertices. The primary identification of the forms and real structures is [Deligne, *Notes on Spinors* (1999), Tables 1.4.1 and 1.5.1; triality in §§1.1 and 6.5](https://publications.ias.edu/sites/default/files/79_NotesOnSpinors.pdf).

These are necessary structures of the actual hypothetical cohomological action. Neither has been excluded by compact Calabi–Yau geometry, and neither has been realized here. The covariance argument uses no rational-square selector.

## The character kernel has a simple rational envelope

There is a further useful structure statement, independent of cubic vanishing.

**Proposition 2.** The \(\Gamma_0\)-module \(E\) is irreducible over \(\mathbb Q\), and

\[
 E_{\mathbb C}=M_1\oplus\cdots\oplus M_m
 \tag{10}
\]

is a multiplicity-free sum of pairwise inequivalent absolutely irreducible conjugates of \(L_{\mathbb C}\). The commutant

\[
 \mathbb F=\operatorname{End}_{\Gamma_0}(E)
 \tag{11}
\]

is a number field of degree \(m\). In particular the finite set of constituent subspaces is defined over an algebraic extension of \(\mathbb Q\), although no algebraicity was assumed in constructing the core.

**Proof.** The frozen conjugate-span argument writes \(E_{\mathbb C}\) as a finite sum of conjugate simple modules, so it is semisimple. A loxodromic \(g\in\Gamma_0\) has \(d_1(g)=d_2(g)=\lambda>1\): multiply its forward and inverse nef endpoint classes in (3), and use the trivial character. The strict inequalities \(\sqrt\lambda<\lambda<\lambda^2\) place it under [Lo Bianco, *On the cohomological action of automorphisms of compact Kähler threefolds*, BSMF 147 (2019), Remark 4.13, printed p. 492](https://numdam.org/item/10.24033/bsmf.2790.pdf). Its dominant eigenvalue on the full \(H^2\) is simple. This statement applies to the actual automorphism; no assumption that its unipotent Jordan factor is an automorphism is made.

If two distinct constituent subspaces were isomorphic as \(\Gamma_0\)-modules, apply a field automorphism carrying one to \(L_{\mathbb C}\). It would produce two distinct copies of \(L_{\mathbb C}\) inside the rational ambient representation. The same actual \(g\) would then have its dominant eigenvalue at least twice, a contradiction. This proves multiplicity-freeness and also shows that the full set of conjugates consists of precisely the finitely many summands in (10).

A rational invariant subspace of \(E\) complexifies to a sum of a subset of those pairwise inequivalent summands. The Galois action is transitive on the summands, so a nonzero such subset is the whole set. Thus \(E\) is rationally irreducible. Its endomorphism algebra is a division algebra, while scalar extension to \(\mathbb C\) is \(\mathbb C^m\) by Schur's lemma. Scalar extension here follows from the rational linear equations for commuting with the actual matrices; finitely many of those equations span the entire constraint space. The endomorphism algebra is consequently a commutative field of degree \(m\).

Finally, each constituent has a finite orbit under \(\operatorname{Aut}(\mathbb C/\mathbb Q)\). Grassmannian coordinates in a rational chart therefore have finite field-automorphism orbits and are algebraic. This proves the last assertion. \(\square\)

The proposition does not imply that the actual group is arithmetic, finitely generated, or of finite index in the automorphism group of a lattice. It identifies the rational representation carried by the geometric nef core.

There is a real embedding \(\sigma_0:\mathbb F\hookrightarrow\mathbb R\) characterized by the scalar action of the commutant on \(L\). Thus \(E\) is an \(\mathbb F\)-space of dimension \(d\), and its component at \(\sigma_0\) is \(L\). Every finite subgroup lies in \(\Gamma_0\), since a positive real character is trivial on a finite group, and therefore acts \(\mathbb F\)-linearly. For every finite \(G\),

\[
 \dim_{\mathbb Q}E^G
 =m\dim_{\mathbb R}L^G,
 \qquad m=[\mathbb F:\mathbb Q]\ge2.
 \tag{11a}
\]

The inequality follows because \(m=1\) would make the nef core itself rational, contradicting (1). No normality of \(G\) is required.

## A concrete geometric escape in every finite-action fixed space

The second alternative of Theorem 1 uses the retained rational-square-ray selector only when the common ray is rational. If \(F|_E=0\), choose a positive sum of nef Perron rays. It has numerical dimension two, its minimal rational envelope has zero cubic, and its square lies on \(\gamma\). A rational \(\gamma\) would therefore contradict (1), by [the exact selector statement](quotient-hyperbolic-core.md#a-rational-square-ray-with-zero-envelope-cubic). This is the step with the inherited predecessor-geometry evidence status.

The irrational case has a general geometric obstruction that persists under every finite free action. Fix a rational ample \(H\), normalize \(H\gamma=1\), and write \(E_G=E^G\), \(L_G=L^G\). The rational Reynolds projection gives \(E_G=\langle L_G\rangle_{\mathbb Q}\). Moreover \(L_G\) contains a timelike nef class. A generic such class has minimal rational envelope \(E_G\).

If the pseudoeffective section in (4) contained any relative open cone, choose a rational pseudoeffective basis there and fix the finite union of supports of its divisorial negative parts. Torus recurrence near a large positive multiple of the nef class then produces integral Chern-null pseudoeffective classes whose coefficients on this one fixed support tend to zero. The retained small-fixed-part lemma makes them nef. This proves (4); it requires no vanishing of \(F|_E\), and no uniform estimate for the Chern degrees of prime divisors.

When \(F|_E=0\), the Hodge argument further gives

\[
 L\cdot E_{\mathbb R}\subset\mathbb R\gamma,
 \qquad E\cdot E\subset W_\gamma.
 \tag{12}
\]

Every finite subgroup fixes \(W_\gamma\) pointwise. The restricted ample Hodge form \(q_H|_{E_G}\) is rational, nondegenerate, and Lorentzian. Define the rational curve functional

\[
 \theta_{G,H}(D)=
 \operatorname{Tr}\bigl((q_H|_{E_G})^{-1}(q_D|_{E_G})\bigr).
 \tag{13}
\]

**Theorem 3.** In the cubic-zero alternative, for every finite subgroup \(G\),

\[
 \sup_{B=p_*A}\frac{\theta_{G,H}B}{\gamma B}=+\infty,
 \tag{14}
\]

where \(p:Z\to Y\) ranges over actual smooth projective birational modifications and \(A\) is rational ample on \(Z\). Both denominator and numerator are positive. The tests may be chosen equivariantly; when the action is free, they descend to actual ample tests on the smooth quotient.

After normalization \(\theta_{G,H}B_j=1\), the restricted intersection forms have a subsequential limit

\[
 \gamma B_j\longrightarrow0,
 \qquad q_{B_j}|_{E_G}\longrightarrow Q_\infty\ne0,
 \qquad Q_\infty\le0,
 \qquad L_G\subset\operatorname{rad}Q_\infty.
 \tag{15}
\]

Every integral escaping sequence has unbounded source degree \(H^2B_j\).

**Proof mechanism.** Equation (12) provides a common orthogonal splitting

\[
 (E_G)_{\mathbb R}=L_G\perp N_G
\]

for all ample-test forms. Each test acts by the positive scalar \(\gamma B\) on the Lorentz summand and by a negative-definite form on \(N_G\). Its positive transverse eigenvalues sum to \(\theta_{G,H}B-(\dim L_G)\gamma B\). If (14) were finite, this would bound every transverse form by a fixed multiple of \(\gamma B\). A common relative open cone near a timelike nef class would then be positive on every ample surface on every smooth modification. Surface Hodge index, surface Riemann–Roch and BDPP would make that cone pseudoeffective, contradicting (4).

The trace normalization makes the transverse forms compact after allowing semidefinite limits, giving (15). Averaging tests preserves the ratio, and equivariant common resolutions realize the averages by limits of invariant ample tests. The full argument, including actual quotient descent and integral-degree divergence, is in [the geometric companion](quotient-core-pseudoeffective.md). \(\square\)

This theorem does not turn negative square on one surface into failure of pseudoeffectivity. Its conclusion is the failure of a uniform surface-positivity construction. Ordinary ample tests on \(Y\) alone do not suffice: the use of all modifications is essential for the BDPP step.

## The zero cubic has a totally real trace description

**Proposition 4.** Assume \(F|_E=0\). The field \(\mathbb F\) in (11) is totally real. There is an \(\mathbb F\)-valued nondegenerate symmetric form \(h\) on the \(d\)-dimensional \(\mathbb F\)-space \(E\) such that

\[
 q_H|_E=\operatorname{Tr}_{\mathbb F/\mathbb Q}h.
 \tag{16}
\]

At the distinguished embedding \(\sigma_0\), its signature is \((1,d-1)\) and its space is \(L\). At every other embedding it is negative definite. For each rational divisor class \(D\), there is an element \(a_D\in\mathbb F\), depending rationally and linearly on \(D\), with

\[
 q_D(x,y)=q_H(a_Dx,y),
 \qquad \sigma_0(a_D)=\gamma D.
 \tag{17}
\]

For every actual ample test \(B=p_*A\), the element \(a_B\) is totally positive. All finite-action trace detectors are proportional:

\[
 \theta_{G,H}(D)
 =d_G\operatorname{Tr}_{\mathbb F/\mathbb Q}(a_D)
 =\frac{d_G}{d}\theta_{\{1\},H}(D),
 \qquad d_G=\dim_{\mathbb R}L^G.
 \tag{18}
\]

**Proof.** In this already cubic-zero branch, (12) makes \(q_H|_E\) genuinely \(\Gamma_0\)-invariant: every rational fixed space for an element of \(\Gamma_0\) contains \(\gamma\), hence contains \(W_\gamma\). The form is Lorentzian by ample Hodge index and the positive vector in \(L\).

Each constituent in (10) is self-dual, by Galois conjugation of the invariant symmetric Lorentz form on \(L\). Pairwise inequivalence therefore makes distinct constituents orthogonal for the complexification of \(q_H\), with nondegenerate restriction to each. If a constituent were nonreal, it and its distinct complex conjugate would produce real signature \((d,d)\): the real form on their realification is twice the real part of a nondegenerate complex symmetric form. This contradicts the single positive direction of \(q_H\), since \(d\ge3\). All constituents are consequently real. The commutant has real scalar action on each, so \(\mathbb F\otimes\mathbb R=\mathbb R^m\) and \(\mathbb F\) is totally real. The component \(L\) accounts for the positive direction; the other components are negative definite.

Every field endomorphism is self-adjoint for \(q_H\), as is evident on these real scalar components. Define \(h\) using the nondegenerate field trace pairing by

\[
 \operatorname{Tr}_{\mathbb F/\mathbb Q}\bigl(a h(x,y)\bigr)
 =q_H(ax,y)\quad(a\in\mathbb F).
 \tag{19}
\]

Self-adjointness makes \(h\) symmetric and \(\mathbb F\)-bilinear. Its real components are precisely the orthogonal forms already identified, proving (16).

For every \(D\), (12) also makes \(q_D|_E\) invariant under \(\Gamma_0\). Thus \((q_H|_E)^{-1}(q_D|_E)\) lies in the field commutant and defines \(a_D\). Equation (12) on \(L\), with \(H\gamma=1\), gives \(\sigma_0(a_D)=\gamma D\). On an ample test the restricted form is Lorentzian with positive scale on \(L\) and negative definite on its complement; hence every real embedding of \(a_B\) is positive. Finally \(E^G\) is an \(\mathbb F\)-space of rank \(d_G\) by (11a). Taking the trace of multiplication by \(a_D\) on that space gives (18). \(\square\)

The signature argument is used only after cubic vanishing has supplied actual invariance of \(q_H\). It is not a circular proof of cubic vanishing. This also shows that the normalized ray \(\gamma\) has coordinates in a real number field, since (17) applies to a rational divisor basis; its irrationality remains essential.

Theorem 3 now has a single detector for every finite subgroup: actual ample tests must satisfy

\[
 \frac{\operatorname{Tr}_{\mathbb F/\mathbb Q}(a_B)}
 {\sigma_0(a_B)}\longrightarrow+\infty.
 \tag{20}
\]

The tests and the totally positive field elements come from the given compact source. This is not a construction of a Calabi–Yau example from an abstract arithmetic representation. The compact orthogonal images at the other real embeddings do not imply that the actual group has finite index in an arithmetic group.

## A quotient consequence in arbitrary source rank

The field structure gives a useful consequence even in the nonzero-cubic alternative.

**Proposition 5.** If (1) has non-elementary actual action, then every finite subgroup satisfies

\[
 \dim N^1(Y)_{\mathbb Q}^G\ge4.
 \tag{21}
\]

**Proof.** Put \(W=W_\gamma+\mathbb Qc_2(Y)\), \(w=\dim W\). Every finite subgroup fixes \(W\) pointwise. Since \(E\subset K=\operatorname{Ann}W\), exactness of taking finite-group invariants in characteristic zero gives

\[
 \dim V^G\ge\dim E^G+\dim(V/K)^G
 =m d_G+w,
 \qquad d_G\ge1.
 \tag{22}
\]

If \(w\ge2\), use \(m\ge2\). If \(w=1\), then \(\gamma\) is proportional to the nonzero rational \(c_2\), so its ray is rational. The frozen [two-conjugate-summand exclusion](quotient-hyperbolic-core.md#two-conjugate-summands-force-a-zero-cubic) gives \(m\ge3\). That exclusion uses the retained rational-square selector with its recorded evidence status. Both cases give (21). \(\square\)

**Corollary 6.** Let \(\mathcal B\) be an algebraically bounded collection of smooth projective strict Calabi–Yau threefolds, with no restriction on source Picard number. Its finite free quotients whose Picard number is at most three meet finitely many of the problem's exact smooth-projective deformation classes. With the inherited deformation-nef-spectrum theorem and Martinelli–Schreieder–Tasin, this quotient collection is algebraically bounded.

**Proof.** The retained uniform finite-subgroup-order bound leaves finitely many abstract groups. Use finite smooth integral strata of the retained finite \(H^3\)-action tuple spaces and their separated étale actual free-action spaces. On a connected actual action neighborhood, the invariant rank of the \(H^2\) local system is constant; for a free quotient it equals its Picard number. Thus a selected quotient of rank at most three has that same rank on its generic action branch.

Consider the common geometric generic source of a stratum. Finite automorphism group gives finite actual conjugacy. A rational nef Chern-null class gives the globally bounded rational-null quotient sector, using the already retained spreading/deformation argument. Otherwise the source satisfies (1). If its hyperbolic action is elementary, actual virtual cyclicity gives finite actual conjugacy. If it is non-elementary, Proposition 5 excludes every selected generic action branch. Such a stratum therefore has no selected special action point either, since every finite-type étale action neighborhood dominates an open subset of the stratum.

The frozen [generic actual-conjugacy bridge](quotient-irrational-action.md#a-generic-actual-conjugacy-bridge) gives the exact deformation-finiteness conclusion in the remaining cases. The algebraic-boundedness upgrade separately uses [deformation-nef-spectrum, Theorems A–B, pinned commit \(3849a09\)](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md) and Martinelli–Schreieder–Tasin, with their inherited evidence status. \(\square\)

This family consequence uses a rank condition on the actual quotient local system, which persists on its action neighborhood. It does not replace a required generic-source hypothesis by a condition checked only on special sources.

## What remains for actual finite conjugacy

The new mechanism narrows the actual obstruction in arbitrary rank. Nonzero mixed cubic requires compact \(\mathrm{SU}(2)\) multiplicity in a four-dimensional core or Galois triality in an eight-dimensional core. A cubic-zero core has a totally real trace description and requires one common unbounded ample-test trace ratio for every finite-action fixed space. A bound on that degeneration would give a rational nef null class and move the source into the already bounded rational-null sector.

No such domination bound has been proved here, and neither exceptional pencil has been excluded by compact Calabi–Yau geometry. Actual finite-subgroup conjugacy is therefore still open in these remaining cases. Corollary 6 handles a bounded quotient-rank sector through the same general representation mechanism; bounded-source descent without any quotient-rank restriction remains open.

## Source boundary

The Hodge–Clifford theorem, covariance restriction, multiplicity-free envelope, and totally real trace description are new deductions from actual automorphism and nef geometry. Their external inputs are the connected irreducible Lorentz-group theorem, the simplicity of the dominant cohomological eigenvalue, and the precise spinor types, cited above under their exact hypotheses. The open-cone and trace-escape implications retain the fixed-support selector at predecessor commit `8fd695b4692cba500887221f9a827c61d0c0cb93`, with its pending-review research status. Corollary 6 additionally separates the inherited deformation-spectrum boundedness upgrade from its direct exact-class conclusion. No withdrawn Type-III Chern estimate, automatic nef attainment, cone conjecture, or arithmeticity of the actual automorphism group is used.
