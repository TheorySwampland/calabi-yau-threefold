# Sheaf counting at a reducible flop

Date: 2026-10-28. Status: deductions with complete arguments, awaiting independent review. The general deformation count is bounded by an isolated Hilbert length; exact equality with that length is not needed or asserted.

## Scope

Let \(Y\) be a smooth projective strict Calabi–Yau threefold and let \(f:Y\to Z\) be a projective small contraction to a normal projective variety. Its exceptional set is a finite union of rational trees \(E_z\), over finitely many points \(z\in Z\). Fix an ample line bundle \(H\) on \(Y\).

For a local effective curve cycle \(\beta=\sum_i b_i[C_i]\) supported on one tree, distinguish the following two numbers:

* \(n^{\mathrm{def}}_\beta\): the number of \((-1,-1)\)-curves of class \(\beta\) in a generic local deformation of the smooth cDV contraction, as in [Nabijou–Wemyss, §2.6 and §3.1](https://arxiv.org/pdf/2109.13289).
* \(n^{\mathrm{sh}}_\beta\): the intrinsic Behrend-weighted Euler characteristic of the exceptional-support open-and-closed piece of the compact source's Simpson moduli scheme of stable pure one-dimensional sheaves with cycle \(\beta\) and Euler characteristic one.

The initially sought bridge was equality of these numbers for arbitrary reducible fibers. The argument below instead proves the upper bound needed for boundedness, without a general GV/DT correspondence. The frozen [free-cover small-flop note](free-cover-small-flop.md) already treats simple fibers, using isolated Hilbert points; no part of that note is modified here.

**Theorem.** For every local cycle \(\beta\) with \(n^{\mathrm{def}}_\beta>0\), there is a unique pure one-dimensional subscheme \(D_\beta\subset Y\) of cycle \(\beta\) and Euler characteristic one. Its point in \(\operatorname{Hilb}^{(H\cdot\beta)t+1}(Y)\) is isolated. If \(m_\beta\) is its local ring length, then

\[
\boxed{0<n^{\mathrm{def}}_\beta\le m_\beta=n^{\mathrm{sh}}_\beta.}
\tag{A}
\]

The sheaf \(\mathcal O_{D_\beta}\) is stable for every ample \(H\), and the local Simpson scheme is the full local absolute Hilbert scheme. This includes reducible exceptional fibers. The inequality follows from a finite relative Hilbert scheme over a deformation DVR; it does not require flatness of that relative Hilbert scheme or uniform behavior of Behrend functions in a family.

## Polarization independence at Euler characteristic one

**Lemma.** Let \(F\) be a pure one-dimensional coherent sheaf on any projective variety, with \(\chi(F)=1\). For every ample line bundle \(H\), Simpson semistability and stability are equivalent, and the resulting stability condition is independent of \(H\). More precisely, \(F\) is stable if and only if

\[
\chi(A)\le0
\quad\text{for every nonzero proper subsheaf }A\subset F.
\tag{1}
\]

**Proof.** Put \(e=H\cdot[F]>0\). For a nonzero subsheaf \(A\subset F\), purity implies that \(A\) is one-dimensional, and \(e_A=H\cdot[A]\) satisfies \(0<e_A\le e\). The reduced Hilbert polynomials are

\[
p_F(m)=m+\frac1e,
\qquad
p_A(m)=m+\frac{\chi(A)}{e_A}.
\tag{2}
\]

If \(\chi(A)\le0\), then \(p_A<p_F\). If \(\chi(A)\ge1\) and \(e_A<e\), then \(p_A>p_F\), for every polarization. Finally, if \(e_A=e\) and \(A\ne F\), the quotient is a nonzero zero-dimensional sheaf, so \(\chi(A)=1-\operatorname{length}(F/A)\le0\). Thus equality of reduced Hilbert polynomials never occurs, and (1) is equivalent to stability for every \(H\). ∎

This is a statement about the sheaves and their moduli functor, not merely their numerical counts. At fixed cycle and Euler characteristic one, changing the ample line bundle does not change which sheaves are stable. The same proof works for compactly supported pure sheaves on a projective-over-affine contraction, using a relatively ample line bundle and the finite Euler characteristics of their proper supports.

In particular a stable sheaf of Euler characteristic one has connected support. If its support decomposed into two disjoint nonempty closed subsets, the sheaf would split into nonzero direct summands. Since their integer Euler characteristics sum to one, some proper summand would have positive Euler characteristic, contradicting (1).

## Compact-source localization

Fix \(e>0\), and write

\[
M_e=M_H(Y,et+1)
\tag{3}
\]

for the Simpson moduli scheme. All semistable points are stable by the lemma. Its projectivity follows from the usual projective Simpson construction; the pure one-dimensional, Euler characteristic one specialization is stated in [Katz, §2 and Proposition 2.1](https://arxiv.org/pdf/math/0601193).

Choose an ample line bundle \(A\) on \(Z\), and put \(L=f^*A\). In a flat family of sheaves over a connected base, both \(\chi(F\otimes L)\) and \(\chi(F)\) are locally constant. Their difference is

\[
\chi(F\otimes L)-\chi(F)=L\cdot[F].
\tag{4}
\]

Therefore the locus \(M_e^{\mathrm{exc}}\subset M_e\) where \(L\cdot[F]=0\) is open and closed. The cycle \([F]\) is effective, and \(L\) is nef with zero intersection precisely on contracted curves. Thus every sheaf in \(M_e^{\mathrm{exc}}\) is set-theoretically supported on the exceptional set. Connectedness of support places it on one tree \(E_z\).

At the fixed degree \(e\), there are only finitely many effective cycles supported on this finite curve set: every coefficient is a nonnegative integer and every component has positive \(H\)-degree. The support-cycle map on the reduction consequently takes \((M_e^{\mathrm{exc}})_{\mathrm{red}}\) into a finite subset of the Chow variety; the map and its precise use of the reduction are recorded in [Maulik–Toda, equation (3.4) and Remark 3.6](https://arxiv.org/pdf/1610.07303). Each chosen cycle \(\beta\), and in particular each chosen exceptional fiber, determines an open-and-closed subscheme

\[
M_\beta^{\mathrm{exc}}\subset M_e.
\tag{5}
\]

Here (5) has the scheme structure inherited as an open subscheme of \(M_e\). It retains all infinitesimal deformations present in the ambient Simpson space. It is not replaced by the scheme-theoretic fiber of the support-cycle map at a reduced point. The latter replacement could discard infinitesimal directions, which is unacceptable for a multiplicity or Behrend-weighted count.

This construction distinguishes local cycles even when two different cycles have the same class in the global homology of \(Y\). It also shows that (5) is proper, being a closed subscheme of the projective scheme (3).

## Intrinsic weight

An open immersion is étale, so [Behrend, Proposition 1.5](https://arxiv.org/pdf/math/0507523) gives

\[
\nu_{M_\beta^{\mathrm{exc}}}
=\nu_{M_e}|_{M_\beta^{\mathrm{exc}}}.
\tag{6}
\]

The deformation theory of stable sheaves on the smooth Calabi–Yau threefold gives a symmetric obstruction theory, and its restriction to the proper open-and-closed piece (5) has virtual count

\[
\deg[M_\beta^{\mathrm{exc}}]^{\mathrm{vir}}
=\chi\!\left(M_\beta^{\mathrm{exc}},\nu_{M_\beta^{\mathrm{exc}}}\right)
=n_\beta^{\mathrm{sh}}.
\tag{7}
\]

For this implication use [Katz, Proposition 2.1](https://arxiv.org/pdf/math/0601193) for the obstruction theory in the present sheaf problem and [Behrend, Theorem 4.18](https://arxiv.org/pdf/math/0507523) for the equality with the weighted Euler characteristic. These results establish the correctness of the intrinsic weight in (7). They do not alone identify it with the separate generic-deformation count \(n_\beta^{\mathrm{def}}\).

## Every stable sheaf is a structure sheaf

The target of a smooth flopping contraction has rational Gorenstein terminal singularities. Therefore

\[
R^1f_*\mathcal O_Y=0.
\tag{8}
\]

All fibers have dimension at most one, so \(R^2f_*\mathcal I=0\) for every coherent ideal sheaf \(\mathcal I\) on \(Y\). For any closed subscheme \(D\subset Y\) set-theoretically supported on an exceptional fiber, apply these facts to

\[
0\longrightarrow\mathcal I_D\longrightarrow\mathcal O_Y
\longrightarrow\mathcal O_D\longrightarrow0.
\]

The resulting higher-direct-image sequence gives

\[
H^1(D,\mathcal O_D)=0.
\tag{9}
\]

This applies to nonreduced subschemes and requires no classification of individual curve thickenings. For the contraction hypotheses and rationality, see [Hua–Keller, §2.5](https://arxiv.org/pdf/1810.00749); the precise proper cohomological-dimension statement is [Stacks, Lemma 69.22.9, Tag 0A4T](https://stacks.math.columbia.edu/tag/0A4T).

**Proposition.** Every stable pure one-dimensional sheaf \(F\) with \(\chi(F)=1\) supported on \(E_z\) is \(\mathcal O_D\) for a pure one-dimensional subscheme \(D\subset Y\), and

\[
h^0(\mathcal O_D)=1,\qquad h^1(\mathcal O_D)=0.
\tag{10}
\]

**Proof.** Since \(F\) has one-dimensional support, \(H^i(F)=0\) for \(i\ge2\); thus \(\chi(F)=1\) supplies a nonzero section. Its image is a subsheaf \(\mathcal O_D\subset F\). Purity of \(F\) makes \(D\) pure one-dimensional. By (9), \(\chi(\mathcal O_D)=h^0(\mathcal O_D)\ge1\). The stability criterion (1) forces the inclusion to be equality. Equations (9) and \(\chi(F)=1\) give (10). ∎

Conversely, if \(D\) is a pure one-dimensional subscheme supported on an exceptional fiber and \(\chi(\mathcal O_D)=1\), then \(\mathcal O_D\) is stable. Indeed, any nonzero proper subsheaf \(A\subset\mathcal O_D\) is an ideal, so its quotient is \(\mathcal O_{D'}\) for a nonempty closed subscheme \(D'\subset D\). Equation (9), also valid when \(D'\) is zero-dimensional, gives \(\chi(\mathcal O_{D'})\ge1\). Hence \(\chi(A)\le0\), as required by (1).

## One closed point for each local cycle

The description has a stronger uniqueness consequence. A stable sheaf is simple. Every local function \(a\in\mathfrak m_z\subset\mathcal O_{Z,z}\) therefore acts on \(F\) by a scalar. Its action is nilpotent because \(F\) is set-theoretically supported on \(E_z\); hence the scalar is zero. Thus

\[
\mathfrak m_zF=0,
\tag{11}
\]

so \(D\) is contained in the scheme-theoretic fiber. In particular it is contained in \(S=f^{-1}(T)\), where \(T\) is a general local hyperplane section through \(z\).

For a smooth threefold flop, \(T\) is Du Val and \(S\to T\) is a normal partial resolution. This is the general-hyperplane construction recalled in [Bryan–Katz–Leung, §2, before Proposition 2.2](https://arxiv.org/pdf/math/9911056), citing Reid's Theorems 1.1 and 1.14. Fix one such \(S\). The exact sequence

\[
0\longrightarrow\mathcal I_{D/S}\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_D\longrightarrow0
\tag{12}
\]

shows that \(\mathcal I_{D/S}\) is a rank-one reflexive sheaf. Indeed, \(S\) is a normal Cohen–Macaulay surface and \(\mathcal O_D\) is pure of dimension one, hence Cohen–Macaulay; the depth lemma makes the ideal satisfy \(S_2\), and it is torsion free. A rank-one reflexive ideal on a normal surface is determined by its orders along prime divisors. Those orders are precisely the multiplicities of the cycle \([D]=\beta\). Consequently

\[
\mathcal I_{D/S}=\mathcal O_S(-\beta)
\quad\text{as a divisorial ideal,}
\tag{13}
\]

and \(D\) is uniquely determined by \(\beta\). Thus \(M_\beta^{\mathrm{exc}}\) is either empty or a zero-dimensional scheme with exactly one closed point. This proof permits reducible exceptional fibers and nonprimitive cycles. It is a direct extension of the structure-sheaf argument in [Katz, Proposition 3.3](https://arxiv.org/pdf/math/0601193), with (9) replacing a case-by-case calculation of the individual thickenings.

## Identification with the Hilbert component

The identification is scheme theoretic. For a flat family \(\mathcal F\) of these stable sheaves over a local base \(B\), equation (10) and cohomology-and-base-change make \(\pi_*\mathcal F\) a line bundle and \(R^1\pi_*\mathcal F=0\). The evaluation morphism

\[
\pi^*\pi_*\mathcal F\longrightarrow\mathcal F
\tag{14}
\]

is surjective, since it is surjective on every fiber. After the permitted twist by a line bundle from \(B\), it writes the family as \(\mathcal O_{\mathscr D}\) for a flat family of subschemes. Conversely, every flat deformation of \(D\) sufficiently near its Hilbert point is pure, has Euler characteristic one, remains in the exceptional-support open-and-closed locus, and is stable by the preceding proposition. Thus the local Simpson and Hilbert deformation functors agree. Their representing local schemes agree as well.

In particular, when nonempty, the point \([D]\) is isolated in

\[
\operatorname{Hilb}^{(H\cdot\beta)t+1}(Y).
\tag{15}
\]

Let \(m_\beta\) be the length of its local Hilbert ring. Then

\[
\boxed{n_\beta^{\mathrm{sh}}=m_\beta.}
\tag{16}
\]

To justify the equality with length rather than merely with an unspecified virtual weight, use the symmetric obstruction theory on the zero-dimensional Simpson scheme. [Behrend, Proposition 3.13 and Corollary 3.14](https://arxiv.org/pdf/math/0507523) present it locally as the zero scheme of an almost closed one-form on a smooth ambient scheme. The number of local equations equals the ambient dimension; the zero-dimensional zero scheme is consequently a complete intersection. Its virtual class is its ordinary zero-dimensional fundamental class, whose degree is its ring length. Theorem 4.18 then identifies this degree with the intrinsic Behrend-weighted Euler characteristic. This argument is not an assertion that the Behrend weight equals length for every arbitrary Artinian scheme.

At this point the remaining comparison is between the number of generic curves and the length in (16). The upper bound

\[
n_\beta^{\mathrm{def}}\le m_\beta
\tag{17}
\]

is sufficient and admits the following direct proof.

## Relative Hilbert scheme over a deformation DVR

Work with the completed germ of \(f\) at \(z\). Put \(R=\mathbf C[[s]]\), with fraction field \(K\). The simultaneous partial resolution construction gives a projective family of contractions

\[
\mathscr Y\xrightarrow{\mathscr f}\mathscr Z=\operatorname{Spec}\mathscr A
\longrightarrow\operatorname{Spec}R,
\tag{18}
\]

whose special fiber is the completed original contraction and whose geometric generic fiber contracts only disjoint \((-1,-1)\)-curves. Here \(\mathscr A\) is a complete local noetherian \(R\)-algebra and a flat hypersurface deformation of the completed isolated cDV singularity. This is obtained by perturbing the classifying map in [Nabijou–Wemyss, §2.6, Lemma 2.9 and Corollary 2.10](https://arxiv.org/pdf/2109.13289). Passing to a formal parameter retains the intersection multiplicities defining \(n^{\mathrm{def}}_\beta\). A finite ramified extension of \(R\) may be made to split the generic curves; it changes neither their geometric number nor the special-fiber local Hilbert length.

The local divisor lattice extends across this deformation, as in equations (2.H)–(2.I) of that source. Choose extensions \(\mathscr H\) of the chosen local relatively ample \(H\), and \(\mathscr L_i\) of a divisor basis dual to the original exceptional components. The extension of \(H\) is relatively ample after restricting to the germ: relative ampleness is open and holds on the special exceptional fiber. These bundles keep the degrees, and hence each local curve class \(\beta\), separately labeled. No extension to a global deformation of the compact threefold is required.

Fix \(e=H\cdot\beta>0\), and form

\[
\mathscr Q_e=
\operatorname{Hilb}^{et+1}(\mathscr Y/\mathscr Z).
\tag{19}
\]

This relative Hilbert scheme is projective over \(\mathscr Z\), including when \(\mathscr f\) is not flat. The exact representability input is [Grothendieck, FGA, Bourbaki exposé 221, Theorem 3.2](https://www.numdam.org/article/SB_1960-1961__6__249_0.pdf), applied to the quotient of \(\mathcal O_{\mathscr Y}\); its hypotheses are a projective morphism over a noetherian base and a coherent sheaf, not a flatness assumption on that morphism.

Every geometric point of (19) represents a one-dimensional subscheme of a fiber of \(\mathscr f\). Such a fiber must be nontrivial, so its image belongs to the relative singular locus of \(\mathscr Z/R\). That singular locus is finite over \(R\). To see this algebraically, its completed coordinate ring \(B\) has \(B/sB\) finite-dimensional over \(\mathbf C\), because the original cDV singularity is isolated. Thus a power of the maximal ideal of \(B\) is contained in \(sB\); completeness and topological Nakayama imply that \(B\) is a finite \(R\)-module.

The scheme-theoretic image of \(\mathscr Q_e\) in \(\mathscr Z\) is contained in a finite nilpotent thickening of this finite relative singular center. Indeed its defining ideal contains a power of the ideal of that center, since \(\mathscr A\) is noetherian and the underlying image lies in the center. Every such thickening is finite over \(R\), by its filtration by finite modules over the center. Consequently

\[
\mathscr Q_e\longrightarrow\operatorname{Spec}R
\quad\text{is proper.}
\tag{20}
\]

The use of a varying point of \(\mathscr Z\) in (19) is essential. Fixing the original point of the target would lose both the generic exceptional curves and infinitesimal motions of the special subscheme.

## Purity and finiteness of the relative fiber

There is no open-versus-proper problem from imposing purity in (19). Let \(D\) be any geometric fiber subscheme represented by (19). The vanishing (9), applied on that smooth flopping threefold, gives \(H^1(\mathcal O_D)=0\). Since its Hilbert polynomial is \(et+1\), it has \(h^0(\mathcal O_D)=1\).

If \(T\subset\mathcal O_D\) were its nonzero maximal zero-dimensional torsion subsheaf, then \(T\) would be an ideal and the quotient would be \(\mathcal O_{D'}\) for a nonempty one-dimensional subscheme. Equation (9) would give \(\chi(\mathcal O_{D'})\ge1\), contradicting

\[
1=\chi(\mathcal O_D)
=\operatorname{length}(T)+\chi(\mathcal O_{D'}).
\tag{21}
\]

Thus every point of (19) is already pure and corresponds to a stable structure sheaf. On the special fiber there are finitely many possible cycles of degree \(e\), and at most one subscheme for each cycle by (13). On the geometric generic fiber the subschemes are exactly the reduced ordinary flopping curves of degree \(e\): an ordinary small-contraction fiber is a reduced \(\mathbf P^1\), and no other positive-dimensional pure subscheme of it has Euler characteristic one. Both fibers of (20) are therefore finite. Properness and quasi-finiteness imply that \(\mathscr Q_e\) is finite over \(R\).

For its universal family, the integers

\[
\chi(\mathcal O_D\otimes\mathscr L_i)-\chi(\mathcal O_D)
=\mathscr L_i\cdot[D]
\tag{22}
\]

are locally constant. Select the open-and-closed part \(\mathscr Q_\beta\) on which they specify the local class \(\beta\). It is finite over \(R\). Its geometric generic fiber consists of exactly \(n^{\mathrm{def}}_\beta\) reduced points, since \(H^0(N_{\mathbf P^1/\mathscr Y_{\overline K}})=0\) for an ordinary flopping curve. If this number is positive, properness supplies a nonempty special fiber; its only closed point is the unique \(D_\beta\).

## The special fiber retains the absolute deformation ring

Let \(A\) be a local Artinian \(\mathbf C\)-algebra and let \(D_A\subset Y\times\operatorname{Spec}A\) be an arbitrary flat absolute Hilbert deformation of \(D_\beta\). Equation (10), cohomology-and-base-change and the unit section give a canonical isomorphism

\[
A\xrightarrow{\sim}H^0(D_A,\mathcal O_{D_A}).
\tag{23}
\]

The map from the affine completed target to these global sections therefore defines a unique \(A\)-valued point \(z_A\) of that target. The morphism \(D_A\to Z\) factors through \(z_A\), so \(D_A\) is a closed subscheme of the corresponding fiber product of \(Y\). Conversely every such relative Hilbert deformation is an absolute deformation. The two functors agree, including nilpotent target motions. Completion of the ambient compact source along the exceptional fiber does not change this proper-support Artin deformation functor.

It follows that the special fiber of \(\mathscr Q_\beta\) has the full local absolute Hilbert ring of \(D_\beta\). In particular

\[
\operatorname{length}_{\mathbf C}((\mathscr Q_\beta)_0)=m_\beta.
\tag{24}
\]

Write \(\mathscr Q_\beta=\operatorname{Spec}M\), with \(M\) a finite \(R\)-algebra. For a finite module over a DVR, its generic rank is at most the dimension of its special fiber. Therefore

\[
n^{\mathrm{def}}_\beta
=\dim_K(M\otimes_RK)
\le\dim_{\mathbf C}(M/sM)
=m_\beta.
\tag{25}
\]

This proves (17) and the theorem. No flatness of \(M\) has been presumed. In particular the proof avoids extending a deformation-invariance theorem for proper Calabi–Yau threefolds to a nonproper local family without checking its hypotheses.

## Consequence available to the bounded-source argument

Suppose a bounded source presentation supplies an upper bound \(D\) for \(H\cdot\beta\) on the local classes being counted. Every nonzero local contribution is then at most the length of a distinct isolated point in the finite union of relative Hilbert schemes with polynomials \(et+1\), \(1\le e\le D\). The quasi-finite-locus length bound used in [the frozen small-flop note](free-cover-small-flop.md#a-degree-bound-on-the-original-source) therefore bounds the sum of all these local contributions on any source fiber. This step needs neither a general weighted-Euler constructibility theorem nor exact equality between the deformation and sheaf counts.

The restricted-root degree bound and the ensuing finite adjacent-tensor and rank-two selector deductions are developed by the parent route. The present note supplies their missing multiplicity inequality in the general reducible setting. It leaves exact equality \(n^{\mathrm{def}}_\beta=n^{\mathrm{sh}}_\beta\) unclaimed; proving it by flatness or a compatible local virtual deformation theory is unnecessary for that boundedness deduction.
