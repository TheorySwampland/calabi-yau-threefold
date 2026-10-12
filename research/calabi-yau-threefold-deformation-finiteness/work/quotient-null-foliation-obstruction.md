# A residue obstruction to the numerical foliation

Date: 2026-10-12. Status: new derived consequence. The elementary obstruction uses Brunella's published index formula. The stronger conclusion for arbitrary singularities additionally uses the stated main lemma of McQuillan's 2012 preprint; that dependence is explicit below. Independent review remains pending.

The residual curve current cannot be directed by an invariant rank-one foliation that is regular or has only isolated nondegenerate zeros. A stronger residue theorem, together with the bounded-potential product structure of the current, gives the same obstruction for arbitrary singularities. With that preprint theorem as an input, the canonical numerical foliation of the null face has rank zero.

## Setting

Let \(X\) be the residual smooth projective Calabi–Yau threefold with finite fundamental group, and write
\[
V=N^1(X)_{\mathbb R},\qquad
W=\ker\bigl(c_2(X)\cdot-\bigr),\qquad
K=\operatorname{Nef}(X)\cap W.
\]
The actual automorphism group contains a non-elementary subgroup \(\Gamma\) acting on the Lorentz space \(W\) of signature \((1,2)\). In particular,
\[
W^\Gamma=0.
\tag{1}
\]
Indeed, the stabilizer of a nonzero timelike or null vector is elementary, while the stabilizer of a nonzero spacelike vector preserves a geodesic in the hyperbolic plane and is again elementary. Thus a non-elementary Lorentz subgroup cannot fix such a vector.

The Green construction in [quotient-null-lamination.md](quotient-null-lamination.md) supplies positive closed currents with Hölder potentials,
\[
T_+,T_-,\qquad R=T_+\wedge T_-,\qquad
[R]=\kappa c_2(X),\quad\kappa>0.
\tag{2}
\]
Let \(\mathcal F\subset T_X\) be a saturated rank-one coherent foliation, preserved by \(\Gamma\), and suppose that \(R\) is directed by \(\mathcal F\) on its regular locus. The tangent sheaf of such a foliation is a line bundle: saturation in the locally free tangent sheaf makes it reflexive, and a rank-one reflexive sheaf on a smooth space is invertible. Set
\[
K_{\mathcal F}=(T_{\mathcal F})^*,\qquad
L=\det N_{\mathcal F}^*.
\]
Adjunction gives \(K_X=K_{\mathcal F}\otimes L\), hence
\[
c_1(L)=-c_1(K_{\mathcal F}).
\tag{3}
\]

The candidate constructed in [quotient-null-numerical-foliation.md](quotient-null-numerical-foliation.md) satisfies these conditions whenever it has rank one. Its invariance follows from cone monotonicity. The same monotonicity makes both Green currents basic on its regular flowboxes, so their product is a directed curve current there.

## Local mass estimate

**Lemma.** If local potentials of \(T_+\) and \(T_-\) have Hölder exponents \(a,b>0\), then, for a fixed smooth Hermitian form \(\omega\),
\[
\int_{B(x,r)}R\wedge\omega=O(r^{2+a+b}).
\tag{4}
\]
Consequently \(R\) has zero Lelong number at every point.

**Proof.** Work in a coordinate ball with psh potentials \(u,v\), and let \(s_r(z)=x+rz\). The normalized functions
\[
u_r(z)=r^{-a}\bigl(u(x+rz)-u(x)\bigr),\qquad
v_r(z)=r^{-b}\bigl(v(x+rz)-v(x)\bigr)
\]
are uniformly bounded and psh on a fixed ball of radius two. For the Euclidean form \(\omega_0\), scaling gives
\[
\int_{B(x,r)}dd^cu\wedge dd^cv\wedge\omega_0
=r^{2+a+b}\int_{B(0,1)}dd^cu_r\wedge dd^cv_r\wedge\omega_0.
\]
The Chern–Levine–Nirenberg inequality bounds the last integral uniformly. Smooth metric comparison proves (4). A bidimension-\((1,1)\) Lelong number divides the ball mass by a fixed multiple of \(r^2\), so it vanishes. \(\square\)

The trace measure of \(R\) also charges no proper analytic subset. Locally it is a sum of Bedford–Taylor products of bounded psh potentials, including a smooth strictly psh factor. Such measures do not charge pluripolar sets. This fact is stronger than the absence of mass at isolated points and will be used on modifications.

## Elementary residue calculation

[Brunella, *Inexistence of invariant measures for generic rational differential equations in the complex domain*, Proposition 1.1, pp.45–46](https://smm.org.mx/boletin_anterior/v12/n1.pdf#page=44), gives, for discrete foliation singularities,
\[
c_1(L)\cdot[R]=\sum_{p\in\operatorname{Sing}\mathcal F}
\operatorname{Res}(\mathcal F,R,p).
\tag{5}
\]
Locally choose a generator \(v\), a holomorphic volume form \(\Omega\), and a smooth \((1,0)\)-form \(\beta\) off the zero set satisfying
\[
\beta(v)=\operatorname{div}_{\Omega}v.
\]
For a cutoff \(\chi\) equal to zero near the singular point and one outside a compact neighborhood, the same source defines
\[
\operatorname{Res}(\mathcal F,R,p)
=\frac{1}{2\pi i}R(d\chi\wedge\beta).
\tag{6}
\]
The value is independent of the cutoff.

**Proposition.** If every singularity of \(\mathcal F\) is isolated and nondegenerate, then
\[
c_1(K_{\mathcal F})\cdot[R]=0.
\tag{7}
\]
The same conclusion holds for a regular foliation.

**Proof.** Write \(v=\sum_jf_j\partial/\partial z_j\), with its zero at the origin. A possible choice in (6) is
\[
\beta=(\operatorname{div}_{\Omega}v)
\frac{\sum_j\overline{f_j}\,dz_j}{\sum_j|f_j|^2}.
\tag{8}
\]
Nondegeneracy means that the derivative matrix of \((f_1,f_2,f_3)\) is invertible at zero. Therefore \(|v(z)|\ge c|z|\), the divergence is bounded, and \(|\beta|\le C|z|^{-1}\). Choose \(\chi_r\) transitioning on \(r<|z|<2r\), with \(|d\chi_r|\le C/r\). Positivity and the trace-mass estimate give
\[
\left|R(d\chi_r\wedge\beta)\right|
\le Cr^{-2}\int_{B(0,2r)}R\wedge\omega
=O(r^{a+b})\longrightarrow0.
\tag{9}
\]
Thus every residue in (5) vanishes. Equations (3) and (5) imply (7). For a regular foliation the sum is empty; equivalently, a smooth Bott connection has curvature zero along the leaves and hence pairs to zero with a directed closed current. \(\square\)

This estimate does not need hyperbolicity or a restriction on eigenvalue ratios. Conversely, for a degenerate zero, (8) only gives a bound by \(|Dv|/|v|\), which need not be \(O(|z|^{-1})\). The unproved assertion in a direct cutoff approach would be
\[
R(d\chi_r\wedge\beta)\longrightarrow0
\tag{10}
\]
with adequate control near every singular component. Zero trace mass on that component does not by itself establish (10).

## Consequence of a zero pairing

**Proposition.** Under the setting above, equation (7) is impossible.

**Proof.** Equations (2) and (7) give
\[
c_1(K_{\mathcal F})\in W.
\]
Since \(\mathcal F\) is \(\Gamma\)-invariant, its canonical class is fixed by \(\Gamma\). Equation (1) forces
\[
K_{\mathcal F}\equiv0.
\tag{11}
\]
Let \(\widetilde X\to X\) be the finite universal étale cover. On this simply connected projective manifold, a numerically trivial line bundle is trivial: its first Chern class is torsion, \(H^2(\widetilde X,\mathbb Z)\) is torsion free, and \(\operatorname{Pic}^0(\widetilde X)=0\). Thus the pullback of the inclusion \(T_{\mathcal F}\hookrightarrow T_X\) supplies a nonzero holomorphic vector field on \(\widetilde X\).

A Ricci-flat Kähler metric exists because \(c_1(\widetilde X)=0\). The Bochner identity makes every holomorphic vector field parallel. Its metric dual then gives a nonzero harmonic real one-form, contradicting simple connectedness. \(\square\)

In particular, the published index formula and the elementary estimate alone show that any rank-one invariant candidate directing \(R\) must have a singular curve or an isolated degenerate singularity.

## Stronger bridge through the Segre class

The following step uses a substantially stronger external theorem and is logically separate from the preceding elementary argument.

[McQuillan, *Two Ext groups and a residue*, arXiv:1207.1155, Introduction pp.1–3](https://arxiv.org/pdf/1207.1155#page=3), states that for a foliated threefold with canonical foliation singularities and proper singular locus \(Y\), an invariant measure \(S\) with no mass on \(Y\) satisfies
\[
s_{Y,S}=0\quad\Longleftrightarrow\quad\operatorname{RES}(S)=0.
\tag{12}
\]
His \(s_{Y,S}\) is a positive Segre measure. The exact identity in [Introduction p.2](https://arxiv.org/pdf/1207.1155#page=2), for a divisor \(E\) and a bidimension-\((1,1)\) current \(\widehat S\), is
\[
\int_Es_{E,\widehat S}
=E\cdot\bigl[\mathbf1_{\mathcal X\setminus E}\widehat S\bigr].
\tag{12a}
\]
The general ideal case reduces to this identity by blowing up. His §§I.1.4–I.1.5, p.15, imply
\[
\operatorname{RES}(S)=0
\quad\Longrightarrow\quad
c_1(\det N_{\mathcal G}^*)\cdot[S]=0.
\tag{13}
\]
The paper allows smooth analytic Deligne–Mumford champs; I.3.2 explains the use of smooth étale charts for quotient singularities. This is a cited preprint theorem, not a result proved in this note.

Canonical foliation resolution in the required category is provided by [McQuillan–Panazzolo, *Almost étale resolution of foliations*, JDG 95 (2013), Introduction Theorem and Corollary, pp.281–282](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/994-JDG-95-2-A4-McQuillan.pdf#page=3). It yields a proper birational modification to a smooth Deligne–Mumford champ with canonical foliation singularities. An ordinary smooth-variety canonical resolution is not asserted by that theorem.

**Derived proposition using (12).** If a positive closed curve current on a smooth projective threefold is a product of two positive closed \((1,1)\)-currents with locally bounded potentials and is directed by a rank-one coherent foliation, then
\[
c_1(\det N_{\mathcal F}^*)\cdot[R]=0.
\tag{14}
\]

**Derivation.** Take the canonical modification
\[
\pi:\mathcal X\longrightarrow X
\]
and its induced foliation \(\mathcal G\). Pullback of locally bounded psh potentials defines
\[
S=\pi^*T_+\wedge\pi^*T_-.
\tag{15}
\]
These constructions are compatible on the finite étale charts of the smooth champ. The current is positive and closed, has finite mass, and charges no proper analytic subset. It agrees with the usual transform off the exceptional locus; absence of exceptional mass makes it the strict transform. It is directed by \(\mathcal G\) off its singular set. Its cohomology class is
\[
[S]=\pi^*[T_+]\,\pi^*[T_-].
\tag{16}
\]
Every exceptional divisor \(E\) has zero pairing with this class:
\[
E\cdot[S]
=\pi_*E\cdot[T_+]\cdot[T_-]=0.
\tag{17}
\]
Here \(\pi_*E=0\) as a divisor cycle because its image has codimension at least two. The same projection formula holds with rational intersection numbers on finite quotient charts.

Now principalize the singular ideal of \(\mathcal G\), allowing a further smooth modification \(\sigma\). The strict transform of \(S\) is again exactly the pullback product. The divisor defining the pulled-back singular ideal is exceptional over \(\mathcal X\), so the analogue of (17) makes its pairing zero. The Segre measure has total mass zero; positivity gives \(s_{Y,S}=0\). Equations (12)–(13) yield
\[
c_1(\det N_{\mathcal G}^*)\cdot[S]=0.
\tag{18}
\]
Finally,
\[
c_1(\det N_{\mathcal G}^*)
=\pi^*c_1(\det N_{\mathcal F}^*)+\sum_i a_i[E_i]
\]
for exceptional divisors \(E_i\), because the two line bundles agree over the locus where \(\pi\) is an isomorphism. Each correction pairs to zero by (17). Projection formula in (18) proves (14). No sign of a discrepancy and no Hölder exponent is needed. \(\square\)

Combining (14), (3), and the preceding Bochner obstruction excludes every invariant rank-one coherent foliation directing \(R\), on this preprint-theorem input. Since [quotient-null-numerical-foliation.md](quotient-null-numerical-foliation.md) constructs a canonical invariant foliation of rank zero or one and proves directedness in the rank-one case, the stronger conclusion is
\[
\boxed{\operatorname{rank}\mathcal F_K=0.}
\tag{19}
\]

This does not contradict the existence of measured common-null disks: those disks have not been shown to extend to a coherent foliation numerically trivial in Eckl's sense. The surviving issue is therefore the compatibility of the actual group and current structure with rank zero, rather than an unexamined regularity assumption on a rank-one foliation.
