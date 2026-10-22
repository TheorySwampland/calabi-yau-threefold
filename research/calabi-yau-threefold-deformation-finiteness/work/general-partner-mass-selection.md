# Geometric obstruction to partner mass descent

Subsequent update: [generic family mass descent](general-family-mass-descent.md) proves uniqueness of a simple middle object for a very general common-heart HN cut with fixed factors. Surface-source spherical twists cannot delete their own stable heads, and actual curve-ideal equivalences give explicit Ext cancellation and an intersection-length bound. These refinements leave the global optimized-mass selector open.

## Scope

The optimized point-image height in [general-partner-conjugacy-bound.md](general-partner-conjugacy-bound.md) has an attained minimum and finite sublevel sets under the stated full-support and mass–Hom hypotheses. The missing assertion remains a uniform upper bound over the geometric Fourier–Mukai partners of a fixed strict Calabi–Yau threefold. This note does not establish that bound or construct partners with divergent optimized height.

There are two new results. First, a Fourier–Mukai point family cannot have its entire Grothendieck class assembled from families varying over bases of dimension at most two. Second, an unstable image of an actual point on a strict Calabi–Yau threefold need not have any rigid stable Harder–Narasimhan factor. Thus the elementary spherical-factor descent used for K3 categories is unavailable in this generality.

The differential-form argument uses ordinary Fourier–Mukai and Atiyah-class constructions. The explicit stability example uses the product and equivariant constructions cited below. It does not assume that an arbitrary equivalence preserves the distinguished component in the 2026 stability preprints. Those preprints remain outside the three accepted inputs.

## A factor must retain three-dimensional variation

Let \(X\) and \(Y\) be smooth projective strict Calabi–Yau threefolds and let
\[
\Phi_P:D^b(Y)\xrightarrow{\sim}D^b(X)
\]
be an equivalence with perfect kernel \(P\in D^b(X\times Y)\). Fix a nonzero form \(\omega_X\in H^0(X,\Omega_X^3)\).

For a smooth base \(T\) and a perfect family \(Q\in D^b(X\times T)\), its relative Atiyah class gives a canonical holomorphic three-form
\[
\theta_Q(\omega_X)\in H^0(T,\Omega_T^3).
\]
Explicitly, take
\[
\frac1{3!}\operatorname{tr}\bigl(\operatorname{At}_T(Q)^3\bigr)
\in H^3(X\times T,p_T^*\Omega_T^3),
\]
project to \(H^0(T,H^3(X,\mathcal O_X)\otimes\Omega_T^3)\), and contract with \(\omega_X\) by Serre duality. This construction is additive in exact triangles and commutes with base change. Its sheaf version is the higher-degree Mukai-form construction in Bottacin, [*Atiyah Classes and Closed Forms on Moduli Spaces of Sheaves*](https://ems.press/journals/rsmup/articles/11693), §§2–3; the displayed trace construction applies directly to perfect complexes.

Three properties will be used.

* If \(Q=(1_X\times f)^*R\) for a map \(f:T\to B\), then
    \[
    \theta_Q(\omega_X)=f^*\theta_R(\omega_X).
    \]
* Tensoring \(Q\) by a line bundle pulled back from \(T\) does not change \(\theta_Q(\omega_X)\). In the expansion of the relative Atiyah class, each additional term has fewer than three Atiyah factors from \(Q\), so it has no \(H^3(X,\mathcal O_X)\) component.
* The form \(\theta_P(\omega_X)\) is nonzero. On projective \(Y\), it is the \(H^{3,0}\) part of the transpose cohomological correspondence defined by \(\operatorname{ch}_3(P)\). The inverse kernel is \(P^\vee[3]\), with the factors exchanged. Dualization and the shift contribute two cancelling signs to \(\operatorname{ch}_3\). Todd corrections have no \(H^3(X)\otimes H^3(Y)\) component because \(H^1(X)=H^1(Y)=0\). Consequently this transpose correspondence is the inverse Fourier–Mukai map on \(H^3\), hence is an isomorphism on the one-dimensional \(H^{3,0}\) spaces.

**Proposition.** Let \(U\subset Y\) be nonempty open. There cannot be an equality
\[
[P|_{X\times U}]
=\sum_{i=1}^N n_i
\left[(1_X\times f_i)^*Q_i\otimes p_U^*L_i\right]
\quad\text{in }K_0(X\times U),
\tag{1}
\]
where \(n_i\in\mathbf Z\), each \(B_i\) is smooth of dimension at most two, \(f_i:U\to B_i\), \(Q_i\) is perfect on \(X\times B_i\), and \(L_i\) is a line bundle on \(U\). The same impossibility holds after replacing \(U\) by a dominant generically finite smooth cover.

Indeed, apply \(\theta_{(-)}(\omega_X)\) to (1). Every summand vanishes because \(\Omega_{B_i}^3=0\), whereas the left side is the restriction of the nonzero form \(\theta_P(\omega_X)\). A dominant generically finite map in characteristic zero cannot kill this form.

In particular, if a relative Harder–Narasimhan or Jordan–Hölder filtration of \(P\) is available on a nonempty open base, and its factor families descend, up to base line bundles, to smooth parameter spaces representing their images, then at least one factor has a three-dimensional image. One may allow finite covers that remove universal-family gerbes. This is a conditional application of the proposition: the existence of such relative filtrations and descent data is not inferred merely from fiberwise HN filtrations.

This conclusion still falls short of selecting another partner. A three-dimensional family of stable objects can have additional deformation directions and need not be an open component of the simple-object moduli space. It need not satisfy pairwise Ext orthogonality. For example, for fixed distinct points \(z_2,\ldots,z_n\), the ideals
\[
I_{\{x,z_2,\ldots,z_n\}},\qquad n\ge2,
\]
form a three-dimensional family of Gieseker-stable rank-one sheaves with a nonzero induced three-form. At a reduced configuration their \(\operatorname{Ext}^1\) dimension is \(3n\), not \(3\). Thus a nonzero induced volume form alone does not reconstruct a point family or an equivalence.

## The exact spherical reduction that is available

Suppose \(S\) is a stable \(3\)-spherical object and an object \(E\) has an HN triangle
\[
S^{\oplus m}\xrightarrow{i}E\longrightarrow Q
\]
in which the first map is the evaluation morphism and
\[
R\operatorname{Hom}(S,E)\simeq\mathbf C^m
\]
is concentrated in degree zero. Then the spherical twist satisfies
\[
T_S(E)\simeq Q,\qquad
m_\sigma(T_S(E))=m_\sigma(E)-m\,m_\sigma(S).
\]
Hence an optimized point-image minimum excludes this exact configuration: applying \(T_S\) still gives an image of the same source point under an equivalence.

Without the concentration condition, the twist evaluation contains further shifted copies of \(S\); its cone need not be the HN tail. More fundamentally, the following example shows that there need not be a rigid stable factor to start this procedure.

## A strict Calabi–Yau example without a rigid HN factor

Let \(S\to\mathbf P^2\) be a smooth double-plane K3 surface with covering involution \(\iota\), and let \(C\) be an elliptic curve. Put
\[
M=S\times C,\qquad
G=\langle(\iota,-1_C)\rangle.
\]
The involution acts by \(-1\) on each of \(H^{2,0}(S)\) and \(H^{1,0}(C)\), so it preserves the product three-form. Let
\[
Y=G\operatorname{-Hilb}(M).
\]
The Bridgeland–King–Reid theorem gives a projective crepant resolution of \(M/G\) and an equivalence
\[
\Psi:D^b(Y)\xrightarrow{\sim}D^b_G(M).
\]
See [*Mukai implies McKay*](https://arxiv.org/abs/math/9908027), Theorem 1.2. Quotient singularities are rational, and the invariant parts of \(H^1(M,\mathcal O_M)\) and \(H^2(M,\mathcal O_M)\) vanish. Therefore \(Y\) is a smooth projective strict Calabi–Yau threefold.

Choose an \(\iota\)-invariant ample class \(H\) on \(S\). Take a rational geometric K3 stability condition \(\tau\) with
\[
\beta=\epsilon H,\qquad \omega=tH,\qquad 0<\epsilon\ll1,\quad t\gg1.
\]
Both \(k(x)\) and \(\mathcal O_S[1]\) are stable. With the standard K3 central charge,
\[
Z_\tau(k(x))=-1,\qquad
Z_\tau(\mathcal O_S[1])
=1+\frac{\beta^2-\omega^2}{2}+i\,\beta\omega.
\]
Thus
\[
\phi_\tau(k(x))=1>
\phi_\tau(\mathcal O_S[1]).
\]
The familiar ideal-point triangle is consequently an HN filtration:
\[
k(x)\longrightarrow I_x[1]\longrightarrow\mathcal O_S[1].
\tag{2}
\]
The large-volume construction and line-bundle stability are the standard geometric K3 construction; see Bridgeland, [*Stability conditions on K3 surfaces*](https://arxiv.org/abs/math/0307164), §§6 and 14.

Use the product stability construction of Liu, [*Stability conditions on product varieties*](https://arxiv.org/abs/1907.09326), Theorem 5.9, to obtain a stability condition \(\sigma_M\) on \(S\times C\). On the inclusion \(i_c:S\hookrightarrow S\times C\), its charge restricts to \(Z_\tau\), and the fiber heart is unchanged. In the notation of Li–Macrì–Perry–Stellari–Zhao, [*Stability conditions on products of curves and Hilbert schemes of surfaces*](https://sites.unimi.it/stellari/Research/Papers/curves.pdf), §4.1, one has \(a=c=0\) and \(b+id=Z_\tau\) for an object pushed forward from a fiber. Proposition 3.1 and Lemma 3.4 keep its HN factors set-theoretically on that fiber. Locally in the curve direction, the constant heart with such support is the category of nilpotent endomorphisms in the K3 heart. A subobject of \(i_{c*}F\) is killed by the normal parameter and therefore comes from a subobject of \(F\); infinitesimal thickening introduces no new subobject. The product tilt leaves this supported heart unchanged. Thus \(i_c\) preserves the stable objects and HN filtration appearing in (2).

Choose the product construction equivariantly, using a symmetric polarization on \(C\). It is invariant under \(G\). Equivariant induction supplies a stability condition \(\sigma_G\) on \(D^b_G(M)\), whose slicing is detected by forgetting the linearization. The precise construction, including its quotient-lattice support property, is Theorem 2.16 of the same paper; see also Macrì–Mehrotra–Stellari, [*Inducing stability conditions*](https://arxiv.org/abs/0705.3752), Theorem 1.1. Transport \(\sigma_G\) to \(D^b(Y)\) through \(\Psi\).

For \(c\notin C[2]\), let \(z\in Y\) be the point above the free \(G\)-orbit of \((x,c)\). The equivariant Fourier–Mukai kernel for
\[
T_{\mathcal O_S}\boxtimes\mathrm{id}_{D^b(C)}
\]
defines an autoequivalence of \(D^b_G(M)\): the evaluation kernel and diagonal are canonically equivariant. Conjugate it by \(\Psi\) to obtain \(\mathcal T\in\operatorname{Aut}D^b(Y)\).

Under \(\Psi\), the object \(\mathcal T(k(z))\) is
\[
\operatorname{Ind}\bigl(I_x[1]\boxtimes k(c)\bigr).
\]
Its two HN factors are
\[
A=\operatorname{Ind}\bigl(k(x)\boxtimes k(c)\bigr),
\qquad
B=\operatorname{Ind}\bigl(\mathcal O_S[1]\boxtimes k(c)\bigr).
\tag{3}
\]
Each is stable in the equivariant category. After forgetting equivariance, it is the direct sum of two stable objects of the same phase on the disjoint fibers over \(c\) and \(-c\). The group exchanges these two simple constituents, so there is no nonzero proper equivariant subobject in their semistable category.

Disjointness also computes the self-Ext groups. For \(V\) supported on \(S\times\{c\}\),
\[
\operatorname{Ext}^\bullet_G(\operatorname{Ind}V,\operatorname{Ind}V)
\cong\operatorname{Ext}^\bullet_M(V,V),
\]
because the other adjunction summand is \(\operatorname{Ext}^\bullet_M(V,g^*V)=0\). Künneth therefore gives
\[
\dim\operatorname{Ext}^1_G(A,A)=2+1=3,
\qquad
\dim\operatorname{Ext}^1_G(B,B)=0+1=1.
\tag{4}
\]
Neither HN factor is rigid, hence neither is \(3\)-spherical. Nevertheless \(\mathcal T(k(z))\) is an actual point-image object with
\[
\operatorname{Ext}^\bullet_Y(\mathcal T(k(z)),\mathcal T(k(z)))
\cong\bigwedge\nolimits^\bullet\mathbf C^3.
\]
The construction works over the dense open free locus, not just for an isolated object.

The example is a failure of a universal HN-factor premise, not a counterexample to partner finiteness. Its partner is \(Y\) itself, and \(\mathcal T^{-1}\) undoes the entire family. After normalizing free-orbit point mass to \(1\), the displayed image has mass
\[
m_{\sigma_Y}(\mathcal T(k(z)))=1+|Z_\tau(\mathcal O_S)|>1,
\]
whereas undoing the autoequivalence returns mass \(1\). These objects therefore are not mass minimizers. The chosen stability condition has the support property for the quotient lattice supplied by the product and equivariant constructions; no assertion about full \(K_{\mathrm{num}}(Y)\) support or membership in the 2026 distinguished component is needed or made. Also, this example has Picard rank greater than one, so it does not disprove a rank-one refinement.

## Remaining selection problem

The new three-form obstruction excludes rebuilding an equivalence entirely out of fixed objects, curve families, and surface families. It forces a varying three-dimensional factor whenever a relative filtration with the stated descent properties is available. The strict Calabi–Yau example shows that other factors can vary in positive-dimensional families and carry no rigid object.

To obtain the desired global mass bound, one still needs a procedure that converts these factor families into actual equivalences while reducing mass, or an independent uniform control of the charges of stable point-family components. The exterior self-Ext algebra of an individual point image, additivity of its Chern character, and the existence of HN filtrations do not supply that procedure in the arguments above.
