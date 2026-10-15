# The measurable Green coframe and the energy endpoint

Date: 2026-10-16. Status: derived consequences of the absolutely continuous full-pencil theorem. The coframe and its invariant null metric are measurable. Absolute continuity removes the trace-identification obstruction at the natural Sobolev exponent \(W^{1,2}\), but does not establish the required energy or holomorphicity estimates. Independent review remains pending.

## Input

Assume the continuous potential quotient is a point, and retain the conclusions of [the full positive pencil](quotient-null-full-pencil.md). Write \(dV\) for a smooth positive volume measure and

\[
L:\operatorname{Sym}_2(\mathbf R)\longrightarrow
L^1\bigl(\Lambda_{\mathbf R}^{1,1}T^*X\bigr),
\qquad dL(M)=0.
\tag{1}
\]

There is a measurable set \(E\subset X\) of positive volume such that the coefficient pencil vanishes outside \(E\) and is a positive nondegenerate congruence pencil on \(E\). With \(h\) a fixed smooth Hermitian form, the trace of the common Green square satisfies

\[
\mu_*:=R_*\wedge h\sim dV|_E
\sim\operatorname{tr}U_\alpha
\tag{2}
\]

for every actual Green current. In particular, \(\mu_*\ll dV\); no upper bound for its density is assumed. Its measured curve direction is the common null line of the coefficient pencil. One can see this from the geometric product description, or from the positive one-sided classical-wedge inequality and the rank-one polar of \(R_*\).

The fixed identification of the Lorentz source with \(\operatorname{Sym}_2(\mathbf R)\) matters throughout: it makes the factor ambiguity one common phase, rather than an arbitrary change of its two columns.

## A measurable coframe with its phase retained

**Proposition.** There are measurable complex \((1,0)\)-forms \(a,b\), zero outside \(E\), complex linearly independent almost everywhere on \(E\), such that

\[
L(M)=i\sum_{r,s=1}^2 M_{rs}a_r\wedge\overline{a_s},
\qquad (a_1,a_2)=(a,b).
\tag{3}
\]

They can be chosen globally as measurable sections and belong to \(L^2\). Any two choices differ on \(E\) by multiplication of both forms by the same measurable \(U(1)\)-valued function.

**Proof.** In a holomorphic chart, let \(H_1,H_2,C\) be the coefficient matrices of \(L(E_{11}),L(E_{22}),L(E_{12}+E_{21})\). On \(E\), the first two are nonzero positive rank-one matrices with distinct image lines. For such a matrix \(H\), choose the first index \(j\) with \(H_{j\bar j}>0\) and set

\[
r(H)=\frac{He_j}{\sqrt{H_{j\bar j}}}.
\tag{4}
\]

This is a Borel choice with \(r(H)r(H)^*=H\). Put \(a=r(H_1)\), \(b_0=r(H_2)\), interpreting column vectors as covector coefficients. Let \(r,s\) be the rows of the Moore–Penrose left inverse of \([a,b_0]\). Thus

\[
ra=1,\quad rb_0=0,\quad sa=0,\quad sb_0=1.
\tag{5}
\]

The conic classification gives

\[
C=\zeta ab_0^*+\bar\zeta b_0a^*,
\qquad |\zeta|=1,\qquad \zeta=rCs^*.
\tag{6}
\]

Taking \(b=\bar\zeta b_0\) gives \(C=ab^*+ba^*\), proving (3). The diagonal identities make the columns of any alternative factor individual unit multiples of \(a,b\); the cross identity and independence force the two multiples to agree.

A finite atlas and a disjoint Borel partition subordinate to it give a global measurable choice of the actual covectors. This asserts no regularity across the partition boundaries. Pointwise,

\[
|a|_h^2+|b|_h^2=\operatorname{tr}_h L(I),
\tag{7}
\]

so the \(L^1\) bound for \(L(I)\) proves \(a,b\in L^2\). \(\square\)

The pencil thus gives a measurable real coframe of rank four, \((\operatorname{Re}a,\operatorname{Im}a,\operatorname{Re}b,\operatorname{Im}b)\), modulo simultaneous phase rotation, and the complex line

\[
\mathcal K_x=\ker a_x\cap\ker b_x\subset T_{X,x},
\qquad x\in E.
\tag{8}
\]

This is a pointwise structure. No weak derivative of \(a,b\), closed real Betti coordinate, or transverse flat connection follows. Differentiating (3) and dividing by \(a,b\) would require additional regularity.

## The derivative cocycle and a null metric

Write \(A=(a,b)\) as a row of intrinsic covectors, with right multiplication changing its two columns. Suppose the source action is written

\[
\rho(g)M=C_gMC_g^{\mathsf T},\qquad
g^*L(M)=L(\rho(g)M).
\tag{9}
\]

Invertibility makes \(E\) invariant modulo a null set. Since \(G\) is countable, a single null set can be removed to make all formulas hold on a common invariant carrier. Uniqueness of the factor gives measurable phases with

\[
\boxed{g^*A=e^{i\theta_g}AC_g.}
\tag{10}
\]

An oriented determinant-normalized Lorentz action admits real lifts \(C_g\) with \(|\det C_g|=1\); after the usual orientation restriction one can take determinant one. Lifts may satisfy the multiplication law only up to sign, which is absorbed by the phase in (10). A genuine group lift is unnecessary here.

Fix a nowhere-vanishing holomorphic three-form \(\Omega\), and define \(V\) on \(E\) by

\[
\iota_V\Omega=a\wedge b.
\tag{11}
\]

Then \(V\ne0\), \(V\in\mathcal K\), and \(V\in L^1\). A common phase \(e^{i\phi}\) for \(A\) changes \(V\) by \(e^{2i\phi}\). Declaring \(V\) to have length one therefore defines a phase-independent measurable Hermitian metric \(h_{\mathcal K}\).

If \(g^*\Omega=\kappa_g\Omega\), equations (10)–(11) imply

\[
Dg_x(V_x)=
\kappa_g e^{-2i\theta_g(x)}(\det C_g)^{-1}V_{gx}.
\tag{12}
\]

Integration of the volume form of \(\Omega\) on compact \(X\) gives \(|\kappa_g|=1\). Thus \(|\det C_g|=1\) yields

\[
\boxed{g^*h_{\mathcal K}=h_{\mathcal K}\quad\text{on }E.}
\tag{13}
\]

This metric need not be bounded above or below relative to a smooth metric. No smooth-metric derivative bound, logarithmic integrability of a change of frame, or holomorphicity of \(\mathcal K\) is asserted.

## Absolute continuity preserves bounded limits

The endpoint trace difficulty in [the earlier energy criterion](quotient-null-transverse-energy.md#endpoint-identification-can-fail) disappears because the present measure is absolutely continuous and projections are uniformly bounded.

**Lemma.** Let \(\mu=w\,dV\) be finite. If \(F_n\to F\) in \(L^2(dV)\) and \(|F_n|,|F|\le B\), then \(F_n\to F\) in \(L^2(\mu)\).

**Proof.** For every \(K>0\),

\[
\|F_n-F\|_{L^2(\mu)}^2
\le K\|F_n-F\|_{L^2(dV)}^2
   +4B^2\int_{\{w>K\}}w\,dV.
\tag{14}
\]

Let \(n\to\infty\), then \(K\to\infty\). Integrability of \(w\) proves the result. \(\square\)

This concerns bounded sequences, not a bounded embedding of the whole Sobolev space into \(L^2(\mu)\). It requires no Kato condition, uniform density bound, or improved Hölder exponent.

## Promotion at the natural energy exponent

Let \(D''\) be the Dolbeault operator on the endomorphisms of a holomorphic Hermitian bundle \(F\to X\).

**Theorem.** Let \(X\) be compact Kähler, let \(0\ne\mu\ll dV\) be finite, and let \(\Pi\) be a \(\mu\)-measurable orthogonal rank-one projection. Suppose smooth endomorphisms \(Q_n\) satisfy

\[
\begin{gathered}
Q_n=Q_n^*\ge0,\qquad \operatorname{tr}Q_n=1,
\qquad \sup_n\|Q_n\|_{W^{1,2}}<\infty,\\
\|Q_n^2-Q_n\|_{L^2(dV)}\longrightarrow0,\\
(I-Q_n)D''Q_n\longrightarrow0
\quad\text{in distributions},\\
Q_n\longrightarrow\Pi\quad\text{in }L^2(\mu).
\end{gathered}
\tag{15}
\]

Then a coherent rank-one subsheaf of \(F\) has orthogonal projection \(\Pi\), \(\mu\)-almost everywhere. For \(F=T_X\), saturation gives a coherent rank-one foliation.

**Proof.** Sobolev weak compactness and Rellich compactness give a subsequence with

\[
Q_n\rightharpoonup Q\text{ in }W^{1,2},\qquad
Q_n\longrightarrow Q\text{ in }L^2(dV)
\text{ and almost everywhere}.
\tag{16}
\]

Positivity and trace one give \(0\le Q_n\le I\). The algebraic defect gives \(Q=Q^*=Q^2\) and \(\operatorname{tr}Q=1\). In the nonlinear differential equation, the term containing \(Q_n-Q\), tested against a fixed smooth tensor, is bounded by

\[
C\|Q_n-Q\|_{L^2(dV)}\|D''Q_n\|_{L^2(dV)}\longrightarrow0.
\]

The remaining term passes by weak convergence. Hence \((I-Q)D''Q=0\) as an \(L^2\) identity. The weakly holomorphic subbundle theorem gives a coherent rank-one subsheaf with projection \(Q\) outside an analytic set of complex codimension at least two; see [Popovici, Theorem 0.1.1](https://arxiv.org/pdf/math/0311031#page=2).

The bounded-limit lemma applied to (16) gives \(Q_n\to Q\) in \(L^2(\mu)\). Thus \(Q=\Pi\) there. The analytic exceptional set is \(\mu\)-null because \(\mu\ll dV\). Off that set, the coherent projection is smooth and its ambient almost-everywhere equality with \(Q\) also holds \(\mu\)-almost everywhere. This proves identification. A saturated holomorphic line distribution is involutive. \(\square\)

Taking \(F=T_X\), \(\mu=\mu_*\), and \(\Pi=\operatorname{pr}_{\mathcal K}\) strengthens the previous sufficient exponent from \(p>4-2\alpha\), or \(p=2\) with a Kato hypothesis, to plain \(p=2\). The old singular-measure counterexample does not apply because its carrier has zero ambient volume.

The resulting foliation is \(G\)-invariant. Quasi-invariance of \(\mu_*\) and equivariance of \(\mathcal K\) make it and its transform agree \(\mu_*\)-almost everywhere. Distinct saturated coherent lines agree only on a proper analytic locus away from their singularities; that locus is \(\mu_*\)-null, contrary to \(\mu_*\ne0\). The foliation directs \(R_*\) and every actual mixed Green product proportional to it. The accepted [foliation obstruction](quotient-null-foliation-obstruction.md#stronger-bridge-through-the-segre-class), on its stated residue-theorem input, excludes this outcome.

Consequently, for each finite energy bound \(B_0\), the defect

\[
\mathcal D(Q)=
\|Q^2-Q\|_{L^2(dV)}
+\|(I-Q)D''Q\|_{L^1(dV)}
+\|Q-\Pi\|_{L^2(\mu_*)}
\tag{17}
\]

has strictly positive infimum among smooth positive semidefinite Hermitian trace-one fields with \(\|Q\|_{W^{1,2}}\le B_0\), whenever that class is nonempty. Otherwise a sequence with defect tending to zero satisfies (15). No numerical lower bound is obtained.

## Algebraic and measure defects can be arranged

Normalized current smoothing already supplies alignment, as in [the earlier construction](quotient-null-transverse-energy.md#canonical-smooth-approximation). Absolute continuity allows an alternative making both alignment and idempotency automatic.

Choose any measurable orthogonal rank-one projection \(\widetilde\Pi\) on \(X\) extending \(\Pi\) from \(E\). Local unitary frames and a finite Borel partition give such an extension; no continuity is required. Smooth its coefficients with positive kernels in local unitary frames and combine the local averages by a smooth partition of unity. At sufficiently small scales, the active averages stay within their charts. The smooth fields satisfy

\[
Q_\delta=Q_\delta^*\ge0,\qquad
\operatorname{tr}Q_\delta=1,\qquad
Q_\delta\longrightarrow\widetilde\Pi
\quad\text{in }L^2(dV).
\tag{18}
\]

The last assertion is the approximate-identity theorem in finitely many frames. Since the fields are uniformly bounded and \(\widetilde\Pi^2=\widetilde\Pi\), it implies

\[
\|Q_\delta^2-Q_\delta\|_{L^2(dV)}\longrightarrow0.
\tag{19}
\]

The bounded-limit lemma also gives \(Q_\delta\to\Pi\) in \(L^2(\mu_*)\). Only two further estimates would trigger the theorem: bounded ambient \(W^{1,2}\) energy and a vanishing CR defect. Neither follows from an arbitrary measurable extension. In particular, extension outside \(E\) is not holomorphic continuation.

## What the measured geometry still lacks

The transverse graph description and absolute continuity give positive-volume compact subsets of \(E\) where the relevant densities and transverse angles have upper and positive lower bounds. Lusin's theorem makes the finite pencil coefficients continuous on a further positive-volume compact subset. Restriction to a small range cell makes their oscillation on that set arbitrarily small.

These assertions concern a compact set, whose complement may occupy positive measure in every neighborhood. Continuous extensions of supported plaque directions need not agree there with the full pencil. Hence they do not give the whole-neighborhood essential-oscillation bound required by [the elliptic criterion](quotient-null-pencil-ellipticity.md#a-local-regularity-criterion).

There is also a precise saturation issue. If \(V\le U_\alpha\) is a uniform plaque subcurrent, (2) gives \(V(E^c)=0\); disintegration makes \(E\) have full hypersurface volume in almost every plaque of \(V\). This is one-sided saturation. The remainder \(U_\alpha-V\) can carry additional portions of \(E\) outside the subcurrent carrier. Two selected transverse subcurrents therefore need not identify \(E\) with a full product carrier. If the selected uniform currents were trace-equivalent to \(dV|_E\) throughout one box, mutual essential saturation and the QC/Fubini product coordinates would force \(E\) to be null or conull on a smaller box. The accepted \(O(r^2)\) discarded-mass bound provides small loss, not zero local loss or this equivalence.

The advances here are a global measurable coframe modulo phase, its invariant null metric, and removal of the singular-trace obstacle to \(W^{1,2}\) promotion. An open regularity patch, transverse flatness, and holomorphic continuation remain to be proved.

## A Hölder normalized pencil gives a smooth patch

The scalar amplitude does not present a further obstruction once the normalized pencil is Hölder on a whole neighborhood. This is a conditional improvement of the preceding geometric criterion, not an assertion that the accepted partial plaque approximations provide such a neighborhood.

**Proposition.** On a coordinate ball, write the coefficient triple of the pencil as \(\ell=fH\), where \(f\ge0\) belongs to \(L^1\), is not identically zero, and \(H\) is Hölder continuous with values in the nondegenerate congruence-pencil manifold. If \(\mathscr D\ell=0\), where \(\mathscr D\) applies the exterior derivative to each of the three forms, then \(\ell\) is smooth and nondegenerate on a smaller ball meeting its support.

**Proof.** Write \(\mathscr D=\sum_jD_j\partial_j\) in fixed real coordinate frames. Fix \(H_0=H(x_0)\) at a support point and shrink the ball. The line \(\mathbf RH_0\) is elliptic for \(\mathscr D\): a nonzero symbol-kernel triple has all three components proportional to one rank-one form, whereas \(H_0\) is a nondegenerate pencil. By continuity, the polar of \(fH\) lies in an arbitrarily narrow convex cone about the positive ray \(\mathbf R_{\ge0}H_0\). Positivity of \(f\) is needed for this one-sided convex cone. [Arroyo-Rabasa–De Philippis–Hirsch–Rindler–Skorobogatova, Corollary 1.2](https://arxiv.org/pdf/2106.03077#page=3), applied to the homogeneous equation \(\mathscr D\ell=0\), gives \(\ell\in L^2_{\mathrm{loc}}\). Since \(|H|\) is bounded below, \(f\in L^2_{\mathrm{loc}}\).

Apply the constant scalar differential operator \(\sum_i\langle D_iH_0,\partial_i(\cdot)\rangle\) to \(\mathscr D(fH)=0\). It gives

\[
\partial_i\partial_j(a_{ij}f)=0,
\qquad
a_{ij}(x)=\frac12\bigl(
\langle D_iH_0,D_jH(x)\rangle+
\langle D_jH_0,D_iH(x)\rangle\bigr).
\tag{20}
\]

The coefficients are Hölder, and

\[
\sum_{i,j}a_{ij}(x_0)\xi_i\xi_j
=|\mathscr D(\xi)H_0|^2\ge c|\xi|^2.
\tag{21}
\]

Thus \((a_{ij})\) is uniformly elliptic on a sufficiently small ball. The distributional equation is an \(L^2\) local adjoint equation, by density of smooth test functions in \(W^{2,2}_0\). Hölder coefficients have Dini mean oscillation, so [Dong–Kim, Theorem 1.10](https://arxiv.org/pdf/1607.04361#page=3) gives continuity of \(f\). Its \(L^2\) hypothesis is supplied by the preceding higher-integrability step; the theorem is not being applied directly to an arbitrary \(L^1\) solution. The nonnegative-adjoint Harnack estimate [Dong–Escauriaza–Kim, Lemma 4.9](https://arxiv.org/pdf/1704.01520) gives strict positivity on a smaller ball meeting the support. Consequently \(\ell=fH\) is continuous and nondegenerate there. The [continuous-pencil corollary](quotient-null-pencil-ellipticity.md#a-local-regularity-criterion) makes it smooth. \(\square\)

Three full uniformly laminar actual-ray currents provide the geometric input to this proposition when their conormals are distinct on a common box. The common-support and essential-saturation argument above first makes the carrier conull on a smaller box. After a fixed real change and rescaling of source coordinates, take their rays to be \(E_{11}\), \(E_{22}\), and \((e_1+e_2)(e_1+e_2)^{\mathsf T}\). Choose local unit conormals \(n_1,n_2,n_3\) and write

\[
n_3=c_1n_1+c_2n_2,
\qquad c_1c_2\ne0.
\tag{22}
\]

The rank-one pencil identity fixes the relative coframe coefficient \(r=c_2/c_1\): its two columns can be written \(\sqrt f\,n_1\) and \(\sqrt f\,r n_2\), up to common phase. Hence the normalized coefficient triple is determined by the three polar directions. On smaller uniform graph boxes, quasiconformal holonomy gives Hölder dependence of plaques on a transversal, and the Cauchy estimate gives the same type of dependence for their graph derivatives. Inverse holonomy then gives Hölder polar directions in ambient coordinates. The coefficients \(c_1,c_2,r\), and therefore the normalized triple \(H\), are Hölder after shrinking away from coincident directions. The proposition proves that these three full boxes yield a smooth nondegenerate pencil on a smaller open box.

The unresolved step remains obtaining full uniformly laminar boxes, or an equivalent whole-neighborhood Hölder normalized pencil, from the accepted partial subcurrents. The proposition does not replace that step by a positive-volume compact subset, and local smoothness alone does not make the common null line holomorphic.
