# Degree-three generator bound from a Lefschetz pencil

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. A surface elementary transform removes the degree-three conormal remainder when $c_2(X)H<H^3$. A suitably chosen pencil includes its nodal members, making the resulting generator bound strict. No Picard-rank-one hypothesis or replacement of $H$ by a multiple is used.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $H$ be very ample. Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad R_k=H^0(X,kH),
\qquad F_k=\Omega_X^1(kH),\qquad B_k=H^1(X,F_k),
$$

$$
V_i=H^1(X,T_X(-iH)),\qquad v_i=\dim V_i,
\qquad G_3^{\mathrm{lin}}=B_3/(R_1B_2),
\qquad g_3^{\mathrm{lin}}=\dim G_3^{\mathrm{lin}}.
$$

Assume

$$
\boxed{c<V,\qquad V_2=0.}
\tag{1}
$$

Then

$$
\boxed{
g_3^{\mathrm{lin}}=0\quad\text{if }v_1=0,
\qquad
g_3^{\mathrm{lin}}\le v_1-1\quad\text{if }v_1>0.
}
\tag{2}
$$

In particular $v_1\le1$ forces $B_3=R_1B_2$. The Picard-marked quotient satisfies

$$
\dim\frac{B_3}{R_1B_2+R_3B_0}\le g_3^{\mathrm{lin}}.
\tag{3}
$$

The geometric input proved below is a pencil of smooth or nodal complete-intersection curves $C=S\cap T$ for which

$$
\boxed{H^0(C,T_X(-H)|_C)=0,
\qquad H^1(C,F_3|_C)=0.}
\tag{4}
$$

Only $c<V$ is needed for (4). The additional vanishing $V_2=0$ supplies the fixed source of the bilinear Koszul transgression used for (2).

For an actual very ample minimum movable-volume selector outside the fibred smooth-birational class, $c<V$ supplies $V_i=0$ for every $i\ge2$ by [ambient-negative-tangent-annihilator.md](ambient-negative-tangent-annihilator.md#vanishing-consequence-and-scope). Thus (2) applies throughout that range. It does not establish unconditional degree-three generation when $v_1\ge2$.

## A suitable surface net

Embed $X\subset\mathbf P^N$ by $H$, and let

$$
Z=\{(x,A):T_xX\subset A\}\subset X\times(\mathbf P^N)^*
$$

be its conormal incidence, with projection $p:Z\to(\mathbf P^N)^*$. It is smooth of dimension $N-1$. The dual variety $X^\vee=p(Z)$ is a hypersurface: positive dual defect would give negative Kodaira dimension, contradicting $K_X\simeq\mathcal O_X$. One may use [Tevelev, Theorem 6.19(b)](https://arxiv.org/pdf/math/0112028#page=98); its geometric input is that positive-dimensional general contact loci are linear spaces sweeping out $X$.

The projection $p$ is therefore generically finite onto its image. The closed set of hyperplanes with positive-dimensional contact locus has dimension at most $N-3$: its inverse image is proper in $Z$, hence has dimension at most $N-2$, while every fiber over that set has dimension at least one.

At $(x,A)$, the kernel of $dp$ is the kernel of the Hessian of a local defining function for $A\cap X$ on the threefold $X$. Indeed, the incidence equations are $f(x)=df_x=0$; differentiating them with the hyperplane fixed gives precisely $\operatorname{Hess}_x(f)(v,-)=0$. Let $Z_j$ be the closed locus where this kernel has dimension at least $j$. In characteristic zero, generic rank on each component gives

$$
\dim p(Z_j)\le N-1-j.
\tag{5}
$$

All these images are closed because $p$ is proper. Choose a general projective plane $\Lambda\subset(\mathbf P^N)^*$ avoiding the positive-contact image and $p(Z_2)$. Every surface section in this net then has isolated singularities with Hessian rank at least two. The analytic splitting lemma puts each such singularity in the form

$$
xy+z^{a+1}=0\qquad(a\ge1),
$$

so it is a Du Val singularity of type $A_a$. This argument allows arbitrary $a$; it does not invoke existence of an $A_1/A_2$-only net for the original embedding.

Also choose $\Lambda$ with transverse finite base locus and with $\Lambda\cap p(Z_1)$ finite. The latter contains every member with a non-$A_1$ singularity. Those finitely many surfaces have finitely many singular points, none in the net's base locus: a singular member at a base point would give a linear dependence among the three defining differentials, contradicting transversality.

Choose a smooth distinguished member $S=(s=0)$ of $\Lambda$ avoiding all these singular points. The quotient pencil $\Lambda/\langle s\rangle$ on $S$ can simultaneously be chosen Lefschetz. This is a dense open condition on the flag $(\Lambda,[s])$, by [SGA 7, Exposé XVII, Theorem 2.5.2 and Definition 2.2](https://grothendiecksga.com/read/sga7/en/17-2.html); the net conditions and the distinguished-member avoidance are also dense open conditions. Thus every curve $C_t=S\cap T_t$ is smooth or has one ordinary node.

Every surface in $\Lambda$ has only Du Val singularities. Moreover, if such a surface is singular at a point of $S$, its singularity there is $A_1$. These are the exact family properties needed below.

## The tangent surface

Fix a curve $C=C_t$ of this pencil, and suppose

$$
0\ne\xi\in H^0(C,T_X(-H)|_C).
\tag{6}
$$

Evaluating the differentials of $s,t$ on $\xi$ gives a constant pair $(a,b)\in\mathbf C^2$, since $C$ is connected and its complete-intersection normal bundle is $\mathcal O_C(H)^{\oplus2}$.

The pair is nonzero. Otherwise $\xi$ is tangent to $C$. For a nodal curve, a derivation lifts to the normalization with a zero at every point over a node. Since $\omega_C=\mathcal O_C(2H)$, the resulting twisted tangent sheaf on each normalized component is $\mathcal O(-3H)$, which has no section. The same calculation applies directly when $C$ is smooth.

The member

$$
S'=(bs-at=0)\in\Lambda
$$

is tangent to $\xi$ along $C$. If $C$ is smooth, $S'$ is smooth along $C$: a singular point of $S'$ on $C$ would make the two complete-intersection differentials dependent. If $C$ has a node $q$, its two differentials have rank one there. The nonzero constant normal pair belongs to that rank-one image, so the selected combination defining $S'$ has zero differential at $q$. The net choice makes this an $A_1$ singularity. All other singularities of $S'$ lie away from $C$.

Let $\pi:Y\to S'$ be the minimal resolution, and write $K=K_Y=\pi^*(H|_{S'})$. Du Val singularities are crepant and rational, so

$$
K^2=V,\qquad c_2(Y)=V+c.
\tag{7}
$$

For the second equality, resolution preserves $\chi(\mathcal O)$, every member of $|H|$ has $12\chi(\mathcal O_{S'})=2V+c$, and Noether's formula gives (7).

Set $\epsilon=0$ for a smooth $C$ and $\epsilon=1$ for a nodal $C$. Let $E=0$ in the first case and let $E$ be the exceptional $(-2)$-curve over $q$ in the second. The strict transform $\widetilde C$ is smooth and

$$
\widetilde C\sim K-E,\qquad K E=0,\qquad E^2=-2\epsilon.
\tag{8}
$$

## The node correction

In the nodal case, the analytic pair is

$$
S':xy+z^2=0,\qquad C:z=0.
$$

The chart $x=u$, $z=uv$, $y=-uv^2$ of the minimal resolution has $E=(u=0)$ and one branch of $\widetilde C=(v=0)$. Along that branch, $\partial_z$ lifts to $u^{-1}\partial_v$. The other branch has the same simple pole. A general vector tangent to $S'$ along $C$ has at worst these poles; its remaining component is regular. Thus $\xi$ lifts, after subtracting the two points of $E|_{\widetilde C}$ from its source, to a nonzero morphism

$$
\mathcal O_{\widetilde C}(K-E)
=\mathcal O_{\widetilde C}(\widetilde C)
\longrightarrow T_Y|_{\widetilde C}.
\tag{9}
$$

For a smooth $C$, (9) holds with $E=0$ without a pole correction. Saturate its image on the smooth curve. For some effective divisor $D$ on $\widetilde C$, duality gives a surjection

$$
\Omega_Y^1|_{\widetilde C}
\longrightarrow\mathcal O_{\widetilde C}(-\widetilde C-D).
$$

The elementary transform

$$
0\longrightarrow\mathcal F\longrightarrow\Omega_Y^1
\longrightarrow i_*\mathcal O_{\widetilde C}(-\widetilde C-D)
\longrightarrow0
\tag{10}
$$

is a rank-two vector bundle. The Chern-character formula for a line bundle supported on a smooth divisor, together with (7)–(8), yields

$$
c_1(\mathcal F)=E,\qquad
c_2(\mathcal F)=c-V+2\epsilon-\deg D,
$$

$$
\boxed{\Delta(\mathcal F)
=4(c-V)+10\epsilon-4\deg D.}
\tag{11}
$$

There is no remaining narrow interval at $c<V$. Threefold Riemann–Roch gives

$$
2V+c=12h^0(X,H),\qquad
V-c=3\bigl(V-4h^0(X,H)\bigr)\in3\mathbf Z.
\tag{12}
$$

Hence $c<V$ implies $V-c\ge3$. Equation (11) is negative even for $\epsilon=1$, when it is at most $-2$.

## Bogomolov–Sommese contradiction

Fix an ample divisor on $Y$. By the Bogomolov–Gieseker inequality, the negative discriminant in (11) makes $\mathcal F$ unstable. Let $L\subset\mathcal F$ be its saturated destabilizing line, with quotient $\mathcal I_Z(E-L)$. Put $A=2L-E$. Then

$$
A^2=-\Delta(\mathcal F)+4\operatorname{length}Z>0,
\qquad A\cdot P>0
$$

for the chosen ample divisor $P$. Surface Riemann–Roch therefore makes $A$ big: for large $m$, $K_Y-mA$ has negative $P$-degree and $\chi(mA)$ has positive quadratic growth. As $E$ is effective, $2L=A+E$ is big as well.

But $L\subset\mathcal F\subset\Omega_Y^1$ contradicts Bogomolov–Sommese vanishing, which gives $\kappa(L)\le1$. For the classical smooth statement, see [Jabbusch–Kebekus, Theorem 4.1](https://www.numdam.org/item/10.5802/aif.2673.pdf); the characteristic-zero Bogomolov–Gieseker inequality is also the input used in [ambient-negative-tangent-annihilator.md](ambient-negative-tangent-annihilator.md#extension-and-every-proper-prefix).

This excludes (6) for every curve in the chosen pencil. Gorenstein duality on $C$, using $\omega_C=\mathcal O_C(2H)$, gives

$$
H^1(C,F_3|_C)^*\simeq H^0(C,T_X(-H)|_C)=0,
$$

and proves (4), including the nodal members.

## The strict generator bound

For each pair $(s,t)$ of the pencil, tensor the complete-intersection Koszul resolution by $F_3$. The resulting two exact sequences are

$$
0\longrightarrow F_1\longrightarrow F_2^{\oplus2}
\longrightarrow F_3\mathcal I_C\longrightarrow0,
\qquad
0\longrightarrow F_3\mathcal I_C\longrightarrow F_3
\longrightarrow F_3|_C\longrightarrow0.
$$

Because $H^2(F_2)=V_2^*=0$ and (4) holds, their cohomology gives a surjection

$$
V_1^*=H^2(F_1)\longrightarrow
B_3/(sB_2+tB_2)\longrightarrow G_3^{\mathrm{lin}}.
\tag{13}
$$

Its dependence on $(s,t)$ is the canonical alternating bilinear transgression. Explicitly, on a fixed affine Čech cover choose a closed representative $a_\alpha$ for $\alpha\in H^2(F_1)$, and choose $\gamma_s(\alpha)$ bilinearly so that

$$
d\gamma_s(\alpha)=s a_\alpha\quad\text{in }\check C^2(F_2).
$$

Then the transgression is

$$
\tau(s,t)(\alpha)
=[s\gamma_t(\alpha)-t\gamma_s(\alpha)]
\quad\text{in }G_3^{\mathrm{lin}}.
\tag{14}
$$

Changes in the $\gamma$ choices contribute $R_1B_2$, and a change $a_\alpha\mapsto a_\alpha+db$ cancels after replacing $\gamma_s$ by $\gamma_s+sb$. Thus (14) is well defined and bilinear, as in the [quartic generator proof](lefschetz-pencil-obstruction-generator-bound.md#bilinear-transgression).

Fixing $s$ and lifting the pencil to a two-dimensional subspace of $R_1$ gives an everywhere surjective map

$$
\mathcal O_{\mathbf P^1}(-1)\otimes V_1^*
\longrightarrow
\mathcal O_{\mathbf P^1}\otimes G_3^{\mathrm{lin}}.
\tag{15}
$$

Equal positive ranks would produce a nowhere-vanishing determinant section of $\mathcal O_{\mathbf P^1}(v_1)$, which is impossible. This proves (2).

## Small tangent consequence

Impose the ordinary-family constant-rank and base-change hypotheses of [cubic-zero-quartic-obstruction.md](cubic-zero-quartic-obstruction.md), and assume

$$
V_i=0\ (i\ge2),\qquad
B_2=R_1B_1+R_2B_0.
\tag{16}
$$

If $c<V$ and $1\le v_1\le3$, equations (2)–(3) give

$$
g:=\dim\frac{B_3}{R_1B_2+R_3B_0}\le v_1-1\le2.
$$

The cited companion proves that at most two cubic generators leave no quartic obstruction on the cubic zero locus. Since $v_1>g$, that locus contains a nonzero direction, which integrates to a normal canonical Gorenstein Fano fourfold extension with normal bundle $H$.

This conclusion retains the actual degree-two generation hypothesis in (16). Neither that hypothesis nor existence of a nonzero $V_1$ follows from the present proof. For larger $v_1$, the strict cubic bound alone also does not remove the quartic obstruction on its zero locus.
