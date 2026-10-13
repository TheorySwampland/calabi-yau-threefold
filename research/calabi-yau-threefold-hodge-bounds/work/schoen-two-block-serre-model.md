# Explicit model of the two-block Schoen smoothing

Research date: 2026-10-14. This is a new explicit degeneration argument, pending independent review. It supplies the geometric identification which was missing from the numerical comparison of the $(2,2)+(7,7)$ block smoothing. It uses arbitrary general cubic pencils; neither pencil is required to have a factored member.

## Result

The enlarged Schoen transition class, allowing projective flops and smooth projective deformations, contains a general smooth complete intersection

\[
Y\subset \operatorname{Bl}_p\mathbf P^3\times\mathbf P^2
\]

of divisor classes

\[
\boxed{2H-E+V,\qquad 2H-E+2V.}
\tag{1}
\]

Here $H$ is the pullback of a hyperplane in $\mathbf P^3$, $E$ is the exceptional divisor, and $V$ is the hyperplane class on the other $\mathbf P^2$. More precisely, a general Schoen threefold admits the chain

\[
X\ \xrightarrow{\text{flop }14\text{ curves}}\ X^+
\ \longrightarrow\ Z\ \rightsquigarrow\ Y,
\tag{2}
\]

where $X^+\to Z$ contracts the two diagonal blocks of sizes $7\times7$ and $2\times2$. There are 53 nodes and exceptional rank 16, so $Y$ has Hodge pair $(3,56)$.

The model (1) is an actual smoothing of this projective $Z$. The proof identifies both the central determinant and the local small-resolution rulings; it does not infer deformation equivalence from Hodge numbers or cubic forms.

## Pencil and split bundle

Let $A=B=\mathbf P^2$. Choose two general cubic pencils $(f_0,f_1)$ on $A$ and $(g_0,g_1)$ on $B$, with nine reduced transverse base points each and disjoint discriminant sets after identifying their parameter lines. Their incidence fiber product is the original smooth Schoen threefold. Partition their base loci as

\[
I=I_1\sqcup I_2,\quad |I_1|=7,\quad |I_2|=2,
\qquad
J=J_1\sqcup J_2,\quad |J_1|=7,\quad |J_2|=2.
\tag{3}
\]

Any two distinct points of $\mathbf P^2$ are a complete intersection of a line and a conic. Choose sections $u\in H^0(\mathcal O_A(1))$ and $v\in H^0(\mathcal O_A(2))$ cutting out $I_2$ transversely. Set

\[
E_A=\mathcal O_A(1)\oplus\mathcal O_A(2),
\qquad \sigma_A=(u,v).
\tag{4}
\]

The Koszul sequence gives

\[
0\longrightarrow\mathcal O_A
\xrightarrow{\sigma_A}E_A
\xrightarrow{\sigma_A\wedge(-)}I_{I_2}(3)
\longrightarrow0.
\tag{5}
\]

Since $H^1(\mathcal O_A)=0$, lift the two cubics to $\tau_0,\tau_1\in H^0(A,E_A)$ with

\[
\sigma_A\wedge\tau_i=f_i.
\tag{6}
\]

Likewise, take $E_B=\mathcal O_B(1)\oplus\mathcal O_B(2)$, a section $\sigma_B$ vanishing on $J_2$, and lifts $\upsilon_i$ with $\sigma_B\wedge\upsilon_i=g_i$.

This construction imposes no extra condition on either cubic pencil. In coordinates, (6) merely writes a cubic vanishing at the two chosen points as $u$ times a quadric minus $v$ times a linear form. The remaining seven base points and the pencil's singular members remain those of the originally chosen general pencil.

## Determinant family

View sections of $E_A\boxtimes E_B$ as $2\times2$ matrices in local frames, and define

\[
S=\sigma_A\otimes\sigma_B,
\qquad
\Psi=\tau_0\otimes\upsilon_1-\tau_1\otimes\upsilon_0.
\tag{7}
\]

For a general section $\Chi\in H^0(A\times B,E_A\boxtimes E_B)$, put

\[
\Phi_\epsilon=S+\epsilon\Psi+\epsilon^2\Chi.
\tag{8}
\]

For two matrices write $\operatorname{mix}(U,V)$ for the coefficient of $t$ in $\det(U+tV)$. Since $\det S=0$, the quotient

\[
\begin{aligned}
F_\epsilon:=\frac{\det\Phi_\epsilon}{\epsilon}
={}&f_0g_1-f_1g_0\\
&+\epsilon\bigl(\det\Psi+\operatorname{mix}(S,\Chi)\bigr)
+\epsilon^2\operatorname{mix}(\Psi,\Chi)+\epsilon^3\det\Chi
\end{aligned}
\tag{9}
\]

is a regular family of sections of $\mathcal O_{A\times B}(3,3)$. The identity in its constant term follows from

\[
\operatorname{mix}(a\otimes b,c\otimes d)=(a\wedge c)(b\wedge d).
\tag{10}
\]

Thus $\mathcal W=\{F_\epsilon=0\}$ is a flat bicubic family whose central fiber is exactly

\[
W_0=\{f_0g_1-f_1g_0=0\}.
\tag{11}
\]

By the original generic-pencil assumptions, $W_0$ has precisely the 81 ordinary double points indexed by $I\times J$. In particular, there are no additional singularities caused by coincident singular fibers.

## Diagonal smoothing

At a point of $I_2$, the vectors $\tau_0,\tau_1$ are linearly independent. Indeed, differentiating (6) at a zero of $\sigma_A$ shows that dependence would make the two differentials $df_0,df_1$ dependent, contrary to transversality of the pencil base points. The same applies to $\upsilon_0,\upsilon_1$ at $J_2$.

Consequently, at every point of $I_2\times J_2$, the matrix $\Psi$ is invertible. Since $S=0$ there, the coefficient of $\epsilon$ in (9) is $\det\Psi\ne0$. All four nodes in this block therefore smooth to first order.

At a point of $I_1\times J_1$, both distinguished sections are nonzero. The vanishing of $f_i,g_i$ implies $\tau_i\parallel\sigma_A$ and $\upsilon_i\parallel\sigma_B$, so $\Psi$ is proportional to $S$ and $\det\Psi=0$. However $\operatorname{mix}(S,\Chi)$ is a nonzero linear functional of the value of $\Chi$. The bundle $E_A\boxtimes E_B$ is globally generated, so a general $\Chi$ makes this value nonzero at all 49 points simultaneously. These nodes also smooth to first order.

Hence exactly the 53 desired diagonal nodes are smoothed in (9).

## Cross-block matrix and ruling

Near every grid point the four functions $f_0,f_1,g_0,g_1$ give local coordinates, up to multiplication by units and invertible linear changes. Set

\[
P=\begin{pmatrix}f_0&g_0\\f_1&g_1\end{pmatrix}.
\tag{12}
\]

The original Schoen resolution is the common-left-kernel incidence of $P$: it records the common pencil parameter annihilating both columns. Left-kernel incidence for $\operatorname{adj}P$ gives the opposite local ruling.

At $I_2\times J_1$, trivialize $E_A$ by $(\tau_0,\tau_1)$ and $E_B$ by $(\sigma_B,\eta_B)$. After normalizing the determinant frames, write

\[
\sigma_A=(f_1,-f_0),\qquad
\upsilon_i=c_i\sigma_B+g_i\eta_B.
\]

The second column of $\Phi_\epsilon$ is divisible by $\epsilon$. Dividing it by $\epsilon$ gives the regular matrix

\[
M_{21,\epsilon}=
\begin{pmatrix}
f_1+\epsilon c_1+\epsilon^2\chi_{11}&g_1+\epsilon\chi_{12}\\
-f_0-\epsilon c_0+\epsilon^2\chi_{21}&-g_0+\epsilon\chi_{22}
\end{pmatrix},
\tag{13}
\]

with determinant $F_\epsilon$ in the chosen local frame. At $\epsilon=0$, this is an invertible row transform of $P$. Thus its left-kernel resolution has the **original** Schoen ruling.

At $I_1\times J_2$, instead trivialize $E_A$ by $(\sigma_A,\eta_A)$ and $E_B$ by $(\upsilon_0,\upsilon_1)$. Write

\[
\tau_i=c_i\sigma_A+f_i\eta_A,\qquad
\sigma_B=(g_1,-g_0).
\]

The second row of $\Phi_\epsilon$ is divisible by $\epsilon$. Dividing it by $\epsilon$ gives

\[
M_{12,\epsilon}=
\begin{pmatrix}
g_1-\epsilon c_1+\epsilon^2\chi_{11}&-g_0+\epsilon c_0+\epsilon^2\chi_{12}\\
-f_1+\epsilon\chi_{21}&f_0+\epsilon\chi_{22}
\end{pmatrix}.
\tag{14}
\]

Its central matrix is $\operatorname{adj}P$, so the ruling is **opposite** to the Schoen ruling.

For each matrix (13) or (14), its four entries have independent differentials in the four spatial variables at the central point. The holomorphic inverse-function theorem makes these entries coordinates, uniformly with $\epsilon$. Their common zero is a unique transverse rank-zero point near that original node, for every sufficiently small $\epsilon$. Thus each cross-block node persists as an ordinary double point. There are 14 of each kind. Away from the 81 central nodes, compactness and openness of smoothness exclude additional singularities after shrinking the disk.

The complete central ruling data are therefore:

| Block | Size | Central partial resolution | Nearby bicubic |
| --- | --- | --- | --- |
| $I_1\times J_1$ | 49 | Node retained | Smooth |
| $I_2\times J_2$ | 4 | Node retained | Smooth |
| $I_2\times J_1$ | 14 | Original ruling | Node with incidence resolution |
| $I_1\times J_2$ | 14 | Flopped ruling | Node with incidence resolution |

This is the canonical two-block target from [schoen-flop-small-transition.md](schoen-flop-small-transition.md), with the order of the blocks chosen accordingly. Projectivity of the initial 14 flops and the subsequent block contraction follows from that explicit relative-divisor construction. Namikawa's underlying projective flop description is [Propositions 1.1–1.2](https://doi.org/10.1215/kjm/1250519897).

## Incidence and flat gluing

Use the quotient convention for $\mathbf P_A(E_A)$, with tautological quotient $\pi^*E_A\to\mathcal O(1)$. For $\epsilon\ne0$, the tensor $\Phi_\epsilon$ induces a section of

\[
\mathcal O_{\mathbf P_A(E_A)}(1)\boxtimes E_B.
\tag{15}
\]

Its zero scheme $Y_\epsilon$ is the left-kernel incidence resolution of $W_\epsilon$. It is an isomorphism over the rank-one locus and has a $\mathbf P^1$ over every rank-zero point. The preceding local coordinates show that these are precisely the 28 cross-block nodes and that the incidence variety is smooth.

One must not identify the desired central fiber with the naive closure of these incidences in the fixed projective bundle. That closure can acquire extra vertical components at a diagonal node. Instead, construct the simultaneous partial resolution as follows.

Choose pairwise disjoint neighborhoods of the 28 persistent singular sections of $\mathcal W\to\Delta$. In each neighborhood use (13) or (14) and replace the determinant variety by its left-kernel small resolution. These are products of the standard ordinary-double-point small resolution with the parameter disk, after the local coordinate change. Glue them to $\mathcal W$ minus the singular sections using the canonical isomorphism off the exceptional curve. The neighborhoods are disjoint and every overlap lies in this isomorphism locus, so the gluing gives a proper analytic family

\[
\mathcal Z\longrightarrow\mathcal W\longrightarrow\Delta.
\tag{16}
\]

It is flat: locally at a resolved cross node it is a product family, at a diagonal node it is the smoothing hypersurface (9), and elsewhere it is a smooth family. Its central fiber is exactly the projective partial resolution $Z$ in the table.

For $\epsilon\ne0$, division of a column in (13) does not change the left kernel. Division of a row in (14) changes its coordinates by an invertible diagonal matrix. Hence every local resolution in (16) agrees with the global incidence $Y_\epsilon$ for nonzero $\epsilon$. Both are canonically isomorphic to $W_\epsilon$ away from its nodes, so these local identifications glue. Thus the nearby fibers of (16) are the global incidence varieties $Y_\epsilon$.

Finally, $H^2(Z,\mathcal O_Z)=0$: $Z$ has rational singularities and has a small resolution by the strict Calabi–Yau threefold $X^+$. Therefore an ample line bundle on $Z$ extends across the small deformation (16), and remains ample after shrinking. The family can consequently be taken projective over the disk. This establishes smooth projective deformation equivalence, not merely a local analytic correspondence of nodes.

## Identification of the ambient space

Twisting a bundle does not change its projectivization, so

\[
\mathbf P_A(E_A)\simeq
\mathbf P_{\mathbf P^2}(\mathcal O\oplus\mathcal O(1))
\simeq\operatorname{Bl}_p\mathbf P^3.
\tag{17}
\]

Under the projection from $p$, the pullback of a hyperplane from the base $A$ is $L=H-E$. The tautological class of $\mathbf P(\mathcal O\oplus\mathcal O(1))$ is $H$. Undoing the twist by $\mathcal O_A(1)$ therefore identifies the tautological class $\xi$ of $\mathbf P_A(E_A)$ as

\[
\xi=H+L=2H-E.
\tag{18}
\]

Since $E_B=\mathcal O_B(1)\oplus\mathcal O_B(2)$, (15) splits into the two line bundles of classes $\xi+V$ and $\xi+2V$. Their zero scheme is exactly (1). For any fixed nonzero $\epsilon$, varying $\Chi$ in (8) ranges over the entire tensor-section space. Thus a general tensor gives a general member of this complete-intersection family. The smooth locus of the parameter space is a nonempty open subset of a vector space, hence connected; every smooth $Y_\epsilon$ constructed above is in that general smooth projective deformation class.

The other incidence construction, using $\mathbf P_B(E_B)$, switches the ruling at all 28 remaining nodes. It gives the opposite small-resolution phase. Both central ruling patterns arise from the Schoen model by flopping one of the two 14-curve cross blocks. Accordingly, either convention for the two-block phase is reachable; switching between the two incidence phases amounts to flopping the 28 remaining curves after the first smoothing.

## Scope

The decisive identification (1)–(2) is proved for the canonical $(7,7)+(2,2)$ realization, which is sufficient to place the general complete intersection in the enlarged Schoen closure. No classification of every two-block smoothing with additional negative rows or columns is needed or asserted here. Subsequent contractions of the complete intersection are a separate geometric step.
