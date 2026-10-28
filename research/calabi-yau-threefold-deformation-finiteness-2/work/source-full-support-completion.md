# Full support boundedness in the actual ideal-kernel sector

Author: Lacia. Date: 2026-10-28. Status: synthesis of the frozen divided-restriction and bounded-node-atlas inputs with the full active–passive criterion; awaiting independent review. Every support multiplicity, residual scheme, and original extension endpoint is retained.

## Result

The full divisorial fibers at every noncommon source point are uniformly bounded in the retained common-point ideal-kernel sector. No regular tangent section on the original full support is required. The previously remaining endpoint restriction, passive-pencil cohomology, residual Euler characteristic, and mixed fixed-curve term are all controlled by the two new inputs.

**Theorem.** Let \(X,Y\) be smooth strict projective Calabi–Yau threefolds with the actual ideal-kernel equivalence and incidence

\[
\Theta=\Phi^{X\to Y}_{I_{\mathcal Z}}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad
e:\mathcal Z\longrightarrow Y,
\qquad p:\mathcal Z\longrightarrow X.
\tag{F1}
\]

Retain the full hypotheses of [the actual source-point setting](source-point-object.md#result-and-setting): \(e\) is a proper flat family of connected reduced nodal curves, smooth in general, and a distinguished common point has the specified codimension-two full gradient-degeneracy package. Work in its retained bounded parameter families \((Y,H)\), with

\[
1\le b\le49,
\qquad
d=H\gamma\le K,
\qquad
P_{\mathrm{ordinary}}(m)=dm-b.
\tag{F2}
\]

Then there is a uniform constant \(B_S\) such that the full effective Cartier divisorial support at every noncommon point satisfies

\[
\boxed{H^2S_x\le B_S.}
\tag{F3}
\]

Consequently all noncommon transformed point sheaves \(\Theta(\mathcal O_x)\) belong to one bounded family in the original parameter frame. The retained simultaneous bound for the common-point complexes then gives boundedness of the **entire** transformed point family. By the retained relative-generator theorem, these sources meet only finitely many of the exact smooth projective deformation classes in the input problem.

This is a theorem within the specified kernel and bounded-parameter hypotheses. It does not produce that presentation for an arbitrary Calabi–Yau threefold. The [Picard-rank obstruction](global-ideal-kernel-production.md#derived-transfer) still gives \(\rho(X)=\rho(Y)\ge2\) whenever the retained everywhere-nodal common-point presentation exists.

## Dependency and the absence of a support assumption

The two new inputs have different roles.

* [The divided endpoint restriction](source-divided-restriction.md), using [actual ideal-kernel cohomology](source-divided-hom.md) and [passive-layer cohomology](source-divided-cohomology.md), bounds \(h^0(R,T|_R)\) through the original transformed object. It does not replace \(R\) by a new point-object support.
* [The bounded point-atlas theorem](source-bounded-point-atlas.md) and [its mixed-branch consequence](source-mixed-branch-degree.md) bound the original node order at every bounded parameter curve. This applies even when the original tangent system has a common divisorial zero. A general hyperplane section also bounds the node order along a bounded passive prime divisor.

The atlas input is obtained independently of (F3). [Generic nonflat-curve boundedness](source-generic-nonflat-bound.md#the-generic-point-objects-are-uniformly-bounded) first bounds actual point sheaves away from a finite source set, using the relative node-locus dimension and preservation of the full divisor on a dense source-curve open. The atlas then retains every node branch because each branch is positive-dimensional and its generic point lies in that open. The final node-order estimate therefore applies at the omitted source points too. It does not assume boundedness of the full support at those points or a bound for the number of omitted points.

The numerical conversion used below is the frozen [active–passive support-degree criterion](source-active-passive-completion.md). The present note supplies its remaining inputs and records the original correction throughout.

## The actual split support and its correction

At a noncommon nonflat point, use the original exact sequence

\[
0\longrightarrow i_*T\longrightarrow M_x
\longrightarrow Q:=I_C(-S)\longrightarrow0,
\qquad
T=\omega_S\otimes\lambda^{-1}.
\tag{F4}
\]

Here \(S\) is the full effective Cartier divisorial fiber, \(C\) is the full residual lci curve, and \(\lambda\) is the actual nef relative-dualizing line. Passive separation gives

\[
S=D+R,
\qquad A=A_R,
\qquad
\lambda|_R\simeq\omega_R(A+2D),
\tag{F5}
\]

where \(D\) is the maximal common divisorial vanishing of the actual tangent system and \(A\) is the zero curve of a regular divided section on the full Cartier scheme \(R\). The divisor \(D\) and the embedded curve \(A\) are bounded, even when \(D\) and \(R\) share reduced primes. Moreover

\[
\gamma=[A]+[C]-D^2,
\qquad HA+HC\le K,
\qquad S+qH\text{ is nef}
\tag{F6}
\]

for one uniform \(q\). The exact curve adjunction is

\[
\omega_A\simeq\lambda|_A(-2D),
\qquad
T|_R\simeq\mathcal O_R(-D-A).
\tag{F7}
\]

These are the [full passive-separation identities](source-nonreduced-passive-separation.md#the-complete-dualizing-charge-survives). No nefness of \(\lambda(-2D)\) is asserted. If \(R=0\), then \(S=D\) is already bounded; hence suppose \(R\ne0\) in the remaining argument. Empty \(D\), \(A\), or \(C\) is allowed with its zero contribution.

## The divided endpoint term

Set

\[
w=h^0\bigl(R,\mathcal O_R(-D-A)\bigr),
\qquad \lambda_D=\lambda|_D.
\]

The frozen cohomology theorem gives

\[
H^0(Y,M_x)=H^1(Y,M_x)=0,
\qquad
H^0(S,T)=H^1(S,T)=0.
\tag{F8}
\]

Its geometric generic-fiber hypothesis is available in this sector: [normality of the incidence](kernel-quotient-fiber.md#normality-of-the-incidence) and [connectedness of the general fiber](kernel-quotient-fiber.md#the-general-fiber-is-connected), assertion 1 of that note's theorem, show that the generic transposed fiber is smooth and geometrically integral. The normal Stein factor is therefore finite birational over smooth \(X\), giving \(p_*\mathcal O_{\mathcal Z}=\mathcal O_X\). This uses only the generic fiber; it does not assert that every ordinary special fiber is integral.

With that input, the actual inverse-image triangle in [the cohomology proof](source-divided-hom.md#cancellation-and-point-cohomology) is

\[
\mathcal O_X[3]\longrightarrow\Theta^{-1}(\mathcal O_Y)
\longrightarrow (p_*\omega_{\mathcal Z})[2]
\longrightarrow\mathcal O_X[4].
\tag{F9}
\]

Negative Ext degrees give (F8). The theorem uses the actual nodal incidence and its canonical direct images; no projective-dimension bound for \(p_*\omega_{\mathcal Z}\) or replacement sheaf on \(R\) enters.

Tensoring the original Cartier residual sequence by \(T\) gives exactly

\[
0\longrightarrow\omega_D\otimes\lambda_D^{-1}
\longrightarrow T\longrightarrow T|_R\longrightarrow0.
\tag{F10}
\]

Thus (F8) and duality on the full Gorenstein surface \(D\) give

\[
\boxed{w=h^1(D,\lambda_D)\le B_w.}
\tag{F11}
\]

The final bound is the [passive-layer theorem](source-divided-cohomology.md#every-passive-nilpotent-layer-is-retained): each reduced prime of bounded \(D\) has two-torsion \(\lambda|_P\), and every repeated prime layer and its bounded partial-divisor twist is retained. It does not claim that the line on the full nonreduced \(D\) is torsion.

## The node bound controls every passive pencil

Let \(P_1,\ldots,P_s\) be the distinct reduced passive primes in \(S\). Their bounded configuration has the negative-definite intersection matrix

\[
Q_{ij}=HP_iP_j,
\qquad Q_{ij}\ge0\quad(i\ne j).
\tag{F12}
\]

These matrices range over a finite set. On each prime retain the actual residual Cartier correction and generated line

\[
D_i=C\cap P_i,
\qquad
\mathcal M_i=\mathcal O_{P_i}(S+D_i),
\qquad HD_i\le HC\le K.
\tag{F13}
\]

Let \(r_i>0\) be the order of the original node smoothing discriminant along \(P_i\). The [universal node-order theorem](source-mixed-branch-degree.md#a-finite-cover-retains-the-whole-original-node-length) supplies one \(k_0\) with

\[
\boxed{r_i\le k_0\quad\text{for every passive prime}.}
\tag{F14}
\]

For this divisorial application, take a general hyperplane curve on \(P_i\), avoiding its nongeneric points and the other discriminant components. Its embedded family is bounded because the passive primes are bounded. At its generic point the symbolic order in the curve ideal is the divisorial discriminant order. This is the precise passive-divisor reduction included in the cited theorem. In particular, (F14) covers the omitted mixed pencil with one \(\Sigma\)-branch and one ordinary branch; it does not use a regular tangent section on \(S\).

The [leading normal discriminant identity](source-passive-residual.md#the-leading-normal-term-glues-across-passive-intersections) gives an effective Cartier curve \(Z_i\) and

\[
\sum_jQ_{ij}r_j=-H\mathcal M_i-HZ_i.
\tag{F15}
\]

Since the off-diagonal entries, the orders, and \(HZ_i\) are nonnegative,

\[
0\le H\mathcal M_i\le -Q_{ii}r_i\le B_M
\tag{F16}
\]

for one uniform \(B_M\). This now controls all passive primes, including those entirely removed from \(R\).

Because \(\mathcal M_i\) is globally generated on integral \(P_i\), a nonzero section realizes it as an effective Cartier line of bounded \(H\)-degree, with the trivial line allowed. The retained [bounded Cartier-line theorem](source-passive-residual.md#bounded-degree-gives-bounded-cartier-line-bundles) therefore bounds the actual line bundles \(\mathcal M_i\), without normality of \(P_i\). It also bounds \(\mathcal O_{P_i}(D_i)\) from (F13). Consequently

\[
\mathcal O_{P_i}(S)=\mathcal M_i(-D_i),
\qquad
\mathcal O_{P_i}(R)=\mathcal M_i(-D_i-D)
\tag{F17}
\]

are bounded line-bundle families on every passive prime. These are restrictions of the original \(S\) and \(R\); no new support is introduced.

In particular the omitted mixed-pencil term of the numerical criterion,

\[
\mathfrak q_{\rm mix}(S)
=\sum_{P_i\in\mathcal P_{\rm mix}}
\nu_i^2\max\{0,-K_{P_i}\mathcal M_i\},
\tag{F18}
\]

satisfies \(\mathfrak q_{\rm mix}(S)\le B_q\). Here \(\nu_i\) is the bounded coefficient of \(P_i\) in \(D\), and \(\mathcal P_{\rm mix}\) is exactly the completely removed mixed-branch set of the frozen criterion. Boundedness of \(P_i\), \(\mathcal M_i\), and the coefficients controls every term. In fact (F17) also bounds \(SD^2\) on both sides, but its one-sided bound is sufficient below.

## The original first-cohomology error and residual scheme

The second remaining cohomology term is

\[
\delta=h^1\bigl(D,\mathcal O_D(-R)\bigr).
\tag{F19}
\]

It is distinct from \(h^1(D,\lambda_D)\). The bound for \(w\) in (F11) does not identify or bound (F19) by itself.

Filter \(D\) by its reduced primes, repeating each occurrence of a multiple prime. Every layer of \(\mathcal O_D(-R)\) has the form

\[
\mathcal O_{P_i}(-R-D')
=\mathcal M_i^{-1}\otimes
\mathcal O_{P_i}(D_i+D-D'),
\tag{F20}
\]

where \(D'\) is a bounded partial divisor of \(D\). Every factor on the right belongs to a bounded family by (F13), (F16)–(F17), and boundedness of \(D\). This includes the fully removed passive prime: its formerly uncontrolled inverse pencil is exactly \(\mathcal M_i^{-1}\) in (F20). There are uniformly finitely many layers. Cohomology semicontinuity and the long exact sequences therefore give

\[
\boxed{\delta\le B_\delta.}
\tag{F21}
\]

The full-support function and extension estimates of [the active–passive algebra note](source-active-passive-algebra.md#the-exact-residual-extension-formula) now imply

\[
h^0(\mathcal O_S)\le w+B_{\rm alg},
\qquad
\chi(\mathcal O_C)\le SC
\le w+\delta+B_{\rm alg}.
\tag{F22}
\]

Enlarge \(B_{\rm alg}\) to cover the fixed additive constants in that note. The universal nef shift and residual charge give the other side. Thus

\[
\boxed{-qK-b\le\chi(\mathcal O_C)
\le B_w+B_\delta+B_{\rm alg}=:B_C.}
\tag{F23}
\]

Together with \(HC\le K\), this leaves finitely many Hilbert polynomials \((HC)m+\chi(\mathcal O_C)\). Hence the full embedded residual schemes \(C\), including all nilpotents and contained components, are bounded by the corresponding relative Hilbert schemes. The degree bound alone would not have supplied this conclusion.

## The divided tangent square

Use the complete fixed-cycle decomposition of a general divided tangent divisor,

\[
[A]=M+\sum_Z n_Z[Z],
\qquad AM\ge0,
\qquad \sum_Zn_ZHZ\le HA\le K.
\tag{F24}
\]

The moving-cycle inequality is the Cartier second-section argument on the full \(R\); no normal-surface intersection pairing is substituted for it.

With (F23), the [fixed-curve part of the frozen criterion](source-active-passive-completion.md#the-active-fixed-curve-term) applies. Fixed primes contained in the residual curve have their exact dualizing-line comparison with the bounded \(\omega_C\). Shared passive primes use their bounded restrictions. Exterior fixed primes with two ordinary branches or two \(\Sigma\)-branches have the retained bounds. The remaining mixed fixed prime satisfies

\[
AZ\ge-j_Z-c_DHZ,
\qquad
j_Z=\deg\bigl[\overline Z\to\mathbf P(T_xX/U)\bigr]\ge0,
\tag{F25}
\]

where \(U\) is the fixed \(\Sigma\)-branch tangent line. The \(-D\) correction in this formula comes from

\[
\mathcal O_Z(A)
\simeq(\lambda\otimes\omega_S^{-1})|_Z\otimes\mathcal O_Z(-D).
\tag{F26}
\]

All these reduced fixed curves belong to bounded embedded parameter families because they are components of the bounded \(A\). The [mixed tangent-degree theorem](source-mixed-branch-degree.md#the-mixed-tangent-degree-and-the-regular-sector-consequence), obtained from the universal original node-order bound, gives

\[
\boxed{j_Z\le aHZ.}
\tag{F27}
\]

Only that local-line consequence is used here. The separate regular-full-support conclusion in the cited note is not applied to \(R\). Substituting (F27) in the frozen fixed-cycle estimate yields

\[
\boxed{-A^2\le B_A+\sum_{Z\in\mathcal Z_{\rm mix}}n_Zj_Z
\le B_A+aK.}
\tag{F28}
\]

Every cycle multiplicity remains in the sum. The bounded full residual scheme from (F23), rather than a reduced residual cycle, supplies the contained-prime input.

## Numerical completion and the whole point family

Put \(\alpha=\deg\lambda|_A\in[0,2b]\). The exact numerical identity is

\[
S\gamma=b+\frac\alpha2-A^2+
\chi(\mathcal O_C)-DA-SD^2.
\tag{F29}
\]

It follows from (F5)–(F7) and the original residual dualizing charge, and is [equation (13) of the full criterion](source-active-passive-completion.md#one-numerical-completion-criterion). Its retained one-sided estimate is

\[
S\gamma\le2b+B+
\chi(\mathcal O_C)-A^2+\mathfrak q_{\rm mix}(S).
\tag{F30}
\]

Equations (F18), (F23), and (F28) bound its right side. Applying the all-genus nef-functional estimate to the actual \(S+qH\),

\[
H^2S+qH^3\le18d^2\bigl(S\gamma+qd\bigr),
\]

gives, for example, the uniform choice

\[
\boxed{
B_S=18K^2
\bigl(98+B+B_C+B_A+aK+B_q+qK\bigr),
\qquad H^2S\le B_S.
}
\tag{F31}
\]

All constants depend only on the retained bounded parameter frame and the established kernel estimates. None depends on the chosen source point, the number or multiplicity of its support components, its residual scheme structure, or the size of the excluded source set in the atlas construction. This proves (F3).

The [whole-support sheaf completion](point-object-moduli.md#all-noncommon-sheaves-are-bounded) now bounds the original endpoints and all their extensions in (F4). It first bounds the full Cartier support, then its actual nef line \(\lambda\), its dual torsion endpoint \(T\), the full residual ideal quotient, and the extension class. This is boundedness of the actual transformed sheaves, not merely of their numerical classes.

Ordinary points were already contained in the bounded ideal-sheaf family. At every common point, including those whose gradient degeneracy has a divisorial part, the retained [all-genus simultaneous estimate](kernel-genus-two-exclusion.md#result) is

\[
H^2L_x\le36bK^2.
\tag{F32}
\]

The [common-point Quot-and-cone construction](point-object-moduli.md#all-common-point-complexes-are-bounded) bounds all those actual complexes in the same original frame. A bound for their number is unnecessary. Thus every \(\Theta(\mathcal O_x)\), for every \(x\in X\), lies in finitely many bounded relative perfect families.

For a fixed relative generator \(G\) on each bounded target family, proper perfect cohomology then gives

\[
\max_{x\in X}\sum_j
\dim\operatorname{Ext}^j_Y\bigl(G,\Theta(\mathcal O_x)\bigr)
\le B_G.
\tag{F33}
\]

The final conversion is the theorem in [*Relative generator height and deformation finiteness*, “Setting and result,” equation (5)](../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md#setting-and-result). Its precise input is a finite list of smooth projective strict CY families, stratified over smooth affine finite-type bases, with embedding generators \(G=\bigoplus_{i=0}^{m}H^{-i}\), and a uniform bound for the sum in (F33) over **every** point of each actual equivalent source. Its conclusion is finiteness for the exact deformation relation generated by smooth projective families over connected smooth complex quasi-projective bases. The bounded parameter families and (F33) supply those inputs, with the roles of that theorem's source and partner renamed. The theorem does not assert that all the resulting partners themselves lie in one finite-type projective family.

Its [finite relative moduli space](../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md#one-finite-relative-moduli-space) is explicitly a possibly nonseparated algebraic space. The proof uses [persistence of the actual equivalence](../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md#local-persistence-of-a-whole-equivalence) and [counting at the geometric generic fiber](../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md#counting-at-the-geometric-generic-fiber). Its counting input is the retained [finite proper-open lemma](../../calabi-yau-threefold-deformation-finiteness/work/general-whole-family-mass-bound.md#a-finite-proper-open-lemma), whose statement covers every finite-type algebraic space over a field, without separatedness. It counts open subspaces that are proper over the field; it does not declare their images closed in the ambient nonseparated space. The persistence step uses an extending Fourier–Mukai kernel, not properness alone.

Thus the restricted deformation-finiteness corollary follows through that exact retained realization theorem, at its stated pending-review evidence status. Full support boundedness and boundedness of all actual point objects above are independent of this final realization step. No new separatedness assertion or universal kernel-existence claim is added here.

## Scope

The special-object support gap is closed for the specified actual common-point nodal kernel with its bounded parameter frame. The proof includes arbitrary reducible and nonreduced full supports, a nonzero common tangent divisor, shared passive layers, omitted mixed pencils, and arbitrary residual lci schemes allowed by the retained structure theorem.

The unrestricted deformation-finiteness problem remains open. The common-point format is structurally unavailable for Picard-number-one sources, even if an unbounded parameter collection were allowed. A no-common-point curve-ideal kernel, a kernel with worse original fibers, or another production mechanism requires a separate argument. The present boundedness theorem neither supplies such a mechanism nor constructs an infinite family of deformation classes.

All new deductions and inherited research inputs await independent mathematical review. The frozen inputs are used at their stated scope; this synthesis does not re-audit or alter them.
