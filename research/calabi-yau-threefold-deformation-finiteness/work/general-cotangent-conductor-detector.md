# Conductor cohomology on an arbitrary crepant boundary

Date: 2026-10-27. Status: a proposed general restriction on singular and nonnormal crepant exceptional components, with a complete cohomological deduction, pending independent mathematical review. The argument uses only the first cotangent MCM condition. It does not assume that an auxiliary embedded resolution remains crepant or inherits cotangent MCM.

The [crepant-model rigidity theorem](general-crepant-partial-extraction.md#result) gives the input \(H^1(Y,T_Y)=0\) on the original smooth crepant model. The key new step is to count and cancel the cohomology introduced by a noncrepant embedded resolution. This removes the good-boundary hypothesis from the rationality and odd-cohomology conclusions.

## Result

Let \((X,x)\) be an isolated locally algebraic Gorenstein canonical complex threefold germ, and let \(f:Y\to X\) be a smooth projective crepant resolution. Assume that \(\Omega_X^{[1]}\) is MCM. Write \(E=f^{-1}(x)_{\mathrm{red}}\), and let \(D_1,\ldots,D_r\) be its exceptional prime divisors. Then:

* Every resolution of the normalization of \(D_i\) is a rational surface.
* Every normalization \(D_i^\nu\) has rational singularities. Consequently, a normal \(D_i\) has only Du Val singularities.
* Let \(S_i\to D_i^\nu\to D_i\) be a smooth resolution, and let \(B_i\) be the strict transform, with its divisorial multiplicities, of the conductor on \(D_i^\nu\). Then
  \[
  \boxed{H^1(B_i,\mathcal O_{B_i})=0.}
  \tag{CD1}
  \]
  Its reduced support is therefore a disjoint union of nodal trees of smooth rational curves.
* Every one-dimensional component of the nonnormal locus of a \(D_i\), and every one-dimensional component of \(D_i\cap D_j\) for \(i\ne j\), has rational normalization.
* The entire original exceptional fiber satisfies
  \[
  \boxed{H^3(E,\mathbf Q)=0.}
  \tag{CD2}
  \]

Before imposing rigidity, the proof gives a quantitative statement. If \(Y\) is any smooth resolution of an isolated complex threefold singularity and \(S_i\) resolves each original exceptional prime, then

\[
\boxed{\sum_i q(S_i)\leq h^1(Y,\Omega_Y^2).}
\tag{CD3}
\]

Cohomology on a resolution is taken on its germ along the exceptional fiber. In the crepant setting, contraction with a local volume form identifies the right side with \(h^1(Y,T_Y)\).

These conclusions do not prove that \(E\) is normal, smooth, seminormal, or SNC. They also do not construct a logarithmic extension of a tangent connection.

## Irregularity detector

Take an embedded resolution \(h:Y'\to Y\) by blowups at smooth centers in the exceptional fiber such that \(E'=(fh)^{-1}(x)_{\mathrm{red}}\) is SNC. Centers of codimension one need not be used. Denote its smooth curve centers by \(C_1,\ldots,C_s\), and put \(G=\sum_\alpha g(C_\alpha)\).

The noncompact Dolbeault blowup formula gives

\[
h^1(Y',\Omega_{Y'}^2)=h^1(Y,\Omega_Y^2)+G.
\tag{CD4}
\]

A curve center contributes \(H^0(C_\alpha,\Omega^1_{C_\alpha})\); a point center contributes nothing in bidegree \((2,1)\). The formula holds for noncompact complex manifolds by [Meng, Theorem 1.2](https://arxiv.org/pdf/1806.11435#page=2), so it applies on arbitrarily small representatives and passes to the germ.

The original primes have smooth strict transforms \(S_i\). A new exceptional prime from a curve blowup is initially ruled over \(C_\alpha\), and subsequent modifications are birational, so its irregularity is \(g(C_\alpha)\). A prime from a point blowup is rational. Thus

\[
\sum_{A\subset E'}q(A)=\sum_iq(S_i)+G.
\tag{CD5}
\]

For an SNC divisor in a smooth threefold there is an exact restriction sequence

\[
0\longrightarrow\Omega_{Y'}^2(\log E')(-E')
\longrightarrow\Omega_{Y'}^2
\longrightarrow\bigoplus_{A\subset E'}\omega_A
\longrightarrow0.
\tag{CD6}
\]

In coordinates \(E'=(z_1\cdots z_k=0)\), \(k\leq3\), restriction to a component retains only the tangential coefficient of a two-form. Its kernel has exactly the indicated logarithmic generators.

Local Steenbrink vanishing gives

\[
H^2\bigl(Y',\Omega_{Y'}^2(\log E')(-E')\bigr)=0.
\tag{CD7}
\]

This is a statement about a good resolution, with no crepancy requirement on \(Y'\). The differential-form vanishing is recalled in [Friedman–Laza, immediately before Theorem 2.5](https://arxiv.org/pdf/2203.11738#page=8), citing the general vanishing theorem.

Cohomology of (CD6) and Serre duality on the smooth surfaces give

\[
h^1(Y',\Omega_{Y'}^2)\geq
\sum_{A\subset E'}h^1(A,\omega_A)
=\sum_iq(S_i)+G.
\tag{CD8}
\]

Subtracting the same \(G\) in (CD4) proves (CD3).

For the original crepant model, rigidity and \(K_Y\simeq\mathcal O_Y\) give \(H^1(Y,\Omega_Y^2)=0\). Hence

\[
q(S_i)=0\qquad\text{for every original exceptional prime.}
\tag{CD9}
\]

The new ruled surfaces on \(Y'\) may have positive irregularity; their contributions were counted, not set to zero. No vanishing of \(H^1(Y',T_{Y'})\) is asserted.

## Negativity and conductor

The [cotangent Picard theorem](general-cotangent-picard.md#result) and relative ampleness give an effective exceptional cycle

\[
Z=\sum_i z_iD_i,\qquad z_i>0,\qquad -Z\text{ is }f\text{-ample},
\tag{CD10}
\]

as in the [crepant-model argument](general-crepant-partial-extraction.md#good-exceptional-boundary). This construction does not require smooth components. A positive power of a relative polarization is trivial on the puncture, hence is the line bundle of an exceptional divisor. Negativity makes that divisor \(-Z\); a zero coefficient would contradict ampleness on a general curve of the corresponding prime.

The same cycle excludes curve components of the fiber outside \(\bigcup_iD_i\). An effective Cartier divisor has nonnegative degree on a curve not contained in its support, whereas \(-Z\) has positive degree on every contracted curve. Thus \(E=\bigcup_iD_i\).

Fix \(D=D_i\). It is an integral Cartier divisor in the smooth threefold, so it is Gorenstein with \(\omega_D\simeq\mathcal O_D(D)\). For an ample Cartier divisor \(H\) on \(D\), restriction and adjunction give

\[
0>(Z|_D)\cdot H
=z_iK_D\cdot H+
\sum_{j\ne i}z_j(D_j|_D)\cdot H.
\tag{CD11}
\]

The last summands are nonnegative, hence \(K_D\cdot H<0\).

Let \(\nu:\overline D\to D\) be the normalization, let \(\pi:S\to\overline D\) be a resolution, and set \(\rho=\nu\pi\). Finite duality identifies

\[
\nu_*\omega_{\overline D}
\simeq
\mathcal H om_D(\nu_*\mathcal O_{\overline D},\omega_D)
=\mathfrak c_D\otimes\omega_D,
\tag{CD12}
\]

where \(\mathfrak c_D\) is the conductor. The duality input is [Stacks, Lemma 47.16.1](https://stacks.math.columbia.edu/tag/0A7M). The last equality follows because a homomorphism from the finite normalization to \(O_D\) is multiplication by an element of the conductor.

In codimension one on \(\overline D\), write the conductor as \(\mathcal O_{\overline D}(-\overline B)\), where \(\overline B\geq0\). Thus \(K_{\overline D}+\overline B=\nu^*K_D\). For its strict transform \(B\), equality away from the exceptional curves of \(\pi\) gives

\[
K_S+B=\rho^*K_D+A_{\mathrm{exc}},
\tag{CD13}
\]

where \(A_{\mathrm{exc}}\) is supported on those exceptional curves. No sign is assigned to its coefficients. The divisor \(P=\rho^*H\) is nef and big and has zero intersection with \(A_{\mathrm{exc}}\). Therefore

\[
(K_S+B)\cdot P=K_D\cdot H<0.
\tag{CD14}
\]

In particular \(K_S\) is not pseudoeffective. The classification of smooth projective surfaces makes \(S\) ruled; (CD9) makes it rational. Neither normality nor smoothness of \(D\) was assumed.

## Rational normalization

The inequality \(K_D\cdot H<0\) gives \(H^0(D,\omega_D)=0\): a nonzero section of an invertible sheaf on an integral projective surface defines an effective Cartier divisor, with nonnegative degree against an ample divisor. Serre duality yields \(H^2(D,\mathcal O_D)=0\).

The normalization sequence is

\[
0\longrightarrow\mathcal O_D
\longrightarrow\nu_*\mathcal O_{\overline D}
\longrightarrow Q_D\longrightarrow0,
\qquad \dim\operatorname{Supp}Q_D\leq1.
\tag{CD15}
\]

Since \(H^2(Q_D)=0\), it follows that \(H^2(\overline D,\mathcal O_{\overline D})=0\). The normal surface \(\overline D\) has only isolated singularities, so \(R^1\pi_*\mathcal O_S\) has finite support. Leray gives

\[
H^1(S,\mathcal O_S)
\longrightarrow H^0(\overline D,R^1\pi_*\mathcal O_S)
\longrightarrow H^2(\overline D,\mathcal O_{\overline D}).
\tag{CD16}
\]

Both outside groups vanish. Hence \(R^1\pi_*\mathcal O_S=0\), proving rational singularities of \(\overline D\). If \(D\) is normal, it is also Gorenstein, hence has rational double points, equivalently Du Val singularities over \(\mathbf C\); see [Stacks, §54.12](https://stacks.math.columbia.edu/tag/0BGB).

## Conductor cycle

Equation (CD14) gives \(H^0(S,\omega_S(B))=0\). Rationality of \(S\) and the exact sequence

\[
0\longrightarrow\omega_S
\longrightarrow\omega_S(B)
\longrightarrow\omega_B
\longrightarrow0
\tag{CD17}
\]

give \(H^0(B,\omega_B)=0\). The effective Cartier curve \(B\) is Gorenstein even when it is nonreduced. Serre duality proves (CD1).

The map \(H^1(\mathcal O_B)\to H^1(\mathcal O_{B_{\mathrm{red}}})\) is surjective because its kernel sheaf has dimension at most one. Thus \(H^1(\mathcal O_{B_{\mathrm{red}}})=0\). For a reduced curve on a smooth surface, the normalization genus formula then forces each connected component to be a nodal tree of smooth rational curves. Positive geometric genus, a self-singularity, a tangency, a triple point, or a cycle would contribute positively to its arithmetic genus.

Each curve in the nonnormal locus of \(D\) is dominated by a component of \(B\), after resolving the normalization. A nonconstant image of a rational curve has rational normalization. This proves the claim about the self-conductor locus.

## Gluing-curve detector

For the entire reduced fiber, let

\[
n:\overline E=\coprod_iD_i^\nu\longrightarrow E
\tag{CD18}
\]

be its normalization. Let \(C\subset E\) be the reduced locus where \(n\) is not an isomorphism, and put \(\overline C=(n^{-1}C)_{\mathrm{red}}\). These are projective spaces, with \(C\) and \(\overline C\) of dimension at most one.

The normalization square has an exact sequence of constant sheaves

\[
0\longrightarrow\mathbf Q_E
\longrightarrow n_*\mathbf Q_{\overline E}\oplus\mathbf Q_C
\longrightarrow n_*\mathbf Q_{\overline C}
\longrightarrow0.
\tag{CD19}
\]

At a point with \(m\) inverse images, the last map is
\((a_1,\ldots,a_m;b)\mapsto(a_1-b,\ldots,a_m-b)\), proving exactness. Its cohomology sequence respects mixed Hodge structures.

The preceding result gives \(H^1(\overline E,\mathbf Q)=0\). Moreover \(H^2(E,\mathbf Q)\) is pure of type \((1,1)\). Indeed, rationality of \(X\) gives \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\) on a sufficiently small representative. The exponential sequence identifies \(H^2(Y,\mathbf Z)\) with the holomorphic Picard group. Retraction to \(E\), or the equivalent cofinal-neighborhood statement, shows that every rational class on \(E\) is a rational linear combination of first Chern classes of line bundles. On the projective \(E\), these have weight two and type \((1,1)\).

Thus the relevant part of (CD19) is

\[
H^1(C,\mathbf Q)\longrightarrow H^1(\overline C,\mathbf Q)
\longrightarrow H^2(E,\mathbf Q).
\tag{CD20}
\]

The middle group has weights at most one. Strictness of the weight filtration makes its map to the last group zero, giving

\[
\boxed{H^1(C,\mathbf Q)\longrightarrow H^1(\overline C,\mathbf Q)
\text{ is surjective}.}
\tag{CD21}
\]

Let \(\Gamma\) be an irreducible component of \(D_i\cap D_j\), \(i\ne j\). If it belongs to the nonnormal locus of either component, its normalization is already rational. Otherwise, above its general point there is at least one normalization branch in each of \(D_i^\nu,D_j^\nu\), giving at least two finite covers of \(\Gamma^\nu\).

The weight-one quotient of (CD21) is the sum of pullback maps on \(H^1\) of normalized irreducible curves. If \(\Gamma^\nu\) has genus \(g\), its source summand has dimension \(2g\); each of the two target summands has dimension at least \(2g\), because finite curve pullback is injective over \(\mathbf Q\). No other source curve maps to these summands. Surjectivity forces \(g=0\). This allows arbitrary tangency and singularities at special points; it controls geometric genus, not smoothness of the original gluing curve.

## Odd cohomology cancellation

For the auxiliary good resolution \(Y'\), the restriction map

\[
\bigoplus_{A\subset E'}H^2(A,\mathbf Q)
\longrightarrow\bigoplus_{\Gamma\subset E'^{[2]}}H^2(\Gamma,\mathbf Q)
\tag{CD22}
\]

is surjective by [Friedman–Laza, Proposition 3.1(iv)](https://arxiv.org/pdf/2203.11738#page=10), whose statement explicitly does not require crepancy. In Mayer–Vietoris, this removes the only contribution to degree three besides the surface cohomology; triple points have no positive-degree cohomology. Hence

\[
H^3(E',\mathbf Q)\simeq\bigoplus_{A\subset E'}H^3(A,\mathbf Q),
\qquad b_3(E')=2\sum_Aq(A)=2G.
\tag{CD23}
\]

The ordinary blowup formula on the same noncompact neighborhoods gives

\[
b_3(Y')=b_3(Y)+2G.
\tag{CD24}
\]

A reference without compactness is [Meng, Theorem 1.2 with zero twisting form](https://arxiv.org/pdf/1806.06622#page=2). Retraction identifies \(b_3(Y')=b_3(E')\) and \(b_3(Y)=b_3(E)\). Equations (CD23)–(CD24) prove (CD2). Positive-genus centers contribute to both sides and cancel. No vanishing of integral torsion is inferred.

## Remaining analytic issue

The normalization is rational with rational singularities, its strict conductor satisfies (CD1), normalized gluing curves are rational, and the original exceptional fiber has no rational third cohomology. These conclusions hold for an arbitrary exceptional boundary on the specified smooth crepant model.

The unresolved local data include nonnormal gluing, conductor multiplicity, Du Val points on a normal component, and tangency between components. The auxiliary blowups change the canonical divisor and cannot be inserted into the good-crepant-tree theorem as though they preserved its hypotheses. A further argument must control these local data through the actual tangent connection or higher Schur vanishing, or handle their discrepancies explicitly.
