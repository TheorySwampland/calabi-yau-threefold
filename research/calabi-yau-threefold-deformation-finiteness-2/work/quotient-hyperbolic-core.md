# Cubic geometry of the rational Lorentz core

Date: 2026-10-28. Status: a new conjugate-summand obstruction and a rational-square-ray extension of the retained geometric selector. The new deductions await independent review. The geometric step inherits the stated evidence status of the predecessor's surface-duality and fixed-support small-fixed-part lemmas at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`; it is kept separate from the representation-only bound in the companion note.

## Result

Let \(Y\) be a smooth projective threefold with

\[
 K_Y\simeq\mathcal O_Y,
 \qquad H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0,
 \qquad |\operatorname{Aut}(Y)|=\infty.
 \tag{1}
\]

Write

\[
 V=N^1(Y)_{\mathbb Q},\qquad
 c=c_2(Y),\qquad F(D)=D^3,
 \qquad C_0=\operatorname{Nef}(Y)\cap\ker c,
 \qquad C_0\cap V=\{0\}.
 \tag{2}
\]

The retained [null-face reduction](quotient-null-face.md) makes every class of \(C_0\) nonbig. Also \(c\ne0\), since otherwise any integral ample class would contradict (2). The [common-product theorem](quotient-null-face-geometry.md#one-common-product-ray) supplies a canonical ray \(\mathbb R_{>0}\gamma\) and a Lorentz form on \(S=\operatorname{span}_{\mathbb R}C_0\), with

\[
 DE=q(D,E)\gamma\quad(D,E\in S).
 \tag{3}
\]

The [representation theorem](quotient-lorentz-representation.md) defines

\[
 W_\gamma=\text{the rational envelope of }\gamma,
 \qquad K=\operatorname{Ann}_V(W_\gamma+\mathbb Qc),
 \qquad k=\dim_{\mathbb Q}K.
 \tag{4}
\]

It proves that a non-elementary hyperbolic image has an absolutely irreducible real Lorentz core \(L\subset K_{\mathbb R}\), spanned by actual nef Perron endpoint rays, with

\[
 d=\dim_{\mathbb R}L\ge3,\qquad k\ge2d.
 \tag{5}
\]

Let \(E\subset K\) be the smallest rational subspace containing \(L\). No algebraicity of the original coordinates of \(L\) or \(\gamma\) is assumed.

**Theorem A.** Assume the common product ray is rational, so it contains a nonzero \(\gamma_0\in N_1(Y)_{\mathbb Q}\). If the actual hyperbolic action is non-elementary, then

\[
 \boxed{\dim_{\mathbb Q}E=md\text{ for an integer }m\ge3,
 \qquad k\ge3d\ge9.}
 \tag{6}
\]

Consequently, when the common product ray is rational and \(k\le8\), the actual group \(\operatorname{Aut}(Y)\) is virtually infinite cyclic. In particular it has finitely many actual conjugacy classes of finite subgroups and of free actions by each fixed finite abstract group. On a fixed source there is a bounded invariant ample selector after actual automorphism conjugacy.

**Corollary B.** Under (1)–(2), every source with \(\rho(Y)\le7\) has virtually infinite cyclic actual automorphism group. The same conclusion holds in arbitrary rank under the criterion in Theorem A. If \(\gamma\) is proportional to \(c\), Theorem A applies through source rank nine; if \(\gamma\) is rational and independent of \(c\), it applies through source rank ten.

The last two thresholds follow from \(k=\rho(Y)-1\) and \(k=\rho(Y)-2\), respectively. They are conditional on rationality of the product ray. No universal rationality of that ray is asserted.

The representation-only theorem (5) and its \(k\le5\) consequence do not depend on the predecessor's geometric selector. The stronger conclusion (6), including the rank-seven corollary, does use that retained geometry with its recorded evidence status.

## Exact retained geometric input

The input authority and pinned predecessor commit are recorded in [the unit's input table](../input/README.md). Only the following parts of the predecessor are used.

* [Surface duality, §A cone from one-dimensional products](../../calabi-yau-threefold-deformation-finiteness/work/general-smooth-euler-zero-selector.md#a-cone-from-one-dimensional-products): on a smooth projective threefold, if \(\alpha\) is nef with \(\nu(\alpha)=2\), a real space \(W\) contains \(\alpha\), and \(W^2\subset\mathbb R\alpha^2\), then the open cone
    \[
     \mathcal P_{\alpha,H}(W)
     =\{u\in W:Hu^2>0,\ H\alpha u>0\}
     \tag{7}
    \]
    is pseudoeffective for every ample \(H\). The proof tests the class on ample surfaces on every smooth birational modification, applies surface Hodge index and surface Riemann–Roch, and then uses [Boucksom–Demailly–Păun–Peternell, Definition 1.3(v) and Theorem 2.2](https://arxiv.org/pdf/math/0405285). Testing only complete intersections on \(Y\) would not supply the stated duality.
* [The pseudoeffective small-fixed-part lemma](../../calabi-yau-threefold-deformation-finiteness/work/general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class): on a smooth strict projective Calabi–Yau threefold, fix finitely many prime divisors \(B_i\), positive rational \(\delta_i\) with \((Y,\delta_iB_i)\) klt, and put
    \[
     q_i=6/\delta_i,\qquad
     c_i=cB_i,\qquad c_i^-=\max\{-c_i,0\}.
     \tag{8}
    \]
    If an integral pseudoeffective numerical class has a decomposition
    \[
     D=P+\sum_i a_iB_i,\qquad
     P\in\overline{\operatorname{Mov}}(Y),\quad
     a_i\ge0,\quad cD=0,
     \tag{9}
    \]
    and \(\sum_i a_i(q_i+c_i^-/2)<1\), then \(D\) is nef.

The second lemma's dependency is the [fixed-prime cone-length estimate and local small-flop Chern formula](../../calabi-yau-threefold-deformation-finiteness/work/general-exceptional-chern-correction.md#a-uniform-intersection-bound-for-fixed-prime-support). Its constants may depend arbitrarily on the fixed primes. Its proof makes the first negative contraction small by movability and uses the positive local flop first moment; it never requires a uniform lower bound for \(c_2\) on Type-III primes. The current unit independently retains the required [movable Chern inequality](quotient-rank-two-small.md#a-chern-zero-movable-class). The correction concerning arbitrary nonnormal Type-III contractions does not enter this dependency path.

The predecessor's stated cubic-zero selector assumes, in addition, \(c\ne0\), \(\alpha^2=\kappa c\) for \(\kappa>0\), and cubic vanishing on the **minimal rational envelope** of \(\alpha\). Its statement explicitly says that it does not require \(c_3(Y)=0\), full holonomy, or an ample-section hypothesis. The two constituent lemmas above are more general and give the following rational-ray extension. Their inherited evidence status is retained; no independent reproof or audit of them is claimed here.

## A rational square ray with zero envelope cubic

**Proposition 1.** Let \(Y\) satisfy the smooth projective strict Calabi–Yau conditions in (1), without requiring an infinite automorphism group. Let \(\alpha\ne0\) be nef with

\[
 \nu(\alpha)=2,\qquad c\alpha=0,
 \qquad \alpha^2\in\mathbb R_{>0}\gamma_0,
 \qquad 0\ne\gamma_0\in N_1(Y)_{\mathbb Q}.
 \tag{10}
\]

Let \(W_\alpha\subset N^1(Y)_{\mathbb Q}\) be the minimal rational envelope of \(\alpha\), and suppose

\[
 F|_{W_\alpha}=0.
 \tag{11}
\]

Then nonzero rational nef Chern-null classes exist in \(W_\alpha\). In fact these classes span \(W_\alpha\).

**Proof.** Minimal rationality and the rational functional \(c\) give

\[
 W_\alpha\subset\ker c.
 \tag{12}
\]

The Hodge form \(q_\alpha(u,v)=\alpha uv\) has one positive eigenvalue and otherwise nonpositive eigenvalues: it is a limit of ample Hodge forms and \(q_\alpha(H,H)>0\). Modulo its radical it is Lorentzian. Since \(\nu(\alpha)=2\), the vector \(\alpha\) is isotropic and not radical. Polarizing (11), the image of \((W_\alpha)_{\mathbb R}\) in that quotient is totally isotropic, hence has dimension one. Therefore

\[
 \alpha w\in\mathbb R\alpha^2=\mathbb R\gamma_0
 \quad\bigl(w\in(W_\alpha)_{\mathbb R}\bigr).
 \tag{13}
\]

Let \(D\in N^1(Y)_{\mathbb Q}\) annihilate \(\gamma_0\), and let \(w_i\) be a rational basis of \(W_\alpha\). The rational functional \(w\mapsto Dw_iw\) vanishes at \(\alpha\) by (13), so it vanishes on all of \(W_\alpha\). Rational classes span the rational hyperplane \(\gamma_0^\perp\). It follows that

\[
 uv\in\mathbb R\gamma_0
 \quad\bigl(u,v\in(W_\alpha)_{\mathbb R}\bigr).
 \tag{14}
\]

This is the only change to the predecessor's rational-envelope step: use the rational annihilator of \(\gamma_0\) in place of that of \(c\). The conclusion is not inferred directly from the single quadratic relation in (10).

The retained surface-duality lemma applies to (14). The cone (7) is pseudoeffective and contains a relative open neighborhood of \(\alpha\) in \((W_\alpha)_{\mathbb R}\). Choose a rational pseudoeffective basis \(u_1,\ldots,u_s\) in that cone and a bounded relative open box \(\mathcal U\) of strictly positive combinations of these basis vectors. The negative parts \(N_\sigma(u_i)\) have a finite union of prime supports \(\{B_1,\ldots,B_t\}\). Subadditivity and homogeneity of divisorial asymptotic multiplicities give constants \(b_i\ge0\) such that

\[
 N_\sigma(u)\le\sum_i b_iB_i\quad(u\in\mathcal U).
 \tag{15}
\]

Put \(\Lambda=W_\alpha\cap N^1(Y)_{\mathbb Z}\). Minimality of \(W_\alpha\) says that no nonzero rational linear functional on it vanishes at \(\alpha\). Hence the continuous flow \(t\alpha\) has dense positive tails in the compact torus \((W_\alpha)_{\mathbb R}/\Lambda\). For any sequence \(\epsilon_j\downarrow0\), choose \(t_j\to+\infty\) so that \(t_j\alpha\) modulo \(\Lambda\) lies in the image of \(-\epsilon_j\mathcal U\). Thus

\[
 D_j=t_j\alpha+\epsilon_ju_j\in\Lambda,
 \qquad u_j\in\mathcal U.
 \tag{16}
\]

Each \(D_j\) is pseudoeffective, is Chern-null by (12), and satisfies

\[
 N_\sigma(D_j)
 \le\epsilon_j\sum_i b_iB_i,
 \tag{17}
\]

because \(N_\sigma(\alpha)=0\). The finite support is chosen before the approximation; it is not deduced from a numerical norm bound. Apply the retained lemma (8)–(9) to the divisorial Zariski decomposition of \(D_j\). Its finite sum is at most

\[
 \epsilon_j\sum_i b_i(q_i+c_i^-/2),
 \tag{18}
\]

which is less than one for large \(j\). Thus these integral classes are nef and nonzero. Their rational span contains the limit \(D_j/t_j\to\alpha\); minimality makes that span all of \(W_\alpha\). This proves the proposition. \(\square\)

This proof uses neither nonnegativity of \(c\) on the full pseudoeffective cone nor \(\gamma_0\parallel c\). Negative Chern degrees on the finitely many chosen primes are retained in (18). Smoothness is needed by the retained Hodge, Zariski, and smooth-flop arguments. The strict Calabi–Yau conditions provide the integral divisor setting used in those lemmas. The Riemann–Roch input here is on smooth ample surfaces in the surface-duality lemma; no positive threefold Euler characteristic or nonzero \(c_3(Y)\) is assumed.

## The rational envelope is a sum of conjugate simple modules

Return to (1)–(5), and suppose the hyperbolic action is non-elementary. Let \(\Gamma\) be the actual rational numerical action on \(V\). Absolute irreducibility of \(L_{\mathbb C}\) is the result already proved in [the companion](quotient-lorentz-representation.md#the-lorentz-core-is-absolutely-irreducible); it is not reproved here.

The companion's descent lemma gives

\[
 E_{\mathbb C}
 =\operatorname{span}_{\mathbb C}
 \{\sigma L_{\mathbb C}:\sigma\in\operatorname{Aut}(\mathbb C/\mathbb Q)\}.
 \tag{19}
\]

Every conjugate in (19) is a \(\Gamma\)-invariant irreducible complex subspace of dimension \(d\), because the actual matrices are rational. Beginning with \(L_{\mathbb C}\), choose a conjugate not contained in the invariant sum already chosen. Its intersection with that sum is an invariant subspace of the new irreducible module; it must be zero. Repeating this process terminates in finite dimension and yields

\[
 E_{\mathbb C}=L_1\oplus\cdots\oplus L_m,
 \qquad L_1=L_{\mathbb C},\qquad
 L_i=\sigma_iL_{\mathbb C},\qquad
 \dim_{\mathbb C}L_i=d.
 \tag{20}
\]

Thus \(\dim_{\mathbb Q}E=md\). This is semisimplicity of the particular sum of simple submodules (19), not an assumption that the ambient rational representation or its group algebra is semisimple. It does not assert that every distinct conjugate in (19) occurs as a separate direct summand.

If \(m=1\), then \(L\) is rational. Choose finitely many actual nef endpoint rays that span \(L\); their strictly positive combinations contain a nonempty open subset of \(L\) lying in \(C_0\). A rational \(L\) supplies a nonzero rational point there, contradicting (2). Hence \(m\ge2\).

## Two conjugate summands force a zero cubic

By (4)–(5), \(E\subset K\) and \(\gamma E=0\). For every \(x\in L\), (3) therefore gives

\[
 d(F|_E)_x(v)=3x^2v=0\quad(v\in E_{\mathbb R}).
 \tag{21}
\]

Thus \(L_{\mathbb C}\) lies in the affine singular locus of the rational cubic \(F|_E\). Applying \(\sigma_i\) shows that every summand \(L_i\) in (20) lies in that same singular locus.

Suppose \(m=2\), so \(E_{\mathbb C}=L_1\oplus L_2\). Polarization of (21) gives

\[
 F(L_1,L_1,E_{\mathbb C})=0,
 \qquad
 F(L_2,L_2,E_{\mathbb C})=0,
 \tag{22}
\]

where \(F(-,-,-)\) denotes the symmetric trilinear intersection form. Every cubic monomial on two complementary summands has at least two entries from one summand. Consequently (22) annihilates every term, and

\[
 \boxed{F|_E=0.}
 \tag{23}
\]

The second summand need not be real. All statements (21)–(23) are valid after complexification, and zero after scalar extension implies zero for the original rational cubic.

Assume now that the common ray is rational. Choose finitely many actual nef Perron endpoint classes spanning \(L\), and let \(\alpha\) be a sum with strictly positive coefficients. This sum belongs to \(C_0\). Since it includes two independent future null rays in the Lorentz core,

\[
 H\alpha^2>0,\qquad \alpha^3=0,
 \qquad \nu(\alpha)=2.
 \tag{24}
\]

Its square is a positive multiple of a rational generator \(\gamma_0\) by (3). Its minimal rational envelope satisfies

\[
 W_\alpha\subset E\subset K\subset\ker c,
 \qquad F|_{W_\alpha}=0
 \tag{25}
\]

by (23). Proposition 1 therefore produces a nonzero rational nef Chern-null class, contrary to (2). This excludes \(m=2\), proves \(m\ge3\), and establishes Theorem A's dimension bound.

The same argument gives a useful formulation independent of numerical thresholds: a non-elementary core with rational common product ray cannot have a rational envelope generated by only two conjugate simple summands. It is the actual nef endpoint cone and Proposition 1 that turn the zero cubic into a contradiction; zero cubic alone is not used as a nefness criterion.

## Rank consequence and actual finite action

If \(k\le8\) and the common ray is rational, (6) excludes a non-elementary image. The retained hyperbolic action is discrete, has finite kernel, and has no parabolic elements. Its infinite elementary image preserves a geodesic and is virtually infinite cyclic, by [the elementary-action argument](quotient-lorentz-representation.md#elementary-image-and-finite-subgroup-conjugacy). Lifting through the finite kernel gives the claimed conclusion for the **actual** automorphism group. The same argument gives finitely many actual finite-subgroup conjugacy classes, including finitely many labelings for a fixed abstract group. Averaging an ample line bundle over representatives and transporting by the actual conjugacies gives the fixed-source invariant selector.

For \(\rho(Y)\le7\), if \(\gamma\) is not proportional to \(c\), then

\[
 \dim(W_\gamma+\mathbb Qc)\ge2,
 \qquad k\le\rho(Y)-2\le5.
 \tag{26}
\]

The representation-only theorem already gives virtual cyclicity. If \(\gamma\) is proportional to \(c\), its ray is rational and \(k=\rho(Y)-1\le6\), so Theorem A applies. This proves Corollary B without assuming rationality of the common ray in advance.

The family-level consequence uses the distinct [generic actual-conjugacy bridge](quotient-irrational-action.md#a-generic-actual-conjugacy-bridge). Replacing its residual-source rank-five input by Corollary B extends the same proof to algebraically bounded source collections of Picard rank at most seven: finite free quotients meet finitely many of the specified smooth-projective deformation classes. Its rational-null and finite-automorphism branches are unchanged. The algebraic-boundedness upgrade additionally uses that note's retained deformation-nef-spectrum theorem and Martinelli–Schreieder–Tasin input; it is not a consequence of the representation argument alone.

## Remaining alternative

An unresolved non-elementary case with rational common product ray must have at least three conjugate simple summands in the rational envelope of its actual Lorentz core, with \(k\ge9\). When the product ray is irrational, the representation-only restriction \(k\ge2d\ge6\) remains; Proposition 1 cannot be applied by treating an irrational annihilator hyperplane as rational.

No actual strict Calabi–Yau threefold with the full rational-point-free face (2) is constructed here. No general arithmeticity, compact hyperbolic quotient, finite generation, or torsion-conjugacy theorem is inferred in the remaining range. The actual irrational minimal-face example in the geometry companion has rational big points elsewhere in its full Chern-null face, and does not satisfy (2).
