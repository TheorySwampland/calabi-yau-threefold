# Unequal weights at an actual curve intersection

Date: 2026-10-28. Assigned baseline: `8620a6a`. Status: a new unequal-weight nodal-overlap theorem and an exceptional-surface positivity statement, proved below; pending separate mathematical review. No new trace-changing construction or unrestricted Hodge bound is obtained. All preceding mathematical notes remain unchanged.

## Result

Retain the actual first packing on the smooth strict Calabi–Yau source $X$:

$$
V=H^3,\qquad m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\qquad a:T\longrightarrow X,
$$

$$
L=a^*H-(m-2)\sum_aE_a,\qquad
A=L-K_T=a^*H-m\sum_aE_a,
$$

$$
\delta_0=L^3-A^3=N(6m^2-12m+8),
\qquad\omega=A^3=V-Nm^3.
\tag{1}
$$

The very-general points satisfy the accepted incidence conditions and $\epsilon(H;q_a)\ge\lambda:=V^{1/3}/3$.

Let $C_1,\ldots,C_c\subset T$ be distinct smooth connected curves. Assume that every component meets an old plane and none is contained in one; their union has only ordinary transverse pairwise nodes and no triple point; and each individual source image $a(C_i)$ has at most two normalization branches at each active packed point. Ramification orders are unrestricted.

Blow up the strict transforms of the $C_i$ in an arbitrary order, with arbitrary positive integers $b_i$. The resulting smooth model is denoted by $f:Y\to T$. At its $i$th curve step use the actual transforms

$$
L_i=\pi_i^*L_{i-1}-b_iF_i,
\qquad
A_i=L_i-K_{T_i}
=\pi_i^*A_{i-1}-(b_i+1)F_i.
\tag{2}
$$

Assume only that the final $L_Y,A_Y$ are nef and big. Write $\delta_Y=L_Y^3-A_Y^3$.

**Theorem.** Uniformly over the component count, the nodal intersection graph, the positive weights, the chosen order and the normalization ramification,

$$
\boxed{\liminf_{V\to\infty}
\frac{\delta_Y}{V^{3/4}}\ge\frac14.}
\tag{3}
$$

No equal-weight hypothesis is imposed. The proof retains the actual two strict exceptional surfaces at every node; their final nef inequalities pay its unequal-weight interaction. It does not replace the configuration by a numerical union or assume that the two classes descend as Cartier divisors to the blowup of the reduced union.

Every strict curve-exceptional surface also satisfies

$$
\boxed{L_Y^2F_i>0.}
\tag{4}
$$

Thus the generated multiple of $L_Y$ does not contract any such surface to a curve or a point. Old point-exceptional surfaces may still be contracted; no full small-carrier or direct Hodge conclusion is asserted here.

A further attachment extension is proved below. Components avoiding the old planes can be included when their vertices admit a rooted forest joining them to crossing vertices, with weights nonincreasing away from the roots. This includes the earlier constant-weight attachment case. Arbitrary rational attachment maxima are left open.

## The local curve forces the weight order

At one node, take component ideals

$$
I_{C_i}=(x,y),\qquad I_{C_j}=(x,z),
$$

and suppose $C_i$ is blown up first. Let $t_i=b_i+1$ and $t_j=b_j+1$. The strict transform of the first exceptional fibre is a smooth rational curve $\ell$ with

$$
L_Y\ell=A_Y\ell=b_i-b_j=t_i-t_j.
\tag{5}
$$

Indeed its original $L$-degree is $b_i$, and the second centre meets it once, subtracting $b_j$. Its canonical degree is zero: the first exceptional fibre has canonical degree $-1$, and the second blowup contributes one. The two normal directions have degree $-1$, so it is the actual local flopping curve of the nodal union blowup. No third centre meets this curve, by the no-triple-point hypothesis.

Final nefness therefore forces

$$
\boxed{u:=t_i\ge v:=t_j\ge2}
\tag{6}
$$

at every node, with the larger weight occurring first. An order violating (6) is excluded by an actual curve on the final model.

For each original component put

$$
q_i=AC_i\ge0,\qquad
s_i=\sum_aE_aC_i\ge1,\qquad
n_i=2g(C_i)-2-2s_i.
\tag{7}
$$

At a node with an earlier component of weight $u$, the later component's current data are $q_i'=q_i-u$ and $n_i'=n_i-1$. Hence the exact node correction to the final adjoint cube is

$$
J(u,v):=3uv^2-v^3.
\tag{8}
$$

The corresponding correction to the moving cube is $J(u-1,v-1)$. The node's contribution to gap loss is therefore

$$
\boxed{\Delta J(u,v)=J(u,v)-J(u-1,v-1)
=6uv-3u-3v+2.}
\tag{9}
$$

Several nodes between the same two components are counted separately. All other nodes lie in disjoint local neighborhoods, so these corrections add without omitting an interaction.

## The two strict exceptional surfaces pay the node

Let $F_i$ now mean the final strict transform of the exceptional divisor created by $C_i$, and put

$$
U_i=A_Y^2F_i\ge0.
$$

Before later blowups, its square is computed with the current $q_i',n_i'$. Every later component meeting it blows up one smooth point of the surface and subtracts the square of that later adjoint weight. Consequently,

$$
\boxed{U_i=2t_iq_i-t_i^2n_i-e_i,}
\tag{10}
$$

where a node with weights $u\ge v$ contributes

$$
\boxed{v^2\text{ to the earlier surface's }e_i,
\qquad 2uv-v^2\text{ to the later surface's }e_j.}
\tag{11}
$$

Both are nonnegative. The formulas concern the strict exceptional surfaces on $Y$, not only their total transforms or their values before a neighboring blowup.

Define the vertex quantities

$$
\ell_i=3t_i^2q_i-t_i^3n_i,
\qquad
R_i=(3b_i^2+3b_i+1)n_i+6b_i^2s_i
-3(2b_i+1)q_i.
\tag{12}
$$

The whole adjoint-volume loss and whole gap loss are

$$
\ell=\sum_i\ell_i-\sum_{\rm node}J(u,v),
\qquad
R=\sum_iR_i+\sum_{\rm node}\Delta J(u,v).
\tag{13}
$$

Thus $A_Y^3=\omega-\ell>0$ and $\delta_Y=\delta_0-R$. Multiplying (10) by $t_i$ and summing, the two charges in (11) give exactly

$$
uv^2+v(2uv-v^2)=J(u,v).
$$

We obtain the new whole-overlap budget

$$
\boxed{\ell=\sum_it_iU_i+\sum_it_i^2q_i
\ge\sum_it_i^2q_i\ge0,
\qquad\ell<\omega.}
\tag{14}
$$

In particular, it is $\ell$, rather than the sum of the pre-overlap losses $\ell_i$, that has the finite available budget. Dropping the node term in (13) would invalidate the estimate.

The pushed-square identities on the fixed old planes give independently

$$
\boxed{
\sum_it_i^2s_i\le Nm^2,
\qquad
(m-2)^2-\sum_i b_i^2(E_aC_i)\ge0
\quad\text{for each }a.
}
\tag{15}
$$

Since every component has some positive integral contact, the second inequality gives $b_i\le m-2$, even when that contact is also a node. Hence

$$
\boxed{t_i<m\quad\text{for every component}.}
\tag{16}
$$

The old planes are total transforms in this calculation. Node corrections have source support of dimension zero and do not alter the pushed-square curve cycles in (15).

## The source ramification estimate remains componentwise

Put

$$
d=\lambda/7-m,\qquad \eta=\frac{13}{6d},
\qquad\lambda=V^{1/3}/3,
\tag{17}
$$

and take volume sufficiently large that $d>0$. The accepted [covering-family ramification theorem](low-degree-centre-repair.md) gives, for a component meeting at least eight packed points, $n_i\ge s_i/6-4/3$. For a component meeting at most seven, one-point Seshadri positivity gives $q_i\ge d s_i$, while the elementary genus bound gives $n_i\ge-2-2s_i$. Both cases imply

$$
\boxed{n_i\ge\frac{s_i}{6}-\eta q_i-2.}
\tag{18}
$$

This estimate is imposed on the original smooth component in $T$. The incidence family used to prove it need not preserve its intersections with the other components. Those intersections are retained separately by (8)–(14).

From (10), $t_in_i\le2q_i$. If $\lambda/(2m)\ge24$, then $\eta m\le1$, and the same degree split as before gives

$$
\boxed{\sum_i t_i^3\le\frac{72m}{\lambda}
\sum_i t_i^2q_i\le\frac{72m\omega}{\lambda}.}
\tag{19}
$$

For completeness, if $s_i\le\lambda/(2m)$, the source curve has $HC_{0i}\ge\lambda$, so $q_i\ge\lambda/2$, and $t_i^3\le(2m/\lambda)t_i^2q_i$. Otherwise $s_i>\lambda/(2m)\ge24$. Combining (18) with $t_in_i\le2q_i$ yields $q_i\ge t_is_i/36$, and hence $t_i^3<(72m/\lambda)t_i^2q_i$. This uses the nonnegative budget (14) and is valid although the original centres intersect.

## Exact cancellation of the unequal-weight correction

Set

$$
\alpha=\frac1{16},\qquad\beta=\frac{11}{2},
\qquad Q(t)=6t-3+3\alpha t^2,
\qquad C(t)=\frac32t-1+\frac\alpha2t^3.
$$

For a vertex, substitute the actual inequality

$$
q_i\ge\frac{t_in_i}{2}+\frac{e_i}{2t_i}
$$

from (10) into $R_i-\alpha\ell_i-\beta t_i^2s_i$. Then use (18). The resulting upper bound is

$$
\left(6b_i^2-\beta t_i^2-\frac{C(t_i)}6\right)s_i
+\eta C(t_i)q_i+2C(t_i)
-\frac{Q(t_i)}{2t_i}e_i.
\tag{20}
$$

Its coefficient of $s_i$ is nonpositive; explicitly it is

$$
-\frac{t_i(t_i-48)^2+48t_i-1184}{192}\le0
\qquad(t_i\in\mathbf Z_{\ge2}),
$$

as in the established ramification estimate.

At a node $u\ge v$, the final term in (20), summed over its two surfaces, pays

$$
P(u,v)=\frac{Q(u)}{2u}v^2
+\frac{Q(v)}{2v}(2uv-v^2).
$$

The exact surplus over the node terms in (13) is

$$
\boxed{
P(u,v)-\bigl(\Delta J(u,v)+\alpha J(u,v)\bigr)
=\frac92v-\frac32\frac{v^2}{u}-2
+\frac\alpha2J(u,v)>0.
}
\tag{21}
$$

This identity is the geometric cancellation missing from a disjoint or equal-weight calculation. The larger-first order (6) makes the right side positive. It comes from the two actual nef surface restrictions, not an imposed constraint on numerical profiles.

Sum (20), add the node terms as in (13), and use (21). Since $C(t)/t^2\le3/4+m/32$ for $2\le t<m$, $2C(t)\le t^3$, and (14) holds, we obtain

$$
\boxed{
R\le\left[\frac1{16}+\eta\left(\frac34+\frac m{32}\right)\right]\ell
+\frac{11}{2}\sum_i t_i^2s_i+\sum_i t_i^3.
}
\tag{22}
$$

Equations (14), (15), (19) now give the finite bound

$$
\boxed{
\delta_Y\ge\delta_0
-\left[\frac1{16}+\eta\left(\frac34+\frac m{32}\right)\right]\omega
-\frac{11}{2}Nm^2-\frac{72m\omega}{\lambda}.
}
\tag{23}
$$

Here $N\sim m$, $V^{3/4}\sim m^3$, $\delta_0/V^{3/4}\to6$, and $\limsup\omega/V^{3/4}\le4$. Also $\eta=O(1/\lambda)$ and $\lambda\asymp m^{4/3}$. The two error terms involving $m/\lambda$ are therefore $o(V^{3/4})$, and (23) proves

$$
\liminf\frac{\delta_Y}{V^{3/4}}
\ge6-\frac4{16}-\frac{11}{2}=\frac14.
\tag{24}
$$

## An attachment forest

The same proof includes a controlled class of components with $s_i=0$. Assume that every such vertex can be assigned a parent edge in a forest whose roots are crossing vertices, and that the parent's weight is at least the child's. Then all vertices still satisfy $t_i<m$, because every weight is bounded by that of its crossing root.

A zero-contact component has $n_i=2g(C_i)-2\ge-2$. It needs no source Seshadri bound or ramification estimate. In (20), it leaves at most the error $2C(t_i)=3t_i-2+\alpha t_i^3$; one can omit its $\eta q_i$ term entirely. The surplus in (21) along its parent edge pays this complete error. Indeed, for parent weight $u\ge v$,

$$
\boxed{
P(u,v)-\Delta J(u,v)-\alpha J(u,v)-2C(v)
=\frac32v\left(1-\frac vu\right)
+\frac{3\alpha}{2}v^2(u-v)\ge0.
}
\tag{25}
$$

Distinct nonroot vertices use distinct edges, so no payment is counted twice. Only crossing vertices retain cubic errors, and (19) applies to their sum using the unchanged total budget (14). Thus (23)–(24) remain valid. In particular, constant-weight connected attachments are recovered, while the all-crossing theorem allows completely arbitrary weights without a forest condition.

A noncrossing rational vertex that is a strict weight maximum need not admit this payment. No claim is made that final nefness forces the stated forest or removes every such maximum.

## The curve-exceptional surface remains visible

For the main all-crossing configuration, there is an additional exact relation between the two surface squares. Write $V_i=L_Y^2F_i$. Repeating (10)–(11) with moving weights $b_i$ and degrees $LC_i=q_i+2s_i$ gives

$$
\boxed{V_i=\frac{b_i}{t_i}U_i
+b_i\bigl(2g(C_i)-2+2s_i\bigr)
+\sum_{\text{nodes on }C_i}\varepsilon_i.}
\tag{26}
$$

At a node with weights $u\ge v$, its two positive terms are

$$
\varepsilon_{\rm earlier}
=2v-1-\frac{v^2}{u}\ge v-1>0,
\qquad
\varepsilon_{\rm later}=v-1>0.
\tag{27}
$$

Since $s_i\ge1$, the genus term in (26) is nonnegative. A component meeting any other component therefore has $V_i>0$. For an isolated component, the usual exceptional nef inequality gives directly

$$
V_i\ge\frac{2b_i}{t_i}q_i+4b_is_i>0.
$$

This proves (4). Since $L_Y-K_Y=A_Y$ is nef-big, a suitable multiple of $L_Y$ is generated; its restriction to each of these exceptional surfaces is big and cannot contract that surface to dimension at most one. The statement retains every node and every unequal weight.

The old point planes may have zero $L_Y$-square, and the attachment extension can contain rational exceptional surfaces outside this positivity conclusion. A direct source-Hodge carrier must account for those remaining contributions. They are not silently removed here.

## Remaining operation

The unequal-weight theorem uses actual ordered smooth blowups, the local remaining curve at each node, and both final nef conditions on the two strict exceptional surfaces. These supply the correction (21), which makes the whole gap estimate survive arbitrary positive weights in the all-crossing configuration.

The proof does not cover later extractions modifying those local node curves, nonnodal or triple intersections, or general nonreduced infinitely near centres. The attachment forest is a sufficient geometric configuration, not a consequence proved for all final nef pairs. No new source trace or globally smaller objective has been constructed. Those remain the required ways beyond the present overlapping-centre obstruction.
