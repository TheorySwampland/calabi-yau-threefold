# Exceptional correction and residual descent

Date: 2026-10-25. Status: new descent theorem for the actual surface pencil, pending separate mathematical review. Integral corrections supported over points of the actual Du Val section do not need to vanish: nefness fixes their sign, and the entire residual canonical section space survives their removal. The actual gonal Lazarsfeld–Mukai series supplies the connectedness needed in the square-zero case. Base curves mapping onto curves of the section and non-Cartier local classes remain separate obstructions.

## Result

Use the actual nonfibred minimum-selector setup. Let $X$ be the smooth strict Calabi–Yau threefold, let $H$ be its integral nef-big minimum selector, and let $S\in|H|$ be an actual general normal Du Val member. Put

\[
V=H^3,\qquad r=h^0(X,H)=\chi(\mathcal O_S),\qquad
\rho:T\longrightarrow S,\qquad P=\rho^*K_S.
\tag{1}
\]

Here $T$ is a smooth resolution, possibly including the point blowups used to resolve the canonical moving system. Write

\[
K_T=P+R,\qquad R\ge0\text{ exceptional for }\rho.
\tag{2}
\]

Let $Q$ be a nonzero integral nef divisor on $T$ with a connected reduced member. Suppose the ambient class problem has been solved only modulo integral resolution-exceptional curves:

\[
\mathcal O_T(Q)\simeq\rho^*(B|_S)\otimes\mathcal O_T(E),
\qquad B\in\operatorname{Pic}(X),
\qquad E\text{ an integral }\rho\text{-exceptional divisor}.
\tag{3}
\]

The coefficients of $E$ are not assumed to have either sign. Then $E=-Z$ for an effective integral exceptional divisor $Z$, and, writing $L=B|_S$,

\[
\boxed{
L\text{ is nef},\qquad K_SL=PQ=:f,
\qquad L^2=Q^2-Z^2\ge Q^2.
}
\tag{4}
\]

The notation $K_SL$ is the intersection on $S$; all other intersections involving $P,Q,Z$ are on $T$. There is an exact equality of the residual section spaces,

\[
\boxed{
H^0(X,H-B)
\simeq H^0(S,K_S-L)
\simeq H^0(T,K_T-Q).
}
\tag{5}
\]

In particular, when $0<f<V$, the actual minimum gives

\[
\boxed{h^0(T,K_T-Q)\le1.}
\tag{6}
\]

Thus the previous requirement that $Q$ itself be a literal pullback can be weakened to (3). No bound on the length of the exceptional configuration or the coefficients of $E$ is needed for (5).

## Nefness determines the correction

For every irreducible exceptional curve $E_i$,

\[
E E_i=Q E_i\ge0.
\]

The exceptional intersection matrix is negative definite and has nonnegative off-diagonal entries. Its negative inverse has nonnegative entries, so the coefficient vector of $E$ is nonpositive. Equivalently, the usual negative-definite argument applied to the positive part of $E$ gives $E\le0$. Set $Z=-E\ge0$; then $ZE_i\le0$ for all exceptional curves.

For a nonexceptional integral curve $C'\subset T$,

\[
(Q+Z)C'\ge0,
\]

because $Q$ is nef and $Z$ is effective exceptional. The divisor $Q+Z=\rho^*L$ has degree zero on every exceptional curve. Hence $L$ is nef on $S$.

Orthogonality gives $QZ=-Z^2$. Therefore

\[
(\rho^*L)^2=(Q+Z)^2=Q^2-Z^2,
\qquad PZ=0,
\tag{7}
\]

which proves (4). Since $P$ is nef and big and $Q$ is nonzero, effective and nef, Hodge index gives $f=PQ>0$.

## The residual loses no section

Equations (2)–(3) give

\[
K_T-Q=\rho^*(K_S-L)+(R+Z).
\tag{8}
\]

For every effective exceptional divisor $D$ over the normal surface $S$, one has $\rho_*\mathcal O_T(D)=\mathcal O_S$: a rational function with poles only on $D$ is regular off a finite set on $S$, and normality extends it across that set. Applying this to $R+Z$ proves the second isomorphism in (5).

It remains to justify ambient lifting. If $Q^2-Z^2>0$, then $L$ is nef and big, and surface Kawamata–Viehweg vanishing and duality give $H^1(S,-L)=0$. Otherwise nefness and negative definiteness force

\[
Q^2=0,\qquad Z=0.
\tag{9}
\]

In this case $Q=\rho^*L$. The divisor sequence of a connected reduced member of $|Q|$, together with $q(T)=0$, gives $H^1(T,-Q)=0$. Rationality of $\rho$ identifies this with $H^1(S,-L)$.

Thus $H^1(S,-L)=0$ in both cases. The [canonical-section cohomology bridge](canonical-section-riemann-roch-competitor.md#canonical-section-cohomology) applies since $K_S+L$ is nef and big, and gives $H^1(X,-B)=H^2(X,B)=0$. Also $H^0(X,-B)=0$ because $H^2B=f>0$. The divisor sequence for $H-B$ now proves the first isomorphism in (5), exactly as in [connected residual lifting](connected-pencil-residual-lifting.md).

If $0<f<V$ and the space in (5) had dimension at least two, the moving part of $|H-B|$ would be a nonzero integral movable divisor of mixed degree at most $V-f<V$. This contradicts the actual minimum mixed-degree theorem and proves (6).

## Connectedness of the actual gonal kernel series

The connected-member hypothesis is automatic for the surface series arising from the actual gonal construction. Let $M$ be the free nef-big canonical moving divisor on $T$, let $C\in|M|$ be smooth and integral, and let $k=\operatorname{gon}(C)$. Assume $d=M^2>4k$, and let $Q$ be the nef moving divisor obtained by destabilizing the kernel of a generating degree-$k$ pencil on $C$. The accepted kernel construction gives

\[
n=MQ<d/2,\qquad q=Q^2\ge0,\qquad
k\ge n-q\ge n-\frac{n^2}{d}>\frac n2.
\tag{10}
\]

The complete series $|Q|$ has no fixed component. If its image has dimension two, a general member is reduced and irreducible by Bertini after resolving its finite base. If its image is a curve, Stein factorization and $q(T)=0$ make the base $\mathbf P^1$. On the resolved surface the free moving divisor is $mF$, where $F$ is a connected fibre and $m\ge1$.

If $m\ge2$, the primitive pencil $|F|$ restricts nontrivially to the strict transform of $C$. Indeed, if $C$ were contained in one of its fibres, some member of $|Q|$ would contain $C$, making $Q-C$ effective and giving $MQ\ge M^2=d$, contrary to (10). The restriction degree is at most $n/m\le n/2$: blowing up the base can only subtract intersection multiplicities from the original intersection $MQ=n$. This contradicts (10) and the definition of $k$. Hence $m=1$, and a general member of $|Q|$ is again connected and reduced.

This argument uses an actual gonality pencil. For an arbitrary nonminimal curve pencil, the comparison with $k$ is unavailable.

## The point ideal and its exact cost

The exceptional correction has a concrete sheaf interpretation. Set

\[
\mathcal I_Z=\rho_*\mathcal O_T(-Z)\subset\mathcal O_S.
\tag{11}
\]

Its quotient has finite support, and

\[
\rho_*\mathcal O_T(Q)=L\otimes\mathcal I_Z.
\tag{12}
\]

Because $-Z$ has nonnegative degree on every exceptional curve, [Lipman, Theorem 12.1(ii), printed p. 220](https://www.numdam.org/item/10.1007/BF02684604.pdf#page=27) gives $R^1\rho_*\mathcal O_T(-Z)=0$. The rational resolution also has $R^1\rho_*\mathcal O_T=0$. Riemann–Roch on the exceptional cycle therefore gives

\[
\boxed{
\ell(\mathcal O_S/\mathcal I_Z)
=-\frac{Z^2+K_TZ}{2}
=\frac{z+RQ}{2},\qquad z=-Z^2.
}
\tag{13}
\]

On the minimal Du Val resolution, $R=0$, so this length is exactly $z/2$. With further point blowups, factor $\rho$ through that minimal resolution. In the orthogonal total-transform basis, the exceptional cycle has nonnegative integral point multiplicities $b_j$, and

\[
z=z_0+\sum_j b_j^2,\qquad RQ=\sum_j b_j,
\qquad z_0\ge0.
\tag{14}
\]

One can see nonnegativity inductively from the last exceptional curve: its intersection with $Z$ is $-b_j\le0$. Hence

\[
0\le RQ\le z,\qquad
\ell(\mathcal O_S/\mathcal I_Z)\le z.
\tag{15}
\]

These point conditions can remove sections of $L$ when passing to $Q$. Equations (8) and (5) show that they remove no residual canonical section. Thus no estimate of this colength is required to obtain the ambient residual series.

## An actual base-budget inequality

Retain the gonal notation in (10) and put

\[
A=P-M\ge0,\qquad a=AQ\ge0,\qquad f=PQ=n+a.
\tag{16}
\]

The divisor $A$ includes the full fixed canonical cycle and every point-base multiplicity. Hodge index applied to $\rho^*L=Q+Z$ gives

\[
\boxed{
0\le z\le\frac{f^2}{V}-q
\le\frac{(n+a)^2}{V}-\max\{0,n-k\}.
}
\tag{17}
\]

The term $a$ cannot be omitted. On the actual canonical base resolution every point-base multiplicity is at least one, so (14) and the effective fixed part also give $RQ\le a$.

Surface Riemann–Roch on $T$, combined with (6), gives the further actual minimum constraint

\[
\boxed{
f-q+RQ\ge2r-2h^0(T,Q)-2+2h^1(T,Q).
}
\tag{18}
\]

Since $n-q\le k$, equations (16) and $RQ\le a$ imply

\[
\boxed{k+2a\ge2r-2h^0(T,Q)-2+2h^1(T,Q).}
\tag{19}
\]

These inequalities apply when (3) holds and $f<V$. They retain the complete canonical-base contribution while turning the residual sections into an actual ambient competitor.

## What Noether–Lefschetz must still supply

The [moving Noether–Lefschetz theorem](birational-moving-noether-lefschetz.md) expresses $Q$ using an ambient class on the base resolution, restrictions of base-exceptional divisors, and curves contracted by the moving morphism. Every term in this expression supported over points of $S$ is harmless once the remaining expression is an integral ambient restriction: it is precisely the correction treated in (3).

For example, if the complete degree-one base is finite and every curve contracted by the moving morphism on $T$ is also contracted by $\rho:T\to S$, the Noether–Lefschetz expression automatically has the form (3). All base-resolution exceptional restrictions lie over those finitely many base points, so the theorem applies to the actual gonal kernel series without an additional literal-descent hypothesis.

A base-exceptional divisor over a curve can instead restrict to a curve mapping onto that curve in $S$. Such a term is not $\rho$-exceptional and cannot be inserted into $Z$. Likewise, a moving-map-contracted curve need not be contracted by $\rho$. Their removal or effective control remains necessary in the general source.

Finally, if only a Weil pushforward on $S$ is known, its local Cartier obstruction remains real. With exceptional intersection matrix $C_{ij}=-E_iE_j$ and $u_i=QE_i$, the rational orthogonal correction is $C^{-1}u$. It is integral when the pushforward is Cartier; it need not be integral merely because its energy is bounded. An $A_n$ endpoint multidegree has energy $n/(n+1)$ and local Cartier index $n+1$. This root-lattice calculation does not construct a Calabi–Yau family; it explains why a degree or energy bound alone cannot justify clearing the local index uniformly.

The new result removes integral resolution-exceptional cycles and their point ideals from the section-lifting obstruction. It does not erase positive-degree base-curve corrections or establish Cartierness for an arbitrary reflexive surface class.
