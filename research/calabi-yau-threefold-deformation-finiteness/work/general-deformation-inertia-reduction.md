# Deformation transport and inertia reduction

Date: 2026-10-25. Status: a deformation-transport lemma, a genus bound on singular curves, and a finite-cover description of the flat-coefficient endpoint. These are new deductions awaiting independent review. The general canonical selector and unrestricted deformation finiteness remain unresolved.

Continuation: [branched period and enhancement reduction](general-branched-period-reduction.md) extends the period argument to exceptional-component covers under the same full-null-free Chern-null hypotheses, and gives rational normalization bases at a very general deformation of the contraction. In the separate all-zero quotient branch with elliptic singular-curve normalizations, it reaches a smooth Euler-zero target even when enhancements are initially present. Marked rational inertia and the smooth Euler-zero selector remain unresolved.

## Setup and result

Let
\[
q:X\longrightarrow Y
\tag{DI1}
\]
be a projective crepant morphism from a smooth strict projective Calabi–Yau threefold to a normal Gorenstein canonical threefold. Let \(\beta\ne0\) be nef on \(Y\), set \(\alpha=q^*\beta\), and assume
\[
c_2(X)\alpha=0,
\qquad
Y\text{ has no fully }\beta\text{-null prime divisor}.
\tag{DI2}
\]
Here fully null means numerical triviality on a resolution of the normalization of the prime. Let \(W\) be the minimal rational linear envelope of \(\beta\). We consider either
\[
\nu(\beta)=2,
\tag{DI3a}
\]
or
\[
\nu(\beta)=1,\qquad
\mathbb R_{>0}\beta\text{ irrational},\qquad W^3=0.
\tag{DI3b}
\]

The [equidimensional Chern-cover theorem](general-equidimensional-chern-cover.md#local-defect-becomes-a-global-exclusion), combined with the earlier local-defect selectors, excludes an isolated singular hypersurface point on a target satisfying (DI2) and either (DI3a) or (DI3b). The numerical-dimension-two exclusion uses the growing hypersurface defect and does not require \(W^3=0\).

**Theorem.** Under these assumptions, the normalization of every irreducible curve component of \(\operatorname{Sing}Y\) has genus at most one.

The statement allows diagram monodromy, finite transverse-type enhancements and intersections with other singular branches. It requires neither quotient singularities everywhere, a global double-cover presentation nor Picard number one. The proof works on the open part where the transverse singularity is a fixed Du Val type, and chooses the relevant zeros away from its finite complement. A separate smoothing consequence below is restricted to closed uniform ADE components without enhancements.

The proof transports the full-null-free condition through an actual deformation of the smooth source. It therefore avoids a possible failure of a weaker argument in which new nodes are subsequently swallowed by a second full-null contraction.

## Transport through a projective deformation

Choose an ample Cartier divisor \(H\) on \(Y\), and put \(L=q^*H\). Let \(\mathcal X\to\Delta\) be a sufficiently small smooth projective deformation of \(X=X_0\), over a disk. Parallel transport identifies the degree-two lattices. Since \(h^1(\mathcal O_X)=h^2(\mathcal O_X)=0\), every integral divisor class extends locally, and all these classes remain of type \((1,1)\). Denote the transported classes by \(\alpha_t,L_t\).

After shrinking the disk, the extension of \(L\) is relatively semiample and fiberwise big. Indeed, a sufficiently large multiple of \(L\) is free on \(X\), and nef-and-big vanishing gives
\[
H^i(X,mL)=0\qquad(i>0,\ m>0).
\tag{DI4}
\]
Cohomology and base change extend its sections, and global generation is open. The complete section algebra, or the Stein factorization of a sufficiently divisible multiple, therefore supplies projective birational contractions
\[
q_t:X_t\longrightarrow Y_t,
\qquad L_t=q_t^*H_t,
\tag{DI5}
\]
with \(H_t\) ample and \(Y_t\) normal. They have connected fibers. Relative vanishing gives rational singularities on \(Y_t\), and \(\omega_{X_t}\simeq\mathcal O_{X_t}\) gives \(\omega_{Y_t}\simeq\mathcal O_{Y_t}\). Thus each \(Y_t\) is Gorenstein canonical and \(q_t\) is crepant. A central ample class on \(X\) also extends amply, so the deformation can be taken projective even when its direction was initially chosen in the unobstructed complex deformation space.

**Transport lemma.** For very general sufficiently small \(t\), there is a nef real class \(\beta_t\) on \(Y_t\) such that
\[
q_t^*\beta_t=\alpha_t,
\qquad c_{Y_t}(\beta_t)=0,
\qquad Y_t\text{ has no fully }\beta_t\text{-null prime}.
\tag{DI6}
\]
Numerical dimension is unchanged. The pullbacks of the minimal rational envelopes identify with the fixed envelope of \(\alpha\) inside \(N^1(X)_{\mathbb R}\); in particular irrationality and the identity \(W^3=0\), when imposed, are preserved.

**Proof.** Use the countably many irreducible components of the relative Hilbert scheme of curves and divisors of \(\mathcal X/\Delta\). Each component is proper over the disk. Avoid the proper images of components that do not dominate it. A curve or prime divisor on such a very general fiber consequently has an effective central specialization with the same transported numerical class. This specialization statement is also obtainable from the proper relative cycle space.

For an irreducible curve \(B_t\subset X_t\), let \(B_0\) be its effective specialized one-cycle. Then
\[
\alpha_t B_t=\alpha B_0\ge0.
\tag{DI7}
\]
Thus \(\alpha_t\) is nef. If \(q_t\) contracts \(B_t\), then \(L_tB_t=0\), so \(LB_0=0\). Nefness of \(L\) makes every component of \(B_0\) a \(q\)-contracted curve. Since \(\alpha=q^*\beta\), it follows that
\[
\alpha_tB_t=0
\qquad\text{for every }q_t\text{-contracted curve}.
\tag{DI8}
\]

This is actual numerical descent. The subspace of \(N^1(X_t)_{\mathbb R}\) cut out by the integral curve equations in (DI8) is rational. Choose a rational basis and integral multiples represented by line bundles. Each such line bundle is numerically trivial relative to \(q_t\), hence descends to \(Y_t\). One may use the rank-one case of [Greb–Kebekus–Peternell–Taji, Theorem 5.1](https://arxiv.org/pdf/1711.08159#page=14), whose hypotheses are a projective birational morphism to a klt space and relative numerical flatness. Taking real linear combinations proves \(\alpha_t=q_t^*\beta_t\). Pullback detects nefness, so \(\beta_t\) is nef.

Let \(A_t\) be the extension of a fixed ample class \(A=A_0\) on the source. Suppose \(P_t\subset Y_t\) were a fully \(\beta_t\)-null prime, and let \(D_t\subset X_t\) be its strict transform. Its effective central specialization has the form
\[
D_0=\sum_j a_jD_j,\qquad a_j>0.
\]
Full nullity and constancy of intersection numbers imply
\[
0=\alpha_tA_tD_t
=\alpha A D_0
=\sum_j a_j\alpha A D_j.
\tag{DI9}
\]
Every summand is nonnegative. On a normalization resolution of \(D_j\), a nef class with zero intersection against the pulled-back ample class is numerically trivial, by the surface Hodge index theorem. Hence every \(D_j\) is fully \(\alpha\)-null. If \(D_j\) were not \(q\)-exceptional, its image would be a fully \(\beta\)-null prime on \(Y\), contrary to (DI2). Therefore every \(D_j\) is \(q\)-exceptional and
\[
L^2D_0=0.
\tag{DI10}
\]
Transport gives \(L_t^2D_t=0\). But \(D_t\) maps birationally onto the divisor \(P_t\), so
\[
L_t^2D_t=H_t^2P_t>0,
\tag{DI11}
\]
a contradiction. Thus no such prime exists on \(Y_t\).

Finally, the intrinsic Chern functional is defined by the smooth crepant source, so
\[
c_{Y_t}(\beta_t)=c_2(X_t)\alpha_t=c_2(X)\alpha=0.
\tag{DI12}
\]
The cubic and all mixed intersections are constant under parallel transport. Rational pullback is injective on numerical divisor spaces. Since each \(\alpha_t\) descends and its minimal rational envelope is a rational subspace, this envelope descends as well. These facts prove the remaining assertions. \(\square\)

In case (DI3a), the established incidence argument supplies an ample restriction to a general sufficiently ample surface on \(Y_t\), from the absence of a fully null prime. In case (DI3b), the square-zero selector instead uses its established open cone of auxiliary surface-ample classes. Thus the local-defect exclusion applies to these new targets with exactly its previous hypotheses.

## The transverse-A1 construction

Write \(j:E\hookrightarrow X\) and \(p:E\to C\). Adjunction gives \(N_{E/X}\simeq K_E\). Contraction with a volume form identifies the first-order map controlling persistence of \(E\) with
\[
H^1(T_X)\longrightarrow H^1(K_E)
\simeq H^0(K_C).
\tag{DI13}
\]
This map is surjective. Indeed, on \(H^1(C,\mathbb C)\), the self-intersection identity is
\[
p_*j^*j_*p^*=-2\,\mathrm{id}.
\tag{DI14}
\]
The coefficient is the degree of \(K_E\) on a ruling fiber. Taking the \(H^{1,0}\) component supplies a right inverse to (DI13), up to that nonzero scalar. No global quotient presentation is used.

For this preliminary case, assume that \(C\) is a closed smooth constant-transverse-\(A_1\) component and \(E\to C\) is a smooth \(\mathbb P^1\)-bundle. For \(g(C)\ge2\), choose a canonical form on \(C\) with simple zeros and lift it by (DI13). Bogomolov–Tian–Todorov integrates the chosen direction. In the local deformation of the resolved transverse \(A_1\) family, the simple zeros leave exactly
\[
2g(C)-2
\tag{DI15}
\]
disjoint reduced \((-1,-1)\)-curves in place of the ruled divisor. Their contractions are ordinary double points. The relevant local ruled-surface calculation is used in [Grzelakowski, Theorem 2.6 and the proof of Proposition 2.7](https://arxiv.org/pdf/2010.13866#page=18); the latter explicitly distinguishes smooth ruled surfaces from double-fiber cases that can give worse singularities. The cited global proposition assumes a primitive contraction. Here (DI13)–(DI14) provide the needed global deformation direction directly, and (DI4)–(DI5) extend the given contraction; only the local calculation is being used from that proposition.

Because \(C\) is a closed connected singular component, these local curves and nodes are separated from every other original exceptional component. The contraction near them is the local small contraction just described. Taking a very general small parameter ensures that the transport lemma holds at the same time. Thus \(Y_t\) contains an ordinary double point and satisfies (DI2) with the same branch of (DI3), a contradiction. The following argument extends this construction to the general singular-curve normalization.

## Cartan–Gysin transport across a finite bad set

Let \(C\) normalize an irreducible singular curve. Remove a finite subset \(F\subset C\) so that the transverse singularity over \(C^\circ=C\setminus F\) has a fixed ADE diagram \(\Delta\), and \(q\) is its simultaneous minimal resolution locally over \(C^\circ\). This description is available because a canonical threefold has Du Val transverse surface singularities at the generic point of a singular curve. Include every branch intersection and transverse-type enhancement in \(F\).

For each monodromy orbit \(O_i\) of Dynkin nodes, resolve the corresponding exceptional divisor and its map to \(C\). Its Stein factorization has the form
\[
\nu_i:Z_i\longrightarrow X,
\qquad p_i:Z_i\longrightarrow C_i,
\qquad \pi_i:C_i\longrightarrow C,
\tag{DI30}
\]
where \(Z_i\) is a smooth projective surface, \(C_i\) is a smooth curve, \(\pi_i\) is finite and étale over \(C^\circ\), and \(p_i\) has general fiber \(\mathbb P^1\). Singular fibers and modifications over \(F\) are allowed. Define
\[
J_i(a)=\nu_{i*}p_i^*\pi_i^*a,
\qquad R_i(\xi)=p_{i*}\nu_i^*\xi.
\tag{DI31}
\]
These are maps \(H^1(C)\to H^3(X)\) and \(H^3(X)\to H^1(C_i)\), with the corresponding Hodge shifts.

After trivializing the diagram over an étale chart of \(C^\circ\), the intersection calculation is
\[
R_iJ_j(a)=b_{ij}\pi_i^*a,
\qquad
b_{ij}=\sum_{b\in O_j}(E_a\cdot E_b),\quad a\in O_i.
\tag{DI32}
\]
The value is independent of the representative \(a\). More explicitly, the composite of Gysin, restriction and fiber integration is an algebraic degree-zero correspondence on \(C_j\times C_i\). Away from \(F\), it is the ADE incidence correspondence. Any additional refined-intersection or excess component maps into the finite set \(\pi_j^{-1}(F)\times\pi_i^{-1}(F)\); its one-dimensional correspondence pushforward is zero, so it acts trivially on \(H^1\). Thus (DI32) holds on the compact curves as written. Ramification and extra vertical blowups do not alter this common-base identity.

The matrix \(B=(b_{ij})\) is the negative ADE Cartan operator restricted to vectors constant on each diagram-monodromy orbit. That subspace is preserved by the symmetric definite Cartan operator, so \(B\) is invertible. This includes an adjacent \(A_{2n}\) orbit: the normalization correspondence counts both branches and their \(+1\) intersection, in addition to the usual diagonal \(-2\). Treating the nonnormal exceptional image as an embedded smooth ruled divisor would omit this term.

On Hodge pieces, (DI32) consequently realizes every tuple of common-base canonical forms as the restrictions of a global element of \(H^{2,1}(X)\). In particular, for any \(\omega\in H^0(K_C)\), there is a Kodaira–Spencer class \(\kappa\in H^1(T_X)\) whose simple-root period derivatives all equal the local coefficient of \(\omega\). Equivalently, its Cartan-valued period derivative is
\[
\phi=\omega\otimes\rho^\vee,
\tag{DI33}
\]
where \(\rho^\vee\) is the sum of the fundamental coweights. It is diagram-invariant and regular: every root evaluates nontrivially on it. Only these common-base directions are needed; no surjectivity claim for arbitrary anti-invariant forms on the branched covers \(C_i\) is required.

Assume \(g(C)\ge2\). Choose \(\omega\) with simple zeros disjoint from \(F\), using the basepoint-free canonical system, and integrate \(\kappa\) by Bogomolov–Tian–Todorov. Extend the actual contraction using (DI4)–(DI5). Near any chosen zero, a local coordinate \(z\) on \(C^\circ\) lifts through the deformed contracted space on a sufficiently small Stein representative. Its pullback to the smooth source remains a submersion near the compact exceptional fiber. Its slices therefore form an actual family of resolved ADE surfaces.

The local universal simultaneous-resolution chart has a Cartan-valued period map \(b(z,t)\), with root hyperplanes exactly detecting exceptional curves; this is the surface statement in [Szendrői, Proposition 2.5(i), (ii), (v)](https://people.maths.ox.ac.uk/szendroi/br_crelle.pdf#page=5). The first-order identification can also be read directly from the volume form. Write \(\Omega_X=dz\wedge\Omega_2\) and integrate \(\Omega_2\) over a transported root cycle. Differentiation of these periods gives
\[
(\partial_t b_a|_{t=0})\,dz
=p_*\nu^*(\kappa\mathbin{\lrcorner}\Omega_X),
\qquad
b(z,t)=t\phi(z)+O(t^2).
\tag{DI34}
\]
Any derivative of the normalization of the volume form multiplies a zero central period and has no effect on this formula.

For every root \(a\), the function \(a(b(z,t))/t\) has a simple zero at \(t=0\), because \(a(\rho^\vee)\ne0\). The implicit-function theorem preserves a nearby zero for \(t\ne0\). There are only finitely many such root zeros in the chosen neighborhood; away from them the surface fibers have no exceptional curve. Thus the actual nearby contraction has a nonempty finite singular set there. Locally its target is a pullback of the ADE surface hypersurface deformation, so these are isolated hypersurface singularities. Several root zeros may coincide; an ordinary double point is unnecessary for the existing selector.

Take a very general small nonzero parameter. The transport lemma preserves (DI2) and the chosen branch of (DI3), while the local period calculation supplies an isolated singular hypersurface point. The positive-defect exclusion gives a contradiction. This proves the genus bound. \(\square\)

This proof uses the local ADE surface deformation theorem. It does not assume that an arbitrarily prescribed global cameral deformation of a neighborhood is induced by a projective deformation of \(X\): the actual global deformation is obtained from the explicit Cartan–Gysin class and unobstructedness.

## Reduction of the uniform-ADE all-zero branch

Assume now that the entire singular locus of \(Y\) is a disjoint union of closed smooth curves \(C_i\), each with constant transverse ADE type and with no isolated enhancement. Diagram monodromy is allowed. In particular \(Y\) has quotient singularities. Assume also that every tangent-representation Euler index on the canonical orbifold \(\mathcal Y\) vanishes.

The established [finite representation-index criterion](general-representation-orbifold-selection.md#a-finite-test-for-every-representation) gives zero weighted Euler coefficient at every nonidentity trace. Each inertia curve is an unmarked finite étale cover of one \(C_i\), with a positive inverse-stabilizer weight. The genus bound gives \(g(C_i)\le1\), so every contribution is nonnegative. A rational component contributes positively to at least one trace, and hence is impossible. Thus every \(C_i\) is elliptic. In the transverse-\(A_1\) special case, the entire calculation is the single equation
\[
\mu_{-1}=\frac12\sum_i e(C_i)=\sum_i(1-g(C_i))=0.
\tag{DI16}
\]
This removes cancellation between rational and higher-genus components in the stated uniform branch.

For disjoint \(A_1\) components, the Gysin maps satisfy
\[
p_{i*}j_i^*j_{j*}p_j^*=-2\delta_{ij}\,\mathrm{id}.
\tag{DI17}
\]
For general ADE components, use the invertible Cartan block from (DI32) on each component. The blocks for different \(C_i\) do not interact. Choose a nonzero canonical form on every elliptic curve and the regular invariant vector \(\rho^\vee\) in each block. Their root-period derivatives have no zeros. Compactness and (DI34) then show that, for small nonzero parameters, no root period vanishes anywhere along these components. Thus the local deformation leaves no exceptional curve. The contraction is already an isomorphism away from their neighborhoods. Consequently,
\[
q_t:X_t\xrightarrow{\sim}Y_t.
\tag{DI18}
\]
The transport lemma now gives a smooth representative in the same smooth projective deformation class as \(X\), with a nef Chern-zero class having no fully null prime. This is an ambient deformation argument; it does not require the original singular elliptic curve to move inside the fixed target.

The smooth representative also has Euler number zero. Write \(G_i\subset\mathrm{SL}_2\) for the generic transverse group and \(r_i\) for its ADE rank. The identity-trace condition is
\[
\mu_3=e(Y_{\mathrm{reg}})+\sum_i\frac{e(C_i)}{|G_i|}=0,
\tag{DI19}
\]
whereas constructible Euler additivity on the crepant resolution gives
\[
e(X)=e(Y_{\mathrm{reg}})+\sum_i(r_i+1)e(C_i).
\tag{DI20}
\]
The exceptional fiber is an ADE tree with Euler number \(r_i+1\); diagram monodromy does not change this constructible Euler calculation. All \(e(C_i)\) vanish, so \(e(X_t)=e(X)=0\). Thus this entire uniform-ADE all-zero branch reaches the existing smooth, Euler-zero, prime-free residual. It does not by itself select a rational nef class there.

## A finite universal cover for flat coefficients

This section separately assumes that \(Y\) has quotient singularities and \(\widetilde q(Y)=0\). No claim that all canonical threefolds have quotient singularities is made. Let \(\mathcal Y\) be its smooth canonical orbifold.

**Proposition.** The group
\[
\Gamma=\pi_1(Y_{\mathrm{reg}})=\pi_1^{\mathrm{orb}}(\mathcal Y)
\tag{DI21}
\]
is finite. Consequently there is one finite universal orbifold cover
\[
p:\mathcal U\longrightarrow\mathcal Y,
\qquad \operatorname{Deck}(p)=\Gamma,
\tag{DI22}
\]
which trivializes every flat bundle on \(\mathcal Y\).

The equality in (DI21) follows by removing the stabilizer locus, which has complex codimension at least two, from the orbifold charts. The orbifold is compact Kähler with zero first Chern class. The orbifold Ricci-flat and splitting theorems make its fundamental group virtually abelian; see [Campana–Claudon, Theorems 4.2–4.5](https://arxiv.org/pdf/1107.0168#page=8). On the other hand, [Greb–Guenancia–Kebekus, Corollary 13.10.3](https://arxiv.org/pdf/1704.01408#page=48) says that, when augmented irregularity is zero, an infinite \(\pi_1(Y_{\mathrm{reg}})\) cannot have weakly polynomial growth. The two statements imply finiteness. The coarse map \(U\to Y\) is finite quasi-étale and projective.

For an algebraic \(\mathrm{SL}_3\)-representation \(R\), define the equivariant Euler class
\[
V_R=\sum_i(-1)^i
[H^i(\mathcal U,R(T_{\mathcal U}))]
\in R(\Gamma).
\tag{DI23}
\]
Every flat bundle \(F_\rho\) corresponds to a representation \(\rho\) of this finite group. Descent and exactness of finite-group invariants give
\[
\chi(\mathcal Y,R(T_{\mathcal Y})\otimes F_\rho)
=\dim(V_R\otimes\rho)^\Gamma.
\tag{DI24}
\]
The expression on the right is interpreted additively for a virtual representation. Since irreducible characters form a basis,
\[
\boxed{
\chi(\mathcal Y,R(T_{\mathcal Y})\otimes F)=0
\text{ for every flat }F
\quad\Longleftrightarrow\quad V_R=0.
}
\tag{DI25}
\]
Only finitely many coefficient representations need to be tested for each fixed \(R\).

Under (DI2), (DI3a), and \(W^3=0\), a nonzero index in (DI24) gives the rational nef span by the [finite-flat selector](general-holonomy-inertia-selection.md#a-finite-flat-index-refinement). The equidimensional Chern-cover theorem then contradicts \(\widetilde q(Y)=0\). Hence the current quotient residual necessarily satisfies
\[
V_R=0\qquad\text{for every }R.
\tag{DI26}
\]
This also holds in branch (DI3b). There, use fixed-sheaf vanishing on the nonempty open cone of auxiliary surface-ample classes in \(W\), as in the [square-zero fixed-index argument](general-square-zero-null-contraction.md), in place of vanishing along the square-zero ray itself. Quotient covariant sheaves with flat coefficients are maximal Cohen–Macaulay; duality gives opposite constant Euler indices. Their twist polynomial is constant on \(W\), and trivialization on (DI22) supplies the same tensor-section obstruction. A nonzero index would again yield the prohibited rational nef span. This argument does not require a chosen smooth crepant resolution of the covering coarse space \(U\).

For a nontrivial irreducible \(R\), full restricted \(\mathrm{SU}_3\) holonomy and the Bochner principle give \(H^0=H^3=0\). Thus (DI26) says
\[
H^1(\mathcal U,R(T_{\mathcal U}))
\simeq H^2(\mathcal U,R(T_{\mathcal U}))
\quad\text{as }\Gamma\text{-representations}.
\tag{DI27}
\]
For \(R\) the standard representation, the invariant volume form and equivariant hard Lefschetz identify this with
\[
H^{2,1}(\mathcal U)\simeq H^{1,1}(\mathcal U)
\quad\text{as }\Gamma\text{-representations}.
\tag{DI28}
\]

The cover in (DI22) can remain singular as a coarse space: local stabilizers need not inject into the global orbifold fundamental group. Consequently finite flat coefficients see only the images of local stabilizers in \(\Gamma\), not their local-to-global kernels. More generally, on a maximally quasi-étale cover every flat bundle extends over the coarse space, by [Greb–Kebekus–Peternell, Theorems 1.4 and 1.13](https://arxiv.org/pdf/1307.5718v2#page=3). Its local stabilizer actions are then trivial, and orbifold Riemann–Roch gives
\[
\chi(R(T)\otimes F)=\operatorname{rank}(F)\,\chi(R(T)).
\tag{DI29}
\]
Thus enlarging the coefficient category from finite monodromy to arbitrary flat monodromy supplies no additional test in this quotient residual.

## Remaining geometry

The new transport lemma removes the full-null-divisor obstruction to applying a local-defect exclusion after a smooth source deformation. The Cartan–Gysin and local-period construction bounds the normalized genus of every singular curve by one. The uniform-ADE all-zero configuration reaches a smooth Euler-zero target in the same smooth deformation class.

The genus bound allows intersecting branches and stabilizer enhancements, but it does not remove hyperbolic inertia arising from markings on a coarse rational or elliptic curve. In the all-zero quotient case, the preceding [inertia restriction](general-holonomy-inertia-selection.md#inertia-curve-restriction) says that higher-order sectors have no markings and that generic transverse D/E curves have no jump point. The still-possible negative Euler terms are therefore concentrated in marked involution sectors on coarse curves of genus zero or one. A complete exclusion needs another global deformation direction or a different use of the nef geometry there.

The finite-cover result identifies the exact flat-index endpoint: a finite global group and zero equivariant Euler class for every tangent representation. Such virtual cohomology cancellation does not force a holomorphic tensor or positive augmented irregularity. The remaining selection mechanism must use additional nef geometry or deformation geometry, including the smooth Euler-zero prime-free case.
