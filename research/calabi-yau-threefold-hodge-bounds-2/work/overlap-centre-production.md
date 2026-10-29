# An ideal model for an intersecting curve centre

Date: 2026-10-28. Assigned baseline: `f2a94a1`. Status: a new actual model for a nodal overlapping configuration and a uniform gap exclusion, with proof below; pending separate mathematical review. Earlier one-step, disjoint-family and fixed-trace notes remain unchanged. No bounded adjoint minimum or unrestricted Hodge bound is obtained.

## Result

Retain the first point packing on the smooth strict Calabi–Yau source $X$ and its actual nef-big minimum selector $H$:

$$
V=H^3,\qquad m=\lfloor V^{1/4}\rfloor,\qquad
N=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor,
\qquad a:T\longrightarrow X,
$$

$$
L=a^*H-(m-2)\sum_iE_i,\qquad
A=L-K_T=a^*H-m\sum_iE_i,
$$

$$
\delta_0=L^3-A^3=N(6m^2-12m+8),
\qquad \omega=A^3=V-Nm^3.
\tag{1}
$$

The packed points satisfy the accepted simultaneous generality conditions, including the one-point Seshadri estimate

$$
\epsilon(H;q_i)\ge\lambda:=V^{1/3}/3.
\tag{2}
$$

Let $C_1,\ldots,C_c\subset T$ be finitely many distinct smooth connected curves with the following properties.

* No $C_i$ is contained in an old exceptional plane.
* Their reduced union has only ordinary transverse pairwise nodes, with no triple intersection. Equivalently, at an intersection the two branch ideals have local coordinates $(x,y)$ and $(x,z)$.
* Each source image $a(C_i)$ has at most two normalization branches over each active packed point. The ramification orders of those branches are arbitrary.

Group the curves into their intersection-connected unions $Z_\alpha$. Assign a positive integer $b_\alpha$ to each such union. Blow up the strict transforms of all the smooth components in any order, using weight $b_\alpha$ at every step belonging to $Z_\alpha$. Let $Y$ be the resulting smooth projective model, and let $L_Y$ be the resulting integral transform of $L$. Require the **two final** conditions

$$
L_Y\text{ and }A_Y=L_Y-K_Y\text{ are nef and big}.
\tag{3}
$$

Intermediate nefness is not assumed. Curves avoiding all the old planes may occur as attachments in a connected union.

**Theorem.** This construction factors through the actual blowup

$$
\pi:W=\operatorname{Bl}_{\coprod_\alpha Z_\alpha}T\longrightarrow T.
\tag{4}
$$

The map $Y\to W$ is a projective small crepant resolution. The two final Cartier classes descend together to $W$, and their cubes retain every node contribution. Uniformly over the number of components, all their intersection graphs, their weights and their normalization ramification,

$$
\boxed{\liminf_{V\to\infty}
\frac{L_Y^3-A_Y^3}{V^{3/4}}\ge\frac14.}
\tag{5}
$$

In particular, these overlapping configurations cannot produce an objective $L_Y^3=o(V^{3/4})$ or a bounded objective along an unbounded-volume sequence. Cycles in the intersection graph are allowed; no smoothing of the reducible centre is assumed.

The equal-weight condition concerns each connected union. Different disjoint unions may have different weights. Unequal weights inside a connected union, nonnodal intersections, triple points and infinitely near nonreduced curve centres are not covered by the theorem.

## The actual blowup of the nodal union

At a node of $Z=Z_\alpha$, the two component ideals are

$$
I_{C_1}=(x,y),\qquad I_{C_2}=(x,z),
\qquad I_Z=(x,y)\cap(x,z)=(x,yz).
\tag{6}
$$

Thus $Z\hookrightarrow T$ is a regular immersion of codimension two, including at its nodes. Its normal bundle $N_{Z/T}$ is locally free of rank two on the nodal curve.

The blowup of (6) has one smooth chart and one chart

$$
yz=xu.
\tag{7}
$$

The latter has an ordinary threefold node at the origin. Blowing up $C_1$ first and then the strict transform of $C_2$ gives one of its two projective small resolutions. Reversing the order gives the other. For example, in the first blowup chart $x=yv$, the pulled-back union ideal is $y(v,z)$; the strict transform of $C_2$ is exactly $(v,z)$. Blowing it up principalizes this ideal. The other first chart already makes the union ideal principal.

Because no three components meet, all these local two-curve descriptions are independent. Each later strict-transform centre remains smooth and isomorphic to its original curve. The ordered global blowups therefore principalize the actual union ideal and factor through (4). Away from the finitely many nodes of the unions, this is the ordinary blowup of a smooth curve. At each node it is the small resolution just described, so no additional divisorial component is omitted.

Let $G_\alpha$ be the Cartier exceptional ideal divisor on $W$ over $Z_\alpha$. The local complete-intersection blowup formula, or direct adjunction in the two charts above, gives

$$
K_W=\pi^*K_T+\sum_\alpha G_\alpha.
\tag{8}
$$

The singularities (7) are Gorenstein canonical, and the resolution is small, hence crepant. On $Y$, the pullback of $G_\alpha$ is precisely the sum of the total exceptional divisors of the component blowups in that union. Their common weight is therefore essential for the equalities

$$
\boxed{
\begin{aligned}
L_W&=\pi^*L-\sum_\alpha b_\alpha G_\alpha,\\
A_W&=L_W-K_W
=\pi^*A-\sum_\alpha(b_\alpha+1)G_\alpha,\\
L_Y&=\rho^*L_W,\qquad A_Y=\rho^*A_W,
\quad\rho:Y\longrightarrow W.
\end{aligned}}
\tag{9}
$$

These are actual Cartier divisors. Their nefness descends from (3), and their cubes are unchanged by $\rho$. The construction packages overlap on an actual canonical model; it does not replace the configuration by a disjoint or smoothable numerical curve.

## Every node is retained in the normal degree

For one connected union $Z$, let $I$ be its number of nodes and $c_Z$ its number of irreducible components. Write

$$
q_Z=AZ=\sum_{C_i\subset Z}AC_i,\qquad
s_Z=\sum_jE_jZ,
\qquad
n_Z=\deg N_{Z/T}.
$$

Adjunction on the lci nodal curve and the arithmetic-genus formula give

$$
\begin{aligned}
p_a(Z)&=\sum_{C_i\subset Z}g(C_i)+I-c_Z+1,\\
n_Z&=2p_a(Z)-2-K_TZ\\
&=\sum_{C_i\subset Z}\bigl(2g(C_i)-2-K_TC_i\bigr)+2I.
\end{aligned}
\tag{10}
$$

In particular,

$$
\boxed{n_Z=\sum_{C_i\subset Z}n_i+2I,
\qquad I\ge c_Z-1.}
\tag{11}
$$

The inequality uses connectedness, and permits cycles. Each extra edge contributes its full positive normal-degree term.

The regular immersion in (6) identifies $G_Z$ with the projectivized conormal bundle over $Z$, even though its base is reducible. The projective-bundle relation yields

$$
\pi_*G_Z=0,\qquad
\pi_*G_Z^2=-[Z],\qquad
G_Z^3=-n_Z.
\tag{12}
$$

These formulas also follow by summing the ordinary component blowup formulas; the additional local correction at each node is exactly the $2I$ in (11).

Put $t_Z=b_Z+1$ and define

$$
\begin{aligned}
\ell_Z&=3t_Z^2q_Z-t_Z^3n_Z,\\
R_Z&=(3b_Z^2+3b_Z+1)n_Z+6b_Z^2s_Z
-3(2b_Z+1)q_Z.
\end{aligned}
\tag{13}
$$

Equations (9), (12) give the exact whole-configuration identities

$$
A_Y^3=\omega-\sum_Z\ell_Z>0,
\qquad
\delta_Y:=L_Y^3-A_Y^3=\delta_0-\sum_ZR_Z.
\tag{14}
$$

Thus the node interactions have not been dropped. For two components with the same weight, one transverse node contributes the gap correction $-2(3b^2+3b+1)$; treating those components as disjoint would give the wrong gap.

## The final nef conditions give a budget for the whole union

The exceptional ideal divisor is effective. Nefness of $A_Y$ and (12) give

$$
A_Y^2\rho^*G_Z=t_Z(2q_Z-t_Zn_Z)\ge0.
$$

Consequently,

$$
\boxed{t_Zn_Z\le2q_Z,
\qquad \ell_Z\ge t_Z^2q_Z\ge0,
\qquad\sum_Z\ell_Z<\omega.}
\tag{15}
$$

Here $q_Z\ge0$ because the original $A$ is nef. No individual intermediate adjoint is being tested.

No component of a centre lies inside an old plane. Its total transform is therefore still an effective divisor, and the same pushforward calculation gives

$$
0\le A_Y^2\rho^*\pi^*E_j
=m^2-\sum_Zt_Z^2(E_jZ).
$$

In particular,

$$
\boxed{\sum_Zt_Z^2s_Z\le Nm^2.}
\tag{16}
$$

For a union with $s_Z>0$, a line in an active old plane through one point of the union lifts through the actual ideal blowup and then through its small resolution. The exceptional ideal has positive integral degree on its lift. Nefness of $L_Y$ gives $b_Z\le m-2$, hence

$$
\boxed{t_Z<m\quad\text{for every crossing union}.}
\tag{17}
$$

Other intersections with the line only add nonnegative extraction costs. A union with $s_Z=0$ satisfies $R_Z\le-(3-2/t_Z)q_Z\le0$ by (13), (15). Such a disconnected block cannot lower the gap and may be omitted from the loss estimate. Its components are still permitted as attachments inside a crossing block.

## Connectedness pays the componentwise ramification errors

For an individual component, write $k_i$ for its number of active packed points and $s_i=\sum_jE_jC_i$. The accepted [ramification theorem](low-degree-centre-repair.md#fixed-and-moving-branches-have-different-exact-costs) and the earlier normal-incidence estimate imply

$$
n_i\ge\frac{s_i}{6}-\frac43
\qquad(k_i\ge8)
\tag{18}
$$

under the at-most-two-branches hypothesis. This implication retains arbitrary ramification and was derived in [the finite-family proof](low-degree-centre-repair.md#a-centre-meeting-at-least-eight-points).

For $1\le k_i\le7$, the elementary genus bound and the full-multiplicity one-point estimate (2) give

$$
n_i\ge-2-2s_i,
\qquad
q_i=AC_i\ge d\,s_i,
\qquad d:=\lambda/7-m.
\tag{19}
$$

For $k_i=0$, one has $s_i=0$, $n_i\ge-2$ and $q_i\ge0$. Let $s_{\rm small}$ be the sum of $s_i$ over components in (19). Summing these component bounds in a connected union and using (11), the $2I$ node term cancels their negative constant terms:

$$
\begin{aligned}
n_Z
&\ge\frac{s_Z}{6}-\frac{13}{6}s_{\rm small}
-2c_Z+\frac23\#\{i:k_i\ge8\}+2I\\
&\ge\frac{s_Z}{6}-\frac{13}{6}s_{\rm small}-2.
\end{aligned}
\tag{20}
$$

For sufficiently large volume $d>0$, and $s_{\rm small}\le q_Z/d$. Define

$$
\eta:=\frac{13}{6d}.
$$

The resulting bound is

$$
\boxed{n_Z\ge\frac{s_Z}{6}-\eta q_Z-2.}
\tag{21}
$$

Its constant is independent of the number of components and the number of nodes. This is the new role of the actual overlapping geometry. Applying the old disjoint estimate separately would retain one negative constant for every component and miss the compensating node term.

## A whole-union loss estimate

For a crossing union, omit the subscript $Z$ and set

$$
C_t=\frac32t-1+\frac{t^3}{32}.
$$

Use $q\ge tn/2$ from (15) in the difference $R-\ell/16-(11/2)t^2s$, and then use (21). The coefficient of $s$ becomes

$$
-\frac{t(t-48)^2+48t-1184}{192}\le0
\qquad(t\in\mathbf Z_{\ge2}),
$$

as in the retained disjoint-family estimate. The remaining terms are $\eta C_tq+2C_t$. Since $\ell\ge t^2q$, $t<m$, and $2C_t\le t^3$ for $t\ge2$, this proves

$$
\boxed{
R_Z\le\left[\frac1{16}
+\eta\left(\frac34+\frac m{32}\right)\right]\ell_Z
+\frac{11}{2}t_Z^2s_Z+t_Z^3.
}
\tag{22}
$$

There is a uniform bound on the last error. For sufficiently large $V$, require $\lambda/(2m)\ge24$; this also implies $\eta m\le1$. If $s_Z\le\lambda/(2m)$, some component of the crossing union meets a packed point, so (2) gives $H\cdot a_*Z\ge\lambda$. Hence $q_Z\ge\lambda-ms_Z\ge\lambda/2$ and $t_Z^3\le(2m/\lambda)\ell_Z$.

If $s_Z>\lambda/(2m)\ge24$, (15), (21) give

$$
t_Z\left(\frac{s_Z}{6}-2\right)
\le(2+\eta t_Z)q_Z\le3q_Z.
$$

Therefore $q_Z\ge t_Zs_Z/36$ and $t_Z^3\le36\ell_Z/s_Z<(72m/\lambda)\ell_Z$. Summing over crossing unions gives

$$
\boxed{\sum_{s_Z>0}t_Z^3\le\frac{72m\omega}{\lambda}.}
\tag{23}
$$

Finally combine (14)–(16), (22)–(23), and the nonpositive loss of zero-contact blocks. The explicit finite bound is

$$
\boxed{
\delta_Y\ge\delta_0
-\left[\frac1{16}
+\eta\left(\frac34+\frac m{32}\right)\right]\omega
-\frac{11}{2}Nm^2
-\frac{72m\omega}{\lambda}.
}
\tag{24}
$$

The packing has $N\sim m$, $V^{3/4}\sim m^3$, $\delta_0/V^{3/4}\to6$, and $\limsup\omega/V^{3/4}\le4$. Moreover $\lambda\asymp m^{4/3}$ and $\eta=O(1/\lambda)$, so both new error contributions are $o(m^3)$. Thus

$$
\liminf\frac{\delta_Y}{V^{3/4}}
\ge6-\frac4{16}-\frac{11}{2}=\frac14,
\tag{25}
$$

uniformly over the actual configurations in the theorem. This proves (5).

## Remaining configuration

The operation (4), (9) produces one canonical ideal model for each actual connected nodal overlap block and preserves both final nef-big classes. Its arithmetic genus records every node, including the cycles of an arbitrary graph. That geometry extends the preceding gap obstruction to intersecting centres without requiring a smoothing, disjointness of the original components, or nefness at each intermediate blowup.

The result does not remove the equal-weight condition inside a connected block. In an unequal-weight configuration the two classes need not descend to the same Cartier exceptional ideal on (4). Nonreduced infinitely near centres can retain a global width and a different normal-bundle calculation. Nonnodal intersections and triple points also change the local blowup and its canonical cost. None is replaced here by a formal effective cycle.

The surviving operations must supply one of those additional geometries, a different source trace, or a model which is not dominated by this packed construction, together with both final nef-big conditions and a smaller objective. No such universal operation or unrestricted Hodge bound follows from this note.
