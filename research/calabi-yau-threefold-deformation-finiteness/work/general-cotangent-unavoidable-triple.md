# An unavoidable triple point and its orbifold root

Date: 2026-10-27. Status: an explicit geometric obstruction to reducing every cotangent quotient problem to an exceptional tree. The construction and the argument excluding a flop are complete, pending independent mathematical review. This is a local quotient example, not a counterexample to the global deformation-finiteness question.

The [good-tree quotient theorem](general-cotangent-tree-quotient.md#result) requires the entire reduced crepant exceptional divisor to have no triple points. The example below shows that this premise cannot simply be obtained from all-Schur MCM or by choosing another smooth algebraic projective crepant resolution. Its contraction also identifies the additional stack structure that a general root argument must retain.

## Result

Consider the isolated Gorenstein quotient

\[
(X,0)=\bigl(\mathbf C^3/\mu _7(1,2,4),0\bigr).
\tag{UT1}
\]

Every reflexive Schur power of \(\Omega_X^{[1]}\) is MCM, and the tangent bundle on the puncture has a flat algebraic connection. Nevertheless its smooth algebraic projective crepant resolution is unique over \(X\). Its reduced exceptional fiber consists of three copies of \(\mathbb F_2\), with dual complex a filled triangle and with one ordinary triple point.

There is an actual crepant contraction from this resolution to the coarse space of

\[
\operatorname{Tot}K_{\mathbb P(1,2,4)}.
\tag{UT2}
\]

Here \(\mathbb P(1,2,4)\) means the smooth weighted projective stack. It has divisorial \(\mu _2\) inertia. The threefold coarse space in (UT2) has a curve of transverse \(A_1\) quotient singularities; its smooth canonical stack retains (UT2). Thus a final root need not be the canonical stack of its coarse surface, even when the original threefold singularity is isolated and all cotangent Schur powers are MCM.

The uniqueness statement is in the algebraic projective category used by the relative minimal-model argument below. No comparison with an arbitrary nonalgebraic analytic modification is needed for the obstruction.

## The quotient condition

Let \(A=\mathbf C[x,y,z]\) and \(R=A^{\mu _7}\), localized at the origin when appropriate. The weights in (UT1) are all prime to \(7\), so the group acts freely away from the origin. Their sum is \(7\), so the action preserves \(dx\wedge dy\wedge dz\).

For a polynomial representation \(W\) obtained from the standard cotangent representation by a Schur functor, the corresponding reflexive cotangent sheaf is

\[
\mathcal M_W=(A\otimes W)^{\mu _7}.
\tag{UT3}
\]

Indeed, the identification holds on the puncture by finite étale descent, and both sides are reflexive. The finite \(R\)-module \(A\) is MCM: an \(R\)-parameter sequence is an \(A\)-parameter sequence, and \(A\) is regular. The Reynolds operator makes (UT3) a direct summand of \(A\otimes W\), so (UT3) is MCM. The usual flat connection on \(\mathbf C^3\) descends on the puncture.

## A coherent basic triangulation

The quotient lattice and its positive cone are

\[
N=\mathbf Z^3+\mathbf Z\frac{(1,2,4)}7,
\qquad
\sigma=\mathbf R_{\geq0}^3.
\tag{UT4}
\]

For a readable list of points, multiply the height-one cross-section by \(7\). Write

\[
\begin{aligned}
e_1&=(7,0,0),&e_2&=(0,7,0),&e_3&=(0,0,7),\\
A&=(1,2,4),&B&=(2,4,1),&C&=(4,1,2).
\end{aligned}
\tag{UT5}
\]

The letters in (UT5) denote scaled vectors; their primitive rays in \(N\) are obtained by dividing by \(7\). Use the seven triangles

\[
ABC,\quad e_1e_2B,\quad e_2e_3A,\quad e_3e_1C,
\quad e_2AB,\quad e_3AC,\quad e_1BC.
\tag{UT6}
\]

Every determinant of the three scaled ray vectors of a triangle has absolute value \(49\). The covolume of \(N\) is \(1/7\), so the corresponding determinant in \(N\) has absolute value

\[
\frac{49}{7^3}\,7=1.
\tag{UT7}
\]

Consequently the fan over (UT6) is smooth. Every ray has height one, so its map

\[
f:Y\longrightarrow X
\tag{UT8}
\]

is crepant.

Projectivity can be seen directly, without a choice of a toric resolution theorem. Give the three exterior points height \(0\) and the three interior points height \(-1\). The supporting affine functions for three representatives of the triangles are as follows; cyclic permutations give the others.

| Triangle | Supporting function on the scaled cross-section | Positive slack at the other vertices |
| --- | --- | --- |
| \(ABC\) | \(-(x+y+z)/7\) | \(1,1,1\) |
| \(e_1e_2B\) | \(-z\) | \(7,3,1\) |
| \(e_2AB\) | \(-(3x+z)/7\) | \(3,1,1\) |

Thus (UT6) is exactly the lower coherent triangulation. The associated strictly convex integral support function, or a positive integral multiple of it, gives an \(f\)-ample toric line bundle. This proves projectivity of (UT8).

## The exceptional surface

There are precisely three exceptional prime divisors, denoted \(E_A,E_B,E_C\). The maximal cone \(ABC\) gives one point where all three meet transversely. Their pairwise intersections are the three toric curves corresponding to \(AB,BC,CA\). The exceptional fiber is therefore SNC, with dual complex one filled triangle.

For example, the complete fan of \(E_A\) has the four rays represented by \(B,C,e_3,e_2\) modulo \(A\). The relations

\[
B+e_3=2A,
\qquad C+e_2=2B
\tag{UT9}
\]

identify it as the fan of \(\mathbb F_2\). On this surface,

\[
E_A\cap E_B=S,
\qquad E_A\cap E_C=F,
\qquad S^2=-2,
\qquad F^2=0,
\qquad S\cdot F=1.
\tag{UT10}
\]

The other two toric boundary curves of \(E_A\) have classes \(S+2F\) and \(F\). The cyclic symmetry gives the same description for \(E_B,E_C\). In particular each double curve is the negative section on one of its components and a fiber on the other.

This example is compatible with the general exceptional rank identity: there are three surfaces, each of Picard number two, and three double curves. It is the no-triple premise that enabled the directed-tree argument in the earlier note.

## No small contraction

Every complete torus-invariant curve on \(Y\) moves in a family covering an exceptional surface. For the double curves, use their fiber description on the other component. For the remaining invariant curves, use either the ruling \(|F|\) or the basepoint-free system \(|S+2F|\) on \(\mathbb F_2\).

The fan of \(Y\) has full-dimensional convex support \(\sigma\). The toric cone theorem therefore says that its cone of complete curves is generated by its complete invariant curves; see [Cox–Little–Schenck, Theorem 6.3.20 and Corollary 6.3.21](https://web.ma.utexas.edu/users/ikmartin/pages/additional-pages/toric-page/documents/Toric-Varieties_Cox-Little-Schenck.pdf). All complete curves lie over the origin because \(X\) is affine and its puncture is unchanged. The same cone is consequently the relative cone \(\overline{\mathrm{NE}}(Y/X)\).

If a projective contraction over \(X\) contracted a nonzero face of this cone, that face would contain the class of one of the invariant curves. A line bundle defining the contraction has degree zero on the entire covering family of that class. Its exceptional locus therefore contains a surface. Hence

\[
Y\text{ has no nontrivial projective small contraction over }X.
\tag{UT11}
\]

Now let \(Y'\to X\) be another smooth algebraic projective crepant resolution. Both \(Y\) and \(Y'\) are terminal and \(\mathbf Q\)-factorial, and their canonical divisors are relatively nef. [Kawamata, Theorem 1](https://arxiv.org/pdf/0704.1013#page=1), factors their birational map over \(X\) into flops. A first nontrivial flop would require a small contraction of \(Y\), contradicting (UT11). Therefore

\[
Y'\simeq Y\quad\text{over }X.
\tag{UT12}
\]

In particular, neither all-Schur MCM nor the availability of projective flops can remove this triple point while preserving a smooth crepant model.

## The flat residue at the triple point

The triple point is also compatible with an actual logarithmic tangent connection. Let \(t_A,t_B,t_C\) be the coordinates of the smooth chart corresponding to \(ABC\), and put

\[
W=\frac17
\begin{pmatrix}
1&2&4\\
2&4&1\\
4&1&2
\end{pmatrix}.
\tag{UT13}
\]

On a finite torus cover, the original coordinates are monomials with exponent matrix \(W\). Write \(e_j=t_j\partial_{t_j}\) for the logarithmic frame. The descended flat connection has constant logarithmic residues

\[
R_j=W^{-1}\operatorname{diag}(W_{1j},W_{2j},W_{3j})W,
\qquad j=A,B,C.
\tag{UT14}
\]

These formulae are invariant under the covering group and hence describe the connection on the actual chart. They give

\[
[R_i,R_j]=0,
\qquad \operatorname{tr}R_j=1,
\qquad R_A+R_B+R_C=I.
\tag{UT15}
\]

Moreover \(R_i e_j=R_j e_i\), because the corresponding components in the original diagonal frame are products \(W_{ki}W_{kj}\). Thus both the torsion and the curvature vanish. The residues have eigenvalues \(1/7,2/7,4/7\) in a cyclic order; none is scalar.

The same monomial computation extends the connection to \(T_Y(-\log E)\) on every toric chart. At a nonexceptional coordinate divisor, replacing \(t\partial_t\) by \(\partial_t\) cancels its diagonal residue; the remaining terms are regular there. Poles occur only along \(E\).

Consequently a triple-point contradiction cannot follow from torsion-freeness, volume preservation, logarithmic extension, or even flatness alone. The restriction against meeting scalar residues applies only after scalarity has actually been proved.

## The contracted root

Keep the ray \(A\) and remove the rays \(B,C\). The resulting star subdivision of \(\sigma\) has cones

\[
Ae_1e_2,\qquad Ae_2e_3,\qquad Ae_3e_1.
\tag{UT16}
\]

Every cone in (UT6) lies in one of these cones. Hence there is an actual projective crepant contraction

\[
Y\longrightarrow Z\longrightarrow X.
\tag{UT17}
\]

Its stack description is particularly useful. Set

\[
\mathcal S=\mathbb P(1,2,4),
\qquad
\mathcal Z=\operatorname{Tot}\mathcal O_{\mathcal S}(-7)
=\operatorname{Tot}K_{\mathcal S}.
\tag{UT18}
\]

The quotient presentation of \(\mathcal Z\) uses weights \((1,2,4,-7)\) on \((x,y,z,t)\), with \((x,y,z)\ne0\). Its affinization ring is

\[
\bigoplus_{n\geq0}H^0\bigl(\mathcal S,\mathcal O(7n)\bigr)
=\mathbf C[x,y,z]^{\mu _7(1,2,4)}.
\tag{UT19}
\]

Off the zero section, the slice \(t=1\) leaves exactly the residual \(\mu _7\)-action. Thus its coarse space is the toric model \(Z\) in (UT17), and \(\mathcal Z\setminus\mathcal S=X\setminus\{0\}\).

The coarse surface \(S\) of \(\mathcal S\) is

\[
S=\mathbf P(1,1,2),
\tag{UT20}
\]

as follows by taking the second Veronese with coordinates \((x^2,y,z)\). Let \(D\subset S\) be the divisor \(x^2=0\). The stack canonical class satisfies

\[
K_{\mathcal S}=\pi^*\left(K_S+\frac12D\right).
\tag{UT21}
\]

Indeed, if \(H\) is the coarse rational hyperplane class and \(h=c_1\mathcal O_{\mathcal S}(1)\), then \(K_S=-4H\), \(D=H\), and \(\pi^*H=2h\). Formula (UT21) is therefore \(-7h=-7h\). The stack has generic stabilizer \(\mu _2\) along the divisor \(x=0\).

At a general point of this divisor, the \(\mu _2\)-action on the ambient threefold has weights

\[
(1,0,1).
\tag{UT22}
\]

Its coarse germ is \(A_1\times\mathbf C\). At the point with only \(z\ne0\), the stabilizer is \(\mu _4\) and the ambient weights are

\[
(1,2,1).
\tag{UT23}
\]

Thus all ambient stabilizers have fixed locus of codimension at least two. The stack \(\mathcal Z\) is the smooth canonical stack of its quotient coarse space, even though its zero section \(\mathcal S\) is not the canonical stack of the coarse surface \(S\).

## Consequence for the general route

The correct possible root is an effective smooth Fano stack whose coarse data are a klt log del Pezzo pair \((S,\Delta)\). Its weighted-projective uniformization must allow primitive positive weights that are not pairwise coprime. The example \((1,2,4)\) already requires this enlargement.

The [orbifold canonical-extension argument](general-crepant-triple-connection.md) addresses that enlarged root problem. It uses an actual Atiyah-class identity on the stack, rather than deducing an identity from a formal tensor model. Establishing such a quotient stack model and transporting the actual connection to it remain geometric tasks for a general singular or triple exceptional fiber.

For the source of stack curves in that extension, [Lehmann–Tanimoto, Theorem 4.1](https://arxiv.org/html/2609.37513v2#S4) supplies arbitrarily free **divisible** Campana curves on a weak Fano orbifold, from a fixed smooth curve which may have positive genus. Divisibility matters: the multiplicity inequality in the ordinary Campana definition alone does not produce a map from an ordinary curve to a root stack. No general orbifold rational-connectedness assertion is needed here.

The example does not obstruct the intended quotient conclusion: (UT1) is already a quotient. It obstructs the intervening claim that every relevant crepant exceptional fiber can be made into a smooth tree. Further work must accommodate genuine triple incidence and the resulting divisorial stack inertia, or use a mechanism that bypasses this exceptional geometry.
