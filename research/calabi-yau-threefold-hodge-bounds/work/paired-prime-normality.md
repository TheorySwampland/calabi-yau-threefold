# Normality of a paired exceptional prime

Date: 2026-10-27. Status: a new deduction from the accepted horizontal gluing theorem and the two actual ruling morphisms, pending independent mathematical review. The argument proves normality specifically for a prime supporting two primitive type-III contractions. It then makes the existing low-degree contraction, smoothing, and line-bundle transport applicable without a separate normality hypothesis.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Suppose one prime divisor $E$ supports two distinct primitive type-III contractions, with restricted morphisms

$$
p_f:E\longrightarrow C_f,\qquad p_g:E\longrightarrow C_g
$$

to their reduced integral centre curves. Then

$$
\boxed{E\text{ is normal}.}
\tag{1}
$$

Consequently the retained normal case of [the double-ruling calculation](chern-null-active-facet.md#double-ruling) applies: $E$ is a rational Gorenstein del Pezzo surface with only Du Val singularities, both centre curves are $\mathbf P^1$, and

$$
k=E^3\in\{1,2,4,8\},\qquad
E\longrightarrow\mathbf P^1\times\mathbf P^1
\text{ is finite of degree }8/k.
\tag{2}
$$

For $k=8$, this map is an isomorphism. For every paired prime,

$$
\chi(\mathcal O_E)=1,\qquad c_2(X)E=12-2k.
\tag{3}
$$

No rational-polyhedral, nonfibred, Chern-positivity, or no-small-contraction hypothesis is required for (1).

If $k\in\{1,2,4\}$, the contraction of this one paired surface to a point has a projective smoothing to smooth strict Calabi–Yau threefolds $X_t$, with

$$
\boxed{\rho(X_t)=\rho(X)-2,\qquad
\pi_1(X_t)\simeq\pi_1(X),\qquad
h^{2,1}(X_t)\ge h^{2,1}(X),\qquad
e(X_t)\le e(X)-4.}
\tag{4}
$$

If a nonzero nef Cartier divisor $D$ satisfies

$$
D|_E\equiv0,\qquad D^2\equiv0,\qquad c_2(X)D=0,
\qquad H^0(X,\mathcal O_X(mD))=0\quad(m>0),
\tag{5}
$$

then on a common very general smooth fibre there is a nef Cartier divisor $D_t$ with the same properties, including $\nu(D_t)=1$ and non-effectivity of every positive multiple. Thus a low-degree paired transition lowers the Picard rank while preserving simple connectedness, negative Euler characteristic, and this particular Chern-null obstruction when they occur.

## The finite product morphism

The [unrestricted double-ruling identities](chern-null-active-facet.md#double-ruling) already prove that $-K_E$ is ample and that $k\in\{1,2,4,8\}$, without normality. They also prove that

$$
p=(p_f,p_g):E\longrightarrow C_f\times C_g
\tag{6}
$$

is finite. A positive-dimensional fibre would contain a curve whose nonzero numerical class lies in both distinct contracted extremal rays. Since the morphism is proper, the absence of positive-dimensional fibres makes it finite.

We use the following elementary observation.

**Vertical-conductor lemma.** Let an integral projective surface $S$ satisfy $S_2$, and let two morphisms $p_i:S\to B_i$ to integral curves have finite product morphism. If $p_i^{-1}(U_i)$ is normal for a nonempty open set $U_i\subset B_i$, for each $i$, then $S$ is normal.

Indeed, if $S$ were not normal, Serre's criterion would give a nonnormal codimension-one point, because $S$ satisfies $S_2$. Its closure is a curve $\Gamma$. The normality over $U_i$ forces $p_i(\Gamma)$ to lie in the finite complement $B_i\setminus U_i$, so each $p_i$ contracts $\Gamma$ to a point. Their product then has a positive-dimensional fibre, contradicting finiteness.

For the present $E$, the $S_2$ hypothesis is automatic: it is an integral Cartier divisor in the smooth threefold $X$.

## Exclusion of a horizontal conductor

The [generic-type exhaustion](complete-type-iii-numerical-bridge.md#exhaustion-by-the-two-generic-types) gives only $A_1$ and $A_2$ for either primitive contraction. The $A_1$ case is normal over a nonempty open subset of its centre. The $A_2$ case has a horizontal conductor.

Suppose one of the two contractions has generic transverse type $A_2$. The [horizontal gluing theorem](horizontal-type-iii-conductor-gluing.md#result) then supplies a smooth ruled normalization

$$
\nu:S\longrightarrow E,\qquad q:S\longrightarrow B',
\qquad B'\longrightarrow C
$$

with connected double cover of a smooth centre $C$, and a smooth conductor section $B\subset S$. There is no vertical conductor term, and

$$
\nu^*K_E=K_S+B,\qquad
k=7-4g(C)-3g(B').
\tag{7}
$$

The pullback of $-K_E$ under the finite normalization map is ample. Intersecting it with the conductor section and using adjunction on the smooth surface $S$ gives

$$
0<-\nu^*K_E\cdot B
=-(K_S+B)\cdot B
=2-2g(B').
\tag{8}
$$

Thus $g(B')=0$. The degree-two map $B'\to C$ forces $g(C)=0$, and (7) gives $k=7$. This contradicts the paired degree list.

Neither ruling can therefore have generic type $A_2$. Both have generic type $A_1$, so $E$ is normal over a nonempty open subset of each centre. Applying the vertical-conductor lemma to (6) proves (1). This excludes vertical nonnormality by the interaction of the two morphisms; it does not classify all vertical type-III surfaces.

Once $E$ is normal, the normal-centre and normal-conic conclusions already retained in [the active-facet note](chern-null-active-facet.md#double-ruling) give (2). The rational Du Val surface has $\chi(\mathcal O_E)=1$, and divisor Riemann–Roch on $X$ gives (3).

## An actual low-degree transition

The two ruling rays span a big contractible two-dimensional Mori face. Its contraction

$$
\pi:X\longrightarrow Z
\tag{9}
$$

has relative Picard number two and exceptional locus exactly $E$, mapped to one point. Exactness can also be seen directly: $E$ has negative degree on every nonzero curve class in that face, so an irreducible curve contracted by (9) must lie in $E$. The existence of this single-pair contraction is the retained input in [the paired-ruling cone note](paired-ruling-cone.md).

For $k\in\{1,2,4\}$, normality now verifies the remaining surface hypothesis in [the low-degree smoothing theorem](paired-delpezzo-smoothing.md#result). Its isolated singularity is a canonical local complete intersection, and the target has a projective smoothing to smooth strict Calabi–Yau threefolds. The proof does not require $\mathbb Q$-factoriality of $Z$. Its topological calculation gives

$$
\rho(X_t)=\rho(X)-2,\qquad
e(X)-e(X_t)=11-k-s+\mu,
\tag{10}
$$

where $s$ is the total rank of the Du Val root systems on $E$ and $\mu$ is the actual Milnor number of $(Z,\pi(E))$.

There is a useful bound without an explicit formula for $\mu$. The minimal resolution of $E$ has Picard number $10-k$, so

$$
\rho(E)=10-k-s.
$$

The numerical curve image of $E$ in $X$ has dimension two, hence $\rho(E)\ge2$ and $s\le8-k$. The contracted point is singular, so its isolated complete-intersection Milnor number satisfies $\mu\ge1$. Equation (10) therefore gives

$$
11-k-s+\mu\ge4,\qquad
h^{2,1}(X_t)-h^{2,1}(X)
=\frac{11-k-s+\mu}{2}-2\ge0.
\tag{11}
$$

This proves the Euler and third-cohomology assertions in (4), including for singular $E$. No smooth-surface Milnor formula is substituted for the actual $\mu$.

## Fundamental group

A normal rational Du Val del Pezzo surface is simply connected. Its minimal resolution is a smooth rational surface and hence simply connected. Contracting its disjoint ADE trees does not change this: a plumbing neighbourhood of each tree and its replacement cone are both simply connected, and van Kampen gives the same quotient of the complement's fundamental group.

Let $N$ be a small exceptional neighbourhood in $X$, let $L=\partial N$, and let $M=X\setminus\operatorname{int}N$. The neighbourhood retracts onto $E$, so $\pi_1(N)=1$. On the smoothing, the corresponding Milnor fibre $F$ has the homotopy type of a bouquet of three-spheres, as used in [the existing topological calculation](paired-delpezzo-smoothing.md#topological-change), so $\pi_1(F)=1$.

The smooth exterior is unchanged by the smoothing. Applying van Kampen to $X=M\cup_LN$ and $X_t=M\cup_LF$ gives

$$
\pi_1(X)
\simeq\pi_1(M)\big/\langle\!\langle\operatorname{im}\pi_1(L)\rangle\!\rangle
\simeq\pi_1(X_t).
\tag{12}
$$

Only connectedness of the common link is needed here; no assertion that its fundamental group is trivial is used. This proves the fundamental-group assertion in (4).

## The transported Chern-null divisor

Under (5), [the integral transport theorem](chern-null-smoothing-transport.md#statement) descends $\mathcal O_X(D)$ to a line bundle on $Z$ without taking a power, extends it over a suitable local smoothing base, and preserves numerical dimension and Chern pairing on a very general smooth fibre. Upper semicontinuity, applied simultaneously to the countably many positive powers, preserves their lack of sections on one common very general fibre. This gives the stated $D_t$.

The active-facet setting supplies $D|_E\equiv0$, so every low-degree paired prime there admits this transition with transport. A rational ray may first be given an integral Cartier generator on the smooth source. The conclusion preserves the specific non-effective divisor and does not make it semiample.

For $k=8$, (2) now identifies every paired prime with $\mathbf P^1\times\mathbf P^1$. The existing [degree-eight ruling obstruction](degree-eight-ruling-obstruction.md#statement) consequently applies without an additional normality condition: the exact contraction of one paired prime cannot smooth. For a selected collection, an exact simultaneous projective contraction and a relation with every ruling-difference coefficient nonzero remain separate requirements.

The low-degree transition does not preserve absence of small contractions, rational polyhedrality of the nef cone, or nonfibredness. Those properties cannot be inferred from (4)–(5), and no repeated-transition elimination or new high-rank no-small theorem is deduced from this smoothing argument.
