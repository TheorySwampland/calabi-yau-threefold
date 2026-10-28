# Singular canonical cap and local deformation

Author: Lacia. Date: 2026-10-28. Status: an actual relative obstruction criterion, an isolated-lci Hodge implication, and a crepant-resolution production theorem; new deductions await independent review.

## Result

Let \(W\) be a normal projective canonical Gorenstein Fano fourfold, and let

\[
X\in|-K_W|
\]

be a smooth strict Calabi–Yau threefold such that \(W\) is smooth on a neighborhood of \(X\). Write \(N=(-K_W)|_X\), an ample line bundle. The singular locus of \(W\) is necessarily finite: it is proper and contained in the affine complement of the ample divisor \(X\).

**Theorem.** Each of the following conditions makes the image of the boundary map

\[
r:\operatorname{Def}(W,X)\longrightarrow\operatorname{Def}(X,N)
\tag{1}
\]

contain a neighborhood of \((X,N)\).

* \(H^2(W,\Omega_W^{[1]})=0\).
* \(W\) is locally a complete intersection and \(\operatorname{Gr}_F^1H^3(W,\mathbf C)=0\); in particular, it suffices that \(b_3(W)=0\).
* There is an actual smooth projective crepant resolution \(f:Y\to W\) with \(b_3(Y)=0\).

In the first two cases, (1) is formally smooth for arbitrary flat deformations of the Cartier pair. The third case constructs an actual family of canonical Gorenstein Fano caps over a full local boundary neighborhood; it does not assert formal smoothness for every deformation of the singular pair \((W,X)\).

The first criterion is exactly the vanishing of the relative obstruction space

\[
\boxed{
\operatorname{Ext}^2_W(L_W,\omega_W)
\simeq H^2(W,\Omega_W^1)^\vee
\simeq H^2(W,\Omega_W^{[1]})^\vee.
}
\tag{2}
\]

The second criterion uses an injection, not an assumed singular Hodge decomposition:

\[
\boxed{
H^2(W,\Omega_W^1)
\hookrightarrow \operatorname{Gr}_F^1H^3(W,\mathbf C)
\qquad\text{for an isolated-lci fourfold.}
}
\tag{3}
\]

Neither a crepant resolution nor the stronger 1-Du Bois condition is required for (3). No assertion that \(b_3(W)=0\) suffices for arbitrary non-lci canonical singularities is made.

This extends the local production mechanism in the frozen [smooth-cap note](primitive-canonical-production.md#local-production-from-a-smooth-cap). It supplies sufficient conditions at an already existing singular cap, not a construction of a cap in every Calabi–Yau deformation class.

## The relative deformation complex

All cotangent complexes in this section are over \(\mathbf C\). Let \(i:X\hookrightarrow W\). Put

\[
\begin{aligned}
A&=R\operatorname{Hom}_W(L_W,\mathcal O_W),\\
B&=R\operatorname{Hom}_X(Li^*L_W,\mathcal O_X),\\
D&=R\Gamma(X,T_X).
\end{aligned}
\tag{4}
\]

Deforming the closed embedding while allowing both its source and target to deform has tangent complex

\[
C=A\mathop{\times}\limits_B^h D.
\tag{5}
\]

This is the Cartier-pair deformation problem: being an effective Cartier divisor is preserved in the flat infinitesimal deformations under consideration. Cotangent transitivity along the smooth divisor gives

\[
D\longrightarrow B\longrightarrow R\Gamma(X,N)
\longrightarrow D[1].
\tag{6}
\]

Consequently \(C\) is also the homotopy fiber of \(A\to R\Gamma(X,N)\). A primary construction for singular Cartier pairs is [Corti–Hacking–Petracci, *Smoothing Gorenstein toric Fano 3-folds*, Appendix B, Proposition B.14 and triangle (B.8), printed pp. 41–42](https://arxiv.org/pdf/2412.06500v1#page=41). Their construction uses the morphism to \([\mathbf A^1/\mathbf G_m]\) classifying a line bundle and its section; its deformation-complex statement is not restricted to the threefold application in the paper's title.

Apply \(R\operatorname{Hom}_W(L_W,-)\) to the Cartier ideal sequence. Since \(\mathcal O_W(-X)=\omega_W\), the fiber of \(A\to B\) is

\[
F=R\operatorname{Hom}_W(L_W,\omega_W).
\]

Together with (5), this gives the actual relative tangent-obstruction triangle

\[
F\longrightarrow C\longrightarrow D\longrightarrow F[1].
\tag{7}
\]

For the deformation-theoretic content, rather than only its cohomological shadow, use [Pridham, *Derived deformations of schemes*, Proposition 3.18 and Example 3.20, printed pp. 13–14](https://www.maths.ed.ac.uk/~jpridham/ddt2.pdf#page=14). For a diagram \(Z\to Y\to S\) with the composite fixed, his relative coefficient complex is \(\operatorname{cone}(\mathcal O_Y\to Rg_*\mathcal O_Z)[-1]\). Here that coefficient is exactly \(\mathcal I_X=\omega_W\). Thus the relative automorphism, tangent and obstruction groups are \(\operatorname{Ext}^j_W(L_W,\omega_W)\), for \(j=0,1,2\).

In particular, vanishing of the group in (2) gives lifts across every small Artin extension. No unobstructedness theorem for singular logarithmic Calabi–Yau pairs is being used. The relevant part of the cohomology sequence is

\[
\operatorname{Ext}^1_W(L_W,\omega_W)
\longrightarrow T^1_{(W,X)}
\longrightarrow H^1(X,T_X)
\xrightarrow{\partial}
\operatorname{Ext}^2_W(L_W,\omega_W).
\tag{8}
\]

Surjectivity on tangent spaces says only that \(\partial=0\). It is weaker than the obstruction-space vanishing used here. Conversely, the vanishing criterion is sufficient, not necessary, for either formal smoothness or an open image.

## Duality and the local singularity term

The Gorenstein fourfold is Cohen–Macaulay, with dualizing complex \(\omega_W[4]\). Proper duality, in the form valid for an arbitrary quasicoherent derived complex, gives

\[
\operatorname{Ext}^2_W(L_W,\omega_W)
\simeq \mathbb H^2(W,L_W)^\vee.
\tag{9}
\]

The precise primary interface is [Stacks Project, Lemma 48.27.5, part 3, tag 0FVZ](https://stacks.math.columbia.edu/tag/0FVZ). Every negative cohomology sheaf of \(L_W\) is supported on the finite singular locus, while \(\mathcal H^0(L_W)=\Omega_W^1\). The negative truncation therefore has no positive hypercohomology. This proves \(\mathbb H^2(W,L_W)=H^2(W,\Omega_W^1)\), without a perfectness or lci assumption on \(L_W\).

The kernel and cokernel of \(\Omega_W^1\to\Omega_W^{[1]}\) likewise have finite support. Factoring this map through its image and taking the two long cohomology sequences identifies their degree-two cohomology. This proves (2).

There is a different useful description of the obstruction group. Write

\[
\mathcal T_W^q=\mathcal E xt^q_W(L_W,\mathcal O_W).
\]

For \(q>0\), these sheaves have finite support. If \(W\) is lci, \(L_W\) has perfect amplitude \([-1,0]\), and the local-to-global spectral sequence gives

\[
\operatorname{Ext}^2_W(L_W,\omega_W)
\simeq
\operatorname{coker}\!\left[
H^0(W,\mathcal T_W^1\otimes\omega_W)
\xrightarrow{d_2}
H^2(W,T_W\otimes\omega_W)
\right].
\tag{10}
\]

For arbitrary isolated singularities, the same spectral sequence instead gives a short exact sequence

\[
\begin{aligned}
0\longrightarrow\operatorname{coker}(d_2)
&\longrightarrow\operatorname{Ext}^2_W(L_W,\omega_W)\\
&\longrightarrow
\ker\!\left[
H^0(W,\mathcal T_W^2\otimes\omega_W)
\xrightarrow{d_3}
H^3(W,T_W\otimes\omega_W)
\right]\longrightarrow0.
\end{aligned}
\tag{11}
\]

Here \(d_3\) is the actual spectral-sequence differential. Formula (11) records the local second-cotangent term rather than discarding it.

Locally trivial deformations constitute a separate deformation problem. Their relative tangent-obstruction complex is \(R\Gamma(W,T_W\otimes\omega_W)\), so

\[
H^2(W,T_W\otimes\omega_W)
=H^2(W,\Omega_W^{[3]})=0
\tag{12}
\]

is a sufficient criterion while keeping the singularity germs fixed. The equality follows by contraction on the smooth locus and reflexive extension. The group in (12) is not being substituted for the arbitrary-deformation group in (2); local singularity deformations can pay the cokernel term in (10).

## The isolated-lci Hodge injection

Let \(W\) for this section be any proper complex fourfold with isolated lci singularities. Let \(\underline\Omega_W^1\) denote the degree-one graded piece of the Deligne–Du Bois complex, with its usual shift convention so that it equals \(\Omega_W^1\) on a smooth variety. For a good resolution \(\pi:\widetilde W\to W\), with reduced exceptional SNC divisor \(E\), the finite singular locus gives

\[
\underline\Omega_W^1
\simeq R\pi_*\Omega^1_{\widetilde W}(\log E)(-E).
\tag{13}
\]

The source is [Friedman–Laza, *Higher Du Bois and higher rational singularities*, Theorem 3.1 and Remark 3.20, printed pp. 10 and 13](https://arxiv.org/pdf/2205.04729v5#page=13). The same remark, with \(p=k=1\) and \(4\ge2k+1\), identifies the degree-zero comparison:

\[
\Omega_W^1\xrightarrow{\sim}
\mathcal H^0(\underline\Omega_W^1).
\tag{14}
\]

For an isolated complete intersection of dimension \(n\), Steenbrink's Du Bois invariant

\[
b^{p,q}
=\dim H^q\!\left(\widetilde U,
\Omega^p_{\widetilde U}(\log E)(-E)\right),
\qquad q>0,
\]

vanishes unless \(p+q\in\{n-1,n\}\). This is [Steenbrink, *Du Bois invariants of isolated complete intersection singularities*, Theorem 5, printed p. 1373](https://www.numdam.org/item/AIF_1997__47_5_1367_0.pdf#page=8); the invariant is defined on printed p. 1368. The theorem has no rationality hypothesis. Taking \(n=4\), \(p=q=1\), gives

\[
\mathcal H^1(\underline\Omega_W^1)=0.
\tag{15}
\]

By (14)–(15), the comparison cone

\[
Q=\operatorname{cone}
\left(\Omega_W^1\longrightarrow\underline\Omega_W^1\right)
\]

lies in \(D^{\ge2}\). In particular \(\mathbb H^1(W,Q)=0\), so the comparison long exact sequence gives an injection

\[
H^2(W,\Omega_W^1)
\hookrightarrow\mathbb H^2(W,\underline\Omega_W^1).
\tag{16}
\]

Proper Du Bois Hodge–de Rham degeneration identifies the target with \(\operatorname{Gr}_F^1H^3(W,\mathbf C)\); see [Friedman–Laza, Theorem 3.2, printed p. 10](https://arxiv.org/pdf/2205.04729v5#page=10). This proves (3), and hence the second case of the theorem. The argument uses the actual ordinary cohomology and its mixed Hodge filtration, not an identification with intersection cohomology.

Full 1-Du Bois singularities would make the whole comparison in (14) a quasi-isomorphism, but are more than this argument needs. For example, the local fourfold hypersurface

\[
z_0^4+z_1^4+z_2^4+z_3^4+z_4^4=0
\tag{17}
\]

has an isolated canonical singularity: its ordinary blowup has smooth exceptional quartic threefold and discrepancy zero. Its minimal exponent is \(5/4<2\), so it is not 1-Du Bois, by [Friedman–Laza, Proposition 1.9 and Example 3.7](https://arxiv.org/pdf/2205.04729v5#page=3). This local example explains why the distinction matters; it is not a counterexample to (3), and no global cap counterexample is inferred from it.

## From formal lifting to an actual cap

Suppose the obstruction group in (2) vanishes. The strict smooth Calabi–Yau boundary has unobstructed deformations, and its normal line bundle extends uniquely locally because \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Thus the polarized and unpolarized local boundary deformation bases agree.

The singular Fano variety satisfies \(H^j(W,\mathcal O_W)=0\) for \(j>0\), by Kawamata–Viehweg vanishing for its canonical, hence klt, singularities. A sufficiently positive projective polarization extends over infinitesimal deformations, and its sections lift after taking a sufficiently high power. Hilbert and flag-Hilbert presentations therefore provide local finite-type algebraic presentations of the proper Cartier-pair problem. Formal smoothness from (7) gives smoothness on these presentations and an actual open boundary image; the applicable scheme criterion is [Stacks Project, Lemma 37.11.7, tag 02H6](https://stacks.math.columbia.edu/tag/02H6).

The resulting nearby pairs remain caps. Here are the properties that need to be retained.

* A flat deformation of the Gorenstein central fiber is relatively Gorenstein near that fiber. In a proper family the open Gorenstein locus contains the whole central fiber, so one shrink of the base makes the relative dualizing sheaf invertible everywhere. See [Stacks Project, Lemma 48.25.11](https://stacks.math.columbia.edu/tag/0C02).
* The line bundle \(M=\omega_{\mathcal W/S}(\mathcal X)\) has central restriction \(\mathcal O_W\). Vanishing of higher cohomology of \(\mathcal O_W\), cohomology and base change, and the evaluation map from the rank-one pushforward show that \(M\) is pulled back from the base after shrinking. On a local base this yields \(\omega_{\mathcal W/S}(\mathcal X)\simeq\mathcal O_{\mathcal W}\).
* Ampleness of \(-K\), smoothness of the boundary, and smoothness of the ambient family near the boundary are open. Canonical singularities persist under deformation by [Kawamata, *Deformations of canonical singularities*, Main Theorem](https://arxiv.org/pdf/alg-geom/9712018v2#page=1). The smooth local deformation base supplied above is within the usual deformation setting of that theorem, with its curve statement applied locally.

The construction therefore produces canonical Gorenstein Fano fourfolds with the required smooth anticanonical divisor and its transported ample normal line. It is not merely a formal deformation of an unspecified singular scheme.

## Production through a crepant resolution

Assume now that an actual smooth projective crepant resolution \(f:Y\to W\) exists and that \(b_3(Y)=0\). Identify \(X\) with its strict transform. The exceptional locus is disjoint from \(X\), and

\[
A:=-K_Y=f^*(-K_W),\qquad X\in|A|.
\tag{18}
\]

Thus \(A\) is nef, big and semiample, while \(A|_X=N\) is ample. These are properties of this supplied resolution; no resolution is produced for an arbitrary canonical singularity.

For the smooth pair \((Y,X)\), the relative obstruction group is

\[
H^2(Y,T_Y(-X))
=H^2(Y,\Omega_Y^3)
=H^{3,2}(Y)=0.
\tag{19}
\]

The last equality follows from hard Lefschetz on the smooth projective fourfold, which identifies \(H^5(Y,\mathbf C)\) with \(H^3(Y,\mathbf C)\). Therefore every sufficiently small deformation of \((X,N)\) comes from an actual smooth projective pair \((Y_s,X_s)\). Projectivity persists because \(H^2(Y,\mathcal O_Y)=0\), so an ample polarization extends and remains ample. As above, \(K_{Y_s}+X_s\sim0\), and \(N_s=(-K_{Y_s})|_{X_s}\) stays ample.

It remains to construct the full canonical cap, including flatness and index one. Write \(q:\mathcal Y\to S\) for a sufficiently small such smooth projective pair family, and \(\mathcal A=-K_{\mathcal Y/S}\).

### Anticanonical generation

Choose \(M>0\) with \(MA\) globally generated. Kawamata–Viehweg vanishing on the central weak Fano variety gives

\[
H^j(Y,nA)=0\qquad(j>0,\ n\ge0),
\tag{20}
\]

since \(nA=K_Y+(n+1)A\). Base change for \(M\mathcal A\) and openness of surjectivity of its evaluation map make \(M A_s\) globally generated on all fibers after one shrink. Hence every \(A_s\) is nef. Its top self-intersection is the constant positive number \(A^4\), so it is big. Kawamata–Viehweg vanishing now proves (20) on every fiber for every \(n\ge0\); no intersection of infinitely many open neighborhoods is being taken.

Consequently every graded piece of

\[
\mathcal B=\bigoplus_{n\ge0}q_*\mathcal A^n
\tag{21}
\]

is locally free and commutes with base change. Relative semiampleness makes this algebra finitely generated. Form the full relative section model

\[
p:\mathcal W=\operatorname{Proj}_S\mathcal B\longrightarrow S.
\tag{22}
\]

Its fibers are the anticanonical models \(W_s=\operatorname{Proj}R(Y_s,A_s)\), with birational contractions \(f_s:Y_s\to W_s\), and \(W_0=W\).

### Flatness and Cartierness

Flatness in (22) follows directly from (21). On a homogeneous Proj chart \(D_+(u)\), with \(\deg u=e>0\), the degree-zero localized algebra is the filtered colimit of the flat modules \(\mathcal B_{ke}\), with transition maps multiplication by \(u\). It is therefore flat over the base. These charts cover \(\mathcal W\).

The normality of each \(W_s\) follows from the full section ring of the normal variety \(Y_s\). Since \(p\) is proper, flat and of finite presentation, and its central fiber is Gorenstein, Gorenstein openness permits a further shrink for which every \(W_s\) is Gorenstein. In particular \(K_{W_s}\) is actually Cartier. A Veronese algebra by itself would not establish this index-one assertion.

Choose a common sufficiently divisible integer \(M'\) for which \(\mathcal O_{W_s}(M')\) is ample and

\[
f_s^*\mathcal O_{W_s}(M')=M'A_s.
\]

On the locus where \(f_s\) is an isomorphism, this is \(-M'K_{W_s}\). The omitted subset of the normal target has codimension at least two, so the two invertible sheaves agree everywhere:

\[
\mathcal O_{W_s}(M')\simeq\mathcal O_{W_s}(-M'K_{W_s}).
\tag{23}
\]

The divisor \(K_{Y_s}-f_s^*K_{W_s}\) is exceptional and numerically trivial over \(W_s\). The negativity lemma, applied to it and to its negative, gives

\[
K_{Y_s}=f_s^*K_{W_s}.
\tag{24}
\]

Thus \(W_s\) is canonical, and (23) makes \(-K_{W_s}\) ample. Moreover \(A_s=f_s^*(-K_{W_s})\), so projection formula gives

\[
(f_s)_*A_s=\mathcal O_{W_s}(-K_{W_s}).
\tag{25}
\]

This identifies the degree-one sheaf of the full section model with the genuine anticanonical line bundle; index one has been recovered, rather than assumed from semiampleness.

### The boundary on the contracted model

Let \(z_s\in H^0(Y_s,A_s)\) define \(X_s\). Vanishing (20), including \(n=0\), gives the exact graded restriction identity

\[
R(Y_s,A_s)/(z_s)
\simeq R(X_s,A_s|_{X_s})
\tag{26}
\]

in the original grading. Since \(A_s|_{X_s}=N_s\) is ample, the Proj of the right side is exactly \(X_s\). By (25), its image is a Cartier anticanonical divisor in \(W_s\).

For completeness, the contraction is an isomorphism near this divisor. If a contracted curve \(C\) met \(X_s\) without being contained in it, effectivity would give \(X_sC>0\), contradicting \(X_sC=A_sC=0\). If \(C\subset X_s\), then \(A_sC=N_sC>0\), again a contradiction. The contraction has connected fibers; every point of a positive-dimensional fiber lies on a positive-dimensional component and hence on a curve. Thus no exceptional fiber meets \(X_s\). A birational contraction to a normal target is an isomorphism on the remaining quasi-finite locus. Therefore \(W_s\) is smooth near \(X_s\), and its normal line is the transported \(N_s\).

Equations (22)–(26) construct an actual family of the required singular caps over a full local boundary neighborhood. They prove the third case of the theorem. The construction does not require deformations of an arbitrary given singular cap to lift to the chosen resolution, which is why formal smoothness of the whole map (1) is not claimed in this third case.

## Consequence and remaining scope

The frozen [Tonoli deformation-class note](primitive-cap-deformation-class.md) constructs a proper closed negative-cohomology jump locus on its connected marked polarized moduli component. Any compatible canonical cap with normal line a positive power of that marked polarization lies in the jump locus. A cap satisfying any criterion above would instead supply a nonempty open boundary neighborhood of such caps, which cannot lie inside that proper closed locus.

Therefore, on that marked polarization component, no compatible cap with normal line \(rL\), \(r>0\), can satisfy any of the three sufficient conditions. In particular this excludes isolated-lci caps with \(b_3(W)=0\), and caps admitting a smooth projective crepant resolution with \(b_3(Y)=0\), on that branch.

The singular-cap theorem does not establish simple connectivity or identify Picard torsion of the Tonoli class. Its last consequence is thus stated for the actual transported line bundle, not silently extended to every torsion twist \(rL\otimes T\). The earlier smooth-cap class-level exclusion has its own topology argument and remains unchanged.

General non-lci caps with nonzero obstruction group, lci caps with nonzero relevant third-cohomology Hodge piece, and caps outside the supplied crepant-resolution condition may still have special boundary images. A nonzero obstruction group does not prove that an actual obstruction occurs. No singular cap for a Tonoli representative is constructed or excluded in those remaining sectors, and the one-capped-representative production problem for all required deformation classes remains open.
