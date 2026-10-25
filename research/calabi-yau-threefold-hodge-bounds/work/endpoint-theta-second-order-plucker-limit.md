# Endpoint theta second-order Plücker limit

Date: 2026-10-25. Status: proved obstruction to a proposed second-order dependence argument; pending separate mathematical review. The quadratic Plücker coefficients of the actual lifted theta determinants are already forced by the first-order scroll identities. Moreover, any pair of section-lifting extension classes on the curve integrates simultaneously to a two-parameter family of extensions. Neither statement constructs a common projective Calabi–Yau threefold.

## Result

Use the notation of the [boundary multiplication theorem](endpoint-theta-boundary-multiplication-defect.md) and [normal Gaussian factorization](endpoint-theta-normal-gaussian-factorization.md):

$$
A=M+P,\qquad T=H^0(C,M),\qquad
\mathcal D^*=
\ker\bigl[H^1(P-M)\longrightarrow T^*\otimes H^1(P)\bigr].
\tag{1}
$$

The two actual normal classes lie in $\mathcal D^*$. Write $x=\ell_1$, $y=\ell_2$, and choose the full lifted theta family in the form

$$
q_{uv}=a_ub_v-a_vb_u+xm_{uv}+yn_{uv},
\qquad u,v\in T.
\tag{2}
$$

Here $a_u|_C=f'u$, $b_u|_C=g'u$, and the classes of $m|_C,n|_C$ in the full-scroll quotient represent the two normal classes.

The usual quadratic Plücker relation, applied to the determinants in (2) and expanded to second order in $(x,y)$, gives

$$
\overline m\wedge\overline m=0,\qquad
\overline m\wedge\overline n=0,\qquad
\overline n\wedge\overline n=0
\quad\text{on }C.
\tag{3}
$$

All three identities already follow from the first-order scroll cocycle condition. In particular, the middle identity does not imply that the two normal classes are proportional.

More generally, for any two classes $\eta_1,\eta_2\in\mathcal D^*$, there exists a vector bundle on $C\times\mathbf A^2$ fitting into

$$
0\longrightarrow p_C^*P\longrightarrow\mathcal E
\longrightarrow p_C^*M\longrightarrow0
\tag{4}
$$

whose extension class is $z_1\eta_1+z_2\eta_2$, with every section of $T$ lifting simultaneously over $\mathbf A^2$. Its determinant is the fixed line bundle $p_C^*A$. Thus integrability of this family of restricted Lazarsfeld–Mukai extensions, even retaining all lifted residual sections, imposes no dependence on the pair.

## The actual second-order coefficient

Regard $a,b$ as $T^*$-valued ambient linear forms and $m,n$ as $\bigwedge^2T^*$-valued linear forms. The determinant tensor is

$$
D=a\wedge b.
$$

In the coordinate ring $R_X$ of the actual threefold, (2) says

$$
D=-xm-yn.
\tag{5}
$$

The identity $D\wedge D=0$ holds before taking the quotient by the threefold ideal. Substituting (5) gives the exact identity

$$
x^2m\wedge m+2xy\,m\wedge n+y^2n\wedge n=0
\quad\text{in }R_X.
\tag{6}
$$

Because $x,y$ form a regular sequence, the associated graded algebra for their ideal is

$$
\operatorname{gr}_{(x,y)}R_X
\simeq R_C[X,Y].
\tag{7}
$$

The three degree-two normal monomials $X^2,XY,Y^2$ are independent over $R_C$. Taking the degree-two associated-graded part of (6) proves (3).

This calculation retains the actual common threefold. Its limitation is that its output contains no new condition. Let $e$ be the local evaluation vector for $M$. The already established full-scroll identities are

$$
e\wedge\overline m=0,
\qquad e\wedge\overline n=0.
\tag{8}
$$

Since $M$ is globally generated, $e$ is nowhere zero. Locally there are vectors $\tau_1,\tau_2$ such that

$$
\overline m=e\wedge\tau_1,
\qquad\overline n=e\wedge\tau_2.
\tag{9}
$$

Every product in (3) therefore vanishes because it has the repeated exterior factor $e$. This holds for arbitrary independent full-scroll classes as well as dependent ones.

## Simultaneous integration of the curve extensions

Choose a trivializing cover for $P$ and $M$, with transition functions $p_{\alpha\beta}$ and $m_{\alpha\beta}$. Represent $\eta_i$ by upper-right transition entries $c_{i,\alpha\beta}$ satisfying the additive extension cocycle condition. Then

$$
G_{\alpha\beta}(z_1,z_2)=
\begin{pmatrix}
p_{\alpha\beta}&z_1c_{1,\alpha\beta}+z_2c_{2,\alpha\beta}\\
0&m_{\alpha\beta}
\end{pmatrix}
\tag{10}
$$

is a transition cocycle for every $(z_1,z_2)$. The upper-right entry in a product of two such matrices contains only terms linear in $z_1,z_2$; the product of any two strictly upper-right blocks is zero. The cocycle equations therefore hold exactly, with no second-order or higher correction. These matrices construct (4) algebraically over all of $\mathbf A^2$.

The hypothesis $\eta_i\in\mathcal D^*$ says that, for every $u\in T$, the product cocycle $\eta_i u$ is a coboundary in $P$. Choose its local primitives linearly in $u$. The sum of the two primitive systems, with coefficients $z_1,z_2$, gives a simultaneous lift

$$
\widetilde u\in H^0(C\times\mathbf A^2,\mathcal E)
\quad\text{for every }u\in T.
\tag{11}
$$

In particular the map on relative global sections to $T\otimes\mathcal O_{\mathbf A^2}$ is surjective. This is stronger than merely having a separate lift at each point of the parameter plane.

Taking determinants of two such lifted sections gives

$$
\det(\widetilde u,\widetilde v)
=z_1r_{1,uv}+z_2r_{2,uv},
\qquad r_{i,uv}\in H^0(C,A).
\tag{12}
$$

Indeed, in a local splitting of (4), their $M$ components are the fixed sections $u,v$, while their $P$ components have the form $z_1c_1(u)+z_2c_2(u)$ and $z_1c_1(v)+z_2c_2(v)$. The determinant is

$$
\sum_{i=1}^2 z_i\bigl(c_i(u)v-c_i(v)u\bigr).
$$

There is no quadratic parameter term: two $P$ components wedge to zero in the rank-one subbundle $P$.

The classes of $r_1,r_2$ in the full-scroll quotient are $\eta_1,\eta_2$. Changing the chosen lifts changes them by the trivial alternating tensors $u\xi(v)-v\xi(u)$, with $\xi:T\to H^0(P)$, exactly as in the boundary theorem. Thus prescribed representatives of the two classes can be obtained after such a change.

The determinants in (12) satisfy every four-index Plücker relation because they are minors of sections of one rank-two bundle. Comparing coefficients of $z_1^2,z_1z_2,z_2^2$ reproduces (3). Therefore these quadratic compatibility identities cannot distinguish independent extension classes from dependent ones.

## Formal extension over the exceptional divisor

The same limitation persists if one asks only for extension of the restricted bundle across successive formal neighborhoods of the exceptional divisor. In the notation of the normal-Gaussian theorem, let

$$
R=C\times\mathbf P^1,
\qquad N_{R/Z}=A\boxtimes\mathcal O(-1),
$$

and let an arbitrary pair of classes in $H^1(P-M)$ define

$$
0\longrightarrow P\boxtimes\mathcal O
\longrightarrow\mathcal V_R
\longrightarrow M\boxtimes\mathcal O(-1)
\longrightarrow0.
\tag{13}
$$

Then $\mathcal V_R$ extends as a vector bundle across every successive prescribed formal neighborhood of $R$ in $Z$. Its determinant can simultaneously be kept equal to the restriction of $\mathcal O_Z(R)$.

To see this, filter $\operatorname{End}(\mathcal V_R)$ by endomorphisms lowering or preserving the line subbundle in (13). The associated quotients are

$$
(P-M)\boxtimes\mathcal O(1),\qquad
\mathcal O_R^{\oplus2},\qquad
(M-P)\boxtimes\mathcal O(-1).
\tag{14}
$$

The $j$th conormal power is $A^{-j}\boxtimes\mathcal O(j)$. For $j\ge1$, tensoring (14) by this power makes every $\mathbf P^1$ degree nonnegative. The Künneth formula and the filtration therefore give

$$
H^2\bigl(R,\operatorname{End}(\mathcal V_R)
\otimes N_{R/Z}^{-j}\bigr)=0.
\tag{15}
$$

The same holds for the trace-free endomorphism bundle, which is a direct summand in characteristic zero. Local transition-matrix lifts across a square-zero thickening fail to satisfy the cocycle condition by a two-cocycle in precisely this endomorphism sheaf. Equation (15) permits correction and gluing; the trace-free version makes the correction with fixed determinant. Induction gives compatible extensions through all finite neighborhoods.

This is only a statement about extending the vector bundle and its determinant. It does not assert simultaneous extension of the two distinguished sections of the original elementary transform, of its quotient presentation, or of the chosen residual-section lifts. Those extra conditions are not measured by (15).

## What is still missing

There is no intrinsic Yoneda-square obstruction of the required kind for the pair in (1). Both classes belong to $\operatorname{Ext}^1_C(M,P)$, so they are not composable with one another as extensions with those source and target line bundles. If they are embedded as off-diagonal classes for $P\oplus M$, their products vanish at the cocycle level by the matrix calculation (10). Also $\operatorname{Ext}^2_C(M,P)=H^2(C,P-M)=0$.

The family (4) retains the restriction extension, its determinant, all residual sections, and their determinant identities. It does not retain an embedded deformation of the curve as the common linear section of a projective threefold. In particular it does not enforce the existence of conormal classes $\kappa_i$ arising from such a threefold and satisfying $\eta_i=j_P^*\kappa_i$.

A further second-order obstruction, if useful, must therefore use that embedded extension data or other equations of the threefold, rather than the coefficient of the ordinary determinant Plücker relation or the Yoneda product of the two curve extension classes alone. No rank bound for the actual normal pair is established here.
