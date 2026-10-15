# Fano degree under a pseudoeffective negative normal

Date: 2026-10-16. Status: a proved reduction for actual K3 gluing data. With a reduced first center sum of nonpositive square and a pseudoeffective negative normal, the first smooth Picard-one Fano has index one and anticanonical volume two or four. The proof permits a nonzero nef part in the Zariski decomposition and therefore does not assume an irrational limiting nef ray. The two remaining volumes are not excluded.

## Statement

On a smooth projective K3 surface, let \(J,H\) be the restrictions of the anticanonical polarizations of smooth Picard-one Fano threefolds. Write their indices and volumes as

\[
J=i_1j,\qquad H=i_2h,\qquad
v_1=J^2,\qquad v_2=H^2,
\tag{1}
\]

where \(j,h\) are ample integral classes. Let \(A\) be a nonzero reduced effective divisor and \(C\) a smooth irreducible curve, with

\[
A^2\le0,
\qquad
N=A-J=H-C\quad\text{pseudoeffective}.
\tag{2}
\]

Then

\[
\boxed{i_1=1,\qquad v_1\in\{2,4\}.}
\tag{3}
\]

In the sequential many-plus-one gluing format, \(A\) is the sum of the first centers, \(C\) is the opposite center, and \(N=-n\). Independence of the center classes makes the smooth centers distinct; under the canonical identification of each strict K3 transform with the initial K3, their sum is reduced. No disjointness assumption is needed. The argument uses \(C^2\ge-2\), which holds for every smooth irreducible K3 curve, so the opposite center need not have genus at most one.

## Zariski decomposition

Take the rational Zariski decomposition

\[
N=P+R,
\qquad
P\text{ nef},
\qquad
R=\sum_{\gamma}a_\gamma\Gamma_\gamma\ge0,
\qquad
PR=0.
\tag{4}
\]

The intersection matrix of the distinct components \(\Gamma_\gamma\) is negative definite. On a K3 surface they are smooth rational curves of square \(-2\). Set

\[
t=\sum_\gamma a_\gamma,
\qquad K_R=-R^2.
\tag{5}
\]

Here the class \(N\) is integral, while the coefficients \(a_\gamma\) and both classes \(P,R\) may be fractional. In particular, neither the effectivity of \(N\) itself as an integral divisor nor the integrality of \(JR\) is assumed.

The case \(R=0\) is impossible: \(A=J+P\) would have positive square. Hence \(t>0\). For every component of \(R\), reducedness of \(A\) gives

\[
A\Gamma_\gamma\ge-2.
\tag{6}
\]

Indeed, if \(\Gamma_\gamma\) is not a component of \(A\), its intersection with \(A\) is nonnegative. If it is a component, its multiplicity is one, its own square contributes \(-2\), and the other components contribute nonnegatively.

Since \(PR=0\), equation (6) gives

\[
K_R=JR-AR\le JR+2t.
\tag{7}
\]

Expanding \(A=J+P+R\), the first inequality in (2) yields

\[
v_1+2JP+P^2+2JR\le K_R.
\tag{8}
\]

Combining (7) and (8),

\[
v_1+2JP+P^2+JR\le2t.
\tag{9}
\]

The index bound on every irreducible curve implies

\[
JR\ge i_1t,
\qquad HR\ge i_2t.
\tag{10}
\]

The terms \(JP\) and \(P^2\) are nonnegative. Therefore

\[
v_1\le(2-i_1)t.
\tag{11}
\]

Because \(v_1>0\), the first index must be one, and \(v_1\le t\).

## Opposite Fano bound

Using \(C=H-P-R\) and \(C^2\ge-2\), one also has

\[
K_R\le v_2-2HP+P^2-2HR+2.
\tag{12}
\]

Compare (8) and (12). The two occurrences of \(P^2\) cancel, giving

\[
2(J+H)P+2(J+H)R\le v_2-v_1+2.
\tag{13}
\]

Thus

\[
2(1+i_2)t\le v_2-v_1+2.
\tag{14}
\]

The standard smooth Picard-one Fano volume bounds, used in the [all-index treatment](k3-all-index-boundary.md), are

| Fano index \(i_2\) | Maximum anticanonical volume \(v_2\) | Consequence of (14) |
| --- | --- | --- |
| \(1\) | \(22\) | \(t\le(24-v_1)/4\) |
| \(2\) | \(40\) | \(t\le(42-v_1)/6\) |
| \(3\) | \(54\) | \(t\le(56-v_1)/8\) |
| \(4\) | \(64\) | \(t\le(66-v_1)/10\) |

As \(v_1\ge2\), all four cases give

\[
t\le\frac{27}{4}.
\tag{15}
\]

Together with \(v_1\le t\) and the evenness of the K3 lattice, this leaves only

\[
v_1\in\{2,4,6\}.
\tag{16}
\]

## Exclusion of volume six

Suppose \(v_1=6\). The sharper bounds in the table give

\[
6\le t\le\frac{25}{4}.
\tag{17}
\]

Use the integer

\[
m=JN=JP+JR\in\mathbf Z,
\tag{18}
\]

instead of assuming that \(JR\) is integral. Inequality (9) becomes

\[
6+JP+P^2+m\le2t,
\qquad m\ge JR\ge t.
\tag{19}
\]

If \(t>6\), then \(m\ge7\), contradicting \(2t\le25/2<13\). Hence \(t=6\), \(m=6\), and (19) forces \(JP=P^2=0\). Since \(J\) is ample and \(P\) is nef, \(JP=0\) implies \(P=0\).

Now \(R=N\) is an integral class and \(JR=t=6\). Equations (7)–(8) force equality throughout:

\[
K_R=18,
\qquad AR=-12=-2t,
\qquad J\Gamma_\gamma=1,
\qquad A\Gamma_\gamma=-2
\tag{20}
\]

for every component with positive coefficient. Each \(\Gamma_\gamma\) is therefore an isolated component of the reduced divisor \(A\); in particular, the roots in the support of \(R\) are mutually disjoint. Intersecting \(R=A-J\) with such a component gives

\[
-2a_\gamma=R\Gamma_\gamma=-3,
\qquad a_\gamma=\frac32.
\tag{21}
\]

Since their coefficients sum to six, there are exactly four of them. Thus

\[
N=\frac32(\Gamma_1+\Gamma_2+\Gamma_3+\Gamma_4),
\qquad
L=N-(\Gamma_1+\Gamma_2+\Gamma_3+\Gamma_4)
=\frac12\sum_{j=1}^4\Gamma_j
\tag{22}
\]

defines an integral class \(L\) with \(L^2=-2\) and \(JL=2>0\).

This is impossible on a K3 surface. Riemann–Roch makes either \(L\) or \(-L\) effective; the positive intersection with \(J\) excludes \(-L\). If an integral effective divisor represented \(L\), then its intersection \(L\Gamma_j=-1\) would force every \(\Gamma_j\) to occur in it. Subtracting all four curves would leave an effective divisor of class

\[
L-\sum_{j=1}^4\Gamma_j=-L,
\tag{23}
\]

contradicting \(J(-L)<0\). Equivalently, the unique effective rational representative in this negative definite support has half-integral coefficients. This excludes \(v_1=6\) and proves (3).

## Application and remaining case

For fixed bounded local families, the [many-plus-one bounded-volume theorem](k3-many-plus-one-bounded-volume.md) handles every fixed upper bound on the ample lift \(T^3\). On the complementary branch, the [anticanonical section-filtration theorem](k3-anticanonical-section-volume.md), after the accepted fixed-fiber passage, forces \(N=-n\) to be pseudoeffective. The present lemma then applies whenever the first center sum is reduced and has nonpositive square.

Consequently, in this branch the first Fano is a genus-two or genus-three index-one Fano. This reduction does not distinguish rational and irrational limiting nef rays, and it does not assert that either remaining degree actually admits unbounded gluing or infinitely many smoothing deformation classes.

The unresolved issue is now the actual geometry in these two degrees, together with the opposite Fano restrictions. The numerical upper bound \(t\le27/4\) is proved; a universal contrary lower bound such as \(t\ge7\) under the remaining hypotheses has not been proved here.

## Thirty-fifth-batch continuation

The residual first volumes two and four are now excluded in the stated many-plus-one escape problem by the [root-mass theorem](k3-nef-part-root-mass.md): if \(J\) is integral ample, \(N=P+R\) is integral pseudoeffective with \(P^2=0\), and \(J+N\) is reduced, then a negative-part coefficient sum \(t<7\) implies \((J+N)^2\ge J^2>0\). Its proof separately treats [integral coefficients](k3-integral-root-mass.md), [fractional negative part](k3-fractional-root-mass.md), and nonzero nef part, including elliptic fibrations without a section. The [actual gluing theorem](k3-many-plus-one-nonpositive-finiteness.md) supplies these hypotheses from unbounded lift volume and combines the contradiction with bounded-volume finiteness.
