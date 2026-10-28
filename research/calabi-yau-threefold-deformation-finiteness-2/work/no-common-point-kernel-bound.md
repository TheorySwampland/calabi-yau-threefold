# No-common-point kernel bound

Author: Lacia. Date: 2026-10-28. Status: a conditional partner theorem, transport of the frozen support proof at an explicit enlarged scope, and an exact numerical obstruction to a Hodge-only inference; independent review pending.

## Result

The common point is unnecessary for the bounded-partner conclusion once the required ordinary curve degree is supplied, in either of two substantial sectors: Picard rank one, or a family whose ordinary two-step curve chains dominate the parameter threefold. The latter condition follows from the actual ideal-kernel geometry whenever the ordinary transposed genus is at least three.

The numerical production gap can be reduced to **one degree bound**. A genus bound need not be imposed separately after the degree is bounded. The degree has an exact expression through two transformed spherical objects, but actual spherical twists show that their mutual Ext data and third-cohomology action cannot bound that expression by themselves. No actual unbounded family of eligible curve-ideal kernels is constructed.

## Conditional partner theorem

Fix a bounded family \(\mathscr Y\) of smooth strict projective Calabi–Yau threefolds with very ample polarizations \(H\), and an integer \(K>0\). Consider actual equivalences

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad
p:\mathcal Z\to X,\quad e:\mathcal Z\to Y,
\tag{1}
\]

where \(X\) is smooth, strict and projective and \((Y,H)\in\mathscr Y\). Assume:

* \(e\) is proper and flat with connected reduced nodal curve fibers, smooth in general.
* No point of \(X\) belongs to every original fiber of \(e\).
* The generic transposed fiber \(D_x\) of \(p\) is smooth and geometrically integral.
* Its ordinary degree satisfies \(d=HD_x\le K\).

Suppose also that either

\[
\rho(Y)=1,
\tag{2a}
\]

or the ordinary smooth transposed curves have a dominant two-step endpoint relation on \(Y\times Y\):

\[
\text{a general ordered pair of points is joined by two ordinary curves.}
\tag{2b}
\]

**Theorem.** The actual sheaves \(\Theta(\mathcal O_x)\), for all source points of all such equivalences, belong to one bounded family over \(\mathscr Y\). Consequently the sources meet only finitely many of the exact smooth projective deformation classes of the input problem, using the retained relative-generator realization theorem.

Condition (2b) is automatic when \(g(D_x)\ge3\). In particular, the theorem covers every Picard-one target regardless of its possible ordinary genus, and covers arbitrary Picard rank once the ordinary genus is at least three. It does not assert (2b) for every genus-two family of higher Picard rank.

Neither \(K\) nor the bounded target family is produced by the theorem. Those are inputs, not consequences of the existence of a Hilbert polynomial or of derived equivalence.

## Degree already bounds the ordinary genus

Let \(g=g(D_x)\) and \(b=g-1\). The ordinary point-object Hilbert polynomial is

\[
P_D(n)=dn-b.
\tag{3}
\]

In this actual nodal incidence, \(g\ge2\) without using a common point. The relative node locus of \(e\) has dimension at most two. Choose an ordinary \(x\) outside its image under \(p\). Then \(e\) is smooth along the whole smooth curve \(D_x\), and its normal evaluation is surjective:

\[
T_xX\otimes\mathcal O_D\twoheadrightarrow N_{D/Y}.
\tag{4}
\]

The actual Fourier–Mukai deformation isomorphism gives \(h^0(N_{D/Y})=3\). Adjunction gives \(\det N_{D/Y}=\omega_D\). Global generation excludes negative degree, so \(g\ge1\). If \(g=1\), two generically independent generating sections have determinant a nonzero section of a degree-zero line bundle. That section is nowhere zero, so \(N_{D/Y}\simeq\mathcal O_D^{\oplus2}\), contradicting \(h^0(N)=3\). This proves the lower bound.

A general plane projection of the embedded smooth integral curve is birational onto an integral plane curve of degree \(d\). Its normalization genus is at most the plane arithmetic genus. Thus

\[
2\le g\le\frac{(d-1)(d-2)}2,
\qquad 1\le b\le K^2
\tag{5}
\]

with the final inequality deliberately coarse. Therefore bounded degree gives a finite list of ordinary polynomials (3). Once a polynomial is fixed, all ordinary special fibers, including nonreduced ones allowed by the transposed flat locus, belong to its relative Hilbert scheme.

The genus in (5) is the **transposed** genus. No bound on the genus of the original curves \(C_y\subset X\) is being inserted here.

## Direct support bound in Picard rank one

The [incidence companion](no-common-point-incidence-bound.md) proves this branch in full, including the contained-residual and nonreduced-support cases. The core argument has a short quantitative form.

At a nonordinary source point, the actual sheaf has its original torsion sequence

\[
0\longrightarrow\mathcal O_S(-A)
\longrightarrow M_x:=\Theta(\mathcal O_x)
\longrightarrow I_C(-S)\longrightarrow0.
\tag{6}
\]

Here \(S\) is the full effective Cartier divisorial fiber and \(C\) the full residual lci curve. No common point means that the restricted ideal complex is a sheaf at every point; there is no separate common-point complex sector.

To obtain the regular full tangent section cutting out \(A\), use the retained fixed-node argument: every reduced passive prime \(P\) satisfies \(P\gamma=0\), where \(\gamma=[D_x]\). If \(\rho(Y)=1\), a nonzero effective divisor has positive \(\gamma\)-degree. Hence no passive prime exists, and a general actual tangent section is regular on the whole Cartier support, with every multiplicity retained.

The [full tangent-limit calculation](source-excess-fiber.md#the-euler-identity-survives) then gives, before bounding \(S\) or \(\chi(\mathcal O_C)\),

\[
HA+HC=d,\qquad
-b\le\chi(\mathcal O_A)\le0.
\tag{7}
\]

Its colon term is retained when \(C\) is contained in \(S\). Thus \(A\) already belongs to a bounded embedded family from (3), (5), and (7).

Simplicity of \(M_x\) forces

\[
\operatorname{Hom}(I_C(-S),\mathcal O_S(-A))=0:
\tag{8}
\]

a nonzero map would give a nonzero square-zero endomorphism of the middle sheaf. The surface sheaf \(\mathcal O_S(S-A)\) is pure of dimension two, so a sheaf supported on \(C\) has no nonzero map into it. Applying \(\operatorname{Hom}(-,\mathcal O_S(S-A))\) to the ideal sequence of \(C\) therefore injects

\[
H^0(\mathcal O_S(S-A))
\hookrightarrow
\operatorname{Hom}(I_C(-S),\mathcal O_S(-A)).
\]

This works even when components of \(C\) lie in \(S\). Equations (8) and the Cartier ideal sequence of \(A\subset S\) yield

\[
\boxed{h^0(Y,I_A(S))=1.}
\tag{9}
\]

Choose a uniform regularity integer \(r\) for the bounded family of \(A\)'s in the bounded target frame, large enough that \(H^1(I_A(mH))=0\) and \(h^0(\mathcal O_A(mH))=P_A(m)\) for \(m\ge r\). Such an \(r\) is obtained from the finite list of relative Hilbert schemes, or from their uniform regularity bounds. One possible numerical choice is then

\[
m\ge\max\left\{r,\left\lceil\sqrt{6K+12}\right\rceil\right\}.
\tag{10}
\]

Indeed, Calabi–Yau Riemann–Roch, Kodaira vanishing, \(H^3\ge1\), and \(c_2(Y)H\ge0\) give

\[
h^0(I_A(mH))
=h^0(\mathcal O_Y(mH))-P_A(m)
\ge\frac{m^3}{6}-Km\ge2.
\tag{11}
\]

If \(H^2S>mH^3\), Picard rank one makes \(S-mH\) ample. It has a nonzero section by the same Riemann–Roch and vanishing argument. Multiplication by that section injects the space in (11) into \(H^0(I_A(S))\), contradicting (9). Therefore

\[
\boxed{H^2S\le mH^3\le m\,\max_{(Y,H)\in\mathscr Y}H^3.}
\tag{12}
\]

This bound uses the full divisor. It needs no point atlas, no node-order bound, and no genus bound for the original \(C_y\)'s.

Bounded \(S\) and \(A\) bound the torsion line in (6). The retained full Euler identity gives

\[
SC-b\le\chi(\mathcal O_C)\le SC,
\qquad HC\le K.
\tag{13}
\]

A uniform ample shift of the bounded \(S\)'s bounds \(|SC|\), so (13) gives a finite residual Hilbert list. The full \(C\), \(I_C(-S)\), and the extension middle sheaves are consequently bounded. This proves the sheaf conclusion under (2a).

## Transport of the support proof under two-step dominance

For higher Picard rank, the [frozen full-support completion](source-full-support-completion.md) can be transported under (2b). This is a scope extension of its proof, not an assertion that the earlier common-point statement literally included this case. The following are the precise interfaces.

| Part of the argument | Input used in the transported proof | Role of a common point |
| --- | --- | --- |
| Ordinary polynomial | Bounded \((Y,H)\), \(d\le K\), and (5) | Previously produced the numerical bounds; not used once supplied |
| Ordinary chain estimate | Actual smooth ordinary curves, smooth evaluation on a dense source open, and (2b) | Needed previously to exclude one genus-two surface quotient; absent for ordinary genus at least three |
| Reduced passive support | Bounded ordinary Hilbert family and two-step dominance | None beyond the preceding inputs |
| Tangent and divided identities | Original codimension-two lci incidence and everywhere nodal original fibers | None |
| Cohomological cancellation | Normal rational Gorenstein incidence and generic geometrically integral transpose | None |
| Bounded node atlas | Bounded actual point sheaves outside finitely many source points | None; the excluded set need not consist of common points |
| Final realization | Bounded whole point family and the actual extending equivalence | None |

More explicitly, [the ordinary-chain proof](kernel-curve-quotient.md#ordinary-two-step-chains) shows that failure of two-step dominance forces \(g(D_x)=2\). It uses the actual normal sequence and \(h^0(N_{D/Y})=3\), not the distinguished common-point line bundle. Thus (2b) follows whenever \(g\ge3\).

Under (2b), the same multiplicity-propagation proof gives

\[
H^2N\le18d^2(N\gamma)
\quad\text{for every real nef }N.
\tag{14}
\]

The [bounded null-prime enclosure](source-singular-tangent.md#a-uniform-locus-containing-every-null-prime-divisor) explicitly uses only a bounded target, a finite ordinary Hilbert list, and the dominant ordinary chain relation. It therefore bounds all reduced passive support primes here. Passive separation, the generic nonflat-curve bound, the bounded atlas, and the divided-cohomology calculations then have the same stated inputs as in the frozen full-support synthesis. The numerical constant \(49\) in that earlier frame is replaced throughout by the finite bound in (5).

One lower-genus convention in the older stable-map presentation deserves explicit removal. Its common-point argument supplied original genus at least two. The bounded generic Hilbert-incidence normalization still bounds the original genus from above without that argument. In the transport, allow the finite genus range \(0\le g(C_y)\le G\) and retain the nonconstant maps of positive degree to the bounded projective target. Such smooth maps are stable also in genus zero or one. The proper stable-map space, its finite inertia, the total **domain-node** line, the valuation estimate, and the full-path retention argument remain applicable. No morphism to an unpointed \(\overline{\mathcal M}_g\) is needed in this chain.

Thus [the mixed-branch estimate](source-mixed-branch-degree.md) and the full active–passive completion bound every \(S_x\), retaining all nilpotents, contained residual schemes and extension endpoints. Since there are no common points, no additional common-point complexes remain to be bounded. This proves the sheaf conclusion under (2b).

The bounded whole point family gives the deformation-finiteness conclusion through the retained [relative-generator theorem](../../calabi-yau-threefold-deformation-finiteness/work/general-relative-generator-finiteness.md). Its finite-type simple-object space is allowed to be nonseparated, and its counting step uses proper open subspaces and persistence of the actual equivalence. No replacement separatedness assertion is made.

## The degree is not bounded by the current Hodge data

The [Hodge companion](no-common-point-hodge-bound.md) supplies the following exact identity in the actual kernel setting. Put

\[
h=h^0(Y,H),\qquad
G_0=\Theta^{-1}(\mathcal O_Y),\qquad
G_H=\Theta^{-1}(\mathcal O_Y(H)).
\]

Then

\[
\boxed{b=\operatorname{rk}G_0,\qquad
d=h+\operatorname{rk}G_H-\operatorname{rk}G_0.}
\tag{15}
\]

Here rank is alternating rank of a perfect complex. The full-support twisted adjoint triangle identifies the additional actual geometry:

\[
\mathcal O_X^{\oplus h}[3]\longrightarrow G_H
\longrightarrow
p_*(\omega_{\mathcal Z}\otimes e^*H)[2]
\longrightarrow\mathcal O_X^{\oplus h}[4].
\tag{16}
\]

Relative vanishing makes (16) valid without flatness of \(p\) or a pre-existing bound on special fibers. It also gives \(H^0(M_x(-H))=H^1(M_x(-H))=0\) for every actual source point.

Both objects in (15) are spherical and have the fixed mutual derived Hom data of \((\mathcal O_Y,\mathcal O_Y(H))\). These facts and the \(H^3\) action do not bound their rank difference. On a single fixed \(Y\), let \(T=T_{\mathcal O_Y}\). The actual simultaneous transforms

\[
A_n=T^{-n}\mathcal O_Y,\qquad B_n=T^{-n}\mathcal O_Y(H)
\]

preserve that full derived Hom algebra and act trivially on \(H^3\), while

\[
\operatorname{rk}A_n=1,\qquad
\operatorname{rk}B_n=1+nh.
\tag{17}
\]

These are not eligible curve-ideal kernels: their forward point images have rank \(-n\), and the first step gives a shifted point ideal. They provide an actual obstruction to inferring a degree bound from sphericality, mutual Ext and third-cohomology invariance alone. They do not refute a degree bound using all the original incidence conditions.

Nor does a curve embedding supply an injection \(H^1(D_x)\hookrightarrow H^3(Y)\). Its Gysin map lands in \(H^5(Y)=0\). The actual Fourier–Mukai action on \(H^3\) is instead the mixed canonical correspondence

\[
\alpha\longmapsto\frac12e_*\bigl(p^*\alpha\cup c_1(\omega_{\mathcal Z})\bigr),
\tag{18}
\]

as derived in the companion. The genus is a different fiber integral. No injection or rank bound connecting the two has been supplied.

## Remaining interface

For Picard-one targets, the entire special-support issue is now downstream of a single unsupplied numerical assertion: a uniform ordinary \(H\)-degree bound for the actual no-common-point curve-ideal equivalences over the bounded target family. The source itself, its ordinary Hilbert component, and its inverse spherical objects have not been assumed bounded.

In higher Picard rank, the same conclusion holds under two-step dominance, in particular when the ordinary genus is at least three. A genus-two surface quotient remains eligible without the common-point linear system; the older exclusion of its abelian minimal surface cannot be imported. This is an additional geometric interface, not an actual counterexample to boundedness.

No uniform degree bound, universal bounded partner, universal kernel presentation, or eligible unbounded-degree family is obtained. The conditional partner theorem and the exact obstruction to the Hodge-only inference are the substantive conclusions. They do not settle unrestricted Calabi–Yau deformation finiteness.
