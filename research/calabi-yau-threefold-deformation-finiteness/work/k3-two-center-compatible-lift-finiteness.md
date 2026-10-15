# Finiteness with two opposite centers and a compatible lift

Date: 2026-10-16. Status: a proof for the bounded-local-family format below. The two-center root budget reaches the sharp value seven; the only fractional equality configuration is excluded by positivity of the actual ample lift. The result does not cover arbitrary common polarizations when the opposite exceptional coefficients differ.

## Statement

Let \(Z=X_1\cup_S X_2\) be an actual projective simple-normal-crossing K3 gluing. Form \(X_1\) by ordered smooth-curve blowups of a smooth Picard-one Fano threefold, and form \(X_2\) by blowing up two disjoint smooth connected curves in another smooth Picard-one Fano threefold. All centers lie on the successive strict anticanonical K3 transforms. On the common K3 write

\[
J=-K_{V_1}|_S,
\quad H=-K_{V_2}|_S,
\quad A=\sum_{j=1}^m C_j,
\quad B=C'_1+C'_2,
\quad n=J-A=B-H.
\tag{1}
\]

Assume that the first restriction classes \(J,C_1,\ldots,C_m\) are independent, that \(A\) is reduced, that

\[
A^2\le0,
\qquad n^2<0,
\tag{2}
\]

and that both marked local blocks belong to fixed bounded families with finitely many local Gram matrices and ordered formats. Suppose also that there is a common ample divisor whose restriction to the opposite block has the form

\[
L_2=\alpha P-\beta(E'_1+E'_2),
\qquad P=\pi_2^*(-K_{V_2}),
\quad \beta>0.
\tag{3}
\]

**Theorem.** The smooth projective Calabi–Yau smoothings of these central fibers have finitely many deformation classes.

In the strict Picard-one smoothing setting, the [higher-rank entry condition](k3-higher-rank-gluing-entry.md) identifies (3) with the condition that \(H\) belongs to the first restriction span. It also shows that equal opposite exceptional coefficients force the opposite centers to be disjoint. Thus the theorem applies to that polarization-lift subformat of many-plus-two gluing. If both total center squares are nonpositive, the [nonpositive center-sum bound](k3-nonpositive-center-sum.md) supplies the required local boundedness. No general assertion that (3) always holds is made.

## Compatible polarization for bounded volume

Let \(S_i\) denote the anticanonical K3 divisor on \(X_i\). If \(\alpha\le\beta\), then

\[
\beta S_2=L_2+(\beta-\alpha)P
\tag{4}
\]

would be ample, contradicting \(S_2^3=n^2<0\). Hence \(\alpha>\beta\). The first restriction is \((\alpha-\beta)H-\beta n\), so restriction injectivity gives a unique rational lift \(T\) of \(H\). The effective-boundary argument in [the many-plus-one bounded-volume theorem](k3-many-plus-one-bounded-volume.md) proves that \(T\) is ample. Its Cartier denominator has a uniform bound determined by the first Gram matrix.

Choose a common integer \(q\) such that \(qT\) is Cartier. Because the opposite centers are disjoint, their simultaneous blowup has relatively ample exceptional line bundle \(\mathcal O(-E'_1-E'_2)\). Boundedness of the opposite marked families gives one integer \(k\ge2\) with

\[
kP-E'_1-E'_2\quad\text{ample on every opposite block.}
\tag{5}
\]

Set \(M=q(k+7)\). Exactly as in the one-center argument,

\[
A_1=MT-S_1,
\qquad A_2=(M+1)P-E'_1-E'_2
\tag{6}
\]

are ample Cartier divisors with common restriction \(MH-n\). The first assertion follows from the nefness of \(6qT-S_1\), and the second from (5). The cube of \(A_2\) is fixed by the opposite local data and \(M\); the first cube is

\[
A_1^3=M^3T^3-3M^2H^2+3M(Hn)-n^2.
\tag{7}
\]

Consequently, a fixed upper bound on \(T^3\) gives a bounded sum of compatible ample volumes. The [bounded-volume gluing criterion](k3-bounded-volume-gluing.md) then gives finitely many smoothing deformation classes in that subcollection.

## Root budget in the unbounded branch

Suppose instead that the ample-lift volumes are unbounded. The fixed-family passage and the anticanonical section filtration used in [the nonpositive many-plus-one theorem](k3-many-plus-one-nonpositive-finiteness.md) give a fixed first block and K3, ample lifts \(T_i\), and ample restrictions \(H_i\), such that

\[
N=-n=A-J\text{ is pseudoeffective},
\qquad
f^2=fN=0
\tag{8}
\]

for some nonzero nef limit \(f\). The class \(H_i\) keeps the opposite Fano index divisibility and volume, as well as the numerical inequality

\[
(H_i-N)^2=B^2\ge-4.
\tag{9}
\]

Here (9) follows from adjunction for the two disjoint smooth curves. As before, the fixed-fiber argument preserves these numerical data and does not assume a new opposite embedding on that fiber.

Choose any \(H_i\), denote it by \(H\), and write

\[
J=i_1j,\qquad H=i_2h,\qquad
v_1=J^2,\quad v_2=H^2,
\qquad
N=P_0+R,
\quad R=\sum_\gamma a_\gamma\Gamma_\gamma,
\quad t=\sum_\gamma a_\gamma.
\tag{10}
\]

The nef part satisfies \(P_0^2=0\), by (8). The first reduced-divisor inequality from [the normal degree bound](k3-pseudoeffective-normal-degree.md) is unchanged:

\[
v_1+2JP_0+P_0^2+JR\le2t.
\tag{11}
\]

It gives \(i_1=1\). Replacing the opposite bound \(-2\) by \(-4\) gives

\[
2(J+H)P_0+2(J+H)R\le v_2-v_1+4,
\qquad
2(1+i_2)t\le v_2-v_1+4.
\tag{12}
\]

The four opposite Fano volume bounds \(22,40,54,64\), together with \(v_1\ge2\), imply \(t\le7\). If \(t<7\), the [root coefficient theorem with nef part](k3-nef-part-root-mass.md) contradicts \(A^2\le0\). Thus only \(t=7\) remains.

Equality in the index bounds then forces one of the two numerical patterns

\[
(v_1,i_2,v_2)=(2,2,40)
\quad\text{or}\quad
(2,3,54).
\tag{13}
\]

Every inequality leading to (12) is an equality. Therefore

\[
P_0=0,
\quad JR=7,
\quad HR=7i_2,
\quad N^2=-16,
\quad A^2=0,
\quad B^2=-4,
\tag{14}
\]

and each root in the support of \(N\) satisfies

\[
J\Gamma_\gamma=1,
\qquad H\Gamma_\gamma=i_2.
\tag{15}
\]

The two opposite centers are therefore rational. The [integral mass-seven exclusion](k3-mass-seven-integral-exclusion.md) rules out integral root coefficients. The [fractional equality theorem](k3-fractional-root-equality.md) gives exactly eight mutually disjoint roots, with

\[
N=\frac32(\Gamma_1+\Gamma_2+\Gamma_3)
+\frac12(\Gamma_4+\cdots+\Gamma_8).
\tag{16}
\]

It remains to use the actual first ample lift; the K3 coefficient data alone allow this configuration.

## Exclusion by the actual ample lift

Write that lift in the first block's total-transform basis as

\[
T=a\pi_1^*(-K_{V_1})-\sum_{j=1}^{m}b_jE_j,
\qquad H=T|_S=aJ-\sum_{j=1}^{m}b_jC_j.
\tag{17}
\]

Every \(b_j>0\), by intersecting \(T\) with a generic fiber of the corresponding exceptional divisor away from subsequent centers.

For the three roots with coefficient \(3/2\), equations (15)–(16) give \(A\Gamma_r=-2\). Reducedness forces each to be a component of \(A\), disjoint from every other first center. Its intersection with (17) therefore gives

\[
i_2=a+2b_r,
\qquad a<i_2.
\tag{18}
\]

Now consider any of the five roots with coefficient \(1/2\). Its intersection with \(A\) is zero. If it were not a component of \(A\), each first center would meet it nonnegatively and their sum would be zero; hence all those intersections would vanish. Equation (17) would then give

\[
i_2=H\Gamma_r=aJ\Gamma_r=a,
\tag{19}
\]

contradicting (18). Thus all five of these roots are also first centers. The reduced divisor \(A\) contains all eight roots.

Remove them and put

\[
Z_0=A-\sum_{r=1}^8\Gamma_r.
\tag{20}
\]

This is effective and reduced. Since \(JA=J^2+JN=9\), it has \(JZ_0=1\). An integral ample class has positive integral degree on every irreducible component, so \(Z_0\) is one irreducible curve.

For the first three roots, \(Z_0\Gamma_r=0\); for the other five, \(Z_0\Gamma_r=2\). Since the eight roots are disjoint, equation (14) becomes

\[
0=A^2=Z_0^2-16+2\cdot10,
\qquad Z_0^2=-4.
\tag{21}
\]

This contradicts adjunction for an irreducible curve on a K3 surface. Thus the unique fractional mass-seven configuration cannot arise from an actually ample lift.

The unbounded-volume branch is impossible. Equation (7) and the bounded-volume gluing criterion finish the proof.

## Remaining format

This extends the nonpositive-center finiteness result from one opposite center to two opposite centers under the compatible-lift condition (3). The proof treats every residual decomposition of the square-six divisor in the sharp Nikulin configuration; it does not assume that residual divisor is irreducible.

The general many-plus-two format still permits unequal opposite exceptional coefficients, in which case the opposite Fano polarization need not lift to the first block. No bounded compatible polarization or replacement root budget for that situation is proved here. More opposite centers also give a larger coefficient budget and are not covered by this theorem.
