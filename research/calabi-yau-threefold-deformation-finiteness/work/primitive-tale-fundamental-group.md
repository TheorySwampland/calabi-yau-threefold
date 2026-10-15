# Fundamental groups and degree-two support for a quartic TALE end

Date: 2026-10-16. Batch 31 exploration. These are new author arguments awaiting independent review. The batch 30 period-rigidity and closed-quotient results are retained without re-audit.

## Result and remaining alternative

Let \((M^6,g,J)\) be connected, complete, Ricci-flat Kähler, with a full TALE end in the sense used in [the growth-bound note](primitive-tale-growth-bound.md), and tangent-cone dimension four. Its end \(\mathcal E\) is a two-torus fibration over a four-dimensional ALE end; its volume growth is quartic and its curvature tends to zero. No fundamental-group assumption is made.

Then:

* The compact-support map \(j:H_c^2(M;\mathbb R)\to H^2(M;\mathbb R)\) is injective.
* If \(M\) is nonflat, inclusion \(\pi_1(\mathcal E)\to\pi_1(M)\) is surjective, and restriction \(H^1(M;\mathbb R)\to H^1(\mathcal E;\mathbb R)\) is an isomorphism.
* The fundamental group is either finite or virtually \(\mathbb Z^2\). The virtually cyclic alternative is impossible.
* The original primitive condition \(j=0\) implies \(H_c^2(M;\mathbb Z)=H_4(M;\mathbb Z)=0\). Any remaining finite-fundamental-group candidate must have nonzero \(2\)- or \(3\)-primary torsion in \(H_3(M;\mathbb Z)\). These assertions concern the original manifold.

These conclusions do not require a parallel holomorphic volume form. The global volume form and the original \(j=0\) remain hypotheses of the retained [classification of the virtually \(\mathbb Z^2\) branch](primitive-tale-closed-quotient.md).

The finite fundamental-group alternative is not excluded here. In that alternative some finite linear monodromy of the end torus survives even on the universal cover of \(M\). That monodromy cannot extend to a representation of \(\pi_1(M)\). An explicit sufficient extra hypothesis excluding this alternative appears below.

## The fibred-boundary model and its finite quotient

Outside a compact set the ALE base is

\[
(R_0,\infty)\times B,\qquad B=S^3/G,
\]

where \(G\subset O(4)\) is finite and acts freely on \(S^3\). A radial slice of the TALE end is the smooth torus bundle

\[
T^2\longrightarrow Y\xrightarrow{\phi}B.
\tag{1}
\]

The radial direction identifies the fibration between slices. The TALE estimates give a metric uniformly equivalent to a smooth fibred-boundary model

\[
dr^2+r^2\phi^*h_B+k,
\tag{2}
\]

where \(k\) is a smooth metric in the fiber directions, and a fixed smooth connection defines the horizontal complement. A full smooth expansion of the actual metric in \(r^{-1}\) is not needed.

Reduced \(L^2\) de Rham cohomology is unchanged by uniformly equivalent metrics: the norms and the closures of the images of \(d\) are equivalent. The identity on the complex respects its maps from compact-support cohomology and to ordinary cohomology. For the latter assertion, pairing with compactly supported closed complementary-degree forms shows that an \(L^2\) limit of exact forms has zero ordinary class. Complete-metric Hodge theory identifies reduced \(L^2\) cohomology with harmonic \(L^2\) forms. Thus the natural cohomological maps for the model also apply to the actual metric.

Pulling (1) back to \(S^3\) kills its finite linear monodromy. The resulting principal torus bundle is trivial because \(H^2(S^3;\mathbb Z^2)=0\). Hence \(Y\) has a finite cover \(S^3\times T^2\). This cover of the end is not assumed to extend across the compact core.

In particular,

\[
H^1(B;\mathbb R)=H^2(B;\mathbb R)=0.
\tag{3}
\]

Collapse the connected boundary fibers to obtain a compact stratified space \(X\), with singular stratum \(B\) and open stratum \(M\). In Hausel–Hunsicker–Mazzeo's notation,

\[
n=6,\qquad b=3,\qquad f=2,\qquad \ell=f+1=3.
\tag{4}
\]

## Both degrees in the Hausel–Hunsicker–Mazzeo theorem

[Hausel–Hunsicker–Mazzeo, Theorem 1 and §2.2.2](https://arxiv.org/pdf/math/0207169) identify, for odd \(b\),

\[
\mathcal H^k_{(2)}(M)
\simeq
\operatorname{im}\left(
IH^k_{f+(b+1)/2-k}(X,B)
\longrightarrow
IH^k_{f+(b-1)/2-k}(X,B)
\right).
\tag{5}
\]

The subscript is the perversity value on the codimension-\(\ell\) stratum. Their extended convention gives \(IH_j^*=H_c^*(M)\) for \(j\geq\ell-1\), and \(IH_j^*=H^*(M)\) for \(j\leq-1\). For \(j=1,\ell=3\), the local truncation retains only \(H^0(T^2)\), so \(IH_1^*(X,B)=H^*(X;\mathbb R)\). These are the specific values used below.

In degree two the perversities are

\[
f+(b+1)/2-2=2,\qquad f+(b-1)/2-2=1.
\]

Consequently

\[
\mathcal H^2_{(2)}(M)
\simeq\operatorname{im}\bigl(H_c^2(M)\longrightarrow H^2(X)\bigr).
\tag{6}
\]

Here \(H_c^2(M)=H^2(X,B)\). The relative sequence and (3) give

\[
0=H^1(B)\longrightarrow H^2(X,B)
\longrightarrow H^2(X)\longrightarrow H^2(B)=0.
\]

Thus the middle map is an isomorphism, yielding the natural isomorphism

\[
H_c^2(M)\xrightarrow{\simeq}\mathcal H^2_{(2)}(M).
\tag{7}
\]

It is induced by taking the harmonic representative of a compactly supported closed form.

In degree four the perversities are instead

\[
f+(b+1)/2-4=0,\qquad f+(b-1)/2-4=-1.
\]

Thus

\[
\mathcal H^4_{(2)}(M)
\simeq\operatorname{im}\bigl(IH_0^4(X,B)\longrightarrow H^4(M)\bigr).
\tag{8}
\]

In particular, the natural map

\[
\mathcal H^4_{(2)}(M)\longrightarrow H^4(M)
\quad\text{is injective}.
\tag{9}
\]

Both degrees matter. Degree two alone does not give injection into ordinary cohomology for a general Riemannian fibred-boundary metric.

## Kähler Lefschetz multiplication makes the support map injective

Suppose \(\alpha\in\mathcal H^2_{(2)}(M)\) has zero ordinary de Rham class. Since \(\omega\) is parallel and \([\Delta,\omega\wedge]=0\) by Kähler identities,

\[
L\alpha=\omega\wedge\alpha
\]

is an \(L^2\) harmonic four-form. It is ordinary exact because \(\alpha\) is ordinary exact. Equation (9) forces \(L\alpha=0\). In real dimension six, the symplectic Lefschetz map

\[
L:\Lambda^2T^*M\longrightarrow\Lambda^4T^*M
\]

is a pointwise isomorphism, so \(\alpha=0\). Composing this injection into ordinary cohomology with (7) proves

\[
j:H_c^2(M;\mathbb R)\longrightarrow H^2(M;\mathbb R)
\quad\text{is injective}.
\tag{10}
\]

The end long exact sequence now gives

\[
H^1(M;\mathbb R)\longrightarrow H^1(\mathcal E;\mathbb R)
\quad\text{is surjective}.
\tag{11}
\]

If the original primitive condition \(j=0\) holds, then \(H_c^2(M;\mathbb R)=0\). Poincaré duality and finite topology also give \(b_4(M)=0\). Neither vanishing is assumed on a finite cover.

## Loops at infinity and the virtually abelian bound

For a nonflat \(M\), [Sormani's Double Cover Theorem, Theorem 11](https://arxiv.org/pdf/math/9904096), implies the loops-to-infinity property. Failure would give a split double cover \(\widehat M=N\times\mathbb R\). This finite covering is proper. For fixed \(y\in N\), the points \((y,t)\) project to infinity as \(|t|\to\infty\). Their curvature norm tends to zero by TALE decay, while the product metric makes it independent of \(t\). It is therefore zero everywhere, contrary to nonflatness.

Choose a ray leaving the compact core. Every global fundamental-group element is represented by a loop in the end, based back along this same ray. Hence

\[
\pi_1(\mathcal E)\longrightarrow\pi_1(M)
\quad\text{is surjective}.
\tag{12}
\]

This makes degree-one restriction injective. Together with (11), it gives

\[
H^1(M;\mathbb R)\simeq H^1(\mathcal E;\mathbb R).
\tag{13}
\]

Because \(\pi_2(B)=0\), the homotopy sequence of (1) gives

\[
1\longrightarrow\mathbb Z^2\longrightarrow\pi_1(Y)
\longrightarrow G\longrightarrow1.
\tag{14}
\]

By (12), the image of the normal fiber subgroup has finite index in \(\pi_1(M)\). It is a quotient of \(\mathbb Z^2\). Therefore

\[
\pi_1(M)\text{ is virtually }\mathbb Z^k,
\qquad k\in\{0,1,2\}.
\tag{15}
\]

This establishes end surjectivity instead of assuming it, and uses no end-injectivity hypothesis. In the TALE setting it also avoids a polynomial-growth structure theorem.

## Orientation excludes rank one

Every element of \(G\) has positive determinant. An orthogonal transformation of \(\mathbb R^4\) with negative determinant has an eigenvalue \(+1\), hence a fixed point on \(S^3\), contrary to freeness. Thus the ALE base is oriented. The Kähler orientation of \(M\) then orients its vertical torus bundle.

The finite linear torus monodromy lies in \(SL(2,\mathbb Z)\), and after averaging an inner product lies in \(SO(2)\). A finite subgroup of \(SO(2)\) has a two-dimensional fixed subspace when trivial, and a zero-dimensional fixed subspace otherwise. Transfer from the finite product cover gives

\[
H^1(\mathcal E;\mathbb R)
\simeq H^1(T^2;\mathbb R)^G,
\qquad b_1(\mathcal E)\in\{0,2\}.
\tag{16}
\]

If \(\pi_1(M)\) were virtually \(\mathbb Z\), take its finite cover with fundamental group \(\mathbb Z\). It remains complete Ricci-flat Kähler, TALE, and of quartic growth. It has one end: a complete nonnegatively Ricci-curved manifold with multiple ends splits with a compact cross-section and has linear growth. Its end is again of the form (1), with a possibly smaller base group and a finite fiber cover.

Nonflatness persists on this cover. Equations (13) and (16) would then give

\[
1=b_1(\widehat M)=b_1(\widehat{\mathcal E})\in\{0,2\},
\]

a contradiction. The proof of (10) applies to every such Kähler end; this step has not pulled the original condition \(j=0\) upstairs.

If \(M\) is flat, it has a compact flat soul. Its normal bundle has volume-growth exponent equal to the soul's codimension. Quartic growth in dimension six therefore makes the soul two-dimensional. Its fundamental group, also that of \(M\), is virtually \(\mathbb Z^2\). This handles the flat case separately; no finite-order assumption on normal rotational holonomy is needed.

## Integral support vanishes as well

Now impose the original primitive hypothesis \(j=0\). Let \(W\) be a compact core with connected boundary \(Y\). It is a deformation retract of \(M\). By (12), \(H_1(Y;\mathbb Z)\to H_1(W;\mathbb Z)\) is surjective. The relative homology sequence and connectedness give

\[
H_1(W,Y;\mathbb Z)=0.
\tag{17}
\]

The integral universal coefficient sequence therefore identifies

\[
H_c^2(M;\mathbb Z)=H^2(W,Y;\mathbb Z)
\simeq\operatorname{Hom}(H_2(W,Y;\mathbb Z),\mathbb Z).
\tag{18}
\]

This is a finitely generated free abelian group. Its realification vanishes by (10) and the original \(j=0\). Hence

\[
H_c^2(M;\mathbb Z)=0,
\qquad H_4(M;\mathbb Z)=0,
\tag{19}
\]

where the second equality is integral Poincaré duality. This refinement uses end surjectivity, rather than an assertion that real vanishing automatically removes torsion. It applies directly to the nonflat case considered below; the flat case is already virtually \(\mathbb Z^2\).

## What would eliminate the finite alternative

Let

\[
A:\pi_1(\mathcal E)\longrightarrow SL(2,\mathbb Z)
\tag{20}
\]

be the finite linear torus monodromy. Suppose it extends across the core: there is \(\overline A:\pi_1(M)\to SL(2,\mathbb Z)\) with \(A=\overline A\circ i_*\). Its image is finite by (12). The finite cover associated with \(\ker\overline A\) has trivial linear monodromy at infinity, so (13) and (16) give \(b_1=2\). Hence \(\pi_1(M)\) is virtually \(\mathbb Z^2\).

Trivial linear monodromy on the original end is a sufficient special case. Extension of this finite local system does not itself assume that the fiber fundamental group injects into the global group.

Conversely, if \(\pi_1(M)\) is finite, its universal cover is a finite cover with \(b_1=0\). Its end must still have nontrivial finite linear monodromy, necessarily of order \(2,3,4\), or \(6\). Thus (20) cannot extend to the global fundamental group. The fiber cycles have finite global images, while a torus rotation survives on end loops that are globally contractible. The argument above finds no contradiction in this configuration.

There is a concrete integral criterion for this extension. A finite subgroup of \(SL(2,\mathbb Z)\) preserving orientation is cyclic of order \(m\in\{1,2,3,4,6\}\). Identify its monodromy with a class \(a\in H^1(\mathcal E;\mathbb Z/m)\). Its obstruction to extension is

\[
\delta a\in H_c^2(M;\mathbb Z/m),
\tag{21}
\]

in the end long exact sequence. Under (19), the coefficient sequence and Poincaré duality give

\[
H_c^2(M;\mathbb Z/m)
\simeq \operatorname{Tor}\bigl(H_c^3(M;\mathbb Z),\mathbb Z/m\bigr)
\simeq \operatorname{Tor}\bigl(H_3(M;\mathbb Z),\mathbb Z/m\bigr).
\tag{22}
\]

Thus absence of \(2\)- and \(3\)-primary torsion in \(H_3(M;\mathbb Z)\) forces monodromy extension, and therefore virtually \(\mathbb Z^2\) fundamental group. Equivalently, it suffices that \(H_4(M;\mathbb F_2)=H_4(M;\mathbb F_3)=0\); (19) identifies these groups with the corresponding torsion terms. Vanishing for modulus four follows from \(0\to\mathbb Z/2\to\mathbb Z/4\to\mathbb Z/2\to0\), and modulus six follows from the Chinese remainder decomposition.

Conversely, a finite-fundamental-group candidate must have \(\delta a\neq0\) for its nonextendible monodromy. Equation (22) then forces nonzero \(2\)- or \(3\)-primary torsion in \(H_3(M;\mathbb Z)\). No such torsion vanishing has been deduced from the primitive real-cohomology hypothesis.

In the virtually \(\mathbb Z^2\) branch, (12) and (14) give more: the fiber image has rank two, so its map from the torsion-free group \(\mathbb Z^2\) has zero kernel. Fiber incompressibility therefore follows from the rank-two conclusion; it was not an input.

For a nonflat primitive bubble with a global parallel volume form, the remaining task is to exclude finite \(\pi_1\), or to extend the finite end monodromy over the core. Either conclusion activates the retained [closed-quotient theorem](primitive-tale-closed-quotient.md). The original \(j=0\) implies integral \(H_c^2=0\); extending monodromy is reduced to the explicit \(2\)- and \(3\)-primary middle-homology obstruction above. No transverse ALE Euler formula is applied without a global splitting or a justified global fibration.

## Thirty-second-batch continuation

The [torsion transport calculation](primitive-tale-torsion-transport.md) identifies the exact exterior divisibility and one-cycle terms in the remaining finite-group obstruction; ambient torsion vanishing alone does not remove them. The [finite quotient comparison](primitive-tale-finite-quotient-model.md) retains the compact-divisor failure of known simply connected TALE examples. The [complex end](primitive-tale-complex-end.md), [Hartogs reduction](primitive-tale-hartogs-reduction.md) and [holomorphic filling theorem](primitive-tale-holomorphic-quotient-filling.md) would exclude the finite alternative once an actual nonlinear holomorphic end fibration is supplied. The [linearized projection](primitive-tale-end-linearization.md) proves only its first-order version.

## Thirty-third-batch continuation

The finite alternative is now excluded under the full quartic TALE, global parallel volume-form and original compact-support-vanishing hypotheses. The [anisotropic complex decay](primitive-tale-complex-block-decay.md) and [analytic end compactification](primitive-tale-end-compactification.md) produce a divisor with normal bundle of degree one in the transverse projective direction. The [exact obstruction system](primitive-tale-end-obstruction-system.md) and [analytic torus shadowing](primitive-tale-analytic-torus-shadowing.md) produce an actual holomorphic elliptic end fibration. The [global cycle-space extension](primitive-tale-global-elliptic-quotient.md) then supplies the proper quotient through the core and forces virtually \(\mathbb Z^2\) fundamental group. Thus the earlier middle-homology torsion alternative is a topological obstruction that the new analytic theorem bypasses; torsion vanishing is not assumed or proved. Arbitrary compact-sequence extraction remains open.
