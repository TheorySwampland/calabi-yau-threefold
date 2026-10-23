# Global fixed tails and spherical descent

Date: 2026-10-23. Status: a global rigidity and injectivity theorem for a two-factor HN family, classification of its generically line-like inverse tail as an inverse spherical twist, and a rank-one obstruction for a spherical fixed tail. These are new deductions, pending independent review. They do not bound all optimized partner heights or settle deformation finiteness.

The [effective excess determinant](general-factor-deformation-selection.md) becomes decisive when the inverse image of the fixed HN tail is generically a line bundle in the required shift. The tail morphism produces a second effective determinant of the opposite sign. Projectivity then removes both divisors, and identifies the head family with an actual equivalence. In this setting global injectivity also follows from the HN family itself.

Subsequent update: the [inverse-tail bundle theorem](general-inverse-tail-bundle-selection.md) identifies the transverse map with evaluation of a symmetric section tensor whose kernel is the bundle's deformation space. A generically minimal head therefore requires \(\operatorname{ext}^1(V,V)\le h^0(V)-\operatorname{rk}V\); equality makes the excess divisor twice an evaluation divisor. An actual quintic bundle satisfies the earlier cohomology conditions but has a nonspherical extension, so those conditions alone do not describe the residual HN geometry.

## Global setup

Let \(X,Y\) be strict smooth connected projective Calabi–Yau threefolds, and let
\[
\Phi_P:D^b(Y)\xrightarrow{\sim}D^b(X)
\]
have kernel \(P\). Suppose there is a global triangle on \(X\times Y\)
\[
A\longrightarrow P\longrightarrow B\boxtimes M,
\qquad B\in D^b(X),\quad M\in\operatorname{Pic}(Y).
\tag{1}
\]
Fix a Bridgeland stability condition \(\sigma\). Require that for every \(y\in Y\), (1) induces a nontrivial two-factor HN sequence
\[
0\longrightarrow A_y\longrightarrow E_y:=\Phi_P(k(y))
\longrightarrow B\otimes M_y\longrightarrow0
\tag{2}
\]
in one fixed heart, with both factors stable and
\[
\phi(A_y)>\phi(B).
\]
The common-heart and every-fiber conditions are part of the hypothesis. Neither is inferred for an arbitrary generic HN cut. A base line in the tail cannot simply be discarded.

Define the inverse tail and its normalization by
\[
Q=\Phi_P^{-1}(B),\qquad
R=Q[-3]\otimes M.
\tag{3}
\]
Tensoring by a line bundle and shifting preserve the self-Ext groups of \(Q\), so \(R\) is simple, and it is spherical exactly when \(B\) is spherical.

## Rigidity at every point

**Theorem.** Under (1)–(2), the head family has injective Kodaira–Spencer map at every point, its fibers are pairwise nonisomorphic, and
\[
\operatorname{Hom}(B,A_y)=0,
\qquad \operatorname{Ext}^1(B,A_y)\simeq\mathbf C
\quad\text{for every }y\in Y.
\tag{4}
\]

Additivity of the Atiyah three-form gives
\[
\theta_A(\omega_X)=\theta_P(\omega_X)\ne0.
\tag{5}
\]
Indeed, a fixed object tensored by a base line contributes zero to this three-form. The right side is a nowhere vanishing volume form on \(Y\). The trace-of-triple-products argument in [factor reconstruction](general-partner-factor-reconstruction.md#diagonal-ext-algebra) therefore makes the Kodaira–Spencer map
\[
T_yY\longrightarrow\operatorname{Ext}^1(A_y,A_y)
\tag{6}
\]
injective at every point.

The vanishing in (4) follows from simplicity of \(E_y\): any nonzero map \(B\to A_y\) would compose with the epimorphism and monomorphism in (2) to give a nonzero square-zero endomorphism of \(E_y\). This uses the common heart.

Fix \(y\), and consider the affine space \(V_y=\operatorname{Ext}^1(B,A_y)\). Its universal extension has constant stable factors \(A_y,B\). Apply \(\Phi_P^{-1}\). Near the given extension, openness of the length-one sheaf locus gives a morphism from an open neighborhood \(W\subset V_y\) to \(Y\). All its middle objects have the same two HN factors, so uniqueness of the HN filtration identifies the pullback of the global head family with the constant family \(A_y\), up to a base line bundle. This identification is valid locally in families: relative Hom between isomorphic simple stable fibers is a line bundle, and its evaluation is an isomorphism.

Consequently the differential of \(W\to Y\), composed with (6), is zero everywhere. Equation (6) is injective everywhere, so the morphism has zero differential and is constant in characteristic zero. Its extension classes lie in the orbit of the chosen class under \(\operatorname{Aut}(A_y)\times\operatorname{Aut}(B)\). Both factors are stable, and that nonzero orbit is one-dimensional. Since it contains the open set \(W\), \(\dim V_y=1\). This proves (4) at every point, including points on rational curves; no very-general restriction remains.

Finally, if \(A_y\simeq A_z\), the one-dimensional extension space in (4) has only one nonzero orbit. Thus \(E_y\simeq E_z\), so full faithfulness of \(\Phi_P\) gives \(y=z\). This proves global injectivity.

## The tail section and its amplitude

Applying \(\operatorname{Hom}(-,B)\) and \(\operatorname{Hom}(B,-)\) to (2) gives
\[
\operatorname{Hom}(E_y,B)\simeq\mathbf C,
\qquad \operatorname{Hom}(B,E_y)=0.
\tag{7}
\]
For the first statement, the quotient induces an isomorphism from \(\operatorname{End}(B)\), since \(\operatorname{Hom}(A_y,B)=0\). For the second, the boundary map \(\operatorname{End}(B)\to\operatorname{Ext}^1(B,A_y)\) is an isomorphism by (4) and nonsplitting.

Negative Ext between objects in the heart vanishes. By three-dimensional Calabi–Yau duality, (7) therefore implies
\[
R\operatorname{Hom}(E_y,B)\text{ is concentrated in degrees }0,1,2,
\qquad h^0=1.
\tag{8}
\]
Relative duality identifies the family in (8), including its base-line twist, with \(R\) in (3). The morphism of kernels in (1) is equivalently a section
\[
\eta:\mathcal O_Y\longrightarrow R.
\tag{9}
\]
It is an isomorphism on degree-zero cohomology of every derived fiber. Thus
\[
R\text{ has Tor amplitude }[0,2],
\qquad K:=\operatorname{Cone}(\eta)
\text{ has Tor amplitude }[1,2].
\tag{10}
\]
This is stronger than existence of a nonzero global section: it uses the HN epimorphism at every point.

There is also a useful numerical relation. Put
\[
b=\operatorname{ext}^1(B,B),\quad
r_y=\operatorname{ext}^1(E_y,B),\quad
t_y=\operatorname{ext}^2(E_y,B).
\]
The long exact sequence, (4) and Serre duality give an exact sequence of vector spaces
\[
0\longrightarrow\mathbf C^b
\longrightarrow\mathbf C^{r_y}
\longrightarrow\operatorname{Ext}^1(A_y,B)
\longrightarrow\mathbf C^b
\longrightarrow\mathbf C^{t_y}
\longrightarrow0.
\tag{11}
\]
In particular,
\[
r_y\ge b,\qquad t_y\le b,
\qquad\operatorname{ext}^1(A_y,B)=r_y-t_y.
\tag{12}
\]
These assertions hold at every point under the global setup.

## Classification of a generically line-like inverse tail

**Theorem.** In the global setup, suppose \(R\) is generically a line bundle in cohomological degree zero. Then
\[
R\simeq\mathcal O_Y,
\qquad Q\simeq M^{-1}[3],
\qquad
\boxed{\ \Phi_A\simeq\Phi_P\circ T_{M^{-1}}^{-1}.\ }
\tag{13}
\]
Here \(T_{M^{-1}}\) is the spherical twist by the line bundle \(M^{-1}\). In particular, \(\Phi_A\) is an equivalence.

The generic line has rank one because of (8). On this generic locus \(r_y=t_y=0\), so (12) gives \(b=0\). The stable object \(B\) is therefore three-spherical. The same long exact Ext sequences, now with \(R\operatorname{Hom}(E_y,B)=\mathbf C\), show
\[
\operatorname{ext}^{\bullet}(A_y,A_y)=(1,3,3,1)
\quad\text{generically}.
\tag{14}
\]
For example, the cross groups are \(\operatorname{Ext}^1(B,A_y)=\mathbf C\), \(\operatorname{Ext}^2(A_y,B)=\mathbf C\), with all other cross groups zero; the triangle then identifies the degree-one self-Ext of the head with that of the point image.

The complex \(K\) in (10) is generically zero. Its local presentation is a square map of vector bundles in degrees one and two, generically invertible. Hence
\[
K\simeq\mathcal T[-2],\qquad
\det R\simeq\det\mathcal T\simeq\mathcal O_Y(D),\qquad D\ge0,
\tag{15}
\]
where \(\mathcal T\) is either zero or a Cohen–Macaulay torsion sheaf of pure codimension one. This uses the same elementary determinant argument as [the excess-sheaf theorem](general-factor-deformation-selection.md#the-excess-sheaf); no self-duality of \(K\) is needed.

By (5) and (14), the head's relative endomorphism determinant \(\lambda_A\) is also effective. But the fixed-tail determinant formula is exactly
\[
\lambda_A\simeq(\det R)^{-2}.
\tag{16}
\]
Intersecting the two effective divisor classes in (15)–(16) with an ample square forces both to vanish. Therefore \(\mathcal T=0\), and (9) is an isomorphism. This proves the first two statements of (13).

After transport by \(\Phi_P^{-1}\), the global triangle (1) is
\[
A'\longrightarrow\mathcal O_\Delta
\longrightarrow M^{-1}\boxtimes M[3].
\tag{17}
\]
A line bundle on a strict Calabi–Yau threefold is three-spherical. The nonzero morphism in (17) is unique up to scalar: its space is \(H^0(Y,\mathcal O_Y)=\mathbf C\), by diagonal duality. It is the inverse-twist coevaluation. Hence (17) identifies \(A'\) with the kernel of \(T_{M^{-1}}^{-1}\), proving (13). Spherical twists and their inverse coevaluation construction are given in [Seidel–Thomas, *Braid group actions on derived categories of coherent sheaves*, §2](https://arxiv.org/abs/math/0001043).

The theorem requires no separate injectivity condition and no assumed sign for the determinant. Both are consequences of the global HN setup and the generic-line hypothesis.

## A spherical tail with a larger inverse image

Suppose instead that \(B\) is three-spherical, without assuming the generic-line hypothesis. Equations (11)–(12) now give \(t_y=0\) for every \(y\). Thus the cone in (10) has a single Tor degree, and there is a vector bundle \(V\) of constant rank \(u\) with
\[
\mathcal O_Y\longrightarrow R\longrightarrow V[-1]
\xrightarrow{\alpha}\mathcal O_Y[1],
\qquad \alpha\in H^2(Y,V^\vee),
\tag{18}
\]
and
\[
u=\operatorname{ext}^1(E_y,B)
\quad\text{for every }y.
\tag{19}
\]
If \(u=0\), (18) is the inverse-twist case (13). If \(u>0\), simplicity of \(R\) forces \(\alpha\ne0\): otherwise \(R\simeq\mathcal O_Y\oplus V[-1]\).

Sphericality gives the additional necessary conditions
\[
H^0(Y,V^\vee)=H^1(Y,V^\vee)=0,
\qquad
\operatorname{End}(V)\xrightarrow{\sim}H^2(Y,V^\vee),
\quad f\longmapsto\alpha f.
\tag{20}
\]
For completeness, in the two-cohomology-sheaf hyper-Ext spectral sequence of \(R\), the first two groups in (20) survive in total degrees \(-1,0\). Sphericality kills the former, and the scalar identity already accounts for the latter. The next differential is
\[
\mathbf C\oplus\operatorname{End}(V)
\longrightarrow H^2(Y,V^\vee),
\qquad(c,f)\longmapsto c\alpha-\alpha f.
\]
Its kernel is the scalar diagonal and its cokernel contributes to \(\operatorname{Ext}^1(R,R)=0\). This proves the isomorphism in (20). In particular, by Serre duality,
\[
H^2(Y,V)=H^3(Y,V)=0,
\qquad h^1(Y,V)=h^0(Y,\mathcal End(V))\ge1.
\tag{21}
\]

The fixed-tail determinant specializes to
\[
\lambda_A\simeq(\det V)^2.
\tag{22}
\]
Its effectivity follows from the preceding excess-sheaf theorem only if the head is generically minimally deforming. No such generic-minimum assertion is made for an arbitrary spherical tail.

### A global section constraint in the minimally deforming branch

If the head does have generic self-Ext dimension three, the vector bundle \(V\) in (18) must be generically generated by its global sections. This uses the full point-family kernel and is not a consequence of its Chern class alone.

Normalize \(M\) away by tensoring the transported target by \(M\) and the parameter family by \(M^{-1}\); this leaves relative self-Ext unchanged and replaces \(Q\) by \(Q\otimes M\). Thus take \(M=\mathcal O_Y\) in this paragraph. The relative complex \(R\operatorname{Hom}(A_y,Q)\) on the parameter has cohomology \(V\) in degree one and \(\mathcal O_Y\) in degree two. By (21), its possible extension lies in \(H^2(Y,V)=0\), so it splits as \(V[-1]\oplus\mathcal O_Y[-2]\).

On \(Y\times Y\), the complex \(R\operatorname{Hom}(E_y,E_z)\) is \(\mathcal O_\Delta[-3]\). The triangle defining \(A_y\) then shows that the relative complex \(R\operatorname{Hom}(A_y,E_z)\) has cohomology sheaves \(p_2^*V^\vee\) in degree one and \(I_\Delta\) in degree two. Its map to \(R\operatorname{Hom}(A_y,Q)\) therefore defines a global bundle map
\[
t:p_2^*V^\vee\longrightarrow p_1^*V,
\qquad
t\in H^0(Y,V)\otimes H^0(Y,V).
\]
Away from the diagonal, the common scalar degree-two quotient cancels. Thus \(R\operatorname{Hom}(A_y,A_z)\) is the two-term complex \([V_z^\vee\xrightarrow{t(y,z)}V_y]\) in degrees one and two.

On the diagonal, every first-order deformation of \(E_y\) lifts its tail morphism because the global family (1) exists. Hence the composition \(\operatorname{Ext}^1(E_y,E_y)\to\operatorname{Ext}^1(E_y,Q)\) vanishes. The long exact sequences and their Serre duals then give
\[
\operatorname{ext}^1(A_y,A_y)
=3+\dim\ker t(y,y).
\]
The three tangent directions contribute the displayed summand three; the remaining map is the fiber of the preceding degree-one sheaf morphism. Generic minimum self-Ext therefore makes \(t(y,y)\) generically invertible. Since its image is contained in the image of the evaluation map \(H^0(Y,V)\otimes\mathcal O_Y\to V\), that evaluation is generically surjective, as claimed. This still leaves generically generated bundles with the nonzero \(H^1\) required by (21).

## Excluding a rank-one transverse bundle

**Proposition.** Assume the global setup, \(B\) spherical, \(\rho(Y)=1\), and \(\sigma\) numerical. Then the rank \(u\) in (18) cannot equal one. It is either zero, in which case (13) applies, or at least two.

If \(u=1\), \(V\) is a line bundle. If its numerical class is nonzero, either \(V\) or \(V^\vee\) is ample. Kodaira vanishing and Serre duality then give
\[
H^2(Y,V^\vee)=0,
\]
contradicting the nonzero extension in (18).

If \(V\) is numerically trivial, (18) gives
\[
[R]=[\mathcal O_Y]-[V]=0\quad\text{in }K_{\mathrm{num}}(Y).
\tag{23}
\]
This is impossible: \(B\) is a nonzero stable object for a numerical stability condition, so its numerical class has nonzero central charge. An equivalence, a shift, and tensoring by \(M\) transport that nonzero numerical class to \(R\). This also handles torsion line bundles.

The numerical-stability hypothesis is used in the numerically trivial case and must be retained. No assumption of simple connectedness is needed. The proposition generalizes the earlier [genus-one curve-ideal obstruction](general-curve-ideal-partner.md#exclusion-of-genus-one) to every global two-factor HN family with spherical fixed tail satisfying (1)–(2).

## Consequence for optimized mass

If (2) occurs at a presentation attaining the optimized point-image height, the generic-line branch is impossible. Equation (13) gives an equivalence from the same partner with
\[
m_\sigma\bigl(\Phi_A(k(y))\bigr)
=m_\sigma(A_y)
<m_\sigma(E_y)
\tag{24}
\]
at every point, since (2) has two nonzero HN factors. This is actual equivalence-producing descent, rather than a change of objects unconnected to partner geometry.

For a spherical fixed tail over a Picard-rank-one partner with numerical stability, a surviving optimized presentation must therefore have \(u\ge2\) in (18). Its cohomology bundle obeys (20)–(21). In particular, the rank-one transverse obstruction in [the local quiver model](general-factor-deformation-selection.md#a-local-hn-obstruction) cannot globalize under these exact hypotheses.

There are still significant uncovered cases: HN filtrations available only over an open subset; cuts not contained in one heart; several independently varying factors; non-spherical tails; and spherical tails with \(u\ge2\). No global bound on these remaining inverse-tail bundles, their determinants, or optimized masses has been proved. The separate 2026 categorical inputs are needed only when invoking attainment and finite mass sublevels, as specified in [the bounded-mass theorem](general-partner-conjugacy-bound.md).
