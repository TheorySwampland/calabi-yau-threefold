# A plane-orthogonal pencil absorbs vertical correction

Date: 2026-10-25. Status: new deduction, pending separate mathematical review. Pairing with a target divisor orthogonal to every unbounded point-plane image cancels their coefficients before estimating the pencil degree. This removes the vertical exclusion from that sector, including higher point-supported base structure of arbitrary order. The argument uses the actual coordinate divisor and its bounded safe charge, not rigidity as a coefficient bound.

## Result

Use the actual-relation setting of [null-curve nonplane charge](null-curve-nonplane-charge-bound.md). Thus the smooth strict Calabi–Yau source $X$ lies in the nonfibred branch, $H$ is its free birational minimum movable-volume selector with $c_2(X)H\ge2H^3$, and the chosen genuine rank-six relation has three-dimensional coordinate image. Positive-$H$-degree base curves are generically lci, the canonical full-evaluation excess is zero, and null base curves may be arbitrary.

Let

$$
d=H^3,\qquad s\le11,\qquad
T=(2,A)\subset Q^4\subset\mathbf P^5,
\qquad 2\le A\le24,
\qquad e=\deg(X\dashrightarrow T)\le12,
\tag{1}
$$

and assume $T$ is normal. Let $S$ be a general target hyperplane section and $h=\mathcal O_S(1)$. Mark every plane $\Pi_i\subset T$ which is the image of at least one coordinate Rees divisor with point centre on the source ample model. Put $C_i=\Pi_i\cap S$.

Suppose $P$ is a nef Cartier divisor on $S$ satisfying

$$
h^0(S,\mathcal O_S(P))\ge2,\qquad
P C_i=0\text{ for every marked plane},
\qquad p=hP.
\tag{2}
$$

Then

$$
\boxed{d\le4p(e+182294)+2s.}
\tag{3}
$$

There is no restriction on positive-degree vertical curves over $S$, or on the orders of the point-supported base structure producing them. The Cartier and orthogonality conditions in (2) are actual conditions on the target divisor. Finite numerical matrices alone do not supply either a Cartier divisor or a bound for a Cartier index.

The principal application is an effective Cartier kernel sum $P=\sum_i a_iC_i$ for the complete marked plane matrix. If that kernel gives a pencil, the nonplane charge controls its pulled-back degree even when the individual numerical plane pullbacks have arbitrarily large vertical coefficients.

## Pushforward of the source polarization

Let $f:X\to Z$ be the crepant ample model and $H=f^*A_Z$. On a smooth resolution of the normalized coordinate graph over $Z$, write

$$
\pi:Y\to Z,\qquad g:Y\to T,
\qquad L=g^*\mathcal O_T(1)=\pi^*A_Z-D,
\qquad D\ge0.
\tag{4}
$$

Resolve a general member of $|L|$ to obtain a smooth surface $V$ with a proper generically finite map $g_V:V\to S$ of degree $e$. Write $\mathcal H$ for the pulled-back source polarization and $D_V$ for the full coordinate divisor on $V$. Thus

$$
\mathcal H\sim g_V^*h+D_V.
\tag{5}
$$

Split the graph divisor according to its centre on $Z$ and its coordinate image. Its point-centred plane part pushes to the marked curves with nonnegative integral coefficients $\beta_i$. Everything else having a surface image goes into an effective Weil divisor $R$ on $S$. Divisors with coordinate image of dimension at most one give no divisor after pushing a general surface section. Therefore

$$
(g_V)_*D_V=\sum_i\beta_i C_i+R.
\tag{6}
$$

The coefficient $\beta_i$ is a sum of $q_F\deg(F\to\Pi_i)$ over the point-centred inverse divisors, and may be unbounded. If the same plane also has curve-centred branches, their contributions can remain in $R$.

All curve-centred contributions and all point-centred nonplane contributions have bounded total degree. The accepted charge estimates give

$$
\begin{aligned}
hR
&\le b_C+\mu_{P,\mathrm{np}}\\
&\le44+182250
=182294.
\end{aligned}
\tag{7}
$$

In particular $R$ is allowed to contain a plane. Equation (7) uses the total curve charge, not only its nonplane part. Point centres on $Z$ include all relevant divisors above null curves of $X$.

Pushing (5) forward and using the norm of a rational function for linear equivalence gives

$$
(g_V)_*\mathcal H
\sim e h+\sum_i\beta_i C_i+R.
\tag{8}
$$

Because $P$ is Cartier, ordinary pullback and the projection formula apply without a finite-neighborhood assumption. Equations (2) and (8) give the exact cancellation

$$
\boxed{
\mathcal H\cdot g_V^*P
=e p+P R.
}
\tag{9}
$$

No bound on the individual vertical coefficients of $g_V^*P$ is assumed. They contribute to the left side of (9), and their total weighted contribution is already included in the pushforward identity. The estimate below consequently bounds their total positive-$\mathcal H$-degree contribution. The $\beta_i$ themselves are neither bounded nor assumed equal across inverse branches.

## Bounding the remaining intersection

For an integral curve $B\subset S\subset\mathbf P^4$ of degree $b$, there is a hypersurface of degree at most $b$ containing $B$ and not containing $S$. One elementary construction projects $B$ to a plane curve from a general line in $\mathbf P^4$, with the fibre through a chosen point of $S\setminus B$ disjoint from $B$. Pull back the image equation. The projection and image-degree argument is the curve version of [the bounded hypersurface replacement](plane-intersection-graph-norm-bound.md#bounded-hypersurface-replacement).

Its restriction is an effective Cartier divisor $F_B\sim m_Bh$ on the normal surface, with $F_B\ge B$ and $m_B\le b$. Since $P$ is nef,

$$
P B\le P F_B=m_Bp\le bp.
\tag{10}
$$

This does not require $B$ to be Cartier or disjoint from the support of $P$. Summing (10) over the effective divisor $R$ and applying (7),

$$
0\le P R\le p\,hR\le182294p.
\tag{11}
$$

Consequently (9) yields

$$
\mathcal H\cdot g_V^*P\le p(e+182294).
\tag{12}
$$

Choose two independent sections of $P$. After removing their common divisor and resolving the remaining base points, they define a rational pencil. A fibre class is represented by an effective divisor bounded by the pullback of a member of $|P|$. Its pulled-back pencil on a resolution of the source coordinate section therefore has $H$-degree

$$
f_{\mathrm{pencil}}\le\mathcal H\cdot g_V^*P
\le p(e+182294).
\tag{13}
$$

The [reflexive rational-pencil theorem](plane-kernel-rational-pencil-bound.md#reflexive-elementary-transform) applies to the possibly nonnormal source section and gives $d\le4f_{\mathrm{pencil}}+2s$. This proves (3). Point-supported source defects do not enter that theorem's curve conductor term.

## Complete cubic kernel

Take $A=3$. Suppose the full marked Mumford matrix has a connected zero-eigenvalue block with a positive primitive integral kernel vector, and suppose the corresponding sum $P$ is Cartier. Extending the vector by zero to the other blocks gives

$$
PC_i=0\quad\text{for every marked plane},\qquad
P^2=0.
\tag{14}
$$

The effective divisor $P$ is nef: its intersection with its components is zero, and intersection with every other integral curve is nonnegative. On the normal complete-intersection surface $S=(2,3)$, one has $K_S\sim0$ and $\chi(\mathcal O_S)=2$. Cartier Riemann–Roch and Serre duality give $h^0(P)\ge2$, exactly as in [the kernel-pencil theorem](plane-kernel-rational-pencil-bound.md#the-degree-six-target-boundary). Thus (2) holds.

The finite marked-surface matrix theorem bounds the primitive kernel coefficients, and hence $p$, over the bounded target family. This proves a uniform volume bound for every such Cartier kernel block, including kernels through singular curves and arbitrary positive-degree vertical corrections. Other disconnected blocks may have positive eigenvalues; their plane coefficients still pair to zero with this kernel.

For an explicit safe constant, assume every plane in the chosen zero block meets $\operatorname{Sing}T$ finitely. Its line matrix is $G-2I$, and the primitive affine-diagram coefficients are at most six. The [plane count](minimum-selector-nonuniruled-branch-support.md#plane-count) gives at most $2A^3=54$ planes in the entire cubic target. Hence $p\le324$, while $e\le8$ and $s\le11$. Formula (3) gives

$$
\boxed{d\le236263414.}
\tag{15}
$$

This large constant is only an explicit witness to uniformity. The preceding bound $588$ remains much sharper when its vertical hypothesis, or the [whole-line Cartier replacement](vertical-plane-cartier-line-bound.md), applies.

It is sufficient that $P$ be orthogonal to all point-centred plane images, not every plane on $T$. The latter is a convenient target-only stronger condition. If the marked matrix has an affine subgraph joined to other marked planes, its kernel sum need not satisfy (14); the remaining intersections then retain the unbounded coefficients in (8). No cancellation for those coefficients is asserted.

## Higher degree and remaining issue

The same argument applies at any $A$ to a nef Cartier divisor satisfying (2) and having bounded hyperplane degree. For example, an eight-plane three-regular $(2,4)$ kernel with $hP=8$ and $h^0(P)\ge2$ gives a uniform volume bound without a vertical exclusion whenever it is orthogonal to every point-plane image. The target Riemann–Roch calculation producing that pencil is [the degree-eight kernel theorem](plane-kernel-rational-pencil-bound.md#the-degree-eight-kernel-on-a-degree-eight-target).

The new mechanism removes the vertical valuation problem by cancellation against an actual pencil class. It does not force every nonnegative plane matrix to have such a class. A non-Cartier kernel at a non-klt singularity, a kernel not orthogonal to some unbounded point-plane image, or a higher-degree nef class without two sections remains outside (3). The conclusion concerns the stated actual-relation minimum-selector branch; it does not establish that branch for every Calabi–Yau threefold.

## Non-Cartier height continuation

The [elliptic-height coefficient theorem](elliptic-plane-height-norm-bound.md) treats a separate non-Cartier two-plane sector without manufacturing a pencil. For a simple-elliptic $\widetilde E_7$ centre, the numerical kernel has degree zero on the exceptional elliptic fibres. If its Mordell–Weil projection has positive height, the actual norm relation gives bounded transverse contact and only linear growth of the global restricted degree, while the kernel coefficient produces quadratic height growth. This bounds the negative plane coefficients for a fixed resolved target, and uniformly under the stated bounded resolved-family conditions.

In particular it handles the recorded normal rational two-plane target despite its lack of any reflexive kernel pencil. The [several-kernel extension](multiple-plane-height-norm-bound.md) now bounds arbitrarily many marked negative plane coefficients when their matrix is negative semidefinite and every zero block has a positive intersection-height witness on an exceptional surface. The estimate also applies beyond elliptic surfaces; it retains the actual effective norm relation and bounded resolved-family data.

The [cubic trace-exclusion theorem](cubic-elliptic-trace-exclusion.md) proves that the exceptional elliptic surface of every stated cubic two-plane $\widetilde E_7$ sector is rational. Its zero-height alternative supplies a Cartier pencil $m(C_++C_-)$ with $m\le6$ and hyperplane degree at most twelve. If the pair is a complete zero block of the matrix of all point-centred plane images, (3) then gives $d\le8750518$, with arbitrary vertical corrections. A bound only on the negative norm coefficients of other planes does not establish this full orthogonality condition.

The [source-cost theorem](nonisotrivial-elliptic-source-cost.md) independently shows that a varying elliptic centre requires either a transverse base ideal contained in $\mathfrak m^2$ or nonrational graph singularities over a source point; the latter can occur locally even on a smooth source. Other zero-height configurations and point-plane classes not orthogonal to an available pencil remain unresolved.

The independent [canonical moving-volume theorem](canonical-moving-volume-bound.md) now bounds the entire actual high-Chern minimum-selector branch, and the adjacent range $c_2(X)H\ge2H^3-8$, without these target-pencil hypotheses. The remaining qualifications above delimit this particular cancellation method; they no longer delimit the Hodge-bound result in that source branch.
