# Degree-eight ruling obstruction

Date: 2026-10-14.

Status: a complete local calculation and a global necessary smoothing condition, with a topological derivation. Pending independent review. No sufficient global smoothing criterion is claimed here.

## Statement

Let $X$ be a smooth projective Calabi–Yau threefold and let $E_1,\ldots,E_k$ be pairwise disjoint divisors isomorphic to $\mathbb P^1\times\mathbb P^1$. Suppose a projective birational morphism $X\to Y$ contracts precisely these divisors to distinct points and is an isomorphism elsewhere. Write $f_i,g_i$ for the two ruling classes and

\[
\delta_i=[f_i]-[g_i]\in H_2(X,\mathbb Q),\qquad
r=\dim_{\mathbb Q}\langle\delta_1,\ldots,\delta_k\rangle.
\]

If $Y$ has a smoothing to a smooth Calabi–Yau threefold $Y_t$, then there is a relation

\[
\sum_{i=1}^k a_i\delta_i=0,\qquad a_i\in\mathbb C^*.
\tag{1}
\]

The coefficients can equivalently be chosen in $\mathbb Q^*$: the relation space is defined over $\mathbb Q$, and a rational vector space cannot be covered by finitely many proper coordinate hyperplanes.

The Hodge-number change of any such smoothing is

\[
\begin{aligned}
h^{1,1}(Y_t)&=h^{1,1}(X)-k-r,\\
h^{2,1}(Y_t)&=h^{2,1}(X)+k-r,\\
e(Y_t)&=e(X)-4k.
\end{aligned}
\tag{2}
\]

Consequently the Hodge sum decreases by $2r$. In particular, a contraction of one such divisor whose two rulings are independent in $N_1(X)$ cannot smooth. Its relative Picard number is two; local smoothability does not remove this global obstruction. If there is only one divisor and the target does smooth, the Hodge change is $(-1,+1)$.

## Analytic germ

Adjunction gives

\[
N_{E/X}\cong K_E\cong\mathcal O_E(-2,-2).
\]

For every $n\geq1$, Künneth's formula gives

\[
\begin{aligned}
H^1(E,K_E^{-n})&=H^1(E,\mathcal O(2n,2n))=0,\\
H^1(E,T_E\otimes K_E^{-n})
&=H^1(E,\mathcal O(2n+2,2n)\oplus\mathcal O(2n,2n+2))=0.
\end{aligned}
\]

These are the formal-neighborhood linearization vanishings. Since $K_E$ is negative, Grauert's formal principle upgrades the formal isomorphism to an analytic isomorphism between a neighborhood of $E$ in $X$ and a neighborhood of the zero section in $\operatorname{Tot}(K_E)$. The precise use of Grauert's corollary to Satz 7 with these conormal powers is also spelled out in the proof of [Gross, *Deforming Calabi–Yau Threefolds*, Proposition 5.4](https://arxiv.org/pdf/alg-geom/9506022). Here the vanishings are checked directly, so no preliminary assumption that the given contraction is the blowup of its target is needed.

Uniqueness of the normal analytic contraction identifies the target germ with

\[
C_E=\operatorname{Spec}\bigoplus_{m\geq0}H^0(E,\mathcal O(2m,2m)).
\]

Let $Q=\{z_1z_4-z_2z_3=0\}\subset\mathbb C^4$. The Segre section ring of $(E,\mathcal O(1,1))$ is the coordinate ring of $Q$. Passing to its even Veronese subring is the scalar involution quotient, hence

\[
C_E\cong Q/\{\pm1\},\qquad
(-1)(z_1,z_2,z_3,z_4)=(-z_1,-z_2,-z_3,-z_4).
\tag{3}
\]

This is the $\mathbb Z/2$ hyperconifold. The involution fixes only the vertex and preserves the residue volume form, so the quotient is isolated and Gorenstein.

## Unique local smoothing

The explicit family

\[
\mathcal F_s=\{z_1z_4-z_2z_3=s\}/\{\pm1\}
\tag{4}
\]

is flat and smooth for $s\neq0$. Flatness follows either from taking invariants in characteristic zero or from the even Veronese construction. The involution acts freely on each nonzero fiber.

[Gross, §5.5, degree-eight case](https://arxiv.org/pdf/alg-geom/9506022) records both smoothability of this cone and $\dim T^1_{C_E}=1$. Thus the analytic miniversal base has embedding dimension one and positive dimension, so it is a smooth one-dimensional germ. There is no additional smoothing component.

One can additionally verify that (4) itself has nonzero Kodaira–Spencer class. If $U=C_E\setminus\{0\}$ and $V=Q\setminus\{0\}$, then $V\to U$ is finite étale and

\[
H^1(U,T_U)\cong H^1(V,T_V)^{\{\pm1\}}.
\]

Schlessinger's punctured-neighborhood identification gives $T^1_{C_E}\cong H^1(U,T_U)$ and $T^1_Q\cong H^1(V,T_V)$. The node's smoothing class is nonzero and invariant, so the class of (4) is nonzero. The identification used here is recalled with its primary reference in [Friedman–Laza, *Deformations of some local Calabi–Yau manifolds*, introduction, Schlessinger Theorem 2](https://arxiv.org/html/2203.11738). Therefore every sufficiently small smoothing of the germ is a pullback of (4), allowing a ramified parameter map.

After a complex linear change of variables, write the covering equation as $\sum_{j=1}^4 z_j^2=s$. Its Milnor fiber retracts equivariantly onto a real three-sphere, and the scalar involution restricts to the antipodal map. Consequently the quotient Milnor fiber $F$ retracts onto $\mathbb{RP}^3$. In particular,

\[
H_2(F,\mathbb Q)=0,\qquad H_3(F,\mathbb Q)=\mathbb Q,
\qquad e(F)=0.
\tag{5}
\]

This agrees with the lens-space description in [Davies, *Classification and Properties of Hyperconifold Singularities and Transitions*, §3.2](https://arxiv.org/html/1309.6778#S3.SS2).

Let $L=\partial F$. The map $H_3(L,\mathbb Q)\to H_3(F,\mathbb Q)$ is an isomorphism. For example, the covering Milnor fiber is a cotangent disk bundle of $S^3$, and the quotient is the cotangent disk bundle of $\mathbb{RP}^3$. Since $\mathbb{RP}^3$ is parallelizable, its sphere cotangent bundle has rational third homology mapping isomorphically to that of the base.

The local period over the vanishing $\mathbb{RP}^3$ is nonzero. The node residue form scales by $s$ under $z=\sqrt{s}\,w$, so its sphere period is $cs$, with $c\neq0$. Quotienting divides this integral by two. Multiplication by a holomorphic unit changes the leading coefficient by its nonzero value at the origin. Thus, for a local parameter $s$, any relative volume-form generator has period

\[
p(s)=c's(1+o(1)),\qquad c'\neq0.
\tag{6}
\]

The period remains nonzero on a sufficiently small punctured smoothing arc, including a ramified arc $s=s(t)$.

## Global relation

Take disjoint tubular neighborhoods $N_i$ of the $E_i$ and put

\[
M=X\setminus\bigcup_i\operatorname{int}N_i,
\qquad L=\partial M=\coprod_i L_i.
\]

All homology in this section has rational coefficients, extended to $\mathbb C$ for periods. The link $L_i$ is the circle bundle of $K_{E_i}$. Its Gysin sequence identifies

\[
H_2(L_i)\hookrightarrow H_2(E_i),\qquad
\operatorname{im}H_2(L_i)=\mathbb Q(f_i-g_i).
\tag{7}
\]

Indeed, the image is the kernel of intersection with $c_1(K_{E_i})$, which has degree $-2$ on either ruling. Normalize a generator $b_i$ of $H_2(L_i)$ to map to $f_i-g_i$, and use the boundary intersection pairing to choose a dual generator of $H_3(L_i)$. Let

\[
B:H_2(L)\longrightarrow H_2(M),\qquad K=\ker B.
\]

Mayer–Vietoris for $X=M\cup\coprod_i N_i$ gives

\[
K=\left\{(a_i)\in\mathbb Q^k:
\sum_i a_i\delta_i=0\text{ in }H_2(X,\mathbb Q)\right\}.
\tag{8}
\]

For clarity, this equivalence uses that $H_2(L)\to\bigoplus_iH_2(E_i)$ is injective. A vector in the latter direct sum maps to zero in $H_2(X)$ exactly when it is the boundary image of a vector whose $M$-component is zero.

Poincaré–Lefschetz duality for $M$, with the perfect boundary pairing $H_2(L)\times H_3(L)\to\mathbb Q$, gives

\[
\ker\{H_3(L)\to H_3(M)\}=K^\perp.
\tag{9}
\]

This is the usual annihilator identity for the two boundary inclusion maps; it follows by dualizing the long exact sequence of $(M,L)$.

On a smoothing, Ehresmann triviality outside the singular neighborhoods identifies

\[
Y_t=M\cup_L\coprod_i F_i.
\]

By (5), the map $H_3(L)\to\bigoplus_iH_3(F_i)$ is an isomorphism. Mayer–Vietoris therefore says that the relations among the local vanishing three-cycles in $H_3(Y_t)$ are exactly $K^\perp$, up to the harmless nonzero coordinate normalizations just chosen.

Integrating the global holomorphic three-form over any relation gives zero. Hence the vector of its local vanishing periods lies in $(K^\perp)^\perp=K\otimes\mathbb C$. Every coordinate is nonzero by (6). Equation (8) now proves (1). Signs or nonzero rational factors coming from orientations and the chosen boundary generators only rescale the coefficients and do not change the full-support condition.

For a single divisor, independence of its ruling classes in $N_1(X)$ implies $\delta_1\neq0$ in rational homology, so $K=0$ and the contradiction is immediate. More generally, if any $\delta_i$ is outside the span of the others, its coefficient in every relation vanishes and that point cannot participate in a simultaneous full smoothing of this configuration.

## Hodge change

From (8), $\operatorname{rank}B=r$. Since $H_1(L,\mathbb Q)=0$ and (7) is injective, the two Mayer–Vietoris sequences give

\[
b_2(X)=b_2(M)+2k-k=b_2(M)+k,
\qquad
b_2(Y_t)=b_2(M)-r.
\]

Each removed neighborhood retracts onto $E_i$, with Euler characteristic four, and each inserted Milnor fiber has Euler characteristic zero. Thus

\[
e(Y_t)-e(X)=-4k.
\]

For smooth Calabi–Yau threefolds $b_2=h^{1,1}$ and $e=2(h^{1,1}-h^{2,1})$. These identities prove (2). Full support in (1) entails $r\leq k-1$, so any existing smoothing raises $h^{2,1}$ by at least one.

## Scope

The argument provides an obstruction and a conditional Hodge formula. It does not prove that every full-support ruling relation integrates to a global smoothing. The singularities here are not local complete intersections, so a theorem stated only for hypersurface or complete-intersection Calabi–Yau singularities cannot supply that missing direction without further work.

Davies' factoriality discussion in Theorem 4.2 assumes a particular global quotient construction. Its following remark explicitly leaves the general smoothable-single-hyperconifold factoriality question open there. The present proof uses the elementary local period and boundary duality calculation instead of extending that theorem beyond its stated hypotheses.
