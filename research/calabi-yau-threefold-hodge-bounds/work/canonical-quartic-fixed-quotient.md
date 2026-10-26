# The actual quartic quotient is supported on the fixed divisor

Date: 2026-10-27. Status: new exact quotient theorem, pending separate mathematical review. The Artin-radical localization and naturality of a free-pencil sequence identify the full primitive quartic space with the intrinsic multiplication quotient on the entire fixed divisor. This removes the global gluing term without a reducedness, selected-component or multiplicity-window hypothesis.

## Result

Use the actual minimum-selector source with $V\ge730$ and the notation of [the canonical cohomology bound](canonical-quartic-cohomology-bound.md):

\[
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad
|K_\Sigma|=|M|+Z,\qquad D=C+Z\in|K_\Sigma|,
\tag{1}
\]

where $C\in|M|$ is a general integral member and $\Sigma$ is the smooth canonical resolution. Put

\[
L=\omega_D=2K_\Sigma|_D,\qquad
Q_D=\frac{H^0(D,L^2)}{H^0(D,L)^2},\qquad
\mathcal Q(Z)=\frac{H^0(Z,4K_\Sigma)}{H^0(Z,2K_\Sigma)^2}.
\tag{2}
\]

Restriction gives isomorphisms

\[
\boxed{
Q_D\ \xrightarrow{\ \sim\ }\
Q_4(R)\ \xrightarrow{\ \sim\ }\
\mathcal Q(Z).
}
\tag{3}
\]

In particular, the exact transgression term in [the full gluing sequence](fixed-cycle-quartic-gluing-obstruction.md#exactness) vanishes:

\[
\boxed{\operatorname{coker}\tau=0.}
\tag{4}
\]

Every fixed multiplicity and null component is retained. No vanishing of $H^0(Z,-K_\Sigma)$ is assumed. If $Z=0$, all spaces in (3) are zero by the canonical cohomology bound; assume $Z>0$ for the proof below.

## The two residual restriction maps

Set $W=H^0(D,L)$ and $W_Z=H^0(Z,L|_Z)$. The actual residual sequence is

\[
0\longrightarrow\omega_C
\longrightarrow L
\longrightarrow L|_Z
\longrightarrow0.
\tag{5}
\]

The map $H^1(C,\omega_C)\to H^1(D,L)$ is dual to restriction $H^0(D,\mathcal O_D)\to H^0(C,\mathcal O_C)$. Both structure-sheaf spaces consist of constants, so this map is an isomorphism. The cohomology sequence of (5) consequently gives

\[
W\twoheadrightarrow W_Z,\qquad H^1(Z,L|_Z)=0.
\tag{6}
\]

Twisting (5) by $L$ gives the corresponding surjection in the square, because

\[
H^1(C,\omega_C\otimes L|_C)
\simeq H^0(C,(L|_C)^{-1})^*=0.
\tag{7}
\]

Here $C$ is integral and $\deg L|_C=2K_\Sigma C>0$. Thus restriction induces a surjection $Q_D\twoheadrightarrow\mathcal Q(Z)$.

The other residual sequence identifies

\[
U:=H^0(Z,\omega_Z)
\lhook\joinrel\longrightarrow W,
\qquad
U=\ker\bigl(W\longrightarrow H^0(C,L|_C)\bigr).
\tag{8}
\]

Denote this injection by $i$. By Serre duality it is dual to the restriction map $H^1(D,\mathcal O_D)\to H^1(Z,\mathcal O_Z)$. Both residual sequences are exact on the full nonreduced divisors: locally they are the usual ideal sequences for a product $fg$ on the smooth surface.

## The pencil realization of the Artin dual

Choose the same general free pencil $P=\langle s,t\rangle\subset W$ used in the canonical cohomology bound. Its members also generate $L|_Z$. The pencil sequence on $D$ is

\[
0\longrightarrow\mathcal O_D
\xrightarrow{(-t,s)}P\otimes L
\xrightarrow{(s,t)}L^2
\longrightarrow0.
\tag{9}
\]

Write $\delta_D:H^0(D,L^2)\to H^1(D,\mathcal O_D)$ for the connecting map. Since $H^1(D,L)\simeq\mathbf C$, its image has dual canonically identified with $W/P$. The dual of $Q_D$ is therefore

\[
Q_D^*=
\left\{[v]\in W/P:
\langle v,\delta_D(w_1w_2)\rangle_D=0
\text{ for all }w_1,w_2\in W\right\}.
\tag{10}
\]

The brackets are the Serre pairing between $H^0(D,L)$ and $H^1(D,\mathcal O_D)$. A representative in $P$ pairs to zero with the image of $\delta_D$, so (10) is well defined.

This is precisely the Artin dual used in the preceding note, rather than a second unrelated duality. Indeed twist (9) by $L$. Its connecting map identifies

\[
\frac{H^0(D,L^3)}{P\,H^0(D,L^2)}
\simeq H^1(D,L)\simeq\mathbf C.
\tag{11}
\]

The first group is the socle of the even part of the actual $(1,1,2,2)$ Artin reduction. Naturality under multiplication by $v\in W$ sends a class $z\in H^0(D,L^2)$ to $v\delta_D(z)$ in $H^1(D,L)$. Hence its Artin product pairing is exactly the Serre pairing in (10), up to the harmless common choice of a nonzero socle trace.

The vanishing $H^1(D,L^2)=0$ used in (11) follows from $H^0(D,-2K_\Sigma)=0$ by duality. The latter follows from the surface restriction sequence and $H^1(\Sigma,-3K_\Sigma)=H^1(\Sigma,4K_\Sigma)^*=0$.

The [radical localization](canonical-quartic-cohomology-bound.md#restricting-the-radical-to-the-moving-curve) proves that every class in (10) has a unique representative $i(\alpha)$ with $\alpha\in U$. Its ingredients are the actual Artin Gorenstein pairing, birationality of $W|_C$, linear general position on a general moving hyperplane section, and the strict inequality

\[
\deg L|_C>\dim\operatorname{im}(W\to H^0(C,L|_C))-1.
\tag{12}
\]

The source estimate $K_\Sigma Z\le3V/10+6$ verifies (12). Uniqueness follows from $U\cap P=0$.

## Naturality on the entire fixed scheme

Restricting (9) to $Z$ is still exact, since the pencil generates the line bundle on the full scheme. Its connecting map

\[
\delta_Z:H^0(Z,(L|_Z)^2)
\longrightarrow H^1(Z,\mathcal O_Z)
\tag{13}
\]

is surjective by (6), and its kernel is $P W_Z$. Thus

\[
\mathcal Q(Z)^*=
\left\{\alpha\in U:
\langle\alpha,\delta_Z(\beta_1\beta_2)\rangle_Z=0
\text{ for all }\beta_1,\beta_2\in W_Z\right\}.
\tag{14}
\]

Let $\rho:H^1(D,\mathcal O_D)\to H^1(Z,\mathcal O_Z)$ be restriction. Naturality of the pencil sequence gives

\[
\rho\bigl(\delta_D(w_1w_2)\bigr)
=\delta_Z\bigl((w_1|_Z)(w_2|_Z)\bigr).
\tag{15}
\]

By the duality in (8), the two Serre pairings satisfy

\[
\left\langle i(\alpha),\delta_D(w_1w_2)\right\rangle_D
=
\left\langle\alpha,
\delta_Z\bigl((w_1|_Z)(w_2|_Z)\bigr)\right\rangle_Z.
\tag{16}
\]

Every pair $\beta_1,\beta_2\in W_Z$ lifts to a pair $w_1,w_2\in W$ by (6). Therefore the representative $i(\alpha)$ satisfies (10) if and only if $\alpha$ satisfies (14). The radical localization and uniqueness give

\[
Q_D^*=\mathcal Q(Z)^*
\tag{17}
\]

under the dual of the restriction surjection already obtained. Hence $Q_D\to\mathcal Q(Z)$ is an isomorphism.

Finally, the actual degree-one sections vanish on the entire canonical fixed scheme $Z$. Products of degrees one and three consequently restrict to zero on $Z$. The quotient in degree four therefore factors as the natural surjections

\[
Q_D\twoheadrightarrow Q_4(R)\twoheadrightarrow\mathcal Q(Z).
\tag{18}
\]

Their composite is an isomorphism, so each arrow is an isomorphism. This proves (3) and (4).

## Consequence and remaining size

The [intrinsic Francia criterion](fixed-cycle-francia-multiplication.md#result) now applies directly to the actual full ring:

\[
\boxed{
q_4(R)>0
\quad\Longleftrightarrow\quad
\text{there exists }0<A\le Z\text{ with }K_\Sigma A=p_a(A)=1.
}
\tag{19}
\]

Thus the actual ring is cubically generated exactly when the full fixed divisor has no degree-one Francia subcycle. For a disjoint union of selected elliptic blocks with nontrivial actual normal character, the [intrinsic block theorem](elliptic-chain-quartic-multiplication.md#result) gives exactly one primitive quartic per positive block, for every positive multiplicity. The former primitive-window hypothesis is unnecessary for that count.

The unconditional size estimate is

\[
q_4(R)=\dim\mathcal Q(Z)
\le h^1(Z,\mathcal O_Z)\le K_\Sigma Z
\le\left\lfloor\frac{3\beta}{5}\right\rfloor.
\tag{20}
\]

Accordingly, for $B=\mathbf C[R_1,R_2,R_3]$, the [actual module-generation theorem](cubic-subalgebra-cartier-normalization.md#from-algebra-generation-to-module-generation) supplies

\[
R=B+\sum_{j=1}^{q_4(R)}Bw_j,\qquad\deg w_j=4,
\qquad\mu_B(R)\le1+\left\lfloor\frac{3\beta}{5}\right\rfloor.
\tag{21}
\]

This removes the quartic gluing obstruction and identifies the precise intrinsic source of a quartic. The remaining size obstruction is geometric: the number and intrinsic multiplicative contribution of the Francia-containing fixed blocks are not uniformly bounded. Since $\beta\le10-J$ can grow with the negative Chern gap, neither (20) nor (21) alone changes the volume frontier or proves the requested Hodge bound.
