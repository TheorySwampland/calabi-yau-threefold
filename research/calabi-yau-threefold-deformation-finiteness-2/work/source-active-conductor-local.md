# The active support along a conductor curve

Date: 2026-10-28. Status: new local identities and boundedness lemmas in the actual ideal-kernel sector, awaiting independent review. The full support may be nonnormal, reducible, or nonreduced. A regular actual tangent section is assumed whenever its Cartier zero curve \(A\) is used. No assertion of seminormality or semi-log-canonicity of the full support is made.

## Result

Retain the actual point sheaf at a noncommon source point, with full effective Cartier divisorial fiber \(S\subset Y\), residual curve \(C\), and nef line

\[
\lambda=\omega_S\otimes\mathcal O_S(A)
\simeq\mathcal O_S(S+A).
\tag{L1}
\]

When a regular actual tangent section exists, its zero scheme \(A\) is a locally complete-intersection Gorenstein curve in smooth \(Y\), with \(HA\le K\) and one of finitely many Hilbert polynomials. For a reduced integral component \(R\subset A\), let \(n_R\) be its generic multiplicity in \(A\).

Three mechanisms do not require normality of \(S\).

1. If \(n_R=1\), then \(S\) is regular at the generic point of \(R\). The coefficient-one conductor and finite conormal-defect argument consequently extends across isolated singular points of \(S\), even when \(S\) is globally nonnormal.
2. If \(S\) is singular generically along \(R\), and the canonical first conormal map of the bounded flag \((A,R)\) has generic rank one, then its torsion-free kernel is exactly \(\mathcal O_R(-S)\). This line is intrinsically bounded. Hence \(SR\) is bounded, and nefness of \(\lambda\) gives a uniform lower bound for \(AR\). This includes every such component of multiplicity two or three, and every curvilinear transverse multiple component.
3. For the full fixed curve cycle \(F\) and the moving cycle \(M\) of a regular tangent system,
   \[
   A\cdot M\ge0,
   \qquad A^2\ge\sum_{R\subset F}n_R\,AR.
   \tag{L2}
   \]
   These are Cartier-line degrees on curve cycles. No Mumford pairing on a nonnormal surface is invoked.

Generic rank zero of the first conormal map leaves a transverse Artin complete intersection of embedding dimension two and length at least four. The higher-order refinement below also controls it when the support equation has order strictly above the first nonzero order of the tangent ideal. These are limits of the local kernel method; the separate actual transport argument now handles the full integral proper-residual sector without a conductor bound.

## The two Jacobian maps are different

Locally the actual restricted incidence equations are

\[
f(x,y)=h(y)a(y),\qquad
g(x,y)=h(y)b(y),
\qquad I_C=(a,b).
\tag{L3}
\]

Let \(E\) be the restricted rank-two incidence conormal bundle. The parameter derivative on the full Cartier scheme factors as

\[
E\xrightarrow{(a,b)}\mathcal O_S(-S)
\xrightarrow{dh}\Omega_Y|_S.
\tag{L4}
\]

The source derivative is the separate map \(E\to T_x^*X\otimes\mathcal O_S\). On reduced points it has rank two when the original curve is smooth at \(x\), and rank one when it has a node there.

At a singular point of \(S\), the reduced value of \(dh\) is zero. The rank of the total incidence Jacobian there is therefore the source rank. Thus the local equations allow a singular support point at which the original curve is smooth and the total incidence is smooth. Singularity of the support alone has not identified an original node or a discriminant parameter.

There is an additional implication on a **fixed tangent curve**. If \(R\) is not a component of \(C\), the residual pair is unimodular generically on \(R\). Vanishing of all actual tangent determinants

\[
k_v=a\,\partial_vg-b\,\partial_vf
\tag{L5}
\]

on \(R\) then forces the source rank to be one. Closedness extends this rank condition, and the everywhere-nodal original family excludes rank zero. The specified source point is a node over the whole reduced \(R\), and the node Hessian gives

\[
\lambda^{\otimes2}|_R\simeq\mathcal O_R,
\qquad\lambda R=0.
\tag{L6}
\]

This distinction is essential: a singular-support curve need not be a fixed tangent curve. The formulas do not show that the entire conductor of \(S\) lies in the original node locus. Nor does normality of the total incidence exclude the allowed codimension-two or codimension-three singular loci appearing in (L4).

## Coefficient one forces generic regularity of the support

At the generic point of a reduced prime \(R\subset A\), the ring

\[
B=\mathcal O_{Y,\eta_R}
\]

is a regular local ring of dimension two. The actual Cartier tangent divisor has ideal \((h,k)\), and

\[
n_R=\operatorname{length}_B B/(h,k).
\tag{L7}
\]

If \(n_R=1\), then \((h,k)\) is the maximal ideal of \(B\). The two linear classes form a basis of \(\mathfrak m_B/\mathfrak m_B^2\). In particular \(h\notin\mathfrak m_B^2\), so \(S\) is regular at \(\eta_R\). A genuine generic conductor or component-intersection curve contained in \(A\) must therefore have multiplicity at least two in \(A\).

For a coefficient-one **fixed** \(R\not\subset C\), the rest of the conductor argument concerns the bounded curve \(A\), not normality of \(S\). The finite-duality calculation separating the normalization \(\overline R\) from the rest of \(A\) gives

\[
\nu_R^*\omega_A\simeq\omega_{\overline R}(\Delta_R),
\qquad
2g(\overline R)-2+\deg\Delta_R=0,
\tag{L8}
\]

using \(\omega_A=\lambda|_A\) and (L6). The [coefficient-one conductor lemma](source-nonzero-pencil.md#the-coefficient-one-conductor-has-degree-two) therefore has the same consequences here. A component meeting the rest of \(A\) is smooth rational, with conductor degree two. An isolated component is Cartier on \(S\), because the Cartier scheme \(A\) equals \(R\) near its support; its arithmetic genus is one, allowing the retained singular node or cusp alternative.

For the smooth rational case, write \(I_R=(u,v)\) and \(I_A=(h,k)\). The determinant of the conormal map

\[
(I_A/I_A^2)|_R\longrightarrow I_R/I_R^2
\tag{L9}
\]

cuts \(\Delta_R\). Its \(h\)-column is generically nonzero by (L7). The common zero divisor \(B_R\) of that column divides the determinant, so

\[
B_R\le\Delta_R,\qquad\deg B_R\le2.
\tag{L10}
\]

This proof permits isolated nonnormal points or intersections with other components of the full support along \(R\). Generic normality of the full surface was only a previous way to ensure that the column was nonzero; coefficient one now supplies that fact directly.

The exact source-plane correction and \(E\le D_R+B_R\) calculation in [source-pencil-discriminant.md](source-pencil-discriminant.md#the-exact-finite-obstruction-on-a-horizontal-rational-component) therefore retain their stated degrees. For an isolated Cartier component, the regular-sequence graded calculation in [source-tail-hilbert-limit.md](source-tail-hilbert-limit.md#the-regular-sequence-calculation-on-a-singular-cartier-fixed-curve) applies. These local deductions alone do not extend the full-integral source-arc argument to an arbitrary reducible \(S\); that distinction is recorded below.

## The intrinsic conormal kernel at a multiple conductor prime

For any bounded flag consisting of the lci \(A\) and a reduced integral component \(R\), set

\[
\mathcal E=(I_A/I_A^2)|_R,
\qquad
\mathcal F=I_R/I_R^2,
\qquad
\mathcal F_{\mathrm{tf}}=\mathcal F/\mathcal T_0(\mathcal F),
\tag{L11}
\]

where \(\mathcal T_0\) is the maximal zero-dimensional torsion subsheaf. The first sheaf is a rank-two vector bundle on \(R\); the third is torsion-free on the integral curve. Inclusion of ideals induces the intrinsic map

\[
\alpha_{\mathrm{tf}}:\mathcal E\longrightarrow\mathcal F_{\mathrm{tf}}.
\tag{L12}
\]

**Kernel lemma.** Suppose \(S\) is singular at \(\eta_R\) and \(\alpha_{\mathrm{tf}}\) has generic rank one. Then

\[
\boxed{\ker\alpha_{\mathrm{tf}}\simeq\mathcal O_R(-S).}
\tag{L13}
\]

**Proof.** The two Cartier immersions \(A\subset S\subset Y\) give a conormal subbundle

\[
\mathcal L=\mathcal O_R(-S)\hookrightarrow\mathcal E.
\tag{L14}
\]

Locally it is the basis vector represented by \(h\) in the regular sequence \((h,k)\). Generic singularity of \(S\) says that \(h\) maps to zero in \(I_R/I_R^2\) at \(\eta_R\). Its image in the torsion-free quotient is consequently zero everywhere on \(R\).

Split the subbundle (L14) locally as \(\mathcal E=\mathcal L\oplus\mathcal O_R\). Generic rank one makes the second summand map nontrivially into \(\mathcal F_{\mathrm{tf}}\). A generically nonzero map from a line bundle into a torsion-free module over the domain \(\mathcal O_R\) is injective. Its kernel is therefore exactly the first summand, proving (L13). \(\square\)

The torsion-free quotient is necessary when \(R\) is singular. Generic vanishing of the original \(h\)-column in \(I_R/I_R^2\) can leave a zero-dimensional torsion image. It would be incorrect to identify the kernel of the unmodified map (L9) in that situation.

## The kernel line is uniformly bounded

The pairs \((Y,A)\) are bounded by the actual regular-tangent polynomial bound. Reduced integral curves \(R\subset A\) have \(HR\le K\) and arithmetic genera in a bounded range. Their flags occur in finitely many relative Hilbert schemes. The sheaves and maps \(\mathcal E\to\mathcal F\) in (L11) are consequently finite-presentation data on bounded families, after flat stratification.

Removing zero-dimensional torsion preserves boundedness here. Indeed

\[
\operatorname{length}\mathcal T_0(\mathcal F)
=h^0(\mathcal T_0(\mathcal F))\le h^0(\mathcal F),
\tag{L15}
\]

and the last dimensions are uniformly bounded in a finite-type projective family. Thus only finitely many quotient Hilbert polynomials occur; relative Quot schemes parameterize all the relevant quotients \(\mathcal F_{\mathrm{tf}}\). Compose the universal map with these universal quotients, and stratify its coherent kernel for flatness. The kernels in (L13) form a bounded family.

In particular \(SR\) ranges over a bounded set of integers. Nefness in (L1) gives

\[
AR=\lambda R-SR\ge-SR
=\deg\ker\alpha_{\mathrm{tf}}.
\tag{L16}
\]

There is therefore one uniform \(c\ge0\) such that

\[
\boxed{AR\ge-c\,HR}
\tag{L17}
\]

for every prime covered by the kernel lemma. This conclusion does not require \(R\not\subset C\): if the residual curve contains \(R\), nefness is enough. For an actual fixed \(R\not\subset C\), the node identity (L6) strengthens (L16) to \(AR=-SR\), giving a two-sided bound.

The argument controls the normal line of the unknown support using an intrinsic kernel of the bounded curve flag. It does not require the surface itself, its normalization, or its conductor to have been bounded first.

## The first nonzero symbolic order

There is a higher-order version of the same mechanism. Write \(P=I_R\), and let

\[
r=\operatorname{ord}_{\eta_R}(I_A)\ge1.
\tag{L17a}
\]

Symbolic saturation gives \(I_A\subset P^{(r)}\) globally. Moreover

\[
P I_A\subset P^{(r+1)},
\qquad I_A^2\subset P^{(2r)}\subset P^{(r+1)}.
\]

Thus inclusion induces an intrinsic \(\mathcal O_R\)-linear map

\[
\alpha_r:\mathcal E\longrightarrow
\mathcal G_r:=P^{(r)}/P^{(r+1)}.
\tag{L17b}
\]

The symbolic graded target is torsion-free on integral \(R\): multiplying by a function nonzero at \(\eta_R\) cannot make a nonzero class enter the \(P\)-primary ideal \(P^{(r+1)}\). At \(r=1\), this is the torsion-free conormal map already used.

If the actual support equation satisfies \(\operatorname{ord}_{\eta_R}(h)>r\), its subbundle \(\mathcal O_R(-S)\) maps to zero. The other generator of \(I_A\) has order \(r\), so the remaining local line maps nontrivially and injectively into \(\mathcal G_r\). Therefore

\[
\boxed{\operatorname{ord}_{\eta_R}(h)>r
\quad\Longrightarrow\quad
\ker\alpha_r\simeq\mathcal O_R(-S).}
\tag{L17c}
\]

The integer \(r\) is at most \(n_R\le K\). The [fixed-order symbolic-jet boundedness theorem](source-pencil-discriminant.md#fixed-order-symbolic-jets-of-bounded-curves-are-bounded) bounds all the finitely many targets \(\mathcal G_r\). Finite-type relative Hom families and flat stratification of their kernels therefore give the same uniform bound on \(SR\) and the same lower bound (L17). This includes unequal-order noncurvilinear transverse complete intersections.

If the actual \(h\)-line already has the minimal order \(r\), it is not killed by (L17b), even when that map has rank one. Its kernel then selects a different higher-order combination of the two incidence generators. This note does not identify that combination with the actual full support equation.

## What the transverse multiplicity detects

At \(\eta_R\), the rank of (L12) is the dimension of the linear span of the classes of \(h,k\) in the two-dimensional cotangent space of \(Y\). Under generic singularity of \(S\), the \(h\)-class is zero. Rank one means that the transverse Artin complete intersection is curvilinear. Rank zero means \(h,k\in\mathfrak m_B^2\).

In the rank-zero case, \(B/(h,k)\) has embedding dimension two. Its length is at least four: a length-three algebra with Hilbert function \((1,2)\) has a two-dimensional socle, whereas the zero-dimensional complete intersection is Gorenstein. Hence

\[
n_R\in\{2,3\},\quad S\text{ singular at }\eta_R
\quad\Longrightarrow\quad
\operatorname{rank}\alpha_{\mathrm{tf}}=1.
\tag{L18}
\]

All such multiplicity-two and multiplicity-three conductor or component-intersection primes are controlled by (L17).

There is also the elementary bound

\[
\operatorname{ord}_{I_R}(h)\le n_R\le\frac K{HR}.
\tag{L19}
\]

For the first inequality, pass to the one-dimensional local ring \(B/(k)\). If \(h\) has order at least \(m\), the length of its parameter quotient is at least \(\operatorname{length}((B/(k))/\mathfrak m^m)\), which is at least \(m\): each of its first \(m\) graded pieces is nonzero. That parameter-quotient length is \(n_R\). The second inequality follows from \(HA\le K\).

Bound (L19) concerns the first transverse multiplicity. It does not identify the conductor exponent or the full plane-curve singularity of \(S\) along \(R\). When both conormal classes vanish, the first-order map no longer selects the support line; (L17c) recovers it only under the stated strict order inequality. No general bound on the remaining marked line, no generic double-crossing assertion, and no seminormal or semi-log-canonical conclusion follow from this local calculation.

## Cartier positivity of the moving cycle

Let \(F\) be the fixed curve cycle of the regular actual tangent subsystem, with the minimal generic multiplicities of its components. For a general section write \([A_v]=F+M_v\). All degrees below mean degrees of the Cartier line \(\mathcal O_S(A)\) on curve cycles; no intersection product of arbitrary Weil divisors on \(S\) is needed.

Choose two general sections so that the moving cycle \(M_2\) shares no component with \(A_1\). This is possible because none of its components is fixed, and there are only finitely many components to avoid. The Cartier section defining \(A_1\) restricts nontrivially to every reduced component of \(M_2\). Its degree there is nonnegative. With all cycle multiplicities retained,

\[
A\cdot M\ge0.
\tag{L20}
\]

The degree of a line bundle on a pure curve is the sum of its degrees on the reduced components weighted by their generic lengths. Therefore

\[
\boxed{A^2=A\cdot M+\sum_{R\subset F}n_R\,AR
\ge\sum_{R\subset F}n_R\,AR.}
\tag{L21}
\]

This proof permits nonnormal, reducible, and nonreduced \(S\). In particular, once every fixed prime has a bound of the form (L17), it gives \(A^2\ge-cK\). The independent uniform nef shift from a bounded regular \(A\) can then be used when the residual correction is also controlled. No regular-section conclusion is asserted when the actual system vanishes on an entire divisorial component.

## The integral and reducible source-arc distinction

For a full integral multiplicity-one \(S\), the source-arc argument used in the [tail comparison](source-tail-hilbert-limit.md#a-branch-contained-in-the-nonflat-locus-is-a-constant-kernel-branch) remains valid without normality. A source branch inside \(\Sigma\) has a horizontal Cartier divisorial closure whose special divisor is nonzero and is contained in \(S\); multiplicity one forces it to be exactly \(S\). Its tangent annihilates the full actual tangent system. Thus the coefficient-one \(\Sigma\)-branch estimate \(AR\ge-2\), or \(AR\ge0\) in the isolated Cartier case, is valid for integral nonnormal support. When both original branch components are ordinary generically, the stable-map retention estimate gives the alternative lower bound for \(AR\).

For reducible full \(S\), the divisorial closure can specialize to a proper sub-divisor \(B_0<S\). A fixed parameter curve \(R\) can instead lie in the generic residual curve along that source branch. The tangent need not annihilate the system on the surface component through \(R\).

There is a precise sufficient replacement in the coefficient-one case. By (L7), there is a unique reduced component \(S_i\) of multiplicity one through \(\eta_R\). Assume that the horizontal divisorial closure of the chosen \(\Sigma\)-branch specializes with \(S_i\le B_0\). Near \(\eta_R\), its special equation is then the equation of \(S_i\), up to a unit. Dividing the two incidence equations by the relative Cartier equation and differentiating cancels their common derivative. Hence

\[
k_v|_{S_i}=0,
\tag{L22}
\]

and the divided tangent covector on \(R\) kills that branch direction generically, therefore everywhere after saturation on its normalization. The same constant-kernel conclusion follows under this component-compatible specialization hypothesis.

Without that hypothesis, this note makes no all-reducible \(\Sigma\)-branch assertion. Its unconditional reducible-support inputs are the intrinsic kernel bounds (L13) and (L17c), together with the stable-map estimate when both original branches are ordinary. Incompatible component specializations and multiple directions not selected by those intrinsic kernels remain outside these local criteria.

For the **full integral proper-residual sector**, these limitations are not a remaining conductor obstruction. The separate [source-branch transport theorem](source-noncartier-multiple-hessian.md) gives \(AR\ge0\) for a \(\Sigma\)-branch at any fixed prime outside \(C\), without a coefficient or Cartier hypothesis. Together with stable-map retention for the other branch alternative, (L21), and the [uniform tangent-curve nef shift](source-active-normalization.md), it supplies the global integral closure. The intrinsic-kernel results remain useful for reducible full supports and contained residual curves, where the component-specialization or residual hypothesis of that transport theorem is not available.
