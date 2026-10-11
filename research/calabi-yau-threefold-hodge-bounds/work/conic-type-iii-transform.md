# Relative cotangent transform for a conic type-III divisor

The elementary transform in [ruled-type-iii-budget.md](ruled-type-iii-budget.md) extends to smooth conic-bundle exceptional surfaces with ordinary reducible fibers. The resulting sheaf is reflexive rather than locally free. Its exact sequence and discriminant remain valid, and the singular-fiber contribution has the unfavorable sign $+dN$. Modifications supported at the fiber nodes cannot alter this contribution.

The derived inequality below is valid for pairwise disjoint divisors of positive base genus. It does not give a positive charge per divisor without an additional bound on the number of reducible fibers.

## Surface identity

Let $X$ be a smooth strict projective Calabi–Yau threefold, $H$ an integral ample divisor, and $c=c_2(X)H$. Let $E_i$ be pairwise disjoint smooth exceptional divisors of primitive type-III contractions

$$
p_i:E_i\longrightarrow C_i.
$$

Assume that every singular fiber is the transverse union of two smooth rational curves, and let $N_i$ be their number. Put

$$
d_i=HF_i,\qquad s_i=\frac{H^2E_i}{d_i}>0,
\qquad t_i=g(C_i)-1.
$$

Here $F_i$ is a general fiber. The number $s_i$ is rational and need not be integral. When $N_i>0$, primitivity implies that each component $\ell$ of a reducible fiber has class $[F_i]/2$ in $N_1(X)$: indeed $E_iF_i=-2$ and $E_i\ell=-1$. Thus $d_i$ is even and $H\ell=d_i/2$.

Blow down one component in each singular fiber to obtain a ruled surface. If $q:E_i\to R_i$ is this blowdown and $e_j$ its exceptional curves, then

$$
H|_{E_i}=q^*L_i-\frac{d_i}{2}\sum_j e_j.
$$

The ruled-surface calculation and adjunction give

$$
HE_i^2=-s_i+2d_it_i+\frac{d_iN_i}{4},
\qquad E_i^3=-8t_i-N_i,
\qquad c_2(X)E_i=4t_i+2N_i.
\tag{1}
$$

For $t_i\ge0$, define

$$
D=H+\sum_i\frac{d_i}{2}E_i,
\qquad
\lambda_i=\frac{s_i}{2}+d_it_i+\frac{d_iN_i}{8}>0.
$$

Then $D|_{E_i}\equiv\lambda_iF_i$, so $D$ is nef and big, with null curves exactly the ruling fibers. Put

$$
T_i=d_i\lambda_i,
\qquad
u_i=\frac34d_i^2s_i+\frac12d_i^3t_i+\frac1{16}d_i^3N_i.
$$

Disjointness and (1) give

$$
U:=D^2H=D^3=H^3+\sum_i u_i>\sum_i u_i>0,
\qquad
\left(\sum_iE_i\right)DH=\sum_iT_i.
\tag{2}
$$

## Reflexive transform

Let $Z_i\subset E_i$ be the set of nodes of the singular fibers. The relative cotangent sheaf satisfies

$$
\Omega^1_{E_i/C_i}\simeq I_{Z_i}\otimes\omega_{E_i/C_i}.
\tag{3}
$$

Indeed, at a node the map is $t=xy$ on $A=\mathbf C[[x,y]]$, and

$$
\frac{A\,dx\oplus A\,dy}{A(y\,dx+x\,dy)}
\simeq(x,y)\omega_{E_i/C_i},
\qquad dx\mapsto x\eta,\quad dy\mapsto-y\eta.
$$

It is torsion-free; its double dual is $\omega_{E_i/C_i}$ and the quotient has length one at each node.

For $j_i:E_i\hookrightarrow X$, set

$$
\mathcal W=\ker\!\left(\Omega_X^1\longrightarrow
\bigoplus_i j_{i*}\Omega^1_{E_i/C_i}\right),
\qquad \mathcal V=\mathcal W^*.
$$

In local coordinates $R=\mathbf C[[x,y,z]]$, $E_i=(z=0)$, the kernel has presentation

$$
\mathcal W\simeq R\oplus
\operatorname{coker}\!\left(R\xrightarrow{(z,-y,-x)}R^3\right).
$$

Thus $\mathcal W$ has depth two at the node and is locally free elsewhere. Both $\mathcal W$ and $\mathcal V$ are reflexive, but not locally free at the nodes.

For a Cartier embedding, change of rings gives

$$
\mathcal Ext^1_X(j_{i*}\Omega^1_{E_i/C_i},\mathcal O_X)
=j_{i*}\mathcal Hom_{E_i}
\left(I_{Z_i}\omega_{E_i/C_i},\mathcal O_{E_i}(E_i)\right)
=j_{i*}p_i^*\omega_{C_i}.
$$

Here $\mathcal Hom(I_{Z_i},\mathcal O_{E_i})=\mathcal O_{E_i}$ and $\mathcal O_{E_i}(E_i)=\omega_{E_i}$. Dualizing the defining sequence therefore gives the exact sequence

$$
\boxed{0\longrightarrow T_X\longrightarrow\mathcal V
\longrightarrow\bigoplus_i j_{i*}p_i^*\omega_{C_i}
\longrightarrow0.}
\tag{4}
$$

The additional local $\mathcal Ext^2$ is supported at the nodes and does not change (4). Consequently,

$$
c_1(\mathcal V)=\sum_iE_i,
\qquad
c_2(\mathcal V)=c_2(X)+\sum_i
\left(E_i^2-j_{i*}p_i^*K_{C_i}\right),
$$

and (1) yields

$$
\boxed{\Delta(\mathcal V)H
=6c-4\sum_i s_i-4\sum_i d_it_i+\sum_i d_iN_i.}
\tag{5}
$$

This is an equality for an actual reflexive sheaf, not a formal substitution into the bundle formula.

## Slope inequality

Every torsion-free quotient of $\mathcal V$ has pseudoeffective determinant, by (4) and [Campana–Păun, Theorem 1.3](https://arxiv.org/pdf/1508.02456): its generically full-rank image from $T_X\simeq\Omega_X^2$ has pseudoeffective determinant, and the remaining divisorial contribution is effective. Therefore all its Harder–Narasimhan slopes for $(D,H)$ are nonnegative.

The rank-three slope estimate in [ruled-type-iii-budget.md](ruled-type-iii-budget.md#slope-error) applies unchanged to this torsion-free sheaf. [Langer, Theorem 3.13](https://arxiv.org/pdf/2107.03125), the discriminant identity for the HN filtration, and Hodge index give

$$
\Delta(\mathcal V)H\ge-\frac{2(\sum_iT_i)^2}{U}.
$$

Combining with (2) and (5), followed by weighted Cauchy–Schwarz, yields

$$
\boxed{6c>\sum_iQ_i,\qquad
Q_i=4s_i+4d_it_i-d_iN_i-\frac{2T_i^2}{u_i}.}
\tag{6}
$$

For

$$
y_i=\frac{d_it_i}{s_i}+\frac{d_iN_i}{8s_i}\ge0,
$$

this simplifies to

$$
\boxed{Q_i=
s_i\frac{\tfrac52+3y_i}{\tfrac34+\tfrac12y_i}
-\frac32d_iN_i.}
\tag{7}
$$

The fraction increases from $10/3$ to $6$, so

$$
\frac{10}{3}s_i-\frac32d_iN_i
\le Q_i<6s_i-\frac32d_iN_i.
$$

Thus (6) recovers the ruled budget when $N_i=0$, but supplies no uniformly positive charge in general. Smooth very ample balanced surface examples, including examples with fixed negative $HE^2$, give $Q<0$; see [balanced-conic-surface.md](balanced-conic-surface.md). Those are surface and local Calabi–Yau constructions, not claimed compact primitive Calabi–Yau realizations. The missing input is genuinely global.

The identities also hold for rational base $t_i=-1$. If $\lambda_i>0$, then $u_i=d_i^2(s_i+\lambda_i)/2>0$ and the same nef/HN argument applies. Under this assumption, (6)–(7) remain valid, but $y_i\ge0$ and the last two-sided estimate need not hold.

## Scope of the obstruction

**Node-supported repairs.** Removing finitely many points from a smooth threefold does not change its codimension-one or codimension-two Chow groups, by [Chow localization](https://stacks.math.columbia.edu/tag/0B5Z). Hence any modification agreeing with $\mathcal V$ away from the nodes has the same $c_1,c_2$, and therefore the same term $+d_iN_i$ in (5). Moreover, [uniqueness of reflexive extension](https://stacks.math.columbia.edu/tag/0EBJ) shows that there is no locally free replacement agreeing with this nonfree reflexive $\mathcal V$ off the nodes.

**The generic vertical quotient.** The vertical tangent line $\omega_{E_i/C_i}^{-1}\subset T_{E_i}$ is saturated; at a node it is generated by $x\partial_x-y\partial_y$, with torsion-free quotient. Any torsion-free rank-one quotient of $\Omega^1_{E_i}$ having the same generic vertical quotient direction kills $p_i^*\Omega^1_{C_i}$ and factors through (3). The induced rank-one surjection has torsion kernel, which is zero. Thus the relative cotangent quotient is unique within this scope. Multiplying its map into $\omega_{E_i/C_i}(B)$ by an effective-divisor section changes neither the kernel nor the abstract image, and does not create a surjection onto the full line bundle.

**Residue restrictions.** If instead one replaces the residue in (4) by the genuine subsheaf $p_i^*\omega_{C_i}(-B)$, with $B\ge0$ on $E_i$, the resulting preimage $\mathcal V_B\subset\mathcal V$ satisfies

$$
c_2(\mathcal V_B)=c_2(\mathcal V)+j_{i*}B,
\qquad
\Delta(\mathcal V_B)H=\Delta(\mathcal V)H+6H\cdot B.
$$

Its reflexive hull is $\mathcal V$. This correction worsens the discriminant contribution.

**Nonnegative exceptional correction of the pairing.** From (1) and (4),

$$
\Delta(\mathcal V)E_i=8(2t_i+N_i).
$$

Thus replacing the discriminant pairing $H$ by $H+\sum_i a_iE_i$, with $a_i\ge0$ and $t_i\ge0$, cannot cancel the positive singular-fiber term. Negative exceptional coefficients require additional nefness control. Changing the first HN polarization factor can alter the slope-error estimate, but does not change the local discriminant equality (5).

Finally, contracting one fiber component on the surface cannot automatically be implemented by a projective flop in $X$. Each component has normal bundle $\mathcal O(-1)^{\oplus2}$, but its ambient class is $[F_i]/2$. A nef divisor vanishing on that component therefore vanishes on every ruling fiber and contracts the whole divisor $E_i$. Analytic removal of selected components need not preserve projectivity.

These statements rule out the specified node corrections, quotient replacements, and direct ruled-model transfer. They do not rule out a sharper global slope estimate, a different sheaf or direction, or a global bound on $N_i$ relative to the polarization.
