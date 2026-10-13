# A weighted D4 obstruction to nef restriction torsion

## Result

There exists a smooth projective rational surface \(S\) and a nef effective divisor \(D\) such that

\[
D=-K_S,\qquad D^2=0,\qquad p_a(D)=1,
\]

the reduced support \(B=D_{\mathrm{red}}\) is an SNC rational tree with affine \(\widetilde D_4\) intersection matrix, and

\[
\mathcal O_B(D)\simeq\mathcal O_B,
\qquad
\mathcal O_D(D)\text{ has infinite order in }\operatorname{Pic}(D).
\tag{1}
\]

Thus projectivity, nefness, the positive primitive kernel divisor, arithmetic genus one, and the identity \(\mathcal O_V(Z)\simeq L^{\otimes m_s}\) in [The intersection kernel of a resolved strong boundary](strong-boundary-kernel.md) do not by themselves prove torsion on the full weighted divisor. The example realizes that identity with \(V\) a neighborhood of \(B\), \(Z=D\), \(L=\mathcal O_S(D)|_V\), and \(m_s=1\).

The construction is entirely on a rational surface. It supplies neither the required compact projective Calabi–Yau threefold nor its saddle-node foliation, so it contradicts no claim with those additional hypotheses. Its role is to identify the precise missing restriction datum. The proof below is self-contained and pending independent review.

## Construction

Let \(\mathbb F_2\) be the second Hirzebruch surface, with negative section \(C\) and fiber class \(F\). Then

\[
C^2=-2,\qquad C\cdot F=1,\qquad F^2=0,
\qquad -K_{\mathbb F_2}=2C+4F.
\]

The complement of \(C\) is the total space of \(\mathcal O_{\mathbf P^1}(2)\). On its chart over the affine coordinate \(t\), write \(y\) for the fiber coordinate. Choose the four fibers \(F_0,F_1,F_2,F_3\) over \(t=0,1,2,3\).

Blow up the following eight distinct points, all disjoint from \(C\):

| Fiber coordinate \(t\) | Two values of \(y\) |
| --- | --- |
| \(0\) | \(-1,1\) |
| \(1\) | \(-1,1\) |
| \(2\) | \(-1,1\) |
| \(3\) | \(0,1\) |

Let \(S\to\mathbb F_2\) be this blowup and let \(F'_i\) be the strict transforms of the selected fibers. Retain \(C\) for its unchanged strict transform and set

\[
D=2C+F'_0+F'_1+F'_2+F'_3,
\qquad
B=C+F'_0+F'_1+F'_2+F'_3.
\tag{2}
\]

Each blown-up point has multiplicity one in \(2C+\sum_iF_i\). The canonical divisor formula therefore gives \(D=-K_S\).

Each \(F'_i\) has self-intersection \(-2\), meets \(C\) once, and is disjoint from the other \(F'_j\). The four intersection points on \(C\) are distinct. Hence \(B\) is an SNC rational tree, and

\[
D\cdot C=2(-2)+4=0,
\qquad
D\cdot F'_i=2-2=0.
\tag{3}
\]

For a real coefficient vector \((a,b_0,b_1,b_2,b_3)\), its intersection quadratic form is

\[
-2a^2-2\sum_i b_i^2+2a\sum_i b_i
=-2\sum_i\left(b_i-\frac a2\right)^2.
\]

Thus the matrix is negative semidefinite of corank one, and its primitive positive integral kernel vector is \((2,1,1,1,1)\), precisely the multiplicity vector of \(D\).

An irreducible curve outside \(B\) has nonnegative intersection with the effective divisor \(D\). Together with (3), this proves nefness. Since \(D\) is nonzero effective and \(D^2=0\), it has numerical dimension one. Finally, \(K_S=-D\) gives \(K_S\cdot D=0\) and \(p_a(D)=1\).

## The unique anticanonical section

An anticanonical section on \(\mathbb F_2\), written on the above chart, has the form

\[
q(t,y)=a y^2+b(t)y+c(t),
\qquad
a\in\mathbb C,\quad \deg b\le2,\quad\deg c\le4.
\tag{4}
\]

The degree bounds follow from the transition function of \(\mathcal O_{\mathbf P^1}(2)\); they also give the expected dimension \(1+3+5=9\). Sections of \(-K_S\) correspond exactly to sections (4) vanishing at the eight blown-up points.

For \(t=0,1,2\), subtracting \(q(t,-1)=0\) from \(q(t,1)=0\) gives \(b(t)=0\). Since \(\deg b\le2\), this forces \(b=0\). At \(t=3\), the two conditions \(q(3,0)=q(3,1)=0\) then give \(c(3)=a=0\). The other three fibers now imply \(c(0)=c(1)=c(2)=0\). Consequently,

\[
q(t,y)=\lambda\,t(t-1)(t-2)(t-3),
\qquad\lambda\in\mathbb C,
\]

and

\[
h^0(S,\mathcal O_S(D))=1.
\tag{5}
\]

The displayed section has divisor (2); its missing powers of \(y\) account for the multiplicity two along the infinity section \(C\).

Because \(S\) is rational, \(H^1(S,\mathcal O_S)=0\). In the exact sequence

\[
0\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_S(D)
\longrightarrow\mathcal O_D(D)
\longrightarrow0,
\]

the map on global sections between the first two terms is an isomorphism by (5). Therefore

\[
H^0(D,\mathcal O_D(D))=0.
\tag{6}
\]

In particular, \(\mathcal O_D(D)\) is nontrivial.

## The additive Picard parameter

Let \(\mathcal I\) be the ideal of \(B\) in \(D\). Since \(D-B=C\),

\[
\mathcal I
=\mathcal O_S(-B)/\mathcal O_S(-D)
\simeq\mathcal O_C(-B)
\simeq\mathcal O_{\mathbf P^1}(-2).
\tag{7}
\]

Moreover, \(2B\ge D\), so \(\mathcal I^2=0\). The unit sequence is

\[
1\longrightarrow1+\mathcal I
\longrightarrow\mathcal O_D^*
\longrightarrow\mathcal O_B^*
\longrightarrow1,
\qquad 1+\mathcal I\simeq(\mathcal I,+).
\]

The global units of the connected reduced projective tree \(B\) are constants and lift to \(D\). Since \(H^2(B,\mathcal I)=0\), this gives

\[
0\longrightarrow H^1(B,\mathcal I)
\longrightarrow\operatorname{Pic}(D)
\longrightarrow\operatorname{Pic}(B)
\longrightarrow0,
\qquad H^1(B,\mathcal I)\simeq(\mathbb C,+).
\tag{8}
\]

A multidegree-zero line bundle on an SNC rational tree is trivial: trivialize it on each component and remove the gluing constants successively along the tree. Equation (3) therefore gives \(\mathcal O_B(D)\simeq\mathcal O_B\). By (6), \(\mathcal O_D(D)\) represents a nonzero element of the additive group in (8). Multiplication by any positive integer is injective on that group, proving (1).

More generally, if \(Z\) is any nilpotent thickening of a connected projective SNC rational tree \(B\) over \(\mathbb C\), the finite logarithm identifies \(1+\mathcal I_{B/Z}\) with its additive nilpotent ideal. The same unit-sequence argument identifies

\[
\ker\bigl(\operatorname{Pic}(Z)\to\operatorname{Pic}(B)\bigr)
\simeq H^1(Z,\mathcal I_{B/Z}).
\tag{9}
\]

This is a complex vector group. Consequently, a multidegree-zero line bundle on such \(Z\) is torsion if and only if it is trivial. For the rational-tree case of the strong-boundary problem, asking for torsion on the weighted divisor does not weaken the missing assertion of triviality.

## Logarithmic connection and scope

Let \(L=\mathcal O_S(D)\), and let \(s_D\) be its canonical section. Declaring \(s_D\) horizontal defines a flat meromorphic connection on \(L\). If \(s_D=f e\) in a local holomorphic frame, its connection form is \(-df/f\). This connection is logarithmic along \(B\), has integer residues \((-2,-1,-1,-1,-1)\), and has trivial monodromy on \(S\setminus B\). Nevertheless, (1) holds.

Thus the existence of a logarithmic connection with rational residues, even with trivial complement monodromy, does not eliminate the nilpotent restriction class. This connection is not asserted to arise as the normal Bott connection of the required Calabi–Yau foliation.

For context, rational anticanonical configurations of this kind belong to the generalized Okamoto–Painlevé framework studied by [Saito–Takebe–Terajima, *Deformation of Okamoto–Painlevé pairs and Painlevé equations*](https://arxiv.org/pdf/math/0006026), J. Algebraic Geom. 11 (2002), 311–362. See Section 1, Definition 1.2, Figure 1 for the weighted \(\widetilde D_4\) configuration, and Table 2 for the additive Picard group. The explicit coordinates and calculation above do not rely on that classification.

The remaining Calabi–Yau question is therefore specific: determine whether the global nef normal bundle and the actual foliation force the vector-group class (9) to vanish. The present construction rules out a proof based solely on the projective surface, its nef boundary divisor, componentwise degrees, and the flat-line identity.
