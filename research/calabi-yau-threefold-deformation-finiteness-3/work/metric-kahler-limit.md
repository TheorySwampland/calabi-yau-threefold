# Kähler analytic metric limit and an integral period

Date: 2026-11-01. Status: conditional theorem with an explicit Čech and connection construction; independent review remains pending. Actual analytic realization and uniform diameter selection are not established.

## Result

The projectivity hypothesis in the [preceding metric-limit theorem](metric-projective-limit.md) can be weakened to a compact Kähler analytic realization. A Kähler class on the singular limit need not be rational, and the line bundle constructed below need not be holomorphic there. A finite Čech construction nevertheless gives a topological integral two-class with positive mixed period. Its smooth projective-valued classifying map is Lipschitz, which is enough for transfer to the approximating threefolds.

**Theorem 1.** Let \(X_i\) be smooth projective members of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md) with Picard number one. Let \(H_i\) be the primitive positive numerical divisor class, put \(d_i=H_i^3\), and take the Ricci-flat Kähler metrics normalized by

\[
[\omega_i]=d_i^{-1/3}c_1(H_i),
\qquad \int_{X_i}\omega_i^3=1,
\qquad \operatorname{diam}(X_i,g_i)\le D.
\tag{1}
\]

Suppose one compact GH limit \(Z\) is homeomorphic to a compact normal Kähler complex space \(Y\), and the homeomorphism identifies the smooth Kähler convergence region \(U=Z\setminus S\) with an open subset of \(Y^{\mathrm{reg}}\), respecting its complex structure. Then the degrees \(d_i\) along that converging subsequence are bounded.

The metric singular set \(S\) need not be finite. No polarization, integral limiting metric class, algebraic smoothing family, or vanishing of \(H^2(Y,\mathcal O_Y)\) is assumed. The Kähler metric on \(Y\) used in the proof is an auxiliary metric in the usual local-potential sense; it is not assumed equal to the limiting Ricci-flat metric on \(U\).

## Retained metric input

Use the setting and analytic input of [metric-projective-limit.md](metric-projective-limit.md#setting). The normalization and diameter bound give a compact noncollapsed measured GH limit, smooth Kähler convergence on compact subsets of \(U\), \(\mu(Z)=1/6\), and a metric singular set of Hausdorff dimension at most two. In particular \(S\) has zero volume and zero \(2\)-capacity. There are Lipschitz cutoffs \(0\le\chi_j\le1\), vanishing near \(S\), tending to one on \(U\), for which

\[
\int_Z |d\chi_j|^2\,d\mu\longrightarrow0.
\tag{2}
\]

The capacity-removability and harmonic-gradient argument already proved there shows that bounded holomorphic functions on actual analytic neighborhoods of \(Y\), restricted to \(U\), are locally Lipschitz for the limiting metric. Thus every holomorphic coordinate of an actual local embedding of \(Y\) is locally Lipschitz. After taking finitely many relatively compact coordinate neighborhoods, all relevant coordinate derivatives on \(U\) have fixed finite bounds.

Consequently, a function smooth in the sense of complex spaces has bounded differential on a compact subset of a chart: it is locally the restriction of a smooth function in the ambient coordinates. If \(\varphi\) is such a local Kähler potential, then \(d^c\varphi\) and \(dd^c\varphi\) have bounded norm on that subset. For the latter assertion only first derivatives of the holomorphic coordinate map occur in the pullback of the ambient \((1,1)\)-form. No bound for second derivatives of that coordinate map is needed.

We shall also use the following consequence of (2).

**Lemma 2 (bounded transgression).** If \(\lambda\) is a smooth real one-form on \(U\), and both \(\lambda\) and \(d\lambda\) have bounded norm in the limiting metric, then

\[
\int_U d\lambda\wedge\omega_\infty^2=0.
\tag{3}
\]

**Proof.** Integration by parts on the regular locus gives

\[
\int_U\chi_j d\lambda\wedge\omega_\infty^2
=-\int_Ud\chi_j\wedge\lambda\wedge\omega_\infty^2.
\]

The right side has absolute value at most a fixed constant times \(\|d\chi_j\|_{L^1}\), which tends to zero by (2) and finite total volume. Lipschitz cutoffs may be approximated on their compact regular supports for this integration by parts. Dominated convergence applies to the left side because \(d\lambda\) is bounded. ∎

## A transfer criterion with a positive total period

The holomorphicity assumption in the earlier map theorem was a way to produce a positive mixed period. Once that period is supplied, it is unnecessary.

**Lemma 3.** In the setting (1), suppose \(F:Z\to\mathbf P^N\) is Lipschitz, is smooth on \(U\), and, for the Fubini–Study form normalized by \([\Omega]=c_1(\mathcal O(1))\), satisfies

\[
I=\int_UF^*\Omega\wedge\omega_\infty^2>0.
\tag{4}
\]

Then the degrees \(d_i\) are bounded.

**Proof.** Apply [the established map-transfer lemma](metric-projective-limit.md#transfer-to-a-smooth-approximant). For any fixed compact regular core \(K\), it supplies smooth maps \(F_i:X_i\to\mathbf P^N\) agreeing with the transported \(F\) on \(K_i\), with a derivative bound independent of the chosen core. The index beyond which this holds may depend on the core. Hence

\[
|F_i^*\Omega\wedge\omega_i^2|\le C_0\,dV_{g_i}
\tag{5}
\]

with one fixed \(C_0\). Since \(F\) is Lipschitz, its limiting integrand is also bounded. Choose \(K\Subset U\) with complement of sufficiently small volume that \(\int_KF^*\Omega\wedge\omega_\infty^2>I/2\), and that the error estimated by (5) on \(X_i\setminus K_i\) is less than \(I/4\) for large \(i\). Smooth convergence on \(K\) and total-volume convergence give

\[
0<I/8\le\int_{X_i}F_i^*\Omega\wedge\omega_i^2\le C_0/6
\tag{6}
\]

after increasing the starting index. The integral class \([F_i^*\Omega]\) equals \(m_i c_1(H_i)\) modulo torsion, because the strict cohomology vanishings identify \(\operatorname{Pic}(X_i)\) with \(H^2(X_i,\mathbf Z)\), whose free part has rank one. Thus the middle term in (6) equals \(m_i d_i^{1/3}\), with \(m_i\in\mathbf Z_{>0}\). It follows that \(d_i\le(C_0/6)^3\) for large \(i\). ∎

In this lemma the limiting mixed density may have either sign. Only its total integral must be positive.

## Finite local data on the Kähler space

We use the usual definition of a Kähler complex space: there are smooth strictly plurisubharmonic local potentials whose differences are pluriharmonic. The required sheaf sequence and smooth partitions of unity are recorded in [Graf–Kirschner, *Finite quotients of three-dimensional complex tori*, §3.1, Notation 3.1, Remark 3.2(1), and Definition 3.4](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=7):

\[
0\longrightarrow i\mathbf R_Y\longrightarrow\mathcal O_Y
\xrightarrow{\operatorname{Re}}\mathcal{PH}_{Y,\mathbf R}
\longrightarrow0.
\tag{7}
\]

The topological input is triangulability of complex analytic spaces, due to [Giesecke, *Simpliziale Zerlegung abzählbarer analytischer Räume*, Math. Z. 83 (1964), 177–213](https://link.springer.com/article/10.1007/BF01111199). Compactness gives a finite triangulation. Open vertex stars after sufficiently many subdivisions give a finite good cover \((V_a)\), subordinate to the potential charts, with each star closure contained in one of the original charts. Every nonempty finite intersection is contractible. The triangulation is used only to choose this cover; no metric Lipschitz property of the triangulation is required.

Choose the cover and the original charts with enough room that the local potentials \(\varphi_a\) and their ambient smooth representatives are defined on neighborhoods of \(\overline{V_a}\). On the regular locus put

\[
\eta=dd^c\varphi_a,
\qquad \beta_a=d^c\varphi_a.
\tag{8}
\]

The forms \(\eta\) agree on overlaps. They are positive definite on \(U\) and uniformly bounded, and the finitely many local one-forms \(\beta_a\) are bounded on their respective domains. Therefore

\[
A=\int_U\eta\wedge\omega_\infty^2>0.
\tag{9}
\]

The integral is finite by boundedness and finite volume, and positive because both forms are Kähler on a nonempty regular open set.

On a nonempty double intersection, \(\varphi_a-\varphi_b\) is pluriharmonic. Contractibility makes \(H^1(V_a\cap V_b,\mathbf R)=0\), so (7) supplies a holomorphic lift on the whole intersection. A suitably normalized imaginary part gives a real smooth function \(\theta_{ab}\), with \(\theta_{ba}=-\theta_{ab}\), such that

\[
\beta_a-\beta_b=d\theta_{ab}.
\tag{10}
\]

On every nonempty triple intersection,

\[
c_{abc}=\theta_{ab}+\theta_{bc}+\theta_{ca}
\tag{11}
\]

is a real constant. This follows equivalently from (7): the sum of the corresponding holomorphic lifts has zero real part on the connected intersection. These constants form an alternating Čech two-cocycle on the finite nerve, \(\delta c=0\).

Take a partition of unity \(\rho_a\), smooth in the sense of complex spaces, subordinate to \((V_a)\), with \(\operatorname{supp}\rho_a\Subset V_a\). Such a finite partition exists by the smooth-partition property above and compactness. Its differentials are bounded in the limiting metric. Products occurring below are extended by zero outside the overlaps where they are written; compact support makes these extensions smooth on the regular locus and continuous on \(Y\).

## Rational correction of the curvature

The space of constant real Čech two-cocycles on the finite nerve is the kernel of a finite integer matrix. Consequently its rational cocycles are dense. Choose a rational cocycle \(q\) sufficiently close to \(c\), and write

\[
e=c-q.
\]

On double intersections define

\[
s_{ab}=\sum_k\rho_k e_{kab},
\qquad
t_a=\sum_b\rho_b\,ds_{ab}.
\tag{12}
\]

Only terms whose corresponding intersections are nonempty contribute. The cocycle identity gives

\[
s_{ab}+s_{bc}+s_{ca}=e_{abc},
\qquad t_a-t_b=ds_{ab}.
\tag{13}
\]

For the second identity, differentiate the first and use \(\sum_k\rho_k=1\). Hence

\[
\beta'_a=\beta_a-t_a,
\qquad \theta'_{ab}=\theta_{ab}-s_{ab}
\tag{14}
\]

satisfy

\[
\beta'_a-\beta'_b=d\theta'_{ab},
\qquad
\theta'_{ab}+\theta'_{bc}+\theta'_{ca}=q_{abc}.
\tag{15}
\]

The two-forms

\[
\eta_q=d\beta'_a=\eta-dt_a
\tag{16}
\]

therefore agree on overlaps. More explicitly,

\[
dt_a=\sum_{b,k}e_{kab}\,d\rho_b\wedge d\rho_k.
\tag{17}
\]

All coefficients involve only finitely many fixed partition functions. It follows that

\[
\|\eta_q-\eta\|_{L^\infty(U,g_\infty)}
\le C\max_{a,b,c}|q_{abc}-c_{abc}|.
\tag{18}
\]

In particular \(q\) may be chosen rational with

\[
\int_U\eta_q\wedge\omega_\infty^2>A/2>0.
\tag{19}
\]

This approximation takes place in the finite space of real constant cocycles. It does not claim that rational \((1,1)\)-classes are dense in the Kähler cone. The corrected form \(\eta_q\) need not have type \((1,1)\) or remain pointwise positive.

## A line bundle and its classifying map

Choose an integer \(m>0\) for which all \(m q_{abc}\) are integral. Then

\[
g_{ab}=\exp(-2\pi i m\theta'_{ab})
\tag{20}
\]

is a unitary transition cocycle, by (15). It defines a complex line bundle \(L\) on \(Y\), smooth in the sense of complex spaces. With local frames related by \(e_a=g_{ab}e_b\), the connection forms

\[
\nabla e_a=-2\pi i m\beta'_a\otimes e_a
\tag{21}
\]

agree on overlaps and give normalized real curvature \(m\eta_q\). This is a topological unitary line bundle with connection on \(U\); holomorphicity of \(L\) on \(Y\) is not asserted.

Choose smooth nonnegative functions \(\psi_a\), supported compactly in \(V_a\), such that \(\sum_a\psi_a^2=1\). For example, normalize the squares of an ordinary finite smooth partition. Embed the dual bundle \(L^*\) isometrically into a finite trivial bundle by taking its local unitary coordinates multiplied by the functions \(\psi_a\). The image line defines a continuous map

\[
F:Y\longrightarrow\mathbf P^N,
\qquad F^*\mathcal O(1)\simeq L.
\tag{22}
\]

Using the dual is essential for this sign: embedding \(L\) itself would identify it with \(F^*\mathcal O(-1)\).

The map is smooth on \(U\) and Lipschitz in the limiting metric. To see the uniform derivative bound explicitly, at each point one of the finitely many \(\psi_a\) is at least \(1/\sqrt{N+1}\). In a slightly smaller chart where it is bounded below, the affine coordinates of \(F\) are products of ratios of \(\psi\)'s and the phases (20). Their derivatives are bounded: \(d\psi\) is bounded, and

\[
d\theta'_{ab}=\beta'_a-\beta'_b
\]

is bounded. Each expression is also smooth in local analytic embedding coordinates: the functions \(\theta_{ab}\) are normalized imaginary parts of actual holomorphic functions, and \(s_{ab}\) is a finite smooth combination of partition functions. The retained coordinate regularity therefore gives Lipschitz control across \(S\), not just a derivative estimate on \(U\). Supports compactly contained in overlaps control every coordinate expression near its extension by zero. These give finitely many local Lipschitz bounds. Compactness and continuity then give a global Lipschitz bound, as in the preceding projective-limit note.

Pull back the Fubini–Study connection on \(\mathcal O(1)\) and compare it with (21). Their difference is a global real one-form \(\lambda\) on \(U\), with

\[
F^*\Omega-m\eta_q=d\lambda.
\tag{23}
\]

This difference is bounded: the finitely many projective charts just used have a uniform lower bound for the chosen coordinate, the pulled-back connection coefficients are controlled by \(dF\), and the local forms \(m\beta'_a\) are bounded. Its derivative is also bounded by (18) and boundedness of \(dF\). Lemma 2 applies to (23), and (19) yields

\[
\int_UF^*\Omega\wedge\omega_\infty^2
=m\int_U\eta_q\wedge\omega_\infty^2>0.
\tag{24}
\]

Lemma 3 now proves Theorem 1. ∎

## Scope and continuation

The construction closes the global period step proposed after the first batch. It uses finite Čech data and bounded connection transgression rather than a Poincaré lemma for arbitrary smooth forms on a singular space. No global singular de Rham theorem, Lipschitz triangulation, algebraic line bundle on the limit, or transfer of holomorphic sections is required.

For a collection of rank-one deformation classes, it is now sufficient to choose representatives with uniformly bounded normalized diameter such that every sequence has a subsequence with an actual compact normal Kähler analytic realization of its limit. The primitive degrees are then uniformly bounded, by applying Theorem 1 to a hypothetical sequence whose degrees tend to infinity. Constants in the Čech construction, the denominator \(m\), and the Lipschitz bound may depend on the single limit; no uniform bound for them over all limits is needed for this contradiction.

The outstanding geometric input is actual global Kähler analytic realization, not merely an affine algebraic description of tangent cones or local complex charts without global Kähler potentials. Uniform diameter selection remains independent. The use of the rank-one integral lattice also remains essential: this note does not prove nefness or bigness of the transferred class in arbitrary Picard rank and does not establish unrestricted deformation finiteness.

The sources used for the new finite-cover step are the triangulation theorem and the exact local-potential conventions cited above. The analytic gradient, capacity, and map-transfer inputs are retained from [metric-projective-limit.md](metric-projective-limit.md), with their original primary references and scope. The rational curvature correction and the resulting positive integral-period selection are the new arguments recorded here.
