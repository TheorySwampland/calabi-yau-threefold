# The obstruction to resetting a jet projection

Date: 2026-10-28. Status: new geometric obstruction to a bounded-cube reset and a sharp exponent limitation for the existing packing certificates, with complete arguments below; pending separate mathematical review. No absolute degree bound or new minimum movable class is produced.

The baseline [minimum-degree construction](minimum-degree-production.md) produces an actual rational map of degree $O(V^{3/4})$, outside an explicitly Hodge-bounded alternative, where $V$ is the minimum positive integral movable volume. The present continuation tests whether its small moving cube can be used as a new starting volume.

The strongest obstruction is geometric. A free nef-big divisor $H$ on a smooth $K$-trivial threefold produces an actual blowup carrying a nef-big line bundle $L$ with

$$
\boxed{L^3=1,\qquad
h^0(Y,kL)=\binom{k+2}{2}\quad(1\le k\le H^3+1).}
\tag{1}
$$

Every system in this range has surface image. Thus bounded nef cube on these blowups does not imply a uniform multiple defining a generically finite map. When $H$ is an actual free minimum selector, its trace on the Calabi–Yau source still equals $H$. Taking growing free multiples on a fixed source also makes (1) an unconditional obstruction to the proposed bounded-cube principle; it is not an unbounded-minimum or unbounded-Hodge example.

## A cube-one packing with delayed three-dimensional image

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$, and let $H$ be integral, nef and big, with $|H|$ free. Put $V=H^3$.

Choose general $S_1,S_2\in|H|$. Their intersection

$$
C=S_1\cap S_2
$$

is a smooth connected curve. Smoothness is Bertini; connectedness follows from its Koszul sequence and nef-big vanishing. Adjunction gives

$$
K_C\simeq 2H|_C,
\qquad g(C)=V+1=:g.
\tag{2}
$$

A non-Weierstrass point $p$ of a smooth complex curve of genus $g$ satisfies

$$
h^0(C,\mathcal O_C(kp))=1\qquad(1\le k\le g).
\tag{3}
$$

Such points form a nonempty open subset. One direct argument uses the Wronskian of a basis of canonical differentials: in characteristic zero it is not identically zero, so their vanishing sequence is $0,1,\ldots,g-1$ outside a finite set. Riemann–Roch then gives (3).

Choose $S_3\in|H|$ generally enough that

$$
Z=C\cap S_3=\{p_1,\ldots,p_V\}
\tag{4}
$$

consists of distinct transverse points, all non-Weierstrass on $C$. This is possible because $H|_C$ is free and the excluded set is finite. Fix $p=p_V$, put $Q=Z\setminus\{p\}$, and form

$$
a:Y=\operatorname{Bl}_QX\longrightarrow X,
\qquad L=a^*H-\sum_{i=1}^{V-1}E_i.
\tag{5}
$$

The strict transforms of the three selected sections have only the point $p$ as their common zero scheme on $Y$. Consequently $L$ is nef: for any integral curve one can choose a section whose divisor does not contain that curve, and its intersection is nonnegative. The point-blowup intersection formula gives

$$
L^3=H^3-(V-1)=1.
\tag{6}
$$

It is therefore big as well.

Blow up the last point:

$$
b:W=\operatorname{Bl}_ZX\longrightarrow Y,
\qquad E_p=b^{-1}(p)\simeq\mathbf P^2.
$$

The three sections now generate the line bundle

$$
A=(ab)^*H-\sum_{i=1}^{V}E_i.
$$

They define a morphism $g_W:W\to\mathbf P^2$ with $A=g_W^*\mathcal O_{\mathbf P^2}(1)$. At every point of $Z$, their three independent linear terms show that the corresponding exceptional plane maps isomorphically to $\mathbf P^2$. In particular $E_p$ is a section, and

$$
\boxed{b^*L=A+E_p.}
\tag{7}
$$

The fibre corresponding to $S_1=S_2=0$ is the strict transform of $C$, hence is isomorphic to $C$. A general fibre is likewise a smooth connected complete-intersection curve of genus $g$. After restricting to a neighbourhood of this smooth fibre, semicontinuity applied to the section $E_p$ shows that its point $p_\eta$ on the smooth generic curve $C_\eta$ is still non-Weierstrass. Thus

$$
H^0(C_\eta,\mathcal O_{C_\eta}(kp_\eta))
=\mathbf C(\mathbf P^2)
\qquad(1\le k\le g).
\tag{8}
$$

### No vertical pole is allowed

Equation (8) gives the sheaf identity

$$
\boxed{(g_W)_*\mathcal O_W(kE_p)=\mathcal O_{\mathbf P^2}
\qquad(1\le k\le g).}
\tag{9}
$$

Here the passage from a generic-fibre statement to a global sheaf statement is essential. A local section of the left side is a rational function on $W$ whose only allowed pole divisor is the horizontal section $E_p$. By (8), that rational function lies in the base field. If it had a pole along a prime divisor of the base, its pullback would have a pole along a vertical prime of $W$ dominating that divisor. Such a prime exists by properness and surjectivity and is not $E_p$. This is forbidden. Normality of $\mathbf P^2$ therefore makes the base function regular. Conversely every regular base function pulls back to an allowed section. This proves (9), including across singular fibres; no vertical fixed divisor is discarded.

Projection formula, (7), (9), and invariance of sections under the blowup $b$ now give

$$
H^0(Y,kL)
=H^0(W,kA+kE_p)
=H^0(\mathbf P^2,\mathcal O_{\mathbf P^2}(k))
\qquad(1\le k\le V+1).
\tag{10}
$$

More precisely, the system on $W$ is $kE_p+g_W^*|\mathcal O(k)|$. Its rational map factors through $g_W$, proving (1). Any multiple of $L$ giving a generically finite map must have

$$
\boxed{k\ge V+2.}
\tag{11}
$$

No assertion that the first such multiple is exactly $V+2$ is needed or made.

The construction bypasses the independent-jet dimension budget by using a special complete-intersection set of points and genuinely obtains cube one. The cost is visible in (10): the resulting sections retain a two-dimensional function field for an interval whose length grows with $V$. The canonical divisor of $Y$ is $2\sum E_i$, so $Y$ is not a smooth $K$-trivial model to which the minimum-selector theorem can simply be reapplied.

## A sharp limit of the existing weighted certificates

Return to an actual minimum selector $H$ and write

$$
V=H^3,\qquad c=c_2(X)H.
$$

The existing local-positivity argument supplies the following uniform nef certificates at very general points:

$$
a^*H-t\sum_{i=1}^NE_i\text{ is nef if }
t^3\le\min\left\{\frac V{27},\frac{V(N-1)^2}{N^3}\right\}
\quad(N\ge2),
\tag{12}
$$

and $t^3\le V/27$ for $N=1$. These are precisely the already-used EKL/Küchle bounds, not a new audit of them.

Consider the formal class of nonnegative weight vectors obtained from these uniform vectors on arbitrary finite supports by coordinate permutations, decreasing weights, convex combinations, and replacements

$$
t\longmapsto(tb_1,\ldots,tb_s),
\qquad b_j\ge0,
\qquad\sum_jb_j^3\le1.
\tag{13}
$$

This deliberately includes more vectors than one need claim geometrically realizable. It contains the product and unequal-cluster refinements supplied by [Roé–Ross, *An inequality between multipoint Seshadri constants*, Theorems 1.1 and 1.6](https://arxiv.org/pdf/0804.1662): a local nef weight vector on a blowup of $\mathbf P^3$, with hyperplane coefficient one, has nonnegative cube and therefore satisfies $\sum b_j^3\le1$. The barrier below applies even if optimal local projective-space packings are supplied.

For a weight vector $\mathbf t$, put

$$
D=V-\sum_i t_i^3,
\qquad T=\max_i t_i.
\tag{14}
$$

**Certificate lemma.** Every vector in the stated formal class satisfies

$$
\boxed{D\ge2T^3.}
\tag{15}
$$

For a uniform $N$-point vector, (12) gives $t^3\le V/(N+2)$ because

$$
(N+2)(N-1)^2=N^3-3N+2\le N^3.
$$

Thus $D=V-Nt^3\ge2t^3$. The one-point certificate has the same property. Decreasing or splitting weights as in (13) increases $D$ and does not increase $T$.

For a convex combination $\mathbf t=\sum_j\lambda_j\mathbf t^{(j)}$, convexity gives

$$
D\ge\sum_j\lambda_jD_j
\ge2\sum_j\lambda_jT_j^3
\ge2\left(\sum_j\lambda_jT_j\right)^3
\ge2T^3.
$$

This proves the lemma and also its extension to limits of the certificate class.

Suppose integer orders $m_i\ge t_i$ are imposed at the selected points. A six-section kernel is guaranteed by the length count and exact Riemann–Roch budget only when

$$
\sum_i m_i(m_i+1)(m_i+2)
\le V+\frac c2-36.
\tag{16}
$$

Under this sufficient budget, and with $T>0$, one obtains

$$
D+\frac c2
\ge3\sum_i t_i^2+2\sum_i t_i+36
\ge\frac{3(V-D)}T.
$$

Using (15) yields the exact restriction

$$
\boxed{
\left(D+\frac c2\right)D^{1/3}
\ge3\,2^{1/3}(V-D).
}
\tag{17}
$$

In particular, if $c\le C V^{3/4}$ for an absolute $C$, then

$$
\boxed{D\ge\delta_C V^{3/4}}
\tag{18}
$$

for a positive constant $\delta_C$. To see this, the case $D>V/2$ is immediate for $V\ge1$. Otherwise write $d=D/V^{3/4}$. Equation (17) gives

$$
(d+C/2)d^{1/3}\ge\frac32\,2^{1/3}.
$$

The left side is continuous and strictly increasing from zero, so $d$ is bounded below by a positive number depending only on $C$. The separate [complete-kernel Chern feedback](normal-selector-feedback.md#result) supplies $C=48$ for $V\ge27^4$ outside its Hodge-sum-$42$ alternative. Thus (18) applies in the remaining growing-volume sector, without discarding the Chern contribution to the jet budget.

Equation (18) is a lower bound for the **comparison cube** used to certify an upper bound on map degree. It is not a lower bound for the actual moving cube or degree of irrationality. Additional base geometry may make the moving cube much smaller. Dependent jet conditions may violate the sufficient length budget without destroying the section kernel, as the cube-one construction above illustrates. A new nef certificate may also lie outside the formal class. Those are genuine possible escapes; unequal weights or repeated use of the stated product rules alone do not improve the exponent in this comparison argument.

## Smoothing the coordinate sheaf does not preserve the saving

There is also a direct obstruction to replacing the high-jet map by a generated vector bundle on the original source. Let four sections $s_0,\ldots,s_3$ of $H$ have no common prime divisor and define a dominant rational map. Form

$$
0\longrightarrow\mathcal O_X(-H)
\xrightarrow{(s_0,\ldots,s_3)}\mathcal O_X^{\oplus4}
\longrightarrow\mathcal Q\longrightarrow0.
\tag{19}
$$

The quotient is a globally generated torsion-free rank-three sheaf. Torsion freeness follows from saturation: at every prime divisor at least one coordinate has order zero, so a rational multiple of the coordinate vector which is regular everywhere is already a regular multiple. On the open set where the coordinates do not vanish simultaneously, their kernel description recovers the original rational map from $\mathcal Q$.

Nevertheless its Chern class is fixed by the source line bundle:

$$
\boxed{c(\mathcal Q)=\frac1{1-H},\qquad
\int_Xc_3(\mathcal Q)=V.}
\tag{20}
$$

It does not equal the potentially much smaller moving degree. At a base point the quotient is not locally free. If the whole base is finite, the local length-one resolution gives depth two and $\mathcal Q$ is reflexive. With a curve base it can fail $S_2$ along that curve, so even reflexivity must not be assumed.

Any flat deformation on the fixed source that makes $\mathcal Q$ locally free preserves (20). If the resulting bundle is globally generated, the [Moretti–Rojas determinantal theorem](https://arxiv.org/html/2605.18469v1#S2.SS1) gives degree $V$ for four general sections. Thus smoothing this coordinate sheaf and applying the generated-bundle criterion does not retain the sublinear saving. Choosing new special sections with substantial base would reintroduce the original problem, and is not excluded by this statement.

## Remaining selection step

The low cube of a resolved subsystem is not the minimum movable volume of a new smooth Calabi–Yau model. The cube-one construction makes that distinction quantitative, while (17) shows where the current point-length and positivity estimates lose their exponent. The coordinate sheaf provides no automatic reset either: its top Chern number retains $V$.

An iteration would require new geometry that changes the source trace, controls a genuinely smaller lower field, produces unusually dependent jets together with a three-dimensional image, or constructs a nef comparison class outside the stated certificate class. None is established here. The unrestricted Hodge-sum proposition remains unresolved.
