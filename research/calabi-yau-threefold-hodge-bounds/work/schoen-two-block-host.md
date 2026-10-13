# Bounded host for a two-block Schoen smoothing

Research date: 2026-10-14. This is a new generalization of [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md), pending independent mathematical review. It gives explicit finite-type families of weak Fano hosts for every canonical two-block first successor of a general Schoen threefold, and identifies the extra flops needed for an arbitrary two-block phase. It does not identify the full movable cone of the resulting Calabi–Yau threefolds.

## Result

Fix two smoothable blocks with dimensions

\[
(a_1,b_1),(a_2,b_2),\qquad a_i,b_i\geq2,
\qquad a=a_1+a_2\leq9,\quad b=b_1+b_2\leq9.
\tag{1}
\]

Let $X$ be a general smooth Schoen threefold as in [schoen-flop-small-transition.md](schoen-flop-small-transition.md). Choose the $a$ active rows and $b$ active columns, flop the cross block $I_1\times J_2$, and contract the two diagonal blocks. The resulting nodal target has a smoothing in the deformation class of a general incidence threefold

\[
Y=Z(s)\subset V=\mathbf P_A(E_A)\times B,
\qquad s\in H^0\bigl(V,\mathcal O_{\mathbf P_A(E_A)}(1)\boxtimes E_B\bigr).
\tag{2}
\]

Here $A,B$ are smooth del Pezzo surfaces of degrees $a,b$, and the rank-two bundles satisfy

\[
\det E_A=-K_A,\quad c_2(E_A)=a_2,\quad h^0(E_A)=a_1+2,
\qquad
\det E_B=-K_B,\quad c_2(E_B)=b_2,\quad h^0(E_B)=b_1+2.
\tag{3}
\]

Both bundles are globally generated. With $\xi=\mathcal O_{\mathbf P_A(E_A)}(1)$, the projective bundle is a smooth weak Fano threefold with

\[
-K_{\mathbf P_A(E_A)}=2\xi,\qquad \xi^3=a_1.
\tag{4}
\]

The fivefold $V$ is also smooth weak Fano, hence a Mori dream space. The data in (2) form finitely many explicit finite-type families. There are at most 26 choices of degree, second-block size, and del Pezzo surface type on either side, hence at most 676 ordered construction types. These are family types, not a count of individual varieties or deformation classes.

Every two-block first successor after arbitrary projective flops of the fixed general $X$ has a deformation representative obtained from one of (2) by flopping a collection of at most

\[
81-ab\leq65
\tag{5}
\]

pairwise disjoint $(-1,-1)$-curves. Both endpoints of this simultaneous flop are projective. This statement concerns representatives of smoothing deformation classes; it does not claim that every member of a class has the incidence presentation.

The Hodge pair and the node count of the determinant contraction of (2) are

\[
\begin{aligned}
(h^{1,1}(Y),h^{2,1}(Y))
&=(21-a-b,\ 21+a_1b_1+a_2b_2-a-b),\\
N_{\det}&=a_1b_2+a_2b_1.
\end{aligned}
\tag{6}
\]

## Serre bundle

Contract the $a$ selected disjoint sections on the first rational elliptic surface. This gives the smooth del Pezzo surface $A$ of degree $a$ and an anticanonical pencil $(f_0,f_1)$ with reduced transverse base locus $I_1\sqcup I_2$. Contracting only the $a_1$ sections in $I_1$ instead shows that

\[
R=\operatorname{Bl}_{I_2}A
\]

is a smooth del Pezzo surface of degree $a_1\geq2$. The del Pezzo assertion follows from the same section-contraction calculation used in [schoen-forward-small-closure.md](schoen-forward-small-closure.md): the pullback of the anticanonical class is the elliptic fiber plus the selected disjoint sections, and its intersection is positive on every nonexceptional curve. This argument applies to the selected sections of the fixed general Schoen source, not just to an abstract general configuration.

Put $Z_A=I_2$ and $L=-K_A$. We construct

\[
0\longrightarrow\mathcal O_A
\xrightarrow{\sigma_A}E_A
\xrightarrow{\sigma_A\wedge(-)}I_{Z_A}\otimes L
\longrightarrow0.
\tag{7}
\]

The extension calculation is particularly simple here. Applying $\operatorname{Hom}(-,\mathcal O_A)$ to $0\to I_{Z_A}L\to L\to\mathcal O_{Z_A}L\to0$ and using $H^1(K_A)=0$ identifies

\[
\operatorname{Ext}^1(I_{Z_A}L,\mathcal O_A)
=\ker\left(\mathbf C^{a_2}\xrightarrow{\ \sum\ }\mathbf C\right).
\tag{8}
\]

The last map is dual to restriction of constants $H^0(\mathcal O_A)\to H^0(\mathcal O_{Z_A})$. A middle sheaf in (7) is locally free exactly when each local extension residue is nonzero: at a reduced point this is the familiar nontrivial extension of its maximal ideal by the local ring. There are vectors with every coordinate nonzero and sum zero precisely when $a_2\geq2$. This gives a locally free $E_A$ whose distinguished section vanishes exactly on $Z_A$. The construction is the standard Hartshorne–Serre extension mechanism; see [Arrondo, §1, exact sequence (3)](https://arxiv.org/html/math/0610015v1). His stated sufficient hypothesis $H^2(L^{-1})=0$ is not used here: this group is one-dimensional, and (8) handles its obstruction explicitly.

We next check global generation, which is essential for the determinant smoothing. Since $-K_R$ is basepoint free for degree at least two, $I_{Z_A}L$ is globally generated away from $Z_A$. At a point of $Z_A$, the restriction of $-K_R$ to the exceptional line is $\mathcal O_{\mathbf P^1}(1)$. A basepoint-free subspace of its sections spans its two-dimensional space of sections, so the global anticanonical sections generate the full two-dimensional cotangent fiber $I_{Z_A}L\otimes k(p)$. Nakayama's lemma proves global generation there as well.

Since $H^1(\mathcal O_A)=0$, every section of $I_{Z_A}L$ lifts through (7). Away from $Z_A$, these lifts together with $\sigma_A$ span $E_A$; at $Z_A$, the map on fibers from $E_A$ to $I_{Z_A}L$ is an isomorphism. Thus $E_A$ is globally generated. Finally,

\[
h^0(I_{Z_A}L)=h^0(-K_R)=a_1+1,
\qquad H^1(I_{Z_A}L)=H^2(I_{Z_A}L)=0,
\]

so (7) gives $h^0(E_A)=a_1+2$ and $H^i(E_A)=0$ for $i>0$. The same construction on $B$ gives $E_B$, its section $\sigma_B$, and all assertions in (3).

## Determinant smoothing

Lift the anticanonical pencils to sections $\tau_i$ and $\upsilon_i$ with

\[
\sigma_A\wedge\tau_i=f_i,
\qquad \sigma_B\wedge\upsilon_i=g_i.
\]

Define

\[
S=\sigma_A\otimes\sigma_B,\qquad
\Psi=\tau_0\otimes\upsilon_1-\tau_1\otimes\upsilon_0,
\qquad
\Phi_\epsilon=S+\epsilon\Psi+\epsilon^2\Chi,
\tag{9}
\]

where $\Chi$ is a general tensor section of $E_A\boxtimes E_B$. The regular anticanonical determinant family is

\[
\begin{aligned}
F_\epsilon=\frac{\det\Phi_\epsilon}{\epsilon}
={}&f_0g_1-f_1g_0
+\epsilon\bigl(\det\Psi+\operatorname{mix}(S,\Chi)\bigr)\\
&+\epsilon^2\operatorname{mix}(\Psi,\Chi)+\epsilon^3\det\Chi.
\end{aligned}
\tag{10}
\]

Its central member in $A\times B$ has precisely the $ab$ grid nodes. At $I_2\times J_2$, transversality of the pencils makes $\Psi$ invertible, so the first-order smoothing coefficient is nonzero. At $I_1\times J_1$, $S$ has rank one and $\Psi$ is proportional to it; global generation makes $\operatorname{mix}(S,\Chi)$ nonzero at all these points for general $\Chi$. Thus both diagonal blocks smooth.

The local matrix calculations (13)–(14) of [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) use only these sections, their wedge identities, and transverse pencil coordinates. They therefore apply without change on $A,B$. At $I_2\times J_1$, dividing one column by $\epsilon$ gives a regular local determinant matrix whose central left-kernel resolution is the original Schoen ruling. At $I_1\times J_2$, dividing one row by $\epsilon$ gives the adjugate pencil matrix, hence the flopped ruling. In each case the four matrix entries form local coordinates, so exactly one ordinary double point persists nearby.

Resolve just these persistent cross-block singular sections and glue to the identity away from them. This gives a flat proper analytic family whose central member is the canonical two-block target. For nonzero $\epsilon$, its fibers are the global incidence varieties of $\Phi_\epsilon$ in (2). One must use this local gluing: the naive central incidence closure can have additional vertical components at a smoothed diagonal node. The central target has $H^2(\mathcal O)=0$, so its ample bundle extends and the family is projective after shrinking. This proves the smoothing assertion in (2).

For fixed $\epsilon\ne0$, varying $\Chi$ ranges over all tensor sections. The smooth incidence locus is a nonempty connected open subset of the section space, so a general incidence member has this same smooth projective deformation class. The unique smoothing class of a terminal Calabi–Yau target, established in [small-smoothing-class.md](small-smoothing-class.md), then covers every smoothing of this canonical target.

## Incidence geometry

Use the quotient convention for $\mathbf P_A(E_A)$. The tensor section induces a section of the rank-two bundle

\[
\mathcal F=\mathcal O_{\mathbf P_A(E_A)}(1)\boxtimes E_B
\]

on $V$. Adjunction gives $K_Y=0$, since

\[
K_V=-2\xi+K_B,
\qquad \det\mathcal F=2\xi-K_B.
\]

For completeness, strictness also follows directly from the Koszul sequence. The bundle $\mathcal F^*=\mathcal O(-\xi)\boxtimes E_B^*$ has zero cohomology because $\mathcal O(-\xi)$ has zero direct images on the projective-line fibers, while $\det\mathcal F^*=K_V$. Since $V$ is rational, the Koszul sequence gives $h^0(\mathcal O_Y)=h^3(\mathcal O_Y)=1$ and $h^1(\mathcal O_Y)=h^2(\mathcal O_Y)=0$.

A general tensor section is transverse to the rank stratification. Its determinant is therefore anticanonical in $A\times B$, smooth away from the rank-zero points, with an ordinary double point at each rank-zero point. Their number is

\[
\begin{aligned}
\int_{A\times B}c_4(E_A\boxtimes E_B)
&=c_2(E_A)c_1(E_B)^2+c_1(E_A)^2c_2(E_B)-2c_2(E_A)c_2(E_B)\\
&=a_2b+ab_2-2a_2b_2
=a_1b_2+a_2b_1.
\end{aligned}
\tag{11}
\]

The incidence projection is a small resolution of these nodes. Formula (6) follows from the first transition's exceptional rank $a+b-2$ and its node count $a_1b_1+a_2b_2$. Smoothing the determinant to a general anticanonical member of $A\times B$ gives a further small transition of exceptional rank one: the anticanonical member has $h^{1,1}=20-a-b$ by Lefschetz. This is a uniform further arrow, not a description of every arrow leaving $Y$.

## Weak Fano host and finite family

The canonical bundle formula for a rank-two projective bundle gives (4). Global generation of $E_A$ makes $\xi$ nef, and the projective bundle relation gives

\[
\int_{\mathbf P_A(E_A)}\xi^3
=\int_A\bigl(c_1(E_A)^2-c_2(E_A)\bigr)=a-a_2=a_1>0.
\]

Thus $-K_{\mathbf P_A(E_A)}$ is nef and big. The product $V$ is weak Fano too; in particular

\[
(-K_V)^5=80a_1b\leq5040.
\tag{12}
\]

Every smooth weak Fano variety is of Fano type: write its big anticanonical divisor as $A_0+D$ with $A_0$ ample and $D$ effective, then take a sufficiently small positive boundary $\delta D$. The pair is klt and $-(K+\delta D)=(1-\delta)(-K)+\delta A_0$ is ample. Hence each host is a Mori dream space by [Birkar–Cascini–Hacon–McKernan, arXiv v2, Corollary 1.3.1](https://arxiv.org/html/math/0610203v2#S1.SS3). It has finitely many ambient small modifications and Mori chambers.

Boundedness here comes from the explicit construction, without a semistability assumption on $E_A$. For each $4\leq a\leq9$, smooth del Pezzo surfaces of degree $a$ have their standard finite-type parameter families: blowups of $\mathbf P^2$ at $9-a$ points in the del Pezzo locus, together with $\mathbf P^1\times\mathbf P^1$ in degree eight. Choose $a_2\in\{2,\ldots,a-2\}$ ordered distinct points, and impose that their blowup is del Pezzo. This is an open condition in a finite-type configuration family. Over it, the extension spaces (8) have constant dimension $a_2-1$. The allowed extension classes form the open locus in their projectivization with all residues nonzero. Relative extensions, after a finite cover by parameter charts, supply a finite-type family of the bundles in (7).

There are $\sum_{a=4}^9(a-3)=21$ degree/size choices, with five extra choices for the second degree-eight surface type, giving 26 construction types per side. Taking pairs and then their tensor-section spaces, of constant dimension

\[
(a_1+2)(b_1+2)\leq81,
\]

gives the claimed finite-type host and incidence families. Restricting to the smooth incidence locus gives smooth projective families. In particular their fibers represent only finitely many smooth deformation classes. This conclusion is about these incidence representatives and does not bound all varieties in the same unpolarized deformation classes.

## Extra phase

For an arbitrary two-block contraction on a projective minimal model of the fixed general $X$, the classification in [schoen-flop-small-transition.md](schoen-flop-small-transition.md) supplies one containing grid of at most $9\times9$ pairwise disjoint $(-1,-1)$-curves. The contraction target is obtained by flopping the negative set $M$ and contracting the zero set

\[
Q=(I_1\times J_1)\sqcup(I_2\times J_2).
\]

Order the two block values so that the negative set inside the active $a\times b$ grid is precisely $M_{\mathrm{can}}=I_1\times J_2$. Then

\[
M=M_{\mathrm{can}}\sqcup F,
\qquad F\cap\bigl((I_1\sqcup I_2)\times(J_1\sqcup J_2)\bigr)=\varnothing.
\]

Thus $|F|\leq81-ab$. The curves in $F$ are disjoint from $Q$ and from the canonical flop locus. Flopping them before or after contracting $Q$ gives the actual and canonical nodal targets; both are projective.

Each such curve persists uniquely under a sufficiently small smoothing of the canonical target, since its normal bundle is $\mathcal O(-1)^{\oplus2}$ and both $H^0$ and $H^1$ of that normal bundle vanish. The resulting curves remain disjoint with the same normal bundle. Their local simultaneous flops glue to the identity elsewhere in the family. The central flopped family is the actual nodal target, whose $H^2(\mathcal O)$ also vanishes; its ample bundle extends. Consequently both nearby smooth endpoints are projective and differ by the simultaneous flop of these $|F|$ curves. Uniqueness of the smoothing class of the actual nodal target proves the representative-level assertion (5).

The two canonical incidence choices, using $\mathbf P_A(E_A)$ or $\mathbf P_B(E_B)$, already give projective phases related by flopping all $a_1b_2+a_2b_1$ determinant curves. The set $F$ describes the additional phases caused by negative rows or columns outside the two active blocks. It is not claimed that these extra phases themselves embed as (2).

## Remaining closure problem

The construction controls every two-block first successor up to a bounded number of explicitly identified initial flops and supplies bounded weak Fano hosts for the canonical representatives. Three-block and four-block smoothings have not been given analogous hosts here.

Even for (2), finite ambient Mori chambers do not imply finite Calabi–Yau Mori chambers. The zero locus has codimension two and its defining bundle is globally generated rather than necessarily ample; no theorem equating its nef or movable cone with an ambient cone has been established. A Calabi–Yau flop might therefore leave the displayed ambient models. A complete description of this restriction map, or another mechanism controlling those additional flops and their contraction targets, is the remaining requirement for an all-branch closure theorem.
