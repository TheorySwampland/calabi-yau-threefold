# Deformation neutrality of a disconnected elliptic ADE contraction

Date: 2026-10-23. Status: new deduction with a global tangent-space argument below, pending independent mathematical review. The simultaneous contraction, its uniform local geometry, and its natural smoothing component are accepted inputs. This note addresses the additional-component question for several disjoint elliptic ADE blocks.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with finite small Wilson group, and let

$$
f:X\longrightarrow Y
$$

be the simultaneous contraction of its small roots. Put

$$
n=h^{2,1}(X),\qquad r=\rho(X/Y).
$$

**Theorem.** The analytic Kuranishi germ $\operatorname{Def}(Y)$ is smooth, irreducible, and $n$-dimensional. The natural map

$$
\kappa:\operatorname{Def}(X)\longrightarrow\operatorname{Def}(Y)
\tag{1}
$$

is finite and surjective after shrinking representatives. Every sufficiently small smoothing of $Y$, after finite base change, comes from a smooth deformation of $X$. Consequently every smooth fibre $Y_t$ of every such smoothing satisfies

$$
\boxed{
h^{1,1}(Y_t)=h^{1,1}(X),\qquad
h^{2,1}(Y_t)=h^{2,1}(X).
}
\tag{2}
$$

The small-root graph need not be connected. The new ingredient is the global inequality

$$
\dim\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y)\le n.
\tag{3}
$$

The existing natural component has dimension $n$, so (3) forces the entire deformation germ to be regular. Local independence of the singular curves alone would not give this conclusion.

## Accepted geometric input

By [the uniform ADE theorem](finite-small-wilson-uniform-ade.md),

$$
\operatorname{Sing}(Y)=\coprod_{a=1}^m C_a
$$

is a disjoint union of embedded smooth elliptic curves. Near every point of $C_a$, the contraction is analytically the minimal resolution of a fixed Du Val surface singularity times a disk. There are no other singularities or dissident points. Finite diagram monodromy is allowed.

Let $\mathfrak h_a$ be the complex Cartan space of the transverse ADE diagram, and let $\Gamma_a$ be its diagram monodromy group. The root local system is denoted by $\mathbb H_a$. Set

$$
r_a=\dim\mathfrak h_a^{\Gamma_a}.
$$

An irreducible exceptional divisor corresponds to an orbit of transverse exceptional curves. Thus $r_a$ is the number of exceptional prime divisors over $C_a$, and

$$
r=\sum_a r_a.
\tag{4}
$$

By [the natural smoothing-component theorem](finite-small-wilson-smoothing-component.md), (1) is finite onto a closed irreducible smoothing component $M\subset\operatorname{Def}(Y)_{\mathrm{red}}$ with $\dim M=n$. It also supplies the family of contractions over $\operatorname{Def}(X)$ and an open set on which its fibres are isomorphisms. These facts are used without a new audit.

## Local representation and the determinant twist

The local calculations needed below distinguish a general neighbourhood from its homogeneous normal model.

Let $S=\mathbb C^2/G$ be a Du Val singularity and $\widetilde S\to S$ its minimal resolution. Write $W$ for its Weyl group and

$$
Q=T_0(\mathfrak h/W)
$$

for the tangent space to the miniversal deformation of $S$. Two standard facts will be used:

* The resolved deformation tangent $H^1(\widetilde S,T_{\widetilde S})$ is $\mathfrak h$. The action of $N_{\mathrm{GL}_2}(G)/G$ on it factors through diagram automorphisms and the determinant character, with determinant weight one.
* On $Q$, the determinant weights are the degrees of the homogeneous basic Weyl invariants. The remaining action is the induced diagram action.

The first statement, including its period normalization, is [Szendrői, *Artin group actions on derived categories of threefolds*, Proposition 2.5(ii)–(iii), printed p. 142](https://people.maths.ox.ac.uk/szendroi/br_crelle.pdf#page=4). The second follows by passing to the Weyl quotient of that simultaneous-resolution base; the corresponding quotient bundle is described in [Diaconescu–Donagi–Pantev, §2 and Proposition 2.3](https://arxiv.org/pdf/hep-th/0607159#page=3). These homogeneous statements do not assert that an arbitrary neighbourhood of $C_a$ is the total space of a vector bundle quotient.

The determinant character has an intrinsic global normalization here. Fix a nonzero holomorphic three-form $\omega$ on $X$, equivalently the generator of $\omega_Y$, and a nowhere-zero one-form $\eta_a$ on $C_a$. In a local quotient uniformizer

$$
(\Delta\times\mathbb C^2)/G,
\qquad G\subset\mathrm{SL}_2,
$$

normalize the transverse volume at the curve by $\omega=\eta_a\wedge\omega_{\perp}$. The normal linear part of every transition then has determinant one. Quotient charts and their compatible formal lifts can be expressed using the canonical smooth stack; its existence and local quotient description are recalled in [Geraschenko–Satriano, background and Remark 5](https://arxiv.org/pdf/1503.05478#page=2). Only the first normal jet and its filtration are used.

Equivalently, before choosing $\eta_a$, the determinant line in the homogeneous calculation is $K_{C_a}$, as in Szendrői, Proposition 2.7(i). Since $K_{C_a}$ is trivial, choosing $\eta_a$ trivializes this specific line. No arbitrary line bundle of degree zero is declared trivial. The remaining linear action on deformation parameters is precisely finite diagram monodromy.

## The higher tangent direct image

Contraction with $\omega$ identifies $T_X$ with $\Omega_X^2$. The [extension theorem for differential forms on klt spaces, GKKP Theorem 1.5](https://www.numdam.org/article/PMIHES_2011__114__87_0.pdf#page=4), gives

$$
f_*T_X=T_Y.
\tag{5}
$$

Indeed $f_*\Omega_X^2=\Omega_Y^{[2]}$, and the generator of $\omega_Y$ identifies $\Omega_Y^{[2]}$ with $T_Y$. This is the same differential-form extension input used in the natural-component theorem.

The transverse calculation gives

$$
R^1f_*T_X\simeq
\bigoplus_a (i_a)_*\bigl(K_{C_a}\otimes_{\mathbb C}\mathbb H_a\bigr),
\qquad i_a:C_a\hookrightarrow Y.
\tag{6}
$$

Here $K_{C_a}\otimes_{\mathbb C}\mathbb H_a$ means the holomorphic bundle obtained from the finite local system and the canonical line. In particular the direct image is supported on the reduced curves.

For clarity, the local calculation and its compatibility with nonlinear transitions are as follows. On $\widetilde S\times\Delta$,

$$
\Omega^2_{\widetilde S\times\Delta}
\simeq \Omega^2_{\widetilde S}\oplus
\bigl(\Omega^1_{\widetilde S}\otimes\Omega^1_\Delta\bigr).
$$

The first summand has zero first higher direct image: $\Omega^2_{\widetilde S}\simeq\mathcal O_{\widetilde S}$ and the Du Val singularity is rational. For the second, $R^1\pi_*\Omega^1_{\widetilde S}$ is the reduced skyscraper Cartan space, generated by exceptional divisor classes. Here is a direct verification. Take a small Stein representative of $S$; its resolution retracts onto the exceptional tree. Coherent cohomology in degree greater than one vanishes, and $H^1(\mathcal O_{\widetilde S})=H^1(\Omega^2_{\widetilde S})=0$. The holomorphic de Rham spectral sequence then identifies $H^1(\Omega^1_{\widetilde S})$ with $H^2_{\mathrm{dR}}(\widetilde S)$ modulo classes of global holomorphic two-forms. Those forms have zero period on every exceptional $\mathbf P^1$ and hence have zero de Rham class, since the exceptional curves form a basis of $H_2$. Thus this cohomology has dimension equal to the ADE rank.

Restriction to the direct sum of $H^1(\Omega^1_{F_j})$ for the exceptional curves $F_j$ is an isomorphism: on the classes $c_1(\mathcal O(F_j))$ its matrix is the invertible ADE intersection matrix. A function vanishing at the singular point restricts to zero on every $F_j$, so it annihilates $H^1(\Omega^1_{\widetilde S})$. This proves the asserted reduced support.

Transitions act on these Chern classes by the actual diagram permutation. A change in the disk coordinate by a transverse function contributes zero, by reduced support and the vanishing for $\Omega^2_{\widetilde S}$. Thus the local spaces glue with exactly the canonical-line factor and root local system in (6), without linearizing the whole neighbourhood.

Pulling (6) back to the finite étale cover that kills $\Gamma_a$ trivializes its local-system factor. Since this cover is a connected projective elliptic curve, its holomorphic functions are constant. Hence

$$
h^0(Y,R^1f_*T_X)
=\sum_a\dim\mathfrak h_a^{\Gamma_a}
=r.
\tag{7}
$$

## Global surjectivity of the edge map

The Leray edge map is

$$
\rho:H^1(X,T_X)\longrightarrow
\bigoplus_a H^0(C_a,K_{C_a}\otimes\mathbb H_a).
\tag{8}
$$

It is surjective for a global reason: exceptional Gysin classes realize the nondegenerate Cartan pairing in its image.

For each exceptional prime $E_i$ over $C_a$, let $\widetilde E_i\to E_i\hookrightarrow X$ be its normalization map. Its ruling base is a finite étale cover of $C_a$. Pull back $\eta_a$ to $\widetilde E_i$ and take its Gysin image in $H^{2,1}(X)=H^1(X,\Omega_X^2)$. This is defined also for a nonnormal root, using the proper map from its smooth normalization.

On a local chart in which all exceptional curves are labeled, this Gysin class is

$$
\eta_a\wedge c_1\!\left(\sum_{j\in O_i}F_j\right),
\tag{9}
$$

where $O_i$ is the corresponding diagram orbit and $F_j$ are the transverse exceptional curves. Under (6), its image in (8) is obtained by pairing this orbit sum with the transverse exceptional curve classes. Thus the matrix of these images is the ADE intersection form restricted to the invariant root space, up to the harmless positive degrees of the étale ruling covers.

The ADE intersection form is negative definite. Its restriction to the invariant subspace remains nondegenerate, and the orbit sums form a basis of that subspace. Therefore the classes (9) span the full $r_a$-dimensional target over $C_a$. Supports over distinct $C_a$ are disjoint, so the cross pairings vanish. The combined matrix is block diagonal and invertible. This proves surjectivity of (8).

This is the multi-root form of the single-scroll restriction/Gysin calculation in [elliptic-scroll-smoothing-neutrality.md](elliptic-scroll-smoothing-neutrality.md#tangent-sheaf-calculation). It also agrees with the exceptional Hodge summand $H^1(C_a,\mathbb H_a)(-1)$ in the accepted semismall decomposition.

The beginning of Leray, (5), (7), and (8) now give

$$
\boxed{h^1(Y,T_Y)=n-r.}
\tag{10}
$$

## A filtered bound for the transverse deformation sheaf

Put

$$
\mathcal T_Y^1=\mathcal Ext^1_Y(\Omega_Y^1,\mathcal O_Y).
$$

It is supported on a finite thickening of the disjoint curves. We claim

$$
\boxed{h^0(Y,\mathcal T_Y^1)\le r.}
\tag{11}
$$

Unlike (6), this sheaf need not be supported on the reduced curve. For example, the transverse Jacobian module of $uv-w^{k+1}$ contains $1,w,\ldots,w^{k-1}$. The finite normal filtration keeps this information.

Consider one curve $C_a$. In each quotient chart, write the weighted-homogeneous ADE equation as $F(u,v,w)=0$. The local hypersurface calculation identifies the transverse deformation module with

$$
\mathbb C\{u,v,w\}/(F_u,F_v,F_w),
\tag{12}
$$

with its relation-line factor. Tensoring with functions on the disk gives the local sheaf $\mathcal T_Y^1$. Filter (12) by the homogeneous degree coming from scalar multiplication on the covering coordinates of $\mathbb C^2$. This is a finite filtration.

These filtrations glue. To see why, lift a transition to the canonical quotient uniformizers and write its transverse part as its invertible normal linear term plus terms of higher normal order. Substitution into invariant generators preserves the homogeneous filtration. Its action on the associated graded Jacobian quotient is exactly the action of the normal linear term; changing the relation by a unit contributes its leading scalar there. Terms mixing the curve coordinate with positive transverse order likewise act only in higher filtration. Thus the associated graded is the graded representation $Q_a=T_0(\mathfrak h_a/W_a)$, glued by the normalizer representation described above. This is a statement about the coherent deformation sheaf and its finite filtration, not a simultaneous resolution theorem for arbitrary deformations.

The determinant normalization already made removes the scalar line factors. Each graded quotient is therefore the finite flat bundle associated with the corresponding graded piece of $Q_a$ under $\Gamma_a$. Taking global sections through the filtration gives

$$
h^0(C_a^{\mathrm{thick}},\mathcal T_Y^1)
\le \sum_j h^0(C_a,\operatorname{gr}_j\mathcal T_Y^1)
=\dim Q_a^{\Gamma_a}.
\tag{13}
$$

The equality uses the finite étale monodromy cover and its constant global functions. It retains nontrivial diagram characters: a graded summand with no invariant vector contributes zero.

Finally,

$$
\dim Q_a^{\Gamma_a}=\dim\mathfrak h_a^{\Gamma_a}=r_a.
\tag{14}
$$

One way to verify (14) is to use a pinned ADE Lie algebra and its principal Kostant slice. The tangent representation of the adjoint quotient is the centralizer of a principal nilpotent. Diagram automorphisms preserve a principal triple, and the principal nilpotent remains regular in the fixed Lie algebra. The invariant centralizer therefore has dimension equal to the rank of that fixed algebra, namely the number of diagram orbits. This is also the usual folded-adjoint-quotient calculation. The potentially adjacent folding $A_{2k}$ can be checked directly: the involution on the equation $uv-w^{2k+1}$ acts on its deformation coefficients with alternating signs, leaving exactly $k$ parameters, as many as its node orbits. Thus no exclusion of nonnormal folded roots is hidden in (14).

Summing (13)–(14) over the disjoint supports proves (11). Higher-order gluing can make extensions among the graded pieces; the inequality is sufficient and does not assume those extensions split.

## Regularity of the global deformation germ

The local-to-global deformation sequence gives

$$
0\longrightarrow H^1(Y,T_Y)
\longrightarrow\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y)
\longrightarrow H^0(Y,\mathcal T_Y^1)
\longrightarrow H^2(Y,T_Y).
\tag{15}
$$

The hypersurface local models make this the usual tangent sequence for the Kuranishi functor. Equations (10) and (11) imply

$$
\dim T_0\operatorname{Def}(Y)
\le(n-r)+r=n.
\tag{16}
$$

The accepted natural component $M$ has dimension $n$. Therefore the local deformation ring has Krull dimension at least $n$ and embedding dimension at most $n$. These dimensions are equal, so the local ring is regular. In particular the full germ, including its possible nonreduced structure, is smooth and has a single irreducible component. Hence

$$
M=\operatorname{Def}(Y),\qquad
\dim\operatorname{Def}(Y)=n.
\tag{17}
$$

The inequalities also force $h^0(\mathcal T_Y^1)=r$ and surjectivity of the tangent map in (15) onto $H^0(\mathcal T_Y^1)$. These are consequences of the global argument, rather than assumptions of independent local smoothability.

Now (1) is finite onto all of $\operatorname{Def}(Y)$. Pulling back any curve smoothing and normalizing a dominating component gives a finite base change carrying the simultaneous smooth deformation of $X$. At a smooth target fibre, the induced map is a birational morphism between smooth Calabi–Yau threefolds and hence an isomorphism. This proves (2) and the theorem.

## Scope

The disconnected simultaneous finite-small contraction has no alternative smoothing component with smaller Hodge numbers. Its central intersection-cohomology deficit $r,2r,r$ in degrees $2,3,4$ survives on every smoothing as ordinary cohomology, just as it does on the natural component.

The proof uses constant ADE type along disjoint smooth elliptic curves, the crepant smooth source, and the already established $n$-dimensional natural smoothing component. It does not extend to singular or intersecting image curves, ramified component covers, enhanced transverse types, or higher-genus bases. It supplies no bound on $r$ or on the number of blocks.
