# Abelian endpoint fibre dichotomy

Date: 2026-10-27. Status: new general endpoint reduction and polarization obstruction, pending separate mathematical review. The Albanese fibre is rational with one elliptic boundary, or elliptic ruled with two. The second case has an actual étale double cover by an abelian link and a bielliptic quotient of that link's Albanese surface. Hodge index gives a normal-degree inequality for every actual ample polarization. If both ends of a projective semistable abelian chain are of the ruled type, all internal normal defects vanish. No uniform conclusion for the rational endpoint case is proved.

## Result

Let $V$ be a smooth connected projective complex threefold with a smooth anticanonical abelian divisor $A$ and

$$
q(V)=1,\qquad H^2(V,\mathcal O_V)=0.
\tag{1}
$$

These are the endpoint conditions in [the abelian-interface theorem](abelian-interface-albanese-constraint.md). Write

$$
f:V\longrightarrow E=\operatorname{Alb}(V),\qquad
\alpha=f|_A:A\longrightarrow E,
\qquad N=\mathcal O_A(A).
\tag{2}
$$

After translations, $\alpha$ is a surjective homomorphism. Let $C$ be the identity component of its kernel and $k$ the number of connected components of its kernel. Thus $C$ is an elliptic curve. For a general smooth fibre $F$ of $f$, exactly one of the following holds.

* $k=1$, the surface $F$ is rational, and its anticanonical divisor $A\cap F$ is one smooth elliptic curve. One has

    $$
    N\cdot C=K_F^2\le9.
    \tag{3}
    $$

* $k=2$, the surface $F$ is elliptic ruled, and its anticanonical divisor is the disjoint union of two smooth elliptic curves. One has

    $$
    N\cdot C=\frac{K_F^2}{2}\le0.
    \tag{4}
    $$

In the second case, the degree-two isogeny in the Stein factorization of $\alpha$ produces a connected finite étale cover

$$
\pi:V'\longrightarrow V,
\qquad
\pi^*A=A_0+A_\infty,
\tag{5}
$$

where the two boundary divisors are disjoint actual copies of $A$ and are exchanged by the deck involution. The pair $(V',A_0+A_\infty)$ is an abelian link. Its Albanese surface $B$ is isomorphic to $A$, but the two boundary identifications need not agree with their original identifications through $\pi$. The induced involution $j$ on $B$ is free, and $B/\langle j\rangle$ is a bielliptic surface with canonical bundle of order two.

For every ample divisor $P$ on a ruled-type endpoint,

$$
\boxed{A^2P=N\cdot(P|_A)\le0,}
\qquad
\boxed{A^2P=0\ \Longleftrightarrow\ N\equiv0.}
\tag{6}
$$

Consequently, in a projective semistable abelian chain satisfying the hypotheses of the interface theorem, if both endpoint Albanese fibres are elliptic ruled, every endpoint and internal boundary normal bundle is numerically trivial and every effective internal normal defect is zero. This uses the actual restrictions of one global ample polarization. It does not assume that those restrictions become a single class after all interfaces are identified by the birational rulings.

## General fibre and boundary component

[Bernasconi–Filipazzi–Patakfalvi–Tsakanikas, Theorem 1.5](https://arxiv.org/html/2407.17260v4#S1.Thmtheorem1.5), applies to the log Calabi–Yau pair $(V,A)$. Thus $f$ is a flat contraction with reduced fibres and semi-log canonical fibre pairs. In particular its general fibre $F$ is smooth and connected. The restriction $\alpha$ is a surjective homomorphism after choices of origins, so it is smooth and each of its fibres consists of $k$ disjoint translates of $C$.

The normal bundle of $F$ in $V$ is trivial. Adjunction therefore gives

$$
D:=A|_F=C_1+\cdots+C_k\sim-K_F,
\qquad C_i\simeq C,
\qquad C_i\cap C_j=\varnothing\quad(i\ne j).
\tag{7}
$$

The canonical class $K_F$ has negative intersection with an ample class, so $F$ is rational or birationally ruled. Some component of $D$ dominates the ruling base, since $D$ has intersection two with a general rational ruling fibre. A nonconstant map from that elliptic component to the base forces the base genus to be at most one. The elementary anticanonical surface classification also gives $k\le2$; see [Chiarellotto–Lazda, Lemma 4.1 and its proof, pp. 8–9](https://www.math.unipd.it/~lazda/resources/Papers/GRS.pdf#page=8). Only this rational-or-elliptic-ruled classification and the boundary count are used from that lemma.

There is a sharper conclusion in the present complex, linearly trivial log-canonical setting. A connected smooth elliptic anticanonical divisor cannot occur on an elliptic ruled surface. Indeed, if $D=C_1$ were connected, then

$$
0\longrightarrow\omega_F\longrightarrow\mathcal O_F
\longrightarrow\mathcal O_D\longrightarrow0
\tag{8}
$$

has an isomorphism on global constants. Since an elliptic ruled surface has $h^1(\mathcal O_F)=h^1(\omega_F)=1$, the resulting injection $H^1(\omega_F)\to H^1(\mathcal O_F)$ is an isomorphism. It follows that

$$
H^1(F,\mathcal O_F)\longrightarrow H^1(D,\mathcal O_D)
\quad\text{is zero}.
\tag{9}
$$

On the other hand, $D$ dominates the elliptic ruling base. The ruling identifies $H^1(\mathcal O_F)$ with the one-dimensional cohomology of that base, and pullback along the finite nonconstant map from $D$ is nonzero in characteristic zero, for example by the trace map. This contradicts (9). Thus $k=1$ forces $F$ to be rational.

Conversely, a rational surface has $H^1(F,\omega_F)=0$. Applying (8) to the disconnected divisor in (7), the injection

$$
H^0(D,\mathcal O_D)/\mathbf C
\hookrightarrow H^1(F,\omega_F)
\tag{10}
$$

forces $k=1$. Hence $k=2$ forces the elliptic ruled case.

All $C_i$ are translates on the abelian surface $A$, and hence have the same intersection with $N$. They are disjoint on $F$, so

$$
k(N\cdot C)=\sum_iD\cdot C_i=D^2=K_F^2.
\tag{11}
$$

A rational surface has $K_F^2\le9$. An elliptic ruled surface has $K_F^2\le0$, because a minimal ruled surface over an elliptic curve has canonical square zero and every point blowup lowers it by one. Equations (3)–(4) follow. There is no lower bound in either statement. In the $k=2$ case, (11) also shows that $K_F^2$ is even.

## Actual étale double cover

Suppose $k=2$. The Stein factorization of the homomorphism $\alpha$ is

$$
A\xrightarrow{\alpha'}E'=A/C
\xrightarrow{g}E,
\qquad \deg g=2.
\tag{12}
$$

The map $g$ is an étale isogeny of elliptic curves. Let $t$ be its nonzero kernel point, and form $V'=V\times_EE'$. The projection $\pi:V'\to V$ is finite étale of degree two, so $V'$ is smooth and projective. Flat base change gives

$$
f'_*\mathcal O_{V'}=\mathcal O_{E'},
\tag{13}
$$

because $f_*\mathcal O_V=\mathcal O_E$. Thus $V'$ is connected, rather than two disjoint copies of $V$.

There is an explicit decomposition

$$
A\times_EE'
=\{(a,\alpha'(a)):a\in A\}
\ \sqcup\
\{(a,\alpha'(a)+t):a\in A\}.
\tag{14}
$$

These are the actual smooth boundary divisors $A_0,A_\infty$, each mapped isomorphically onto the original $A$ by $\pi$. The deck involution

$$
\tau(v,e')=(v,e'+t)
\tag{15}
$$

interchanges them. Since the cover is étale,

$$
K_{V'}+A_0+A_\infty\sim0.
\tag{16}
$$

The disconnected-boundary theorem applied over the complex point now makes $V'$ birational to a standard $\mathbf P^1$-link, and hence to $A\times\mathbf P^1$. This is an actual cover of the original endpoint, not a cover of a hypothetical relatively minimal model.

## Deck action and bielliptic quotient

Let $B=\operatorname{Alb}(V')$. Birational linking identifies $B$ with an abelian surface and identifies both boundary restrictions of the Albanese morphism

$$
a:V'\longrightarrow B
\tag{17}
$$

as isomorphisms. One can justify the morphism directly from the birational ruling: resolve its rational map to the abelian base by smooth blowups; each exceptional fibre is rationally chain connected and therefore maps constantly to the abelian base. The map descends to $V'$. A boundary supplies a section, and the induced map from $\operatorname{Alb}(V')$, of the same dimension, is then an isomorphism.

The deck involution induces an affine involution $j:B\to B$ satisfying $a\tau=ja$. Write $\iota_0,\iota_\infty:A\to V'$ for the two embeddings in (14), and put $b_i=a\iota_i$. Then

$$
b_\infty=j\,b_0.
\tag{18}
$$

This equation records the distinction between the original identifications through $\pi$ and the identification through the common Albanese surface. In particular $j$ must not be replaced by the identity merely because $\pi|_{A_i}$ identifies both boundaries with $A$.

The morphism $f':V'\to E'$ factors through $a$, say $f'=\beta a$ after translation. Equations (15) and (17) give

$$
\beta(jb)=\beta(b)+t.
\tag{19}
$$

Since $t\ne0$, the involution $j$ has no fixed point on $B$. Its quotient $T=B/\langle j\rangle$ is therefore smooth and projective, and $B\to T$ is étale of degree two.

Pullback by $a$ identifies $H^i(B,\mathcal O_B)$ with $H^i(V',\mathcal O_{V'})$ for $i=1,2$, compatibly with $j$ and $\tau$. Taking invariants for the étale cover $V'\to V$ and using (1) yields

$$
h^1(T,\mathcal O_T)=1,\qquad h^2(T,\mathcal O_T)=0.
\tag{20}
$$

The canonical bundle of $T$ pulls back to the trivial canonical bundle of $B$, so it is torsion of order dividing two. It is not trivial because $h^2(\mathcal O_T)=0$. Thus $T$ is a bielliptic surface with canonical bundle of order exactly two. Equivalently, the invariant and anti-invariant spaces in $H^0(B,\Omega_B^1)$ are both one-dimensional, and $j$ acts by $-1$ on $H^0(B,\Omega_B^2)$.

The invariant morphism $V'\to B\to T$ descends to $V\to T$, whose generic geometric fibre is a rational curve. This identifies a global conic-type ruling of the endpoint. It does not assert that the original threefold is a projective bundle or that all its fibres are smooth.

## Polarized normal inequality

Let $P$ be any ample divisor on the ruled-type endpoint and put $P'=\pi^*P$. The Hodge index form on $N^1(V')_{\mathbf R}$ is

$$
q_{P'}(L_1,L_2)=L_1L_2P',
\tag{21}
$$

with signature $(1,\rho(V')-1)$. The effective nonzero classes $A_0,A_\infty$ have positive pairing with $P'^2$. They are disjoint, and deck symmetry gives

$$
q_{P'}(A_0,A_\infty)=0,
\qquad
q_{P'}(A_0,A_0)=q_{P'}(A_\infty,A_\infty)=A^2P.
\tag{22}
$$

If this common value were positive, the orthogonal complement of $A_0$ would be negative definite and could not contain the positive-square class $A_\infty$. Thus $A^2P\le0$.

If the common value is zero, the two orthogonal isotropic classes are proportional. Deck symmetry also gives $A_0P'^2=A_\infty P'^2$, so the proportionality factor is one. Therefore $A_0\equiv A_\infty$. Restricting to $A_0$ and using disjointness gives $\mathcal O_{A_0}(A_0)\equiv0$. Under the isomorphism $\pi|_{A_0}:A_0\to A$, this is precisely $N\equiv0$. The converse is immediate, proving (6).

## Two ruled endpoints and sign propagation

Consider a projective semistable abelian chain

$$
V_0\cup_{A_1}V_1\cup_{A_2}\cdots\cup_{A_m}V_m,
\tag{23}
$$

with both endpoints of the ruled type. Choose a single ample line bundle on the whole central fiber and let $P_i$ be its restriction to $V_i$ and $H_j$ its restriction to $A_j$. The restrictions to a given double surface agree from its two sides. No assertion is made that $H_j$ agrees with $H_{j+1}$ under the birational identification through $V_j$.

For an internal component $V_j$, put

$$
a_j=N_{A_j/V_j}\cdot H_j,
\qquad
b_j=N_{A_{j+1}/V_j}\cdot H_{j+1}.
\tag{24}
$$

Its two disjoint effective boundary classes are orthogonal for the Lorentz form $q_{P_j}$. Thus

$$
a_j\ge0\ \Longrightarrow\ b_j\le0,
\qquad
a_j>0\ \Longrightarrow\ b_j<0.
\tag{25}
$$

The first implication follows because the orthogonal complement of an isotropic vector is negative semidefinite modulo its radical; the second follows from negative definiteness for a positive-square vector. If $a_j=b_j=0$, the two boundary classes are proportional, so both normal bundles are numerically trivial by restriction to either boundary.

The left endpoint degree is nonpositive by (6). Normal matching across $A_1$ therefore gives $a_1\ge0$. Across every subsequent edge the actual polarizations agree and the normal bundles are inverse, so

$$
a_{j+1}=-b_j.
\tag{26}
$$

Equations (25)–(26) propagate nonnegativity to the degree at the right endpoint. That endpoint degree is also nonpositive by (6), so it is zero. Any strict positivity at an earlier step would propagate strict positivity to the right endpoint, a contradiction. Hence every incoming and outgoing degree, and both endpoint degrees, are zero. The same argument when $m=1$ is simply normal matching between the two endpoint inequalities.

The equality clause of (6) makes both endpoint normals numerically trivial. The equality clause after (25) does the same for every internal normal. Each internal effective defect $F_j$ satisfies

$$
\mathcal O_A(F_j)\simeq N_{0,j}^{-1}\otimes N_{\infty,j}^{-1},
\tag{27}
$$

after the corresponding boundary identification, so $F_j$ is numerically trivial. An effective numerically trivial divisor on a projective surface is zero. Thus all $F_j$ vanish.

This argument uses only the actual global polarization and Hodge index. Pairing the total normal-defect identity with a single class transported across all links would not be justified without further compatibility, and is unnecessary here.

## Scope

The two-ruled-endpoint conclusion eliminates all effective internal defect in that branch. The degree-two cover of each endpoint then has numerically trivial boundary normals and zero link defect as well. Its abelian-link description therefore has no interior fixed locus and is a split $\mathbf P^1$-bundle over an abelian surface. In particular its Betti numbers are those of $A\times\mathbf P^1$, so the endpoint itself satisfies $b_2(V)\le7$ and $b_3(V)\le8$ by étale pullback.

The argument has not extended these covers over the entire degeneration or its smooth fibers. It also leaves the mixed and two-rational-endpoint branches open. In the rational case (3) bounds the normal degree only from above; arbitrarily negative values and the corresponding fibre blowup complexity are not excluded. Local stability of the Albanese family is not isotriviality, and no such strengthening is assumed.

The precise remaining geometric branch is therefore an abelian chain with at least one rational Albanese-fibre endpoint. A uniform mechanism must control that endpoint's normal class and its compatibility with the global ample polarization, or produce a bounded alternative after an actual transition or cover.
