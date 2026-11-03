# A selector from a noncanonical quotient

Date: 2026-11-01. Status: a new boundedness deduction from a published theorem and standard finite-quotient facts, awaiting independent review. Existence of the required quotient on an arbitrary strict CY threefold is not asserted.

Update: [the bounded-target cover theorem](quasi-etale-bounded-target.md) removes the faithful-character and Galois assumptions for \(\eta\)-boundedness. The index-based proof below remains an independent argument for its stated ample-selector sector.

## Result

Let \(\mathcal A\) consist of smooth connected projective strict Calabi–Yau threefolds \(X\) admitting a finite group \(G\subset\operatorname{Aut}(X)\) with the following properties:

* The quotient map \(\pi:X\to Y=X/G\) is étale in codimension one.
* The quotient has Picard number \(\rho(Y)=1\) and has worse than canonical singularities.
* The character

    \[
    \chi:G\longrightarrow\mathbf C^*,\qquad g^*\Omega=\chi(g)\Omega,
    \]

    on the one-dimensional space \(H^0(X,K_X)\) is faithful.

**Theorem 1.** There is a finite constant \(V\), independent of \(X\in\mathcal A\), and an ample Cartier line bundle \(L_X\) on each such \(X\), with

\[
L_X^3\le V.
\tag{1}
\]

Consequently \(\eta(X)\le V\), and the retained \(\eta\)-to-deformation-finiteness bridge applies to this collection. The theorem allows \(\rho(X)>1\); the rank-one condition is on the actual quotient.

The mechanism reverses the direction of [the free-quotient problem](quotient-lift-obstruction.md). Here a noncanonical quotient supplies a bounded target, and a faithful canonical character bounds the degree of the cover. No bounded source family is assumed beforehand.

## Published input

Use Chen Jiang, [*A gap theorem for minimal log discrepancies of non-canonical singularities in dimension three*, arXiv:1904.09642v3](https://arxiv.org/pdf/1904.09642v3), revised 2020-02-21, published in *Journal of Algebraic Geometry* **30** (2021), 759–800, [DOI](https://doi.org/10.1090/jag/759).

The two inputs are:

* Theorem 1.6, equivalently Theorem 6.1: noncanonical klt Calabi–Yau threefolds are bounded modulo flops.
* Corollary 1.7, equivalently Corollary 6.2: one positive integer \(N\) satisfies \(NK_Y\sim0\) for every klt Calabi–Yau threefold \(Y\).

In the paper, Calabi–Yau means projective klt with numerically trivial canonical class. Its §2.4 defines boundedness modulo flops through bounded normal projective models isomorphic in codimension one. Neither input says that arbitrary canonical CY threefolds form a bounded family.

## Rank one removes the small-model ambiguity

**Lemma 2.** A collection of normal projective \(\mathbf Q\)-factorial varieties of Picard number one which is bounded in codimension one is algebraically bounded.

**Proof.** Choose a normal projective member \(W\) of a bounding family, an isomorphism in codimension one \(W\dashrightarrow Y\), and a very ample Cartier divisor \(H\) on \(W\). Its strict transform \(D\) is an effective nonzero integral Weil divisor on \(Y\), and is \(\mathbf Q\)-Cartier by \(\mathbf Q\)-factoriality.

If \(A\) is any ample Cartier divisor on \(Y\), then \(D\cdot A^{\dim Y-1}>0\). Since \(\rho(Y)=1\), the numerical class of \(D\) is a positive multiple of \([A]\); hence \(D\) is ample as a \(\mathbf Q\)-Cartier divisor. Codimension-one divisor inequalities identify the graded section rings:

\[
R(Y,D)=\bigoplus_{m\ge0}H^0(Y,\mathcal O_Y(mD))
\simeq R(W,H).
\tag{2}
\]

The sheaves on the left are reflexive divisorial sheaves when \(mD\) is not Cartier. A Cartier Veronese of the ample \(D\) shows that \(\operatorname{Proj}R(Y,D)=Y\). Likewise \(\operatorname{Proj}R(W,H)=W\). Therefore \(Y\simeq W\). Every member of the collection is an actual member of the bounded family, proving the lemma. ∎

The proof does not need a uniform Cartier multiple of the intermediate \(D\). Its section ring identifies the varieties themselves before a bounded polarization is selected.

Finite quotients of smooth varieties are \(\mathbf Q\)-factorial. Locally, the pullback of a Weil divisor is Cartier on the smooth cover; a norm of a local defining function makes a positive group-order multiple of the downstairs divisor Cartier. Quotient singularities are klt. Since \(\pi\) is quasi-étale,

\[
K_X=\pi^*K_Y,
\qquad K_Y\sim_{\mathbf Q}0.
\tag{3}
\]

Thus the noncanonical quotients in Theorem 1 satisfy Jiang's boundedness-modulo-flops theorem. Lemma 2 upgrades them to an algebraically bounded collection. A finite-type projective bounding family, with finitely many strata if needed, supplies ample Cartier divisors \(A_Y\) with

\[
A_Y^3\le V_0
\tag{4}
\]

for one constant \(V_0\). This is the only place where rank one is used.

## The canonical character bounds the cover degree

Faithfulness of \(\chi\) identifies the finite group \(G\) with a finite subgroup of \(\mathbf C^*\). Hence \(G\) is cyclic, say of order \(m\), and \(\chi\) has order exactly \(m\).

Quasi-étaleness and normal extension give

\[
H^0(Y,\omega_Y^{[k]})
\simeq H^0(X,K_X^{\otimes k})^G.
\tag{5}
\]

The space on the right is one-dimensional precisely when \(\chi^k=1\), and is zero otherwise. In the invariant case, \(\Omega^{\otimes k}\) descends with no divisorial zero. Therefore \(kK_Y\sim0\). Conversely, a trivialization of \(kK_Y\) pulls back to an invariant generator upstairs. Consequently

\[
\operatorname{ind}(K_Y)=\operatorname{ord}(\chi)=m=\deg\pi.
\tag{6}
\]

Jiang's index bound gives \(m\mid N\), in particular \(\deg\pi\le N\). Pull back (4):

\[
L_X=\pi^*A_Y\text{ is ample Cartier},
\qquad
L_X^3=(\deg\pi)A_Y^3\le NV_0.
\tag{7}
\]

This proves Theorem 1. No boundedness theorem for families of canonical covers, no lifting of the birational bounding map to the cover, and no count of finite-group conjugacy classes are needed.

## An actual nonempty example

Let \(X\subset\mathbf P^4\) be the smooth Fermat quintic, and let a primitive fifth root \(\zeta\) act by

\[
g[x_0:x_1:x_2:x_3:x_4]
=[\zeta x_0:\zeta x_1:x_2:x_3:x_4].
\tag{8}
\]

The defining polynomial is invariant. Its residue volume form transforms by \(\zeta^2\), so the canonical character is faithful. Every nonidentity power has fixed locus on \(X\) consisting of the plane quintic curve in \(\{x_0=x_1=0\}\), together with the five points of \(X\cap\{x_2=x_3=x_4=0\}\). There is no fixed divisor, so the quotient is quasi-étale.

Along the fixed curve, the two transverse tangent eigenvalues are \(\zeta,\zeta\). The quotient has transverse cyclic type \(\frac15(1,1)\), whose toric exceptional valuation has log discrepancy \(2/5<1\). It is therefore noncanonical. Finally, \(\rho(X)=1\) by Lefschetz, and pullback embeds \(N^1(Y)_{\mathbf R}\) in \(N^1(X)_{\mathbf R}\), so \(\rho(Y)=1\). Thus all hypotheses occur on an actual strict CY threefold. This example witnesses nonvacuity; no construction-format enumeration is being undertaken.

## Remaining boundary

The argument does not supply such a group action on an arbitrary \(X\). A canonical quotient does not enter Jiang's noncanonical boundedness theorem. At higher quotient Picard rank, boundedness modulo flops leaves the original chamber issue. If the volume-form character is not faithful, (6) alone bounds only \(|G/\ker\chi|\); the new [bounded-target theorem](quasi-etale-bounded-target.md) instead bounds the full degree when \(\pi_1(X)\) is finite and treats the infinite-\(\pi_1\) sector by its retained classification. A divisorial branch locus changes (3) into a log-pair formula and is outside both stated results.

The invariant-rank formulation can be useful: for a finite quotient, pullback identifies \(N^1(Y)_{\mathbf R}\) with \(N^1(X)_{\mathbf R}^G\). Thus \(\dim N^1(X)_{\mathbf R}^G=1\) is the appropriate geometric hypothesis, even when \(\rho(X)>1\). No universal quotient construction or unrestricted deformation-finiteness conclusion follows.
