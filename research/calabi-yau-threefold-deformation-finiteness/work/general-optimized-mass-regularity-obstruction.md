# Absolute minimum point mass does not force regularity

Date: 2026-10-25. Status: an actual smooth-projective obstruction to regularity of the generic stable-object classifying map, even at an absolute minimum of the optimized point mass. The new deductions await independent review. The stability-existence input is external and stated explicitly. This is not a counterexample to deformation finiteness or to existence of some other regular minimizing presentation.

The [semistable coverage theorem](general-semistable-head-model-bound.md) leaves a regularity requirement on the original Calabi–Yau parameter model. The present construction shows that a global Fourier–Mukai kernel, everywhere minimum self-Ext, a nowhere zero trace three-form, and absolute mass minimization do not imply that requirement. A nontrivial projective flop supplies the obstruction.

Continuation: [point-minimum selection obstruction](general-point-minimum-selection-obstruction.md) closes the remaining alternative under the stated external 2026 stability inputs: an explicit nonisomorphic projective flop admits no regular minimizing presentation at all. Its stability condition recognizes shifted point sheaves as the unique absolute mass minima. A regular-presentation strategy must therefore allow increased mass; existence of such presentations and a uniform bound on that increase remain open.

## A geometric stability condition with integral charge

Let \(X\) be a smooth projective complex threefold with \(\omega_X\simeq\mathcal O_X\), and fix an embedding

\[
\iota:X\hookrightarrow\mathbf P^n,
\qquad H=c_1(\mathcal O_X(1)).
\tag{1}
\]

The external construction of [Li–Liu–Liu–Macrì–Perry–Stellari–Zhao, equation (5.5) and Theorem 6.2](https://arxiv.org/pdf/2607.28411v1#page=35) gives geometric stability conditions \(\widetilde\sigma_X^{a,b}\) for every \(b\in\mathbf R\) and all sufficiently large \(a>0\). Their point sheaves are stable of phase one, and their central charge is

\[
\widetilde Z_X^{a,b}(E)
=-\int_{\mathbf P^n}e^{-(b+ia)H_{\mathbf P^n}}
\operatorname{ch}(\iota_*E)
=-\int_Xe^{-(b+ia)H}\operatorname{ch}(E)
\frac{\operatorname{td}(X)}{\operatorname{td}(\mathbf P^n)|_X}.
\tag{2}
\]

Choose an integer \(k\) sufficiently large and put

\[
b=-\frac{n+1}{2},
\qquad
a^2=\frac{n+1}{12}+2k.
\tag{3}
\]

The required lower bound on \(a\) is satisfied for all large \(k\). In degrees at most three,

\[
\operatorname{td}(X)=1+\frac{c_2(X)}{12},
\qquad
\operatorname{td}(\mathbf P^n)^{-1}|_X
=\exp\left(-\frac{n+1}{2}H+\frac{n+1}{24}H^2\right).
\tag{4}
\]

Substitution into (2) gives, with \(r=\operatorname{rk}E\),

\[
\operatorname{Re}\widetilde Z(E)
=-\chi(E)+kH^2c_1(E),
\tag{5}
\]

\[
\frac{36}{a}\operatorname{Im}\widetilde Z(E)
=36H\operatorname{ch}_2(E)+3rHc_2(X)
+(n+1-12k)rH^3.
\tag{6}
\]

Apply the positive diagonal real-linear transformation \((x,y)\mapsto(x,36y/a)\), together with its lift to the action on stability conditions. Denote the resulting geometric stability condition by \(\sigma_k\). Its central charge is

\[
Z_k(E)=-\chi(E)+kH^2c_1(E)
+i\left(36H\operatorname{ch}_2(E)+3rHc_2(X)
+(n+1-12k)rH^3\right).
\tag{7}
\]

Both parts are integers. A presentation using only integer Euler characteristics makes this especially explicit. Write \(\chi_j(E)=\chi(E(jH))\). Calabi–Yau Riemann–Roch yields

\[
\operatorname{Re}Z_k(E)
=k\chi_1(E)+k\chi_{-1}(E)-(2k+1)\chi_0(E),
\tag{8}
\]

\[
\operatorname{Im}Z_k(E)
=18\bigl(\chi_1(E)-\chi_{-1}(E)\bigr)
+(n-5-12k)rH^3.
\tag{9}
\]

Thus

\[
Z_k(K_{\mathrm{num}}(X))\subset\mathbf Z+i\mathbf Z,
\qquad Z_k(\mathcal O_x)=-1.
\tag{10}
\]

The positive diagonal action preserves stable objects and the point phase. The mass–Hom bound follows from Theorem 7.5 of the same source and is preserved by this action. The full numerical support property follows from [Cheng, Theorem 2.1](https://arxiv.org/html/2608.14540v1). These categorical dependencies remain separate from the unit's accepted papers; no BMT inequality is assumed here.

## Absolute minimum and a gap

Every nonzero semistable object has nonzero central charge in \(\mathbf Z+i\mathbf Z\), so its mass is at least one. Summing the Harder–Narasimhan factors gives

\[
m_{\sigma_k}(E)\ge1
\quad\text{for every nonzero }E\in D^b(X),
\qquad
m_{\sigma_k}(\mathcal O_x)=1.
\tag{11}
\]

Moreover, mass one forces stability. Two or more HN factors would already have total mass at least two. If the single semistable factor had two or more stable Jordan–Hölder constituents, their collinear charges would likewise give mass at least two.

For an unstable object with \(Z_k(E)=-1\), there is a stronger numerical gap:

\[
m_{\sigma_k}(E)\ge1+\sqrt2.
\tag{12}
\]

Indeed, its HN charges are at least two nonzero Gaussian integers summing to \(-1\). If one has norm at least \(\sqrt2\), (12) follows. Otherwise all are Gaussian units. Two units cannot sum to \(-1\), so there must be at least three and the mass is at least three. No assertion that the lower value in (12) is geometrically realized is needed.

## A minimizing flop presentation

Take a nontrivial projective ordinary flop of smooth strict Calabi–Yau threefolds

\[
Y\dashrightarrow X
\quad\text{over }Z,
\tag{13}
\]

and the standard Fourier–Mukai equivalence

\[
\Phi:D^b(Y)\xrightarrow{\sim}D^b(X).
\tag{14}
\]

Such projective geometry is available: a generic quintic containing a plane has sixteen ordinary double points, and blowing up the plane gives a smooth projective small Calabi–Yau resolution; see [Banagl–Maxim, Example 7.2](https://www.mathi.uni-heidelberg.de/~banagl/pdfdocs/BanaglMaxim.pdf#page=32). Its opposite projective flop is again smooth. The derived equivalence and its agreement with the ordinary point correspondence away from the exceptional locus are supplied by [Bridgeland, Theorem 1.1 and §4](https://arxiv.org/pdf/math/0009053).

Choose \(\sigma_k\) on the target \(X\) as above. On the common dense open set, \(\Phi(\mathcal O_y)=\mathcal O_x\). Consequently

\[
\inf_{\Psi,\,y}
m_{\sigma_k}\bigl(\Psi(\mathcal O_y)\bigr)=1,
\tag{15}
\]

where \(\Psi:D^b(Y)\simeq D^b(X)\) ranges over every equivalence and \(y\) over every point. The lower bound is (11), and the flop presentation attains it at every point of its common open set. The same value holds if one also varies the smooth model in the birational class. More generally, every smooth projective Calabi–Yau model birational to \(X\) realizes value one by composing flop equivalences.

The generic stable-object classifying map for (14) is exactly (13), with target the point-sheaf component \(X\) of stable moduli. That component is closed in the separated semistable good-moduli space because it is proper, and is open in stable moduli by the deformation theory of length-one sheaves. If the rational classifying map extended to a morphism on \(Y\), its image would remain in this closed component, giving a morphism \(Y\to X\) extending the nontrivial flop. This is impossible.

Locally at an ordinary flopping curve, the graph is its blowup, with exceptional surface \(\mathbf P^1\times\mathbf P^1\). The two graph projections contract opposite rulings. The target projection is nonconstant on every fiber of the source projection over the flopping curve, so it cannot descend to a morphism on any neighborhood of a point of that curve.

Every exceptional point image is therefore unstable for \(\sigma_k\). If one were stable, openness of stability would give a local stable-moduli morphism extending the flop there. Since the numerical class of the perfect point family is constant, its charge remains \(-1\), and (12) applies on the exceptional locus. Thus the globally defined family has mass one generically and a strictly larger mass on that locus, while still attaining the absolute optimized minimum (15).

## The structures retained by the example

The kernel in (14) is perfect on \(X\times Y\). Full faithfulness identifies the self-Ext algebra of every fiber with that of a smooth point and identifies its Kodaira–Spencer map with

\[
T_yY\xrightarrow{\sim}
\operatorname{Ext}^1_X\bigl(\Phi(\mathcal O_y),\Phi(\mathcal O_y)\bigr).
\tag{16}
\]

In particular its self-Ext dimensions are \((1,3,3,1)\) at every point, including the exceptional curves. The trace three-form induced by the kernel agrees on the common open set with the birational pullback of a volume form on \(X\), and hence is nowhere zero on \(Y\). Equivalently, the usual Calabi–Yau Serre pairings are preserved. None of these properties controls whether a fiber is stable for the fixed target stability condition.

The determinant class also detects the failure. For a family \(P\) with fixed fiber class \(v\), define its numerical Bayer–Macrì divisor by

\[
\ell_{P,\sigma_k}\cdot C
=\operatorname{Im}\left(-\frac{Z_k(\Phi_P(\mathcal O_C))}{Z_k(v)}\right).
\tag{17}
\]

The determinant construction is defined for a perfect family; its nefness theorem requires semistability of all fibers, as in [Bayer–Macrì, Theorem 1.1](https://arxiv.org/html/1203.4613v2). For the diagonal point family on \(X\), equations (7) and (10) give

\[
\ell_{\Delta,\sigma_k}=36H.
\tag{18}
\]

For the flop kernel, this determinant line class restricts on the common open set to (18). Line bundles on a smooth variety extend uniquely across a codimension-two complement, so \(\ell_{P,\sigma_k}\) is the strict transform of \(36H\). For an elementary flop it has negative degree on the original flopping ray. Hence absolute minimum point mass does not imply nefness of the family's moduli determinant either.

## Consequence for the selection problem

This example uses the existing objective which minimizes the mass at a point, or at a generic point. It does not minimize the supremum of the masses over the entire parameter variety. The distinction is essential: the exceptional fibers in the same minimizing presentation have the larger masses in (12).

The generic stable head here is the whole point image; there is no nonzero generic HN tail. Indeed (11) prevents a nontrivial HN filtration at mass one. Thus the construction does not settle whether a separate argument using a nonzero fixed-tail HN cut can force extension or produce descent. It does rule out any extension argument based only on the global equivalence kernel, point deformation dimension, Calabi–Yau trace, and optimized point mass.

Nor does it rule out the existence of a different minimizing equivalence from the same \(Y\) whose stable classifying map is regular. Proving such a choice requires an additional selection mechanism; regularity cannot simply be assigned to every minimizer. Likewise, no conclusion about infinitely many birational models or deformation classes follows from this single-flop obstruction.

The new quantitative conclusion is that the entire birational class can lie at the absolute lowest point-mass level while individual minimizing presentations retain indeterminacy and a non-nef determinant. A continuation must control the original parameter model by information beyond that mass minimum, or directly construct a regular presentation rather than infer regularity from minimization.
