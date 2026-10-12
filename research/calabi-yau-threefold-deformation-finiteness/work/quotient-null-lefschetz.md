# Vanishing Lelong number on the null face

Date: 2026-10-12. Status: new derived theorem and cone equality, using published analytic inputs; independent review remains pending. The residual nonvanishing problem remains open.

Every positive closed real \((1,1)\)-current whose class lies on the residual \(c_2\)-null face has zero Lelong numbers everywhere. Consequently the pseudoeffective and nef cones have the same intersection with \(\ker c_2\). The argument uses the bounded metric constructed from actual automorphisms together with positive Euler characteristic for every scheme supported on a finite null-curve configuration. It does not construct a smooth foliation.

## Input

Let \(X\) be the smooth projective strict Calabi–Yau threefold with finite fundamental group in the non-elementary rank-four Lorentz residual. Set
\[
W=\ker\bigl(c_2(X)\cdot -\bigr),\qquad K=\operatorname{Nef}(X)\cap W.
\]
The following previously established properties are used:

*    \(K\) spans \(W\), and there is no effective \(c_2\)-null prime divisor. For every integral \(D\in\operatorname{relint}K\),
    \[
    D^3=0,\quad D^2\ne0,\quad D^2=\frac{q(D)}3c_2(X),\quad
    H^0(X,mD)=0\quad(m>0).
    \]
    See [quotient-null-nonvanishing.md](quotient-null-nonvanishing.md).
*    Every finite connected reduced union of \(D\)-null curves has arithmetic genus zero. More strongly, every nonempty closed subscheme \(Z\) supported on a finite such union, together with finitely many isolated points, satisfies
    \[
    H^1(Z,\mathcal O_Z)=0,\qquad \chi(Z,\mathcal O_Z)>0.
    \]
    The null curves are common to all relative-interior classes. See [quotient-null-curve.md](quotient-null-curve.md) and [quotient-null-thickening.md](quotient-null-thickening.md). The latter proves the assertion for any supported nonreduced structure; isolated points contribute positive lengths.
*    There are three linearly independent integral classes \(D_1,D_2,D_3\in K\), each with a positive closed current having Hölder potentials. Their sum \(D_0=D_1+D_2+D_3\) lies in \(\operatorname{relint}K\). See [quotient-null-foliation.md](quotient-null-foliation.md).

Here and below pseudoeffectivity concerns real divisor classes and the closed pseudoeffective cone. Write \(\mathcal I(\varphi)\) for the multiplier ideal defined by local integrability of \(|f|^2e^{-2\varphi}\).

## Analytic input

We use two established results, together with Skoda's local integrability criterion.

1. [Demailly, *L² vanishing theorems for positive line bundles and adjunction theory*, Theorem 9.5, p.65](https://www-fourier.univ-grenoble-alpes.fr/~demailly/source_files/pdf/cime1994.pdf#page=65), implies the following special case. If a positive closed \((1,1)\)-current \(T\) has no divisorial Lelong component, there is a positive closed \((2,2)\)-current \(\Theta_2\) representing \([T]^2\) such that
    \[
    \Theta_2\ge\sum_C\nu(T,C)^2[C],
    \tag{1}
    \]
    where the sum ranges over positive-Lelong curve components. In the theorem's notation \(b_1=b_2=0\). Its auxiliary tangent-bundle curvature condition is met by choosing a sufficiently positive ample form \(u\); the factors involving \(u\) disappear when these two jumping values vanish.
2. [Demailly–Peternell–Schneider, *Pseudo-effective line bundles on compact Kähler manifolds*, Theorem 0.1](https://arxiv.org/pdf/math/0006205), gives, for a line bundle \(L\) with a semipositive singular metric \(h\), the surjection
    \[
    H^0\bigl(X,\Omega_X^{3-q}\otimes L\otimes\mathcal I(h)\bigr)
    \twoheadrightarrow
    H^q\bigl(X,K_X\otimes L\otimes\mathcal I(h)\bigr).
    \tag{2}
    \]
    Finally [Lazić–Oguiso–Peternell, *Nef line bundles on Calabi–Yau threefolds, I*, Proposition 3.4](https://arxiv.org/pdf/1601.01273#page=12), gives
    \[
    H^0(X,\Omega_X^p\otimes\mathcal O_X(mD))=0
    \quad\text{for every }p\text{ and }|m|\gg0
    \tag{3}
    \]
    when \(D\) is nef and \(\kappa(D)=-\infty\). Its statement is unrestricted in Picard number; the paper cites Lazić–Peternell's Theorem 8.1 for that generality. For finite fundamental group, apply the simply connected statement on the finite universal cover: a section of a positive multiple upstairs would give one downstairs by taking its norm.

## Location of a Lelong curve

Fix \(D=D_0\), and let \(T\) be any positive closed current representing \(D\). It is not required to have bounded or analytic singularities.

**Lemma.** The current \(T\) has no divisorial Lelong component, and every curve with \(\nu(T,C)>0\) satisfies \(D\cdot C=0\).

**Proof.** The functional \(c=c_2(X)\cdot-\) is nonnegative on pseudoeffective divisor classes. Indeed \(c\) is a positive multiple of intersection with the nef class \(D^2\). If the Siu decomposition of \(T\) contained \(a[E]\), with \(a>0\) and \(E\) prime, then \(D-aE\) would be pseudoeffective. Since \(c(D)=0\), nonnegativity would force \(c(E)=0\), contrary to the absence of an effective null prime.

Apply (1). Pairing its positive residual current with the nef class \(D\) gives
\[
0=D^3=D\cdot[\Theta_2]\ge\nu(T,C)^2(D\cdot C)\ge0.
\]
This pairing is nonnegative for a positive current and a nef class by smooth approximation of the latter. Thus \(D\cdot C=0\). \(\square\)

## Keep a multiplier ideal while increasing the power

Assume \(T\) has a positive Lelong number at \(x\). Choose a smooth reference metric on \(\mathcal O_X(D)\), and write a metric with curvature \(T\) as \(h=h_{\mathrm{ref}}e^{-2\varphi}\). Local weights differ from the global quasi-psh function \(\varphi\) by smooth functions. Choose a positive integer \(k\) such that \(k\nu(T,x)>3\). The Lelong-number bound for local integrability then makes
\[
\mathcal I=\mathcal I(k\varphi)\ne\mathcal O_X.
\tag{4}
\]
Let \(Z\) be its nonempty multiplier-ideal subscheme. It need not be reduced; it is algebraic because \(X\) is projective. Skoda's criterion gives
\[
\operatorname{Supp}Z\subseteq\{x:\nu(T,x)\ge1/k\}.
\tag{5}
\]
The preceding location lemma therefore shows that \(Z\) has dimension at most one and is supported on finitely many \(D\)-null curves and isolated points. This is exactly the hypothesis of the supported-scheme theorem quoted above.

Let \(h_b=h_{\mathrm{ref}}e^{-2\psi}\) be the positive metric on \(D\) with bounded potentials supplied by the Green construction. For every integer \(m\ge k\), define the metric
\[
h_m=h_{\mathrm{ref}}^m
 \exp\bigl(-2[k\varphi+(m-k)\psi]\bigr)
\quad\text{on }\mathcal O_X(mD).
\tag{6}
\]
Equivalently, \(h_m=h^k h_b^{m-k}\). Its curvature is
\[
kT+(m-k)T_b\ge0,
\]
and boundedness of \(\psi\) gives the fixed multiplier ideal
\[
\mathcal I(h_m)=\mathcal I(k\varphi)=\mathcal I_Z
\quad\text{for every }m\ge k.
\tag{7}
\]
This fixed-ideal construction is the substantive use of the bounded metric. Merely knowing that some positive metric exists does not supply (7).

For sufficiently large integers \(m\), use (2) with \(q=1\), (3), and \(K_X\simeq\mathcal O_X\). They imply
\[
H^1\bigl(X,\mathcal O_X(mD)\otimes\mathcal I_Z\bigr)=0.
\tag{8}
\]
The exact sequence
\[
0\longrightarrow\mathcal O_X(mD)\otimes\mathcal I_Z
\longrightarrow\mathcal O_X(mD)
\longrightarrow\mathcal O_Z(mD)\longrightarrow0
\]
and \(H^0(X,mD)=0\) therefore yield
\[
H^0(Z,\mathcal O_Z(mD))=0.
\tag{9}
\]

Riemann–Roch for a scheme of dimension at most one gives
\[
\chi(Z,\mathcal O_Z(mD))
=\chi(Z,\mathcal O_Z)+mD\cdot[Z]_1
=\chi(Z,\mathcal O_Z)>0.
\tag{10}
\]
Here \([Z]_1\) is the fundamental one-cycle with its generic multiplicities; each of its curve components is \(D\)-null. The strict inequality is the supported-scheme theorem, with positive lengths from any isolated points. Since \(\dim Z\le1\), (10) forces a nonzero section, contradicting (9). No reduction of the multiplier ideal or log-canonical-threshold argument is needed.

**Theorem.** Every positive closed \((1,1)\)-current in the class \(D_0\) has zero Lelong number at every point of \(X\).

This conclusion concerns all positive representatives, not only the Hölder representative used to prove it. In particular all multiplier ideals of all positive real powers of every semipositive metric on \(D_0\) are trivial.

## Extension to the entire pseudoeffective null face

**Corollary.** Every positive closed real \((1,1)\)-current whose cohomology class lies in \(W\) has zero Lelong numbers everywhere. Moreover
\[
\overline{\operatorname{Eff}}(X)\cap W
=\operatorname{Nef}(X)\cap W=K.
\tag{11}
\]

**Proof.** Let \(\alpha\in\overline{\operatorname{Eff}}(X)\cap W\), and let \(T_\alpha\) be any positive representative. Write \(\alpha=\sum_i a_iD_i\). For sufficiently small \(\delta>0\), each \(1-\delta a_i\) is positive. The class
\[
D_0-\delta\alpha=\sum_i(1-\delta a_i)D_i
\]
therefore has a positive representative \(S\) with Hölder potentials. The current
\[
\delta T_\alpha+S
\]
represents \(D_0\), so the theorem forces \(\nu(T_\alpha,x)=0\) for every \(x\).

Demailly's regularization theorem then makes \(\alpha\) nef: when the original positive current has zero Lelong numbers everywhere, its regularizations with analytic singularities are smooth and have negativity tending to zero. This proves the nontrivial inclusion in (11); the reverse inclusion is automatic. \(\square\)

If a semipositive metric in one of these classes has analytic singularities, its logarithmic singular part must vanish. Under the convention that analytic singularities have a smooth remainder, the metric is smooth; under the convention allowing a bounded remainder, it is locally bounded. The theorem does not assert that a positive metric with analytic singularities exists in every class.

## No positive pointwise pseudoeffective threshold

Let \(\pi:\widetilde X=\operatorname{Bl}_xX\to X\) be the blowup of any point, with exceptional divisor \(E\). For every \(\alpha\in\overline{\operatorname{Eff}}(X)\cap W\) and every \(\epsilon>0\),
\[
\pi^*\alpha-\epsilon[E]
\quad\text{is not pseudoeffective}.
\tag{12}
\]
Indeed, a positive representative \(U\) of this class would push forward to a positive current \(T\) in \(\alpha\). Off \(E\), the currents \(\pi^*T\) and \(U\) agree. The support theorem and their cohomology classes then give
\[
\pi^*T=U+\epsilon[E].
\]
The generic Lelong number of \(\pi^*T\) along \(E\) equals \(\nu(T,x)\), so this identity would force \(\nu(T,x)\ge\epsilon\), contradicting the preceding corollary. Thus all pointwise Nakayama constants of a null-face class vanish.

## What this changes

Cao-type scalar vanishing alone does not provide this conclusion. In the present projective setting, \(H^q(X,mD)=0\) for \(q\ge2\), \(m>0\), already follows by taking a smooth ample surface \(A\), applying Kawamata–Viehweg vanishing to \(mD+A\) on \(X\) and to \(K_A+mD|_A\) on \(A\), and using the restriction sequence. Together with \(\chi(X,mD)=H^0(X,mD)=0\), it gives scalar acyclicity. The new step is to preserve one nontrivial multiplier ideal while increasing \(m\), then use hard Lefschetz against the vanishing of twisted two-forms and the positive Euler characteristic of its supported scheme.

The remaining nonvanishing problem is now restricted to a rational nef face for which **every** positive current has zero Lelong numbers, the entire pseudoeffective null face is nef, and no effective null divisor exists. Zero Lelong numbers do not imply bounded potentials for an arbitrary representative, smooth semipositivity, or the existence of a section. None of those conclusions is used here.
