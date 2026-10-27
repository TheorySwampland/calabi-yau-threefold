# Movable Chern compensation from local LCI charts

Continuation: [Jacobian fiber equality](general-jacobian-fiber-equality.md) closes the mixed-point equality gap under this note's local uniformization hypothesis: zero charge forces actual fixed support to avoid the whole fiber over each nonquotient point, including curve-image components through it. Ordinary quotient support remains.

Date: 2026-10-27. Status: a derived extension of whole-movable orbifold Chern positivity from global finite isolated-LCI covers to étale-local finite isolated-LCI covers. A resolution of the pulled-back stack supplies the actual reflexive tower; it need not be crepant. A point-fiber square lemma, effective pushforward defects, and a quadratic bound on their horizontal coefficients complete the initial comparison. Mixed equality gives a precise square-zero restriction on point fibers, rather than general nefness. These deductions await independent mathematical review.

## Result

Let \(Y\) be a projective canonical threefold with \(K_Y\sim0\), admitting a smooth strict projective crepant resolution. Let \(S\subset Y\) be its finite nonquotient locus. Assume that every \(s\in S\) has an étale neighborhood \(U_s\to Y\) and a finite quasi-étale cover
\[
V_s\longrightarrow U_s
\tag{SC1}
\]
such that \(V_s\) is smooth away from the finite inverse image of \(s\), and is a local complete intersection at those points. Then
\[
\boxed{
\widehat c_2(Y)D\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).
}
\tag{SC2}
\]
No global finite cover of \(Y\) is required. No smooth crepant resolution of a \(V_s\), equivariant crepant chamber, or global relative polarization on such resolutions is required.

For the intrinsic resolution functional, the conclusion is exactly
\[
\boxed{
c_Y(D)\ge
\sum_{\Gamma\subset\operatorname{Sing}Y}
\left(r_\Gamma+1-\frac1{|G_\Gamma|}\right)D\Gamma.
}
\tag{SC3}
\]
Thus intrinsic positivity follows on the original singular-curve annihilator. The right side is retained when a movable class has nonzero degree on a singular curve.

The theorem includes a nonquotient enhancement point on a singular curve whenever that point has the local cover (SC1). It enlarges [the global-cover criterion](general-mixed-conormal-compensation.md#proof-of-the-finite-cover-extension). The local-cover condition itself remains substantive: [the stack-extension note](general-local-stack-extension.md) identifies both the local-inertia obstruction and the remaining isolated-LCI condition. A finite generic gerbe or a divisorial root does not remove those conditions while preserving the original invariant.

General real equality-to-nef in this mixed setting is not asserted. The equality restriction obtained below is valid for coefficient limits of actual negative parts and explains what remains after the initial charge vanishes.

The [scalar first-wall reduction](general-real-scalar-quotient-selection.md#result) produces an actual rational big movable class of strictly negative orbifold Chern degree on an adjacent canonical target whenever its stated equality obstruction occurs. Equation (SC2) excludes every such adjacent target satisfying (SC1). Thus the remaining first-wall target must contain a nonquotient germ without the local isolated-LCI uniformization above. This consequence needs neither a global cover nor an approximation preserving a prescribed irrational face.

## The stack and the prepared smooth source

The [local gluing theorem](general-local-stack-extension.md#result) constructs a proper tame Deligne–Mumford stack
\[
c:\mathcal Y\longrightarrow Y
\tag{SC4}
\]
with trivial generic stabilizer, no divisorial stabilizer, isolated LCI singularities in its étale charts, and canonical smooth stack over \(Y\setminus S\). It satisfies
\[
K_{\mathcal Y}=c^*K_Y\sim0,
\qquad
\int_{\mathcal Y}c_2(T_{\mathcal Y}^{\mathrm{vir}})c^*D
=\widehat c_2(Y)D.
\tag{SC5}
\]
The gluing only uses the local covers in (SC1). In particular it does not require developability of the canonical stack on \(Y\setminus S\).

First take a rational effective movable class \(D\). Make the finite relative preparation on a smooth crepant model, as in [isolated conormal compensation](general-nonquotient-cotangent-compensation.md#relative-nef-preparation):
\[
f:X\longrightarrow Y,
\qquad L=f^*D=P+N,
\qquad N=N_\sigma(L)\ge0,
\qquad P\text{ is }f\text{-nef}.
\tag{SC6}
\]
Thus
\[
NC\le0\quad\text{for every }f\text{-contracted curve }C.
\tag{SC7}
\]
This preparation is performed on the given smooth threefold models over \(Y\), not on a hypothetical equivariant resolution of a cover.

Take the normalization of the dominant component of \(X\times_Y\mathcal Y\), and resolve it by a finite sequence of stack blowups. This gives a diagram
\[
\begin{array}{ccc}
\mathcal W&\xrightarrow{\ w\ }&\mathcal Y\\
{\scriptstyle p}\downarrow&&\downarrow{\scriptstyle c}\\
X&\xrightarrow{\ f\ }&Y.
\end{array}
\tag{SC8}
\]
Here \(\mathcal W\) is a smooth proper tame DM stack with projective coarse space, \(w\) is representable and projective, and \(p\) is proper and generically an isomorphism. Its coarse morphism is projective birational to \(X\). The normalization has coarse space \(X\): it is finite birational over the normal coarse space of the dominant component, and agrees with \(X\) on the dense ordinary locus. The subsequent blowups have projective coarse morphisms, since sufficiently divisible powers of their relative polarizations descend through finite stabilizers.

Functorial resolution on stacks is supplied by [Temkin, *Functorial desingularization of quasi-excellent schemes in characteristic zero: the non-embedded case*, Theorem 5.1.1](https://arxiv.org/pdf/0904.1592#page=32). It is obtained by descending the blowup sequence from an étale atlas. We choose the resolution to be an isomorphism over the already smooth locus.

Neither \(p\) nor \(w\) is required to be crepant. The stack \(\mathcal W\) may have divisorial stabilizers and nontrivial canonical class. Those facts are allowed in the Riemann–Roch calculation below. This is the step which avoids any ascent assertion for smooth crepant resolutions.

Put
\[
F=p^*N.
\tag{SC9}
\]
It is effective. Every curve contracted by \(w\) has nonpositive \(F\)-degree, by (SC7) and projection formula. Also every component of \(F\) maps by \(w\) to a curve or a point, so \(w_*F=0\) as a divisor cycle.

## A point-fiber block of the square form

The needed statement holds without crepancy and without a global cover.

**Lemma.** Let \(h:Z\to V\) be a projective birational morphism from a smooth threefold, and let \(v\in V\) be a point. Let \(E_1,\ldots,E_t\) be all prime divisors over \(v\). Suppose that \(F\ge0\) is an effective real divisor and that \(-F\) has nonnegative degree on every curve in \(h^{-1}(v)\). Components of \(F\) whose image is a curve are allowed. Then
\[
\boxed{(FE_iE_j)_{i,j=1}^t\succeq0.}
\tag{SC10}
\]

Write, near this fiber,
\[
F=F_v+F_{\mathrm{out}},
\qquad F_v=\sum_i a_iE_i,
\qquad a_i\ge0,
\]
where \(F_{\mathrm{out}}\) has no \(E_i\) as a component. For \(i\ne j\), the intersection \(E_iE_j\) is an effective curve cycle over \(v\). Hence \(FE_iE_j\le0\).

If \(a_i=0\), then \(F|_{E_i}\) is effective and its negative is nef. Pulling to a resolution of the integral proper surface \(E_i\) shows that it is numerically zero. Thus the entire \(i\)-th row of the matrix is zero.

For the remaining indices, let \(M=(FE_iE_j)\) and \(B=\operatorname{diag}(a_i)M\operatorname{diag}(a_i)\). Its off-diagonal entries are nonpositive. Its row sum is
\[
\begin{aligned}
\sum_jB_{ij}
&=a_iFF_vE_i\\
&=a_i\bigl(F^2E_i-FF_{\mathrm{out}}E_i\bigr)\ge0.
\end{aligned}
\tag{SC11}
\]
Indeed, \(-F|_{E_i}\) is nef, so \(F^2E_i\ge0\). The cycle \(F_{\mathrm{out}}E_i\) is effective and lies over \(v\), so its \(F\)-degree is nonpositive. A symmetric matrix with nonpositive off-diagonal entries and nonnegative row sums is positive semidefinite: its quadratic form is the sum of the row sums times \(x_i^2\), and the terms \((-B_{ij})(x_i-x_j)^2\) for \(i<j\). This proves (SC10).

The same proof applies on finite étale charts of a smooth stack, with intersections divided by the chart degree. It also applies to coefficient limits of divisors satisfying the stated hypotheses. It extends [the point-only anti-nef lemma](general-cotangent-hull-compensation.md) by allowing the components \(F_{\mathrm{out}}\) which occur over singular curves.

## The isolated conormal charge on the auxiliary stack

Define the rank-three reflexive sheaf and its normalized second character by
\[
\mathcal B=(w^*\Omega_{\mathcal Y}^1)^{**},
\qquad
\Theta_{\mathcal B}
=-\operatorname{ch}_2(\mathcal B)
 +\frac16c_1(\mathcal B)^2.
\tag{SC12}
\]
Over the smooth locus of \(\mathcal Y\), the sheaf is the ordinary pullback of its cotangent bundle. All defects of the conormal presentation are therefore over the finitely many singular stack points, even though \(w\) itself may have exceptional divisors over curves.

Work on a finite chart around one singular stack point. Its LCI presentation has a free conormal sequence. Saturating an ordered conormal basis gives divisors \(J_1,\ldots,J_c\), an effective codimension-two defect cycle \(Z\), and
\[
J=\sum_jJ_j\ge0,
\qquad
\Theta_{\mathcal B}
=-w^*\operatorname{ch}_2(\Omega_{\mathcal Y}^{\mathrm{vir}})
 +\frac12\sum_jJ_j^2+\frac16J^2-Z.
\tag{SC13}
\]
This is the [saturated conormal identity](general-nonquotient-cotangent-compensation.md#the-saturated-conormal-flag), with determinant normalization added. Its derivation uses smoothness of the source and the LCI presentation, not crepancy of the morphism. Every \(J_j\) is supported on point divisors over this chart point, and every component of \(Z\) is a curve in that point fiber. The total \(J\) has positive coefficient on every such point divisor because all maximal Jacobian minors vanish at the isolated singular point.

Pair the global identity with \(F\). The virtual pullback term is zero by \(w_*F=0\). Every square term is nonnegative by (SC10), and \(-FZ\ge0\) by relative anti-nefness. Summing the local charges, with the finite chart degrees included, gives
\[
\boxed{
\Gamma_{X,p}(N):=\Theta_{\mathcal B}p^*N\ge0.
}
\tag{SC14}
\]
An invariant rank-one conormal flag is unnecessary. The calculation is made on the chart, where the full point-divisor block satisfies (SC10), and its invariant total is divided by the chart degree.

This is where the local isolated-LCI cover changes the mixed problem. The coarse cotangent lattice of \(Y\) has the base-twist and horizontal-defect terms in [the mixed conormal identity](general-mixed-conormal-compensation.md#the-global-conormal-identity). On \(\mathcal Y\), the conormal singularities are isolated, and those conormal defects are vertical. The remaining horizontal contribution appears in the pushforward to \(X\); it is estimated below rather than assigned a sign.

For the bulk class, (SC5) and projection formula give
\[
\boxed{
\Theta_{\mathcal B}p^*L=\widehat c_2(Y)D.
}
\tag{SC15}
\]
One can verify this by restricting to a general sufficiently ample surface of \(Y\) avoiding \(S\), and then using linearity. The conormal divisors and defect curves over \(S\) have zero pairing with \(p^*L\). This calculation targets the orbifold functional; it does not replace it by \(c_Y\).

## An actual reflexive tower on the smooth threefold

For positive integers \(m\) divisible by three, put
\[
\mathcal A_m=
\left(\operatorname{Sym}^m\mathcal B
\otimes(\det\mathcal B)^{-m/3}\right)^{**},
\qquad
\mathcal H_m=(p_*\mathcal A_m)^{**}.
\tag{SC16}
\]
The sheaf \(\mathcal A_m\) is reflexive on the smooth stack; local freeness at every point is not assumed. Its nonfree locus is finite. The pushforward \(p_*\mathcal A_m\) is torsion-free, because a section vanishing on the dense isomorphism locus vanishes on the integral source. Thus \(\mathcal H_m\) is an actual reflexive sheaf on \(X\).

The rank and Chern formula are
\[
r_m=\binom{m+2}{2},
\qquad a_m=\binom{m+3}{4},
\]
\[
c_1(\mathcal A_m)=0,
\qquad
\operatorname{ch}_2(\mathcal A_m)=-a_m\Theta_{\mathcal B}.
\tag{SC17}
\]
They follow on the locally free locus from the splitting principle and extend in codimension two. Here \(r_m=O(m^2)\) and \(a_m\sim m^4/24\).

Outside the exceptional locus of \(f\), the stack diagram is the identity, the canonical form trivializes the determinant normalization, and
\[
\mathcal H_m\simeq\operatorname{Sym}^m\Omega_X^1.
\tag{SC18}
\]
Consequently \(\det\mathcal H_m\) is supported on the original exceptional divisors. These are the actual sheaves to which smooth-flop transport will be applied.

## The pushforward correction

Let
\[
\mathcal Q_m=\mathcal H_m/p_*\mathcal A_m,
\qquad
Z_m=[R^1p_*\mathcal A_m]_2+[\mathcal Q_m]_2\ge0.
\tag{SC19}
\]
The proper map \(p\) factors through the tame coarse map, whose pushforward is exact. Its coarse birational fibers have dimension at most two. Hence \(R^1p_*\mathcal A_m\) is supported in dimension at most one, and \(R^2p_*\mathcal A_m\) is supported at finitely many points. The hull quotient \(\mathcal Q_m\) is supported in codimension at least two. In degree two, the exact correction is therefore
\[
\boxed{
\operatorname{ch}_2(\mathcal H_m)
=\operatorname{ch}_2(Rp_*\mathcal A_m)+Z_m.
}
\tag{SC20}
\]
The same image-and-hull sign is recorded for a finite chart in [cotangent hull compensation](general-cotangent-hull-compensation.md#passing-from-the-derived-class-to-an-actual-sheaf) and in [the arbitrary-rank local proposition](general-local-depth-chern-charge.md#finite-cover-pushforward-correction).

Split
\[
Z_m=Z_m^{\mathrm{pt}}+Z_m^{\mathrm{hor}},
\tag{SC21}
\]
according to whether a component maps by \(f\) to a point or to a curve. The point part has the favorable sign
\[
-NZ_m^{\mathrm{pt}}\ge0,
\qquad LZ_m^{\mathrm{pt}}=0.
\tag{SC22}
\]
No vanishing of this point part, and no bound on its growth in \(m\), is needed.

## The horizontal correction is quadratic

The remaining bound is
\[
\boxed{
\text{every coefficient of }Z_m^{\mathrm{hor}}\text{ is }O(r_m)=O(m^2).
}
\tag{SC23}
\]
Its supporting curves belong to a fixed finite set. Indeed, outside the exceptional-image locus of the fixed coarse morphism underlying \(p\), the map is a tame coarse map to the smooth \(X\). Pushforward of a locally free sheaf there is locally free: in a finite quotient chart it is a direct summand of a maximal Cohen–Macaulay module over a regular local ring, and hence free. The nonfree locus of \(\mathcal A_m\) is finite and lies over the fixed nonfree locus of \(\mathcal B\). Thus new one-dimensional support cannot appear away from the fixed exceptional-image curves.

At the generic point of any such horizontal curve, its image lies in \(Y\setminus S\). The stack \(\mathcal Y\) is smooth there. After passing to a finite quotient chart near a general point, an equivariant local trivialization of its cotangent bundle identifies
\[
\mathcal A_m
=w^*\left(\mathcal O\otimes\operatorname{Sym}^m\rho\right),
\tag{SC24}
\]
where \(\rho\) is the fixed three-dimensional cotangent representation. The determinant twist is trivial there because the canonical form is invariant.

For this local length calculation, one may use equivariant analytic coordinates, or equivariant formal coordinates obtained by averaging a lift of the cotangent space. Proper pushforward and completion preserve the lengths in question. Thus the argument does not assume a global product neighborhood along the curve.

Write
\[
\operatorname{Sym}^m\rho
=\bigoplus_\lambda n_{\lambda,m}\rho_\lambda
\]
over the fixed finite set of irreducible representations of the local group. Proper pushforward, higher direct image, and double dual commute with this finite direct sum. The generic length defining each horizontal coefficient is consequently a sum of fixed nonnegative lengths weighted by \(n_{\lambda,m}\). Since
\[
\sum_\lambda n_{\lambda,m}\dim\rho_\lambda=r_m,
\]
it is bounded by a fixed constant times \(r_m\). This proves (SC23). The argument is local at the generic curve and is unaffected by monodromy or by special enhancement points elsewhere on its closure.

Thus, for every fixed divisor class \(A\) on \(X\),
\[
AZ_m^{\mathrm{hor}}=O(m^2).
\tag{SC25}
\]
This is the compensation for the horizontal defect; its separate sign is not asserted.

## Odd Riemann–Roch with divisorial inertia

For an integral divisor \(A\) on \(X\), define
\[
\alpha_A=\frac{[\mathcal O_X(A)]-[\mathcal O_X(-A)]}{2},
\qquad
\operatorname{ch}(\alpha_A)=A+\frac16A^3.
\tag{SC26}
\]
Rational classes are handled by linearity, or after clearing the finitely many denominators. Every stabilizer on \(\mathcal W\) acts trivially on \(p^*\mathcal O_X(A)\), so the weighted rank of \(p^*\alpha_A\) is zero on every inertia component.

Apply stack Riemann–Roch to
\[
\chi(\mathcal W,\mathcal A_m\otimes p^*\alpha_A).
\]
The version for a proper morphism of smooth tame DM stacks with quasi-projective coarse spaces is [Lim–Rota, Theorem 2.4 and equations (3)–(4)](https://arxiv.org/pdf/2103.10767#page=3), recalling Toën's theorem. The source need not have trivial canonical class.

On the identity sector, (SC17), the zero first Chern class, and the absence of a degree-two term in \(\alpha_A\) give
\[
\chi(\mathcal W,\mathcal A_m\otimes p^*\alpha_A)
=-a_m\Theta_{\mathcal B}p^*A+O(m^2)
\]
before adding nonidentity sectors. The canonical and Todd classes of \(\mathcal W\) occur only in the fixed terms multiplied by \(r_m\).

A nonidentity inertia component has dimension at most two, including the divisorial inertia allowed in (SC8). Since the insertion has weighted rank zero, only weighted Chern degrees zero and one of \(\mathcal A_m\) can contribute. On the locally free locus, the symmetric-power expression has \(r_m\) summands, each of absolute weight one, and its first-degree exponents have size \(O(m)\). The determinant normalization also has exponent \(O(m)\). Therefore these weighted degrees are respectively \(O(m^2)\) and \(O(m^3)\).

The finite nonfree locus causes no missing higher contribution. On an inertia surface it has codimension two and cannot change the weighted first Chern character; on an inertia curve it cannot change the weighted rank. At a zero-dimensional sector the insertion is zero. Equivalently, any point-supported perfect-class correction is annihilated by the rank-zero insertion pulled back from the scheme \(X\). This argument does not require a vector-bundle replacement for \(\mathcal A_m\).

There are finitely many fixed inertia components. Combining their contributions gives
\[
\boxed{
\chi(\mathcal W,\mathcal A_m\otimes p^*\alpha_A)
=-a_m\Theta_{\mathcal B}p^*A+O(m^3).
}
\tag{SC27}
\]

On the smooth Calabi–Yau \(X\), the odd insertion removes every first-Chern cross term. Projection formula and (SC20) therefore give
\[
\boxed{
-\operatorname{ch}_2(\mathcal H_m)A
=a_m\Theta_{\mathcal B}p^*A-AZ_m+O(m^3).
}
\tag{SC28}
\]
The constants depend on the fixed geometric diagram and \(A\), not on \(m\). Non-crepancy of the auxiliary resolution only changes the lower-order Todd terms in this equation.

## The bulk and initial estimates

Use (SC15), (SC22) and (SC25) with \(A=L\) in (SC28). They give
\[
\boxed{
-\operatorname{ch}_2(\mathcal H_m)L
=a_m\widehat c_2(Y)D+O(m^3).
}
\tag{SC29}
\]
Use (SC14), (SC22) and (SC25) with \(A=N\). The point-supported pushforward correction has favorable sign, so
\[
\boxed{
-\operatorname{ch}_2(\mathcal H_m)N
\ge a_m\Gamma_{X,p}(N)-O(m^3),
\qquad \Gamma_{X,p}(N)\ge0.
}
\tag{SC30}
\]
These estimates replace the false separate initial sign for the ordinary coarse cotangent lattice. The horizontal correction is permitted to be negative; its order is below the quartic bulk coefficient.

## Completing the smooth comparison

Follow the finite absolute \(P\)-directed smooth-flop history from (SC6), and take the common endpoint contracting every original exceptional divisor:
\[
X\dashrightarrow X_r\xrightarrow{g}T,
\qquad P_r=g^*\beta.
\]
Transport the actual reflexive sheaf \(\mathcal H_m\). By (SC18), its final reflexive pushforward has the symmetric cotangent symbol \(\operatorname{Sym}^{[m]}\Omega_T^{[1]}\). The [smooth reflexive transport theorem](general-reflexive-flop-compensation.md#result) and [Du Val endpoint comparison](general-forced-escape-compensation.md#why-the-asymptotic-tower-pays-the-initial-defect) supply
\[
-\operatorname{ch}_2(\mathcal H_m)L
=-\operatorname{ch}_2(\mathcal H_m)N
 +Q_m+R_m+a_m\widehat c_2(T)\beta,
\tag{SC31}
\]
where \(Q_m,R_m\ge0\). The final orbifold pairing is nonnegative because \(\beta\) is nef.

Divide (SC31) by \(a_m\), apply (SC29)–(SC30), and let \(m\) tend to infinity through multiples of three. The result is the stronger rational comparison
\[
\boxed{
\widehat c_2(Y)D
\ge\Gamma_{X,p}(N)+\widehat c_2(T)\beta
\ge\Gamma_{X,p}(N)\ge0.
}
\tag{SC32}
\]
Linearity and ambient rational approximation prove (SC2) on the entire closed movable cone. No approximation inside a singular-curve annihilator is required.

Restoring both intrinsic corrections gives
\[
\begin{aligned}
c_Y(D)
&-\sum_{\Gamma\subset\operatorname{Sing}Y}\delta_\Gamma D\Gamma\\
&\ge\Gamma_{X,p}(N)+c_T(\beta)
-\sum_{C\subset\operatorname{Sing}T}\delta_C\beta C.
\end{aligned}
\tag{SC33}
\]
Thus the original and final singular-curve terms remain explicit throughout.

## What mixed equality forces

For a rational effective equality class, (SC32) forces
\[
\Gamma_{X,p}(N)=0.
\tag{SC34}
\]
There is a useful geometric consequence on every isolated LCI chart. Retain \(F=p^*N\) and let \(E_i\) be all primes over that singular chart point. Write \(F=F_v+F_{\mathrm{out}}\) as in the block lemma, and let \(J=\sum b_iE_i\), where every \(b_i>0\). All terms in (SC13) paired with \(F\) are nonnegative, so equality implies
\[
FJ^2=0,
\qquad FZ=0.
\tag{SC35}
\]
The positive-semidefinite point block then gives \(FE_iJ=0\) for every \(i\). Consequently
\[
FF_vJ=0,
\qquad
F^2J=FF_{\mathrm{out}}J.
\]
The left side is a positive combination of the nonnegative numbers \(F^2E_i\). The right side is nonpositive, since \(F_{\mathrm{out}}J\) is an effective vertical curve cycle. Both vanish. Therefore
\[
\boxed{
F^2E_i=0,
\qquad FF_{\mathrm{out}}E_i=0,
\qquad FZ=0
\quad\text{for every point prime }E_i.
}
\tag{SC36}
\]
On a resolution of each integral surface \(E_i\), the nef divisor \(-F|_{E_i}\) has square zero. Every effective intersection with an outside component has zero \(F\)-degree. This is an actual restriction on the whole fiber, not a separate sign assigned to the coarse horizontal conormal cycle.

These conclusions extend to real equality classes in the following precise sense. For rational effective movable approximants, choose a subsequence on one of the finitely many prepared smooth models over \(Y\). Fix one diagram (SC8) for that model. The exceptional negative coefficients are bounded by intersection with a fixed ample square, so pass to a limit \(N_\nu\to N_\infty\ge0\). Then \(-N_\infty\) is relatively nef and the fixed functional in (SC14) has value zero by (SC32). Apply the block lemma and the same argument to \(F=p^*N_\infty\). Thus (SC36) holds for every such coefficient limit.

When a whole contribution lies over an isolated point and has no outside component, the strict positive-cube argument can force it to vanish; that stronger isolated result is treated in [cotangent hull compensation](general-cotangent-hull-compensation.md). At an enhancement point, the outside curve-image part can leave a nonzero nef square-zero restriction on a point surface. No argument here rules out that remaining configuration or makes the original real movable class nef.

## Remaining scope

The new mechanism is local LCI uniformization followed by a non-crepant auxiliary stack resolution, actual pushforward and reflexive hull, and smooth compensation. It does not glue normalized coarse lattices directly across a singular curve, and it does not ask a finite cover to inherit a smooth crepant resolution.

The unresolved general case consists of nonquotient germs for which (SC1) is unavailable, together with the mixed equality residue (SC36). The [local-inertia criterion](general-local-stack-extension.md#a-local-inertia-obstruction) separates one reason for failure of (SC1) from the further requirement that the isolated universal local cover be LCI. Establishing local covers or controlling the remaining square-zero point restrictions would give the next extension. General deformation finiteness is not concluded.
