# A conditional bound from the top-form Hodge rank

Date: 2026-10-22. Status: a new conditional deduction from an external claimed theorem, together with its precise scope. The claimed theorem is **not** one of the three directly accepted papers in [the input authority table](../input/README.md). Its long proof has not been independently audited here. Nothing below changes that authority table or establishes the deformation-finiteness proposition.

The useful deduction is that the external rank theorem, if valid, bounds the **full third Betti number** of every threefold in the exact input class. The upgrade from a possibly proper Hodge substructure to full cohomology uses deformation and local Torelli. It does not supply a bound for \(b_2\), an integral polarization, or the number of birational models.

## External claim

The source is OpenAI, *Uniform indices for semi-log-canonical log Calabi–Yau pairs*, dated 2026-10-05, at immutable repository revision `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. The relevant statements are [Theorem 5.1 in the rank source](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/rank.tex) and [Theorem 6.1 in the character source](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/characters.tex). The [compiled paper at the same revision](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/uniform-slc-index.pdf) fixes the theorem numbering.

For a smooth projective \(n\)-fold \(U\), the paper defines \(T(U)\) to be the smallest rational Hodge substructure of \(H^n(U,\mathbb Q)\) containing \(H^{n,0}(U)\), and \(r(U)=\dim_{\mathbb Q}T(U)\). This definition need not give all of \(H^n(U,\mathbb Q)\) on a special member. See [§3 of the source](https://github.com/openai/math/blob/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/hodge.tex).

**External rank claim.** For each \(n\ge2\), there is \(R_n\) such that \(r(U)\le R_n\) whenever:

* \(T\) is projective, \(\mathbb Q\)-factorial and terminal of dimension \(n\), with \(K_T\sim0\);
* a smooth projective resolution \(U\) of \(T\) has \(H^1(U,\mathcal O_U)=0\);
* every positive-dimensional rational image of \(T\) of dimension less than \(n\) has a rationally connected smooth projective resolution.

We may enlarge \(R_3\) to an integer. The dependence is only on dimension. No fibration of \(T\) is assumed in the statement. Its proof uses further companion results; citing this claim therefore does not turn it into a consequence of the three accepted inputs alone.

## Rational image

Every \(X\in\mathcal C\) with finite fundamental group satisfies the rational-image hypothesis above. In particular, this applies to every simply connected member and to the outstanding nonfibered sector identified in [the fundamental-group reduction](quotient-reduction.md).

For the simply connected case, use [Lazić–Peternell, *Maps from K-trivial varieties and connectedness problems*, Theorem 1.1, Definition 2.2 and Theorem 3.2](https://ahl.centre-mersenne.org/articles/10.5802/ahl.38/) ([published TeX](https://ahl.centre-mersenne.org/article/10.5802/ahl.38/file/src/tex/AHL_Lazic.tex)). Their Calabi–Yau definition requires the vanishing of intermediate reflexive forms on every finite quasi-étale cover. A finite quasi-étale cover of a smooth simply connected \(X\) is étale by purity and trivial after taking a connected component. Hence our simply connected strict \(X\) satisfies their definition. Their theorem makes every smaller smooth projective rational image rationally connected.

If \(\pi_1(X)\) is merely finite, its universal cover \(p:Y\to X\) is finite étale and projective. It has trivial canonical bundle and \(H^1(Y,\mathcal O_Y)=0\); Serre duality in dimension three gives \(H^2(Y,\mathcal O_Y)=0\). Thus \(Y\in\mathcal C\) is simply connected. Any smaller rational image of \(X\) is also a rational image of \(Y\), so the same theorem applies to a smooth projective resolution of that image.

This does not justify applying the rank claim indiscriminately to the infinite-fundamental-group sector. For example, the Enriques Calabi–Yau threefold has a morphism to an Enriques surface, whose smooth model is not rationally connected. That sector has a separate unconditional bound used below.

## Full cohomology in a deformation

**Lemma.** Let \(X\in\mathcal C\). On a sufficiently small full Kuranishi family \(\pi:\mathcal X\to B\), outside a countable union of proper closed analytic subsets of \(B\),

\[
T(X_t)=H^3(X_t,\mathbb Q).
\tag{1}
\]

**Proof.** By unobstructedness, take \(B\) to be a connected polydisc, with Kodaira–Spencer isomorphism at every point after shrinking. An ample line bundle on \(X\) extends because \(H^2(X,\mathcal O_X)=0\), and it remains ample locally; every fiber is projective and strict. The standard deformation statements are recorded in [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, Theorem 1.1, Proposition 1.2 and §3](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf).

Trivialize the rational local system \(R^3\pi_*\mathbb Q\) as \(V_{\mathbb Q}\times B\). For each proper rational linear subspace \(W\subsetneq V_{\mathbb Q}\), set

\[
Z_W=\{t\in B:H^{3,0}(X_t)\subset W_{\mathbb C}\}.
\tag{2}
\]

This is closed analytic: it is the zero locus of the composition of the holomorphic Hodge line \(F^3\) with the quotient flat bundle \(V_{\mathbb C}/W_{\mathbb C}\). There are countably many rational subspaces \(W\).

Suppose that \(Z_W\) has nonempty interior. Choose a nonvanishing local holomorphic volume form \(\Omega(t)\) there. Its periods take values in the constant vector space \(W_{\mathbb C}\), so do their Gauss–Manin derivatives. The component of the derivative modulo \(F^3\) is the contraction map

\[
H^1(X_t,T_{X_t})
\xrightarrow{\;\lrcorner\,\Omega(t)\;}
H^1(X_t,\Omega^2_{X_t})=H^{2,1}(X_t).
\tag{3}
\]

Contraction with the nowhere-vanishing volume form is a sheaf isomorphism \(T_{X_t}\simeq\Omega^2_{X_t}\). Full versality therefore makes (3) surjective. Griffiths transversality and the presence of \(H^{3,0}\) in \(W_{\mathbb C}\) give \(F^2_t\subset W_{\mathbb C}\). Because \(W\) is rational, its complexification is invariant under conjugation, so

\[
H^3(X_t,\mathbb C)
=F^2_t+\overline{F^2_t}
\subset W_{\mathbb C}.
\tag{4}
\]

This contradicts properness of \(W\). Consequently each \(Z_W\) has empty interior, and Baire's theorem makes the complement of their countable union nonempty and dense. At any point in that complement, no proper rational subspace contains \(H^{3,0}\), proving (1). The argument also covers the rigid case: then \(H^3=H^{3,0}\oplus H^{0,3}\) already. ∎

The lemma does not identify the minimal Hodge substructure on the original special fiber. It identifies a nearby full-rank fiber while the full Betti number stays constant. No assertion about the arithmetic quotient of the period domain is needed.

## Conditional bound

**Theorem, conditional on the external rank claim.** Every \(X\in\mathcal C\) with finite fundamental group satisfies

\[
b_3(X)\le R_3.
\tag{5}
\]

Indeed, all fibers of the small Kuranishi family have the same finite fundamental group by differentiable local triviality. The preceding rational-image argument applies to each fiber. The external claim bounds \(r(X_t)\) by \(R_3\), while the lemma gives a fiber with \(r(X_t)=b_3(X_t)=b_3(X)\).

For the complementary sector, [Hashimoto–Kanazawa, *Calabi–Yau Threefolds of Type K (I): Classification*, §1](https://arxiv.org/html/1409.7601v3#S1) records that every strict threefold with infinite fundamental group has a finite étale cover either by an abelian threefold \(A\) or by \(S\times E\), with \(S\) a K3 surface and \(E\) an elliptic curve. Rational pullback on cohomology is injective by transfer. The Künneth formula gives

\[
b_3(A)=\binom63=20,
\qquad b_3(S\times E)=22\cdot2=44.
\tag{6}
\]

Thus, conditional on the same external claim, the unrestricted input class obeys

\[
b_3(X)\le B_3:=\max\{R_3,44\},
\qquad
h^{2,1}(X)\le\frac{B_3-2}{2}.
\tag{7}
\]

The infinite-fundamental-group estimate (6), the rational-image reduction, and the deformation lemma are independent of the external rank claim. The global numerical conclusion (7) is conditional on that claim.

## Character scope

The external Theorem 6.1 asserts an exponent \(L(n,m)>0\) for integral projective klt pairs \((V,\Delta)\), \(\Delta\ge0\), with \(m(K_V+\Delta)\) integral principal: every B-birational self-map acts on a trivializing rational \(m\)-canonical form by a scalar killed by \(L(n,m)\). It does not require the birational transformation itself to have finite order.

For our smooth \(X\), \(m=1\) and \(\Delta=0\) give a uniform bound on the image of the canonical character

\[
\chi_X:\operatorname{Bir}(X)\longrightarrow\mathbb C^*,
\qquad f^*\Omega=\chi_X(f)\Omega.
\tag{8}
\]

Every birational self-map of a smooth \(K\)-trivial minimal model is crepant, so this specialization applies. It bounds the cyclic image in (8), not its kernel. In particular, for a finite regular action, divisorial inertia injects into the character: at a general fixed divisor, the tangent action is trivial along the divisor and its normal eigenvalue is the multiplier on \(\Omega\). The kernel has no divisorial ramification.

For a free finite action, holomorphic Lefschetz gives \(0=1-\overline{\chi_X(g)}\) for each nonidentity element \(g\), since \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Hence all free deck transformations already lie in the kernel. A uniform exponent in (8) therefore gives no group-order bound for these covers.

For cyclic actions with big ramification, the inertia-generated subgroup is cyclic of bounded order under this external character claim. This can feed the [existing ramification-volume argument](general-volume-selection.md), but that argument already bounds those inertia orders using global ACC. The new character statement supplies no action or ramification divisor on a general nonfibered member.

Once the conditional bound (7) is granted, the finite-action character bound needs no separate appeal to Theorem 6.1. If a finite-order \(g\) has a canonical multiplier of order \(r\), that multiplier is an eigenvalue of its integral action on \(H^3(X,\mathbb Z)/\mathrm{torsion}\). Its cyclotomic polynomial therefore divides the characteristic polynomial, and \(\varphi(r)\le b_3(X)\le B_3\). The finitely many such \(r\) have a common multiple. This observation still gives no control over the character kernel.

## Remaining obstruction

The bound (7) does not establish a bound for \(h^{1,1}=b_2\), the integral cubic form, the second-Chern pairing, or the smallest volume of an integral big movable divisor. The source's diagonal estimate starts with an ample rational divisor normalized to have volume between 1 and 2, plus a positive lower bound for its Seshadri constant, and concludes a Hodge-rank bound. That implication cannot be reversed. Rational rescaling also discards the integral size that the [volume target](general-period-count.md#a-birationally-invariant-volume) needs to control.

The arguments above also give no bound for the number of components of the geometric period image or the number of birational models over a period point. Those remain separate in [the period-count reduction](general-period-count.md). No primitive-volume or model-finiteness consequence beyond these conditional cohomological bounds has been obtained from the new source.
