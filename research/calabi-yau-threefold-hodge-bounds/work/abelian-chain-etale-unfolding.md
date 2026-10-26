# Étale unfolding of an abelian chain

Date: 2026-10-27. Status: new construction-class Hodge bound and reduction, pending separate mathematical review. The component covers are glued to an actual finite étale cover of the central fiber and extended over the proper family. The extension step is not inferred from normal-bundle matching.

## Result

Let $\pi:\mathcal X\to T$ be a projective semistable degeneration over a smooth pointed complex algebraic curve $(T,0)$, with smooth total space. Assume that the smooth fibers $X_t$ are strict projective Calabi–Yau threefolds and that the connected reduced SNC central fiber $X_0$ satisfies

$$
\omega_{X_0}\simeq\mathcal O_{X_0}.
\tag{1}
$$

Suppose one double surface is abelian. By [the interface theorem](abelian-interface-albanese-constraint.md#result), $X_0$ is a path of smooth projective components with mutually isomorphic abelian double surfaces and no triple intersection. Each endpoint $V_\pm$ has $q(V_\pm)=1$ and $h^2(V_\pm,\mathcal O_{V_\pm})=0$. Write

$$
f_\pm:V_\pm\longrightarrow E_\pm=\operatorname{Alb}(V_\pm),
\qquad
\alpha_\pm=f_\pm|_{A_\pm}.
\tag{2}
$$

Let $k_\pm$ be the number of connected components of a fiber of the homomorphism $\alpha_\pm$ between abelian varieties. The [endpoint dichotomy](abelian-endpoint-fibre-dichotomy.md#result) gives $k_\pm\in\{1,2\}$. When $k_\pm=2$, the degree-two étale Stein cover of $E_\pm$ pulls the endpoint back to a connected smooth threefold with two disjoint abelian boundary components, each mapping isomorphically onto $A_\pm$.

If both endpoints have $k_-=k_+=2$, then

$$
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)\le42.}
\tag{3}
$$

More precisely, after an étale change of the base curve near $0$, the actual family has a connected finite étale double cover $\mathcal Y\to\mathcal X$ whose central incidence graph is a cycle. Its smooth fibers satisfy $q(Y_t)\ge1$.

If exactly one endpoint has $k=2$, the same construction gives a connected finite étale double cover with a path as central graph and two copies of the other endpoint as its endpoints. Therefore either (3) already holds, or $Y_t$ is itself a strict projective Calabi–Yau threefold admitting such an abelian degeneration with $k=1$ at both endpoints. Thus, up to a double cover and the bound (3), the remaining abelian-interface branch has rational general Albanese fibers at both endpoints.

## Endpoint cover input

For clarity, the cover used below is the actual Stein cover, not a cover chosen only on the boundary. If $\alpha:A\to E$ has two connected components in its kernel, its Stein factorization is

$$
A\longrightarrow E'\xrightarrow{\tau}E,
\qquad \deg\tau=2,
\tag{4}
$$

where $E'$ is an elliptic curve and $\tau$ is an étale isogeny. Form

$$
V'=V\times_EE'\longrightarrow V.
\tag{5}
$$

This map is finite étale of degree two, so $V'$ is smooth and projective. The Albanese map $V\to E$ has connected fibers, and flat base change for its structure sheaf shows that $V'\to E'$ has connected fibers. Thus $V'$ is connected.

Because $\alpha$ already lifts to $E'$, one has

$$
A\times_EE'\simeq A\sqcup A.
\tag{6}
$$

Both copies map isomorphically to the original boundary. They are disjoint smooth divisors and satisfy $K_{V'}+A_0+A_\infty\sim0$. The nontrivial deck involution exchanges them.

The connectedness and flatness input for the endpoint Albanese map is [Bernasconi–Filipazzi–Patakfalvi–Tsakanikas, Theorem 1.5](https://arxiv.org/html/2407.17260v4#S1.Thmtheorem1.5), applied to the smooth log Calabi–Yau pair $(V,A)$. No isotriviality assertion for the endpoint is used.

## Constructing the central cover

First assume both endpoints have $k=2$. Over each endpoint use its connected cover (5). Over every internal component use the trivial cover consisting of two disjoint copies. Every inverse image of a double surface is therefore a disjoint union of two copies of that same surface, each mapping isomorphically to it.

Label the sheets along the original path. At each double surface glue the identically labeled boundary copies. The two copies of the internal path are joined at each end by the connected endpoint cover. The resulting incidence graph is a cycle. When the original path has no internal component, the two covered endpoints are joined by two distinct edges; this is also a cycle.

This construction produces an algebraic finite étale cover of $X_0$. Here is an explicit algebra description. Let $\nu:\coprod_vV_v\to X_0$ be the normalization. On each $V_v$ let $\mathcal B_v$ be the rank-two finite étale algebra of its selected cover. Choose the specified identifications

$$
\mathcal B_v|_{A_e}\simeq
\mathcal O_{A_e}\oplus\mathcal O_{A_e}
\tag{7}
$$

and define $\mathcal B$ to be the kernel of the restriction-difference map

$$
\bigoplus_v\nu_{v*}\mathcal B_v
\longrightarrow
\bigoplus_e\bigl(\mathcal O_{A_e}\oplus\mathcal O_{A_e}\bigr).
\tag{8}
$$

It is an $\mathcal O_{X_0}$-algebra. Away from the double locus it is the given finite étale algebra. At a point of a double surface, pass to a strict henselian local ring of $X_0$. The component algebras split there into their two sheets, and (8) is the direct sum of two copies of the usual normalization equalizer for the node. Hence $\mathcal B$ is locally free of rank two and étale at that point as well. There is no higher compatibility condition because there are no triple intersections.

Thus

$$
Y_0=\operatorname{Spec}_{X_0}\mathcal B
\longrightarrow X_0
\tag{9}
$$

is finite étale of degree two. It is projective, since it is finite over a projective scheme. It is connected because its components are connected and its cycle graph is connected. Its components are smooth, its singularities are SNC, and $\omega_{Y_0}\simeq\mathcal O_{Y_0}$ by étale pullback.

If exactly one endpoint has $k=2$, use (5) at that endpoint and trivial double covers everywhere else, including the other endpoint. The same algebra construction remains finite étale and connected. This time the graph is a path: the covered endpoint joins the two copies of the original path, and the two copies of the uncovered endpoint remain at the ends.

## Extension over the given smoothing

The cover (9) extends over the actual family. Let $R=\mathcal O_{T,0}^h$ be the henselization of the local ring of the base curve. The base change $\mathcal X_R$ is proper over $R$. [Stacks Project, Lemma 58.9.1](https://stacks.math.columbia.edu/tag/0BQC), states that restriction is an equivalence

$$
\operatorname{F\acute Et}(\mathcal X_R)
\xrightarrow{\ \sim\ }
\operatorname{F\acute Et}(X_0).
\tag{10}
$$

Consequently (9) lifts to a finite étale double cover of $\mathcal X_R$. The proof of that lemma includes the required algebraization: finite étale covers lift uniquely through the nilpotent thickenings, and proper formal existence algebraizes the resulting finite algebra.

A finite étale algebra is finitely presented. Since the henselization is the filtered limit of pointed étale neighborhoods of $(T,0)$, the cover descends to one such neighborhood after increasing it if necessary. Shrink that neighborhood so that the descended morphism remains finite étale of degree two. This gives

$$
\mathcal Y\longrightarrow\mathcal X
\quad\text{finite étale of degree two}
\tag{11}
$$

over the changed base. Its total space is smooth, and its central fiber is exactly $Y_0$; its nearby smooth fibers cover the original smooth fibers étale.

The resulting family is projective and semistable. All its fibers near $0$ are smooth or SNC and hence Du Bois. [Du Bois, Theorem 4.6 and Example 4.7, printed p. 69](https://www.numdam.org/article/BSMF_1981__109__41_0.pdf#page=30), therefore give

$$
h^i(Y_t,\mathcal O_{Y_t})=h^i(Y_0,\mathcal O_{Y_0})
\quad\text{for every }i.
\tag{12}
$$

In degree zero this proves connectedness of the nearby smooth covers. Since $Y_t\to X_t$ is étale and $K_{X_t}\simeq\mathcal O_{X_t}$, one also has $K_{Y_t}\simeq\mathcal O_{Y_t}$.

Thus the finite cover is extended and algebraized over the prescribed smoothing. Neither a conjectural smoothing of the new central fiber nor a deformation of boundary isogenies is substituted for this step.

## The cycle gives positive irregularity

In the two-covered-endpoint case, the normalization sequence for $Y_0$ begins with the graph incidence map on constants. It injects

$$
H^1(\Gamma_{Y_0},\mathbf C)
\hookrightarrow H^1(Y_0,\mathcal O_{Y_0}).
\tag{13}
$$

The graph is a cycle, so the left side has dimension one. Equations (12)–(13) prove

$$
q(Y_t)\ge1.
\tag{14}
$$

This argument does not require the boundary isomorphisms around the cycle to induce the identity on $H^1(A,\mathcal O_A)$. Any additional invariant one-forms only increase the irregularity. It also does not require a common transported polarization on all abstract copies of $A$.

For a smooth connected projective threefold with trivial canonical bundle and positive irregularity, Beauville–Bogomolov decomposition supplies a further finite étale cover by either an abelian threefold or $S\times E$, with $S$ a K3 surface and $E$ an elliptic curve. The smooth projective decomposition theorem is stated, for example, in [Campana, Theorem 2.1](https://smf.emath.fr/download/pdf/1641500#page=4). The positive irregularity forces a positive-dimensional abelian factor, leaving precisely those two possibilities in dimension three.

Their relevant Hodge numbers are

$$
\begin{array}{c|cc}
Z & h^{1,1}(Z)&h^{2,1}(Z)\\ \hline
\text{abelian threefold}&9&9\\
S\times E&21&21.
\end{array}
\tag{15}
$$

These are the general exterior-algebra and Künneth formulas, not a computation of an isolated Calabi–Yau example. Pullback along a finite étale morphism is injective on every Hodge group: the trace composed with pullback is multiplication by its degree. Applying this to the composite cover $Z\to Y_t\to X_t$ proves (3).

## One covered endpoint

Suppose exactly one of $k_-,k_+$ is two. The unfolded central fiber has a path as graph, with both endpoints isomorphic to the original $k=1$ endpoint. In particular both satisfy $h^2(\mathcal O)=0$, and both have connected kernels for their boundary Albanese maps. They are the rational-fiber type of the endpoint dichotomy.

Let $\ell_1,\ell_2$ be their transported restriction lines in the first structure-sheaf cohomology of a common abelian interface. The exact path formula in [the interface theorem](abelian-interface-albanese-constraint.md#exact-condition-along-a-path) gives

$$
h^1(Y_0,\mathcal O_{Y_0})
=h^2(Y_0,\mathcal O_{Y_0})
=\dim(\ell_1\cap\ell_2)\in\{0,1\}.
\tag{16}
$$

If this dimension is one, (12) makes the smooth double cover irregular, and the same decomposition argument proves (3). If it is zero, (12), connectedness, and triviality of the canonical bundle show that $Y_t$ is itself a strict projective Calabi–Yau threefold. Its central path has $k=1$ at both endpoints, giving the asserted reduction.

The two lines need not coincide: the covered endpoint can induce a nontrivial involution in the identification of its two abelian boundaries. No claim that the one-covered-endpoint case is always irregular is made.

## Scope

This argument settles the Hodge boundedness of the abelian-chain branch with two disconnected-kernel endpoints and reduces the mixed branch to the two-connected-kernel case up to a double cover. It requires a given projective algebraic semistable family with smooth total space and the precise smooth SNC log Calabi–Yau central fiber of (1).

It does not construct such a family from formal gluing data, bound the rational Albanese endpoint branch, or show that every strict projective Calabi–Yau threefold has an abelian-interface degeneration. Singular dlt components and semistable models with nontrivial central dualizing sheaf remain outside the statement. The unrestricted universal Hodge-sum proposition is therefore still unresolved.
