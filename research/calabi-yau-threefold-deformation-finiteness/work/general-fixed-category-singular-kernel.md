# A big noncompact-type boundary for a curve-ideal partner

Date: 2026-10-27. Status: a new necessary condition on an actual nodal curve-ideal Fourier–Mukai kernel, obtained from a higher-dimensional Arakelov inequality. It strengthens the earlier nonempty-boundary result and excludes genus two on a nonfibered target. The deduction awaits independent mathematical review. It supplies no upper bound on the Hodge volume and does not settle fixed-category partner finiteness.

## Setting and result

Fix a smooth projective strict Calabi–Yau threefold \(X\). Suppose a closed incidence \(\mathcal Z\subset X\times Y\) defines an equivalence

\[
\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X),
\tag{1}
\]

where \(Y\) is another strict Calabi–Yau threefold and

\[
f:\mathcal Z\longrightarrow Y
\tag{2}
\]

is a flat family of connected stable curves of genus \(g\ge2\), with smooth general fiber. Put

\[
E=f_*\omega_{\mathcal Z/Y},\qquad
\lambda=c_1(\det E),\qquad
B=\bigl(f_{\mathrm{mod}}^*\delta_0\bigr)_{\mathrm{red}}.
\tag{3}
\]

Here \(f_{\mathrm{mod}}:Y\to\overline{\mathcal M}_g\) is the classifying map and \(\delta_0\) is the divisor of curves having a nonseparating node. Thus \(B\) records precisely the noncompact-type fibers, with reduced multiplicities. Since the general fiber is smooth, this pullback is an effective Cartier divisor when nonempty. Separating-node divisors are omitted from \(B\).

Assume \(Y\) is nonfibered, in the sense used in the [global reduction](general-counterexample-construction.md). The [preceding geometric argument](general-fixed-category-geometric-selection.md#full-jacobian-variation-on-a-nonfibered-partner) gives a generically finite extended Jacobian map

\[
j:Y\longrightarrow\mathcal A_g^{\mathrm{Sat}},
\tag{4}
\]

and \(\lambda\) is nef and big. The present refinement is

\[
\boxed{\quad \frac g2 B-\lambda\ \text{is pseudoeffective}.\quad}
\tag{5}
\]

Consequently:

* The reduced noncompact-type divisor \(B\) is big.
* Its Hodge degree satisfies

    \[
    \boxed{\qquad B\lambda^2\ge\frac2g\lambda^3>0.\qquad}
    \tag{6}
    \]

* At least one component of \(B\) has two-dimensional image under \(j\). Noncompact degeneration cannot be confined to divisors contracted to curves or points by the Hodge map.
* Necessarily \(g\ge3\). In particular, every strict Calabi–Yau target admitting a presentation (1)–(2) of genus two is fibered. For a fixed \(X\), only finitely many such targets occur up to ordinary isomorphism, by the established finiteness of its fibered partner sector.

The first three assertions concern the entire stable-curve mechanism, independently of any particular construction format. The [stabilization argument below](#passage-from-a-nodal-family) extends all the conclusions to connected nodal curve families, allowing rational tails and bridges.

## The logarithmic inequality

Let \(U=Y\setminus B\). Every fiber over \(U\) is of compact type, so its relative Jacobian is an abelian scheme over \(U\). In particular, the polarized weight-one variation of Hodge structure extends across separating-node loci. It has rank \(2g\), Hodge bundle \(E|_U\), and a generically immersive period map because (4) is generically finite in characteristic zero.

Choose a projective log resolution

\[
\pi:\widetilde Y\longrightarrow Y
\tag{7}
\]

that is an isomorphism over \(U\), and set \(D=(\pi^{-1}B)_{\mathrm{red}}\). Its reduced boundary has simple normal crossings. The Hodge determinant of the Deligne extension of this variation is \(\pi^*\det E\).

For clarity, this last identification uses the stable nodal hypothesis. Around a generic boundary point, a transverse disk gives a semistable nodal degeneration, whose monodromy is unipotent and whose extended \(F^1\) is the direct image of the relative dualizing sheaf. The same description holds at a generic point of an exceptional divisor after base change: node-smoothing parameters acquire nonnegative multiplicities and residues remain nilpotent. Direct image for stable curves commutes with base change. Checking these identifications at every prime divisor suffices for the determinant line bundles. No semipositivity statement for an arbitrary singular curve family is being assumed.

The precise numerical input is [Brunebarbe, *Increasing hyperbolicity of varieties supporting a variation of Hodge structures with level structures*, Theorem 1.6 and Example 1.8, pp. 5–6](https://arxiv.org/pdf/2007.12965#page=5). For a weight-one variation of rank \(2g\) with generically immersive period map, it gives the pseudoeffective inequality

\[
\pi^*\lambda\le\frac g2\bigl(K_{\widetilde Y}+D\bigr).
\tag{8}
\]

The convention \(A\le C\) here means that \(C-A\) is pseudoeffective. This is an inequality of numerical divisor classes, rather than an asserted inclusion of line bundles. The sharper curvature constant in that theorem is unnecessary here.

Since \(K_Y\simeq\mathcal O_Y\), the canonical divisor \(K_{\widetilde Y}\) is \(\pi\)-exceptional. Also \(\pi_*D=B\). Proper birational pushforward preserves pseudoeffectivity: push forward effective approximating classes and use continuity. Applying it to (8) gives exactly (5).

Because \(\lambda\) is big, the sum of \(\lambda\) and a pseudoeffective class is big. Equation (5) therefore makes \(B\) big. Intersecting (5) with \(\lambda^2\) gives (6), since \(\lambda\) is nef and nef complete-intersection curve classes pair nonnegatively with pseudoeffective divisors. One can justify the latter assertion by replacing \(\lambda\) with \(\lambda+\epsilon H\) for an ample \(H\), then taking \(\epsilon\to0\).

There is also a qualitative proof of bigness that does not require the numerical constant. [Brunebarbe–Cadorel, *Hyperbolicity of varieties supporting a variation of Hodge structure*, Theorem 1.1](https://arxiv.org/pdf/1707.01327#page=1), makes \(K_{\widetilde Y}+D\) big when the period map is immersive at one point. Its birational pushforward is \(B\). The quantitative form (8) additionally gives (6).

## The boundary must retain surface variation

The Hodge line on \(\mathcal A_g^{\mathrm{Sat}}\) is ample as a rational line bundle, and its pullback is \(\lambda\). Consequently, for any prime divisor \(T\subset Y\),

\[
\lambda^2T=0
\quad\text{if}\quad
\dim j(T)\le1.
\tag{9}
\]

If every component of \(B\) had image of dimension at most one, (9) would give \(\lambda^2B=0\), contradicting (6). Thus the noncompact boundary retains a genuine two-dimensional variation of the abelian parts of the limiting Jacobians.

This is stronger than merely requiring a nonseparating node somewhere. In particular, a proposed partner construction whose noncompact-type locus is entirely exceptional for the Hodge contraction fails (1)–(2) on a nonfibered target.

For \(g=2\), the Satake boundary is

\[
\mathcal A_2^{\mathrm{Sat}}\setminus\mathcal A_2
=\mathcal A_1^{\mathrm{Sat}},
\qquad \dim\mathcal A_1^{\mathrm{Sat}}=1.
\tag{10}
\]

Every noncompact-type fiber maps into this boundary. Equations (9)–(10) contradict (6). Hence genus two is impossible under the nonfibered hypothesis.

To obtain the stated fibered conclusion without assuming finite fundamental group separately, use the [fundamental-group reduction](quotient-reduction.md): a strict Calabi–Yau threefold with infinite fundamental group is already fibered. In the remaining finite-fundamental-group case, the earlier spherical argument excludes an everywhere compact-type family. Thus its extended Jacobian map is nonconstant. If its image has dimension one or two, Stein factorization gives a fibration; if the target were nonfibered, its image would have dimension three and the contradiction above would apply.

## A direct genus-two calculation

The genus-two obstruction also has a short determinant proof. On \(\widetilde Y\), the logarithmic Kodaira–Spencer map for the weight-one variation is

\[
\operatorname{Sym}^2(\pi^*E)
\longrightarrow
\Omega^1_{\widetilde Y}(\log D).
\tag{11}
\]

Both bundles have rank three. The map is generically an isomorphism, since a generically finite map to \(\mathcal A_2\) has injective differential at a general point. Taking determinants and using \(\det\operatorname{Sym}^2E=(\det E)^3\) yields an effective divisor \(R\) with

\[
K_{\widetilde Y}+D=3\pi^*\lambda+R.
\tag{12}
\]

The logarithmic Kodaira–Spencer identification and determinant formula are recorded in [Yau–Zhang, *Hodge bundles on smooth compactifications of Siegel varieties and applications*, Lemma 1.8](https://archive.ymsc.tsinghua.edu.cn/pacm_download/27/8788-Hodge-bundle-YauZhang-2012.pdf#page=12). They apply to the pulled-back variation; an auxiliary level structure is not an additional assumption on \(Y\).

Intersect (12) with \((\pi^*\lambda)^2\). The canonical divisor and every \(\pi\)-exceptional divisor have intersection zero. Every strict transform of a component of \(B\) also has intersection zero by (10). The left side is therefore zero, whereas the right side is at least \(3\lambda^3>0\), a contradiction.

For \(g\ge3\), \(\operatorname{Sym}^2E\) has rank greater than three, so this particular determinant calculation does not extend. The general inequality (5) still applies.

## Passage from a nodal family

Suppose more generally that the original defect family (2) is flat and has connected nodal fibers of genus \(g\ge2\), with smooth general fiber. Its abstract stabilization exists over the same base:

\[
\mathcal Z\xrightarrow{c}\mathcal Z^{\mathrm{st}}
\xrightarrow{f^{\mathrm{st}}}Y.
\tag{13}
\]

The precise input is [Stacks Project, Lemmas 109.23.4–109.23.5](https://stacks.math.columbia.edu/tag/0E7B): stabilization contracts rational tails and bridges, commutes with base change, and satisfies \(Rc_*\mathcal O_{\mathcal Z}=\mathcal O_{\mathcal Z^{\mathrm{st}}}\). Consequently

\[
R^1f_*\mathcal O_{\mathcal Z}
\simeq R^1f^{\mathrm{st}}_*\mathcal O_{\mathcal Z^{\mathrm{st}}},
\qquad
f_*\omega_{\mathcal Z/Y}
\simeq f^{\mathrm{st}}_*\omega_{\mathcal Z^{\mathrm{st}}/Y}.
\tag{14}
\]

The second isomorphism follows from relative duality. Contracting rational tails and bridges preserves the first Betti number of the dual graph, so a fiber is of compact type exactly when its stabilization is. Thus \(B\), \(E\), \(\lambda\), and the extended Jacobian map are unchanged.

The spherical extension used to force a noncompact-type fiber belongs to the original ideal kernel (1), whose bundle \(V=E^\vee\) is unchanged by (14). All the hypotheses needed for the Hodge argument therefore remain available. The stabilized family is used to define the classifying map and Hodge extension; it need not embed in \(X\), and its ideal sheaf is not asserted to be a new equivalence kernel.

Hence (5)–(6), the required surface variation of the boundary, and the genus-two fibered conclusion hold for every connected nodal curve-ideal family in this setting.

## Relation to source incidence and categorical extension

The companion [orthogonality calculation](general-singular-curve-kernel-orthogonality.md) identifies the same Hodge class directly from full faithfulness:

\[
\lambda=p_*\bigl(q^*[C_y]\cdot[\mathcal Z]\bigr).
\tag{15}
\]

For the original embedded nodal family, let \(\kappa=f_*c_1(\omega_f)^2\), let \(\delta\) be the total node discriminant with multiplicity, and put \(A=f_*q^*c_2(X)\). Its normal-bundle calculation gives

\[
\kappa=7\lambda-\frac12A,
\qquad
\delta=5\lambda+\frac12A.
\tag{16}
\]

These are equalities for the original incidence. The reduced noncompact boundary \(B\) is a different divisor: it omits separating nodes and forgets multiplicities. Abstract stabilization preserves \(B\) and \(\lambda\), while it can change the original \(\kappa\) and \(\delta\). Equation (16) must keep all its terms attached to the same embedded family.

The [categorical extension analysis](general-categorical-boundary-extension.md) treats degeneration in the source-moduli direction. For a generic curve-ideal equivalence over a trait whose source extends smoothly, its relative Hilbert closure already provides a projective moduli space and an untwisted universal ideal. A smooth Fourier–Mukai filling follows if special self-\(\operatorname{Ext}^1\) dimensions remain at most three and distinct point images remain \(\operatorname{Ext}^1\)-orthogonal. Thus the geometric boundary here and the Ext defects there provide concrete quantities to study; neither calculation proves the needed upper bound or the absence of those defects.

## Remaining quantitative gap

The new result identifies an actual divisor whose geometry must be controlled: the reduced noncompact-type boundary \(B\). It is intrinsic to the selected stable curve family, contains a component with surface variation, and satisfies a lower comparison with the Hodge line. It does not follow that \(B\), \(\lambda\), or \(g\) is bounded as the equivalence and target vary.

In particular, (6) controls \(\lambda^3\) only in terms of the still-unbounded quantity \(gB\lambda^2\). The spherical constraints on \(V=E^\vee\), including \(H^0(V)=H^1(V)=0\) and \(\operatorname{End}(E)\simeq H^2(V)\), do not presently give an upper bound on that quantity. A fixed-source bound on the actual noncompact boundary, or a mechanism forcing its Hodge-visible component to yield a fibration or a standard birational model, remains the next missing input.

The argument requires an everywhere connected nodal curve defect family of genus at least two, with smooth general fiber. It does not make an arbitrary Fourier–Mukai kernel such a family. For more singular defects, a general semistable-reduction procedure can alter the base; no such procedure preserving the original strict Calabi–Yau target or its derived category is asserted.
