# Pseudoeffective escape from the irrational nef core

Date: 2026-10-28. Status: a geometric sufficient condition for rational selection and a necessary degeneration of actual ample tests, including every finite-action fixed space. These are new deductions awaiting review. The selection implication retains the pending-review status of the predecessor's fixed-support small-fixed-part lemma at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`. No general invariant ample selector or qualifying Calabi–Yau example is obtained.

## Result

Let \(Y\) be a smooth projective threefold with \(K_Y\simeq\mathcal O_Y\), \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\), and infinite automorphism group. Write

\[
 V=N^1(Y)_{\mathbb Q},\qquad c=c_2(Y),\qquad
 C_0=\operatorname{Nef}(Y)\cap\ker c,
 \qquad C_0\cap V=\{0\}.
 \tag{1}
\]

Assume the actual discrete hyperbolic action is non-elementary. Retain the [Lorentz core](quotient-lorentz-representation.md): \(L\) is the real span of actual nef Perron endpoint rays, \(E\subset V\) is its minimal rational envelope, and

\[
 E\subset\operatorname{Ann}(W_\gamma+\mathbb Qc),
 \qquad
 xy=(Hxy)\gamma\quad(x,y\in L),
 \qquad H\gamma=1,
 \tag{2}
\]

where \(H\) is a fixed rational ample class and \(W_\gamma\) is the rational envelope of the common product ray. In particular \(E\subset\ker c\). No rationality of \(\gamma\) is assumed.

For a finite subgroup \(G\le\operatorname{Aut}(Y)\), including the trivial subgroup, set

\[
 E_G=E^G,\qquad L_G=L^G,
 \qquad e_G=\dim_{\mathbb Q}E_G,
 \qquad d_G=\dim_{\mathbb R}L_G.
 \tag{3}
\]

**Theorem A.** For every such \(G\), \(d_G\ge1\), \(E_G\) is the minimal rational envelope of \(L_G\), and

\[
 \boxed{\operatorname{span}_{\mathbb R}
 \bigl(\overline{\operatorname{Eff}}(Y)\cap(E_G)_{\mathbb R}\bigr)
 \subsetneq(E_G)_{\mathbb R}.}
 \tag{4}
\]

Thus any relative open pseudoeffective cone in the rational fixed space, even one located away from the original nef class, would already produce a rational nef Chern-null class and leave the residual case (1). This conclusion does not require vanishing of the cubic on \(E\).

For the quantitative statement, assume additionally

\[
 F|_E=0,\qquad F(D)=D^3.
 \tag{5}
\]

This includes the two-conjugate-summand situation in [the preceding cubic-core theorem](quotient-hyperbolic-core.md#two-conjugate-summands-force-a-zero-cubic), even when the common ray is irrational. Put \(q_D(u,v)=Duv\). Define a rational numerical curve class \(\theta_{G,H}\) by

\[
 \theta_{G,H}(D)
 =\operatorname{Tr}\left(
 (q_H|_{E_G})^{-1}(q_D|_{E_G})
 \right).
 \tag{6}
\]

The restricted Hodge form is nondegenerate, so (6) is defined. Both matrices are rational for rational \(D\), hence \(\theta_{G,H}\in N_1(Y)_{\mathbb Q}\).

An **ample test** means an actual class

\[
 B=p_*A,
 \qquad p:Z\longrightarrow Y
 \text{ a smooth projective birational modification},
 \qquad A\text{ ample rational on }Z.
 \tag{7}
\]

**Theorem B.** Under (1)–(5), every finite subgroup satisfies

\[
 \gamma B>0,\qquad \theta_{G,H}B>0,
 \qquad
 \boxed{\sup_{B\text{ as in }(7)}
 \frac{\theta_{G,H}B}{\gamma B}=+\infty.}
 \tag{8}
\]

Conversely, finiteness of this supremum on any such rational fixed space produces a relative open pseudoeffective neighborhood of a nef class there and therefore a nonzero rational nef Chern-null class. The bound may depend on the particular source and subgroup; its mere finiteness is enough for this selection implication.

There is an exact limiting form of the required escape. Tests can be scaled so that

\[
 \theta_{G,H}B_j=1,\qquad \gamma B_j\longrightarrow0,
 \qquad q_{B_j}|_{E_G}\longrightarrow Q_\infty,
 \tag{9}
\]

where \(Q_\infty\ne0\) is negative semidefinite and annihilates \(L_G\). The tests can be chosen on \(G\)-equivariant modifications with invariant ample classes. When \(G\) acts freely on \(Y\), they descend to actual ample tests on the smooth quotient. Any integral representatives of an escaping sequence have unbounded degree \(H^2B_j\).

These statements identify a necessary geometric degeneration. They do not assert convergence of the full divisor classes in (9), or infer failure of pseudoeffectivity from a negative surface square.

## The retained selection input

The exact source and hypotheses are isolated in [the preceding note's geometric-input section](quotient-hyperbolic-core.md#exact-retained-geometric-input). The part needed here is this fixed-support statement: for finitely many primes \(D_i\), choose rational \(\delta_i>0\) with \((Y,\delta_iD_i)\) klt and set

\[
 a_i^*=6/\delta_i+\tfrac12\max\{-cD_i,0\}.
 \tag{10}
\]

An integral pseudoeffective class \(M\) with \(cM=0\), movable positive part, and negative part \(\sum_i b_iD_i\), where \(b_i\ge0\) and \(\sum_i b_i a_i^*<1\), is nef. The constants depend on the fixed primes. This uses the local small-flop Chern inequality and does not require the withdrawn uniform Type-III prime bound.

The usual properties of divisorial Zariski decomposition used below include finite negative support and movability of its positive part; they are recorded in [Lehmann, §2.1 and Proposition 2.3](https://sites.bc.edu/lehmann/wp-content/uploads/sites/36/2019/12/movcone.pdf). No effectivity of a rational Chern-null class before the construction is assumed.

**Open-cone selection lemma.** Suppose \(U\subset V\) is rational, \(U\subset\ker c\), and a nonzero nef class \(\alpha\in U_{\mathbb R}\) has minimal rational envelope \(U\). If \(\overline{\operatorname{Eff}}(Y)\cap U_{\mathbb R}\) has nonempty relative interior, then \(U\) contains a nonzero rational nef Chern-null class.

Indeed, choose a rational pseudoeffective basis from that interior and a bounded open box \(\mathcal U\) of its positive combinations. Its negative parts are bounded coefficientwise by one fixed finite union of prime supports. Minimality makes the continuous flow \(t\alpha\) have dense positive tails in the rational torus of \(U\). For \(\epsilon_j\downarrow0\), it therefore supplies integral classes

\[
 M_j=t_j\alpha+\epsilon_j u_j,
 \qquad u_j\in\mathcal U,\qquad t_j\longrightarrow+\infty.
 \tag{11}
\]

They are pseudoeffective and Chern-null. Since \(N_\sigma(\alpha)=0\), their negative coefficients on the one fixed support are \(O(\epsilon_j)\). The retained criterion (10) makes them nef for large \(j\). This argument uses an open set somewhere in the pseudoeffective section; it does not require that \(\alpha\) be an interior point of that section.

## Every finite-action fixed space retains the envelope

Let

\[
 P_G=\frac1{|G|}\sum_{g\in G}g^*
 \tag{12}
\]

be the rational Reynolds projection. It preserves \(L\) and maps \(E\) onto \(E_G\). The finite group preserves the future Lorentz cone in \(L\); its positive average of a time-like nef class is again time-like, nef, and nonzero. Thus \(L_G\) contains such a class and \(d_G\ge1\).

The [conjugate-span description](quotient-hyperbolic-core.md#the-rational-envelope-is-a-sum-of-conjugate-simple-modules) gives

\[
 E_{\mathbb C}=\operatorname{span}_{\mathbb C}
 \{\sigma L_{\mathbb C}:\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\}.
 \tag{13}
\]

Since \(P_G\) is rational, applying it to (13) yields

\[
 (E_G)_{\mathbb C}=\operatorname{span}_{\mathbb C}
 \{\sigma(L_G)_{\mathbb C}:\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\}.
 \tag{14}
\]

Hence \(E_G\) is the minimal rational envelope of \(L_G\). This statement does not require \(G\) to be normal in the automorphism group.

Positive combinations of finitely many actual Perron endpoints contain an open cone in \(L\) of nef classes. Its image under \(P_G\) is open in \(L_G\) and consists of nef classes. Restrict to its time-like part. A generic class \(\alpha_G\) there has minimal rational envelope exactly \(E_G\): every proper rational hyperplane in \(E_G\) cuts \(L_G\) properly by (14), and the countable union of those proper hyperplanes cannot exhaust this open set. Such \(\alpha_G\) has numerical dimension two, by the nonbig full-face theorem and its positive \(H\)-square.

If the pseudoeffective section in (4) spanned \((E_G)_{\mathbb R}\), convexity would give nonempty relative interior. Applying the open-cone selection lemma to \(\alpha_G\) would contradict (1). This proves Theorem A.

There is also a direct movable-curve consequence. Let \(\mathscr M_G\subset(E_G)_{\mathbb R}^\vee\) be the closure of the restrictions of finite nonnegative sums of strongly movable curve classes. By [BDPP, Definition 1.3(v) and Theorem 2.2](https://arxiv.org/pdf/math/0405285),

\[
 \mathscr M_G^\vee
 =\overline{\operatorname{Eff}}(Y)\cap(E_G)_{\mathbb R}.
 \tag{15}
\]

Equation (4) implies that \(\mathscr M_G\) has nonzero lineality. Thus opposite nonzero functionals \(\ell,-\ell\) are limits of restrictions of actual strongly movable positive curve combinations. They annihilate \(L_G\), because the nef cone inside \(L_G\) spans that space. These limits concern the restricted functionals, not opposite effective global curve classes or necessarily individual irreducible curves.

## The zero cubic gives a common orthogonal decomposition

Assume (5). For any time-like nef \(\alpha\) in the open endpoint cone in \(L\), the limit Hodge form \(q_\alpha\) is Lorentzian modulo its radical. Since \(F|_E=0\), its restriction to \(E\times E\) vanishes. The usual isotropic-subspace argument therefore gives

\[
 \alpha u\in\mathbb R\alpha^2=\mathbb R\gamma
 \quad(u\in E_{\mathbb R}).
 \tag{16}
\]

Varying \(\alpha\) in that open cone and using linearity yields

\[
 L\cdot E_{\mathbb R}\subset\mathbb R\gamma.
 \tag{17}
\]

For rational \(u\in E\), multiplication by \(u\), followed by projection to \(N_1(Y)_{\mathbb Q}/W_\gamma\), is a rational linear map vanishing on \(L\). It vanishes on the rational envelope \(E\). Consequently

\[
 E\cdot E\subset W_\gamma.
 \tag{18}
\]

The [finite-action representation theorem](quotient-irrational-representation.md#a-canonical-rational-subspace-fixed-by-torsion) says that every finite subgroup fixes \(W_\gamma\) pointwise. Thus each \(g\in G\) preserves every form \(q_D|_E\), for every divisor class \(D\), by (18). In particular the rational form in (6) is nondegenerate on \(E_G\), which contains the positive class \(\alpha_G\).

Put

\[
 (E_G)_{\mathbb R}=L_G\mathbin{\perp_{q_H}}N_G.
 \tag{19}
\]

The first summand is Lorentzian and the second is negative definite. For an ample test \(B=p_*A\), the form \(q_B\) on \(E_G\) is the restriction of the ample Hodge form \(q_A\) on \(p^*E_G\subset N^1(Z)_{\mathbb R}\). The latter subspace contains the positive vector \(p^*\alpha_G\), since \(p^*\alpha_G\) is nef of numerical dimension two. Hence \(q_B|_{E_G}\) is nondegenerate Lorentzian.

Equation (17), together with \(H\gamma=1\), now gives

\[
 q_B|_{L_G}=(\gamma B)q_H|_{L_G},
 \qquad q_B(L_G,N_G)=0,
 \qquad q_B|_{N_G}<0.
 \tag{20}
\]

Thus all actual ample tests have the same orthogonal splitting. Their variation is confined to a positive scalar on the Lorentz core and a positive-definite form \(-q_B\) on its transverse space.

## A rational trace detects every transverse degeneration

Give \(N_G\) the Euclidean inner product \(-q_H\). The positive-definite operator corresponding to \(-q_B|_{N_G}\) has eigenvalues \(\mu_1(B),\ldots,\mu_s(B)>0\), with \(s=e_G-d_G\). Equations (6) and (20) imply

\[
 \theta_{G,H}B=d_G\gamma B+\sum_{i=1}^s\mu_i(B)>0.
 \tag{21}
\]

This also shows \(\theta_{G,H}H=e_G\). The curve class \(\theta_{G,H}\) is a rational linear combination of products from \(E_G\), by its inverse-Gram-matrix formula. Hence it lies in \(W_\gamma\) and is fixed by \(G\).

Suppose the ratio in (8) were at most a finite constant \(M\). For \(u=l+n\) according to (19), (21) gives

\[
 q_B(u,u)
 \ge(\gamma B)\bigl(q_H(l,l)-M\|n\|^2\bigr),
 \qquad
 q_B(\alpha_G,u)=(\gamma B)q_H(\alpha_G,l).
 \tag{22}
\]

The strict inequalities

\[
 q_H(l,l)>M\|n\|^2,
 \qquad q_H(\alpha_G,l)>0
 \tag{23}
\]

therefore define an open cone containing \(\alpha_G\), uniformly surface-positive for every test (7). To use this on a particular modification, take a general smooth surface in a sufficiently divisible \(|A|\). The restrictions of \(p^*u\) and \(p^*\alpha_G\) satisfy positive square and positive mixed product by (22); the second class is big and nef on the surface. Surface Hodge index and Riemann–Roch make the first restriction big. It has positive degree on the restriction of every ample divisor \(A'\) on \(Z\). Consequently

\[
 u\cdot p_*(AA')>0
 \tag{24}
\]

for every strongly movable generator. BDPP makes the entire cone (23) pseudoeffective. Theorem A, or the open-cone selection lemma directly, gives the contradiction. This proves (8).

Choose tests with ratios tending to infinity and rescale by their positive rational \(\theta_{G,H}\)-degree. In (21), their core scalar tends to zero, while the transverse positive-definite forms have trace tending to one. The set of positive-semidefinite forms of bounded trace is compact. A subsequence therefore has a nonzero positive-semidefinite transverse limit of trace one. Combining it with zero on \(L_G\) proves (9).

In particular, choose a fixed \(n\in N_G\) where the transverse limit is positive. For every fixed \(t\ne0\),

\[
 q_{B_j}(\alpha_G+tn,\alpha_G+tn)
 \longrightarrow t^2Q_\infty(n,n)<0.
 \tag{25}
\]

Every width in this transverse direction eventually fails one actual ample-surface positivity test. This is the precise obstruction to the uniform surface argument. A pseudoeffective divisor on a surface can have negative square, so (25) by itself is not a pseudoeffectivity exclusion for the perturbed divisor.

## Equivariant test and integral degree

Both \(\gamma\) and \(\theta_{G,H}\) are fixed by \(G\). Replacing any test \(B\) by \(\sum_{g\in G}g^*B\) therefore leaves its ratio in (8) unchanged. This sum can be approximated by actual tests on equivariant smooth modifications, as follows.

Take a common equivariant resolution of the graph of the translated modifications. Such a resolution follows from characteristic-zero functorial resolution; see [Włodarczyk, *Simple Hironaka resolution in characteristic zero*, Theorem 1.0.3](https://www.math.purdue.edu/~wlodarcz/Hiron-Complexity/complexity.pdf). Pull the translated ample classes to this common resolution and sum them. The sum is invariant, nef, and big, and its pushforward is \(\sum_g g^*B\). Add an arbitrarily small positive rational multiple of an invariant ample class. The result is invariant and ample, and its pushforward approaches the required sum. The ratio is continuous because its denominator is positive; choosing this perturbation separately for each test preserves divergence in (8).

If the original action on \(Y\) is free, the lifted action is free as well: a fixed point upstairs would map to a fixed point downstairs. The smooth quotient of the common resolution maps birationally to \(Y/G\). A suitable norm multiple of the invariant ample line bundle has its canonical permutation linearization and descends to an ample line bundle. Thus the degeneration can be realized by ample tests on the actual quotient, without assuming that a real invariant nef ray is rational.

Finally choose integral representatives before the normalization in (9). Their pushforwards are integral pseudoeffective classes. Bounded \(H^2B\) bounds such classes in the numerical lattice. Indeed, for a rational divisor basis \(D_i\), choose \(\epsilon>0\) so that \(H\pm\epsilon D_i\) are ample. Pseudoeffectivity gives

\[
 |HD_iB|\le\epsilon^{-1}H^2B.
 \tag{26}
\]

The ample Hodge form is nondegenerate, so these linear coordinates control a norm of \(B\). A bounded set contains only finitely many integral numerical classes, and the ratio in (8) is finite on each. Any sequence whose ratios tend to infinity must therefore satisfy \(H^2B_j\to\infty\). This conclusion concerns actual source divisor classes; it does not impose a bound on the number or type of modifications.

## Remaining geometric question

The missing selector can now be approached by a concrete domination statement: show, on an actual residual source, that the rational trace curve \(\theta_{G,H}\) is bounded above by a multiple of the common nef square \(\gamma\) on every ample test from every smooth modification. A bound on the source's ordinary complete-intersection tests alone is insufficient for the BDPP step.

If this domination fails as required by (1), the failure has the exact projected limit (9), persists in every finite-action fixed space, and survives free quotient descent. It cannot be removed merely by averaging over the finite group. No theorem here prevents that degeneration or bounds its source degree, and no such degeneration has been constructed on a strict Calabi–Yau threefold satisfying the full residual hypothesis (1).
