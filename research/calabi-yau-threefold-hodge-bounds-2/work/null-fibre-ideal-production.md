# Principalization of a weighted nodal null fibre

Date: 2026-10-28. Starting state: `f2a94a1`. Status: new explicit principalization and intersection formulas for an actual nonreduced, possibly intersecting whole fibre; pending separate mathematical review. The accepted reduced-star repair is used as an input, not audited. The theorem below extends its operation to a larger scheme-theoretic class. It does not claim that the retained two pencil sections force every endpoint fibre into this class.

## The actual fibre class

Let $T$ be smooth projective and birational to a smooth strict Calabi–Yau threefold, and let $M$ be generated and big. Let

$$
\phi_M:T\longrightarrow V\subset\mathbf P^{r-1},\qquad r=h^0(T,M),
$$

be its actual complete morphism. Let $E$ be an E3, E4, or E5 Mori point divisor with $M|_E\simeq\mathcal O_E$, put $z=\phi_M(E)$, and set

$$
c_E=E^3=2\text{ in E3/E4},\qquad c_E=4\text{ in E5}.
$$

Assume the **entire pulled-back image-point ideal**, with no omitted component or embedded structure, is

$$
\boxed{I_z\mathcal O_T=\mathcal O_T(-E)\mathcal J.}
\tag{1}
$$

The divisorial multiplicity of $E$ in (1) is one. The support of $\mathcal O_T/\mathcal J$ consists of smooth integral curves $C_1,\ldots,C_s$, none contained in $E$. Distinct components meet only in ordinary transverse nodes, with no triple points. There are no self-nodes on a component. At a smooth support point and at a node, respectively, the actual ideal is locally, or after completion, of the form

$$
\mathcal J=(x,y^{w_i}),\qquad
\mathcal J=(x,y^{w_i}z^{w_j}),
\tag{2}
$$

where $w_i\ge1$ is constant along $C_i$. These are locally planar weighted normal crossings, including reduced nodal curves and curvilinear multiple curves. Each intersection with $E$ is transverse on each branch and occurs in $E_{\rm reg}$; a node may lie on $E$.

Finally assume

$$
\boxed{E\cup\bigcup_iC_i\text{ is connected}.}
\tag{3}
$$

This is explicit also in the raw complete-image setting, where fiber connectedness is not automatic. A component with $EC_i=0$ is allowed only as part of this connected configuration meeting $E$.

Write

$$
v=M^3,\qquad r_i=EC_i,\qquad g_i=g(C_i),\qquad
k_i=K_TC_i,\qquad n_i=\deg N_{C_i/T}=2g_i-2-k_i.
$$

Let $e_{ij}$ be the number of nodes between $C_i$ and $C_j$, and put

$$
v_i=\sum_{j\ne i}w_j e_{ij},\qquad
\sigma=\sum_iw_i r_i.
\tag{4}
$$

For $w_i\ge2$, (2) determines a conormal line subbundle of $N^*_{C_i/T}$. Let $\ell_i$ be the degree of the dual of its quotient line bundle: this is the normal degree of $C_i$ inside a local smooth carrier surface $(x=0)$. It is globally well-defined from the thickening direction. When $w_i=1$, no $\ell_i$ is needed; every occurrence below has coefficient $w_i-1$.

## The produced smooth principalization

**Theorem.** Choose any ordering of the components. Blow up the successive reduced residual transform of $C_i$ exactly $w_i$ times before proceeding to the next component. All centers are smooth curves isomorphic to the original component. The resulting projective morphism $g:W\to T$ has smooth source and

$$
\boxed{\mathcal J\mathcal O_W=\mathcal O_W(-K_{W/T}),\qquad
I_z\mathcal O_W=\mathcal O_W(-Z),\qquad
Z=g^*E+K_{W/T}.}
\tag{5}
$$

Consequently

$$
\boxed{P=g^*M-Z\text{ is generated},\qquad
K_W+P=g^*(K_T+M-E).}
\tag{6}
$$

The source section space is exactly the full hyperplane-through-$z$ space:

$$
\boxed{h^0(W,P)=r-1.}
\tag{7}
$$

Thus the ideal is actually principalized, including its nonreduced structure. No replacement by its radical, by a selected branch, or by a prescribed point ideal on a different model is made.

### Local calculation and globalization

At a weighted node, blow up the smooth component $(x,y)$. On the $x$-chart the ideal becomes principal. On the $y$-chart, write $x=yu$; then

$$
(x,y^az^b)\mathcal O
=y(u,y^{a-1}z^b).
\tag{8}
$$

The exponent on the chosen component drops by one. The other component remains smooth and meets it in the same ordinary local form until the chosen exponent reaches zero. The formula with $b=0$ treats a smooth thickened support point. After $w_i$ repetitions the chosen component disappears from the residual ideal. No point blowup is required.

The remaining components stay smooth: on a local carrier surface the chosen center is Cartier, so the strict carrier surface and the other curve components map isomorphically to their predecessors. The residual centers are intrinsic reduced support components, so these local constructions glue to algebraic smooth curve centers even when the coordinates in (2) were supplied only after completion.

Every step extracts residual ideal order one and has codimension-two canonical discrepancy one. The recurrences for the ideal's accumulated fixed divisor and for the relative canonical divisor are therefore identical. This proves the first equality in (5), including all accumulated coefficients. Since no center is contained in the transform of $E$, its total pullback introduces no new exceptional component, proving the rest of (5) and the adjoint identity (6).

Hyperplanes through $z$ generate $I_z\otimes\mathcal O_V(1)$ on the embedded image. Their pullback generates $P$. The ideals in (2) are integrally closed: modulo the regular parameter $x$, they are principal ideals in a normal regular ring. The same holds after multiplication by the local equation of $E$. Hence the actual ideal in (1) is integrally closed and $g_*\mathcal O_W(-Z)=I_z\mathcal O_T$. Its global sections are precisely the kernel of evaluation at $z$, giving (7).

## The weighted node and normal-degree formula

Let $F_{i,j}$ be the strict transform of the exceptional divisor from the $j$-th blowup of component $C_i$, for $1\le j\le w_i$. Then

$$
K_{W/T}=\sum_i\sum_{j=1}^{w_i}jF_{i,j}.
\tag{9}
$$

Later blowups along another component meet these divisors only over the original nodes; they do not contain an earlier exceptional divisor. At each node they meet the last divisor $F_{i,w_i}$, not the intermediate ones.

The exact final intersections are

$$
\boxed{
\begin{aligned}
P^2g^*E&=c_E-\sigma,\\
P^2F_{i,j}&=0\quad(j<w_i),\\
P^2F_{i,w_i}&=\beta_i:=-2r_i-n_i-v_i-(w_i-1)\ell_i.
\end{aligned}}
\tag{10}
$$

For $w_i\ge2$, the restriction of $P$ to every intermediate $F_{i,j}$ is pulled back from a line bundle on $C_i$ of degree

$$
q_i=-r_i-n_i+\ell_i.
\tag{11}
$$

These formulas retain the normal-degree correction from every intersection, rather than applying the disjoint-curve formula to the original normal bundles.

### Derivation

Suppose that the components preceding $C_i$ have already been processed, and put $u_i=\sum_{j\text{ preceding }i}w_je_{ij}$. Their blowups increase the canonical degree of the strict $C_i$ by $u_i$, while its normal degree decreases by $u_i$. The carrier-surface normal direction $\ell_i$ is unchanged.

After $b$ further blowups of that same component, before the next step, the center has

$$
K_{\rm current}C_i^{(b)}=k_i+u_i+b\ell_i,
\qquad
\deg N_{C_i^{(b)}/{\rm current}}=n_i-u_i-b\ell_i,
$$

and the current moving divisor has degree $-r_i-u_i-b\ell_i$ on it. The ordinary curve-blowup cube formula therefore changes its cube by

$$
3r_i+n_i+2u_i+2b\ell_i.
\tag{12}
$$

For the exceptional restrictions, blowing the next residual section subtracts its section class from the preceding ruled divisor. The latter restriction becomes a pullback of degree (11). Its square is zero. The last ruled divisor initially has square $-2r_i-n_i-u_i-(w_i-1)\ell_i$. Every later branch extraction through a node lowers that square by one; their total number is $v_i-u_i$. This proves (10). The restriction to $g^*E$ loses $r_i$ at each of the $w_i$ curve steps, giving its first line.

Summing (12) gives the order-independent cube identity

$$
\boxed{
\begin{aligned}
P^3={}&v-c_E+\sum_iw_i(3r_i+n_i)\\
&+\sum_iw_i(w_i-1)\ell_i
+2\sum_{i<j}w_iw_j e_{ij}.
\end{aligned}}
\tag{13}
$$

Equivalently, because every component of $Z$ maps to $z$ and $g^*M$ is trivial on it,

$$
\boxed{Z^3=(c_E-\sigma)+\sum_iw_i\beta_i,\qquad
P^3=v-Z^3.}
\tag{14}
$$

For a reduced nodal configuration $w_i=1$, (13) adds exactly twice the number of nodes to the previously known disjoint-star cube. In that case $\beta_i=k_i-2g_i+2-2r_i-\sum_{j\ne i}e_{ij}$.

## Forced contact and canonical inequalities

Generatedness makes $P$ nef. Equations (10)–(11) imply

$$
\boxed{\sigma\le c_E,\qquad \beta_i\ge0,\qquad
q_i\ge0\quad(w_i\ge2).}
\tag{15}
$$

For $w_i\ge2$, combine $\ell_i\ge r_i+n_i$ with $\beta_i\ge0$. For $w_i=1$, use the last line of (10) directly. In both cases,

$$
\boxed{k_i\ge2g_i-2+
\left(1+\frac1{w_i}\right)r_i+\frac{v_i}{w_i}.}
\tag{16}
$$

Thus the contact cost is the weighted length $\sigma$, while a neighboring component contributes its full weight to the normal-degree constraint. Zero-contact branches are permitted, but their weighted valency remains in (16).

There is also a strict positivity fact needed in the maximal-contact case:

$$
\boxed{Z^3>0.}
\tag{17}
$$

Indeed the universal property of the point blowup gives a proper generically finite map $W\to\operatorname{Bl}_zV$ of degree $\deg\phi_M$, and $Z$ is the pullback of its effective Cartier exceptional divisor. The square of the tautological positive line bundle on that exceptional surface has positive degree. Projection therefore gives $Z^3$ equal to that positive degree multiplied by $\deg\phi_M$. This argument allows the raw image to be nonnormal.

### The E5 center consequence

Suppose the separate point contraction has $M=f^*M_0$ and nef $N_0=K_Y+M_0$. In E5 it gives $k_i\ge\lceil r_i/2\rceil$. Together with (15)–(16), this forces

$$
\boxed{k_i\ge r_i\quad\text{for every component}.}
\tag{18}
$$

For $r_i=0$ or $1$, target nefness suffices. For $w_i=1$ and $r_i\ge2$, (16) suffices. If $w_i\ge2$ and $r_i\ge2$, the weighted contact budget $\sigma\le4$ leaves only $w_i=r_i=2$. A possible failure of (18) would then have $g_i=0$, $k_i=1$ and $v_i=0$. Here $n_i=-3$, and (15) forces $\ell_i=-1$ and $\beta_i=0$.

This component uses all four units of contact and has no neighboring curve. Connectedness (3) excludes every other component, including a disconnected zero-contact branch. Now (10) makes every component of $Z$ have zero $P^2$-degree, so (14) gives $Z^3=0$, contradicting (17). This proves (18).

Consequently the finite negative-curve input used in the accepted E5 global-nef argument survives for this weighted nodal operation: $(K_T+M-E)C_i=k_i-r_i\ge0$. The companion production note owns the global nefness and the source-minimum consequence; the argument here supplies its new scheme and numerical inputs without re-auditing the old reduced-star proof.

## The actual restriction cluster and bigness

The restriction of $\mathcal J$ to $E$ has zero-dimensional length exactly

$$
\operatorname{length}(\mathcal O_E/\mathcal J\mathcal O_E)=\sigma.
\tag{19}
$$

At a smooth branch contact it has local form $(x,y^{w_i})$ on $E$. At a node on $E$, transversality to both branches eliminates one of the node parameters with nonzero linear coefficient; the restricted ideal is $(x,y^{w_i+w_j})$. Thus the cluster is curvilinear at every support point. Its length is the weighted intersection number in (19), not the number of distinct points.

The induced principalization on the transformed $E$ resolves this actual integrally closed cluster. The restricted moving series is the hyperplane system on the quadric through that cluster in E3/E4, or the conic system on the plane through it in E5.

The existing projection argument is unchanged: if the complete $M$-map is birational, its image is nonuniruled, so projection from $z$ has three-dimensional image and $P$ is big. The normal-model point-ideal criterion in [null-cycle-principalization.md](null-cycle-principalization.md#point-ideal-generation-on-the-normal-model-forces-a-big-projection) also still applies in its stated stronger scope.

For the raw image, (7), (10), and (19) give two concrete criteria:

$$
\boxed{
\begin{array}{ll}
\mathrm{E3/E4}:&\sigma=1,\ r\ge5\ \Longrightarrow\ P\text{ big};\\
\mathrm{E5}:&1\le\sigma\le3,\ r\ge8-\sigma\ \Longrightarrow\ P\text{ big}.
\end{array}}
\tag{20}
$$

For E5, plane conics impose independent conditions on every length-at-most-three cluster: locally a length-three curvilinear cluster is separated by $1,x,x^2$, and the separated-support cases follow by elementary linear interpolation. Thus its restricted section space has dimension $6-\sigma$. If $P^3=0$, the positive-square transformed $E$ would dominate the surface image and restriction would inject all $r-1$ sections, contradicting (20). The quadric calculation for length one has three sections and is identical. No distinct-point count has been substituted for the restriction length.

## What is produced and what remains unproduced

For the actual fibre class (1)–(3), the smooth principalization, full fixed divisor, exact canonical cancellation, and the new weighted-node terms are all produced. The section system is the actual hyperplane-through-$z$ system. The operation therefore covers genuine intersecting and nonreduced fibres, rather than replacing their schemes by a disjoint reduced support.

The propagated two-section pencil alone does not identify $I_z\mathcal O_T$ with (1)–(2). It controls its own complete-intersection base ideal, whereas the full $M$-fibre ideal is generated by a different section space. Extra embedded structure, a larger multiplicity along $E$, nonplanar curve singularities, and residual rank jumps are not excluded by that pencil argument. Producing the required whole fibre and target-adjoint data universally remains open. No new note is used to relabel those missing assertions as established hypotheses.
