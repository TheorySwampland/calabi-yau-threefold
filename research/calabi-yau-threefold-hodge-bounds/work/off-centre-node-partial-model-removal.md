# Removal with off-centre nodes through a central partial model

Date: 2026-10-25. Status: new actual transition construction, pending separate mathematical review. Isolated nodes outside a smooth rational conic centre do not obstruct a controlled removal once the relative curve space has been reduced to the vertical surface span. The construction permits a central crepant partial model and therefore covers even discriminants and collided conductors. It does not assert that the original target itself always smooths.

## Result

Let $f:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold, with fibres of dimension at most one and exactly one exceptional prime $E$. Assume that its reduced image $B\simeq\mathbf P^1$ is smooth, the target is locally a canonical hypersurface of generic transverse type $A_1$ along $B$, and a resolution of the normalization of $E$ is rational. Suppose

$$
-E\text{ is }f\text{-nef},\qquad d=E^3\le4.
\tag{1}
$$

Assume that every actual projective small target on every allowed flop model over the carried base is nodal. This is supplied by [weighted small-transition saturation](zero-label-rank-two-nodal-saturation.md). The target may have isolated singularities off $B$.

After projective flops disjoint from $E$ and an actual intermediate contraction, there exist a smooth flop model $X'$, a canonical Gorenstein central partial model $P$, and an actual projective smoothing

$$
X'\longrightarrow P,\qquad P\rightsquigarrow T
\tag{2}
$$

to a smooth strict Calabi–Yau threefold. In the carried full-ring and minimum-transport scope, this transition decreases the null-prime count and preserves the carried Hilbert polynomial and actual minimum.

Use the notation of [the collided-conductor calculation](collided-conic-conductor-smoothing.md): $m$ is the number of nonnormal conic fibres, $r$ the number with collided conductor, $n_0$ the number of nodes on the normal part of the intermediate conic divisor, and $\kappa$ the Du Val rank on the final normalization of $E$. Then the constructed transition satisfies

$$
\boxed{
\begin{aligned}
\Delta S&\ge5m+2\kappa+2r+n_0-4,\\
\Delta\Phi&\ge16-4d+21m+6\kappa+6r+5n_0\ge0,\\
e_T&\le e_X-1,
\end{aligned}
\qquad
S=h^{1,1}+h^{2,1},\quad\Phi=h^{1,1}+5h^{2,1}.
}
\tag{3}
$$

Here $e_X,e_T$ denote null-prime counts, not Euler characteristics. No bound on the number of outside nodes is assumed. The distinction between smoothing $P$ and smoothing the initial $Z$ is part of the theorem.

## Produce the face and the nodal conic model

The [nef exceptional-centre theorem](nef-exceptional-centre-blowup-production.md) produces the actual factorization

$$
X\xrightarrow{\pi}W=\operatorname{Bl}_B Z\xrightarrow{g}Z,
\qquad \pi^*F=E,
\tag{4}
$$

where $F$ is an integral flat plane-conic divisor and $\pi$ is small and crepant. Small-target saturation makes $W$ nodal. In particular, every singular point of $Z\setminus B$, where $g$ is an isomorphism, is an ordinary double point. Its inverse image on $X$ is one ordinary small-resolution curve. These finitely many curves are pairwise disjoint and disjoint from $E$.

The local argument in [the internal-wall theorem](internal-wall-conic-endpoint-removal.md#nodality-bounds-the-conic-degeneration) makes every conic fibre either normal Du Val or one of

$$
x^2+t^2y^2+t^b z^2=0,\qquad b\ge2.
\tag{5}
$$

Thus all the normalization and differential calculations used below already apply. Put

$$
V_E=\operatorname{span}_{\mathbf Q}
\{[C]: C\subset E\text{ is a curve contracted by }f\}.
\tag{6}
$$

The annihilator construction in [movable face production](one-prime-movable-face-production.md#produce-the-face-with-precisely-the-required-curve-span) does not use smoothness or normality of $E$. Choose a rational divisor class $D\in V_E^\perp$ with nonzero degree on every outside curve whose class is not in $V_E$. It lies in the closed relative movable halfspace because it has degree zero on the generic ruling. Its directed program has negative curves only outside $E$. Each such ordinary flop changes the sign of that curve class and leaves $E$ and all other disjoint curves unchanged. After finitely many steps, $D$ is relatively nef and semiample.

Its contraction retains precisely the outside curves in $V_E$. Near the image of $E$, this contraction has the same complete fibres as the original map, so its subsequent map to $Z$ is an isomorphism on a neighbourhood of $B$. In particular the smooth curve, conic model and its invariants are unchanged. Replace $X\to Z$ by this selected factor. It now satisfies

$$
N_1(X/Z)_{\mathbf Q}=V_E,\qquad
\rho:=\rho(X/Z)=\dim V_E
\le9-d-m-\kappa-r.
\tag{7}
$$

The last inequality is the conductor-topology bound $b_2(E)-1$ from the collided-conductor theorem. Its proof involves only curves in $E$; every other contracted class has now been placed in that span. Let $M$ be the number of retained outside nodes.

This is an actual projective factor construction. It makes no claim that arbitrary local small-resolution choices are projective.

## Smooth the centre while allowing persistent nodes

The free-section lifting proof extends across the outside nodes without a new obstruction. On the nodal intermediate $W$, the exact comparison

$$
0\longrightarrow\pi^*\Omega_W^1
\longrightarrow\Omega_X^1
\longrightarrow\bigoplus_j\Omega_{A_j}^1
\longrightarrow0
\tag{8}
$$

includes all small-resolution curves, including those outside $E$. Consequently the image of $H^1(W,\Omega_W^1)$ in $H^1(X,\Omega_X^1)$ already has zero degree on every such curve. The actual-blowup cotangent kernel remains supported on $F$, and $H^0(F,\Omega_{F/B}^1)=0$ by the standard or collided-conductor calculation. The divisor-class descent in [the nodal-blowup proof](nodal-blowup-nonnormal-conic-smoothing.md#global-lifting) therefore tests every contracted curve, including the outside curves. It gives

$$
T\operatorname{Def}(Z)\twoheadrightarrow
H^0(B,\mathcal O_B(4-d)).
\tag{9}
$$

The sheaf $\mathcal T_Z^1$ has this free line quotient and only finite-support additional terms, including the outside nodes. Hence $H^1(\mathcal T_Z^1)=0$ for $d\le4$, and the same canonical locally hypersurface unobstructedness theorem applies. Choose a free section which is a unit at every dissident point and has simple zeros elsewhere. Lift and integrate it to an actual projective family

$$
\mathcal Z\longrightarrow\Delta,\qquad \mathcal Z_0=Z.
\tag{10}
$$

The unit-section argument smooths the entire old curve neighbourhood. At an outside node, the parameterized Morse lemma gives

$$
xy-zw=\sigma_j(t).
\tag{11}
$$

After shrinking the punctured disk, the only remaining singularities are those nodes for which $\sigma_j$ vanishes identically. The general fibre $Q$ is therefore a projective terminal Gorenstein Calabi–Yau threefold with at most $M$ nodes. No smoothing of these nodes has yet been inferred from (9).

## Factorialize a terminal neighbour

After a finite parameter base change, take a projective small modification

$$
\Psi:\mathcal P\longrightarrow\mathcal Z
\tag{12}
$$

whose sufficiently general fibre $\widetilde Q$ is $\mathbf Q$-factorial. The construction is the terminal-neighbour step in [Gross, proof of Lemma 1.6](https://arxiv.org/pdf/alg-geom/9512002#page=12): extend a finite collection of generic non-Cartier divisor classes and make their transforms rationally Cartier by small projective modifications.

Here one can also use modern small factorialization directly. The total family is normal and the central pair is plt by inversion of adjunction. The generic nodal Weil-divisor quotient has finite rank, with its local images contained in the sum of the finitely many node class groups. Choose generators after a finite field extension and spread them to horizontal divisors. A small $\mathbf Q$-factorialization of the total space makes their transforms $\mathbf Q$-Cartier. Every generic Weil divisor class then becomes $\mathbf Q$-Cartier. Existence of the total modification is [BCHM, Corollary 1.4.3](https://arxiv.org/pdf/math/0610203#page=10); finite base change and plt adjunction are handled exactly as in [the relative model construction](relative-generic-model-replacement.md#small-factorialization-and-movable-extension).

The central fibre $P$ of $\mathcal P$ is irreducible, reduced, normal, Gorenstein canonical and crepant birational to $Z$. It is the Cartier strict transform of $Z$ because (12) has no exceptional divisor. Write

$$
\psi:P\longrightarrow Z.
\tag{13}
$$

Its only possible exceptional divisor is the valuation of $E$. Indeed, that is the sole crepant exceptional divisorial valuation over $Z$, as computed on the smooth crepant $X$. There are no exceptional surfaces over isolated points, and every fibre of (13) has dimension at most one. Relative directed flops provide a smooth model $X'$ of $X$ with a projective crepant map $X'\to P$, as in [the one-divisor specialization proof](single-divisor-smoothing-null-prime-decrease.md#there-are-only-two-divisorial-possibilities).

The generic morphism $\widetilde Q\to Q$ is a small modification of a nodal threefold. It resolves some number $q$ of the persistent outside nodes and is an isomorphism at the others. Thus

$$
0\le q\le M.
\tag{14}
$$

The projective $\mathbf Q$-factorial terminal threefold $\widetilde Q$ smooths by [Namikawa–Steenbrink, Theorem 1.3](https://archive.mpim-bonn.mpg.de/id/eprint/3743/1/preprint_1995_81.pdf#page=8). Open versality at nearby fibres, or the same composition-of-deformations step used by Gross, places smooth fibres in a deformation component of $P$ whose closure contains the origin. An analytic curve through the origin and that open smooth locus gives an actual smoothing of $P$. Its smooth fibre $T$ may be chosen in the same smooth deformation component as the smoothing of $\widetilde Q$. Extension of an ample Cartier divisor makes the smoothing projective.

This proves (2). It permits $P\ne Z$; a finite base change with square transverse coefficient can extract $E$ in the central fibre. No nonsquare condition, no claim that $\Psi$ is an isomorphism near $B$, and no full smoothing of $Z$ is needed.

## The generically retained resolutions have no negative cost

The actual conic model and its $3m+n_0+M$ nodes give

$$
e(X)-e_{\mathrm{vir}}(Z)
=28-4d+2(3m+n_0+M).
\tag{15}
$$

The proof of the conic virtual-Chern formula is local along $B$ and is unchanged by nodes off that curve. Each additional small-resolution node contributes two, as usual.

Virtual Euler characteristic is constant in the locally complete-intersection family (10), so $e_{\mathrm{vir}}(Q)=e_{\mathrm{vir}}(Z)$. Resolving an ordinary node increases virtual Euler characteristic by two. Smoothing the remaining nodes of $\widetilde Q$ then gives

$$
e(T)=e_{\mathrm{vir}}(\widetilde Q)
=e_{\mathrm{vir}}(Z)+2q.
\tag{16}
$$

In particular, this calculation never assumes that $W$, $Z$ or $Q$ has a full smoothing when that has not been constructed. Put $u=M-q\ge0$ and $\delta=h^{1,1}(X)-h^{1,1}(T)$. The Cartier classes from $Z$ extend through (10), pull back through (12), and extend through the terminal smoothing. The usual Picard-extension argument gives

$$
\delta\le\rho.
\tag{17}
$$

Equations (15)–(17) yield

$$
\begin{aligned}
e(X)-e(T)&=28-4d+6m+2n_0+2u,\\
\Delta S&=14-2d+3m+n_0+u-2\delta,\\
\Delta\Phi&=70-10d+15m+5n_0+5u-6\delta.
\end{aligned}
\tag{18}
$$

Using (7), one obtains the stronger bounds

$$
\boxed{
\begin{aligned}
\Delta S&\ge5m+2\kappa+2r+n_0+u-4,\\
\Delta\Phi&\ge16-4d+21m+6\kappa+6r+5n_0+5u.
\end{aligned}}
\tag{19}
$$

A node which remains resolved in the generic partial model merely removes its own extra $+2$ contribution from (15). It does not consume any of the conic contribution. This is why the number of off-centre nodes does not cause an uncontrolled loss.

## Prime decrease in both central cases

Suppose first that (13) does not extract $E$. Then $X'\to P$ has exactly one exceptional prime. Its reduced centre $B'$ maps properly and birationally to $B$. This map of integral curves is finite; since $B$ is normal, it is an isomorphism. Thus $B'\simeq\mathbf P^1$, including at the finitely many points where (13) may have extra small fibres. Apply [the one-divisor smoothing specialization theorem](single-divisor-smoothing-null-prime-decrease.md) to the actual smoothing $P\rightsquigarrow T$. It gives $e_T\le e_X-1$.

Suppose next that (13) extracts a divisor $\overline E$. Then $P$ is terminal: every crepant exceptional divisorial valuation over $Z$ is already a divisor on $P$. The map $X'\to P$ is small, and is nodal under the saturation hypothesis.

The divisor $\overline E$ cannot be $\mathbf Q$-Cartier. Here the persistence proof works already in the family (12), whose general fibre need only be terminal. If $\overline E$ were $\mathbf Q$-Cartier, the index-one terminal local class-group statement would make it Cartier. Rationality and the fibre-dimension bound give

$$
R^1\psi_*\mathcal O_{\overline E}=0,
\qquad \psi_*\mathcal O_{\overline E}=\mathcal O_B,
\qquad H^1(\overline E,\mathcal O_{\overline E})=0.
\tag{20}
$$

The Stein equality uses only integrality, generic connectedness and normality of the smooth curve $B$. Cartier adjunction and Serre duality give $H^1(\overline E,\omega_{\overline E})=0$, hence $H^1(P,\mathcal O_P(\overline E))=0$. Since $H^2(P,\mathcal O_P)=0$, its line bundle and defining section extend in $\mathcal P$. Their zero set is a horizontal divisor.

The small total map $\Psi$ cannot contract that horizontal divisor. Its image is a horizontal divisor of dimension three in $\mathcal Z$, but its central support lies in $\psi(\overline E)=B$, of dimension one. The zero set of the parameter on a horizontal three-dimensional integral component has a two-dimensional component. Properness gives a contradiction. This is the same persistence argument as [the one-divisor proof](single-divisor-smoothing-null-prime-decrease.md#the-extracted-prime-cannot-be-rationally-cartier), now applied before the final terminal smoothing.

Let $E'\subset X'$ be its strict transform. Non-$\mathbf Q$-Cartierness implies that some curve $\Gamma$ contracted by $X'\to P$ satisfies

$$
E'\Gamma\ne0;
\tag{21}
$$

otherwise relative numerical descent would make $\overline E$ rationally Cartier. The null-prime label matrix of this actual small transition therefore has positive rank. The [small-transition specialization theorem](small-transition-null-prime-decrease.md#the-local-cartier-constraint-removes-a-dimension), applied to the constructed smoothing of $P$, again gives $e_T\le e_X-1$.

In both cases the carried divisor is the pullback of its extension from (10); the standard carried Hilbert-polynomial and minimum transport applies. Together with (19), this proves (3).

## Consequence for an internal wall

The [first-internal-wall estimate](internal-wall-conic-endpoint-removal.md#the-first-internal-wall-from-degree-seven-or-eight) only uses the smooth rational centre and the directed ordinary walls. Starting from degree eight or seven, the first internal wall forces the nef endpoint degree to be at most four. The preceding theorem then supplies a controlled removal even when that endpoint target has isolated singular points outside the centre.

Thus smoothness of the target away from the centre is no longer a necessary hypothesis for that one-prime internal-wall removal. Singular centres and the existence of a one-prime factor in a multiple-prime configuration remain separate issues. The original target need not be the target of the final smoothing; the actual central partial model and its prime loss are what close the removal step.
