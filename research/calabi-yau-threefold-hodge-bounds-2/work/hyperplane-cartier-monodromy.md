# Hyperplane monodromy and the Cartier Picard subspace

Date: 2026-10-28. Status: new deductions with proofs, continuing the active batch after `610b294`; pending separate mathematical review. The fixed-part theorem and local calculation identify an obstruction to obtaining the Cartier Picard rank from hyperplane monodromy. They do not give an absolute rank or Hodge bound.

## Setup and result

Let

$$
f:X\longrightarrow Y,\qquad H=f^*A,
\tag{1}
$$

be the projective small crepant contraction supplied by [the small ample-model theorem](nef-model-hodge-transfer.md). Thus $X$ is a smooth strict projective Calabi–Yau threefold, $Y$ has isolated terminal Gorenstein singularities, and $A$ is ample Cartier. Choose $m>0$ such that $mA$ is very ample. Let $U\subset|mA|$ parametrize smooth sections avoiding $\operatorname{Sing}Y$, and identify each such section with its inverse image $S_u\subset X$.

Write $C_1,\ldots,C_N$ for all irreducible components of the exceptional fibres. All cohomology and Néron–Severi spaces in the following statement have rational coefficients.

**Fixed-part theorem.** For every $u\in U$,

$$
\boxed{
H^2(S_u)^{\pi_1(U,u)}
=i_u^*H^2(X)
\simeq H^2(X),
}
\tag{2}
$$

and this fixed Hodge structure has type $(1,1)$ and dimension $\rho(X)$. Under this identification the Cartier subspace is

$$
\boxed{
f^*\operatorname{NS}(Y)_{\mathbf Q}
=\ker\!\left[
\operatorname{NS}(X)_{\mathbf Q}\longrightarrow\mathbf Q^N,
\quad D\longmapsto(D\cdot C_j)_j
\right].
}
\tag{3}
$$

Every local monodromy operator acts as the identity on the whole space in (2), including classes outside (3). Thus intersecting local monodromy kernels cannot isolate the Cartier subspace inside the fixed part. At an ordinary double point, the local monodromy around a general hyperplane containing that point is even the identity on all of $H^2(S_u)$.

The assumptions $c_2(X)H/H^3\to0$ and section atomicity are not needed for (2)–(3). Their presence in the minimum-selector problem does not alter this fixed-part calculation.

## The full incidence family

Put $V_m=H^0(X,mH)=H^0(Y,mA)$ and $B=\mathbf P(V_m)$, with points representing nonzero sections up to scale. The evaluation map is surjective, so its kernel $\mathcal E_m$ is a vector bundle:

$$
0\longrightarrow\mathcal E_m
\longrightarrow V_m\otimes\mathcal O_X
\longrightarrow\mathcal O_X(mH)
\longrightarrow0.
\tag{4}
$$

The full incidence variety

$$
\mathscr S=\{(x,[s])\in X\times B:s(x)=0\}
\tag{5}
$$

is a projective bundle over $X$, with fibres the projective spaces of sections vanishing at the chosen point. In particular, $\mathscr S$ is smooth and projective. If $\pi:\mathscr S\to B$ is the second projection, then $\pi^{-1}(U)\to U$ is smooth and projective.

Let $\xi$ be the pullback of the hyperplane class from $B$. The projective-bundle formula gives

$$
H^2(\mathscr S)=p_X^*H^2(X)\oplus\mathbf Q\xi.
\tag{6}
$$

The class $\xi$ restricts to zero on each fibre of $\pi$. The global invariant-cycle theorem applied to this smooth projective compactification therefore gives

$$
H^2(S_u)^{\pi_1(U,u)}
=\operatorname{im}\bigl[H^2(\mathscr S)\to H^2(S_u)\bigr]
=i_u^*H^2(X).
\tag{7}
$$

The input is [Deligne, *Théorie de Hodge II*, Theorem 4.1.1(ii) and Corollary 4.1.2](https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf#page=37). It is applied to the actual full hyperplane family, without a replacement cover or a smoothing of $Y$.

## Injectivity and the Cartier condition

Because $f$ is small, the identification

$$
Rf_*\mathbf Q_X[3]=IC_Y
\tag{8}
$$

identifies $H^*(X)$ with $IH^*(Y)$ and is compatible with the action of $H^*(Y)$. Intersection-cohomology hard Lefschetz for $A$ consequently makes

$$
H\smile-:H^2(X)\longrightarrow H^4(X)
\tag{9}
$$

an isomorphism. These are the same small-map and Hodge inputs used in [nef-model-hodge-transfer.md](nef-model-hodge-transfer.md#the-high-volume-consequence); their Hodge compatibility is supplied by [de Cataldo–Migliorini, *Hodge-theoretic aspects of the Decomposition Theorem*, §1.1 and Theorem 2.8.1](https://arxiv.org/pdf/0710.2708).

If $i_u^*\alpha=0$, then, for every $\beta\in H^2(X)$,

$$
0=\int_{S_u}i_u^*\alpha\,i_u^*\beta
=m\int_XH\alpha\beta.
\tag{10}
$$

Poincaré duality and (9) imply $\alpha=0$. This proves the injectivity in (2). Strictness of the Calabi–Yau hypothesis gives $H^{2,0}(X)=0$; the Lefschetz $(1,1)$ theorem identifies $H^2(X,\mathbf Q)$ with $\operatorname{NS}(X)_{\mathbf Q}$.

A line bundle pulled back from $Y$ has degree zero on every $C_j$. Conversely, an integral line bundle on $X$ having degree zero on every contracted curve is numerically flat relative to $f$. The rank-one descent theorem used in [the small-model construction](nef-model-hodge-transfer.md#descent-and-the-section-restriction) then descends it to a line bundle on $Y$. Its primary source is [Greb–Kebekus–Peternell–Taji, Theorem 1.2](https://www.cambridge.org/core/journals/compositio-mathematica/article/nonabelian-hodge-theory-for-klt-spaces-and-descent-theorems-for-vector-bundles/0689BF6E56A1FC97A0113D4BC321EACB). Clearing denominators proves (3).

If $k$ is the rank of the span of the $[C_j]$ in $H_2(X,\mathbf Q)$, then

$$
\rho(Y)=\rho(X)-k.
\tag{11}
$$

This is a dimension identity, not a bound for either side. The fixed representation in (2) supplies no distinguished kernel of codimension $k$: all its vectors have the same trivial monodromy. The geometric evaluations in (3) remain additional data.

The entire fixed subsystem $H^2(X)\otimes\mathbf Q_U$ remains constant after any connected dominant base change to $U$, including a finite cover. Such a base change can add invariants; it cannot remove these source classes. A calculation on a later cover must therefore retain this original fixed part.

## Local monodromy at a node

Let $p\in Y$ be an ordinary double point. In analytic coordinates write its germ as

$$
xy-zw=0.
\tag{12}
$$

One small resolution has local description

$$
x=sa,\quad z=sb,\quad w=ta,\quad y=tb,
\qquad [s:t]\in\mathbf P^1,
\tag{13}
$$

where $(a,b)$ are fibre coordinates of $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$. The exceptional curve is $C=(a=b=0)$.

A general linear form at $p$ pulls back, to first order along $C$, to

$$
\ell=(\alpha s+\gamma t)a+(\beta s+\delta t)b.
\tag{14}
$$

For $\alpha\delta-\beta\gamma\ne0$, the two coefficients have no common zero on $\mathbf P^1$. Hence $d\ell$ is nonzero everywhere on $C$. Higher-order terms of a local equation do not affect this derivative along $C$.

Choose a general section through $p$ and a transverse one-parameter family moving it off $p$. Very ampleness provides the general first jet in (14), and Bertini makes the pullback central surface smooth away from $C$ while avoiding the other singular points of $Y$. Near $C$, (14) makes the family a submersion. After shrinking its disk base, it is therefore a smooth proper family of surfaces, including the central member. Its monodromy around the puncture is the identity:

$$
\boxed{T_p=\operatorname{id}\quad\text{on }H^2(S_u).}
\tag{15}
$$

The central surface $S_0$ contains $C$ with self-intersection $-2$. Indeed the normal sequence is

$$
0\longrightarrow N_{C/S_0}
\longrightarrow\mathcal O_C(-1)^{\oplus2}
\longrightarrow\mathcal O_C
\longrightarrow0,
\tag{16}
$$

so $N_{C/S_0}\simeq\mathcal O_C(-2)$. The marked curve still defines the functional

$$
\int_{S_0}i_0^*D\,[C]=D\cdot C.
\tag{17}
$$

Thus the local curve can test the Cartier condition, although its monodromy operator cannot. The needed information is the marked exceptional class and its pairing with source classes. Equation (15) is asserted for ordinary double points; no corresponding triviality on the entire surface cohomology is asserted for arbitrary cDV points.

## Why an exceptional surface cycle does not trigger atomicity

Suppose $S_0\in|mH|$ is smooth and contains a nonzero effective cycle $Z$ supported on curves contracted by $f$. Assume its cohomology class is nonzero; this holds for the node curve just constructed. If a source line bundle $D$ satisfies

$$
\mathcal O_X(D)|_{S_0}\simeq\mathcal O_{S_0}(Z),
\tag{18}
$$

then

$$
mH^2D=(H|_{S_0})\cdot Z=0.
\tag{19}
$$

For every nonzero effective divisor $E$ on $X$, smallness of $f$ gives a nonzero effective divisor $f_*E$ on $Y$, and ampleness gives

$$
H^2E=A^2f_*E>0.
\tag{20}
$$

Consequently $D$ has no nonzero global section. A nowhere-vanishing section is also impossible, since (18) has a nonzero first Chern class. The restriction sequence therefore injects its nonzero surface sections into a genuine obstruction group:

$$
\boxed{
H^0(S_0,\mathcal O_{S_0}(Z))
\lhook\joinrel\longrightarrow H^1(X,\mathcal O_X(D-mH)).
}
\tag{21}
$$

An exceptional surface cycle therefore either fails to extend as a source line bundle or, if it extends, its effective section fails to extend. The minimum-selector condition

$$
h^0(X,H-E)\le1\qquad(0\ne E\ge0)
\tag{22}
$$

cannot be applied to this cycle as an effective source divisor. Adding a positive twist may produce source sections, but the argument gives no bound on that twist or the resulting volume.

More generally, extending a line bundle from a Noether–Lefschetz surface does not by itself extend its sections. The relevant connecting map always lands in $H^1(X,D-mH)$. For a fixed $D$, sufficient positivity eventually kills this group: by Serre duality it is dual to $H^2(X,mH-D)$, and Leray, the fibre-dimension bound $R^2f_*=0$, the finite support of $R^1f_*\mathcal O_X(-D)$, and Serre vanishing on $Y$ make the latter zero for $m\gg0$. This threshold depends on $D$; it is not a uniform degree or selector estimate for classes produced as $m$ varies.

## What dense Noether–Lefschetz points supply

[Mason, *Density of Noether–Lefschetz loci for surfaces in Fano and Calabi–Yau threefolds*, Theorem 1.1 and its proof in §3](https://link.springer.com/article/10.1007/s10231-025-01621-9) concerns sufficiently high powers of an ample line bundle on a smooth threefold. In the strict Calabi–Yau case,

$$
\dim|L^d|=h^{2,0}(S).
\tag{23}
$$

Its analytically dense general Noether–Lefschetz components have this codimension, hence are zero-dimensional. The theorem gives no uniform sufficient power or curve degree. It does not directly apply to the nef pullback $H$ or to singular $Y$.

Even in its stated smooth ample setting, the dense general components alone do not produce covering curves through a very general source point. They give countably many special surfaces. Their union is a countable union of proper closed subsets of the fixed threefold, and every curve selected inside them stays in that union. A very general source point avoids it. This does not exclude a separate construction using positive-dimensional exceptional Noether–Lefschetz components; the density assertion for general components does not provide that construction.

## Remaining production problem

The hyperplane family identifies the entire source Picard space as its fixed algebraic part. Cartier descent additionally requires the exceptional intersection map (3). At a node, even the corresponding local monodromy on the full surface cohomology is trivial. The available dense isolated Noether–Lefschetz surfaces supply neither a covering family through a very general point nor a controlled effective source divisor. Exceptional surface roots have the explicit section-lifting obstruction (21).

An absolute rank argument through this route still needs geometry that bounds the dimension of the Cartier kernel or produces an actual effective or movable source divisor with controlled volume. No such bound or production is established here, and the unrestricted Hodge-bound proposition remains unresolved.
