# Hartogs filling for the actual flat pencil

Date: 2026-10-16. Status: a direct extension theorem across a possibly nonanalytic hole with a specified cylindrical geometry. It uses the actual Bedford–Taylor/classical identity, the full-cone positive secant current, and the flatness already proved on any existing smooth invariant carrier. No analyticity, measure bound, or capacity bound is imposed on the hole. The theorem does not assert that an arbitrary boundary point admits this geometry.

## Accepted input

Write the actual fixed pencil in a coordinate domain as

\[
\mathcal P=(U,V,C),\qquad
U=i\alpha\wedge\bar\alpha,\quad
V=i\beta\wedge\bar\beta,\quad
C=i(\alpha\wedge\bar\beta+\beta\wedge\bar\alpha)
\tag{1}
\]

almost everywhere on its measurable carrier, with zero value outside that carrier. Its entries are closed currents with continuous local potentials. The full Bedford–Taylor products agree with the classical coefficient products, as proved in [the null-Lagrangian note](quotient-null-pencil-null-lagrangian.md).

For a second smooth pencil \(\mathcal Q\) of the form (1), possibly with dependent factors, put \(Z=\mathcal P-\mathcal Q=(Z_U,Z_V,Z_C)\). Fix the same constant \(K>3/2\) as in the accepted secant calculation. The current

\[
\Theta(Z)=-K(Z_U^2+Z_V^2)-Z_C^2-Z_U\wedge Z_V
\tag{2}
\]

is positive and closed of bidegree \((2,2)\). Its definition uses Bedford–Taylor products for the actual entries and ordinary multiplication by the smooth entries of \(\mathcal Q\). Hence it is exactly the classical secant form almost everywhere. Positivity on every complex two-plane is [the full-form secant conclusion](quotient-null-pencil-defect.md). When \(\mathcal Q(x)\) is nondegenerate, zero trace of (2) forces \(\mathcal P(x)=\mathcal Q(x)\).

The smoothness of \(\mathcal Q\) is relevant: the individual product identity for two unrelated rough pencils would not, by itself, identify their cross-products.

We use \(dd^c=i\partial\bar\partial\). If \(Z_j=dd^c u_j\) with continuous potentials, then

\[
\Theta(Z)=dd^c\Xi,
\qquad
\Xi=-K(u_UZ_U+u_VZ_V)-u_CZ_C-u_UZ_V.
\tag{3}
\]

In particular, wherever all \(Z_j\) vanish, \(\Xi\) vanishes as well, even if the chosen potentials do not vanish there.

## A current supported properly over a curve

Let

\[
D=\Delta_z\times B_R^2,
\qquad 0<r<R,
\qquad \pi:D\longrightarrow\Delta_z.
\tag{4}
\]

Here \(B_R^2\subset\mathbf C_w^2\) is a Euclidean ball. Suppose \(T\) is a positive closed \((2,2)\)-current on \(D\), with support contained in \(\Delta\times\overline B_r^2\), and

\[
T=dd^c\Xi
\tag{5}
\]

for an order-zero \((1,1)\)-current \(\Xi\) with the same support property. Then

\[
\boxed{T=0.}
\tag{6}
\]

**Proof.** All pushforwards and integrations below are proper over compact subsets of \(\Delta\). The current \(\pi_*T\) has bidegree \((0,0)\). For a compactly supported test \((1,1)\)-form \(\varphi\) on the base, choose a cutoff in \(w\) equal to one near \(\overline B_r^2\). Integration by parts in (5) gives

\[
\langle\pi_*T,\varphi\rangle
=\langle\Xi,dd^c\pi^*\varphi\rangle=0,
\tag{7}
\]

because \(dd^c\varphi=0\) in complex dimension one. Cutoff derivatives occur outside the support of \(\Xi\). Thus \(\pi_*T=0\).

Let \(\omega_z=i\,dz\wedge d\bar z\) and \(\omega_w=dd^c|w|^2\). Positivity and (7) imply that the positive measure \(T\wedge\omega_z\) is zero. For a nonnegative compactly supported smooth \(\chi(z)\), closedness and a second integration by parts give

\[
\int_D\chi\,T\wedge\omega_w
=\int_D |w|^2T\wedge dd^c\chi=0.
\tag{8}
\]

Again a fiber cutoff may be inserted without producing a term on the support of \(T\). The final equality follows from \(T\wedge\omega_z=0\), since \(dd^c\chi\) is a scalar multiple of \(\omega_z\). Hence the trace of \(T\) against \(\omega_z+\omega_w\) is zero on every compact subcylinder, and positivity gives (6). \(\square\)

The exactness with a properly supported potential in (5) is essential. Positivity and closedness alone would only make \(\pi_*T\) a nonnegative constant, with no reason for that constant to vanish.

## Shell extension theorem

**Theorem.** Assume the actual pencil is smooth and nondegenerate on the entire shell

\[
A=\Delta\times(B_R^2\setminus\overline B_r^2).
\tag{9}
\]

Assume its connection there is flat, as supplied in the actual setting by [smooth dynamical flatness](quotient-null-smooth-flatness.md). Then the actual pencil is equal on all of \(D\) to a smooth real-analytic pencil constructed from extended holomorphic flat data. That pencil is flat wherever its two factors are independent. Its possible rank-drop set has measure zero.

The region inside the shell can contain an arbitrary closed rough set. The conclusion concerns the actual currents there, not merely an independently constructed continuation of the shell data.

**Proof.** The shell (9) is simply connected: the punctured ball in \(\mathbf C^2\) retracts onto \(S^3\). Its flat \(SU(1,1)\) bundle therefore has trivial monodromy. The flat normal form supplies single-valued smooth primitives \(a_1,a_2\), a holomorphic period \(\lambda:A\to\mathbb D\), and locally a phase \(\theta\), such that

\[
\alpha_j=
\frac{e^{i\theta}(da_j+\lambda d\bar a_j)}
{\sqrt{1-|\lambda|^2}},
\qquad j=1,2.
\tag{10}
\]

The primitives exist globally because the flat-frame one-forms are closed and the shell is simply connected. The functions

\[
W_j=a_j+\lambda\bar a_j
\tag{11}
\]

are single-valued and holomorphic. These assertions use the same developing data as [the analytic-boundary extension note](quotient-null-flat-period-extension.md#period-geometry-of-a-smooth-patch); a global choice of the phase in (10) is unnecessary.

Hartogs extension in the two \(w\)-variables extends \(W_1,W_2,\lambda\) to holomorphic functions on \(D\). The extension depends holomorphically on \(z\), either by the parameter-dependent integral formula or uniqueness on overlapping product charts. The compact-hole theorem used here is [Demailly, Chapter I, Theorem 3.28](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/analgeom/agbook.pdf#page=28).

The extended period still takes values in \(\mathbb D\). Indeed, for fixed \(z\) and any sphere \(|w|=s\), \(r<s<R\), compactness gives \(\max_{|w|=s}|\lambda(z,w)|<1\). The maximum principle applies to its holomorphic extension inside that sphere. Locally on \(D\), the denominator \(1-|\lambda|^2\) is consequently bounded away from zero.

On all of \(D\), define

\[
a_j=\frac{W_j-\lambda\bar W_j}{1-|\lambda|^2},
\qquad
b_j=\frac{dW_j-\bar a_jd\lambda}
{\sqrt{1-|\lambda|^2}}.
\tag{12}
\]

The forms \(b_j\) have type \((1,0)\) and are real analytic. Use them in (1) to construct \(\mathcal Q\). The entries are closed. For every real linear combination \(W=sW_1+tW_2\), the corresponding rank-one form has the explicit potential

\[
\frac{|W|^2-\operatorname{Re}(\lambda\bar W^2)}
{1-|\lambda|^2},
\tag{13}
\]

whose \(dd^c\) is \(i(sb_1+tb_2)\wedge\overline{(sb_1+tb_2)}\). Polarization gives all three closed entries. On \(A\), \(b_j\) differs from \(\alpha_j\) by the common phase, so \(\mathcal Q=\mathcal P\).

Set \(Z=\mathcal P-\mathcal Q\). Its entries vanish on the shell. The cylinder is Stein and contractible, so each closed real \((1,1)\)-current with local continuous potentials has a global \(dd^c\)-potential: the de Rham and Dolbeault vanishing give a distributional potential, whose difference from every local continuous potential is pluriharmonic and hence smooth. Choose these global continuous potentials in (3). It gives a current \(\Xi\) supported in \(\Delta\times\overline B_r^2\). The current \(\Theta(Z)\) is positive, closed, and has the same support property. The preceding current lemma yields

\[
\Theta(Z)=0.
\tag{14}
\]

The nonnegative real-analytic function \(|b_1\wedge b_2|^2\) is nonzero on \(A\), so its zero set in the connected domain \(D\) has Lebesgue measure zero. At every other point where the actual coefficient identities hold, the strict secant inequality with nondegenerate \(\mathcal Q\) and (14) gives \(\mathcal P=\mathcal Q\). Both pencils have order-zero absolutely continuous coefficients, so this equality holds as currents on all of \(D\). This proves the theorem. \(\square\)

The same proof applies if the shell already has a compatible flat continuation atlas with generically independent factors, including its rank-drop points. Such an atlas explicitly supplies the flat affine transition data even where the connection cannot be recovered by pointwise division. Simple connectivity still gives the global developing functions, and generic independence suffices for the final almost-everywhere strictness argument. This is the atlas used in [the Hausdorff-null boundary theorem](quotient-null-thin-boundary.md#flat-continuation-data).

## Geometric consequence and limitation

The theorem excludes a nonsmooth hole that is locally proper over a complex curve with a surrounding shell of smooth nondegenerate pencil. The argument fills the hole even if it has positive measure or a highly irregular boundary. It also gives the usual compact-hole continuation when a simply connected full shell in a coordinate ball lies in the smooth nondegenerate locus.

Two qualifications remain necessary. First, the filled pencil can have a rank-drop set; the theorem extends smoothness and the flat formula, rather than proving nondegeneracy at every point. Second, an arbitrary closed complement of a smooth patch need not be contained in the inner part of any such cylinder. The current argument does not construct the surrounding shell, turn the whole rough locus into an analytic set, or obtain global monodromy control.

Thus this is an actual continuation mechanism through a specified nonanalytic boundary. To use it globally, one must still show that the maximal continuation domain admits enough such fillings, or derive a geometric obstruction from the failure of these fillings. No assertion that every rough boundary is Hartogs removable is made.
