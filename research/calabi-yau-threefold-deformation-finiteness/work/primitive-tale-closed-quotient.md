# A virtually abelian TALE bubble is a closed ALE quotient

Date: 2026-10-16. Batch 30 exploration. This is a new author proof awaiting independent review. It extends the [period-form rigidity argument](primitive-tale-period-rigidity.md) by descending the squared period form through finite monodromy. The classification and ALE isometry facts in [the closed ALE quotient note](primitive-closed-ale-quotient.md) are retained as established inputs, without re-audit.

## Classification theorem

Let \((M^6,g,J,\omega)\) be connected, complete, nonflat, and Ricci-flat Kähler. Assume:

* \(M\) has a global parallel holomorphic volume form.
* Its fundamental group is virtually \(\mathbb Z^2\).
* It has quartic lower volume growth and finite total \(L^2\) curvature.
* Its end satisfies the two-torus-over-ALE-four-space TALE structure and estimates used in the period-form rigidity note.
* The map \(H_c^2(M;\mathbb R)\to H^2(M;\mathbb R)\) is zero on \(M\) itself.

Then, holomorphically and isometrically,

\[
\boxed{
M\simeq (Y_{A_{m-1}}\times E)/\mu_m,
\qquad m\in\{2,3,4,6\},
}
\tag{1}
\]

with exactly the residual free product action classified in the earlier note. The Gibbons–Hawking monopoles form a regular planar \(m\)-gon, the chosen transverse Kähler class is exact, and the residual \(\mu_m\) acts freely on the ALE surface. In particular, the elliptic fibers over \(Y_{A_{m-1}}/\mu_m\) cover \(M\).

This is conditional on TALE geometry and virtual \(\mathbb Z^2\); neither is extracted here from an arbitrary primitive degeneration. The compact-support hypothesis is never transferred to a finite cover. The argument preserves the known free finite quotients instead of incorrectly excluding them.

**Full-TALE corollary.** When the end is TALE in the full sense of Chen–Li with tangent-cone dimension four, quartic volume growth and finite total \(L^2\) curvature are automatic. In real dimension six, [Chen–Li, Theorem 1.4(i)](https://arxiv.org/pdf/1908.07248) gives \(|\mathrm{Rm}|=O(r^{-10/3})\), while \(\operatorname{Vol}B(p,R)\asymp R^4\). The dyadic-annulus estimate in [the period-form rigidity note](primitive-tale-period-rigidity.md) proves finite energy. Consequently the classification (1), under the remaining stated hypotheses, requires no additional energy assumption in this full-TALE setting. This is the same distinction used in [the TALE growth-bound note](primitive-tale-growth-bound.md); the theorem above keeps energy explicit for the separate end-assumption formulation.

## A period form on a normal lattice cover

Choose a normal finite-index subgroup \(\Gamma_0\simeq\mathbb Z^2\) of \(\Gamma=\pi_1(M)\), by taking the normal core of a lattice subgroup, and let \(\widehat M\to M\) be the corresponding finite cover. It inherits Ricci-flatness, finite curvature energy, and the global parallel volume form. A ball in \(\widehat M\) projects onto the ball of the same radius in \(M\), by lifting minimizing segments, so it has the required quartic lower volume bound. It has one end: a complete nonnegatively Ricci-curved manifold with more than one end splits as a line times a compact manifold, which would give linear volume growth. The finite covering therefore gives a single TALE end after passing, if necessary, to a finite cover of its base and fiber.

The general character construction is applicable on \(\widehat M\). Its inputs are not specific to the additive suspension: Dirichlet-domain packing, quartic lower volume, rank-two generators, and Bishop comparison give quadratic orbit growth and Euclidean growth of the universal cover. The retained orbit lemma then gives uniform undistortion of the lattice. Equivariant Lipschitz extension and time-averaged heat flow give a Lipschitz harmonic function for every real character. Chiu's retained theorem on the Euclidean-growth Kähler cover makes its differential a bounded closed holomorphic one-form on \(\widehat M\).

Thus \(\widehat M\) carries a nonzero such form \(\alpha\). No assumption that every ordinary cohomology class has an arbitrary bounded representative is being substituted for this construction.

The lifted end is again TALE. If its ALE base group is trivial, the fixed-center lifted-end volume argument in the period-form rigidity note forces flatness, contrary to hypothesis. In the nonflat case its base group is therefore nontrivial, and the exact harmonic blowdown there applies:

\[
\alpha=a\beta+o(1)
\tag{2}
\]

for a constant vertical period form. Its real and imaginary parts are independent, and the norm has a positive constant limit. This includes the finite linear monodromy argument in that note, before linear monodromy is removed.

## The bounded holomorphic form space has dimension one

Let \(\mathcal H\) be the complex vector space of bounded closed holomorphic one-forms on \(\widehat M\). Every member has a vertical constant asymptote by the same end argument. A member with zero asymptote is zero: its nonnegative squared norm is subharmonic and tends to zero at infinity.

The asymptotic period vectors lie in one complex line. Indeed, in a limiting orthonormal frame they are vertical forms of type \((1,0)\) on one complex line. Given the nonzero asymptote of \(\alpha\), the constant asymptote of any other form is therefore a complex multiple of it. Subtract that multiple of \(\alpha\); the remaining zero-asymptote form vanishes. Consequently

\[
\mathcal H=\mathbb C\alpha.
\tag{3}
\]

Every element \(s\) of the finite residual group \(\Gamma/\Gamma_0\) is a holomorphic isometry and hence acts by

\[
s^*\alpha=\chi(s)\alpha,
\qquad |\chi(s)|=1.
\tag{4}
\]

The modulus follows either from finite order or from preservation of the limiting norm. Thus the following tensors descend to \(M\), although \(\alpha\) need not:

\[
q=|\operatorname{Re}\alpha|^2,
\qquad
\Psi=\frac{i}{2}\alpha\wedge\overline\alpha,
\qquad q\longrightarrow c>0.
\tag{5}
\]

The norm convention is independent of phase because \(\alpha\) has type \((1,0)\). The local Bochner formula also descends.

## Exactness and positivity on the original manifold

The limiting vertical two-plane is complex, so every finite linear fiber monodromy preserves its orientation. Transfer from the finite product end cover gives

\[
H^2(\mathcal E;\mathbb R)=\mathbb R
\]

with generator the fiber area class. The descended tensors satisfy \(\Psi_\infty=c\omega_\infty\) on that vertical plane. Their periods on homologous fibers are constant, so

\[
\eta:=\omega-c^{-1}\Psi
\quad\text{has }[\eta]|_{\mathcal E}=0.
\tag{6}
\]

The original compact-support map is zero, so \(H^2(M)\to H^2(\mathcal E)\) is injective and \(\eta\) is exact on \(M\). The finite-product radial homotopy lemma gives a global primitive \(\theta\) satisfying \(|\theta|=O(1+r)\). The required bounded end \(H^1\) representatives are the invariant parts of the flat connection forms on the finite cover; they may be zero when elliptic rotation has no invariant vector.

Bochner and \(q\to c\) give \(q\leq c\). The curvature identity proved in the period-form rigidity note is local and phase-invariant, hence applies on \(M\):

\[
c_2(g)\wedge\eta
\geq(1-q/c)c_2(g)\wedge\omega\geq0.
\tag{7}
\]

The finite-energy cutoff argument for \(\eta=d\theta\) makes its integral zero. At a point of nonzero curvature, this forces \(q=c\); the maximum principle then makes \(q\) constant. Consequently

\[
\nabla\alpha=0\quad\text{on }\widehat M.
\tag{8}
\]

This step does not require \(\alpha\) or the compact-support vanishing to descend to the same finite cover. Only \(q\), \(\Psi\), and \(\eta\) descend, which is exactly what the argument uses.

## The full deck action is a plane crystallographic group

The universal cover splits holomorphically and isometrically as

\[
\widetilde M=Y^4\times\mathbb C.
\tag{9}
\]

As in the rigidity note, \(Y\) is simply connected, hyperkähler, nonflat, ALE, and of finite curvature energy. The rank-two periods of \(\alpha\) identify \(\Gamma_0\) injectively with a translation lattice in the complex factor.

The full group \(\Gamma\) preserves the parallel complex line, acting there by maps \(w\mapsto a w+b\), \(|a|=1\). Its kernel on this factor is finite: it meets \(\Gamma_0\) trivially and \(\Gamma_0\) has finite index. A kernel element acts freely and triholomorphically on \(Y\), since it preserves both the Kähler form and the holomorphic symplectic form induced by the global parallel three-form. A nontrivial finite kernel would give a nonsimply-connected hyperkähler ALE quotient of \(Y\), excluded by the retained ALE classification. Hence this kernel is trivial.

The action on \(\mathbb C\) is therefore faithful. Its image is discrete and cocompact, being a finite union of cosets of a translation lattice. Let \(\Lambda\) be its full translation lattice and let its linear rotation group have order \(m\). An orientation-preserving planar crystallographic group has

\[
m\in\{1,2,3,4,6\}.
\tag{10}
\]

This restriction follows from preservation of \(\Lambda\): the trace \(a+\overline a\) of a generator is an integer. If \(m>1\), choose the fixed point of a generator as origin. Then

\[
\Gamma=\Lambda\rtimes\langle g\rangle,
\qquad g(w)=aw,
\qquad \operatorname{ord}(g)=m.
\tag{11}
\]

The injective plane action, not abstract virtual abelianity, justifies the finite order in (11). It also shows that each \(g\lambda\), \(\lambda\in\Lambda\), has order \(m\) and a fixed point in the complex factor.

The case \(m=1\) is impossible. Then all deck transformations preserve all three transverse hyperkähler period classes. A nonzero such class has an invariant compactly supported representative, obtained by averaging over the compact closure of the ALE monodromy. Its vertical pullback descends to a compactly supported two-form with nonzero ordinary class on \(M\), contradicting the original compact-support vanishing. This is the final argument of the period-form rigidity note and allows infinite compact translational monodromy.

## Rotations make transverse translation monodromy finite

Write \(\rho(\lambda)\) for the transverse action of \(\lambda\in\Lambda\). The global parallel volume form makes every \(\rho(\lambda)\) triholomorphic. The transverse action of \(g\) has order \(m\) and is free: every nonidentity power has a fixed point in \(\mathbb C\), so a fixed point on \(Y\) would violate freeness of the total deck action. The same is true of every \(g\lambda\).

The retained Wright classification makes \(Y\) a Gibbons–Hawking space with \(N\geq2\) monopoles, with \(m\mid N\). First suppose \(N>2\). The isometry facts used in the closed-quotient note say that a finite free isometry preserves the Gibbons–Hawking circle generator \(T\), rather than reversing it. Applying this to \(g\) and to each \(g\lambda\) shows that every \(\rho(\lambda)\) preserves \(T\).

Since \(\rho(\lambda)\) is triholomorphic, its induced moment-map action on \(\mathbb R^3\) has identity differential. Centering the finite monopole set removes translations. Thus \(\rho(\lambda)\) is a constant Gibbons–Hawking circle rotation. The action of \(g\) preserves \(T\), so it commutes with this circle. The relation \(g\lambda g^{-1}=a\lambda\) therefore gives

\[
\rho(a\lambda)=\rho(\lambda),
\qquad
\rho((a-1)\Lambda)=1.
\tag{12}
\]

Because \(a\neq1\), the group \(\Lambda/(a-1)\Lambda\) is finite. Hence the transverse image of the translation lattice is finite. This conclusion addresses infinite unitary screw monodromy; it does not presume its absence.

If \(N=2\), the retained Eguchi–Hanson assertion gives \(m=2\). Both \(g\) and \(g\lambda\) restrict to the antipodal isometry of the distinguished round two-sphere. Their quotient \(\rho(\lambda)\) acts trivially there. The triholomorphic \(SO(3)\)-action on this sphere is faithful, so \(\rho(\lambda)=1\). Thus in this case the translation monodromy is already trivial.

In all cases the subgroup

\[
\Lambda_0=\ker(\rho|_\Lambda)
\tag{13}
\]

has finite index and is normal in \(\Gamma\). Dividing by it gives a genuine product \(Y\times E_0\), followed by a finite free product quotient:

\[
M=(Y\times E_0)/G,
\qquad E_0=\mathbb C/\Lambda_0.
\tag{14}
\]

## Applying the retained closed-quotient classification

The original compact-support obstruction implies

\[
H^2(Y;\mathbb R)^G=0.
\tag{15}
\]

Indeed, a nonzero invariant class has a compactly supported representative because \(Y\) is ALE. Averaging over \(G\) makes the representative invariant. Its vertical pullback descends through (14), with compact support because \(E_0\) is compact, and its ordinary class is nonzero on pulling back to \(Y\). This contradicts \(j=0\) on \(M\).

All hypotheses of the retained closed ALE quotient theorem now hold: a finite free holomorphic isometric product action, a preserved global product volume form, and (15). That theorem removes the remaining transverse action of the finite translation subgroup and gives precisely (1). Its regular polygon statement, zero transverse Kähler class, and moving elliptic fibers therefore apply.

The argument has not claimed that an arbitrary unitary suspension is holomorphically a product. Compact triholomorphic monodromy can be infinite before (12), and may leave only special compact elliptic curves. Here the nontrivial elliptic rotation, freeness, and compact-support obstruction jointly reduce it to the previously classified finite product case.

## Integral polarization and the remaining global step

If the resulting Kähler class is integral, let \(h\) be its degree on the covering elliptic fibers. The retained calculation gives

\[
h\in\mathbb Z_{>0},\qquad
\int_Mc_2(g)\wedge\omega
=\left(1-\frac1{m^2}\right)h.
\tag{16}
\]

Thus the cost is at least \(3/4\), and a verified Chern budget at most twelve gives \(h\leq16\). If integrality is available only in an approximating compact sequence, the scale-and-period argument already proved in the closed-quotient note supplies the corresponding integer bound; the limiting form need not itself be integral.

The new theorem widens the class of complete metrics for which that cost formula and a covering elliptic family are justified. It does not turn smooth exhaustion embeddings into holomorphic embeddings of those fibers. TALE extraction, virtual lattice fundamental group for an arbitrary relevant bubble, and the passage from limit curves to covering curves in the compact approximants remain separate requirements. No universal primitive-degree bound is concluded.

The [subsequent topology theorem](primitive-tale-fundamental-group.md) narrows the fundamental-group requirement: every quartic TALE Kähler threefold has finite or virtually \(\mathbb Z^2\) fundamental group. With the original primitive support condition, the finite alternative requires \(2\)- or \(3\)-primary torsion in \(H_3(M;\mathbb Z)\); absence of that torsion therefore suffices for this classification. The [jet-transfer theorem](primitive-elliptic-jet-transfer.md) also applies to the actual limiting polarization and forces degeneration of order-sixteen interpolation norms. It does not force algebraic jet failure or curve persistence in the approximants.

## Thirty-third-batch continuation

The [new global elliptic-quotient theorem](primitive-tale-global-elliptic-quotient.md) now derives virtually \(\mathbb Z^2\) fundamental group from full quartic TALE asymptotics, the global parallel volume form and the compact-support vanishing on the original manifold. The four-model classification therefore applies under those assumptions without a separate fundamental-group premise. Its new input is an actual holomorphic end fibration from [analytic compactification](primitive-tale-end-compactification.md) and [torus shadowing](primitive-tale-analytic-torus-shadowing.md). Neither an arbitrary compact sequence producing such a limit nor persistence of its elliptic curves in compact approximants follows.
