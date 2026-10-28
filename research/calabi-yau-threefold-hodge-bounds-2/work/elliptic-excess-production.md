# Changing the actual jet pencil to control elliptic image excess

Date: 2026-10-28. Starting state: `609cf17`. Status: a proved operation on the actual section space, pending separate mathematical review. Partial deletion of the prescribed jet points removes the quartic nonruled image for the new pencil while preserving field inclusion. It does not bound the cubic fixed divisor or force the new field to remain proper. The unrestricted Hodge bound remains open in this route.

## Result

Let $H$ be the actual nef-big minimum positive integral movable-volume selector on a smooth strict Calabi–Yau threefold $X$, in the inherited nonfibred smooth flop class. Set

$$
F=\mathbf C(X),\qquad V=H^3,\qquad c=c_2(X)H\ge0,
\qquad m=\lfloor V^{1/4}\rfloor\ge27,
\qquad D_m=m(m+1)(m+2).
$$

Exclude the inherited bounded alternatives in [jet-adjoint-section-field.md](jet-adjoint-section-field.md). The following operation uses the actual current one-fewer-point count:

$$
N_{\mathrm{old}}=\left\lfloor\frac{V-36}{D_m}\right\rfloor-1.
\tag{1}
$$

Delete twenty of those actual points, leaving

$$
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor-21.
\tag{2}
$$

Keep the same multiplicity $m$, form the full surviving-jet space $U$, its full base ideal $\mathfrak b$, and the full adjoint space

$$
U=H^0(X,H\otimes I_Q^m),\qquad
A=H^0(X,H\otimes\mathcal J(\mathfrak b)).
\tag{3}
$$

Choose a new general pencil in this $U$. If $S$ is its resolved geometric generic surface, $p=p_g(S)$, and $v=\operatorname{vol}(K_S)$, then

$$
\boxed{0<v<29V^{3/4},\qquad v<8p-16.}
\tag{4}
$$

Consequently the actual complete canonical degree $d_{\mathrm{new}}$ is at most seven, and is at most three when the geometric generic canonical image is nonruled. Its global canonical field satisfies

$$
\boxed{
R_{\mathrm{old}}\subseteq R_{\mathrm{new}}\subseteq F,
\qquad
d_{\mathrm{new}}=[F:R_{\mathrm{new}}]\mid [F:R_{\mathrm{old}}].
}
\tag{5}
$$

For an old quartic elliptic field, the new outcome is therefore birational, quadratic, or the same quartic field equipped with a newly produced pencil whose geometric generic canonical image is ruled. The quadratic outcome has $V<256^4$ by the inherited finite-group packing theorem with the adjusted point count below. For an old cubic elliptic field, the new field is either $F$ or the same cubic field; in the latter case the properly elliptic branch and its forced fixed divisor may persist.

The companion [jet-adjoint-excess-control.md](jet-adjoint-excess-control.md) proves the same operation starting with the older count $\lfloor(V-186)/D_m\rfloor$ and deleting twenty-one points. The difference between twenty and twenty-one is deliberate. No assertion concerning source-prime contraction at one point count is imported into the other.

## Exact excess budget

For any of these actual point configurations for which the inherited positivity construction applies, put

$$
R_0=V-ND_m,
\qquad
\delta_{\mathrm{adj}}
=h^0(X,H\otimes I_Q^{m-2})-\dim A.
$$

The full adjoint-section calculation gives

$$
0\le\delta_{\mathrm{adj}}\le Nm^2,
\qquad
p=\frac{R_0}{6}+\frac c{12}+Nm^2-1-\delta_{\mathrm{adj}},
\qquad
v\le R_0+N(7m^2-2m).
\tag{6}
$$

These expressions retain the full multiplier ideal. They do not assume that its only conditions are the prescribed point jets. In particular, $\delta_{\mathrm{adj}}$ includes the loss caused by genuine base curves or other divisorial valuations of the base ideal.

Suppose the actual canonical image is nonruled of degree four. Let $L$ be its generated birational image polarization and define its actual degree excess by

$$
\eta=L^2-(2p-4).
$$

The canonical-image inequality gives $\eta\ge0$; for the properly elliptic case, [elliptic-target-production.md](elliptic-target-production.md) gives $\eta\ge1$. Since $4L^2\le v$, (6) yields the exact useful upper budget

$$
\boxed{
\eta\le
2\delta_{\mathrm{adj}}
-N\left(\frac{m^2}{4}+\frac m2\right)
-\frac{R_0}{12}-\frac c6+6.
}
\tag{7}
$$

For example, the properly elliptic quartic branch requires

$$
\delta_{\mathrm{adj}}
\ge N\left(\frac{m^2}{8}+\frac m4\right)
+\frac{R_0}{24}+\frac c{12}-\frac52.
\tag{8}
$$

Thus this branch needs substantial actual adjoint loss. No uniform estimate improving $\delta_{\mathrm{adj}}\le Nm^2$ enough to contradict (8) for the original point count is proved here. The operation below changes the genuine section reserve $R_0$ instead.

## The current point-count operation

Let $q=\lfloor(V-36)/D_m\rfloor$. The elementary inequalities

$$
(m-3)D_m=m^4-7m^2-6m\le V-36,
\qquad
(m+2)D_m>(m+1)^4>V
$$

give $m-3\le q\le m+1$. Hence the surviving count (2) and its reserve satisfy

$$
m-24\le N\le m-20,\qquad N\ge3,
\qquad
36+21D_m\le R_0<36+22D_m.
\tag{9}
$$

The nef jet class on the blowup of the original points remains nef after deleting points: each curve is subjected to a smaller sum of multiplicity conditions. Its cube remains positive. The corresponding $(m-2)$-jet vanishing and the normalization-safe canonical-volume comparison therefore continue to give (6). The new full system contains the old full system, so the inherited three-dimensional image and minimum-selector pencil construction still apply. One may choose the original tuple very generally for all its finitely many relevant subsets at once.

Using only the worst allowed adjoint loss in (6),

$$
8p-16-v
\ge\frac{R_0-N(21m^2-6m)+2c-72}{3}.
\tag{10}
$$

The lower bound in (9) gives

$$
\begin{aligned}
R_0-N(21m^2-6m)-72
&\ge36+21D_m-(m-20)(21m^2-6m)-72\\
&=489m^2-78m-36>0.
\end{aligned}
\tag{11}
$$

This proves the second inequality in (4). Equivalently, the upper bound in (7) becomes strictly negative even when $\delta_{\mathrm{adj}}=Nm^2$. No quartic nonruled image is possible for this new pencil.

Similarly,

$$
\begin{aligned}
v
&<36+22D_m+(m-20)(7m^2-2m)\\
&=29m^3-76m^2+84m+36
<29m^3\le29V^{3/4}.
\end{aligned}
\tag{12}
$$

The inherited connected-pencil general-type conclusion supplies $v>0$. Finally, the complete canonical-image inequalities

$$
d_{\mathrm{new}}(p-2)\le v,
\qquad
d_{\mathrm{new}}(2p-4)\le v
\quad\text{for a nonruled image}
$$

give the stated degree bounds. Their use and primary source are recorded in [the exact global canonical-field calculation](jet-adjoint-section-field.md#the-exact-global-canonical-field).

## The actual field and its coordinate

Deleting points gives inclusions of the actual global data:

$$
U_{\mathrm{old}}\subseteq U_{\mathrm{new}},
\quad
\mathfrak b_{\mathrm{old}}\subseteq\mathfrak b_{\mathrm{new}},
\quad
\mathcal J(\mathfrak b_{\mathrm{old}})
\subseteq\mathcal J(\mathfrak b_{\mathrm{new}}),
\quad
A_{\mathrm{old}}\subseteq A_{\mathrm{new}}.
\tag{13}
$$

The multiplier-ideal inclusion follows directly from the divisorial valuation inequalities. Taking ratios against one nonzero section of $A_{\mathrm{old}}$ produces (5) inside the same $F$.

If the new pencil is generated by $s_0,s_1\in U_{\mathrm{new}}$, its coordinate is the actual function

$$
t_{\mathrm{new}}=s_1/s_0\in R_{\mathrm{new}}.
$$

In the quartic degree-preserving case, $R_{\mathrm{old}}=R_{\mathrm{new}}$, so this is a new rational function on the same target field. All old pencil and Iitaka coordinates remain elements of that field. The theorem changes the general pencil; it does not claim that its new coordinate equals the old one, nor that the old pencil remains general in the enlarged section space.

The ruled conclusion is consequently an actual new presentation of the retained quartic field. It is not a proof that the target is rational or birationally bounded: a geometrically ruled generic surface alone does not control every descent or variation issue in the resulting threefold target.

## The quadratic outcome is bounded

If $[F:R_{\mathrm{new}}]=2$, its deck involution fixes every ratio in $A_{\mathrm{new}}$. Apply [the inherited finite-subgroup packing theorem](nonextracting-field-production.md#a-finite-subgroup-fixing-the-ratios-is-enough), which requires neither an RC quotient nor descent of the Calabi–Yau form. The finite group preserves $H$ and acts on its fixed polarized ample model. The original points may be chosen simultaneously very generally for that fixed finite group list and their relevant subsets.

For $N\ge27\cdot2^2=108$, the descended-jet inequality is

$$
\frac V2\ge Nm^3(1-1/N)^4.
\tag{14}
$$

The theorem's earlier numerical conclusion used a different point count, so recompute only this numerical step. If $m\ge256$, then $N\ge m-24\ge232$ and

$$
\begin{aligned}
\frac{Nm^3}{V}
&>\frac{1-24/m}{(1+1/m)^4}
\ge(1-24/m)(1-4/m)
>1-28/m\ge\frac{57}{64},\\
(1-1/N)^4
&\ge1-4/N\ge\frac{57}{58}.
\end{aligned}
$$

Their product is at least $3249/3712>1/2$, contradicting (14). Thus

$$
\boxed{d_{\mathrm{new}}=2\quad\Longrightarrow\quad V<256^4.}
\tag{15}
$$

The inherited bounded-minimum-volume theorem then bounds the source Hodge numbers in this outcome. For $V\ge256^4$, an old quartic field therefore either becomes $F$ or stays unchanged and obtains the ruled generic image above.

## Remaining cubic obstruction and properness

For an old cubic field, (5) allows only $R_{\mathrm{new}}=R_{\mathrm{old}}$ or $R_{\mathrm{new}}=F$. The inequality $v<8p-16$ does not exclude nonruled cubic images. In a retained properly elliptic cubic presentation, the forced effective divisor from [elliptic-canonical-cover-constraint.md](elliptic-canonical-cover-constraint.md) remains a genuine obstruction: its divisor $P$ is nonzero, and its alternatives involving the fibre degree and $(L-P)^2$ do not supply a uniform upper bound for $P$ or $\eta$.

In particular, the clean cubic zero-excess branch remains impossible. Enlarging $U$ has not proved that the available adjoint layer is generated at every offending curve, nor that the global source excess vanishes. The relation of this issue to the actual global excess boundary is recorded separately in [excess-boundary-production.md](excess-boundary-production.md).

Properness cannot be removed from the conclusion. In the residual minimum-selector class with $V\ge730$, the complete $|H|$ map is already birational by the inherited minimum-selector theorem. For the full system, $A_{\mathrm{full}}=U_{\mathrm{full}}=H^0(X,H)$ and hence $R_{\mathrm{full}}=F$. Thus deleting every jet condition does not produce a new proper elliptic field. No argument here bounds the stage at which the nested actual fields first become $F$.

The new result is the finite partial-deletion operation (1)–(5), together with its exact excess budget and the degree-preserving quartic alternative. It does not establish a uniform torsor index, a uniform cubic fixed-part bound, or a proper low-degree field for every remaining source.
