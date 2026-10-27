# Conormal compensation along a singular curve

Date: 2026-10-27. Status: an exact mixed point/curve identity, a negative ordinary-cotangent initial coefficient already along a uniform transverse \(A_1\) curve, and a finite quasi-étale-cover extension of the isolated-LCI theorem. The cover extension gives whole-movable orbifold Chern positivity and, for a pure isolated-LCI cover, real equality-to-nef. A smooth source deformation may transport this conclusion under the previously established hypotheses. No cover or deformation with the required endpoint is constructed for an arbitrary target. The deductions await independent mathematical review.

## Result

The isolated saturated-conormal argument does not extend merely by making the negative part relatively anti-nef. Along a complete singular curve, the conormal presentation has a base twist, and its codimension-two defect can have horizontal components. Neither contribution is controlled by relative nefness. Even when the defect cycle is zero, the ordinary cotangent initial coefficient can be negative.

There is nevertheless a general extension with an explicit geometric hypothesis. Suppose that a projective canonical threefold \(Y\), with \(K_Y\sim0\), admits a finite quasi-étale cover
\[
\pi:V\longrightarrow Y
\tag{MC1}
\]
such that \(V\) has only isolated local complete intersection singularities and has a smooth strict projective crepant resolution. Then
\[
\boxed{
\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y),
}
\tag{MC2}
\]
and
\[
\boxed{
D\in\overline{\operatorname{Mov}}(Y),\quad
\widehat c_2(Y)D=0
\quad\Longrightarrow\quad D\text{ is nef}.
}
\tag{MC3}
\]
The target \(Y\) may have singular curves and nonquotient enhancement points on them. The exceptional point fibers upstairs may have many intersecting primes. Thus this criterion allows divisorial fibers excluded by [the earlier small-resolution-cover criterion](general-canonical-annihilator-selection.md#positivity-through-a-small-resolution-of-a-cover); the strictness hypothesis above is retained from the isolated-LCI theorem being applied.

If \(V\) instead has an arbitrary mixture of isolated LCI points and isolated quotient points, the existing mixed isolated theorem still gives (MC2). Its current equality statement does not give (MC3) in that wider case.

The cover in (MC1), its projectivity, and its smooth crepant resolution are actual hypotheses. An étale-local quotient presentation along the singular curves does not supply them.

## Setup and the original correction

For the direct conormal calculation, let
\[
f:X\longrightarrow Y
\]
be a smooth strict projective crepant resolution, and suppose that \(Y\) is a local complete intersection. Write \(\Gamma\) for the irreducible curves in its singular locus. Let \(G_\Gamma\subset\mathrm{SL}_2\) be the geometric generic transverse group and \(r_\Gamma\) the number of vertices of the geometric exceptional ADE configuration. The intrinsic Cartier Riemann–Roch functional is
\[
c_Y(D)=c_2(X)f^*D
=\widehat c_2(Y)D+
\sum_\Gamma\delta_\Gamma D\Gamma,
\qquad
\delta_\Gamma=r_\Gamma+1-\frac1{|G_\Gamma|}.
\tag{MC4}
\]
This is the [singular-curve comparison](general-canonical-null-selection.md#the-singular-curve-correction). An isolated enhancement point adds no separate linear functional on Cartier divisors, but it can change the exceptional-sheaf calculation upstairs.

For a rational effective movable \(D\), perform the finite relative preparation from [the isolated-LCI theorem](general-nonquotient-cotangent-compensation.md#relative-nef-preparation), and write
\[
L=f^*D=P+N,
\qquad N=N_\sigma(L)\ge0,
\qquad P\text{ is }f\text{-nef}.
\tag{MC5}
\]
Thus \(NC=-PC\le0\) for every curve contracted by \(f\). A horizontal curve in an exceptional surface is not contracted by \(f\), even if its image is contained in \(\operatorname{Sing}Y\).

The supported square form also needs its original hypothesis. The common-endpoint argument for a supported divisor \(A\) gives
\[
NA^2\ge LA^2.
\tag{MC6}
\]
Consequently \((NE_iE_j)\succeq0\) follows when \(D\Gamma=0\) for all original singular curves. Without these equations, one must retain the right side of (MC6). The isolated proof had \(LA^2=0\) automatically.

## The global conormal identity

Embed \(Y\) regularly into a smooth variety \(M\). Put
\[
\mathcal A=I_Y/I_Y^2,
\qquad
\mathcal W=\Omega_M^1|_Y,
\qquad
\Omega_Y^{\mathrm{vir}}=[\mathcal W]-[\mathcal A].
\]
The pulled conormal map \(f^*\mathcal A\to f^*\mathcal W\) is generically injective and hence injective. Let \(\mathcal K\) be its saturation, and set
\[
\mathcal Q=f^*\mathcal W/\mathcal K,
\qquad
\mathcal B=\mathcal Q^{**}=(f^*\Omega_Y^1)^{**},
\qquad
Z_0=[\mathcal B/\mathcal Q]_2\ge0.
\]
Additivity of the Chern character gives the exact global identity
\[
\boxed{
-\operatorname{ch}_2(\mathcal B)
=-f^*\operatorname{ch}_2(\Omega_Y^{\mathrm{vir}})
 +\operatorname{ch}_2(\mathcal K)
 -f^*\operatorname{ch}_2(\mathcal A)-Z_0.
}
\tag{MC7}
\]
This does not require a line flag in \(\mathcal A\). Since \(f_*N=0\), the pullback of every degree-two class on \(Y\) has zero intersection with \(N\). Therefore the initial functional is
\[
I_{\mathcal B}(N):=-\operatorname{ch}_2(\mathcal B)N
=N\bigl(\operatorname{ch}_2(\mathcal K)
 -f^*\operatorname{ch}_2(\mathcal A)-Z_0\bigr).
\tag{MC8}
\]

To express the difference as squares, assume that the conormal bundle has a filtration by subbundles with line quotients \(M_1,\ldots,M_c\) on a neighborhood of the complete locus being considered. Saturate the pulled flag inside \(f^*\mathcal W\). Its rank-one torsion-free quotients \(\mathcal R_j\) satisfy
\[
\mathcal R_j^{**}\simeq f^*M_j\otimes\mathcal O_X(J_j),
\qquad
Z_j=[\mathcal R_j^{**}/\mathcal R_j]_2\ge0.
\]
The divisors \(J_j\) are exceptional, and the codimension-two defects are supported in the exceptional locus. Writing \(Z=\sum_{j=0}^c Z_j\), equation (MC7) becomes
\[
\boxed{
-\operatorname{ch}_2(\mathcal B)
=-f^*\operatorname{ch}_2(\Omega_Y^{\mathrm{vir}})
 +\sum_j f^*c_1(M_j)J_j
 +\frac12\sum_jJ_j^2-Z.
}
\tag{MC9}
\]
In particular,
\[
\boxed{
I_{\mathcal B}(N)
=\sum_j Nf^*c_1(M_j)J_j
 +\frac12\sum_jNJ_j^2-NZ.
}
\tag{MC10}
\]

For an isolated point, the conormal flag can be framed on one small neighborhood. Its \(M_j\) terms then have zero degree on all exceptional curves, and every component of \(Z\) is vertical. Those are precisely the two simplifications used in the isolated proof. A local frame at the generic point of a singular curve cannot be used as a frame around the entire proper curve when computing (MC10). The transition functions contribute the first sum.

A conormal vector bundle need not have a filtration by line subbundles around the whole singular curve. Replacing it by a generic rational flag can introduce additional degeneracy cycles in the smooth locus. Equation (MC7) is the unconditional identity; equation (MC9) states its simpler form under the indicated flag hypothesis. No flag-existence assertion is used in the result (MC2).

## The horizontal defect

Decompose the effective defect cycle as
\[
Z=Z_{\mathrm{vert}}+Z_{\mathrm{hor}},
\]
where the first part maps to finitely many points and every component of the second part dominates a singular curve. Relative nefness gives
\[
-NZ_{\mathrm{vert}}\ge0.
\tag{MC11}
\]
For the horizontal part, the exact expression is instead
\[
-NZ_{\mathrm{hor}}
=PZ_{\mathrm{hor}}-D f_*Z_{\mathrm{hor}}.
\tag{MC12}
\]
Even on the original singular-curve annihilator, this reduces only to \(PZ_{\mathrm{hor}}\). The prepared \(P\) is relatively nef and closed movable, rather than globally nef. A fixed horizontal curve may be in its base locus. Relative nefness supplies no sign for this pairing.

One cannot first make \(P\) globally nef by an absolute flop sequence and then continue using the original conormal flag: an absolute flop need not be over \(Y\), and the endpoint need not carry the original morphism to \(Y\). The full transported sheaf and its costs are needed.

## A uniform transverse curve already has a negative initial coefficient

Here is an exact neighborhood calculation with no enhancement point. Let \(C\) be a smooth projective curve of genus \(g\), and let \(V\) be a rank-two bundle with
\[
\det V\simeq K_C.
\]
The involution \(-1\) on the fibers of \(\operatorname{Tot}_C V\) preserves its nowhere-zero three-form. Set
\[
Y_{\mathrm{loc}}=\operatorname{Tot}_C(V)/\{\pm1\},
\qquad E=\mathbb P_{\mathrm{lines}}(V),
\qquad S=\mathcal O_E(-1).
\]
The crepant resolution is
\[
X_{\mathrm{loc}}=\operatorname{Tot}_E(S^{\otimes2})
\longrightarrow Y_{\mathrm{loc}},
\tag{MC13}
\]
and \(E\) is its zero section. Write \(p:E\to C\), \(\xi=c_1(S^*)\), and \(v=\deg V=2g-2\). With this line convention,
\[
\int_E\xi^2=-v,
\qquad E|_E=-2\xi,
\qquad E^3=-4v=8(1-g).
\tag{MC14}
\]
The ordinary cotangent pullback is locally free here. Its restriction has an exact sequence
\[
0\longrightarrow p^*\Omega_C^1
\longrightarrow\mathcal B|_E
\longrightarrow S^*\otimes p^*V^*
\longrightarrow0.
\tag{MC15}
\]
For example, in a local trivialization of \(V\), the normal frames on the chart with \(x_i\ne0\) are \(x_i\,dx_1,x_i\,dx_2\). Changing the trivialization adds terms proportional to the quadratic fiber coordinates times a base differential; those terms vanish on the zero section. This gives (MC15), including the base twist.

The second Chern character of the two normal factors is \(\xi^2-\xi p^*c_1(V)\); the base line has zero square. Consequently
\[
\operatorname{ch}_2(\mathcal B)E=-2v,
\qquad
\boxed{-\operatorname{ch}_2(\mathcal B)E=2v=4(g-1).}
\tag{MC16}
\]
For \(C=\mathbb P^1\) and \(V=\mathcal O(-1)^{\oplus2}\), this is \(-4\), whereas \(E^3=8\), \(-E\) is relatively ample, and the one-by-one supported square form of \(N=nE\) is positive for \(n>0\).

The same calculation can be read directly from (MC9). The quotient cone embeds into \(\operatorname{Tot}_C(\operatorname{Sym}^2V)\); its determinant equation has conormal line
\[
M=(\det V)^{-2}.
\]
Here \(J=E\), \(Z=0\), and the virtual degree-two class is pulled from the base and vanishes. The two nonzero contributions are
\[
Ef^*c_1(M)E=4v,
\qquad \frac12E^3=-2v.
\]
For a rational base, the first is \(-8\) and the second is \(4\). Thus the failure is present before any horizontal defect is added.

Determinant normalization does not fix this sign. The normalized rank-three expression has
\[
\left(-\operatorname{ch}_2(\mathcal B)
 +\frac16c_1(\mathcal B)^2\right)E
=\frac43v=\frac83(g-1).
\tag{MC17}
\]
This is still negative for \(g=0\). The logarithmic and universal-cluster lattices used elsewhere are different sheaves and have different initial coefficients.

The ambient threefold in (MC13) is nonproper; only intersections with the proper exceptional surface were used. The calculation does not construct an actual compact movable divisor with negative part \(nE\), and it is not a counterexample to movable orbifold Chern positivity or deformation finiteness. It disproves the proposed deduction of the initial sign from the local conormal flag, relative anti-nefness, and the supported square form alone.

## The full transported identity

For a global LCI \(Y\), ordinary Riemann–Roch and \(Rf_*\mathcal O_X=\mathcal O_Y\) identify the virtual second-Chern linear functional with \(c_Y\). Since \(K_Y\sim0\),
\[
-\operatorname{ch}_2(\Omega_Y^{\mathrm{vir}})D=c_Y(D).
\tag{MC18}
\]
Pairing (MC9) with \(L=f^*D\) kills the base-twist terms by \(f_*J_j=0\). Define the generic coefficients \(q_\Gamma\) by
\[
f_*\left(\frac12\sum_jJ_j^2-Z\right)
=\sum_\Gamma q_\Gamma[\Gamma].
\]
They are independent of an admissible local presentation because the left side is the difference of the intrinsic classes in (MC7). Equations (MC4), (MC9) and (MC18) give
\[
-\operatorname{ch}_2(\mathcal B)L
=c_Y(D)+\sum_\Gamma q_\Gamma D\Gamma
=\widehat c_2(Y)D+\sum_\Gamma\kappa_\Gamma D\Gamma,
\quad
\kappa_\Gamma=\delta_\Gamma+q_\Gamma.
\tag{MC19}
\]
These numbers can equally be defined on a generic transverse surface, without a global line flag. The [exact Du Val surface comparison](general-forced-escape-compensation.md#why-the-asymptotic-tower-pays-the-initial-defect) expresses \(\kappa_\Gamma\) as the width, height, and finite-character charge of this particular cotangent lattice; in particular it is nonnegative.

Transport \(\mathcal B\) through the finite absolute \(P\)-directed smooth-flop history to the common full-exceptional endpoint \(g:X_r\to T\), with \(P_r=g^*\beta\). Let \(Q\ge0\) be the complete smooth transport cost, and let
\[
R=-\operatorname{ch}_2(\mathcal B_r)P_r
-\widehat c_2(T)\beta\ge0
\]
be the final Du Val surface charge. The exact identity is
\[
\boxed{
\widehat c_2(Y)D+\sum_\Gamma\kappa_\Gamma D\Gamma
=I_{\mathcal B}(N)+Q+R+\widehat c_2(T)\beta.
}
\tag{MC20}
\]
Equivalently, with the endpoint intrinsic functional restored,
\[
\begin{aligned}
c_Y(D)
={}&I_{\mathcal B}(N)+Q+R+c_T(\beta)\\
&-\sum_{C\subset\operatorname{Sing}T}\delta_C\,\beta C
-\sum_{\Gamma\subset\operatorname{Sing}Y}q_\Gamma\,D\Gamma.
\end{aligned}
\tag{MC21}
\]
Neither the original nor the endpoint curve correction has been discarded. On the original annihilator, (MC20) still requires the missing sign of (MC10); the negative local coefficient (MC16) explains why the isolated proof does not establish that sign.

## A generic \(A_r\) coefficient

The generic transverse calculation can be made explicit for every \(A_r\) curve at once. Put \(d=r+1\) and \(k=\lfloor d/2\rfloor\). On the minimal resolution of
\[
xy=z^d,
\]
number the chain \(E_1,\ldots,E_r\) so that
\[
\operatorname{ord}_{E_i}(x)=i,
\qquad \operatorname{ord}_{E_i}(y)=d-i,
\qquad \operatorname{ord}_{E_i}(z)=1.
\]
The saturated conormal divisor is the Jacobian divisor
\[
J=\sum_{i=1}^r\min(i,d-i)E_i.
\tag{MC22}
\]
In particular it is not the reduced exceptional divisor once \(r\ge3\).

The chain intersection matrix gives
\[
J^2=-2k.
\tag{MC23}
\]
After this divisorial factor is removed, the residual Jacobian ideal is the unit ideal in every chart when \(d\) is even. When \(d=2k+1\), it is \((u,v)\) at the single central crossing and is the unit ideal elsewhere. Indeed, in that crossing chart,
\[
x=u^{k+1}v^k,
\quad y=u^kv^{k+1},
\quad z=uv,
\]
and the three gradient entries, after division by \(u^kv^k\), generate \((u,v)\). The torsion-free quotient therefore has double-dual defect of length one there. The threefold version is one horizontal curve over the generic base. Thus
\[
q_\Gamma=-\left\lceil\frac d2\right\rceil,
\qquad
\boxed{\kappa_\Gamma=k-\frac1d.}
\tag{MC24}
\]
The invariant coefficients also apply with diagram monodromy: they were computed after a geometric generic base change and the Jacobian divisor and central defect are invariant under the diagram involution.

For the determinant-normalized symmetric tower, the rank-three normalized expression is
\[
-\operatorname{ch}_2(\mathcal B)+\frac16c_1(\mathcal B)^2.
\]
Its bulk residual coefficient is
\[
\boxed{\kappa_\Gamma^{\mathrm{norm}}
=\frac23\left\lfloor\frac{r+1}{2}\right\rfloor
-\frac1{r+1}.}
\tag{MC25}
\]
For \(A_1\), equations (MC19) and (MC25) give respectively
\[
-\operatorname{ch}_2(\mathcal B)L
=\widehat c_2(Y)D+\frac12D\Gamma,
\]
\[
\left(-\operatorname{ch}_2(\mathcal B)+\frac16c_1(\mathcal B)^2\right)L
=\widehat c_2(Y)D+\frac16D\Gamma.
\]
The original intrinsic coefficient is \(\delta_\Gamma=3/2\). These three functionals must not be identified with one another.

## Proof of the finite-cover extension

Return to the hypotheses of (MC1). Finite pullback preserves movable rational Cartier divisors because the inverse image of a codimension-at-least-two base locus still has codimension at least two. Continuity gives
\[
\pi^*\overline{\operatorname{Mov}}(Y)
\subseteq\overline{\operatorname{Mov}}(V).
\tag{MC26}
\]
The orbifold projection formula is
\[
\widehat c_2(V)\pi^*D
=(\deg\pi)\widehat c_2(Y)D.
\tag{MC27}
\]
This is [Graf–Kirschner, *Finite quotients of three-dimensional complex tori*, Proposition 5.6, formula (5.6.1)](https://arxiv.org/pdf/1701.04749#page=10). Its hypotheses are finite quasi-étale morphisms of normal compact klt spaces; a smooth finite cover is not required.

The singularities of \(V\) are isolated, so
\[
\widehat c_2(V)\pi^*D=c_V(\pi^*D).
\]
Apply [the isolated-LCI theorem](general-nonquotient-cotangent-compensation.md#result) upstairs. It makes this quantity nonnegative and, when it is zero, makes \(\pi^*D\) nef. A finite surjective pullback detects nefness: for every curve \(C\subset Y\), a component \(C'\subset\pi^{-1}(C)\) mapping onto it has
\[
(\pi^*D)C'=\deg(C'\to C)\,DC.
\]
This proves (MC2) and (MC3), including real boundary classes. The mixed isolated LCI/quotient positivity theorem proves the stated wider positivity variant by the same argument.

If \(Y\) has a smooth projective crepant resolution, (MC4) supplies the exact intrinsic corollary
\[
\boxed{
c_Y(D)\ge\sum_\Gamma\delta_\Gamma D\Gamma.
}
\tag{MC28}
\]
In particular, on the original singular-curve annihilator,
\[
c_Y(D)\ge0,
\qquad c_Y(D)=0\Longrightarrow D\text{ is nef}
\]
in the pure isolated-LCI-cover case. No intrinsic positivity is claimed outside that annihilator when some \(D\Gamma\) is negative.

The proof keeps the actual class. Rationality and bigness are preserved by finite pullback. Every specified null-curve equation is preserved by the displayed curve projection formula, and descent returns the same \(D\). No rational perturbation inside a constrained boundary face is required.

## The stack and deformation boundary

Let \(U\subset Y\) be the quotient-singularity locus. Its canonical stack is smooth and provides the universal-cluster tower used in [quotient compensation](general-canonical-escape-cost.md). If \(Y\setminus U\) contains a nonquotient point, there is no smooth Deligne–Mumford stack with coarse space all of \(Y\) and the same canonical-stack structure. The equivalence between tame quotient singularities and smooth canonical stacks is recalled in [Geraschenko–Satriano, *A “bottom up” characterization of smooth Deligne–Mumford stacks*, §1](https://arxiv.org/pdf/1503.05478#page=2).

Nor can the two towers used for disjoint isolated fibers simply be glued at an enhancement point on a singular curve. The ordinary determinant-normalized lattice and the universal-cluster lattice already differ at the generic points of curve exceptional divisors. Their disagreement reaches the overlap in codimension one. Agreement on the complement of the entire exceptional divisor is insufficient for gluing them as the same reflexive sheaf on that overlap.

The finite cover (MC1) is one precise way around this problem. It is stronger than specifying local covers. Existence of a maximal quasi-étale cover does not say that all local stabilizers are removed or that the remaining singularities are isolated LCI. Moreover, smooth projective crepant resolution does not ascend under arbitrary quasi-étale covers; [the explicit local cover obstruction](general-quasietale-cotangent-fiber.md#failure-of-crepant-resolution-ascent) prevents that inference. Normalizing the pullback of a resolution can introduce divisorial ramification over its exceptional set.

There is also a conditional deformation consequence. Apply the [simultaneous-source transport theorem](general-exceptional-deformation-compensation.md) when its hypotheses hold: the actual projective crepant morphism deforms with a smooth source, each original curve exceptional prime has \(H^1(E,\mathcal O_E)=0\), and the class annihilates every original singular curve. If a very general target in that complete source deformation has a cover of the pure isolated-LCI type in (MC1), then (MC2) specializes as intrinsic positivity, and (MC3) descends as nefness in the equality case by that theorem. The movable class, its Chern pairing, and all marked null equations are transported by the stated source theorem. This is an endpoint criterion, not an existence theorem for such a deformation or cover.

The remaining direct task is a global sheaf construction or comparison which controls both
\[
\sum_jNf^*c_1(M_j)J_j
\quad\text{and}\quad
-NZ_{\mathrm{hor}}
\]
while retaining (MC20), or which replaces their combined initial contribution by a quantity of lower asymptotic order than the bulk Chern coefficient. Relative nef preparation and a saturated conormal flag alone do not supply this step.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [local-stack compensation theorem](general-stack-conormal-compensation.md) removes the global-cover and crepant-upstairs requirements for positivity. Étale-local finite quasi-étale covers that are smooth away from isolated LCI points suffice. The auxiliary resolution is allowed to be noncrepant; point-fiber conormal squares are nonnegative even in the presence of curve-image components, and horizontal pushforward corrections have quadratic growth. This is a new actual extension of the cotangent tower, so it does not contradict the negative ordinary coarse initial coefficient calculated here. The stronger equality-to-nef conclusion under this note's original global-cover assumptions is retained. In the new mixed local-cover sector, equality only forces the stated nef square-zero restrictions on point fibers.
