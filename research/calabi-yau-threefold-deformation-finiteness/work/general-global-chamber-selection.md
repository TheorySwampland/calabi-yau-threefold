# Global cone obstruction at a finite-energy contact

Date: 2026-10-23.

Status: new necessary conditions on the global pseudoeffective and movable cones, and a rigorous obstruction to extending the preceding formal model over its full Chern-positive cone. The original deformation-finiteness problem remains unresolved. Independent mathematical review remains pending.

The [radical-face continuation](general-radical-face-attainment.md) isolates its effective part as a finite cone of independent prime divisors and contracts them by an actual crepant program. The surviving canonical-target face is entirely movable and has no nonzero actually effective class. Nef attainment and the zero-volume-slope implication remain open.

## Result

The [finite-energy construction](general-finite-energy-wall-selection.md) satisfies cubic transport, Riemann–Roch integrality, and Hodge index along an entire approaching sector. This note uses a condition absent from that construction: the square of a nef divisor on any marked model must pair nonnegatively with every pseudoeffective divisor on the common divisor space.

Let \(Z\) be a smooth projective Calabi–Yau threefold in the standing setup. Write \(P=\overline{\operatorname{Eff}}(Z)\) and \(K=\overline{\operatorname{Mov}}(Z)\). Let \(0\ne D\in K\) be nonbig, let \(H\) be ample on the seed model, and write \(a_\beta=-D\beta>0\), \(h_\beta=H\beta>0\) for the actual negative walls of \(D\). Assume

\[
\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2<\infty.
\tag{1}
\]

Define the symmetric bilinear form

\[
B_D(U,V)=D_ZUV+
\sum_{\beta\in J_D}W_\beta a_\beta(U\beta)(V\beta).
\tag{2}
\]

It is independent of a finite change of smooth marked seed model. Suppose additionally that

\[
\operatorname{vol}(D+tH)=o(t).
\tag{3}
\]

Then the following global assertions hold.

* \(D\in\operatorname{rad}B_D\), and \(B_D\) has at most one positive eigenvalue. If the negative wall set is nonempty, it has exactly one positive eigenvalue.
* For every \(U\in K\) and \(E\in P\),
  \[
  B_D(U,E)\ge0.
  \tag{4}
  \]
* For every ample \(H\), the functional \(B_D(H,-)\) is a supporting normal to \(P\) at \(D\). Its exposed face is exactly
  \[
  F_D=P\cap\operatorname{rad}B_D.
  \tag{5}
  \]
  The linear span of the normal cone to \(P\) at \(D\) contains \(\operatorname{im}B_D\), and consequently has dimension at least \(\operatorname{rank}B_D\).
* If \(J_D\) is infinite, \(B_D(U,U)>0\) for every nonzero big movable \(U\). If additionally \(\operatorname{Bir}(Z)\) is finite, the same strict inequality holds for every nonzero actually real-effective movable \(U\), and for every nonzero rational movable \(U\), using the accepted descent and semiampleness results.

For the preceding quartic model, \(B_D\) has rank three. Its full Chern-positive cone has only one supporting normal at \(D\). Therefore no geometric completion retaining that approaching sector can take this full cone as its pseudoeffective cone or its movable cone, even locally near \(D\). Adding more marked models does not remove this obstruction. The completion must exclude rational interior points of that cone arbitrarily close to \(D\).

Condition (3) is explicit. A zero Chern infimum by itself has not been shown to imply it. The theorem covers the quadratic finite-energy model and the sublinear-volume contacts in the preceding selection arguments; it does not assert attainment at every finite-energy contact.

## A limiting movable curve

For generic \(t>0\), let \(Y_t\) be the smooth marked model on which \(L_t=D+tH\) is ample. Its quadratic intersection form is

\[
Q_t(U,V)=L_{t,Z}UV+
\sum_{a_\beta>th_\beta}
W_\beta(a_\beta-th_\beta)(U\beta)(V\beta).
\tag{6}
\]

The effective wall vectors lie in a compact slice of the seed curve cone, so \(|U\beta|\le C_Uh_\beta\). The finite-energy hypothesis and dominated convergence give

\[
Q_t\longrightarrow B_D
\tag{7}
\]

as bilinear forms. Hodge index gives at most one positive eigenvalue in the limit. The finite-seed invariance proof is exactly the termwise cancellation in [the earlier cubic argument](general-cubic-wall-attainment.md#invariance-under-a-seed-change); convergence now holds on the entire divisor space.

There is a stronger first-order limit for the curve classes \(L_{t,Y_t}^2\), viewed as functionals on the common divisor space:

\[
L_{t,Y_t}^2
=B_D(D,-)+2tB_D(H,-)+o(t).
\tag{8}
\]

Here the error is in any fixed finite-dimensional norm. To prove (8), split the walls into the head \(a_\beta>th_\beta\) and tail \(a_\beta\le th_\beta\). Directly from (6),

\[
\begin{aligned}
Q_t(D,E)-B_D(D,E)
&=\sum_{\mathrm{tail}}W_\beta a_\beta^2(E\beta)\\
&\quad+t\left(D_ZHE+
\sum_{\mathrm{head}}W_\beta a_\beta h_\beta(E\beta)\right).
\end{aligned}
\tag{9}
\]

The tail divided by \(t\) is bounded in absolute value by

\[
C_E\sum_{\mathrm{tail}}W_\beta a_\beta h_\beta^2\longrightarrow0.
\tag{10}
\]

The bracket in (9) tends to \(B_D(H,E)\). Since \(L_t^2E=Q_t(D,E)+tQ_t(H,E)\), (7)–(10) prove (8).

For every \(E\in P\), its strict transform is pseudoeffective on \(Y_t\), and therefore

\[
L_{t,Y_t}^2E_{Y_t}\ge0.
\tag{11}
\]

This is a global positivity assertion: \(E\) need not be movable, nef, or in the same chamber as \(L_t\). For integral ample \(L_t\), a general complete-intersection curve can also be chosen away from the flopping loci, so its transported class is a movable curve class on the seed. Real classes follow by continuity.

Without (3), (8) still proves that \(B_D(D,-)\in P^\vee\). It also proves \(B_D(H,E)\ge0\) on the face \(\{E\in P:B_D(D,E)=0\}\). The stronger assertion (4) uses the vanishing of the leading functional.

## Zero first volume slope

Write \(f(t)=\operatorname{vol}(D+tH)\). The actual cubic formula and (1) give

\[
B_D(D,D)=\operatorname{vol}(D)=0.
\tag{12}
\]

For positive generic \(t\), \(f'(t)=3L_{t,Y_t}^2H\), and (8) gives

\[
f'(t)=3B_D(D,H)+6tB_D(H,H)+o(t).
\tag{13}
\]

The volume and its first two derivatives patch across the locally finite positive walls. Integrating from zero gives

\[
f(t)=3B_D(D,H)t+3B_D(H,H)t^2+o(t^2).
\tag{14}
\]

Thus (3) forces \(B_D(D,H)=0\). If there is a negative wall, then

\[
B_D(H,H)=D_ZH^2+
\sum_{J_D}W_\beta a_\beta h_\beta^2>0,
\tag{15}
\]

because \(D\) is pseudoeffective and \(H\) is ample. On the orthogonal complement of this positive vector, \(B_D\) is negative semidefinite. Equations (12)–(13) therefore put \(D\) in its radical. If there is no negative wall, the class is already nef. Then \(D^2H=0\), and \(D^2(H\pm\epsilon V)\ge0\) for every \(V\) and sufficiently small \(\epsilon>0\), proving \(D^2V=0\). Thus the same radical conclusion holds in that attained case.

Equation (8) now becomes

\[
\frac{L_{t,Y_t}^2}{2t}\longrightarrow B_D(H,-)\in P^\vee.
\tag{16}
\]

In particular, every nonattained contact satisfying (1) and (3) has exact positive quadratic leading volume:

\[
f(t)\sim3B_D(H,H)t^2.
\tag{17}
\]

## The global mixed cone inequality

The cone \(P\), as a closed cone of effective divisor classes, is unchanged under the common codimension-one identification between smooth marked models. The finite-energy condition can be expressed using any fixed norm on the curve space, so it persists after a finite seed change and after replacing the ample seed class.

Use any marked model \(Y\) and any ample class \(A\) on it. Invariance gives the same form \(B_D\). Since \(D\in\operatorname{rad}B_D\), the argument for (16) applies to \(D+tA\) and gives

\[
B_D(A,E)\ge0\qquad(E\in P).
\tag{18}
\]

Finite big-class descent makes each big movable class nef on a marked model. Approximating it there by ample classes proves (18) for every big movable class. Finally, big movable classes are dense in \(K\). This proves (4).

This step is precisely where a compatible cubic along a single sector is insufficient. The same limiting form must satisfy (18) simultaneously for the ample cones of all marked models and for the entire common pseudoeffective cone.

## The normal cone and its face

Use the inward-normal convention

\[
N_P(D)=\{\ell\in P^\vee:\ell(D)=0\}.
\tag{19}
\]

Equations (4) and \(D\in\operatorname{rad}B_D\) show that \(B_D(K,-)\subseteq N_P(D)\). The image of the open ample cone is open in the vector space \(\operatorname{im}B_D\). Hence

\[
\operatorname{im}B_D\subseteq\operatorname{span}N_P(D),
\qquad
\dim\operatorname{span}N_P(D)\ge\operatorname{rank}B_D.
\tag{20}
\]

Fix an ample \(H\). If \(E\in P\) satisfies \(B_D(H,E)=0\), then \(H\pm\epsilon V\) is movable for every fixed \(V\) and sufficiently small \(\epsilon>0\). Applying (4) to these two classes gives \(B_D(V,E)=0\). Thus \(E\in\operatorname{rad}B_D\), proving

\[
P\cap\ker B_D(H,-)=P\cap\operatorname{rad}B_D.
\tag{21}
\]

In particular, this exposed face is independent of the chosen ample class. Since \(K\subseteq P\), every normal in (19) is also a normal to \(K\) at \(D\). The rank bound therefore applies to both cones.

If \(\operatorname{rank}B_D=\rho-1\), then its radical is exactly \(\mathbb RD\), and (21) says that \(D\) spans an exposed extremal ray of the entire pseudoeffective cone. Its normal cone spans the full \((\rho-1)\)-dimensional space \(D^\perp\). Conversely, a contact at which the pseudoeffective normal cone is one-dimensional can satisfy (1) and (3) only if \(B_D\) has rank one. These are restrictions on the global boundary geometry, not rationality or attainment conclusions.

## A controlled null class stops the path

Assume \(J_D\) is infinite. Suppose that a nonzero movable class \(U\) becomes nef after finitely many flops and satisfies \(B_D(U,U)=0\). Use that nef model \(Y\) as seed. Then

\[
0=B_D(U,U)=D_YU_Y^2+
\sum_{\beta\in J_{D,Y}}W_\beta(-D_Y\beta)(U_Y\beta)^2.
\tag{22}
\]

Every term is nonnegative. Hence \(U_Y\beta=0\) for every negative \(D_Y\)-wall. All the infinitely many chambers approaching \(D\) are therefore incident to \(U\). Whenever the established local chamber theorem applies at \(U\), this is impossible.

For big movable \(U\), descent and local big-cone finiteness apply without a group assumption. Under finite \(\operatorname{Bir}(Z)\), the accepted rational or actually real-effective descent and semiampleness arguments give the required local fibration theorem. This proves the strict positivity assertions in the result.

Consequently \(F_D\cap K\) has no nonzero actually real-effective or rational point under finite birational group. The larger pseudoeffective face \(F_D\) may still contain fixed effective divisors; (22) does not make such divisors nef. Excluding those divisors, or using them in a divisorial reduction, would require an additional argument.

## Failure of the full Chern cone in the quartic model

Retain the notation of [the preceding construction](general-finite-energy-wall-selection.md). In embedding coordinates, \(D=(-1,0,0,0)\), \(H=(1,1,1,1)\), and

\[
B_D=M Q(D,-,-),\qquad \operatorname{rank}B_D=3.
\tag{23}
\]

Let \(C=\{v:c_n(v)\ge0\text{ for all }n\}\) be that construction's full Chern-positive cone. Put \(\ell_n=c_n/c_n(H)\). Then

\[
\ell_n(H)=1,\qquad \ell_n(D)>0,\qquad
\ell_n\longrightarrow\ell_4,
\tag{24}
\]

where \(\ell_4(v)=x_4\). The dual cone is the closed positive hull of the \(c_n\). In its slice normalized to take value one at \(H\), it is the closed convex hull of the \(\ell_n\). A point in that hull that vanishes at \(D\) must give zero limiting weight to each finite initial set, because every member of that set is strictly positive at \(D\). Its remaining mass lies arbitrarily near \(\ell_4\). Therefore

\[
N_C(D)=\mathbb R_{\ge0}\ell_4.
\tag{25}
\]

This contradicts the required rank-three normal cone if \(C\) is taken as either \(P\) or \(K\).

Already one ample class exhibits the incompatibility. With \(c_j=-\gamma_j>0\) for \(j=2,3,4\), polarization gives

\[
B_D(H,v)=\frac M6\bigl((c_3+c_4)x_2+(c_2+c_4)x_3+(c_2+c_3)x_4\bigr).
\tag{26}
\]

This is not a multiple of \(\ell_4\). It is negative on interior points of \(C\) arbitrarily close to \(D\). To see this explicitly, choose

\[
u=(0,-1,0,\epsilon),\qquad
0<\epsilon<\frac{c_3+c_4}{c_2+c_3}.
\tag{27}
\]

Then \(B_D(H,u)<0\). Since the \(r_4^n\) term dominates the \(r_2^n\) term, \(c_n(u)>0\) for every sufficiently large \(n\). All \(c_n(D)\) are positive. Thus, for every sufficiently small \(\delta>0\),

\[
E_\delta=D+\delta u\in\operatorname{int}C,
\qquad B_D(H,E_\delta)<0.
\tag{28}
\]

The uniform interior assertion follows because the normalized tail values tend to \(\delta\epsilon>0\), while the finitely many initial values remain positive. Rational divisor classes can be chosen arbitrarily close to each \(E_\delta\), preserving both strict inequalities. Hence there are rational interior points of \(C\), arbitrarily close to \(D\), that cannot be pseudoeffective in any completion retaining the constructed sector.

Additional marked models cannot fix (28): the functional in (26) is already forced as the limit of the existing sector's movable complete-intersection curves. The missing global cone must be narrower near \(D\). This is a global obstruction to the proposed full cone, not a Calabi–Yau counterexample or a proof that every narrower completion is impossible.

## Remaining geometric step

The global mixed inequality has converted the finite-energy limit into an actual supporting-curve constraint. It rules out treating Chern positivity, even for all rational points of the original cone, as a substitute for pseudoeffectivity and global nef descent. It also forces a sharp boundary face when the limiting form has large rank.

What is still missing is a geometric reason why the required face \(P\cap\operatorname{rad}B_D\) must contain a controlled movable class, or why such an irrational face with its required normal cone cannot occur under finite birational group. The formal construction can still contemplate a smaller cone with the necessary supporting normals. No result here establishes that such a smaller cone is realized, or that every possible smaller cone is excluded. The separate case of finite energy with nonzero first volume slope is governed only by the leading normal and facewise inequality following (11).
