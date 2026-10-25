# Canonical obstruction depth and complete pencil

Date: 2026-10-25. Status: a uniform positive-cotangent vanishing bound, a finite test for first-order canonical-section extension, and formal reconstruction from a complete Lefschetz pencil. Independent mathematical review remains pending. No uniform bound on volume or on the dimension of the positive cotangent module is obtained.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(H\) be ample, and suppose \(mH\) is base point free. Then

\[
\boxed{H^1(X,\Omega_X^1(jH))=0\qquad(j>12m).}
\tag{1}
\]

Thus the group vanishes for \(j\ge13\) when \(H\) is base point free, and for \(j\ge49\) for an arbitrary ample \(H\), using base point freeness of \(4H\). Neither Picard rank one, primitivity, normal generation nor a bound on \(H^3\) is required. The constants are sufficient bounds; optimality is not asserted.

In the [canonical-completion rigidity](general-canonical-completion-rigidity.md) setting

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],\qquad
H\text{ very ample},\qquad d=H^3>3c,\quad c=c_2(X)H,
\tag{2}
\]

choose a very general smooth \(S=(t=0)\in|H|\). A first-order deformation of \(S\) extends to a deformation of the pair \((X,S)\) if and only if it extends compatibly over the fixed normal truncation \(B/(t^{13})\) of the full section ring. This is a finite test for first-order surface directions, including the mixed terms through \(\varepsilon t^{12}\). It is not a claim that all nonlinear surface obstructions vanish.

There is also a family statement with no hypothesis (2): every formal deformation of a complete Lefschetz pencil on \(X\), with its base \(\mathbf P^1\) fixed, comes uniquely from deforming \((X,H)\) and its ordered pair of sections, modulo common scalar. Singular fibers are retained in this statement.

## A bounded weight interval

Use the full section ring

\[
B=\bigoplus_{k\ge0}H^0(X,kH).
\tag{3}
\]

Kodaira vanishing, Serre duality and strictness imply that \(B\) is normal Cohen–Macaulay of dimension four, with canonical module \(\omega_B\simeq B\). Choose four general sections of \(mH\) having no common zero. They give a homogeneous Noether normalization

\[
P=\mathbf C[y_0,y_1,y_2,y_3]\subset B,
\qquad \deg y_i=m.
\tag{4}
\]

The ring \(B\) is finite free over \(P\). If its homogeneous basis weights are \(a_\nu\), graded duality

\[
\operatorname{Hom}_P(B,P(-4m))\simeq\omega_B\simeq B
\tag{5}
\]

makes their multiset invariant under \(a\mapsto4m-a\). Every basis weight is nonnegative, so

\[
0\le a_\nu\le4m.
\tag{6}
\]

The number of basis elements is \(m^3H^3\); it has not been bounded. What is uniform is their weight interval.

## Harrison cohomology gives the cutoff

Since \(P\) is smooth, transitivity identifies absolute and relative cotangent cohomology in degree at least two. Since \(B\) is \(P\)-flat and the characteristic is zero, relative cotangent cohomology is Harrison cohomology with its usual shift:

\[
T_B^2\simeq T^2_{B/P}(B)
\simeq\operatorname{Harr}^3(B/P;B).
\tag{7}
\]

These comparisons, and the Harrison cochain model, are stated in [Stevens, §§1.2–1.3](https://arxiv.org/pdf/math/0204048#page=3). The degree-three Harrison cochains form a subspace of

\[
\operatorname{Hom}_P(B\otimes_PB\otimes_PB,B).
\tag{8}
\]

A homogeneous cochain of internal degree \(-j\) sends a triple of basis elements of weights \(a_\alpha,a_\beta,a_\gamma\) into

\[
B_{a_\alpha+a_\beta+a_\gamma-j}.
\tag{9}
\]

This is zero for every triple when \(j>12m\), by (6) and nonnegative grading. Therefore the entire cochain space (8), and hence its Harrison-cohomology subquotient, vanishes in that range:

\[
\boxed{T_B^2(-j)=0\qquad(j>12m).}
\tag{10}
\]

This proof uses the actual multiplication algebra. It does not replace the smooth section ring by an arbitrary Artinian Hilbert function or assume a fixed number of generators.

## Identify the geometric module

Let \(U_B=\operatorname{Spec}B\setminus\{v\}\). It is the smooth principal \(\mathbf G_m\)-bundle of \(H^{-1}\) over \(X\). Depth four gives

\[
H^1(U_B,\mathcal O)=H^2(U_B,\mathcal O)=0,
\qquad \Gamma(U_B,\mathcal O)=B.
\tag{11}
\]

Represent the cotangent complex of \(B\) by a bounded-above complex of graded free modules. Its dual has nonnegative cohomological degrees. In total cohomological degree at most two, (11) identifies its global cohomology with the hypercohomology after restriction to \(U_B\). On that smooth locus the dual cotangent complex is just \(T_{U_B}\). Consequently

\[
T_B^2\simeq H^2(U_B,T_{U_B}).
\tag{12}
\]

The weight-\(k\) part of the pushforward of \(T_{U_B}\) is \(\mathcal A_H(kH)\), for the Atiyah extension

\[
0\longrightarrow\mathcal O_X
\longrightarrow\mathcal A_H
\longrightarrow T_X\longrightarrow0.
\tag{13}
\]

For \(j>0\), its cohomology identifies \(T_B^2(-j)\) with the kernel of

\[
H^2(X,T_X(-jH))\longrightarrow H^3(X,\mathcal O_X(-jH)).
\tag{14}
\]

By Serre duality, the dual map is multiplication of a section by the Atiyah class:

\[
H^0(X,jH)\longrightarrow H^1(X,\Omega_X^1(jH)),
\qquad s\longmapsto s\,c_1(H).
\tag{15}
\]

This map is zero. The first jet of a global section \(s\) lifts \(s\) through the principal-parts extension of \(jH\); its connecting class is \(s\,c_1(jH)=j\,s\,c_1(H)\), which vanishes. Since \(j\ne0\) in characteristic zero, (15) vanishes as well. Thus, naturally with respect to multiplication by sections,

\[
\boxed{T_B^2(-j)\simeq H^1(X,\Omega_X^1(jH))^*\qquad(j>0).}
\tag{16}
\]

Combining (10) and (16) proves (1). Base point freeness of \(4H\), used for the universal ample case, is recalled in the proof of [Gallego–Purnaprajna, Corollary 1.10](https://arxiv.org/pdf/alg-geom/9703036#page=38).

In degree zero, (13) instead gives

\[
T_B^2(0)=\ker\bigl[H^2(X,T_X)\longrightarrow H^3(X,\mathcal O_X)\bigr].
\tag{17}
\]

The dual map sends \(1\) to \(c_1(H)\), so (17) vanishes when \(\rho(X)=1\). This degree-zero vanishing will be used only in the next section.

## The finite mixed-obstruction filtration

Assume (2), with \(S\) chosen as above, and set

\[
R=B/(t),\qquad
M_j=H^1(X,\Omega_X^1(jH)),\qquad v_j=\dim M_j.
\tag{18}
\]

The existing primitive restriction argument gives surjective multiplication

\[
t:M_j\twoheadrightarrow M_{j+1}\qquad(j\ge1).
\tag{19}
\]

Together with (1), this bounds every string in the graded \(\mathbf C[t]\)-module \(M_+=\bigoplus_{j\ge1}M_j\):

\[
M_+\simeq\bigoplus_{a=1}^{v_1}\mathbf C[t]/(t^{\lambda_a}),
\qquad 1\le\lambda_a\le12,
\tag{20}
\]

where every generator starts in degree one. In particular \(\dim M_+\le12v_1\). This closes the previously uncontrolled string-length issue, while leaving the number \(v_1\) of strings unbounded by this argument.

The surface-to-pair tangent sequence from the completion note is

\[
0\longrightarrow T\operatorname{Def}(X,S)
\longrightarrow H^1(S,T_S)
\xrightarrow{\delta}M_1^*\longrightarrow0.
\tag{21}
\]

Its finite-order meaning is as follows. Let \(F^n\subset H^1(S,T_S)\) be the directions which extend to a flat first-order graded deformation of \(B/(t^n)\) over the fixed ring \(\mathbf C[t]/(t^n)\). The additional deformation parameter \(\varepsilon\) has weight zero and square zero. Then

\[
\boxed{F^n=\delta^{-1}\bigl(t^{n-1}M_n^*\bigr).}
\tag{22}
\]

Here \(t^{n-1}:M_n^*\hookrightarrow M_1^*\) is dual to the surjective multiplication in (19).

To prove (22), use the relative cotangent complex \(L_{B/\mathbf C[t]}\). Set

\[
C=R\operatorname{Hom}_B(L_{B/\mathbf C[t]},B),
\qquad
C_n=R\operatorname{Hom}_B(L_{B/\mathbf C[t]},B/(t^n)).
\tag{23}
\]

Flat cotangent base change identifies \(H^1(C_n)_0\) with the relative first-order deformations just described. In particular \(H^1(C_1)_0=T_R^1(0)=H^1(S,T_S)\); the canonical bundle deforms with its surface, so there is no extra polarization obstruction in weight zero. The coefficient sequence gives a triangle

\[
C(-n)\xrightarrow{t^n}C\longrightarrow C_n\longrightarrow C(-n)[1].
\tag{24}
\]

Relative and absolute \(T^2\) agree because the base \(\mathbf C[t]\) is smooth. Equations (16)–(17) therefore yield a surjection

\[
H^1(C_n)_0\longrightarrow M_n^*,
\tag{25}
\]

with kernel the image of \(H^1(C)_0\). Comparing (24) for \(n\) and for one sends (25) to (21) by multiplication \(t^{n-1}\). The common image of \(H^1(C)_0\) is the pair-deformation tangent space. This proves (22).

It follows that

\[
F^n/F^{n+1}
\simeq M_n^*/tM_{n+1}^*
\simeq\ker(M_n\xrightarrow{t}M_{n+1})^*.
\tag{26}
\]

In particular,

\[
\boxed{F^{13}=\ker\delta=T\operatorname{Def}(X,S).}
\tag{27}
\]

The first mixed bracket with the nonzero normal-extension class \(\kappa\in T_R^1(-1)\) is only the first step of this test. Up to sign it is the reduction of \(\delta\) to \(T_R^2(-1)\). The coefficient exact sequence makes the kernel of that reduction \(tM_2^*\), so

\[
\operatorname{rank}[-,\kappa]=v_1-v_2,
\qquad
\ker[-,\kappa]/\ker\delta\simeq M_2^*.
\tag{28}
\]

Thus checking the first bracket alone would miss any longer strings. The bound (27) gives a complete finite test for tangent directions. It does not assert that a prescribed nonlinear deformation of \(S\) extends merely because its initial tangent vector passes that test.

## A complete pencil reconstructs its ambient deformation

Let now \(X\) be any smooth strict projective Calabi–Yau threefold, let \(H\) be very ample, and take a Lefschetz pencil generated by independent sections \(s_0,s_1\). Its smooth total space is

\[
f:Y=\operatorname{Bl}_{C}X\longrightarrow\mathbf P^1,
\qquad C=(s_0=s_1=0).
\tag{29}
\]

Every formal deformation of \(f\), with \(\mathbf P^1\) fixed and with its special fiber marked, comes uniquely from deforming \((X,H)\) and the ordered pair \((s_0,s_1)\), modulo common scalar. The formal deformation space is smooth of dimension

\[
\boxed{h^{2,1}(X)+2h^0(X,H)-1.}
\tag{30}
\]

For the proof, realize \(Y\) as the incidence divisor \(D\) in \(A=X\times\mathbf P^1\), of class \(H\boxtimes\mathcal O(1)\). The embedded-pair deformation complex over the fixed base is

\[
\mathcal C=[T_{A/\mathbf P^1}\longrightarrow i_*N_{D/A}],
\tag{31}
\]

in cohomological degrees zero and one. The relative cotangent complex of the Cartier divisor gives the abstract deformation complex

\[
i_*R\mathcal Hom(L_{D/\mathbf P^1},\mathcal O_D)
=[T_{A/\mathbf P^1}|_D\longrightarrow N_{D/A}].
\tag{32}
\]

This uses the cotangent complex, so the nodal fibers are included; see [Stacks Project, Lemma 92.21.1](https://stacks.math.columbia.edu/tag/08UX) for its deformation interpretation. The kernel of the natural map (31) to (32) is

\[
T_X(-H)\boxtimes\mathcal O_{\mathbf P^1}(-1),
\tag{33}
\]

concentrated in degree zero. Its global cohomology vanishes in every degree, by Künneth and \(H^*(\mathbf P^1,\mathcal O(-1))=0\). Hence the forgetful tangent map is an isomorphism, with no infinitesimal automorphism ambiguity.

The source deformation germ is smooth. Deformations of \(X\) are unobstructed by Bogomolov–Tian–Todorov; \(H\) extends uniquely because \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\); and sections lift freely because \(H^{>0}(X,H)=0\). Deformations of the ambient product over the fixed \(\mathbf P^1\) are precisely these ambient deformations, since \(R\Gamma(\mathbf P^1,\mathcal O)=\mathbf C\). The ordered pair has \(2h^0(H)\) parameters, with one common scalar removed.

Finally, a map from this smooth germ to the abstract pencil-deformation germ with an isomorphism on tangent spaces induces a surjection of completed local rings with equal embedding dimension. Its target is regular of that dimension, so the source ring is regular and the map is an isomorphism. This proves formal completeness and (30), including uniqueness with the marking fixed.

## Remaining variation

The positive cotangent module now has uniformly bounded degree support. In the primitive regime, every first-order failure to extend a canonical surface is detected within twelve normal orders. A complete pencil also has no additional formal deformation direction beyond its ambient threefold and its sections.

None of these statements bounds \(v_1\), the number of eligible canonical surfaces, or their volume. The Noether basis still has rank \(m^3H^3\), and the dimension of the Harrison cochain space can grow with that rank. A uniform bound on the length of each obstruction string is therefore not a bound on the total obstruction space or on the deformation classes of Calabi–Yau threefolds.
