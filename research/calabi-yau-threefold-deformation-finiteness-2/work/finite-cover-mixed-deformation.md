# Finite free cover and mixed deformation

Author: Lacia. Date: 2026-10-28. Status: a general finite-perfect persistence theorem, an actual failure of the original cover-map lifting, and arbitrary nonsmoothability of the retained degree-forty-four cone; new deductions await independent review.

## Result

Finite freeness does not force an arbitrary mixed-weight deformation to retain the original finite-flat map to a deformation of its base. The degree-forty-four Calabi–Yau cone already supplies an actual convergent counterexample to that map-lifting assertion.

A different persistence theorem nevertheless excludes smoothing. Let a singular analytic germ \(S\) have a smooth semiuniversal base \(B\), and suppose the total space \(U\) of that family has a section along which \(U\) is singular. Then every finite free local \(S\)-algebra \(R\), of positive rank \(r\), retains a finite flat cluster of length \(r\), supported at singular points, under every sufficiently small analytic or formal deformation.

The map that persists is a finite map to \(U\), the **versal total space**. Its source module has finite projective dimension over \(U\). It is not generally a finite-flat map to one fiber of \(U\to B\). No relative complete-intersection hypothesis on \(R/S\) is required.

For an isolated standard-graded cone with no negative cotangent tangent weights, smoothness of its semiuniversal base verifies the hypotheses of this theorem. For full section cones over smooth Fano threefolds with \(-K_Y=rH\), \(r>0\), the relevant unobstructedness follows from Nakano vanishing and the deformation weights.

Consequently the retained primitive degree-forty-four cone has **no arbitrary local smoothing**, including mixed-weight smoothings. It still has the recorded deformation to canonical singularities. Thus the conclusion here is nonsmoothability, not absence of a klt deformation.

## Intrinsic persistence theorem

Let \(S\) be the local analytic ring of an isolated complex singularity. Suppose a semiuniversal deformation is

\[
\mathcal U\longrightarrow B,\qquad
B\simeq(\mathbf C^\tau,0),
\tag{1}
\]

with a section \(\sigma:B\to\mathcal U\) through the singular point. Assume that \(\mathcal U\) is singular at every point of \(\sigma(B)\) in sufficiently small representatives.

Write

\[
A=\mathcal O_{\mathcal U,0},\qquad
B_0=\mathcal O_{B,0}=\mathbf C\{u_1,\ldots,u_\tau\}.
\]

The two occurrences of the base have different roles: \(B_0\to A\) is the structure map, and the section supplies a retraction \(A\to B_0\). Flatness in (1) makes \(u_1,\ldots,u_\tau\) an \(A\)-regular sequence, with

\[
S=A/(u_1,\ldots,u_\tau).
\tag{2}
\]

**Theorem.** Let \(R\) be a local analytic \(S\)-algebra that is finite free of rank \(r>0\) as an \(S\)-module. In every flat analytic deformation \(\mathscr R\) of \(R\) over a germ \(D\), after shrinking representatives, there is a finite flat degree-\(r\) subscheme whose support in every fiber consists of singular points. The same statement holds over complete Noetherian local deformation bases. In particular \(R\) is not smoothable.

The proof has three distinct steps: lift a map from the fixed total-space algebra \(A\), retain finite projective dimension, and intersect with the singular section.

## Lifting the total-space map

Throughout this note \(T^i_A(M)\) means cotangent cohomology with coefficients \(M\), using the cotangent complex, or its continuous analytic/completed version.

Cotangent transitivity for (2) gives

\[
R^\tau\xrightarrow{\kappa_R}
T^1_S(R)\longrightarrow T^1_A(R)\longrightarrow0.
\tag{3}
\]

The first map is the Kodaira–Spencer map with coefficients \(R\). Since \(R\) is \(S\)-free,

\[
T^1_S(R)\simeq T^1_S(S)\otimes_SR.
\tag{4}
\]

The ordinary Kodaira–Spencer map of the semiuniversal family is surjective. Its \(S\)-linear extension, and then (4), show that \(\kappa_R\) is surjective. Therefore

\[
T^1_A(R)=0.
\tag{5}
\]

Now take a deformation \(\mathscr R\) over a complete Noetherian local base \(D\). Induct over \(D/\mathfrak m_D^n\). Flatness identifies the kernel at a square-zero step with

\[
R\otimes_{\mathbf C}
\mathfrak m_D^n/\mathfrak m_D^{n+1}.
\]

The obstruction to lifting the given map \(A\to R\) lies in the corresponding coefficient version of (5), and vanishes. Thus a compatible formal map

\[
A\longrightarrow\mathscr R
\tag{6}
\]

exists. The original central map is \(A\to S\to R\). The images of the \(u_j\) in (6) are allowed to be functions on \(\mathscr R\); they are not required to come from the deformation base \(D\).

This last allowance is essential. Requiring the \(u_j\) to be scalars on \(D\) would impose the stronger finite-cover persistence statement disproved below.

### Analytic realization

For an actual analytic deformation, the formal map (6) can be replaced by a convergent map preserving its central value exactly. This uses ordinary Artin approximation, not a claim that arbitrary formal maps converge.

Choose finite presentations

\[
A=\mathbf C\{x,u\}/(F_\alpha),\qquad
\mathscr R=\mathbf C\{b,z\}/(H_\nu),
\]

including the equations of \(D\) among the \(H_\nu\). Let \(\iota_i(z)\) represent the original image of \(x_i\) in \(R\). Impose the ansatz

\[
\varphi(x_i)=\iota_i(z)+\sum_jb_jP_{ij}(b,z),
\qquad
\varphi(u_i)=\sum_jb_jQ_{ij}(b,z).
\tag{7}
\]

The map condition is the finite system of analytic identities

\[
F_\alpha(\varphi(x),\varphi(u))
=\sum_\nu C_{\alpha\nu}(b,z)H_\nu(b,z).
\tag{8}
\]

The formal lift gives a formal solution for the unknown functions \(P,Q,C\). [Artin, *On the solutions of analytic equations*, Invent. Math. 5 (1968), 277–291](https://doi.org/10.1007/BF01389777), supplies a convergent solution. All unknowns depend on the same variables, so no nested approximation theorem is being invoked. The divisibility imposed in (7) keeps the central map exact, rather than merely approximating a finite central jet.

This produces (6) analytically. Algebraic families can be treated by analytification, since regularity and smoothness are detected analytically at complex points.

## Finite projective dimension

Let \(A_D\) denote the analytic product algebra \(A\widetilde\otimes_{\mathbf C}D\), or the completed product in the formal case. The lifted map makes \(\mathscr R\) an \(A_D\)-algebra.

It is finite over \(A_D\). Indeed,

\[
\mathscr R/(\mathfrak m_A+\mathfrak m_D)\mathscr R
\simeq R/\mathfrak m_SR
\]

has complex dimension \(r\). The finite-fiber criterion for analytic germs gives finiteness; over complete local rings the same conclusion follows from complete Nakayama and the equivalence of the resulting adic topologies.

As an \(A\)-module, the original \(R\) is

\[
R\simeq\left(A/(u_1,\ldots,u_\tau)\right)^{\oplus r}.
\]

It therefore has the minimal free resolution

\[
\operatorname{Koszul}(u_1,\ldots,u_\tau;A)^{\oplus r},
\tag{9}
\]

of length \(\tau\).

Take a minimal free \(A_D\)-resolution \(F_\bullet\) of \(\mathscr R\). Both \(A_D\) and \(\mathscr R\) are \(D\)-flat, so reduction modulo \(\mathfrak m_D\) remains exact. It remains minimal as well: entries in the maximal ideal of \(A_D\) reduce to entries in the maximal ideal of \(A\). Thus \(F_\bullet\otimes_D\mathbf C\) is the minimal resolution (9). Its terms above degree \(\tau\) are zero, forcing the corresponding free terms of \(F_\bullet\) to be zero. Consequently

\[
\operatorname{pd}_{A_D}\mathscr R\leq\tau.
\tag{10}
\]

The bounded resolution extends in small analytic representatives. All its syzygies are \(D\)-flat, so it remains exact after taking fibers. Thus every nearby fiber has finite projective dimension over the fixed total space \(A\), with the same upper bound.

## The flat cluster

Pull back the section \(\sigma\) under the finite map just constructed. Its coordinate algebra is

\[
\mathscr Z=
\mathscr R\otimes_{A_D}(B_0)_D,
\qquad
(B_0)_D=D\{u_1,\ldots,u_\tau\}
\tag{11}
\]

in the analytic notation. The analogous completed ring is used formally.

Tensor \(F_\bullet\) with \((B_0)_D\). Its closed-base reduction is

\[
\operatorname{Koszul}(u_1,\ldots,u_\tau;B_0)^{\oplus r}.
\tag{12}
\]

The sequence \(u_1,\ldots,u_\tau\) is regular in the smooth section ring \(B_0\). Thus (12) is exact in positive degrees and has degree-zero homology \(\mathbf C^r\).

[Stacks Project, Lemma 10.99.5, Tag 00MI](https://stacks.math.columbia.edu/tag/00MI), applies to this bounded complex of finite \((B_0)_D\)-modules, all flat over \(D\). It gives exactness in positive degrees and flatness over \(D\) of its degree-zero homology, namely \(\mathscr Z\).

Its central fiber has length \(r\), so analytic or complete-local finiteness makes \(\mathscr Z\) finite over \(D\). Therefore

\[
\mathscr Z\text{ is finite flat of rank }r\text{ over }D.
\tag{13}
\]

This proves that the cluster cannot disappear in the general fiber. No relative-lci assumption, monomial basis, or conjectural intersection-number argument was used.

## Why every point of the cluster is singular

Let \(q\) be a point of the cluster in a fiber \(\mathscr R_b\), and let \(p\) be its image on the section in \(\mathcal U\). By assumption \(A_p\) is singular.

Equation (10), followed by localization, gives finite flat dimension

\[
\operatorname{fd}_{A_p}(\mathscr R_b)_q\leq\tau.
\tag{14}
\]

Flat dimension is the appropriate formulation here: localization of a finite algebra at one of its maximal ideals need not remain a finite module over the unlocalized target.

Suppose \((\mathscr R_b)_q\) were regular. Its residue field would then have finite projective dimension over it. Composing this resolution with (14) gives finite flat dimension over \(A_p\) for that residue field. The residue extension is finite because the original map is finite; as an \(A_p\)-module it is a finite direct sum of copies of \(k(p)\). Hence \(k(p)\) has finite projective dimension over \(A_p\).

The Auslander–Buchsbaum–Serre criterion, [Stacks Project, Proposition 10.110.5, Tag 00OC](https://stacks.math.columbia.edu/tag/00OC), would make \(A_p\) regular. This contradiction proves that every point in the support of (13) is singular.

The argument also applies after passing to a formal generic fiber and completing at one of its cluster points. The residue fields may then be finite extensions rather than \(\mathbf C\), but the same finite-dimensional residue-field argument applies. This completes the analytic and formal proof of the theorem.

## A standard-graded criterion

Suppose \(S=\mathbf C[x_1,\ldots,x_e]/I\) is a singular standard-graded cone, minimally embedded, with isolated vertex and

\[
(T^1_S)_k=0\qquad(k<0).
\tag{15}
\]

Assume its analytic semiuniversal base is smooth. Hauser's analytic equivariant construction, with the exact version recorded in [nonnegative deformation](primitive-nonnegative-deformation.md#analytic-equivariant-source), gives a presentation

\[
F_\alpha(x,u)=0
\]

whose parameter weights are nonpositive. Every original relation has degree at least two, and every deformation monomial has \(x\)-degree at least that original degree. Therefore

\[
F_\alpha\in(x_1,\ldots,x_e)^2.
\tag{16}
\]

The locus \(x=0\) is a section of the semiuniversal family. At every point of this section all derivatives with respect to \(x\) and \(u\) vanish. The total space has dimension \(\dim S+\tau\), while its embedding dimension there is \(e+\tau\). Since \(e>\dim S\), the total space is singular along the section.

Thus every finite free local \(S\)-algebra is nonsmoothable by the intrinsic theorem. The conclusion does not require the extension to be cyclic or a complete intersection.

The smooth-base hypothesis is substantive. Vanishing (15) alone is not being substituted for it. The next section verifies it for the Fano cone used in the degree-forty-four test.

## The Fano obstruction weights

Let \(Y\) be a smooth projective Fano threefold, let \(H\) be an ample line bundle with

\[
-K_Y=rH,\qquad r\in\mathbf Z_{>0},
\]

and let \(S=R(Y,H)\) be the full section ring. Assume its vertex is isolated and (15) holds. For the standard-graded criterion also assume explicitly that this full ring is generated in degree one.

Kodaira vanishing and Serre duality give

\[
H^1(Y,kH)=H^2(Y,kH)=0\qquad(k\in\mathbf Z).
\tag{17}
\]

Hence \(S\) is Cohen–Macaulay of dimension four. If \(U\) is its smooth puncture, the full cotangent comparison is

\[
T^i_S\simeq H^i(U,T_U)\qquad(i=1,2).
\tag{18}
\]

For clarity, (18) uses the full cotangent complex. Take a bounded-above free model of \(L_{S/\mathbf C}\). Its dual is bounded below in degree zero. Depth four makes restriction from \(S\) to \(U\) an isomorphism in total cohomological degrees one and two; on \(U\), the cotangent complex is the ordinary cotangent bundle. Thus no unjustified replacement of \(L_S\) by \(\Omega_S\) is needed.

The line-bundle torsor tangent sequence and (17) inject the weight-\(k\) piece of \(T^2_S\) into \(H^2(Y,T_Y(kH))\). Equivalently, the complete kernel sequence is the one in Di Natale–Fatighenti–Fiorenza, [*Hodge Theory and Deformations of Affine Cones of Subcanonical Projective Varieties*, arXiv:1512.00835v4, §2.3](https://arxiv.org/pdf/1512.00835v4#page=10), with (18) supplying the full cotangent interpretation.

Since \(T_Y\simeq\Omega_Y^2(rH)\), Kodaira–Akizuki–Nakano vanishing gives

\[
H^2(Y,T_Y(kH))
=H^2(Y,\Omega_Y^2((r+k)H))
=0\qquad(k\geq0).
\]

Consequently

\[
(T^2_S)_k=0\qquad(k\geq0).
\tag{19}
\]

This is exactly the range needed for unobstructedness; no claim that every negative-weight \(T^2_S\) vanishes is required.

Indeed, the base coordinates dual to \(T^1_S\) all have nonpositive weights by (15). In the equivariant construction over
\(\mathbf C[[u_1,\ldots,u_\tau]]/(u)^{n+1}\), the next obstruction lies in

\[
\left(
T^2_S\otimes
(u)^{n+1}/(u)^{n+2}
\right)_0.
\]

Every weight in the second factor is nonpositive, so only nonnegative weights of \(T^2_S\) can contribute. Equation (19) kills the obstruction. Induction produces a tangent-isomorphic formal family over a power-series base. The completion of the analytic semiuniversal base is therefore regular, so that analytic base is smooth.

Thus every isolated singular, standard-generated full Fano threefold section cone satisfying (15) meets the intrinsic theorem's hypotheses, and every finite free local extension of it is nonsmoothable.

### A stronger \(V_{22}\) calculation

For a general \(V_{22}\), one can additionally show that the entire cotangent obstruction module of its anticanonical cone vanishes. This stronger fact is not needed for the preceding weight argument.

Jahnke–Radloff, [arXiv:math/0310390v1, §2 and Proposition 2.8](https://arxiv.org/pdf/math/0310390v1), give \(H^0(T_Y)=0\) for a general member and
\(h^0(\Omega_Y^1(A))=3\), where \(A=-K_Y\). Riemann–Roch gives

\[
\chi(\Omega_Y^1(A))
=A^3-\frac{17}{24}c_2(Y)A-\frac12c_3(Y)
=22-17-2=3.
\]

The retained vanishing \((T^1_S)_{-2}=0\), followed by Serre duality, gives \(H^2(\Omega_Y^1(A))=0\); Nakano gives \(H^3(\Omega_Y^1(A))=0\). Hence \(H^1(\Omega_Y^1(A))=0\).

The other two tests for \(2\)-regularity are
\(H^2(\Omega_Y^1)=H^{1,2}(Y)=0\) and
\(H^3(\Omega_Y^1(-A))=H^0(T_Y)^*=0\).
Castelnuovo–Mumford regularity, for example [Stacks Project, Lemma 33.35.10](https://stacks.math.columbia.edu/tag/08A6), therefore gives

\[
H^1(\Omega_Y^1(lA))=0\qquad(l\geq1).
\]

By Serre duality this kills \(H^2(T_Y(kA))\) for \(k\leq-2\). At \(k=-1\), the remaining cone sequence has the primitive \(H^{1,1}\) kernel, which is zero because \(\rho(Y)=1\). Together with (19), this proves \(T^2_S=0\) in every weight for this general choice. The positive \(T^1_S\) spectrum is not computed or needed.

## The degree-forty-four consequence

Use the retained [primitive degree-forty-four construction](primitive-cone-nonextension.md):

\[
S=R(Y,A),\qquad Y=V_{22},\quad A=-K_Y,
\qquad
R=S[w]/(w^2-f),\quad\deg w=1,\quad f\in S_2.
\tag{20}
\]

The frozen proof supplies an actual smooth branch divisor and a smooth strict Calabi–Yau threefold \(X\) with primitive \(H\), \(H^3=44\), whose full ring is \(R\). It also supplies the standard generation of \(S\), its isolated singular vertex, and (15).

The previous two sections apply with \(r=1\), \(\dim S=4\), and \(e=14\). Therefore

\[
\boxed{\operatorname{Spec}R
\text{ has no arbitrary analytic or formal local smoothing}.}
\tag{21}
\]

This conclusion does not rely on computing all positive-weight tangent directions of \(S\) or \(R\), and does not restrict the parameter weights of a deformation of \(R\).

There is no contradiction with the retained family

\[
S[w]/(w^2-f-t).
\tag{22}
\]

For \(t\ne0\), it has the two canonical base-cone singularities over the vertex. Thus (22) is a deformation to klt singularities, while (21) says that every deformation retains some singular point near the original vertex. The general finite-perfect theorem controls regularity, not a discrepancy-minus-one divisor on \(R\).

## An actual mixed family loses the original cover

The map \(S\to R\) in (20) cannot be retained through every deformation, even if \(S\) is allowed to deform.

First choose a nontrivial conical deformation of \(S\). Such a direction exists directly from the Fano invariants. For \(Y=V_{22}\),

\[
A^3=22,\qquad c_2(Y)A=24,\qquad c_3(Y)=4.
\]

The first and third values follow from the retained Picard and Hodge data; the second is the Fano Riemann–Roch identity. Riemann–Roch for \(T_Y\) gives

\[
\chi(T_Y)
=\frac12A^3-\frac{19}{24}c_2(Y)A+\frac12c_3(Y)
=-6.
\tag{23}
\]

Nakano kills \(H^2(T_Y)\) and \(H^3(T_Y)\), because \(T_Y=\Omega_Y^2(A)\). Hence

\[
h^1(T_Y)=h^0(T_Y)+6\geq6.
\tag{24}
\]

These Fano deformation directions are unobstructed. Choose a nonzero class
\(\alpha\in H^1(T_Y)=(T^1_S)_0\) and an actual analytic one-parameter family of full anticanonical rings \(S_u\). Write its homogeneous equations as \(F_i(x,u)\), with \(F_i(x,0)=f_i(x)\). A polynomial representative of the original branch section \(f\in S_2\) can be kept in the ambient variables.

Consider

\[
\mathscr R_t=
\mathbf C\{x,w,t\}/
\bigl(F_i(x,tw),\ w^2-f(x)-t\bigr).
\tag{25}
\]

This is an actual flat deformation of the original \(R\). Before imposing the final equation, it is the pullback of the flat family \(S_u\) under \(u=tw\), hence is flat over \(\mathbf C\{t,w\}\). The final equation reduces at \(t=0\) to the regular element \(w^2-f\). The local regular-sequence flatness criterion then gives flatness over \(\mathbf C\{t\}\).

Its tangent direction is genuinely mixed. The term \(-t\) in the branch equation has cotangent weight \(-2\). The term \(tw\,\partial_uF_i(x,0)\) in the base equations has cotangent weight \(+1\).

For this hypersurface extension, cotangent transitivity gives a surjection

\[
T^1_R\longrightarrow T^1_S(R)
\simeq T^1_S\oplus wT^1_S.
\tag{26}
\]

The class of (25) maps to \(w\alpha\). A deformation of \(S\) contributes only a class in the first summand, through
\(T^1_S\to T^1_S(R)\), so it cannot cancel this nonzero second-summand obstruction. Thus the original finite-flat inclusion does not lift even over the dual numbers.

Equivalently, a degree-two finite-flat algebra in characteristic zero has its trace involution. The class \(w\alpha\) is anti-invariant under the original deck involution, whereas the relative branch deformation is invariant. The family (25) therefore cannot carry a lift of that cover structure.

This gives an actual failure of arbitrary map persistence, rather than only a formal tangent candidate. It is compatible with (21): the finite-perfect map to the versal total space and its singular cluster still exist, although no map to a single deformed base cone survives.

## A monic description of the cluster

For a monic extension \(R=S[w]/g\) of degree \(r\), the general theorem also has a direct versal model. Suppose \(S\) meets the standard-graded criterion above. If \(u_1,\ldots,u_\tau\) are smooth semiuniversal parameters for \(S\), substitute

\[
u_i=\sum_{j=0}^{r-1}a_{ij}w^j
\tag{27}
\]

and add equation perturbations to \(g\) spanning the kernel of
\(T^1_R\to T^1_S(R)\).

Finite freeness with basis \(1,w,\ldots,w^{r-1}\) shows that (27) spans the entire coefficient group \(T^1_S(R)\). Relative hypersurface transitivity gives the stated surjection, and the remaining equation perturbations span its kernel. The resulting family is flat over a smooth coefficient base and is tangent-surjective. Restricting to a tangent-isomorphic slice shows that the semiuniversal base of \(R\) is smooth and the family is versal.

All equations coming from \(S\) remain in \((x)^2\). At \(x=0\), the remaining equation deforms \(w^r\); Weierstrass preparation gives a nonempty finite flat length-\(r\) cluster. The base equations have zero differential there, while the one remaining equation has rank at most one. Since \(\operatorname{edim}S>\dim S\), every point of the cluster is singular.

This is a shorter description for cyclic covers such as (20). The proof of the intrinsic theorem does not depend on a monic presentation or on relative-lci properties.

## Calabi–Yau base and the literal grading boundary

There is a related application to the literal Calabi–Yau-base version of the question. Let \(S\) be an isolated full section cone over a smooth strict projective Calabi–Yau threefold and suppose (15) holds. Then its full semiuniversal base is smooth.

To see this, (18) and Nakano give \((T^2_S)_k=0\) for \(k>0\). Weight-zero cone deformations are unobstructed: Bogomolov–Tian–Todorov gives a smooth deformation base for the threefold, the vanishing of \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) extends its polarization, and the full-section-ring family has tangent space
\((T^1_S)_0=H^1(T_X)\).
In an equivariant hull, an obstruction of weight zero can involve only zero-weight parameters; these obstructions already vanish in that polarized family. An obstruction of negative cotangent weight would require a positive-weight base monomial, which is impossible, and positive cotangent obstruction weights vanish by Nakano. Thus the full hull is smooth.

The retained [nonnegative extraction theorem](primitive-nonnegative-deformation.md) supplies a section whose fibers all have a discrepancy-minus-one Calabi–Yau exceptional divisor, and hence are singular. Here the total-space implication requires a separate argument: if the total space were smooth at a section point, the section would split the differential of its map to the smooth base. That map would be a submersion there, making the fiber smooth. This contradiction proves that the total space is singular along the section. The intrinsic finite-free theorem therefore applies to arbitrary finite free extensions of this Calabi–Yau base cone as well.

If both the base and target are required to be connected graded Gorenstein Calabi–Yau rings with canonical shift zero, however, a nontrivial graded finite free extension with nonnegative basis degrees cannot occur. Write

\[
R\simeq\bigoplus_{j=1}^rS(-b_j),\qquad b_j\geq0.
\]

Finite-map duality makes the basis-degree multiset invariant under
\(b\mapsto a(R)-a(S)-b\).
When both shifts are zero, all \(b_j\) must be zero. Connectedness then gives
\(\dim R_0=r=1\).
This is the retained duality obstruction; the degree-forty-four example has a Fano base of shift \(-1\), so it lies outside that vacuous same-shift case.

## Scope

The general persistence theorem requires a smooth semiuniversal base and singularity of its total space along a section. It does not assert these hypotheses for every negative-rigid weighted singularity. Standard grading and the Fano calculation verify them in the stated Fano scope, while the Calabi–Yau-base application uses the separate weighted extraction theorem and the explicit section argument.

No negative-weight calculation is being promoted to an arbitrary smoothing obstruction without those additional steps. The original finite-flat map can fail, as (25) proves. What remains available is the finite-perfect map to the versal total space and the finite flat singular cluster.

The degree-forty-four conclusion settles its arbitrary local smoothability question and retains its canonical deformation and cap. It does not classify its contact fillings, change its topological hypotheses, or settle unrestricted deformation finiteness.
