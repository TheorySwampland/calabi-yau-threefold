# Bounded degree for a reducible small flop

Date: 2026-10-28.

Status: a bounded-degree theorem for arbitrary reducible small fibers, obtained from restricted roots and componentwise relative Gromov–Witten theory. The proof bypasses the general GV/Simpson and fiberwise Behrend questions. The frozen [simple-fiber result](free-cover-small-flop.md) remains unchanged. Independent mathematical review remains pending.

## Setup

Fix a bounded collection \(\mathcal B\) of smooth projective strict Calabi–Yau threefolds, presented by finitely many smooth projective families with relatively ample line bundles \(H\). Consider an actual projective small contraction

\[
f:Y\longrightarrow Z,\qquad Y\in\mathcal B,
\]

with smooth flop \(Y^+\). Assume that every reduced exceptional component \(C_i\) has \(H\)-degree at most \(d\). Reducible fibers are allowed. No bounded family containing all the \(Y^+\) is assumed.

**Theorem.** Under these assumptions, only finitely many simultaneous integral tensors

\[
(\Lambda_Y,F_Y,c_Y,F_{Y^+},c_{Y^+})
\tag{1}
\]

occur, where the two sides use their natural strict-transform marking. Reducibility imposes no further hypothesis. For a free quotient \(X=Y/G\), if a selected small contraction has all lifted reduced exceptional components of bounded original \(H\)-degree, then its simultaneous quotient tensors also take finitely many types. In quotient rank two, the primitive supporting cube and \(\eta(X)\) are uniformly bounded.

The last assertions use the joint arithmetic-stabilizer and norm-sandwich argument in [the free-cover note](free-cover-small-flop.md#finite-adjacent-tensor-type), followed by [the adjacent-discriminant theorem](rank-two-flop-arithmetic.md#result). The new step here is a bound on all local multiplicities, including those from reducible fibers.

Throughout this note, \(n_\beta\) denotes the nonnegative integer counting ordinary \((-1,-1)\)-curves of local class \(\beta\) in the generic local perturbation of the flopping germ. This is Nabijou–Wemyss's definition in §3.1. The proof uses their local GW multiple-cover formula, rather than assuming an equality with a separately defined sheaf-theoretic GV invariant.

## The finite root range

**Proposition 1.** There is a constant \(R=R_{\mathcal B}(d)\) bounding the total number of reduced exceptional components. Every local class with nonzero genus-zero GV multiplicity has

\[
\beta=\sum_{i=1}^{r}b_i[C_i],
\qquad 0\le b_i\le6,\qquad
H\cdot\beta\le 6dR.
\tag{2}
\]

Thus the number of candidate coefficient vectors is at most \(7^R-1\), and finitely many simultaneous integral tensor-and-curve-covector types occur.

**Proof.** Choose an ample line bundle \(A\) on \(Z\) and put \(L=f^*A\). A flat deformation of a reduced exceptional component \(C_i\) has the same numerical curve class, so its degree against \(L\) remains zero. Since \(L\) is nef and big and defines the small contraction, a nearby smooth irreducible deformation must lie in the finite exceptional curve set. It is therefore the same component. The point \([C_i]\) is isolated in the Hilbert scheme of the fixed source.

The finite union of relative Hilbert schemes with polynomials \(et+1\), \(1\le e\le d\), is of finite type. Its quasi-finite locus is quasi-compact. [Stacks, Lemma 29.58.9](https://stacks.math.columbia.edu/tag/03J3) bounds the degrees of all its fibers, including their scheme lengths. This bounds the number \(r\) of distinct reduced components by a constant \(R\).

For each local smooth flopping germ, [Nabijou–Wemyss, arXiv:2109.13289v2, §2.2, Corollary 3.1 and Remark 3.2](https://arxiv.org/pdf/2109.13289v2) identify the possible nonzero classes with restricted positive ADE roots. Restriction is the quotient of the root lattice by the simple roots absent from the partial resolution; it keeps the coefficients of the surviving simple roots, rather than summing them. Each positive-root coefficient is bounded by the corresponding highest-root coefficient, hence by six. This proves (2), even when the underlying ADE diagram has arbitrarily many deleted nodes.

Finally take the finite-type relative Hilbert spaces of tuples of at most \(R\) smooth rational curves of degrees at most \(d\). Stratify their bases smoothly. Parallel transport preserves the ambient lattice, cubic, Chern functional, and the curve covectors \(\alpha_i(D)=D\cdot C_i\). The finitely many coefficient vectors in (2) therefore give finitely many simultaneous possible \(\beta\)-covectors. \(\square\)

Proposition 1 does not bound the local multiplicities \(n_\beta\). The distinction is substantive: different contractions can have the same restricted-root set and different multiplicities.

## Separating proper fiber components

The following general mechanism is useful for virtual counts without identifying the intrinsic Behrend function of a fiber with a restriction from the total space.

**Lemma 2.** Let \(p:\mathcal M\to B\) be a proper finite-type Deligne–Mumford stack over a finite-type complex scheme. Suppose that after base change to every smooth stratum of \(B\), its fibers carry virtual classes of dimension zero coming from a compatible relative perfect obstruction theory. Then the virtual degrees of all open-and-closed unions of geometric fiber components belong to a finite set.

The compatibility required here includes the refined-pullback identity for an inclusion of a point in a smooth stratum. It holds for the standard relative stable-map obstruction theory; a merely fiberwise assignment of unrelated perfect obstruction theories would not suffice.

**Proof.** Use Stein factorization of the proper stack, or equivalently of its proper coarse space, to obtain a finite scheme \(S\to B\) whose geometric points over \(b\) index the geometric connected components of \(\mathcal M_b\). For schemes the precise connected-fiber statement is [Stacks, Theorem 37.53.4](https://stacks.math.columbia.edu/tag/03H0); its noetherian Deligne–Mumford version is [Alper, *Stacks and Moduli*, Theorem 4.5.12](https://sites.math.washington.edu/~jarod/moduli-versions/moduli-2-21-24.pdf).

By noetherian induction in characteristic zero, stratify \(B_{\mathrm{red}}\) into finitely many smooth strata \(T\) on which \((S\times_B T)_{\mathrm{red}}\) is finite étale. To see this, over an integral stratum the finite reduced algebra at the generic point is a product of finite separable fields. Remove the vertical support and branch locus to obtain a dense open with the stated property, and repeat on the closed complement. A further finite étale cover splits this reduction into finitely many copies of the base. Idempotents lift uniquely through a nilpotent ideal, so the corresponding decomposition lifts to the actual finite scheme and hence to proper open-and-closed substacks

\[
\mathcal M_1,\ldots,\mathcal M_s
\]

whose geometric fibers are connected components. All covers and strata form a finite list.

On a connected smooth stratum \(T\), restrict the relative obstruction theory to \(\mathcal M_j\). Its relative virtual class has total dimension \(\dim T\). Proper pushforward has the form

\[
(p_j)_*[\mathcal M_j/T]^{\mathrm{vir}}
 =a_j[T],\qquad a_j\in\mathbf Q.
\tag{3}
\]

For each \(t\in T\), refined pullback along the regular immersion \(t\hookrightarrow T\), and its compatibility with proper pushforward, give

\[
\deg[\mathcal M_{j,t}]^{\mathrm{vir}}=a_j.
\tag{4}
\]

The relative pullback property is [Behrend–Fantechi, *The intrinsic normal cone*, Proposition 7.2](https://arxiv.org/pdf/alg-geom/9601010). There are finitely many numbers \(a_j\) over all selected strata and covers. Every fiber-component union has degree equal to a subset sum of the appropriate finite list. This proves the assertion. \(\square\)

This proof uses the actual relative obstruction theory on each smooth stratum. It does not claim that the Behrend function of a singular fiber is the restriction of the total-space Behrend function.

## The stable-map input

Put \(D=6dR_{\mathcal B}(d)\). For each \(1\le e\le D\), consider the relative genus-zero unmarked stable-map stack

\[
\overline{\mathcal M}_{0,0}(\mathscr Y/B,e),
\tag{5}
\]

where \(e\) denotes degree against the chosen relative ample line bundle.

Here are the exact geometric and obstruction-theoretic inputs for applying Lemma 2.

* After a finite affine cover of the presentation bases, a uniform power \(H^m\) embeds each target family in \(\mathbf P^N_B\), with finitely many \(m,N\). The stack (5) is the closed substack of \(\overline{\mathcal M}_{0,0}(\mathbf P^N,me)\times B\) where the universal map factors through \(\mathscr Y\). Thus it is proper, of finite type and Deligne–Mumford. The fixed-target construction is [Behrend–Manin, arXiv:alg-geom/9506023v2, Theorem 3.14 and Corollary 4.8](https://arxiv.org/pdf/alg-geom/9506023v2); the closed-embedding construction is also [Fulton–Pandharipande, Theorem 1 and §5, Lemma 8](https://people.math.ethz.ch/~rahul/sm.pdf). The same factorization condition on the universal curve is closed for the relative embedded family.
* On a smooth stratum \(T\), write \(q:\mathcal C\to\mathcal M\) and \(u:\mathcal C\to\mathscr Y_T\) for the universal curve and map. Relative to the smooth stack \(\mathfrak M_0\times T\) of prestable genus-zero curves, the obstruction theory is

    \[
    E^\bullet=(Rq_*u^*T_{\mathscr Y_T/T})^\vee.
    \tag{5a}
    \]

    The obstruction morphism is obtained from the universal differential, exactly as in [Behrend, arXiv:alg-geom/9601011v1, the construction after Proposition 4](https://arxiv.org/pdf/alg-geom/9601011v1). The construction is relative: the target cotangent bundle is \(\Omega_{\mathscr Y_T/T}\), and lifting maps while fixing the prestable domain is governed by its pullback. Since \(q\) is a proper flat family of nodal curves and the pulled-back tangent bundle is locally free, (5a) is perfect of the required amplitude and commutes with base change. Behrend's Proposition 5 supplies global resolutions using the stable-map relatively ample bundle; that argument works with the chosen relative target polarization as well.
* Combining (5a) with the smooth prestable-curve stack gives the usual obstruction theory relative to \(T\). The rank calculation is \(3+(-3)=0\): \(c_1(Y_t)=0\), \(\chi(\mathcal O_C)=1\), and \(\mathfrak M_0\) has dimension \(-3\). The total virtual class therefore has dimension \(\dim T\). This construction is compatible with base change of the target family; restriction at \(t\in T\) gives its ordinary stable-map virtual class. [Behrend–Fantechi, Proposition 7.2](https://arxiv.org/pdf/alg-geom/9601010) applies to the regular immersion \(\mathfrak M_0\times\{t\}\hookrightarrow\mathfrak M_0\times T\).

These facts verify Lemma 2's hypotheses, including for every open-and-closed substack obtained by component separation. In particular, there is a finite set of rational numbers containing the virtual degrees of **every union of connected components** of every fiber of (5), for all the finitely many values \(e\le D\). Let \(V_{\mathcal B}(D)\) be the maximum of their absolute values.

The component-union assertion is stronger than a bound on the total Gromov–Witten invariant at each degree. Different components may have contributions of different signs; taking all subset sums before taking the maximum avoids any cancellation issue.

## Local multiplicity bound

**Proposition 3.** Every local genus-zero GV multiplicity of a contraction in the setup satisfies

\[
0\le n_\beta\le V_{\mathcal B}(6dR_{\mathcal B}(d)).
\tag{6}
\]

For a fixed contraction, the condition that a stable map have \(L\)-degree zero is open and closed, because degree is locally constant. It forces the image into the exceptional locus. The domain is connected, so its image lies over one contracted point. At fixed \(H\)-degree, the possible cycles supported on the finite exceptional curve set form a finite set. The cycle map therefore makes each fixed local cycle \(\beta\) an open-and-closed union of connected components of (5)'s fiber. This argument retains the induced open-and-closed stack structure, including its infinitesimal deformations.

The obstruction theory restricted to this union agrees with the local stable-map theory: it depends on the target tangent bundle in a neighborhood of the image. One may remove all other contracted points from \(Z\) and then take the local germ without changing this proper moduli substack or its deformation-obstruction theory. It is not necessary that different local classes remain distinct in the global homology of \(Y\); their supported cycles still select distinct component unions.

Consequently Lemma 2 bounds the local virtual count \(N_\beta\). The actual local multiple-cover identity is

\[
N_\beta=\sum_{k\mid\beta}\frac{n_{\beta/k}}{k^3},
\qquad n_{\gamma}\ge0,
\tag{7}
\]

by [Nabijou–Wemyss, §3.2, equation (3.B)](https://arxiv.org/pdf/2109.13289v2). The term with \(k=1\) gives \(0\le n_\beta\le N_\beta\le V_{\mathcal B}(D)\). This proves (6). No general GV/Simpson identification or fiberwise Behrend constructibility theorem is used. \(\square\)

## Tensor and quotient consequence

For each local class put \(\alpha_\beta(D')=D'\cdot\beta\). The local flop formulas give

\[
F_{Y^+}=F_Y-\sum_\beta n_\beta\alpha_\beta^3,
\qquad
c_{Y^+}=c_Y+2\sum_\beta n_\beta\alpha_\beta.
\tag{8}
\]

The sums include all contracted points. Formula (8) is the ordinary-curve formula applied after a generic local perturbation: each local \(n_\beta\) counts ordinary curves of class \(\beta\), and line-bundle degrees are preserved in that perturbation. This is the local construction behind [Wilson, Proposition 2.1 and equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008v4), with the general local deformation and degree identification supplied by [Nabijou–Wemyss, §2.6 and Appendix A](https://arxiv.org/pdf/2109.13289v2). No simultaneous deformation of the full compact source is assumed.

Proposition 1 bounds the number and integral types of all the covectors in (8), while Proposition 3 bounds their nonnegative integer coefficients. Therefore (1) takes finitely many simultaneous integral types. This proves the main theorem.

For free quotients of bounded sources, the retained étale lifting theorem makes the selected contraction and flop equivariant and preserves freeness. The covering degree is uniformly bounded. Apply Borel's finite-subgroup theorem to the joint tensor stabilizer of each tuple (1), and then the norm sandwich

\[
|G|\Lambda_Y^G\subset p^*\Lambda_X\subset\Lambda_Y^G.
\tag{9}
\]

The simultaneous quotient tensors are obtained by restricting both sides of (1) to this pullback lattice and dividing their cubic and Chern tensors by \(|G|\). They form a finite list. This is precisely the arithmetic argument already proved in [the free-cover note](free-cover-small-flop.md#finite-adjacent-tensor-type); it classifies integral tensors, not actual automorphism conjugacy classes.

In quotient rank two, the adjacent-discriminant selector bounds the primitive supporting cube, hence \(\eta(X)\). The retained bounded-volume theorem gives algebraic boundedness and finite smooth projective deformation classes for this bounded-degree subcollection.

Thus every unbounded-\(\eta\) rank-two quotient sequence must have exceptional-component degree escape on its original bounded covers for **every** selected small contraction, including reducible fibers. One may first conjugate the action by an actual source automorphism; the ordinary quotient is unchanged, so even the minimum over those actual conjugacies and wall choices must escape. The theorem does not bound that minimum automatically.

## Separate sheaf route

The parallel [reducible GV sheaf note](reducible-gv-sheaf.md) supplies an independent upper-bound proof. For a nonzero local class, it identifies a unique Euler-characteristic-one cycle subscheme and its isolated absolute Hilbert point. A proper finite relative Hilbert scheme over a deformation DVR gives

\[
0<n_\beta^{\mathrm{def}}\le
\operatorname{length}\mathcal O_{\operatorname{Hilb},[D_\beta]}
=n_\beta^{\mathrm{sh}}.
\tag{10}
\]

The proof retains infinitesimal motion of the contraction target; it does not replace the absolute Hilbert point by a fixed-target scheme fiber. Finite-type Hilbert schemes on the original bounded family then bound these lengths. Exact equality between the deformation and sheaf counts is not asserted or needed.

The independent [fiberwise Behrend note](fiberwise-behrend-bound.md) proves intrinsic fiberwise constructibility and a finite set of weighted Euler values for arbitrary open-and-closed fiber unions in a projective finite-type complex family, using normal-cone base change and Nash transforms. It resolves the separate uniformity question without restricting a total-space Behrend function.

Neither companion theorem is a prerequisite for the stable-map proof above. The three routes retain the same original bounded-source scope; none makes all flop models bounded or supplies a bound on the degree of an arbitrary exceptional curve.
