# Cotangent compensation at isolated complete intersections and quotients

Date: 2026-10-27. Status: a derived nonquotient extension of movable Chern positivity and real equality-to-nef for canonical threefolds whose singular points are isolated local complete intersections and which admit a smooth strict projective crepant resolution. Positivity also holds when arbitrary isolated quotient points are present, by gluing the normalized cotangent tower at the complete intersection fibers to the covariant pullback tower at the quotient fibers. A determinant-normalized rank-ten certificate handles the scalar \(\frac13(1,1,1)\) subcase without asymptotics. A saturated conormal flag gives the complete intersection initial sign after a relative nef preparation; no noncommutative crepant resolution is needed. The proof includes arbitrarily many intersecting exceptional primes over each point. These deductions await independent mathematical review. Other non-complete-intersection nonquotient point germs and nonquotient enhancement points on a singular curve remain outside the theorem.

## Result

Let \(Y\) be a projective canonical threefold with \(K_Y\sim0\), with isolated local complete intersection singularities, and with a smooth strict projective crepant resolution. Define the intrinsic functional using any such resolution:
\[
c_Y(D)=c_2(X)f^*D.
\tag{NC1}
\]
The initial singularities are isolated, so this is also the orbifold second-Chern functional \(\widehat c_2(Y)D\). Then
\[
\boxed{
c_Y(D)\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y),
}
\tag{NC2}
\]
and
\[
\boxed{
D\in\overline{\operatorname{Mov}}(Y),\quad c_Y(D)=0
\quad\Longrightarrow\quad D\text{ is nef}.
}
\tag{NC3}
\]
The class in (NC3) is real; neither its rationality nor its effectivity is assumed. Additional original curve-annihilator equations can be retained throughout.

The exceptional fiber need not be irreducible, normal, or a disjoint union of surfaces. This differs from the [single-prime point-fiber certificate](general-single-fiber-chern-selection.md): it uses the local complete intersection presentation of the target, not a classification of the exceptional surfaces.

The [isolated quotient extension](#the-isolated-quotient-extension) below permits additional arbitrary isolated quotient points in the positivity statement (NC2). In the equality limit it eliminates the fixed part over every complete intersection point, but it does not eliminate the remaining quotient fibers or assert (NC3) for that mixed class. The [mixed scalar construction](#a-mixed-scalar-quotient-extension) supplies a finite-rank version when every added quotient point is \(\frac13(1,1,1)\).

For a rational effective movable \(D\), the proof chooses a smooth crepant model \(f:X\to Y\) on which the positive part of \(L=f^*D\) is already nef over \(Y\):
\[
L=P+N,\qquad N=N_\sigma(L),\qquad P\text{ is }f\text{-nef}.
\tag{NC4}
\]
On that model the actual rank-three reflexive sheaf
\[
\mathcal B=(f^*\Omega_Y^1)^{**}
\tag{NC5}
\]
has the initial sign
\[
\boxed{
-\operatorname{ch}_2(\mathcal B)N\ge0,
\qquad
N\ne0\Longrightarrow-\operatorname{ch}_2(\mathcal B)N>0.
}
\tag{NC6}
\]
This replaces the missing subquartic estimate by a strict sign at rank three. The model is allowed to depend on \(D\); only finitely many models are needed over the fixed \(Y\), which is enough for the real limiting argument.

## Relative nef preparation

A rational effective movable class on \(Y\) has pullback with rational negative part and rational closed movable positive part, by the [existing rational decomposition argument](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class). For a fixed crepant resolution \(f_0:X_0\to Y\), that positive part belongs to the closed relative movable cone.

[Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Example 1.3(1), Theorem 2.3, Proposition 2.4 and Theorem 2.5](https://arxiv.org/pdf/alg-geom/9701006#page=7) give the needed relative facts. Since \(f_0\) is birational, every relative class is big and relatively effective. A relative movable class reaches a relative nef model by flops; over a fixed threefold target there are only finitely many marked minimal models, and their relative nef cones are rational polyhedral.

All these models remain smooth by the same smooth threefold flop theorem used in the existing compensation argument. They are projective over the projective \(Y\). Thus there is a fixed finite list
\[
f_\alpha:X_\alpha\to Y
\tag{NC7}
\]
such that, for every rational class under consideration, one can choose \(\alpha\) with (NC4).

The preparation is over \(Y\). Every preparatory center is \(L\)-trivial, the total class remains the pullback of the same \(D\), and the intrinsic pairing (NC1) is unchanged. The \(\sigma\)-decomposition transforms through these small modifications. After preparation, every curve \(C\) in a fiber over a singular point satisfies
\[
NC=-PC\le0.
\tag{NC8}
\]
This sign is the reason for preparing the resolution before evaluating the cotangent lattice.

## The supported square form

Let \(E=\bigcup_iE_i\) be the full reduced divisorial exceptional locus on a prepared model. The square form of the actual \(N\) is positive semidefinite on its full span:
\[
\boxed{M_N=(NE_iE_j)_{ij}\succeq0.}
\tag{NC9}
\]
The [actual-weight argument](general-mixed-initial-invariant.md#what-exactness-adds-to-the-weights) proves this for the fixed support. The [full-exceptional endpoint refinement](general-forced-escape-compensation.md#a-full-exceptional-endpoint) extends the same argument to all original exceptional primes: add the auxiliary \(E\) to \(L\), which leaves \(P\) unchanged and makes the exact negative part \(N+E\), then contract all of \(E\) at the common endpoint.

Explicitly, for any supported integral divisor \(A\), apply smooth reflexive transport to \(\mathcal O_X\oplus\mathcal O_X(A)\). At the common endpoint its discriminant pairs nonnegatively with \(P_r\), because the transverse exceptional lattice is negative definite. Since \(LA^2=0\), the initial inequality is \(NA^2\ge0\). Rational approximation gives (NC9) for all real supported \(A\). This argument uses no smoothness or normality of an \(E_i\).

The form remains positive semidefinite under coefficientwise limits of actual negative parts on one fixed model.

## The saturated conormal flag

Fix one singular point \(y\), and work over a sufficiently small algebraic neighborhood containing no other singular point. A local complete intersection presentation supplies
\[
0\longrightarrow\mathcal O_Y^c
\xrightarrow{A}
\mathcal O_Y^{c+3}
\longrightarrow\Omega_Y^1
\longrightarrow0.
\tag{NC10}
\]
The conormal basis is independent at every smooth point of this neighborhood. Pulling its matrix to \(X\) remains generically injective and hence injective. Let \(\mathcal K\) be the saturation of its image in \(\mathcal O_X^{c+3}\), and put
\[
\mathcal Q=\mathcal O_X^{c+3}/\mathcal K.
\]
Then \(\mathcal Q\) is torsion-free, \(\mathcal Q\) is the ordinary pullback of \(\Omega_Y^1\) modulo its torsion, and
\[
\mathcal Q^{**}=\mathcal B.
\]

For \(0\le j\le c\), let \(\mathcal K_j\) be the saturation in \(\mathcal O_X^{c+3}\) of the first \(j\) pulled-back conormal basis vectors. The resulting filtration has \(\mathcal K_0=0\), \(\mathcal K_c=\mathcal K\), and rank-one torsion-free quotients
\[
\mathcal R_j=\mathcal K_j/\mathcal K_{j-1}.
\]
On the smooth threefold,
\[
\mathcal R_j^{**}\simeq\mathcal O_X(J_j),
\qquad
Z_j=[\mathcal R_j^{**}/\mathcal R_j]_2\ge0.
\tag{NC11}
\]
The line divisor \(J_j\) is supported on the exceptional primes over \(y\), using the canonical framing given by the conormal basis off that fiber. The same basis shows that every \(Z_j\) is supported over \(y\). Also
\[
Z_0=[\mathcal B/\mathcal Q]_2\ge0
\tag{NC12}
\]
is a curve cycle supported over \(y\). Isolated defects do not affect these codimension-two cycles.

Additivity of the second Chern character gives the exact local identity
\[
\begin{aligned}
\operatorname{ch}_2(\mathcal K)
&=\frac12\sum_{j=1}^cJ_j^2-\sum_{j=1}^c Z_j,\\
-\operatorname{ch}_2(\mathcal B)
&=\boxed{\frac12\sum_{j=1}^cJ_j^2-\sum_{j=0}^cZ_j.}
\end{aligned}
\tag{NC13}
\]
These are identities for pairing with proper cycles in the exceptional fiber. They do not require that the conormal flag extend as a globally free presentation on all of \(Y\).

Pairing (NC13) with the part of \(N\) over \(y\), every square has nonnegative degree by (NC9), and every negative curve term has nonnegative degree by (NC8). Summing over the isolated points proves the nonnegative part of (NC6).

This is the point where the local complete intersection hypothesis is used. For a general presentation with redundant relations, one can choose a generic independent subcollection, but its saturation flag may acquire defects on curves in the smooth locus. Those curves are not confined to a fiber, so (NC8) does not control their \(N\)-degrees. A generic relation flag is therefore not an arbitrary-singularity extension of the proof.

## The determinant detects every point divisor

The individual \(J_j\) need not be effective. Their sum is:
\[
J_y=\sum_{j=1}^cJ_j=\operatorname{div}\det
(\mathcal O_X^c\longrightarrow\mathcal K)\ge0.
\tag{NC14}
\]
At the generic point of an exceptional prime, use the discrete valuation ring and Smith normal form. Its coefficient in \(J_y\) is the minimum valuation of the maximal minors of the pulled-back conormal matrix. All those minors vanish at the singular point \(y\). Every divisorial valuation centered at \(y\) therefore has strictly positive value on their ideal. Consequently
\[
\boxed{\operatorname{Supp}J_y
=\{\text{all exceptional primes over }y\}.}
\tag{NC15}
\]
The global \(J=\sum_yJ_y\) has positive coefficient on every exceptional prime, and \(\det\mathcal B\simeq\mathcal O_X(-J)\) numerically along the exceptional locus.

## A positive cube for an anti-nef point cycle

For a fixed \(f:X\to Y\), consider
\[
\mathcal C_f=
\left\{
F=\sum_i a_iE_i:\ a_i\ge0,\ -F\text{ is }f\text{-nef}
\right\}.
\tag{NC16}
\]
Its defining cone is rational polyhedral by the relative nef statement above. Every nonzero \(F\in\mathcal C_f\) satisfies
\[
\boxed{F^3>0.}
\tag{NC17}
\]

For rational \(F\), relative basepoint-freeness makes \(\mathcal O_X(-mF)\) generated over \(Y\) for some divisible \(m\): the divisor is relatively nef and, because \(f\) is birational, relatively big. The ideal
\[
I=f_*\mathcal O_X(-mF)\subset\mathcal O_Y
\]
is primary to the maximal ideal at every point over which \(F\) is nonzero. It contains a sufficiently large power of that maximal ideal, whereas a unit has zero value at the positive exceptional coefficients.

Factor \(f\) through the normalization of the blow-up of \(I\):
\[
X\xrightarrow{h}Z\longrightarrow Y,\qquad
mF=h^*A.
\]
Here \(A\ge0\) is a nonzero effective Cartier exceptional divisor and \(-A\) is relatively ample. Write \(A=\sum b_kA_k\). Each \(A_k\) is a proper surface over a point, so
\[
A^3=\sum_kb_k\bigl((-A)|_{A_k}\bigr)^2>0.
\]
Projection formula proves \(F^3>0\).

For real \(F\), express it as a nonnegative combination of rational generators of \(\mathcal C_f\). The mixed triples of any three members of this cone are nonnegative: expand the first as an effective sum of \(E_i\), then restrict the negatives of the other two to a resolution of each integral proper surface \(E_i\), where they are nef. At least one rational generator occurs with positive coefficient, and its positive cube contributes to \(F^3\). This proves (NC17), including nonnormal exceptional primes. The same argument is recorded with the relative extraction discussion in [the extraction-compensation note](general-crepant-extraction-compensation.md).

## Strictness of the initial sign

The following argument also applies to limits of actual coefficients on a fixed prepared model. Let \(0\ne F\in\mathcal C_f\), and suppose that \(M_F=(FE_iE_j)\) is positive semidefinite. Put
\[
b_i=F^2E_i\ge0.
\]
The sign follows by restricting the nef divisor \(-F\) to a resolution of \(E_i\). By (NC17),
\[
F^3=\sum_i a_i b_i>0.
\]
Since \(J\) has positive coefficient on every \(E_i\),
\[
F^2J>0.
\]
Cauchy–Schwarz for the positive-semidefinite bilinear form \(F\cdot(-)\cdot(-)\) now gives
\[
(F^2J)^2\le F^3\cdot FJ^2,
\qquad\text{hence }FJ^2>0.
\tag{NC18}
\]
If the total number of local conormal flag terms is \(q\), then the same positive-semidefinite form gives
\[
\sum_{y,j}FJ_{y,j}^2\ge\frac1qFJ^2>0.
\]
The curve terms in (NC13) have favorable sign for every \(F\in\mathcal C_f\). Thus the fixed linear functional
\[
\ell_f(F):=-\operatorname{ch}_2(\mathcal B)F
\]
satisfies
\[
\boxed{
F\in\mathcal C_f,\ M_F\succeq0,\ F\ne0
\quad\Longrightarrow\quad \ell_f(F)>0.
}
\tag{NC19}
\]
In particular this proves the strict part of (NC6). It is stronger than strictness only for an actual nonzero \(N_\sigma\), because its hypotheses are closed under the coefficient limits used below.

## Completing the rational comparison

Away from the full exceptional divisor, \(\mathcal B\) and \(\Omega_X^1\) agree by reflexive uniqueness. Any additional small exceptional curves have codimension two and cause no ambiguity in this assertion. The difference of their second-character cycles is supported on \(E\). Since \(L=f^*D\) is null there,
\[
-\operatorname{ch}_2(\mathcal B)L=c_2(X)L=c_Y(D).
\tag{NC20}
\]

Follow the finite absolute \(P\)-directed smooth-flop history from the prepared model and use the full-exceptional endpoint
\[
X\dashrightarrow X_r\xrightarrow{g}T,\qquad P_r=g^*\beta.
\]
Transport \(\mathcal B\) by reflexive extension. Its final pushforward is \(\Omega_T^{[1]}\), and its determinant is \(g\)-exceptional. The [general smooth reflexive transport theorem](general-reflexive-flop-compensation.md#result) gives nonnegative total cost \(Q\). The [exact Du Val surface charge](general-canonical-escape-cost.md#a-nonnegative-charge-on-a-du-val-surface-resolution) gives
\[
R=-\operatorname{ch}_2(\mathcal B_r)P_r
-\widehat c_2(T)\beta\ge0.
\]
Therefore
\[
\boxed{
c_Y(D)=\ell_f(N)+Q+R+\widehat c_2(T)\beta
\ge\ell_f(N)\ge0.
}
\tag{NC21}
\]
Every term on the displayed right side is nonnegative. The final canonical target may have singular curves and isolated nonquotient points; its singular-curve correction is retained through the surface charge.

If \(c_Y(D)=0\), (NC19) forces \(N=0\). The original total pullback on the prepared model is consequently closed movable and has zero smooth Chern pairing. The [smooth movable Chern-zero theorem](general-exceptional-selection.md#the-real-null-case) makes it nef. Nefness descends to the original \(D\). This proves the rational equality statement without asserting vanishing of a limiting symmetric-power charge.

## Passing to a real class

Linearity and ambient rational approximation first extend (NC2) to the whole closed movable cone. Now let \(D\) be a real closed movable class with \(c_Y(D)=0\), and choose rational effective movable \(D_\nu\to D\). Prepare each pullback over \(Y\). Finiteness in (NC7) allows a subsequence with one fixed model \(f:X\to Y\):
\[
f^*D_\nu=P_\nu+N_\nu,
\qquad P_\nu\text{ is }f\text{-nef}.
\tag{NC22}
\]
The exceptional coefficients of \(N_\nu\) are bounded. Indeed, for an ample divisor \(H\) on this fixed \(X\),
\[
0\le H^2N_\nu
=H^2f^*D_\nu-H^2P_\nu
\le H^2f^*D_\nu,
\]
and every \(H^2E_i\) is positive. Pass to a further subsequence with \(N_\nu\to F\ge0\).

Then \(F\in\mathcal C_f\), because
\[
-F\equiv_Y\lim_\nu P_\nu
\]
is relatively nef. Also \(M_F\succeq0\) by (NC9) and continuity. The same fixed cotangent sheaf defines \(\ell_f\) for every member of this subsequence. Equation (NC21) gives
\[
0\le\ell_f(N_\nu)\le c_Y(D_\nu)\longrightarrow0.
\]
Thus \(\ell_f(F)=0\), and (NC19) forces \(F=0\). Consequently
\[
f^*D=\lim_\nu P_\nu\in\overline{\operatorname{Mov}}(X),
\qquad c_2(X)f^*D=0.
\tag{NC23}
\]
The smooth movable Chern-zero theorem makes \(f^*D\) nef, and nefness descends to \(D\). This proves (NC3).

No continuity of \(N_\sigma\) at the boundary was used. The limit \(F\) was only required to be effective, relatively anti-nef, and to retain the closed supported-square inequality. The fixed local cotangent certificate controls all such limits.

## A mixed scalar quotient extension

Now assume that every singular point of \(Y\) is either an isolated local complete intersection or an isolated scalar quotient \(\frac13(1,1,1)\). Retain the projectivity, trivial Cartier canonical divisor and smooth strict projective crepant resolution hypotheses. Then
\[
\boxed{
c_Y(D)=\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).
}
\tag{NC24}
\]

Use the same finite relative preparation and the same ordinary rank-three cotangent pullback \(\mathcal B\). Define a rank-ten reflexive sheaf
\[
\mathcal W=
\left(\operatorname{Sym}^3\mathcal B\otimes
(\det\mathcal B)^{-1}\right)^{**}.
\tag{NC25}
\]
Its determinant is trivial. The splitting principle, applied away from the finite nonfree locus and hence in codimension two, gives
\[
c_1(\mathcal W)=0,
\qquad
\operatorname{ch}_2(\mathcal W)
=15\operatorname{ch}_2(\mathcal B)
-\frac52c_1(\mathcal B)^2.
\tag{NC26}
\]

The scalar fiber has an exact local model
\[
f:\operatorname{Tot}_{\mathbb P^2}\mathcal O(-3)
\longrightarrow\mathbb A^3/\mu_3,
\qquad p:\operatorname{Tot}\mathcal O(-3)\longrightarrow\mathbb P^2.
\]
It is unchanged by the relative nef preparation: its relative cone has one ray, whose contraction is divisorial, so there is no relative flop. Any smooth projective crepant model of this germ is isomorphic to this model, since crepant minimal models are connected by relative flops.

On the entire total space, not only on its zero section,
\[
\mathcal B\simeq p^*\mathcal O(2)\otimes\mathbb C^3,
\qquad
\det\mathcal B\simeq\mathcal O(-2E),
\qquad
\mathcal W\simeq\mathcal O^{\oplus10}.
\tag{NC27}
\]
For completeness, on the chart \(x_i\ne0\) of the projective base use the frame \(b_j^{(i)}=x_i^2dx_j\). It is a frame of the ordinary torsion-free pullback, since
\[
b_i^{(i)}=\frac13d(x_i^3),
\qquad
b_j^{(i)}=d(x_i^2x_j)
-\frac23\frac{x_j}{x_i}d(x_i^3).
\]
The transition matrix from chart \(i\) to chart \(k\) is \((x_k/x_i)^2I_3\), with no fiber-coordinate dependence. Cubic symmetry and the inverse determinant cancel this scalar matrix identically. The [full neighborhood calculation](general-nonquotient-kernel-obstruction.md#the-full-neighborhood-of-the-scalar-quotient) also verifies that, after choosing the invariant volume form, this trivialization agrees on the punctured germ with \(f^*\operatorname{Sym}^{[3]}\Omega_Y^1\). Consequently
\[
-\operatorname{ch}_2(\mathcal W)E=0
\tag{NC28}
\]
for every original scalar exceptional plane.

Write \(N_y\) for the part of \(N\) over an isolated point \(y\). Distinct point fibers are disjoint. At a complete intersection point let \(J_y\) be (NC14), and let \(\ell_y\) be the restriction of the rank-three initial functional. Equations (NC26)–(NC28) give the exact initial identity
\[
\begin{aligned}
I_f(N)&:=-\operatorname{ch}_2(\mathcal W)N\\
&=\sum_{y\ \mathrm{LCI}}
\left(15\ell_y(N_y)+\frac52N_yJ_y^2\right)\ge0.
\end{aligned}
\tag{NC29}
\]
Every displayed summand is nonnegative by (NC9), (NC13) and relative nefness. It is strictly positive whenever \(N_y\ne0\), by (NC19). The same assertion holds for a coefficient limit \(F\) satisfying the closed hypotheses in that lemma.

The determinant correction has zero pairing with \(L=f^*D\), so the bulk identity is
\[
-\operatorname{ch}_2(\mathcal W)L=15c_Y(D).
\tag{NC30}
\]
Transport \(\mathcal W\) through the same absolute smooth-flop history and full-exceptional endpoint. Its final reflexive pushforward is
\(\operatorname{Sym}^{[3]}\Omega_T^{[1]}\otimes\omega_T^{-1}\).
Here \(\omega_T\simeq\mathcal O_T\), and its orbifold second Chern character is \(-15\widehat c_2(T)\). Smooth reflexive transport and the exact Du Val surface charge therefore give
\[
\boxed{
15c_Y(D)
=I_f(N)+Q_{\mathcal W}+R_{\mathcal W}
+15\widehat c_2(T)\beta
\ge I_f(N)\ge0.
}
\tag{NC31}
\]
All four terms on the right are nonnegative. Rational approximation proves (NC24).

There is a useful equality reduction for real classes, even though it does not prove nefness in the mixed case. If \(c_Y(D)=0\), choose rational effective movable approximants and one prepared model along a subsequence exactly as in (NC22). Every coefficient limit \(N_\nu\to F\) satisfies
\[
I_f(F)=0,
\qquad
\boxed{F_y=0\text{ for every complete intersection point }y.}
\tag{NC32}
\]
Thus a nonzero limiting fixed part must be supported entirely on the original scalar planes. The rank-ten initial charge is identically zero on those planes; equation (NC32) supplies no additional strictness there. When no scalar point is present, the argument returns the full real equality-to-nef theorem (NC3).

## The isolated quotient extension

The scalar restriction can be removed from the positivity theorem. Suppose the isolated singular points of \(Y\) are partitioned into local complete intersection points \(S_{\mathrm L}\) and quotient points \(S_{\mathrm Q}\). The latter may have arbitrary finite local groups. Then
\[
\boxed{
c_Y(D)=\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).
}
\tag{NC33}
\]
As before, projectivity, \(K_Y\sim0\) and a smooth strict projective crepant resolution are assumed.

Prepare \(f:X\to Y\) so that the actual \(P\) is \(f\)-nef, and let \(\mathcal B=(f^*\Omega_Y^1)^{**}\). For \(m\) divisible by three, put
\[
\begin{aligned}
\mathcal A_m
&=\left(\operatorname{Sym}^m\mathcal B
\otimes(\det\mathcal B)^{-m/3}\right)^{**},\\
\mathcal C_m
&=\left(f^*\operatorname{Sym}^{[m]}\Omega_Y^{[1]}\right)^{**},\\
r_m&=\binom{m+2}{2},\qquad a_m=\binom{m+3}{4}.
\end{aligned}
\tag{NC34}
\]
These two constructions use different orders of symmetric power and reflexive pullback. They will only be identified away from the exceptional fibers, where both operations are ordinary vector-bundle operations.

Consider the algebraic open cover
\[
U_{\mathrm L}=X\setminus f^{-1}(S_{\mathrm Q}),
\qquad
U_{\mathrm Q}=X\setminus f^{-1}(S_{\mathrm L}).
\]
Their intersection is \(f^{-1}(Y_{\mathrm{reg}})\). A fixed trivialization of \(\omega_Y\) identifies \(\mathcal A_m\) and \(\mathcal C_m\) there with \(\operatorname{Sym}^m\Omega_{Y_{\mathrm{reg}}}^1\). Glue \(\mathcal A_m|_{U_{\mathrm L}}\) and \(\mathcal C_m|_{U_{\mathrm Q}}\) by this identification to obtain an actual coherent reflexive sheaf \(\mathcal H_m\) on \(X\). Reflexivity is local, so the gluing preserves it. No extension over a common singular fiber is required: the two types of point fibers are disjoint closed sets.

The normalized symmetric-power identity is
\[
c_1(\mathcal A_m)=0,
\qquad
\operatorname{ch}_2(\mathcal A_m)
=a_m\left(\operatorname{ch}_2(\mathcal B)
-\frac16c_1(\mathcal B)^2\right).
\tag{NC35}
\]
For example, (NC26) is its case \(m=3\). Define the fixed linear functional on exceptional divisors
\[
\Gamma_f(F)
=\sum_{y\in S_{\mathrm L}}
\left(\ell_y(F_y)+\frac16F_yJ_y^2\right).
\tag{NC36}
\]
For every actual prepared negative part, or every coefficient limit satisfying the closed hypotheses of (NC19), it is nonnegative, and it vanishes only if the complete intersection part is zero.

At each quotient point, the representation \(\operatorname{Sym}^m\mathbb C^3\) decomposes into a fixed finite set of irreducible representations, with total multiplicity at most \(r_m\). Hence \(\mathcal C_m\), locally over that point, is a direct sum of fixed reflexive pullbacks of the covariant modules with total multiplicity \(O(r_m)\). Additivity of \(\operatorname{ch}_2\) gives the [isolated-source bound on any resolution](general-forced-escape-compensation.md#an-isolated-source-variant-on-any-resolution). Combining that bound with (NC35), for each fixed \(F\) gives
\[
\boxed{
-\operatorname{ch}_2(\mathcal H_m)F
=a_m\Gamma_f(F)+O(m^2).
}
\tag{NC37}
\]
The constant depends on the fixed geometry and \(F\), but not on \(m\). Relative preparation creates no difficulty for the quotient estimate because the finite-module decomposition works on every chosen smooth crepant resolution.

All exceptional cycles of this initial model map to points. The bulk identity is therefore exact:
\[
-\operatorname{ch}_2(\mathcal H_m)L=a_mc_Y(D).
\tag{NC38}
\]
Follow the full-exceptional endpoint history. The determinant of \(\mathcal H_m\) is exceptional, and its final reflexive pushforward is \(\operatorname{Sym}^{[m]}\Omega_T^{[1]}\). Smooth reflexive transport and the Du Val surface charge yield
\[
a_m\bigl(c_Y(D)-\widehat c_2(T)\beta-\Gamma_f(N)\bigr)
=Q_m+R_m+O(m^2),
\qquad Q_m,R_m\ge0.
\tag{NC39}
\]
Divide by \(a_m\sim m^4/24\) and let \(m\to\infty\) through multiples of three. This proves the stronger rational-class comparison
\[
\boxed{
c_Y(D)\ge\Gamma_f(N)+\widehat c_2(T)\beta
\ge\Gamma_f(N)\ge0.
}
\tag{NC40}
\]
Rational approximation proves (NC33).

For a real class of zero Chern pairing, use the finite prepared-model list and a coefficient limit \(N_\nu\to F\) exactly as before. Apply (NC40) separately to each rational approximant; no uniformity of the \(O(m^2)\) constant in \(\nu\) is needed. Continuity of the fixed linear functional gives \(\Gamma_f(F)=0\). Thus every complete intersection coefficient of \(F\) vanishes, and any nonzero remainder is supported only over \(S_{\mathrm Q}\). This recovers (NC32) with arbitrary quotient fibers in place of scalar planes, while leaving equality-to-nef for that remainder open.

The same ample-shift argument as for [the canonical wall comparison](general-canonical-escape-cost.md#orbifold-monotonicity-at-a-canonical-wall) also gives orbifold Chern monotonicity across a projective canonical flop whose old target has precisely these isolated singularity types. The new target may have singular curves or isolated nonquotient points. This consequence is non-strict; the endpoint ADE correction remains part of the proof.

## What remains outside the theorem

The proof supplies a general mechanism for isolated local complete intersection germs, including fibers with many intersecting exceptional primes, and combines it with arbitrary isolated quotient germs by gluing actual reflexive cotangent extensions. It does not identify arbitrary canonical nonquotient germs with complete intersections, nor does it treat a quotient of a complete intersection as a complete intersection without further argument.

At a nonquotient enhancement point lying on a singular curve, the local conormal flag may have defects mapping onto that curve. Relative nefness controls only vertical curve degrees; the original retained curve equations and the intrinsic-versus-orbifold correction would need to be carried through a different estimate. No extension to that situation is asserted.

The [kernel obstruction note](general-nonquotient-kernel-obstruction.md) explains why a universal noncommutative replacement is also unavailable: some smooth crepant resolutions have no noncommutative crepant resolution, and the natural hypersurface symmetric-cotangent module does not form a projective tower over a fixed generator. When a suitable tilting bundle does exist, its natural inverse transform returns ordinary pullback and leaves the same saturation issue. These limitations are compatible with (NC13), which resolves that issue geometrically at an isolated complete intersection.

The [quotient-target theorem](general-canonical-escape-cost.md) and the present theorem use distinct initial mechanisms. The former has subquartic exceptional growth for a universal-cluster tower; the latter has an exact positive rank-three cotangent pairing after relative nef preparation. Their isolated-point versions glue in (NC34)–(NC40). Extending across a nonquotient enhancement point on a quotient singular curve still requires a favorable initial lattice without uncontrolled flag defects outside the point fibers.

Continuation on 2026-10-27: [fixed-module compensation](general-cotangent-relation-compensation.md) extends whole-movable positivity to arbitrary finite quasi-étale quotients of isolated hypersurfaces, without a crepant resolution of the cover. Its cubic presentation bound does not by itself extend the real equality conclusion. The [mixed conormal calculation](general-mixed-conormal-compensation.md) gives a separate actual global-cover sector and retains the base-twist and horizontal-defect obstruction along singular curves.
