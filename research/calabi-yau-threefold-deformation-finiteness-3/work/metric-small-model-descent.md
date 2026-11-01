# Local class descent through a small analytic model

Date: 2026-11-01. Status: a new conditional Kähler theorem with a complete proposed proof, awaiting independent review. The actual analytic realization and the bounded-diameter selection required by the main finiteness problem remain unproved.

## Main theorem

**Theorem 1.** Consider a volume-normalized, bounded-diameter sequence of smooth projective strict Calabi–Yau threefolds and its noncollapsed Ricci-flat Gromov–Hausdorff limit. Suppose that the limit has the actual normal compact complex analytic realization specified in [metric-canonical-realization.md](metric-canonical-realization.md): the identification is a homeomorphism for the actual limiting distance and agrees with the limiting complex structure on the regular convergence region.

Then the limiting Kähler form has locally Lipschitz strictly plurisubharmonic potentials near every point of the analytic realization. In particular, the realization is a Kähler complex space.

The theorem resolves the local degree-two obstruction left in [metric-local-potential-class.md](metric-local-potential-class.md), under the same actual-realization hypothesis. It does not produce that realization. The projectivity and bounded nef-and-big bundle consequences in [metric-canonical-realization.md](metric-canonical-realization.md) and [metric-holomorphic-selector.md](metric-holomorphic-selector.md) therefore retain the actual-realization and original sequence hypotheses.

The mechanism uses a small analytic modification attached to a hypothetical nonzero local class. A bounded relative potential and a Chern–Lu estimate make its relative projective embedding Lipschitz for the original metric. The actual metric completion then forces that embedding to be constant on its exceptional fiber, which is impossible for a nontrivial small modification.

## Retained local setting

Write \(Y\) for the analytic realization, \(S=Y^{\rm sing}\), \(U=Y^{\rm reg}\), and \(\omega\) for the limiting form. The linked notes establish the following inputs without presuming Kählerness of \(Y\):

* \(U\) is exactly the metric regular locus; \(\dim_{\rm H}S\le2\).
* \(Y\) is Gorenstein canonical, hence rational and Cohen–Macaulay, and its canonical form \(\Omega\) satisfies \(\omega^3=C\,i^9\Omega\wedge\overline\Omega\) on \(U\).
* The six-dimensional Ricci-limit measure has the local volume upper bound \(\mu(B_r)\le Cr^6\), scalar Sobolev and local Moser estimates, and local Sobolev-to-Lipschitz regularity. Bounded Poisson solutions can be chosen with prescribed constant right side on a smaller neighborhood.
* Every quotient point has a locally Lipschitz metric potential. A finite set \(F\subset Y\) contains all nonquotient points.
* At \(p\in F\), choose a small normal Stein neighborhood \(V\), containing no other point of \(F\), and put \(V^*=V\setminus\{p\}\). One has

\[
H^1(V^*,\mathcal O)=0,
\qquad
H^2(V^*,\mathbf R)\xrightarrow{\sim}H^2(V^{\rm reg},\mathbf R).
\tag{1}
\]

The first assertion uses depth three; the second uses the quotient structure on \(V^*\) and codimension-four local cohomology. Their proofs, including the distinction between \(V^*\) and \(V^{\rm reg}\), are in [metric-local-potential-class.md](metric-local-potential-class.md#reduction-to-finitely-many-degree-two-classes).

The local metric potential cocycle on \(V^*\) defines a class \(\kappa\in H^2(V^*,\mathbf R)\). By (1), its regular-locus restriction is \([\omega]\). It suffices to prove that the germ of this class at \(p\) is zero. All neighborhoods below may be shrunk, and all cohomological equalities concern their resulting germs.

## A scalar removal lemma

The following argument applies twice: first to a relative potential and then to the logarithm of a projective-map energy.

**Lemma 2.** Let \(B\) be a relatively compact metric neighborhood in the above limit. Suppose \(h\ge0\) is smooth and subharmonic on \(B\cap U\), and \(h\in L^8_{
m loc}(B,\mu)\). Then \(h\) extends as a weakly subharmonic \(W^{1,2}_{\rm loc}\) function across \(S\), and is locally bounded above.

**Proof.** Put \(q=8/3\). Since \(6-q=10/3>2\ge\dim_{\rm H}S\), the volume upper bound gives cutoffs \(0\le\chi_j\le1\), vanishing near \(S\) and tending to one off \(S\), with

\[
\|d\chi_j\|_{L^{8/3}}\longrightarrow0.
\tag{2}
\]

For completeness, cover a compact portion of \(S\) by finitely many balls of radii at most \(\varepsilon_j\), with \(\sum r^{6-q}\to0\). Take Lipschitz ball cutoffs of gradient at most \(C/r\), and the maximum of those cutoffs. Its complement gives \(\chi_j\); locality of weak gradients bounds its \(q\)-energy by the sum of the ball energies. Only first derivatives are needed.

For a nonnegative compactly supported Lipschitz cutoff \(\eta\), test \(\Delta h\ge0\) on \(U\) against \(\eta^2\chi_j^2h\). With the convention \(\Delta=\operatorname{div}\nabla\), integration by parts and Young's inequality give

\[
\int\eta^2\chi_j^2|dh|^2
\le4\int h^2|d(\eta\chi_j)|^2.
\tag{3}
\]

The possible singular error tends to zero because

\[
\int h^2|d\chi_j|^2
\le\|h\|_{L^8}^2\|d\chi_j\|_{L^{8/3}}^2\longrightarrow0.
\tag{4}
\]

Thus \(dh\) has finite local \(L^2\) norm. Applying the same bounds to \(\eta\chi_jh\) gives a bounded \(W^{1,2}\) sequence converging in \(L^2\) to \(\eta h\), which proves the Sobolev extension. Since \(q>2\), (2) also makes \(\|d\chi_j\|_2\to0\) locally. Testing the subharmonic inequality against \(\chi_j\zeta\), for \(\zeta\ge0\), and passing to the limit extends that inequality across \(S\); the error is bounded by \(\|dh\|_2\|d\chi_j\|_2\). Local Moser iteration for nonnegative weak subharmonic functions now bounds \(h\) on smaller neighborhoods. ∎

Multiplying the Laplacian by a positive convention-dependent constant does not affect the argument. The lemma allows the entire singular curve in \(V\), not just the distinguished point \(p\).

## A small model for the actual real class

**Proposition 3.** Let \((V,p)\) be the canonical analytic threefold germ above, with quotient singularities on \(V^*\). For every real class germ

\[
\kappa\in\varinjlim_{p\in V}H^2(V^{\rm reg},\mathbf R),
\]

there exist, after shrinking, a normal Gorenstein canonical space \(M\), a projective small bimeromorphic morphism

\[
\pi:M\longrightarrow V
\tag{5}
\]

which is an isomorphism over \(V^*\), and finitely many holomorphic maps

\[
F_j:M\longrightarrow\mathbf P^{N_j},
\qquad c_j>0,
\]

such that each \((\pi,F_j)\) is a relative closed embedding and

\[
\theta=\sum_j c_jF_j^*\omega_{{\rm FS},j}
\quad\hbox{satisfies}\quad
[\theta|_{V^{\rm reg}}]=\kappa.
\tag{6}
\]

Here the Fubini–Study forms are normalized to represent first Chern classes. If \(\kappa\ne0\), the exceptional fiber \(E=\pi^{-1}(p)\) contains a curve.

**Proof.** There are three production steps.

First, Flenner's original [Satz 6.1, printed p. 144](https://gdz.sub.uni-goettingen.de/download/pdf/PPN243919689_0328/LOG_0014.pdf#page=18) gives

\[
\operatorname{Cl}(\mathcal O_{V,p})
\simeq
\varinjlim_{p\in V}H^2(V^{\rm reg},\mathbf Z).
\tag{7}
\]

Its hypothesis is that \(V\) is a 2-rational complex space. Rational canonical singularities satisfy it. The statement has no isolated-singularity, algebraicity, or quasihomogeneity requirement; the proof treats a nonisolated singular set. Small analytic neighborhoods and their stratified regular complements have finite topological type, so tensoring (7) with \(\mathbf R\) represents \(\kappa\) by a finite real linear combination \(D\) of analytic Weil divisors. The Chern-class interpretation of (7) is also recalled in [Park–Popa, Proposition 12.1 and its proof](https://people.math.harvard.edu/~mpopa/papers/HL.pdf#page=28); their Lemma 15.14 explicitly records the corresponding integral-to-coherent cohomology vanishing for normal complex analytic spaces with rational singularities.

Second, apply the analytic small \(\mathbf Q\)-factorialization theorem [Fujino, Theorem 1.24](https://arxiv.org/pdf/2201.11315v1#page=11), with the base morphism \(\mathrm{id}_V\) and the Stein compact set \(\{p\}\). The conditions denoted (P) there are automatic for this germ. It gives a small projective \(f:Z\to V\); after shrinking, the finitely many components of the strict transform \(D_Z\) are \(\mathbf Q\)-Cartier. Smallness and Cartier \(K_V\) give \(K_Z=f^*K_V\), so \(Z\) is Gorenstein canonical.

Every Cartier divisor on \(Z\) has an effective linearly equivalent representative after shrinking the Stein base: the direct image of its invertible sheaf is a nonzero coherent rank-one sheaf, and Cartan A supplies a generically nonzero global section. Apply this separately to the signed Cartier components of \(D_Z\), and choose \(\varepsilon>0\) sufficiently small. This gives an effective real divisor

\[
\Delta\sim_{\mathbf R}\varepsilon D_Z,
\qquad (Z,\Delta)\ \hbox{klt}.
\tag{8}
\]

Every globally real Cartier divisor is big relative to the bimeromorphic map \(f\): subtract an \(f\)-ample Cartier divisor and apply the same effective-representative argument. This verifies the explicit relative-bigness definition in [Fujino, Definition 2.46](https://arxiv.org/pdf/2201.11315v1#page=26), rather than appealing only to the dimension of a general fiber. Since \(K_Z\sim_V0\), the adjoint divisor \(K_Z+\Delta\) meets the big klt hypothesis of [Fujino, Theorem 1.8(2)](https://arxiv.org/pdf/2201.11315v1#page=4).

Take its log terminal model and then its ample model. The semiampleness and real-linear pullback relation are [Fujino, Lemma 11.16(2)–(4)](https://arxiv.org/pdf/2201.11315v1#page=53), with the ample-model construction in Lemma 11.3. Every step remains small over \(V\). A divisor contracted by a step would be exceptional over \(V\), but \(Z\to V\) has no such divisor; flips create no divisor. The subsequent ample-model contraction cannot contract a divisor for the same reason. Its target is the normal space \(M\) in (5), and the transform of \(D\) is real-linearly equivalent to a \(\pi\)-ample real divisor. The morphism is bimeromorphic because all these models dominate the birational base \(V\).

Again, smallness gives \(K_M=\pi^*K_V\). Comparing discrepancies on a common resolution proves that \(M\) is canonical; Cartier \(K_V\) makes it Gorenstein. A projective small birational morphism over a locally \(\mathbf Q\)-factorial normal space is an isomorphism: push forward a relatively ample divisor, take a local Cartier multiple downstairs, and pull it back. With no exceptional divisor, this equals the original divisor and has zero degree on every contracted curve, contradicting relative ampleness if such a curve exists. Quotient germs are locally analytically \(\mathbf Q\)-factorial, so \(\pi\) is an isomorphism over \(V^*\).

Third, [Fujino, Definition 2.45](https://arxiv.org/pdf/2201.11315v1#page=25) defines a relatively ample real divisor as a finite positive real combination of relatively ample Cartier divisors. After positive multiples and another shrinking, each Cartier factor gives a relative embedding into \(V\times\mathbf P^{N_j}\), by his Definition 2.28 and Lemma 2.36. Divide each coefficient by the chosen multiple. Their projective curvature forms give (6). The equality is in the actual real Chern class: the ample-model relation is real linear equivalence, and its restriction to the common open set preserves the original divisor class. No replacement of cohomological equality by numerical equivalence occurs.

If \(\pi\) were an isomorphism, its real Cartier ample divisor would have zero class as a germ on \(V\), since a finite collection of Cartier divisors is locally principal at \(p\). Thus nonzero \(\kappa\) implies that \(\pi\) is nontrivial. Properness and normality rule out a nontrivial finite birational morphism, so \(E\) contains a curve. ∎

The construction permits irrational coefficients and classes that would lie on a chamber wall. The ample model can contract the wall directions before producing (6). No general chamber-covering assertion, compactification, or algebraization of a nonisolated analytic germ is required.

## The relative potential is bounded

Take the model in Proposition 3 for the actual class \(\kappa=[\omega]\). Let

\[
P=\prod_j\mathbf P^{N_j},
\qquad \eta_P=\sum_j c_j\omega_{{\rm FS},j},
\qquad F=(F_j),
\]

so that \(\theta=F^*\eta_P\). This is a smooth semipositive form on the complex space \(M\), in the local embedding-potential sense. The model itself need not be smooth or have only quotient singularities.

The metric and \(\theta\) have local potential cocycles on \(V^*\). Their real classes agree on \(V^{\rm reg}\), hence on \(V^*\) by (1). The exact sequence

\[
0\longrightarrow\mathbf R\longrightarrow\mathcal O
\longrightarrow\mathrm{PH}_{\mathbf R}\longrightarrow0
\]

and \(H^1(V^*,\mathcal O)=0\) make the connecting map from \(H^1(V^*,\mathrm{PH}_{\mathbf R})\) to \(H^2(V^*,\mathbf R)\) injective. Subtracting the two cocycles therefore gives a single real function \(u\) on \(V^*\), continuous there and smooth on \(V^{\rm reg}\), with

\[
\omega=\theta+dd^c u
\quad\hbox{on }V^{\rm reg}.
\tag{9}
\]

Via \(\pi\), regard \(u\) as a function on \(M\setminus E\). Adding a local smooth potential of \(\theta\) makes it psh. Since \(M\) is normal and \(E\) has complex codimension at least two, the psh Hartogs extension theorem extends these functions across \(E\). They agree as quasi-psh extensions of \(u\). In particular, \(u\) is bounded above on the inverse image of a smaller compact neighborhood of \(p\).

Choose a resolution \(r:\widetilde M\to M\). The local psh extensions pull back to psh functions on \(\widetilde M\). Skoda integrability gives a positive local exponential integrability exponent on each member of a finite cover of the relevant compact inverse image. Canonicality and crepancy imply that \(r^*\pi^*\Omega\) is holomorphic, hence bounded relative to a smooth volume form on that compact set. Therefore

\[
u\in L^p(V',\omega^3)
\qquad\hbox{for every finite }p,
\tag{10}
\]

after shrinking to \(V'\Subset V\). These are the same normal-extension and Skoda inputs used in [metric-potential-removal.md](metric-potential-removal.md), now applied to the quasi-psh relative potential upstairs. No positivity or smoothness of the model along its exceptional fiber has been assumed.

Normalize the Laplacian, as a positive multiple of \(\operatorname{div}\nabla\), so that tracing (9) gives

\[
\Delta_\omega u=3-t,
\qquad t=\operatorname{tr}_\omega\theta\ge0.
\tag{11}
\]

Thus subharmonic functions satisfy \(\Delta u\ge0\). Choose a bounded Poisson solution \(w\) with \(\Delta w=3\) near \(p\). Then

\[
h=A-u+w\ge0,
\qquad \Delta h=t\ge0,
\tag{12}
\]

for a sufficiently large constant \(A\). The upper bound for \(u\) makes the first inequality valid, and (10) gives \(h\in L^8\). Lemma 2 bounds \(h\), hence bounds \(u\) below. Thus

\[
|u|\le C
\tag{13}
\]

on a smaller actual metric neighborhood. Its quasi-psh extension to the corresponding model neighborhood has the same bounds, because the regular preimage is dense and the extension is the upper regularization.

## A projective-map estimate without a maximum at the singular set

**Proposition 4.** In the preceding setting,

\[
F^*\eta_P=\theta\le C\omega
\tag{14}
\]

on a smaller regular metric neighborhood.

**Proof.** Apply the Chern–Lu inequality to the holomorphic map \(F:V^{\rm reg}\to P\). Its source is Ricci-flat and the compact target has bounded holomorphic bisectional curvature. With \(t\) from (11), the inequality yields

\[
\Delta_\omega\log(1+t)\ge-C_0t.
\tag{15}
\]

The ordinary \(\log t\) version is [Rubinstein, *Smooth and singular Kähler–Einstein metrics*, Proposition 7.2, equation (7.7)](https://www.math.umd.edu/~yanir/Rubinstein%2C%20Smooth%20and%20singular%20Kahler--Einstein%20metrics%202014.pdf). Where \(t>0\), composition with \(\log(1+e^s)\) converts it into (15), with an additional nonnegative gradient term. At zeros, \(\log(1+t)\) is smooth and has a local minimum; the same inequality follows by continuity or the underlying Bochner formula.

The necessary integrability comes from (13), not from a pointwise trace estimate. On a resolution of \(M\), the current \(\theta+dd^cu\) has locally bounded psh potentials. The Chern–Levine–Nirenberg inequality, [Demailly, *Complex analytic and differential geometry*, III.(3.3), printed p. 146](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf#page=146), makes its mixed mass against the smooth form \(r^*\theta\) finite on compact subsets. On the common regular locus this gives

\[
\int t\,\omega^3
=3\int\theta\wedge\omega^2<\infty.
\tag{16}
\]

Since \((\log(1+t))^p\le C_p t\) for every finite \(p\ge1\), (16) gives every finite \(L^p\) bound for the logarithm. For \(B>C_0\), put

\[
H=\log(1+t)-Bu.
\]

Equations (11) and (15) imply

\[
\Delta_\omega H\ge(B-C_0)t-3B\ge-3B.
\tag{17}
\]

Moreover, \(H\) is bounded below by (13) and belongs to \(L^8\). Add a bounded Poisson correction with Laplacian \(3B\) and a constant to make a nonnegative subharmonic \(L^8\) function. Lemma 2 bounds it above. Hence \(H\), and then \(t\), are bounded above. This proves (14). ∎

The proof does not assume that the trace has controlled growth near \(E\), or that an interior maximum of the test function is attained. It uses Caccioppoli removal and Moser iteration instead. It also avoids a Dirichlet Monge–Ampère regularity assertion for a bounded weak solution.

## Actual completion forces the fiber to be trivial

The estimate (14) bounds the differential of \(F\) on \(U\). To pass to the actual metric space, smoothly embed the compact target \(P\) into a Euclidean space. Each resulting real coordinate function of \(F\) is bounded and has bounded gradient on the regular region. Zero two-capacity of \(S\) extends it locally as a \(W^{1,2}\) function with the same weak gradient bound. Local Sobolev-to-Lipschitz regularity gives a locally Lipschitz representative. The precise local RCD result used here is [Gigli–Violo, Proposition 2.10](https://link.springer.com/article/10.1007/s12220-022-01131-7), already used in [metric-analytic-regularity.md](metric-analytic-regularity.md). The representatives agree with the original smooth map on \(U\), and their values remain in the closed target \(P\).

Thus \(F|_U\) extends continuously, indeed locally Lipschitz, across the actual metric point \(p\). Let \(e\in E\), and choose a sequence \(e_k\) in the common regular preimage converging analytically to \(e\). Continuity of the modification gives \(\pi(e_k)\to p\) analytically. The actual-realization homeomorphism makes this convergence metric convergence to the same point \(p\), independently of \(e\). Therefore

\[
F(e)=\lim_k F(e_k)=F_{\rm ext}(p)
\quad\hbox{for every }e\in E.
\tag{18}
\]

The holomorphic map \(F\) is consequently constant on \(E\). But each \((\pi,F_j)\) is a relative embedding, so \(F\) separates points of \(E\). Hence \(E\) consists of a single point. Proper finite birationality and normality then make \(\pi\) an isomorphism after shrinking. Proposition 3 implies \(\kappa=0\).

This argument uses the actual metric completion, not merely the analytic contraction. It is exactly the feature absent from the positive-period resolved-conifold example in [metric-local-potential-class.md](metric-local-potential-class.md#the-resolved-conifold-test).

## Completion of the theorem and scope

The preceding argument applies at every point of the finite set \(F\). Thus all local metric class germs vanish. The finite-point equivalence in [metric-local-potential-class.md](metric-local-potential-class.md#reduction-to-finitely-many-degree-two-classes) produces a single local potential on each full regular neighborhood, and [metric-potential-removal.md](metric-potential-removal.md) makes it metric-Lipschitz. The quotient charts already have such potentials.

The coordinate inequality \(\eta\le C\omega\) makes these potentials strictly psh. Their continuous differences extend pluriharmonically across normal singularities, and the finite-cover Richberg–Varouchas smoothing argument in [metric-analytic-regularity.md](metric-analytic-regularity.md#bounded-local-potentials-supply-the-global-kähler-structure) gives a smooth Kähler cocycle on \(Y\). This proves Theorem 1.

The proof uses ordinary external results for the analytic divisor class group, analytic minimal models, Chern–Lu, Skoda integrability, and Chern–Levine–Nirenberg. Its new steps are the two applications of subharmonic removal, their compatibility with a singular small model and the actual metric completion, and the resulting automatic Kähler conclusion. The whole deduction has not received independent review.

No polarization of the original sequence, uniform local divisor index, smooth small resolution, isolated analytic singularity, or smooth tangent-cone link has been added. General production of the actual analytic realization and a uniform normalized-diameter representative in every deformation class remain separate unresolved tasks in the finiteness problem.
