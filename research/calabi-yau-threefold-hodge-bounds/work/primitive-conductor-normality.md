# Conductor correction and normality

Date: 2026-10-23. Status: new global deduction from the conductor correction identity, the hypersurface classification, and an ambient normal-bundle argument, pending separate mathematical review. This closes the nonnormal primitive section branch in the high-Chern range. It does not bound the primitive volume or establish global generation.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, let $L$ be numerically primitive and ample, and assume

$$
d=L^3\ge730,\qquad c_2(X)L\ge2d.
$$

Then a general member $D\in|L|$ is normal and has only Du Val singularities:

$$
\boxed{D\text{ is a normal canonical surface}.}
\tag{1}
$$

In particular, the complete base ideal has no curve of generic order two. Curves of generic order one and isolated base points are not excluded.

The argument proves the following intrinsic-ambient criterion. Let $D$ be an integral Gorenstein stable surface, let $q:Z\to D$ resolve its normalization, and assume

$$
h^1(D,\mathcal O_D)=h^1(Z,\mathcal O_Z)=0,
\qquad
h^0(D,\omega_D)=h^0(Z,\omega_Z)>0.
\tag{2}
$$

Suppose a neighbourhood of the entire reduced conductor $T$ embeds $D$ as a Cartier divisor in a smooth threefold with trivial canonical bundle. Then $D$ is normal and Du Val. The ambient neighbourhood may come from the smooth locus of a singular Calabi–Yau ample model; no smoothness away from $T$ is used.

Thus, for [an arbitrary-rank high-volume minimum selector](minimum-volume-castelnuovo-descent.md), a nonnormal ample-model section can remain only if its conductor meets the singular locus of the threefold ample model. The hypersurface classification and ambient normal-bundle step below are not asserted at those singular-ambient points.

## The local cost has one positive case

Assume towards a contradiction that $D$ satisfying (2) is nonnormal. Write $\nu:\overline D\to D$ for its normalization, $b:Z\to\overline D$ for a resolution, $T$ for the conductor downstairs, and $B$ for the conductor on $\overline D$. Set

$$
d=K_D^2>0,\qquad e=K_D\cdot T>0.
$$

The [correction identity](semismooth-conductor-exclusion.md#an-exact-budget-for-the-remaining-local-correction) is

$$
\beta+4\delta_T=2e+\operatorname{ram}+4\delta_B+4\ell,
\tag{3}
$$

where $\beta$ is the total different degree on the normalized conductor, $\delta_T$ and $\delta_B$ are the two curve-normalization defects, $\operatorname{ram}$ is the ramification degree of the normalized double cover, and $\ell=h^0(R^1b_*\mathcal O_Z)$.

The relevant singularities are hypersurfaces because the ambient threefold is smooth along $T$. [Liu–Rollenske, *Two-dimensional semi-log-canonical hypersurfaces*, Table 1 and Propositions 3.1 and 4.1](https://www.uni-marburg.de/en/fb12/research-groups/acg/papers/slc_hypersurfaces.pdf), give the exhaustive nonnormal list. The local contributions to the left side of (3), after moving the other local terms to that side, are:

| Surface point | Different degree | $\delta_T$ | $\delta_B$ | Ramification | Net cost |
| --- | --- | --- | --- | --- | --- |
| Ordinary double crossing | $0$ | $0$ | $0$ | $0$ | $0$ |
| Pinch point | $0$ | $0$ | $0$ | $1$ | $-1$ |
| Degenerate cusp with smooth $T$ | $2$ | $0$ | $1$ | $0$ | $-2$ |
| Degenerate cusp with nodal $T$ | $4$ | $1$ | $2$ | $0$ | $0$ |
| Ordinary triple crossing $xyz=0$ | $6$ | $2$ | $3$ | $0$ | $2$ |

Here the normalization is rational along the conductor, so its local contribution to $\ell$ is zero. At a degenerate cusp with $k$ nodes of $B$ above it, the different has $2k$ reduced preimages, $\delta_B=k$, $\delta_T=k-1$, and the normalized double cover is unramified. The cost is therefore $2k-4$. The hypersurface list has $k=1,2,3$, with $k=3$ only for $xyz=0$. These conductor facts follow from [Franciosi–Pardini–Rollenske, proof of Theorem 3.2's Addendum and Lemma 3.5, pp. 8–9](https://arxiv.org/pdf/1403.2159#page=8). The rational normalization chains are described in [Liu–Rollenske, Remark 2.9, pp. 6–7](https://arxiv.org/pdf/1307.1999#page=6).

Let $N$ count ordinary triple crossings, $N_s$ count the smooth-conductor degenerate cusps, $N_p$ count pinch points, and $\ell_{\mathrm{off}}$ denote the contribution to $\ell$ away from the conductor. Equation (3) becomes

$$
\boxed{2e=2N-2N_s-N_p-4\ell_{\mathrm{off}}.}
\tag{4}
$$

In particular, $N\ge e$. The positive contribution of an ordinary triple crossing is retained; it is the key term in the global comparison.

## The conductor degree forces equality everywhere

Write $T=\bigcup_{i=1}^nT_i$, set $l_i=K_D\cdot T_i\in\mathbf Z_{>0}$, and let $g_i$ be the genus of its normalization. Then

$$
\sum_i l_i=e,\qquad n\le e.
$$

The conductor-subcurve inequality of [Liu–Rollenske, Lemma 4.7, pp. 17–19](https://arxiv.org/pdf/1211.1291v4#page=17), gives

$$
l_i\ge2g_i-2+
\sum_{p\in T_{\mathrm{sing}}}\mu_p(T_i),
\tag{5}
$$

where $\mu_p(T_i)$ counts the branches of $T_i$ at $p$. Summing (5), and noting that each ordinary triple crossing contributes three conductor branches, gives

$$
3N\le\sum_{p\in T_{\mathrm{sing}}}\mu_p(T)
\le e+2n-2\sum_i g_i\le3e.
\tag{6}
$$

Together with $N\ge e$, every inequality is an equality. Consequently

$$
N=e,\qquad n=e,\qquad l_i=1,\qquad g_i=0,
\tag{7}
$$

and the only singular points of $T$ are the $e$ ordinary spatial triple points. Equation (4) then forces

$$
N_s=N_p=\ell_{\mathrm{off}}=0.
\tag{8}
$$

The nodal-conductor degenerate cusps have zero cost in (4), but are excluded by the equality in (6), which leaves no branch budget for their conductor nodes. Thus along its conductor $D$ has only ordinary double and ordinary triple crossings. Its normalization is smooth there. Away from the conductor it has only rational Gorenstein singularities, hence Du Val singularities, by (8).

Each $T_i$ is a rational curve of canonical degree one and has exactly three branches over the triple-point set. The normalized conductor double cover is unramified. Since each normalized $T_i$ is $\mathbf P^1$, that double cover splits into two copies of $\mathbf P^1$.

The argument up to this point does not require $e\le2$. In the originally targeted range it says that $e=1$ would have one rational degree-one conductor component and one ordinary triple point, while $e=2$ would have two such components and two ordinary triple points. The next step excludes both configurations simultaneously.

## The two branch-normal lines

Choose the minimal Du Val resolution $b:Z\to\overline D$. It is an isomorphism near $B$, and is crepant elsewhere. We continue to denote the conductor's strict transform by $B$. Then

$$
A=q^*K_D=K_Z+B,\qquad
A^2=d,\qquad AB=2e.
\tag{9}
$$

For each $T_i$, let $C_i\simeq\mathbf P^1$ be its normalization and let

$$
h_i:C_i\longrightarrow X
$$

be its map into the smooth ambient neighbourhood. It is an immersion: the only singularities of $T$ are ordinary spatial triple points, and each normalized branch has nonzero tangent vector. Its rank-two normal bundle $N_{h_i}$ therefore satisfies

$$
\det N_{h_i}\simeq\omega_{C_i}\simeq\mathcal O_{\mathbf P^1}(-2),
\tag{10}
$$

using the trivial ambient canonical bundle.

The split conductor cover gives two immersed lifts

$$
f_i^+,f_i^-:C_i\longrightarrow Z,
\qquad \iota qf_i^+=\iota qf_i^-=h_i,
$$

where $\iota$ denotes the ambient inclusion near $T$. Let $M_i^+$ and $M_i^-$ be their rank-one immersion normal bundles. These are defined on the normalized curves; a conductor component on $Z$ itself may have nodes. Differentiating the two local surface branches gives line-subbundle inclusions

$$
M_i^+,M_i^-\hookrightarrow N_{h_i}.
$$

Their wedge is nowhere zero. At an ordinary double crossing this follows from the two transverse surface branches. At an ordinary triple crossing, fix one conductor branch, for instance the $z$-axis of $xyz=0$. Its two lifts lie on the planes $x=0$ and $y=0$. Modulo the tangent of the $z$-axis, their normal lines are respectively the $y$ and $x$ directions, so they still span the full rank-two normal space. There is no ramification or extra zero at this point. Hence

$$
M_i^+\otimes M_i^-\simeq\det N_{h_i}.
\tag{11}
$$

For an immersion $f:C\to Z$ from a smooth curve into a smooth surface,

$$
\deg N_f=2g(C)-2-K_Z\cdot f_*C.
$$

Taking degrees in (11), and using $g(C_i)=0$, gives

$$
-4-K_Z\cdot\bigl((f_i^+)_*C_i+(f_i^-)_*C_i\bigr)=-2.
$$

The $2e$ lifted components together are precisely the reduced conductor $B$. Summing over $i$ yields

$$
\boxed{K_ZB=-2e,\qquad B^2=4e.}
\tag{12}
$$

The second equality follows from (9). Using immersion normal bundles is essential: replacing them by the normal bundle of an already nodal conductor component would omit its node correction.

## Hodge index excludes the forced configuration

The divisor $A$ is nef and big. Hodge index applied to $A$ and $B$, using (9)–(12), gives

$$
4e^2=(AB)^2\ge A^2B^2=4de.
$$

Since $e>0$, this forces $e\ge d$. On the other hand, (2) gives a nonzero holomorphic canonical section on $Z$, so $K_Z$ is effective. Nefness of $A$ and (9) imply

$$
0\le AK_Z=d-2e,
$$

and hence $e\le d/2$. This contradicts $d>0$.

Therefore $D$ is normal. The same cohomological hypothesis (2) then makes the resolution Leray sequence force $R^1q_*\mathcal O_Z=0$. Thus $D$ has rational Gorenstein singularities and is Du Val. This proves the intrinsic-ambient criterion.

## Application to the complete primitive system

The accepted [stable-section theorem](primitive-stable-section-exceptional-surface.md) supplies an integral Gorenstein stable general member. The [Castelnuovo descent](primitive-castelnuovo-pencil-descent.md) supplies (2), with

$$
h^0(D,\omega_D)=h^0(Z,\omega_Z)=r-1\ge243.
$$

The ambient $X$ is smooth with trivial canonical bundle along every possible conductor component, so the criterion proves (1). Its crepant resolution now has canonical volume exactly $d$; no conductor or noncanonical discrepancy remains on a general section.

The base-order restrictions are compatible with the eliminated configuration. The conductor would consist of curves where the complete base ideal has generic order two. At a forced ordinary triple point, choose the three conductor branches to be the coordinate axes. Every section belongs to

$$
(x,y)^2\cap(x,z)^2\cap(y,z)^2.
$$

This intersection has no term of degree below three, and its degree-three part is spanned by $xyz$. Together with the established point-order upper bound three, this would force exact base order three and a common one-dimensional cubic leading term. Thus the positive local cost is compatible with the point-order bound; it is the global normal-bundle and Hodge-index comparison that excludes it.

## Remaining scope

For a singular ample model, the argument applies if the whole conductor lies in its smooth locus. It does not replace singular-ambient conductor points by hypersurface points, nor does it bound conductor components of zero degree on a nef pullback section upstairs. Consequently the arbitrary-rank residual is reduced to conductor meeting the singular locus of the ample model.

In the smooth primitive setting, nonnormality and normal noncanonical singularities of a general section are now excluded. The residual problem is a normal Du Val canonical section with large volume and no free low-genus pencil. Base curves of order one and isolated base points still prevent an automatic passage to a free or very ample polarization, and no uniform Hodge bound is claimed here.

## Nef and big ordinary-crossing extension

There is a further extension that allows conductor components of canonical degree zero. Let $D$ be an integral Gorenstein slc Cartier surface in a smooth threefold with trivial canonical bundle near its conductor, assume $K_D$ is nef and big, and retain the cohomological hypothesis (2). Suppose every point on the conductor is an ordinary double crossing, a pinch point, or an ordinary triple crossing. Then $D$ is normal and Du Val.

To prove this, suppose its conductor is nonempty. The normalization is smooth along its nodal conductor $B$. Resolve the isolated singularities away from $B$, and keep the notation

$$
A=q^*K_D,\qquad d=A^2>0,\qquad e=\tfrac12 AB\ge0.
$$

The boundary formula is $A=K_Z+B+C$, where $C$ is exceptional over points away from the conductor, so $AC=BC=0$. Set $\ell=h^0(R^1b_*\mathcal O_Z)$, let $N$ count ordinary triple crossings, let $r$ count pinch ramification points, and put

$$
G=\sum_i\bigl(g(T_i^\nu)-1\bigr).
$$

The conductor correction identity still gives

$$
2e=2N-r-4\ell.
\tag{13}
$$

There are $3N$ nodes of $B$. Normalized adjunction and Riemann–Hurwitz for $\pi:\widetilde B\to\widetilde T$ therefore give

$$
\deg K_{\widetilde B}=2e-6N=4G+r.
\tag{14}
$$

The normalized map $h:\widetilde T\to X$ is an immersion. Let $M$ be the immersion normal bundle of $\widetilde B\to Z$. At ordinary double and triple points the two normal lines wedge nontrivially, exactly as above. At a pinch point their wedge has the simple ramification zero calculated in [the semismooth normal-line argument](semismooth-conductor-exclusion.md#the-normal-line-at-a-pinch-point). Hence

$$
M\otimes\sigma^*M
\simeq\pi^*\det N_h(-\operatorname{Ram}(\pi)),
\qquad 2\deg M=4G-r.
$$

Since $\deg M=\deg K_{\widetilde B}-K_ZB$, equation (14) yields

$$
K_ZB=2G+\frac{3r}{2}.
$$

Eliminating $G$ and $N$ using (13)–(14), and using $BC=0$, gives the useful exact identity

$$
\boxed{B^2=2e-K_ZB=4e+\frac r2+6\ell\ge4e.}
\tag{15}
$$

If $e>0$, Hodge index again gives $d\le e$, while the positive canonical section in (2) gives $0\le AK_Z=d-2e$, a contradiction. If $e=0$, the nonzero effective divisor $B$ is orthogonal to the nef big class $A$, so Hodge index requires $B^2<0$, contradicting (15). This handles all canonical-degree-zero conductor components without counting them by degree. Once normality is known, (2) again makes the singularities Du Val.

This extension includes pinch points; the equality $N=e$ is needed only in the special case $r=\ell=0$. General degenerate cusps remain outside this addendum: resolving their normalization changes the branch-normal map and introduces exceptional boundary meeting the strict conductor. The ramification-only wedge formula and $BC=0$ used in (15) are then unavailable. No sign for those additional terms is asserted here.

## Further geometric refinement

The [full nef-big extension](nef-big-conductor-normality.md) computes all remaining degenerate-cusp corrections. For the full boundary $\Gamma$ over the conductor, including its exceptional chains, the identity is $\Gamma^2=4e+r/2+6\ell+N_1\ge4e$. It proves normal Du Val sections for the high-Chern minimum selector at arbitrary Picard rank and descends normality to the singular ambient ample model. Thus singular-ambient conductor points and null conductor components no longer form a surviving branch in that selector setting.
