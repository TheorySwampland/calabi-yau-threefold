# Collar excision and determinant cohomology

Batch-forty completion of the determinant obstruction: [actual boundary Weil twists are fully acyclic](weil-boundary-acyclicity-and-collar-obstruction.md). This contradicts the nonzero H²(Y,G) constructed below for every remaining boundary determinant. Consequently the common collar line cannot extend globally on all active overlaps, even for non-Cartier G and nonquotient isolated points. The smooth-collar hypothesis remains extra.

## Status

This is a new conditional deduction in batch thirty-nine. The arguments below are complete as written and await independent review. They do not supply smooth representatives or extend a local foliation.

Assume the two smooth boundary collars used in the accepted collar construction, and assume their common projective tangent line extends to a global saturated rank-one reflexive subsheaf

\[
\mathscr G\subset T_Y.
\]

The localized product has a lift with coefficients in \(\mathscr G\), and this lift proves

\[
H^2(Y,\mathscr G)\ne0.
\tag{1}
\]

The construction applies to a canonical endpoint with nonquotient isolated points and does not require \(\mathscr G\) to be Cartier. Its key preliminary step is that each localized collar is supported away from the entire exceptional locus of the smooth crepant model. Avoiding exceptional divisors alone would not suffice.

Combined with the accepted null determinant cone and positive-ray scalar acyclicity, (1) excludes an interior determinant. The remaining nonzero determinant lies on the isotropic boundary and has numerical dimension one. No vanishing theorem for this boundary case is asserted.

## Setting and accepted input

Let \(g:X\to Y\) be the smooth projective crepant model of the canonical, \(\mathbb Q\)-factorial endpoint, with \(K_Y\sim0\). Write \(D_X=g^*D\). The accepted Lorentz space \(W\) has future cone \(\mathcal C\), with

\[
AB=Q(A,B)D^2,
\qquad
W^3=0,
\qquad
Q(D,D)=1.
\tag{2}
\]

An interior class is nef of numerical dimension two. A nonzero boundary class is nef of numerical dimension one. There is no \(D^2\)-null prime divisor on \(Y\). The closed \(D\)-null curve face annihilates \(W\). Every curve which is the center of an exceptional prime of \(g\) belongs to this face. Exceptional primes whose centers are points require no curve condition.

Choose two distinct rational boundary rays with classes \(A_1,A_2\). The additional smooth-representative hypothesis is the one in the [essential-set construction](minimal-current-and-essential-set-obstruction.md): each of these classes has at least two smooth semipositive representatives. Its accepted consequence supplies regular pluriharmonic collars

\[
h_i:N_i\longrightarrow I_i,
\qquad
\theta_i=2\partial h_i,
\qquad i=1,2,
\tag{3}
\]

where \(N_i\subset X\) is open, \(I_i\) is an open real interval, \(h_i\) is proper and has no critical point, and \(\theta_i\) is closed, holomorphic and nowhere zero. Choose \(a_i<b_i\) in \(I_i\) and a smooth function \(\chi_i\) positive precisely on \((a_i,b_i)\) and zero outside \([a_i,b_i]\). The smooth forms

\[
\beta_i
=\chi_i(h_i)\,\sqrt{-1}\theta_i\wedge\overline{\theta_i}
\tag{4}
\]

extend by zero to \(X\), are closed and semipositive, and satisfy

\[
[\beta_i]=t_i g^*A_i,
\qquad t_i>0.
\tag{5}
\]

These are the actual localized forms, not approximations to positive currents. Put

\[
\Psi=\beta_1\wedge\beta_2.
\]

Since the two future null rays are distinct,

\[
[\Psi]
=cD_X^2,
\qquad
c=t_1t_2Q(A_1,A_2)>0.
\tag{6}
\]

In particular \([\Psi]\ne0\) in \(H^2(X,\Omega_X^2)\). This follows from the Kähler Hodge decomposition and \(D_X^2H>0\) for an ample \(H\) on \(X\).

For the final determinant conclusion, two further accepted endpoint inputs are used, without re-proving them:

* A global saturated null tangent line has \(\mathscr G\simeq\mathcal O_Y(-B)\), where the remaining occupied determinant has a nonzero nef numerical class \([B]\in\mathcal C\). The numerically trivial alternative is excluded by the accepted null tangent analysis.
* The [Weil positive-ray theorem](weil-null-twist-periodicity.md) gives scalar acyclicity for every nonzero power of an integral \(\mathbb Q\)-Cartier Weil divisor on a positive ray of an endpoint polarization. It includes nonquotient isolated points and retains singular Riemann–Roch corrections. An interior Cartier class in \(\mathcal C\) can serve as that polarization: it is \(1\)-ample, has the same square-null primes and null curves, and satisfies the same vanishing of its cube and second Chern pairing.

The original smooth-collar hypothesis is extra. The global extension hypothesis below is also extra. Neither follows here from nefness, current nonuniqueness, bounded potentials, recurrence or cohomological \(1\)-ampleness.

## Proper-level saturation

Consider one collar \(h:N\to I\), one cutoff \(\chi\) positive precisely on \((a,b)\), and

\[
\beta=\chi(h)\sqrt{-1}\theta\wedge\bar\theta,
\qquad \theta=2\partial h.
\]

Let \(Z\subset X\) be a compact connected analytic subset. Suppose the restriction of \(\beta\) to the regular locus of every positive-dimensional irreducible component of \(Z\) is zero. If \(Z\) meets \(\operatorname{supp}\beta\), then

\[
Z\subset h^{-1}(s)\subset N
\quad\text{for some }s\in[a,b].
\tag{7}
\]

Here a connected zero-dimensional \(Z\) is a single point, so the assertion is immediate in that case. For a positive-dimensional component meeting the active region \(a<h<b\), semipositivity gives \(\theta|_{TZ}=0\) on its regular locus. Thus \(h\) is locally constant on the component. The local constancy extends across its singular locus by continuity.

At a point of the support with \(h=a\) or \(h=b\), either an active point occurs arbitrarily nearby on a local irreducible branch, giving the same conclusion by analytic continuation, or that branch stays on one side of the endpoint value. In the latter case the restriction of the pluriharmonic function has a local extremum. The maximum principle, applied on the branch's normalization, makes it constant. Equivalently, a local holomorphic primitive of \(\theta\) has real part with a local extremum on that analytic branch.

Consequently the connected local analytic piece through the original point lies in one level. A connected component of this piece inside \(N\) cannot leave \(N\): the level \(h^{-1}(s)\) is compact because \(h\) is proper. It is therefore both open and closed in the corresponding global component of \(Z\). The conclusion propagates to adjacent irreducible components through their intersection points. Connectedness proves (7).

The same argument can be phrased without an a priori zero restriction at the cutoff endpoints. Vanishing on the active part and the endpoint maximum principle are exactly what is used there.

## Excision of exceptional support

Let \(E\) be an exceptional prime of \(g\). For an ample \(H\) on \(X\), (5), the projection formula and the accepted description of the exceptional centers give

\[
\int_E\beta_i\wedge H
=t_i\,g^*A_i\cdot E\cdot H
=0.
\tag{8}
\]

Indeed, the pushforward of \(E\cdot H\) is zero if the center is a point, and is a positive multiple of an \(A_i\)-null curve otherwise. On a resolution of \(E\), a smooth semipositive form with the zero integral (8) vanishes on the regular tangent spaces of \(E\).

If \(E\) met \(\operatorname{supp}\beta_i\), proper-level saturation would put all of \(E\) in a regular level of \(h_i\), inside \(N_i\). Locally a primitive \(f\) of \(\theta_i\) is a holomorphic submersion. Since \(E\) has complex codimension one and \(\operatorname{Re}f\) is constant on it, \(f\) itself is constant on each local branch of \(E\). The branch is therefore the smooth local fiber of \(f\). Thus \(E\) is smooth, and \(\theta_i\) gives a nowhere-vanishing section of its conormal line:

\[
\mathcal O_X(-E)|_E\simeq\mathcal O_E.
\tag{9}
\]

It follows that \(E\cdot C=0\) for curves \(C\subset E\). For a curve not contained in \(E\), effectivity gives \(E\cdot C\ge0\). Hence the nonzero effective exceptional divisor \(E\) would be \(g\)-nef. The negativity lemma excludes this. Therefore

\[
\operatorname{supp}\beta_i\cap E=\varnothing
\quad\text{for every exceptional prime }E.
\tag{10}
\]

To remove all remaining exceptional points, let \(F=g^{-1}(y)\) be a connected positive-dimensional fiber. On every positive-dimensional irreducible component \(Z\) of \(F\), the numerical class of \(\beta_i\) is zero because it is pulled back from \(Y\). Integrating against an ample power on \(Z\) shows that \(\beta_i|_{Z_{\mathrm{reg}}}=0\). Proper-level saturation says that if the fiber meets the support, then the entire fiber lies in that support at one level.

Every such fiber meets an exceptional prime. To see this, take a relatively ample Cartier divisor \(P\) on \(X\). Since \(Y\) is \(\mathbb Q\)-factorial, \(g_*P\) is \(\mathbb Q\)-Cartier and

\[
P-g^*(g_*P)
\]

is supported on exceptional primes. A positive-dimensional fiber disjoint from all those primes would have \(P\) numerically trivial on it, contradicting relative ampleness. Thus (10) rules out a fiber meeting the support.

For a proper birational morphism to a normal variety, the complement of its isomorphism locus is the union of its positive-dimensional fibers. We have proved

\[
\boxed{\quad
\operatorname{supp}\beta_i\cap\operatorname{Exc}(g)=\varnothing,
\qquad i=1,2.
\quad}
\tag{11}
\]

The supports are compact, so (11) also gives an open neighborhood of the entire exceptional locus on which each \(\beta_i\) vanishes. This conclusion includes the cutoff boundary. It does not assert finite or trivial holonomy of a metric which is flat on that neighborhood.

## A coefficient-valued representative

Fix a nowhere-vanishing volume form \(\Omega\) on \(X\). On the overlap \(N_1\cap N_2\), define the holomorphic vector field \(V\) by

\[
\iota_V\Omega=\theta_1\wedge\theta_2.
\tag{12}
\]

The additional extension assumption is precise: there is a global saturated rank-one reflexive inclusion \(\mathscr G\subset T_Y\) whose line agrees with the image of \(V\) wherever \(\Psi\ne0\), on every component of the active overlap. Agreement on one component alone is insufficient.

Let \(Y^\circ\subset Y_{\mathrm{reg}}\) be the isomorphism locus of \(g\), and identify it with its preimage in \(X\). By (11), the support of \(\Psi\) is a compact subset of this open set. The sheaf \(\mathscr G|_{Y^\circ}\) is a line bundle.

On any relevant connected overlap component, the holomorphic section given by the image of \(V\) in \(T_{Y^\circ}/\mathscr G\) vanishes on a nonempty open set. Saturation makes this quotient torsion-free, so the section vanishes identically. There is therefore a unique holomorphic section \(s_V\) of \(\mathscr G\) on that component mapping to \(V\). Components where \(\theta_1\wedge\theta_2\) vanishes identically contribute zero.

Set

\[
\eta
=\chi_1(h_1)\chi_2(h_2)\,
s_V\otimes
\overline{\theta_1}\wedge\overline{\theta_2}.
\tag{13}
\]

This is a smooth \(\mathscr G\)-valued \((0,2)\)-form near its support. It extends by zero to a compactly supported smooth form on \(Y^\circ\). The cutoffs vanish smoothly at their endpoints, their supports lie in proper collars, and (11) removes every singular or exceptional point from the support.

The form is \(\bar\partial\)-closed. The section \(s_V\) is holomorphic, the forms \(\theta_i\) are closed, and

\[
\bar\partial\chi_i(h_i)
=\frac12\chi_i'(h_i)\overline{\theta_i}.
\]

Each derivative term therefore has a repeated factor in (13). Under contraction with the volume form, (13) maps exactly to \(\Psi\), because

\[
\beta_1\wedge\beta_2
=\chi_1(h_1)\chi_2(h_2)
(\theta_1\wedge\theta_2)
\wedge
(\overline{\theta_1}\wedge\overline{\theta_2}).
\tag{14}
\]

## The compact-support map on the singular space

Write \(j:Y^\circ\hookrightarrow Y\). The compact-support Dolbeault resolution gives

\[
[\eta]_c\in
H^2_c(Y^\circ,\mathscr G|_{Y^\circ})
=H^2(Y,j_!(\mathscr G|_{Y^\circ})).
\tag{15}
\]

Here \(j_!\) is extension by zero in the analytic topology, as a sheaf of \(\mathcal O_Y\)-modules. It is not a reflexive pushforward, and no coherence of \(j_!\mathscr G\) is needed. The equality in (15) uses compactness of \(Y\). The ordinary adjunction morphism

\[
j_!(\mathscr G|_{Y^\circ})\longrightarrow\mathscr G
\tag{16}
\]

defines a class \(\xi\in H^2(Y,\mathscr G)\).

The trivialization of \(K_Y\) gives the reflexive contraction map

\[
\mathscr G\longrightarrow T_Y
\xrightarrow{\ \iota_{(-)}\Omega\ }
\Omega_Y^{[2]}.
\tag{17}
\]

Canonical singularities are klt. The extension theorem for reflexive differentials gives

\[
\Omega_Y^{[2]}\simeq g_*\Omega_X^2.
\tag{18}
\]

The theorem applies to the smooth crepant model; alternatively one may pass through a common log resolution and use the invariance of holomorphic differential forms under smooth birational modifications. The canonical truncation morphism \(g_*\Omega_X^2\to Rg_*\Omega_X^2\) now yields

\[
H^2(Y,\mathscr G)
\longrightarrow H^2(Y,Rg_*\Omega_X^2)
=H^2(X,\Omega_X^2).
\tag{19}
\]

The image of \(\xi\) under (19) is \([\Psi]\). For clarity, this identification is a compact-support naturality statement: on \(Y^\circ\), (17) is ordinary contraction and (14) identifies the Dolbeault representative; extension by zero on \(Y^\circ\) agrees with extension by zero on its isomorphic open subset in \(X\). The properness of \(g\) identifies these two compact-support maps into derived direct image. Equivalently, adjunction from \(j_!\) identifies the two derived morphisms because their restrictions to \(Y^\circ\) coincide. Thus no comparison between reflexive Dolbeault complexes at a singular point is being assumed.

Since \([\Psi]=cD_X^2\ne0\), (19) proves (1). In fact \([\eta]_c\ne0\) and its image under (16) is nonzero. There is no claim that the map (19) is injective on arbitrary classes, or that \(\mathscr G\) is maximal Cohen–Macaulay.

The external extension theorem used here is [Greb–Kebekus–Kovács–Peternell, Theorem 1.5](https://www.numdam.org/item/PMIHES_2011__114__87_0/), in its klt specialization. The proper-level, excision and coefficient calculations above are the new arguments.

## Determinant consequence

The accepted [localized degree calculation](collar-extension-and-analytic-metric-obstruction.md) applies to the same global line on the full active support and gives

\[
c_1(\mathscr G)D^2=0.
\tag{20}
\]

It pairs the Poincaré–Lelong formula for the local section \(V\) with the closed compactly supported product \(\Psi\). The divisor term contributes zero because \(\Psi\) vanishes at every zero of \(V\). Passing between the saturated line on \(X\) and \(\mathscr G\) changes its determinant only by exceptional divisors, whose pairing with \(D_X^2\) is zero. This recalls the accepted calculation to specify its scope, rather than extending it to a line known on only part of the support.

Write \(\mathscr G\simeq\mathcal O_Y(-B)\), and apply the accepted null determinant input. Suppose \([B]\) were interior in \(\mathcal C\). Choose \(m>0\) making \(D'=mB\) Cartier. The accepted interior endpoint properties allow the positive-ray scalar theorem to be applied with polarization \(D'\). It gives

\[
H^2(Y,\mathcal O_Y(-B))=0,
\]

contradicting (1). Hence

\[
\boxed{\quad
[B]\in\partial\mathcal C\setminus\{0\},
\qquad
\nu(B)=1,
\qquad
H^2(Y,\mathcal O_Y(-B))\ne0.
\quad}
\tag{21}
\]

The argument uses the actual integral Weil twist and its cohomology in degree two. It does not replace that twist by its Cartier index multiple. It also does not use Serre duality for \(\mathscr G\), discard a singular Riemann–Roch term, or assume the singularity is a quotient.

## Remaining gap

The new nonvanishing is a concrete restriction on any proposed extension of the common collar line. It strengthens the previous degree-zero conclusion and survives the non-Cartier determinant issue at canonical singularities. The interior exclusion may also follow from the separate Weil-form route; the compact-support witness (13) is the additional structure supplied here.

Three matters remain unproved: the original smooth representatives needed to produce these collars, a global extension of their common line, and exclusion of the boundary determinant in (21). Cohomological \(1\)-ampleness of interior classes supplies none of these steps in this note. In particular, asymptotic vanishing for large twists would not by itself contradict the specific degree-two class at the single twist \(\mathcal O_Y(-B)\).
