# A smooth crepant quotient from a singular finite endpoint

Date: 2026-10-28. Starting state: `610b294`. Status: new scoped model construction, with the complete proof in [equivariant-crepant-endpoint.md](equivariant-crepant-endpoint.md#a-global-cyclic-quotient-construction), pending separate mathematical review. It produces a smooth quotient field even when the full group cannot act on a smooth small resolution of the original field. The stated fixed-locus hypotheses are inputs; they are not claimed for every remaining canonical field.

## Result

Let $W$ be a normal connected projective threefold with only ordinary double points and Cartier trivial canonical divisor. Suppose it has a projective smooth small crepant resolution $X^+\to W$, with $X^+$ a smooth flop model of the original strict Calabi–Yau threefold $X$. Write $F=\mathbf C(W)$.

Let $G=\langle g\rangle\simeq C_4$ act regularly and faithfully on $W$, preserving a generator $\Omega_W$ of its canonical sheaf. Put $J=\langle g^2\rangle$. Assume exactly the following:

* $J$ fixes every node of $W$.
* At every node its nontrivial element acts as $-\operatorname{id}$ on the four-dimensional Zariski tangent space.
* $J$ acts freely on the smooth locus $W_{\mathrm{reg}}$.

**Theorem.** There are smooth strict projective Calabi–Yau threefolds $U$ and $Z$ with

$$
\mathbf C(U)=F^J,\qquad
\mathbf C(Z)=F^G,
$$

and actual projective morphisms

$$
U\longrightarrow W/J,
\qquad
Z\longrightarrow W/G
\tag{1}
$$

which are crepant resolutions. The residual group $G/J\simeq C_2$ acts regularly on $U$ and preserves its volume form. Thus

$$
U\longrightarrow U/(G/J)
\tag{2}
$$

is an actual finite map from a smooth strict Calabi–Yau source, and $Z$ is obtained from this smooth quotient by the projective McKay construction.

This theorem includes the local order-four action

$$
xy-zt=0,
\qquad
g(x,y,z,t)=(ix,iy,it,iz).
\tag{3}
$$

The action preserves the residue volume form, is free away from the node, and exchanges its two rulings. Consequently it does not lift to a projective small resolution over that node. The construction below nevertheless resolves its quotient crepantly.

## The actual construction

Blow up all nodes simultaneously:

$$
b:\widetilde W\longrightarrow W.
$$

This is projective and $G$-equivariant, and $\widetilde W$ is smooth. Its exceptional divisors $E_p$ are disjoint smooth quadrics. For the pulled-back source form,

$$
\operatorname{div}_{\widetilde W}(b^*\Omega_W)=\sum_p E_p.
\tag{4}
$$

The scalar action of $J$ fixes each $E_p$ pointwise and acts by $-1$ on its normal direction. Its quotient is therefore smooth near $E_p$: in local coordinates it replaces the normal parameter $t$ by $s=t^2$. Freeness on $W_{\mathrm{reg}}$ makes the quotient smooth everywhere else. Hence

$$
U=\widetilde W/J
$$

is smooth and projective.

Equation (4) gives a simple zero along each exceptional quadric. Locally the invariant form has the shape $t\,a_0(t^2,z_2,z_3)\,dt\wedge dz_2\wedge dz_3$, with $a_0$ a unit. It descends to

$$
\frac12a_0(s,z_2,z_3)\,ds\wedge dz_2\wedge dz_3,
$$

which is nowhere zero. Thus $K_U\simeq\mathcal O_U$. This is the exact cancellation between the discrepancy-one node blowup and the normal inertia of order two. It proves crepancy of $U\to W/J$ without treating the blowup upstairs as crepant.

The centrality of $J$ gives a regular residual $G/J$-action on $U$, and invariance of $\Omega_W$ makes the descended form invariant. The [Bridgeland–King–Reid theorem](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/BKR.pdf#page=3), applied to this **smooth** $U$, gives a projective smooth crepant resolution

$$
Z=(G/J)\text{-Hilb}(U)\longrightarrow U/(G/J).
\tag{5}
$$

The quotient of the equivariant blowup induces a projective birational morphism $U/(G/J)\to W/G$. Both quotient canonical divisors are Cartier and are defined by the same nowhere-zero rational form. Their comparison is therefore crepant. Composing with (5) gives the second morphism in (1).

The original smooth $X$ dominates both $U$ and $Z$ rationally and generically finitely. Pullback of regular one- and two-forms is injective after resolving these maps, so the two structure-sheaf vanishings of $X$ imply the corresponding vanishings on $U$ and $Z$. They are therefore strict Calabi–Yau threefolds.

For the full algebraic local model, the equivariant projectivity argument, and the ruling obstruction in (3), see [the complete proof](equivariant-crepant-endpoint.md).

## Integral volume on the produced quotient field

Suppose in addition that $H_W$ is an actual integral nef-big Cartier divisor on $W$, put $V=H_W^3$, and assume that

$$
A\subseteq H^0(W,H_W)
$$

has no fixed prime divisor and has ratio field exactly $R=F^G$. These hypotheses can be read on the small resolution using the pullback of $H_W$; the Cartier descent to $W$ is an explicit requirement.

The finite map $q:W\to T=W/G$ gives an effective integral rational Cartier Weil divisor $B$ with

$$
q^*B=\operatorname{div}(a_0),\qquad
4B\text{ Cartier},\qquad
B\text{ nef and big},\qquad B^3=V/4.
\tag{6}
$$

This is the existing finite-model valuation and norm argument; its source need only be normal with the stated Cartier polarization. The actual section ratios become sections of $\mathcal O_T(B)$.

For the newly constructed resolution $r:Z\to T$, put $D=\lfloor r^*B\rfloor$ and remove the fixed divisor of $|D|$, obtaining $M$. The exact degree-one section transfer and rounding argument of [aligned-source-contraction.md](aligned-source-contraction.md#rounding-an-integral-weil-polarization) give

$$
\boxed{
M\text{ integral, big and movable},\qquad
|M|\text{ birational},\qquad
0<\operatorname{vol}_Z(M)\le V/4.
}
\tag{7}
$$

The same finite descent through $W\to W/J$, followed by rounding on $U$, gives an integral big movable divisor $M_U$ with $0<\operatorname{vol}_U(M_U)\le V/2$. For this intermediate field, the sections from $A$ give a generically finite system of degree two, which is enough for bigness; birationality of that particular system is not asserted.

If the pullback of $H_W$ is the actual minimum selector on $X^+$, (7) is an integral decrease to a different smooth strict Calabi–Yau field. It extends the earlier smooth-finite-source descent to this specified singular endpoint. It is not a minimum contradiction on the original field, and a uniformly bounded reverse Hodge comparison through repeated field changes is not supplied.

## Other exact endpoint criteria and their scope

[The companion note](equivariant-crepant-endpoint.md) also records two useful criteria.

* An invariant global Weil divisor whose strict transform is relatively ample on a projective smooth small resolution produces a regular group action on that resolution by a relative section-ring construction. In the nodal case, invariant global divisor classes with nonzero local class at every node give a finite local test. Averaging classes from different flop chambers does not automatically satisfy it.
* If the **actual targets** of finite quasi-étale covers of bounded degree lie in a bounded projective algebraic family, their covering intersection Betti numbers are uniformly bounded. A projective smooth small source resolution has exactly this intersection cohomology, giving a Hodge bound without lifting the group action. Birational boundedness of unrelated target models does not by itself verify the actual-target hypothesis or preserve the branch locus.

For a finite canonical Cartier-$K=0$ source over a rationally connected target, the existing norm-pair and source section-ring transfer in [cubic-residual-bound.md](cubic-residual-bound.md#the-effective-rationally-connected-norm-pair) already give boundedness at bounded degree. Smooth source realization is not an extra requirement for that established RC endpoint argument. Its unresolved step remains production of the finite canonical source; this scope clarification is not counted as a new production theorem.

The new construction in this note is (1)–(5), with the consequent volume bound (7). The exact nodal action, freeness, invariant volume, and Cartier-polarization conditions remain essential stated inputs. No assertion that all remaining RC fields or singular canonical endpoints satisfy them is made.
