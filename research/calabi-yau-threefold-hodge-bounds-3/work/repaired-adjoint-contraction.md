# Crepant contraction of the repaired adjoint pair

Date: 2026-11-01. Sixth-batch deduction from the actual [smooth-surface reflection construction](elliptic-surface-reflection.md). Status: new result, pending separate mathematical review. The construction below removes the crepant null geometry and bounds the remaining null configuration on the fixed surface. In the stated rational-exceptional scope, its middle intersection cohomology is independent of the number of reflection blowups. It does not recover a CY polarization.

## Actual pair

Retain the smooth projective threefold $T$, its effective smooth integral Cartier divisor $S\in|A|$, and the integral nef-big $A$ supplied by the reflection theorem. Put $L=K_T+A$. The known identities are

$$
\begin{gathered}
A^3=V-12,\qquad K_TA^2=4,\qquad K_T^2A=-1,\qquad K_T^3=0,\\
L\text{ nef-big},\qquad L^3=V-3,\qquad V>45.
\end{gathered}
\tag{1}
$$

On the unchanged smooth surface write

$$
K=K_S=L|_S,\qquad B=K_T|_S,\qquad R=A|_S=K-B,\qquad s=K^2=V-5>40.
$$

Here $K$ and $R$ are nef-big, and

$$
B^2=-1,\quad KB=3,\quad R^2=s-7,\quad KR=s-3.
\tag{2}
$$

## A genuine ambient crepant contraction

**Proposition.** The divisor $D=K_T+2A=L+A$ defines a projective birational morphism $f:T\to Y$ to a Gorenstein canonical threefold. There are Cartier divisors $H,L_Y$ such that

$$
A=f^*H,\qquad L=f^*L_Y,\qquad
K_T=f^*K_Y,\qquad L_Y=K_Y+H,
\tag{3}
$$

with $H$ nef-big, $L_Y$ nef-big, and $K_Y+2H$ ample. All intersection numbers in (1) are preserved after replacing $(T,A)$ by $(Y,H)$.

**Proof.** The nef-big Cartier divisor $D$ is semiample because $D-K_T=2A$ is nef-big. Since $D=L+A$ is a sum of nef divisors, every $f$-contracted curve has

$$
A C=L C=K_T C=0.
$$

In particular there is no $K_T$-negative ray in this contraction. Relative basepoint freeness over the birational base makes all sufficiently large multiples of each of $A,L$ relatively generated: they are relatively numerically trivial, as is $K_T$. The associated maps contract every connected fibre of $f$, and two consecutive generated multiples give Cartier descent. This proves the first two identities in (3). Their difference gives the Cartier canonical divisor $K_Y=L_Y-H$, with $K_T=f^*K_Y$. Hence $Y$ is Gorenstein canonical. The descended divisor $K_Y+2H$ is ample because it induces the contraction. Projection formula gives the intersection identities. $\square$

The section defining $S$ descends to a Cartier divisor $S_Y\in|H|$, with $S=f^*S_Y$. The restriction $f_S:S\to S_Y$ is crepant and contracts exactly those curves on which both $K$ and $R$ vanish, since

$$
D|_S=K+R.
$$

Thus $S_Y$ has Du Val singularities, and $R$ descends as a Cartier divisor. This removes the common $K$-null and $R$-null rational $(-2)$ configuration by an actual ambient morphism.

After this contraction, every $H$-null curve on $Y$ has strictly positive canonical degree:

$$
H\Gamma=0\quad\Longrightarrow\quad
K_Y\Gamma=(K_Y+2H)\Gamma>0.
\tag{4}
$$

This is the remaining direction in which a contraction would need an anti-canonical or boundary construction.

For the actual reflection inventory, let $E_0$ be the strict transform of the original elliptic ruled exceptional divisor and let $F_i$ be the new reflection exceptional divisors. The pullback identity for $L$ gives $L|_{F_i}\equiv0$, whereas $L^2E_0=2$. Hence

$$
D^2F_i=A^2F_i,\qquad D^2E_0\ge2.
$$

The contraction removes precisely the $A^2$-null primes among the $F_i$, while $E_0$ survives. Because the effective canonical divisor on the smooth source has integral positive coefficients and $K_TA^2=4$, at most four of its primes have positive $A^2$-degree. The target therefore has at most five canonical-support primes: at most four positive-degree primes, plus $E_0$ if it has zero $A^2$-degree. No unconditional four-prime claim is made.

## A bounded surface null inventory

The null locus of the nef-big $R$ consists of finitely many curves with negative definite intersection matrix. Let $Z$ be any connected reduced nonzero curve supported there and set

$$
k=KZ=BZ\ge0.
$$

Orthogonal projection to the plane spanned by $K,B$, followed by Hodge index, gives

$$
Z^2\le-\frac{s-7}{s+9}k^2.
\tag{5}
$$

Connectedness and reducedness imply $p_a(Z)\ge0$, hence adjunction gives $Z^2\ge-k-2$. If $k\ge3$, these inequalities imply

$$
s\le\frac{7k^2+9k+18}{k^2-k-2}\le27,
$$

contrary to $s>40$. Parity in the adjunction formula then leaves exactly the following possibilities:

| $KZ$ | $Z^2$ | $p_a(Z)$ |
| --- | --- | --- |
| $0$ | $-2$ | $0$ |
| $1$ | $-3$ | $0$ |
| $1$ | $-1$ | $1$ |
| $2$ | $-4$ | $0$ |

The table concerns complete connected reduced configurations, including their rational attachments, rather than only individual irreducible curves.

There is also a bound on how many positive-degree configurations occur. Let $Z_1,\ldots,Z_m$ be the distinct connected components of the entire $R$-null locus with $k_j=KZ_j>0$. They are disjoint. The vector

$$
K_\perp=K-\frac{KR}{R^2}R
$$

lies in the negative definite space $R^\perp$ and has square

$$
K_\perp^2=-\frac{s+9}{s-7}.
$$

Projection to the orthogonal span of the $Z_j$ therefore yields

$$
\boxed{\sum_j\frac{k_j^2}{-Z_j^2}\le\frac{s+9}{s-7}<\frac32.}
\tag{6}
$$

A rational degree-one component contributes $1/3$; an arithmetic-genus-one component or a rational degree-two component contributes $1$. Consequently

$$
\boxed{
m\le4,\qquad \sum_j k_j\le4,
\qquad\text{at most one connected null component has }p_a=1.
}
\tag{7}
$$

If $V>60$, the right side of (6) is less than $4/3$. Then $m\le3$, and a component contributing $1$ is the only positive-degree component.

Every other connected null component is a $K$-null rational $(-2)$ configuration, removed by the preceding crepant contraction. No bound is asserted for the number or length of those configurations. The remaining arithmetic-genus-one possibility retains a genuine degree-zero line-bundle and infinitesimal-neighborhood question; (7) does not prove semiampleness of $R$ or of $A$.

## Middle intersection cohomology in the rational-exceptional scope

For this paragraph impose the following geometric scope in addition to (1):

* The entire exceptional locus of $f$ is contained in the reflection exceptional surfaces $F_i$.
* Their normalizations and smooth resolutions are rational surfaces.
* The curve strata of their intersections and normalization conductors, and the strata needed to resolve their fibres over exceptional image points, have rational normalizations; the remaining strata are points.

These are the clean exceptional-geometry conditions obtained in the ample atomic smooth-surface sector when the original $M$-contraction is small and the fixed-surface root geometry controls all reflection intersections. They are not automatic for an arbitrary nef source polarization with additional null geometry.

**Proposition.** Under these conditions,

$$
\boxed{
IH^3(Y,\mathbf Q)\simeq H^3(T,\mathbf Q)
\simeq H^3(X,\mathbf Q)\oplus H^1(C,\mathbf Q)(-1)
}
\tag{8}
$$

as rational Hodge structures. In particular every rational reflection blowup disappears from this comparison.

**Proof.** Use the projective decomposition theorem for $f$, with its pure-Hodge refinement; see [de Cataldo–Migliorini, *Hodge-theoretic aspects of the Decomposition Theorem*](https://arxiv.org/abs/0710.2708). Away from the exceptional image the map is an isomorphism, so the difference between $H^3(T)$ and $IH^3(Y)$ consists of summands supported on curves or points.

At the generic point of a curve in the exceptional image, the transversal singularity of the Gorenstein canonical target is Du Val. The generic exceptional fibre therefore consists of rational ADE curves. Its degree-two local system is the permutation local system of these components, with a Tate twist. Each component cover is the Stein base of the corresponding rational exceptional surface over the image curve. Its normalization is $\mathbf P^1$. Intermediate extension under a finite map identifies its degree-one intersection cohomology with the degree-one cohomology of that normalized cover, which vanishes. Thus the curve-supported summands make no contribution to degree three.

A point-supported contribution in degree three is a pure weight-three subquotient of $H^3$ of the exceptional fibre. Under the stated geometric conditions, the fibres are assembled from rational surfaces and rational curves with rational intersection strata. Their mixed Hodge structures are Hodge–Tate, so no pure weight-three summand occurs. This removes the point-supported contribution as well, proving the first isomorphism.

The second is the ordinary smooth blowup formula. The initial blowup along the elliptic curve contributes $H^1(C)(-1)$. Every subsequent centre is a smooth rational curve and contributes no degree-three cohomology. $\square$

The decomposition-theorem isomorphism is a Hodge-structure comparison; no canonical direct-sum splitting is asserted. The surviving elliptic summand is consistent with the original elliptic ruled canonical surface not being contracted by $D$.

## Limit of trace-preserving recovery

For every $A$-null curve on the original smooth model,

$$
K_TC=L C\ge0.
$$

Hence an $A$-trivial ordinary $K$-MMP has no negative step. Adding a boundary linearly equivalent to a nonnegative multiple of $A$ does not change this sign on the $A$-null face.

More generally, any birational sequence on which the Cartier polarization has common pullback preserves its canonical intersection with the square of that polarization. The value in (1) is four. Such a sequence cannot end with numerically trivial canonical divisor, where that same intersection would be zero. Contracting zero-charge canonical components can simplify the inventory, but it cannot itself yield a CY model carrying this unchanged Cartier trace.

Thus (3) and (8) supply actual contraction and cohomological simplification. A CY recovery still requires a change of the Cartier trace or a different global operation.
