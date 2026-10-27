# Absolute compensation at an adjacent scalar wall

Date: 2026-10-27. Status: an exact comparison between the selected canonical wall, the relative fixed part, and the two absolute positive-part histories. An isolated remaining target must combine at least two old scalar points into a multiprime point fiber. A graph transform gives an effective curve correction, and every scalar symmetric-cotangent tower row scales exactly from the rank-ten row after reflexive transport. The calculation does not establish positivity at an arbitrary adjacent nonquotient target. These deductions await independent mathematical review.

## Result

Let

\[
Y\xrightarrow{u}Z\xleftarrow{u^+}Y^+
\tag{SA1}
\]

be a projective extremal canonical threefold flop. Assume that \(Y\) is \(\mathbb Q\)-factorial, has trivial Cartier canonical divisor, and has only smooth points or isolated scalar \(\frac13(1,1,1)\) points. Let \(X\to Y\) and \(X^+\to Y^+\) be smooth projective crepant resolutions. The latter exists in the setting of [the real first-wall reduction](general-real-scalar-quotient-selection.md). Its exceptional primes are the transforms of the original exceptional planes; their geometry and incidence on \(X^+\) need not remain planar or disjoint.

An isolated \(Y^+\) is already excluded as an equality obstruction when every old contracted fiber contains at most one scalar point. The remaining isolated case must combine at least two distinct old scalar points into one new point with multiple exceptional primes. The proof, using the full set of discrepancy-zero valuations and the existing single-fiber theorem, appears below.

Let \(B\) be a rational big effective movable class on \(Y^+\), relatively ample over \(Z\), and let \(D\) be its strict transform on \(Y\). Put

\[
L=f^*D,\qquad L^+=(f^+)^*B,
\qquad L=P+N,\qquad L^+=P^++M,
\tag{SA2}
\]

where \(N=N_\sigma(L)\) and \(M=N_\sigma(L^+)\) are the **absolute** divisorial negative parts. Then there is an effective \(f^+\)-exceptional divisor \(R\), determined by the relative wall, such that

\[
\boxed{
L^{\mathrm{str}}=L^++R,\qquad
N^{\mathrm{str}}=R+M,\qquad
P^{\mathrm{str}}=P^+.
}
\tag{SA3}
\]

Here \(R\) is the transform of the relative negative part over \(Z\). Thus the additional absolute fixed part is exactly \(M\); it is not removed by identifying the first wall.

For each positive \(m\) divisible by three, set

\[
r_m=\binom{m+2}{2},\qquad
a_m=\binom{m+3}{4},\qquad
\mathcal F_m=\operatorname{Sym}^{[m]}\Omega_Y^{[1]}.
\tag{SA4}
\]

The sheaf \(\mathcal F_m\) is an actual rank-\(r_m\) bundle with trivial determinant. The [ancestral graph calculation](general-scalar-ancestral-kernel.md) constructs its corresponding reflexive sheaf \(\mathcal B_m\) on \(X^+\) and a fixed effective integral curve cycle \(Q_m\) on \(X^+\), supported over the selected wall. For every divisor class \(A\) on \(X^+\), with strict pushforward \(D_A\) on \(Y\), it gives

\[
\boxed{
-\operatorname{ch}_2(\mathcal B_m)A
=a_m\widehat c_2(Y)D_A-Q_mA.
}
\tag{SA5}
\]

In particular,

\[
-\operatorname{ch}_2(\mathcal B_m)M=-Q_mM,
\qquad
-\operatorname{ch}_2(\mathcal B_m)P^+
=a_m\widehat c_2(Y)D-Q_mP^+.
\tag{SA6}
\]

Choose the two absolute directed smooth-flop histories, starting from \((X,P)\) and \((X^+,P^+)\), with a common nef endpoint and then the same full-exceptional contraction. Let \(C_m\) and \(C_m^+\) be their respective total \(-\operatorname{ch}_2\) transport costs for the corresponding sheaves. Each is nonnegative. Let \(H_m\) be their common endpoint pairing. Then

\[
\boxed{
\begin{aligned}
a_m\widehat c_2(Y)D&=C_m+H_m,\\
a_m\widehat c_2(Y)D&=Q_mP^++C_m^++H_m,\\
C_m^+-C_m&=-Q_mP^+,
\qquad C_m,C_m^+,H_m\ge0.
\end{aligned}
}
\tag{SA7}
\]

The last identity is the exact distinction between the selected wall and the absolute history. An effective \(Q_m\) need not pair nonnegatively with the movable, possibly nonnef, \(P^+\). When that pairing is negative, the target history can have positive cost even as the original scalar-source history has cost tending to zero.

## The relative part and the absolute part

Choose a common multiple making \(D\) and \(B\) Cartier. Their relative section modules over \(Z\) agree, because the flop is small and both models are normal. The relative system on \(Y^+\) is generated after taking a sufficiently divisible multiple. Its pullback to \(X^+\) is generated as well.

Transfer the corresponding relative system from \(L\) to \(X^+\). Its divisorial fixed part is an effective exceptional divisor \(R\), and its moving divisor is \(L^+\). Equivalently, the two divisor classes satisfy the first equality in (SA3). On the old model, \(R\) is precisely the divisorial relative base order of \(L\) over \(Z\). This argument establishes effectivity from actual relative sections; it does not infer a sign merely from a difference of pullbacks.

For a pullback from a normal target, adding an effective exceptional divisor adds exactly that divisor to the negative part:

\[
N_\sigma\bigl((f^+)^*B+R\bigr)
=N_\sigma\bigl((f^+)^*B\bigr)+R.
\tag{SA8}
\]

One can see (SA8) directly from the same section modules: an exceptional effective divisor adds its coefficient to every corresponding divisorial valuation. This is the full-support identity used in [canonical shared compensation](general-forced-escape-compensation.md). Divisorial asymptotic orders are preserved by a small birational map, since the corresponding section spaces and prime divisorial valuations agree. Applying these two facts proves the remaining equalities in (SA3).

In particular, the relative wall determines a lower bound for the old absolute coefficients, not their values. Replacing \(N^{\mathrm{str}}\) by \(R\) would amount to assuming \(M=0\).

## The effective correction retains the wall charge

For clarity, the correction in (SA5) comes from actual coherent sheaves. Resolve the graph of \(X^+\dashrightarrow Y\):

\[
T\xrightarrow{h}Y,
\qquad q:T\longrightarrow X^+,
\]

with \(T\) smooth. Define

\[
\mathcal A_m=Rq_*h^*\mathcal F_m,
\qquad
\mathcal B_m=(q_*h^*\mathcal F_m)^{**}.
\tag{SA9}
\]

The scalar representation is trivial in degree \(m\equiv0\pmod3\). After subtracting the rank, its Euler pairing with every class supported in dimension at most one vanishes. The graph projection formula therefore retains exactly the old Chern functional:

\[
-\operatorname{ch}_2(\mathcal A_m)A
=a_m\widehat c_2(Y)D_A.
\tag{SA10}
\]

There is no asymptotic error in (SA10). On the other hand,

\[
\begin{aligned}
Q_m
&=\operatorname{ch}_2(\mathcal B_m)-\operatorname{ch}_2(\mathcal A_m)\\
&=\left[\mathcal B_m/q_*h^*\mathcal F_m\right]_1
+\left[R^1q_*h^*\mathcal F_m\right]_1
\ge0.
\end{aligned}
\tag{SA11}
\]

The possible \(R^2q_*\) term is point-supported and has no second Chern character. Equations (SA10)–(SA11) prove (SA5). Thus taking the actual reflexive extension changes the derived numerical class by a specified effective curve cycle. It cannot be omitted on the grounds that the graph transform has zero exceptional pairing.

Let

\[
\gamma_g(B)
=\widehat c_2(Y)D-\widehat c_2(Y^+)B>0
\tag{SA12}
\]

be the fixed first-wall decrement. The strict sign is the [scalar wall-charge theorem](general-scalar-quotient-wall-charge.md). The target surface comparison defines a linear ADE charge \(E_m(B)\) by

\[
-\operatorname{ch}_2(\mathcal B_m)L^+
=a_m\widehat c_2(Y^+)B+E_m(B).
\tag{SA13}
\]

Every singular curve of \(Y^+\) is newly created over the selected wall: the old source had only isolated singularities. The charge in (SA13) is a sum of nonnegative generic ADE coefficients times \(B\) on those curves. Consequently \(E_m(B)\ge0\) because \(B\) is relatively ample over \(Z\), even when it is not globally nef. If \(Y^+\) has only isolated singularities, \(E_m=0\).

Combining (SA5) and (SA13) gives the exact partition of the selected wall charge:

\[
\boxed{Q_mL^++E_m(B)=a_m\gamma_g(B).}
\tag{SA14}
\]

Thus the target cotangent symbol and the ancestral low-defect derived class differ at precisely the scale of the wall charge. Taking higher symmetric powers does not make this correction disappear.

## The entire scalar tower has one numerical row

In fact the normalized correction is independent of \(m\). For \(3\mid m\),

\[
\boxed{
\operatorname{ch}_2(\mathcal B_m)
=\frac{a_m}{15}\operatorname{ch}_2(\mathcal B_3),
\qquad
[Q_m]=\frac{a_m}{15}[Q_3]\quad\text{in }N_1(X^+)_{\mathbb Q},
\qquad
E_m=\frac{a_m}{15}E_3.
}
\tag{SA14a}
\]

Here is the extension argument. On the smooth part of \(Y\), a chosen trivialization of the canonical bundle makes \(\mathcal F_3\) the bundle associated to the representation

\[
H=\mathrm{SL}_3/\mu_3\simeq\mathrm{PGL}_3
\lhook\joinrel\longrightarrow\mathrm{GL}_{10},
\qquad \operatorname{Sym}^3\mathbb C^3.
\]

The quotient \(\mathrm{GL}_{10}/H\) is affine because \(H\) is reductive. Since \(\mathcal F_3\) is locally free at the scalar points, the section of its associated quotient bundle defining the \(H\)-reduction extends across those points by normal Hartogs extension. This is the same reduction argument used in [the scalar cotangent criterion](general-scalar-cotangent-quotient.md).

Pull this principal bundle to \(X\), then transfer it across the common open set of the smooth flop map. On \(X^+\), remove the finite nonfree locus of \(\mathcal B_3\). The reduction again extends across the remaining omitted codimension-two set, using the same affine quotient and Hartogs argument. Thus, off a finite set, all \(\mathcal B_m\) are associated to this one principal \(H\)-bundle via the representations \(\operatorname{Sym}^m\mathbb C^3\), which descend to \(H\) precisely when \(3\mid m\). They agree with those associated bundles on the common open set and therefore everywhere on this locus by reflexive uniqueness.

For Chern roots with zero sum, the degree-two representation identity is
\(\operatorname{ch}_2(\operatorname{Sym}^m)=\frac{a_m}{15}\operatorname{ch}_2(\operatorname{Sym}^3)\). Removing finitely many points does not change a second Chern class, so it gives the first equality in (SA14a). Equation (SA10) gives the same numerical scaling for \(\mathcal A_m\), proving the equality for \(Q_m\). Subtracting the target orbifold Chern term in (SA13) proves the equality for \(E_m\).

The argument applies on every smooth model in a fixed history. Accordingly all its transport costs and its final pairing scale by \(a_m/15\) as well. Higher scalar symmetric powers under ordinary reflexive transport therefore reproduce the rank-ten ledger exactly; they cannot improve its initial-to-final ratio. This does not concern an unrelated transform that changes the exceptional extension before reflexive transport.

## A common absolute endpoint

The positive parts in (SA3) have the same graded section ring. Since they are rational and big, their nef models are semiample models over the same ample model. Their smooth nef models can be joined by flops on which the positive part is numerically trivial. Append such flops to align the endpoints; their sheaf transport costs are zero. Now use the same full-support exceptional contraction from [the common-endpoint construction](general-forced-escape-compensation.md).

At the initial scalar resolution, \(f^*\mathcal F_m\) has zero second-character pairing with every exceptional divisor. Hence

\[
-\operatorname{ch}_2(f^*\mathcal F_m)P
=a_m\widehat c_2(Y)D.
\tag{SA15}
\]

On \(X^+\), the corresponding sheaf is precisely \(\mathcal B_m\), independently of the graph resolution, because a reflexive extension is unique across codimension two. Its initial pairing is the second formula in (SA6).

At the common canonical endpoint \(g:X_r\to T_0\), write \(P_r=g^*\beta\), with \(\beta\) nef. The pushforward of the transported sheaf is \(\operatorname{Sym}^{[m]}\Omega_{T_0}^{[1]}\). The exact Du Val surface comparison and nef orbifold Chern nonnegativity give

\[
H_m=-\operatorname{ch}_2(\mathcal B_{m,r})P_r
=a_m\widehat c_2(T_0)\beta+R_m,
\qquad R_m\ge0,
\qquad H_m\ge0.
\tag{SA16}
\]

Its isolated singularities may be nonquotient; the test surfaces avoid them. Telescoping the two histories proves (SA7).

The same calculation, written entirely from the target side, is

\[
\boxed{
a_m\widehat c_2(Y^+)B
=C_m^++H_m-Q_mM-E_m(B).
}
\tag{SA17}
\]

Therefore the exact additional inequality that would prove target positivity along this construction is

\[
\boxed{C_m^++H_m\ge Q_mM+E_m(B)}
\tag{SA18}
\]

for one suitable \(m\), or the corresponding normalized asymptotic inequality. The established nonnegative transport and endpoint bounds control the left side only from below by zero. They do not by themselves give (SA18).

## An isolated target must combine old scalar points

There is a useful global ancestry restriction independent of the sheaf budget.

**Proposition.** Suppose that \(Y^+\) has only isolated singularities. If each contracted fiber of \(u:Y\to Z\) contains at most one scalar singular point of \(Y\), then \(\widehat c_2(Y^+)\) is nonnegative on its full closed movable cone. Consequently such a target cannot arise from a hypothetical nonnef scalar Chern-zero class.

**Proof.** On the smooth crepant resolution \(X\to Y\), the exceptional divisors are precisely the disjoint planes over the scalar points. These are also all exceptional divisorial valuations of discrepancy zero over \(Y\): any new exceptional divisor over the smooth \(X\) has positive discrepancy. Crepant birationality identifies these valuations with those of discrepancy zero over \(Y^+\).

Every one of them must appear as a divisor on the smooth crepant \(X^+\), since otherwise it would have discrepancy zero and exceptional center over a smooth variety. Conversely, \(X^+\to Y^+\) has no other exceptional prime. Thus the prime exceptional divisors of the two smooth resolutions are in bijection, with the same image in \(Z\).

An isolated singular point of \(Y^+\) has at least one such prime above it. Otherwise its projective crepant resolution would be a nontrivial small birational morphism onto a \(\mathbb Q\)-factorial target. This is impossible: pushing a relatively ample Cartier divisor to that target and pulling it back would make it numerically trivial on the exceptional curves.

Under the stated bound on old scalar points, each new isolated singular point therefore has exactly one exceptional prime. Away from the selected wall, the unchanged scalar points also have one prime each. Distinct point fibers are disjoint. The [single-prime point-fiber theorem](general-single-fiber-chern-selection.md#result) applies to the resulting global smooth crepant resolution and proves \(c_{Y^+}\ge0\) on the whole closed movable cone. Since all singularities are isolated, \(c_{Y^+}=\widehat c_2(Y^+)\). \(\square\)

More precisely, for an isolated target the old scalar points over a fixed \(z\in Z\) are partitioned among the new singular points: the size of each part is the number of crepant exceptional primes over that new point. Hence any remaining isolated-target obstruction must include a new point carrying at least two exceptional primes, descended from distinct old scalar points in one contracted fiber. This does not exclude such coalescence. With a created singular curve, exceptional primes may instead dominate that curve, so the single-point argument no longer applies.

## Consequence for a real scalar equality limit

Suppose a real class \(D_0\) satisfies the hypothetical nonnef scalar equality, and select the fixed first wall as in [the real reduction](general-real-scalar-quotient-selection.md). Choose rational big movable approximants \(D_\nu\to D_0\) that use this same first wall, and let \(B_\nu\) be their strict transforms. Their absolute decompositions on the fixed \(X^+\) have bounded exceptional coefficients. Passing to a subsequence gives

\[
M_\nu\longrightarrow M_\infty\ge0,
\qquad
P_\nu^+\longrightarrow P_\infty
=(f^+)^*D_0^+-M_\infty
\in\overline{\operatorname{Mov}}(X^+).
\tag{SA19}
\]

This uses only boundedness of a finite effective exceptional coefficient vector; it does not assert continuity of \(N_\sigma\).

The first line of (SA7) and nonnegativity give

\[
C_{m,\nu}\longrightarrow0,
\qquad H_{m,\nu}\longrightarrow0
\tag{SA20}
\]

for every fixed \(m\equiv0\pmod3\). The same fixed cycle \(Q_m\) applies to all approximants. The last line of (SA7) therefore yields

\[
\boxed{
Q_mP_\infty\le0,
\qquad
C_{m,\nu}^+\longrightarrow-\,Q_mP_\infty.
}
\tag{SA21}
\]

In particular, a positive target-history cost need not survive as a positive cost in the old scalar-source history. Formula (SA21) identifies exactly the amount consumed by changing the starting model.

For an adjacent target with only isolated singularities, (SA14) and (SA21) strengthen to

\[
\boxed{
Q_mM_\infty
\ge Q_m(f^+)^*D_0^+
=a_m\gamma_g(D_0^+)>0.
}
\tag{SA22}
\]

Hence such a remaining equality failure must have a nonzero additional absolute fixed part on the new resolution, beyond the selected wall's relative divisor \(R\). More generally, with created singular curves the right side of (SA22) is
\(a_m\gamma_g(D_0^+)-E_m(D_0^+)\); the ADE term must be retained.

These identities leave a concrete geometric target: control the pairing of the fixed ancestral defect cycle with the additional absolute negative part, together with the initial ADE charge. They rule out treating a fixed ancestral kernel as a target-cotangent positivity theorem, or charging the selected wall once more inside an unrelated absolute history. They do not classify the adjacent nonquotient configurations, prove (SA18), or settle the unrestricted real equality or deformation-finiteness problem.

Continuation on 2026-10-27: [the coalescence certificate](general-scalar-coalescence-compensation.md) computes the initial charge on each transformed exceptional prime as a signed sum of actual sheaf-flop charges times incidence. Nonnegative rows suffice for positivity on an isolated adjacent target; an uncovered case needs a later charged contained flop. The [finite anti-nef test](general-scalar-coalescence-intersection.md) and [radial-cover criterion](general-scalar-coalescence-cover.md) give complementary sufficient conditions, without asserting that scalar ancestry forces them.
