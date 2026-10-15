# A period-form rigidity theorem for a TALE primitive bubble

Date: 2026-10-16. Batch 30 exploration. This is a new author argument awaiting independent review. The four additive-suspension notes and their no-line input are retained without re-audit. The new mechanism below replaces their compact-elliptic area calibration by the compact-support obstruction and a Chern–Weil identity.

## Result and scope

Let \((M^6,g,J,\omega)\) be a connected complete Ricci-flat Kähler manifold with

\[
\pi_1(M)\simeq\mathbb Z^2,\qquad
\operatorname{Vol}B(p,R)\geq vR^4\quad(R\geq1),\qquad
\int_M|\mathrm{Rm}|^2\,dV<\infty.
\tag{1}
\]

Assume that \(M\) has a global parallel holomorphic volume form and that its end satisfies the TALE conclusion and estimates of Chen–Li used below. In particular, the end is a two-torus fibration over a four-dimensional ALE end. If

\[
j:H_c^2(M;\mathbb R)\longrightarrow H^2(M;\mathbb R)
\quad\text{is zero},
\tag{2}
\]

then \(M\) is flat.

The TALE hypothesis is substantive. Under (1), the retained metric analysis supplies curvature decay and a bounded holomorphic period form; it does not establish strong holonomy control for an arbitrary deformation. The theorem therefore excludes the indicated TALE branch of an actual primitive bubble, rather than asserting a general extraction or end-classification theorem.

The requirement of a global parallel volume form is also explicit. A finite transverse isometry combined with a torsion translation can produce a lattice fundamental group while retaining nontrivial canonical holonomy. Abstract \(\pi_1=\mathbb Z^2\) does not rule out this possibility. The argument uses the parallel volume form when converting a metric splitting into an invariant transverse cohomology class.

The [compact-support theorem](primitive-collapse-support.md) supplies (2) for every smooth Kähler limit of unbounded primitive degree. Its additional conclusions \([\omega]^2=0\) and \(c_2=0\) are not needed in this conditional rigidity theorem. The conclusion uses stronger analytic information at infinity instead.

The subsequent [finite-monodromy extension](primitive-tale-closed-quotient.md) descends the squared period form rather than the form itself. It classifies the virtually \(\mathbb Z^2\) TALE branch as the four retained closed ALE quotients, instead of excluding those valid finite quotients.

**Full-TALE corollary.** If the end is TALE in the full sense of Chen–Li and has tangent-cone dimension four, the quartic growth and finite-energy conditions in (1) need not be assumed separately. As recorded in [the TALE growth-bound note](primitive-tale-growth-bound.md), [Chen–Li, Theorem 1.4(i)](https://arxiv.org/pdf/1908.07248) gives, in real dimension six,

\[
\operatorname{Vol}B(p,R)\asymp R^4,
\qquad |\mathrm{Rm}|=O(r^{-10/3}).
\]

On the dyadic annulus \(2^jR\leq r\leq2^{j+1}R\), these bounds give curvature energy at most \(C(2^jR)^{4-20/3}=C(2^jR)^{-8/3}\). Summing proves finite total \(L^2\) curvature; the compact core contributes a finite amount by smoothness. Thus the full-TALE version of the theorem requires no separate curvature-energy assumption. The original formulation retains that assumption when end structure and estimates are supplied separately rather than through the full Chen–Li hypotheses.

## Retained analytic input

The general parts of the [noncollapse note](primitive-additive-suspension-noncollapse.md) apply under (1): the universal cover has Euclidean volume growth, its lattice orbit is undistorted, and every real character of \(\mathbb Z^2\) has a Lipschitz harmonic equivariant representative on the cover. Chiu's theorem, in the precise form already used there, makes this representative pluriharmonic. Thus a nonzero character supplies a globally defined bounded closed holomorphic one-form \(\alpha\) on \(M\), with a nonzero real period.

This is a form on \(M\) itself, not merely on a finite cover. It is coclosed because its local holomorphic primitives are harmonic. No compact elliptic curve is used to construct it or identify its periods.

If \(M\) is nonflat, the general [cone and decay argument](primitive-additive-suspension-curvature-decay.md) gives

\[
|\mathrm{Rm}|=O(r^{-10/3}),
\qquad
|\nabla^k\mathrm{Rm}|=O(r^{-10/3-k}).
\tag{3}
\]

The higher derivative estimates follow on the regular lifted balls exactly as in the subsequent [parallel-form note](primitive-additive-suspension-parallel-form.md). The TALE hypothesis then permits the already established Chen–Li coordinate construction and exact harmonic blowdown. These are the geometric hypotheses under which that end lemma is used here.

For completeness, the finite group of the ALE base is nontrivial in this nonflat case. The following argument deals separately with a trivial base group; it does not use invariant-covector vanishing when that hypothesis is absent.

Suppose the end base is \(\mathbb R^4\setminus B\). The torus bundle is topologically trivial, and the radial connection gauge makes its metric tend uniformly to a flat product. Let \(k\) be the rank of the image of its fiber fundamental group in \(\pi_1(M)=\mathbb Z^2\). A component of the lifted end has fiber \(\mathbb R^k\times T^{2-k}\). At base distance \(r\), a lifted ball of radius \(\varepsilon r\), for sufficiently small fixed \(\varepsilon\), stays in this end component. Product comparison bounds its volume by \(Cr^{4+k}\). Uniform Euclidean lower volume on the universal cover bounds the same volume below by \(vr^6\). Thus \(k=2\), and the lifted component is \((\mathbb R^4\setminus B)\times\mathbb R^2\), with no compact fiber direction left.

Fix \(\delta>0\). Outside a larger base ball \(B_{R_0}\), its metric is \((1+\delta)\)-bilipschitz to the flat product. In the flat domain \((\mathbb R^4\setminus B_{R_0})\times\mathbb R^2\), intrinsic distance differs from Euclidean distance by at most \(C R_0\): a straight segment meeting the removed base ball is replaced by a bounded-length base detour, while its fiber coordinate is interpolated. Therefore balls centered at one fixed point of the universal cover contain, up to an additive constant in radius, Euclidean balls of radius \(R/(1+\delta)\) with the fixed base tube removed. That tube has volume \(O(R^2)\), negligible compared with \(R^6\). Volume comparison in this same fixed-center exhaustion gives asymptotic volume ratio at least \((1-\delta)^6/(1+\delta)^6\). Letting \(\delta\to0\) gives ratio one; Bishop–Gromov equality forces flatness. This uses fixed-center asymptotic volume, rather than balls with escaping centers.

## The asymptote is global despite finite end monodromy

Here is the extension of the retained end lemma needed before linear torus monodromy has been removed. Pull the TALE end back to the finite ALE base cover \(\mathbb R^4\setminus B\). Its torus bundle is principal and becomes a product after the radial flat-connection construction. Write its flat connection as \(\beta=dy\), with fiber lattice \(\Lambda_0\).

Before trivializing linear monodromy, the finite deck group acts in this gauge by

\[
\gamma(x,y)=(\gamma x,A_\gamma y+t_\gamma),
\qquad A_\gamma\in GL(2,\mathbb Z),
\tag{4}
\]

where the translation is constant. The connection and its radial correction are equivariant with the same linear action. Let \(a\in\operatorname{Hom}(\mathbb R^2,\mathbb C)\) be the fiber-period vector of the pulled-back \(\alpha\). Since \(\alpha\) descends,

\[
aA_\gamma=a.
\tag{5}
\]

Hence \(a\beta\) descends, even before proving \(A_\gamma=1\). The closed form \(\alpha-a\beta\) has zero fiber periods and therefore all its end periods vanish: the base fundamental group is finite. There is a single-valued function \(f\) on the original end with

\[
\alpha=a\beta+df,
\qquad |df|\leq C,
\qquad |f|\leq C(1+r).
\tag{6}
\]

The exact harmonic primitive on the unwrapped cover is \(u=f+a y\). Scale both base and unwrapped fiber by \(R\), as in the retained end lemma. The metrics converge in \(C^2\) on compact subsets away from the base origin, and

\[
R^{-1}u(Rx,Rz)=R^{-1}f(Rx,Rz)+az
\tag{7}
\]

is exactly harmonic. Shrinking torus periods make every limit of the first term independent of \(z\). The action (4) and descent of \(f\) make that limit invariant under the finite base group; the linear action on \(z\) causes no change after the limit is independent of \(z\). The resulting function is harmonic on \(\mathbb R^4\setminus\{0\}\), bounded by \(C|x|\), and extends harmonically across the origin. It is linear, then zero, because a nontrivial finite group free on \(S^3\) has no nonzero invariant covector. Interior estimates and the usual rescaling contradiction yield

\[
\alpha=a\beta+o(1)
\quad\text{uniformly at infinity}.
\tag{8}
\]

If \(a=0\), the norm of \(\alpha\) tends to zero. Bochner subharmonicity and the maximum principle would force \(\alpha=0\), contrary to its chosen period. Therefore \(a\neq0\).

In a limiting orthonormal frame, the form \(a\beta\) is a nonzero vertical form of type \((1,0)\). Its real and imaginary parts must be linearly independent. Its real kernel is the horizontal four-plane, which is consequently complex; the orthogonal vertical plane is complex as well. In particular, \(a:\mathbb R^2\to\mathbb C\) is an isomorphism of real vector spaces. Equation (5) now forces

\[
A_\gamma=1.
\tag{9}
\]

Thus the existence of the global form removes the finite linear fiber monodromy. This conclusion would be invalid for a form existing only on a finite cover.

## A bounded exact two-form has a linear primitive

The following elementary end lemma will be used for a particular two-form.

**Lemma.** Suppose a complete manifold has a compact core and an end whose finite cover is \((\mathbb R^4\setminus B)\times T^2\), with metric uniformly comparable to

\[
dr^2+r^2g_{S^3}+g_{T^2}.
\tag{10}
\]

Suppose its first real end cohomology has bounded closed representatives. Every smooth exact bounded two-form on the manifold then has a global primitive of norm \(O(1+r)\).

**Proof.** On the finite product cover, use radial homotopy from a fixed slice \(r=R_0\). The restriction of an exact two-form \(\eta\) to this compact slice is exact, so choose a fixed primitive \(\theta_0\) there. The radial homotopy formula gives

\[
\theta_{\mathrm{end}}
=\operatorname{pr}^*\theta_0
 +\int_{R_0}^{r}\iota_{\partial_s}\eta(s,\cdot)\,ds,
\qquad d\theta_{\mathrm{end}}=\eta.
\tag{11}
\]

The angular coefficients of a bounded \(\eta(\partial_s,\cdot)\) are \(O(s)\), so their integrals are \(O(r^2)\); an angular covector has norm \(O(r^{-1})\). Its torus coefficients are \(O(1)\), whose integrals are \(O(r)\). Thus \(|\theta_{\mathrm{end}}|=O(1+r)\). Average over the finite deck group to descend it, preserving the bound.

Take any global primitive \(\theta\). On the end, \(\theta-\theta_{\mathrm{end}}\) is closed. Subtract a bounded closed representative \(\rho\) of its end cohomology class and write the remainder as \(df\). Replacing \(\theta\) by \(\theta-d(\chi f)\), for a cutoff equal to one sufficiently far out, makes it equal to \(\theta_{\mathrm{end}}+\rho\) there. This preserves its exterior derivative and gives the global growth bound. \(\square\)

After (9), the bounded forms \(\beta^1,\beta^2\) span the end's first real cohomology. The TALE metric and the flat connection give the product comparison (10). Thus all the hypotheses of this lemma hold here. The lemma needs no decay of the two-form itself, only boundedness and exactness.

## The compact-support map makes the transverse form exact

Set

\[
q=|\operatorname{Re}\alpha|^2
=\tfrac12|\alpha|_{\mathbb C}^2,
\qquad
\Psi=\frac{i}{2}\alpha\wedge\overline\alpha.
\tag{12}
\]

Equation (8) gives \(q\to c>0\) uniformly. Since \(q\) is subharmonic, the maximum principle gives \(q\leq c\). Define

\[
\eta=\omega-c^{-1}\Psi.
\tag{13}
\]

This is a bounded closed semipositive \((1,1)\)-form. At a point with \(\alpha\neq0\), choose a unitary coframe whose third complex line is dual to \(\alpha\). Relative to \(\omega\), its eigenvalues are

\[
1,\quad1,\quad1-q/c.
\tag{14}
\]

The product end cover and transfer give \(H^2(\mathcal E;\mathbb R)=\mathbb R\), generated by the fiber area class. The vertical limit in (8) is complex, so on fibers at infinity \(\Psi-c\omega\to0\). The integral of a closed form on these homologous fibers is constant. Hence

\[
\int_{\mathcal F}\eta=0,
\qquad [\eta]|_{\mathcal E}=0.
\tag{15}
\]

The exact sequence

\[
H_c^2(M;\mathbb R)\xrightarrow{j}H^2(M;\mathbb R)
\longrightarrow H^2(\mathcal E;\mathbb R)
\tag{16}
\]

and (2) make the second map injective. Therefore \([\eta]=0\) on \(M\). The preceding lemma produces

\[
\eta=d\theta,\qquad |\theta|\leq C(1+r).
\tag{17}
\]

No pullback of (2) to a finite cover has been made: exactness is concluded on the original manifold, from its own compact-support map.

## The curvature identity

Here is the positivity needed to use (17). Choose a skew-Hermitian orthonormal basis \(T_a\) for the trace-free endomorphisms, so \(\operatorname{tr}(T_aT_b)=-\delta_{ab}\), and write the curvature of \(T^{1,0}M\) as

\[
F=\sum_a T_a\phi_a.
\]

Each \(\phi_a\) is a real primitive \((1,1)\)-form: Ricci-flatness makes the connection Hermitian–Einstein with zero contraction. With the integral Chern normalization,

\[
c_2(g)=-\frac1{8\pi^2}\sum_a\phi_a\wedge\phi_a.
\tag{18}
\]

In the coframe used in (14), write \(\omega=\omega_1+\omega_2+\omega_3\) and \(\phi_a=(i/2)\sum_{jk}(A_a)_{jk}dz^j\wedge d\overline z^k\), where \(A_a\) is Hermitian and \(\operatorname{tr}A_a=0\). For \(dV=\omega_1\omega_2\omega_3\), direct expansion gives

\[
-\phi_a^2\wedge\omega
=\operatorname{tr}(A_a^2)\,dV,
\]

\[
-\phi_a^2\wedge(\omega-\omega_3)
=2\bigl(|(A_a)_{33}|^2+|(A_a)_{13}|^2+|(A_a)_{23}|^2\bigr)\,dV.
\tag{19}
\]

For example, the second identity follows by subtracting the \((1,2)\) principal minor and using \((A_a)_{11}+(A_a)_{22}=-(A_a)_{33}\). Put \(s=q/c\in[0,1]\). Since \(\eta=(1-s)\omega+s(\omega-\omega_3)\), equations (18)–(19) prove the pointwise inequality

\[
\boxed{c_2(g)\wedge\eta
\geq(1-q/c)\,c_2(g)\wedge\omega\geq0.}
\tag{20}
\]

At a zero of \(\alpha\), it follows directly from \(\eta=\omega\), or by continuity. This is a particular positivity identity for (14); it does not assert positivity after wedging \(c_2\) with every semipositive form.

## Finite energy forces parallelity

For standard cutoffs \(\chi_R\), closedness of \(c_2(g)\) and (17) give

\[
\int_M\chi_R c_2(g)\wedge\eta
=-\int_Md\chi_R\wedge c_2(g)\wedge\theta.
\tag{21}
\]

The absolute value of the right side is bounded by

\[
C\int_{B_{2R}\setminus B_R}|\mathrm{Rm}|^2\,dV\longrightarrow0.
\tag{22}
\]

The left side has a nonnegative integrable density by (20), so

\[
\int_M c_2(g)\wedge\eta=0.
\tag{23}
\]

If the metric is nonflat, choose a point where \(|\mathrm{Rm}|>0\). The Ricci-flat Chern–Weil density \(c_2(g)\wedge\omega\) is strictly positive there. Equations (20) and (23) force \(q=c\) at that point. Since \(q\leq c\) is subharmonic, the strong maximum principle and Bochner give

\[
\nabla\alpha=0.
\tag{24}
\]

This replaces the compact-elliptic equality argument of the additive-suspension proof. Neither existence nor deformation persistence of a compact holomorphic curve has been assumed.

## The parallel volume form gives the contradiction

The parallel form supplies a holomorphic isometric splitting of the simply connected cover,

\[
\widetilde M=Y^4\times\mathbb C.
\tag{25}
\]

The deck group acts on the complex factor by the periods of \(\alpha\), hence by translations. Their real rank is two: it is already two on the end fibers by (8), and \(\pi_1(M)=\mathbb Z^2\). Thus the period map is injective and its image is a lattice. Every deck transformation has the form

\[
(y,w)\longmapsto(\rho(\lambda)y,w+\psi(\lambda)).
\tag{26}
\]

The factor \(Y\) is complete, simply connected, and Ricci-flat Kähler. Euclidean volume growth of the cover gives Euclidean growth of \(Y\). A fundamental parallelogram in the complex factor gives

\[
\int_M|\mathrm{Rm}|^2
=\operatorname{Area}(\mathbb C/\psi(\Lambda))
\int_Y|\mathrm{Rm}_Y|^2.
\tag{27}
\]

Thus \(Y\) has finite curvature energy and is ALE by the same four-dimensional ALE input used in [the closed-quotient note](primitive-closed-ale-quotient.md). The parallel volume form on \(M\), together with the parallel complex line, makes \(Y\) hyperkähler and every \(\rho(\lambda)\) triholomorphic. In particular the three hyperkähler period classes are invariant.

If \(Y\) were flat, \(M\) would be flat. Otherwise at least one hyperkähler period class in \(H^2(Y;\mathbb R)\) is nonzero, by the ALE root-period condition retained in the closed-quotient note. The map \(H_c^2(Y)\to H^2(Y)\) is an equivariant isomorphism.

The closure \(K\) of the transverse monodromy in \(\operatorname{Isom}(Y)\) is compact. Indeed, \(|\mathrm{Rm}_Y|\) tends to zero on the ALE end and has a positive maximum. Its nonempty compact maximum set is preserved by every isometry, giving a bounded orbit; properness of the isometry action then makes the isometry group compact. Average a compactly supported representative of the chosen invariant class over \(K\). This gives an invariant closed two-form \(\zeta\) with compact support and nonzero ordinary class on \(Y\).

Its pullback to \(Y\times\mathbb C\) descends through (26) to a compactly supported closed two-form on \(M\): its support is a compact transverse set times a compact lattice parallelogram. The descended ordinary class is nonzero, since its restriction to the embedded slice \(Y\times\{w_0\}\) is \([\zeta]\neq0\). This contradicts (2), completing the theorem.

## What remains for the actual primitive sequence

This theorem supplies a new necessary distinction. A nonflat TALE limit with the stated primitive support obstruction and a global parallel volume form cannot have lattice fundamental group and its resulting global period form. The finite elliptic-rotation quotient models from the earlier classification remain outside this conclusion: they have no global holomorphic period form of the required kind, and their compact-support map need not vanish on the finite cover where such a form exists.

The outstanding extraction problem is to obtain a sufficiently controlled end, or another substitute for (15)–(17), for the actual collapse. Finite curvature energy and quartic growth alone have not supplied strong holonomy control in the general deformation. The present theorem neither restores a covering elliptic family under arbitrary deformations nor proves a primitive-degree bound.
