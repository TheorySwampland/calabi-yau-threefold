# Cofactor capacity and root extension

Date: 2026-10-27. Status: a closed Dirichlet form and an exact local continuation obstruction are established below. They isolate a remaining step after the actual Ricci-flat twist-energy estimate; they do not establish weak holomorphic selection or global continuation. Independent mathematical review remains pending.

The [power-Piola estimate](general-cofactor-energy-defect.md) uses the normalized Chern-null curvature bound and a proposed cofactor \(L^r\) estimate, \(r>2\), to make an intrinsic approximate holomorphic-line energy tend to zero. The metric in that energy degenerates. This note examines what the retained root and its capacity add.

## The Dirichlet form

Assume the direct cofactor compactness hypotheses and conclusions from [the selection note](general-cofactor-holomorphic-selection.md). Thus \(\mu\) is a fixed smooth volume measure on the compact threefold,

\[
T=\frac{\beta^2}{2},\qquad \beta^3=0,
\tag{RE1}
\]

and \(\beta\) has continuous local potentials. Identify \(T\), using the fixed holomorphic volume form, with a positive semidefinite real tensor \(A\) of real rank two on its nonzero part. Write \(\rho=\operatorname{tr}_{g_0}A\). The assumed bound gives \(\rho\in L^r(\mu)\), \(r>2\), and closedness gives the distributional Piola equation \(\operatorname{div}_{\mu}A=0\). Harmless normalization constants can be absorbed into \(A\).

For real smooth functions set

\[
\mathcal E_0(f,g)=\int_X A(df,dg)\,d\mu,
\qquad
Lf=A:\nabla_0^2f.
\tag{RE2}
\]

Choose the fixed Kähler metric \(g_0\) with volume proportional to \(\mu\). Integration by parts gives

\[
\mathcal E_0(f,g)=-\int_X fLg\,d\mu.
\tag{RE3}
\]

Since \(Lg\in L^r\subset L^2\) for smooth \(g\), the form is closable on \(L^2(\mu)\). Indeed, an energy-Cauchy sequence \(f_j\to0\) in \(L^2\) has a limiting vector in the Hilbert completion of the gradients. By (RE3) it pairs to zero with every smooth gradient, which is a dense family, so its energy norm is zero.

The closure is a regular strongly local Dirichlet form: smooth functions are its form core and are uniformly dense in \(C(X)\); the Lipschitz contraction inequality and locality hold on the core and pass to the closure. Furthermore

\[
1\in\mathcal D(\mathcal E),\qquad \mathcal E(1,1)=0.
\tag{RE4}
\]

The associated symmetric semigroup is conservative, and the form is recurrent in the Dirichlet-form sense. No irreducibility assertion is needed. These conclusions use closedness, compactness, and the cofactor bound; they do not use Chern-nullity, the proportional-square condition, or the absence of fully null prime divisors.

## The capacity limitation

Put \(q=2r/(r-1)\in(2,4)\). Hölder gives

\[
\mathcal E_0(f,f)
\le \|\rho\|_{L^r}\,\|\nabla_0f\|_{L^q}^{\,2}.
\tag{RE5}
\]

Together with the \(L^2\) term, this bounds cofactor capacity from above by the \(W^{1,q}\) cutoff cost. In particular, an analytic subset of complex codimension at least two is \(\mathcal E\)-polar. A smooth stratum of real codimension \(k\ge4\) has tubular cutoffs with \(q\)-energy \(O(\varepsilon^{k-q})\to0\); compact exhaustion of the analytic strata and countable subadditivity give the statement.

The reverse geometric inference fails. On a flat complex three-torus, take \(A\) to be the constant projection onto the first complex coordinate direction. The real hypersurface

\[
H=\{\operatorname{Re}z_2=0\}
\tag{RE6}
\]

is \(\mathcal E\)-polar: cutoffs depending only on \(\operatorname{Re}z_2\) have zero energy and \(L^2\) norm tending to zero with the support width. This example has a smooth constant-rank closed root, the sum of the flat forms in the second and third complex directions. Zero cofactor capacity therefore supplies neither analyticity nor a useful ambient codimension bound for an exceptional set.

Conservativity likewise cannot replace geodesic completeness in [the smooth-root argument](general-calabi-yau-root-foliation.md). The flat surface \(\mathbf C\setminus\{0,1\}\) is stochastically complete because planar Brownian motion started off the punctures does not hit them in finite time. Its metric is geodesically incomplete and its universal cover is the disk. Recurrence on the base does not imply that the universal cover of every leaf is \(\mathbf C\) or \(\mathbf P^1\).

The earlier smooth proof additionally uses a pointwise canonical metric and its quantitative growth near the rank-drop set, obtained from quadratic vanishing of a smooth nonnegative cofactor density. Continuous root potentials and \(L^r\) cofactor control do not supply those facts.

## A local essential singularity

Work on a bounded polydisk with holomorphic coordinates \((z,w,u)\), put \(D=\{z=0\}\), and, for \(z\ne0\), set

\[
a(z)=e^{1/z},\qquad v=u-a(z)w,\qquad
\chi(z)=e^{-|z|^{-4}}.
\tag{RE7}
\]

Extend \(\chi|v|^2\) by zero across \(D\). This is \(C^\infty\): each derivative is bounded by a polynomial in \(|z|^{-1}\), times \(e^{-|z|^{-4}+C/|z|}\), on a bounded \((w,u)\)-polydisk. Define

\[
\Psi=C_0|z|^2+\chi|v|^2,\qquad
\beta=i\partial\overline\partial\Psi.
\tag{RE8}
\]

On the punctured polydisk, \((z,v,w)\) are holomorphic coordinates and \(\Psi\) is independent of \(w\). Its transverse Hermitian matrix is

\[
G=
\begin{pmatrix}
C_0+\chi_{z\overline z}|v|^2&\chi_zv\\
\chi_{\overline z}\overline v&\chi
\end{pmatrix}.
\tag{RE9}
\]

Since \((\log\chi)_{z\overline z}=-4|z|^{-6}\),

\[
\det G=\chi\bigl(C_0-4\chi|z|^{-6}|v|^2\bigr).
\tag{RE10}
\]

The function \(4\chi|z|^{-6}|v|^2\) is bounded on the bounded polydisk and tends uniformly to zero as \(z\to0\). Choose \(C_0\) larger than its supremum. Then \(G\) is positive definite. Thus \(\beta\) is smooth, closed, and semipositive, of rank two off \(D\); on \(D\), its ambient tensor is \(C_0i\,dz\wedge d\overline z\), of rank one. In particular,

\[
\beta^3=0,\qquad \iota_D^*\beta=0.
\tag{RE11}
\]

The cofactor \(T=\beta^2/2\) is smooth, has rank one off \(D\), and vanishes to infinite order on \(D\). Its direction off \(D\) is the holomorphic line

\[
\mathcal F=\mathbf C\bigl(\partial_w+e^{1/z}\partial_u\bigr).
\tag{RE12}
\]

This line has no meromorphic continuation across any open piece of \(D\). A continuation as a saturated rank-one coherent tangent subsheaf would make its projective coordinate ratio \(e^{1/z}\) meromorphic at zero, contradicting its essential singularity.

The antiholomorphic direction defect is identically zero. The canonical metric along each line is flat as well: the transverse determinant (RE10) and the holomorphic volume form \(dz\wedge dv\wedge dw\) are independent of the leaf coordinate \(w\). Local holomorphicity and leafwise flatness therefore do not remove this singularity.

The ordinary projective energy detects different information. The Fubini–Study area density of the Gauss map \([1:e^{1/z}]\) on a transverse disk is, up to normalization,

\[
\frac{|z|^{-4}e^{2\operatorname{Re}(1/z)}}
{(1+e^{2\operatorname{Re}(1/z)})^2}\,dA(z).
\tag{RE13}
\]

Under \(\zeta=1/z\), the integral becomes the integral of \(e^{2\operatorname{Re}\zeta}/(1+e^{2\operatorname{Re}\zeta})^2\) outside a disk. Its integral on the infinite strip \(|\operatorname{Re}\zeta|<1\) is infinite. Flat vanishing of the cofactor masks this transverse holomorphic variation; an estimate for the antiholomorphic defect alone does not control it.

This is a local model, not a compact Calabi–Yau counterexample. No normalized Ricci-flat curvature bound is asserted for an approximation to it, so it does not refute the desired conclusion under the full hypotheses of the actual path.

## The null-divisor target

The model identifies a possible missing implication: essential failure of meromorphic continuation along an analytic divisor might force the retained root to restrict to zero on that divisor. This is a proposed implication, not a proved lemma. If it held for a compact prime divisor and the continuous-potential root, restriction to zero would give \(\alpha|_D=0\), contrary to the no-fully-\(\alpha\)-null-prime assumption.

An analytic description of the exceptional set would still be required. The [compact K3-product example](general-calabi-yau-root-foliation.md) illustrates this separate issue. There \(S\) has \(\operatorname{Pic}(S)=0\), \(\gamma\) is a nonzero localized closed rank-one form on \(S\), and

\[
X=S\times E,\qquad
\beta=p_S^*\gamma+p_E^*\omega_E.
\tag{RE14}
\]

Every prime divisor is \(S\times\{e\}\): the Picard group has no K3 or mixed contribution. The root restricts to the nonzero class \([\gamma]\) on every such divisor, so there is no fully \([\beta]\)-null prime divisor. Nevertheless the kernel on the positive-cofactor set does not extend to a global coherent tangent line. This example is nonprojective and fails both the Chern-null and proportional-square hypotheses. It shows only that the root and no-null-prime conditions do not independently settle continuation across a nonanalytic rank-drop set.

## The remaining passage

The intrinsic estimate (ED21)–(ED23) in [the energy note](general-cofactor-energy-defect.md) still has to pass through the set of large transverse condition number. Its elementary conversion satisfies

\[
|B_t|_{G_t}^2\ge
\frac{\sigma_t}{(\operatorname{tr}G_t)^2}|B_t|_0^2.
\tag{RE15}
\]

On \(\{\sigma_t\ge\delta\}\), a trace \(L^p\) bound would yield the derivative exponent \(2p/(p+2)\). The available trace \(L^1\) bound reaches only \(L^{2/3}\); \(p=2\) is the first exponent reaching \(L^1\). Moving cutoff sets would still require justified treatment.

Two steps remain:

* Obtain a fixed-background weak holomorphic-line equation from the intrinsic estimate, using the retained root, Piola equation, or a new estimate.
* Control continuation across the zero-density set once local holomorphicity is established. Cofactor capacity alone is too degenerate. A divisorial nullity theorem, an analytic exceptional-set theorem, or an additional bound on transverse holomorphic variation would supply information missing from twist-energy vanishing.

No argument here derives either step from the full Chern-null and proportional-square hypotheses, and no compact projective counterexample satisfying those hypotheses has been obtained.
