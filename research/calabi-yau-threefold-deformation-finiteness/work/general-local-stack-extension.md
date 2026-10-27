# Gluing isolated-LCI charts across a singular curve

Continuation: [the compact inertia obstruction](general-crepant-local-inertia-obstruction.md) shows that the local isolated-LCI uniformization hypothesis is not automatic even with a Q-factorial projective canonical target and smooth strict projective crepant source. Its elliptic ruled support excludes selected scalar-plane ancestry; [scalar fiber uniformization](general-scalar-fiber-uniformization.md) treats that more restrictive route.

Date: 2026-10-27. Status: a derived local-to-global stack construction and a precise local-inertia obstruction. The construction needs only finite covers of étale neighborhoods, not one finite cover of the projective threefold, and preserves the ordinary orbifold second-Chern functional. The [noncrepant pushforward theorem](general-stack-conormal-compensation.md#result) uses this stack to prove whole-movable orbifold positivity in the stated smooth-crepant-source setting. Equivariant crepant chambers and a compatible global relative polarization are requirements only for the optional crepant stack resolution discussed below; they are not requirements for the gluing or that positivity theorem. Roots along divisors and finite generic gerbes do not remove the local-cover requirement while retaining the same numerical problem. These deductions await independent mathematical review.

## Result

Let \(Y\) be a normal complex quasi-projective threefold, and let \(S\subset Y\) be finite such that \(U=Y\setminus S\) has quotient singularities. Suppose that, for every \(p\in S\), an étale neighborhood \(U_p\to Y\) admits a finite quasi-étale cover
\[
V_p\longrightarrow U_p
\tag{LS1}
\]
with \(V_p\) normal, smooth away from the finite inverse image of \(p\), and a local complete intersection at that inverse image. Smooth charts are permitted.

Then there is a separated tame Deligne–Mumford stack
\[
c:\mathcal Y\longrightarrow Y
\tag{LS2}
\]
with coarse space \(Y\), trivial generic stabilizer, no codimension-one stabilizer, and only isolated LCI singularities in its étale charts. Its restriction over \(U\) is the canonical smooth stack \(U^{\mathrm{can}}\). The coarse morphism is proper, so \(\mathcal Y\) is proper if \(Y\) is projective.

Conversely, existence of a stack with these properties supplies the local covers (LS1). Thus the stack construction removes the need for a *global* finite isolated-LCI cover; it does not remove the need for the corresponding local covers.

If \(Y\) is Gorenstein and \(K_Y\sim0\), then
\[
\boxed{K_{\mathcal Y}\simeq c^*K_Y,}
\tag{LS3}
\]
and, with the ordinary stack integration convention,
\[
\boxed{
\int_{\mathcal Y}c_2(T_{\mathcal Y}^{\mathrm{vir}})\,c^*D
=\widehat c_2(Y)D
}
\tag{LS4}
\]
for every real Cartier divisor class \(D\). The right side is the usual orbifold Chern functional, not the intrinsic second Chern class of a smooth crepant resolution.

The gluing and identities (LS3)–(LS4) follow from the local covers alone. No smooth projective crepant resolution of \(\mathcal Y\) is asserted or needed for them. The [noncrepant pushforward consequence](#the-noncrepant-pushforward-consequence) also avoids that requirement; the later crepant-resolution section concerns an optional stronger construction.

## Galois closure retains the isolated LCI chart

The useful purity statement is stronger than ordinary purity over a smooth target:
\[
\boxed{
V\text{ has only isolated LCI singularities, }\dim V=3
\Longrightarrow
\text{every finite quasi-étale }W\to V\text{ is étale}.
}
\tag{LS5}
\]
Here \(V\) and \(W\) are normal and of finite type over \(\mathbb C\).

Over \(V_{\mathrm{reg}}\), ordinary purity gives étaleness. At an isolated singular point \(v\), the restriction over the punctured spectrum of \(\mathcal O_{V,v}\) is therefore finite étale. Complete-intersection purity in dimension at least three extends that cover to a finite étale cover of the whole spectrum: see [Stacks Project, Proposition 58.25.3, Tag 0BPD](https://stacks.math.columbia.edu/tag/0BPD). Normality and uniqueness of the finite normalization identify the extension with \(W\to V\). This proves (LS5).

Now take the Galois closure of (LS1). The branch locus is unchanged by Galois closure; this is [Greb–Kebekus–Peternell, Theorem 3.6, especially (3.6.2), in the cited version](https://arxiv.org/pdf/1307.5718v2#page=9). Thus the induced map from the closure to \(V_p\) is finite quasi-étale. By (LS5), it is étale. The closure consequently remains an isolated-LCI threefold and is smooth away from the points over \(p\).

After replacing \(V_p\) by this closure, write
\[
U_p=V_p/G_p,
\qquad
\mathcal Y_p=[V_p/G_p].
\tag{LS6}
\]
This is a harmless Galois replacement for the chart property. It is not a claim that a chosen crepant resolution or a chosen group action on a resolution survives that replacement.

## Étale gluing

Shrink the separated étale neighborhood \(U_p\to Y\) so that its fiber over \(p\) is one point and it misses \(S\setminus\{p\}\). This is possible because the fiber of a quasi-finite separated étale morphism over a closed complex point is finite. The open subscheme \(U\), together with the \(U_p\), is an étale cover of \(Y\).

On \(U_p\setminus\{p\}\), the stack \(\mathcal Y_p\) is smooth. Its coarse map is an isomorphism in codimension one, so it is the canonical stack of \(U_p\setminus\{p\}\). The uniqueness and étale base-change property of the canonical stack are recalled in [Geraschenko–Satriano, *A “bottom up” characterization of smooth Deligne–Mumford stacks*, the background section and Remark 5](https://arxiv.org/pdf/1503.05478#page=2).

For two different marked points, \(U_p\times_YU_q\) lies over \(U\). Both pulled-back stacks are therefore canonically identified there. For a self-overlap, the diagonal
\[
U_p\longrightarrow U_p\times_YU_p
\]
is both open and closed because \(U_p\to Y\) is separated and étale. It is the only component meeting the point over \(p\); its complementary part lies over \(U\). Use the identity on the diagonal part and the canonical-stack identification on the complementary part.

On triple overlaps the identifications agree: over a marked point they are identities, and elsewhere they are the canonical identifications. Their coherence is unique. Indeed, an automorphism of an identification is trivial on the dense locus with trivial stabilizer and hence trivial on these normal separated quotient stacks.

This produces effective étale descent data. One can see effectivity directly: choose étale scheme atlases of the local stacks, form their arrow spaces with the overlap identifications above, and glue those arrow spaces along the indicated open parts. They form an étale groupoid in algebraic spaces, whose quotient is \(\mathcal Y\). The resulting stack has the prescribed local quotient charts. Separatedness, tameness, the LCI property, and properness of its coarse morphism follow étale-locally from those finite quotient charts.

The construction does not require a finite étale atlas of \(\mathcal Y\) by one scheme. It is compatible with failure of global developability of the canonical stack on \(U\).

For the converse, use the finite local quotient presentation of a tame DM stack over an étale neighborhood of its coarse space, supplied by [Abramovich–Olsson–Vistoli, *Tame stacks in positive characteristic*, Theorem 3.2](https://www.numdam.org/article/AIF_2008__58_4_1057_0.pdf). An étale chart \(V_p\) is LCI and smooth away from the marked finite set. Since the coarse stack is canonical over \(U\) and has no divisorial inertia, \(V_p\to U_p\) is finite quasi-étale. Thus (LS1) is necessary as well as sufficient.

## Canonical class and the numerical invariant

The dualizing sheaf of \(\mathcal Y\) is invertible because its charts are LCI. Away from codimension two the coarse map is an isomorphism. Hence \(\omega_{\mathcal Y}\) and \(c^*\omega_Y\) agree there. Both are reflexive line bundles on a normal stack, so their identification extends, proving (LS3). Equivalently, on each finite quotient chart, the pullback of a nowhere-zero canonical form on \(Y\) is invariant under \(G_p\).

The virtual tangent complex has rank three. Its second Chern class agrees with the ordinary tangent second Chern class on the smooth stack \(\mathcal Y|_U\). To pair it with a Cartier divisor, first use a general sufficiently ample surface on \(Y\). It avoids \(S\), and its stack inverse image lies in \(\mathcal Y|_U\). The resulting integral is exactly the surface definition of the ordinary orbifold second Chern functional. Linearity gives (LS4) for all real Cartier classes.

In particular, a conormal or symmetric-tensor calculation performed on \(\mathcal Y\) must target \(\widehat c_2(Y)\). If \(Y\) has a smooth crepant resolution, the intrinsic functional is recovered only after restoring
\[
c_Y(D)=\widehat c_2(Y)D+
\sum_\Gamma\left(r_\Gamma+1-\frac1{|G_\Gamma|}\right)D\Gamma.
\tag{LS7}
\]
The stack construction does not erase this correction.

## A local-inertia obstruction

At a marked klt germ \((Y,p)\), let \(\Pi_p\) be the regional fundamental group: the fundamental group of the smooth locus in a sufficiently small representative. It is finite by [Braun, *The local fundamental group of a Kawamata log terminal singularity is finite*, Theorem 1](https://arxiv.org/pdf/2004.00522#page=2). The algebraic formulation uses its finite étale counterpart.

For a quotient point \(q\ne p\) in that representative, its local group \(G_q\) has a map, well defined up to conjugacy,
\[
\iota_q:G_q\longrightarrow\Pi_p.
\tag{LS8}
\]
The normalization of the regional universal cover has local quotient group
\[
\ker\iota_q
\tag{LS9}
\]
above \(q\). This follows by restricting the covering to a quotient chart and using the subgroup description of covers of its smooth locus.

Consequently, if any \(\iota_q\) has a nontrivial kernel, no finite quasi-étale local cover can be smooth above \(q\). Such a kernel obstructs (LS1). Passing to a larger global cover cannot repair it: every local cover factors through the same regional covering problem.

Conversely, if every map (LS8) is injective, the regional universal quasi-étale cover is smooth away from the points above \(p\). One still has to show that those isolated singularities are LCI. Thus the local hypothesis has two separate parts:

* Every punctured quotient stabilizer survives in the regional group.
* The remaining isolated germ of the universal local cover is LCI.

If an isolated-LCI local cover already exists, (LS5) shows that further finite quasi-étale covers of it are étale. Therefore its local Galois closure does not introduce a new singularity type. In the algebraic formulation, finite covers over the strict henselization, their finite group actions, and their LCI and smoothness conditions descend after choosing an étale neighborhood. No injectivity of local stabilizers into the fundamental group of the whole projective \(Y\) is required for (LS2).

This is the precise difference between the present stack construction and the [global finite-cover criterion](general-mixed-conormal-compensation.md#proof-of-the-finite-cover-extension).

## The noncrepant pushforward consequence

Assume in addition that \(Y\) is projective canonical, \(K_Y\sim0\), and \(Y\) admits a smooth strict projective crepant resolution. Under the local-cover hypothesis (LS1), the [companion compensation theorem](general-stack-conormal-compensation.md#result) proves
\[
\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).
\]
It requires neither a smooth crepant resolution of a local cover nor an equivariant crepant chamber or a compatible polarization on such resolutions. The intrinsic conclusion retains the curve correction (LS7). General mixed equality-to-nef is not asserted by that theorem.

The [construction in the companion note](general-stack-conormal-compensation.md#the-stack-and-the-prepared-smooth-source) first prepares the original smooth source \(f:X\to Y\) relatively over \(Y\). It then normalizes the dominant component of \(X\times_Y\mathcal Y\) and takes a projective smooth stack resolution \(\mathcal W\) of that normalization. This resolution may have divisorial stabilizers and need not be crepant. The normalized odd Riemann–Roch comparison allows its nontrivial canonical class: the relevant additional terms have order at most \(m^3\), below the quartic bulk coefficient. Effective pushforward and hull defects over points have the favorable negative-part sign, while the horizontal quotient-chart coefficients have quadratic growth.

Thus the ordinary smooth crepant source assumed for \(Y\), together with the unconditional gluing result above, supplies the geometry used by the positivity proof. The optional conditions in the next section are not invoked.

## Crepant resolution and relative polarization

This section records a stronger, optional construction. Its extra conditions concern a crepant smooth stack resolution of \(\mathcal Y\); they do not restrict the gluing theorem or the noncrepant pushforward consequence above.

Suppose that the Galois charts in (LS6) have actual \(G_p\)-equivariant smooth projective crepant resolutions
\[
h_p:\widetilde V_p\longrightarrow V_p.
\tag{LS10}
\]
These morphisms are isomorphisms away from the isolated singular points. The quotient-stack morphisms
\[
[\widetilde V_p/G_p]\longrightarrow[V_p/G_p]
\]
are representable. They glue with the identity over \(U^{\mathrm{can}}\) to a smooth proper DM stack and a representable proper crepant morphism
\[
h:\mathcal Z\longrightarrow\mathcal Y.
\tag{LS11}
\]

There are two substantive additional conditions here.

First, existence of an ordinary smooth projective crepant resolution of \(V_p\) does not say that \(G_p\) acts on one. The group acts on the marked relative crepant models and their nef chambers. An equivariant projective smooth model requires a fixed smooth chamber. Conversely, if a smooth projective crepant model has a nef chamber preserved by \(G_p\), then each induced birational map preserves its relative ample cone and extends to an automorphism of that model. Tensoring the translates of a relatively ample line bundle gives a relatively ample \(G_p\)-linearized bundle. This yields (LS10). A group-invariant point on the boundary of several chambers is insufficient.

This distinction also applies to relative nef preparation of a marked movable class. Its invariance under \(G_p\) does not itself prove that a smooth \(G_p\)-equivariant nef model exists. One must exhibit a preserved chamber containing that class, or supply an equivariant preparation theorem with exactly that conclusion.

Second, local projectivity in (LS10) does not by itself establish global projectivity of (LS11). The precise sufficient and necessary condition is a line bundle \(\mathcal L\) on the glued \(\mathcal Z\) whose restriction to every geometric exceptional fiber is ample:
\[
\mathcal L|_{h^{-1}(y)}\text{ is ample for all }y\in\mathcal Y.
\tag{LS12}
\]
For a proper morphism this is the relative-ampleness criterion, checked on an étale atlas; see [Stacks Project, Lemma 30.21.3, Tag 0D2M](https://stacks.math.columbia.edu/tag/0D2M). Since \(h\) is an isomorphism away from finitely many stack points, only those exceptional fibers impose conditions. In numerical terms, the image of the global Picard group must meet the product of the local relative ample cones. Separate local ample line bundles need not lie in that image.

If (LS12) holds, \(h\) is projective. When \(Y\) is projective, the coarse space \(Z\) of \(\mathcal Z\) is projective as well: a sufficiently divisible power of a suitable ample line bundle descends across the finite stabilizers.

Under \(K_Y\sim0\), the smooth stack \(\mathcal Z\) has no divisorial stabilizer. Indeed, (LS3) and crepancy identify its canonical bundle with a pullback from \(Y\), so every stabilizer has determinant one on the tangent space. A nontrivial pseudoreflection would have nontrivial determinant. Thus \(\mathcal Z\) is the canonical smooth stack of its quotient coarse space \(Z\).

Neither (LS10) nor (LS12) follows by normalizing the pullback of an arbitrary smooth crepant resolution of \(Y\). That normalization can ramify along exceptional divisors, and a finite quasi-étale cover of the target need not admit any smooth projective crepant resolution. The [existing ascent obstruction](general-quasietale-cotangent-fiber.md#failure-of-crepant-resolution-ascent) remains applicable.

## Why a root or gerbe does not bypass the local condition

A finite banded gerbe over a stack has the same étale-local singularity types as that stack. In a quotient presentation, an ineffective subgroup acts trivially on the chart; removing it retains the same chart and the same coarse space. Hence allowing finite generic stabilizers cannot produce an isolated-LCI atlas when no finite quasi-étale isolated-LCI local cover exists. It only changes the ineffective group attached to the chart.

For a gerbe \(\rho:\mathcal G\to\mathcal Y\) of constant generic order \(e\), the tangent complex pulls back and integration scales:
\[
T_{\mathcal G}^{\mathrm{vir}}=\rho^*T_{\mathcal Y}^{\mathrm{vir}},
\qquad
\int_{\mathcal G}c_2(T_{\mathcal G}^{\mathrm{vir}})\rho^*c^*D
=\frac1e\widehat c_2(Y)D.
\tag{LS13}
\]
Multiplying by \(e\) recovers the original invariant; it provides no new local uniformization.

Roots along actual divisors change the problem more substantially. Let \(\rho:\mathcal R\to\mathcal Y\) be the root stack of order \(r>1\) along a nonzero effective Cartier divisor \(B\). The local chart is the cyclic root equation \(t^r=s_B\), as in [Cadman, *Using stacks to impose tangency conditions on curves*, §3](https://arxiv.org/pdf/math/0312349v1#page=5). Put \(a=1-1/r\). The virtual tangent class, or the ordinary tangent class when smooth, gives
\[
c(T_{\mathcal R}^{\mathrm{vir}})
=\rho^*c(T_{\mathcal Y}^{\mathrm{vir}})
\frac{1+\rho^*B/r}{1+\rho^*B}.
\tag{LS14}
\]
In particular,
\[
K_{\mathcal R}=\rho^*(K_{\mathcal Y}+aB),
\tag{LS15}
\]
\[
c_2(T_{\mathcal R}^{\mathrm{vir}})
=\rho^*\bigl(c_2(T_{\mathcal Y}^{\mathrm{vir}})
-a\,c_1(T_{\mathcal Y}^{\mathrm{vir}})B+aB^2\bigr).
\tag{LS16}
\]
When \(Y\) is projective and \(K_Y\sim0\), the nonzero effective boundary in (LS15) has positive intersection with the square of a pulled-back ample class. Thus a nontrivial divisorial root cannot preserve numerical triviality of the canonical class. Equation (LS16) also displays the change in the untwisted Chern functional. A construction called a root along a non-Cartier Weil divisor, if it has no divisorial inertia and retains isolated-LCI charts, must still satisfy the necessary local-cover condition of the result.

Local isolated-LCI covers suffice for the stack gluing. In the smooth-crepant-source setting stated above, they also suffice for [whole-movable orbifold positivity](general-stack-conormal-compensation.md#result), via noncrepant resolution and pushforward. Equivariant fixed chambers and a global relative polarization belong only to the optional crepant stack-resolution route. The local-inertia and isolated-LCI conditions remain substantive; adding a finite gerbe or an effective root boundary does not replace them while preserving the original invariant.
