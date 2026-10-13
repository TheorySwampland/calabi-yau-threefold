# Quadratic Milnor bound from restricted root

Status: complete derivation, pending independent review. Batch 23, 2026-10-14. This strengthens [cdv-small-transition-loss.md](cdv-small-transition-loss.md): its quadratic cA estimate extends to every isolated cDV singularity admitting a smooth small resolution. The proof uses actual local deformations of flopping contractions, while making no assertion that these deformations globalize on a compact Calabi–Yau threefold.

## Result

Let $(Y,p)$ be an isolated cDV threefold singularity with a smooth small resolution. Let $n$ be the number of irreducible exceptional curves and $\mu$ its Milnor number. Then

\[
\boxed{\mu\ge n^2.}
\tag{1}
\]

Equivalently, the number $N$ of nodes produced by a generic local deformation of the contraction satisfies

\[
\boxed{N=\frac{\mu+n}{2}\ge\frac{n(n+1)}2.}
\tag{2}
\]

The only such germs with $\mu<3n$ are

* an ordinary double point, with $(n,\mu)=(1,1)$;
* the suspension $uv-f(z,t)=0$ of an ordinary plane triple point, with $(n,\mu)=(2,4)$.

Consequently, for an actual projective small transition $X\to Y\rightsquigarrow X'$ of smooth strict Calabi–Yau threefolds, put

\[
r=\rho(X)-\rho(X'),\qquad n=\sum_{p\in\operatorname{Sing}Y}n_p,
\qquad S=h^{1,1}+h^{2,1}.
\]

Let $q$ count the singularities of the two displayed types, and let $P_0$ consist of the remaining singularities. Then

\[
\boxed{
S(X)-S(X')
=q-2(n-r)-\sum_{p\in P_0}\frac{\mu_p-3n_p}{2}
\le q-2(n-r).
}
\tag{3}
\]

Every term in the final sum is a nonnegative integer. Thus every actual small transition avoiding those two local types has nondecreasing Hodge sum, without restrictions on its global projective realization or exceptional relation space. In particular, every actual transition whose exceptional fibers all have at least three components has nondecreasing Hodge sum.

For a target with a single singular point, positive loss is possible only for an ordinary-triple suspension with $n=r=2$, when the loss equals one. No compact realization of that numerical case is asserted here.

## Primary deformation input

The general elephant of a smooth threefold flopping germ gives a connected ADE Dynkin diagram $\Gamma$, together with a subset $I$ of vertices contracted in the partial surface resolution. The complementary set $J=\Gamma\setminus I$ indexes the exceptional curves of the threefold; hence $|J|=n$. A restricted positive root is the nonzero projection of a positive ADE root to its coefficients at the vertices in $J$.

[Nabijou–Wemyss, *GV and GW invariants via the enhanced movable cone*, §1.1, §2.1, Lemma 2.9 and Corollary 2.10](https://arxiv.org/pdf/2109.13289#page=13), applies to any smooth threefold flopping germ over an isolated cDV point. It constructs a generic local perturbation with disjoint isolated $(-1,-1)$-curves. Every restricted positive root occurs as the class of at least one such curve. The perturbation is transverse to the discriminant and avoids its codimension-two strata; its curve-producing intersections stay away from the boundary of the parameter disk. Its construction deforms the contraction itself through the simultaneous partial resolution.

These statements supply an actual local geometric count. Positivity of a formal root vector alone would not suffice.

## Path-root count

For each unordered pair of vertices $a,b\in J$, allowing $a=b$, let $P_{ab}$ be the unique path in the Dynkin tree between them. Define

\[
\alpha_{ab}=\sum_{v\in P_{ab}}\alpha_v,
\]

where $\alpha_v$ denotes the corresponding simple root. This is a positive root. One direct proof starts with the simple root at one endpoint and adds vertices successively along the path: reflection in the next vertex adds that simple root, since its pairing with the previously constructed path root is $-1$. The absence of additional edges follows from the tree property.

Let $\beta_{ab}$ be its projection onto the marked coordinates $J$. It is the $0/1$ vector supported on $J\cap P_{ab}$, and it is nonzero. These vectors are pairwise distinct. Indeed the convex hull in $\Gamma$ of the support of $\beta_{ab}$ is exactly $P_{ab}$, because the support includes both endpoints. The endpoints of this path recover the unordered pair $\{a,b\}$; a singleton support recovers $a=b$.

There are therefore at least

\[
\#\{\beta_{ab}:a,b\in J\}=n+\binom n2=\frac{n(n+1)}2
\tag{4}
\]

distinct restricted positive roots. The deformation theorem supplies at least one distinct curve for each class, so its total curve count $N$ obeys the inequality in (2). Other restricted roots and higher local intersection multiplicities can increase $N$.

## Local Euler identity

For completeness, the conversion from the actual local curve count to the Milnor number is a topological calculation.

Choose a compact resolved Milnor neighborhood $U$ of the exceptional fiber. It retracts onto a configuration with the homology of a wedge of $n$ two-spheres, so

\[
e(U)=n+1.
\]

Choose the perturbation sufficiently small. Smoothness of the central resolved neighborhood and transversality at its boundary give a smooth compact family with boundary. Ehresmann’s theorem identifies its nearby resolved neighborhoods topologically with $U$. The boundary control in the deformation construction ensures that none of the $N$ exceptional curves leaves this neighborhood.

Contract the $N$ disjoint $(-1,-1)$-curves in the deformed contraction. Its target is a deformation of the original hypersurface germ with precisely these $N$ nodes in the neighborhood. The intersections with the other surface discriminant give smooth threefold points because they are transverse. Now take a further sufficiently small smoothing in the local hypersurface deformation space. The resulting smooth neighborhood has the topology of the original Milnor fiber, whose Euler characteristic is $1-\mu$.

Replacing the small resolution of one node by its smoothing changes the Euler characteristic by $2$: the exceptional $\mathbf P^1$ has Euler characteristic $2$, while the node’s Milnor fiber retracts onto $S^3$ and has Euler characteristic $0$. The boundary is common. Hence

\[
(n+1)-(1-\mu)=2N,
\qquad\mu+n=2N.
\tag{5}
\]

Combining (4) and (5) proves $\mu\ge n^2$. This argument requires only the local deformation guaranteed by the cited theorem. It does not replace a compact transition by a purported global nodal one.

## Classification of positive local loss

The local quantity contributing to the Hodge-sum loss after allowing for global relations is

\[
\lambda_p:=\frac{3n_p-\mu_p}{2}.
\tag{6}
\]

The parity $\mu_p-n_p\in2\mathbf Z$ was proved from the skew intersection form of the Milnor fiber in [cdv-small-transition-loss.md](cdv-small-transition-loss.md). Thus $\lambda_p$ is an integer.

For $n\ge3$, (1) gives $\mu\ge n^2\ge3n$, so $\lambda_p\le0$. For $n=1$, positivity of $\lambda_p$ requires $\mu=1$, which characterizes a node. This also follows directly from the Jacobian algebra and the holomorphic Morse lemma.

For $n=2$, (1) and parity say that $\lambda_p>0$ requires $\mu=4$. This forces the local hypersurface equation to have Hessian rank at least two. Here is an elementary verification avoiding a classification list of low Milnor number singularities. If the Hessian rank were at most one, the holomorphic splitting lemma would leave a residual function $g$ of $k\ge3$ variables whose Taylor expansion starts in degree at least three. Its Jacobian ideal has no term of degree below two, and its image in degree two has dimension at most $k$. Consequently

\[
\begin{aligned}
\mu(g)
&\ge\dim\frac{\mathbf C\{x_1,\ldots,x_k\}}
{(\partial g)+\mathfrak m^3}\\
&\ge1+k+\binom{k+1}{2}-k\\
&=1+\binom{k+1}{2}\ge7,
\end{aligned}
\]

contradicting $\mu=4$. Splitting off a nondegenerate quadratic form preserves the Milnor number, so the argument applies to the original equation.

Hessian rank at least two puts the equation in cA form $uv-f(z,t)$. The plane-link Wang sequence and the monodromy-compatible Sebastiani–Thom theorem give $n=b(f)-1$, as proved in the linked note. Thus here $b(f)=3$. The product formula

\[
\mu(f)+b(f)-1
=\sum_i\mu(f_i)+2\sum_{i<j}I(f_i,f_j)
\]

has minimum $4$ for three branches, attained exactly when the branches are smooth with pairwise distinct tangent directions. This is precisely an ordinary plane triple point. A primary proof of the product formula is [Cassou-Noguès–Płoski, Property 2.4(ii)](https://arxiv.org/pdf/1207.1600#page=4).

Both exceptional local types have $\lambda_p=1$. Every other type has $\lambda_p\le0$. This proves the asserted classification.

## Global consequence

For an actual small transition, the topological formula is

\[
h^{2,1}(X')-h^{2,1}(X)
=\frac{n+\sum_p\mu_p}{2}-r,
\]

with $r$ the rank of the exceptional curve classes. See [Rossi, *Homological type of geometric transitions*, Theorem 4.3](https://arxiv.org/pdf/1001.0457#page=14). Therefore

\[
\begin{aligned}
S(X)-S(X')
&=2r-\frac{n+\sum_p\mu_p}{2}\\
&=-2(n-r)+\sum_p\lambda_p.
\end{aligned}
\tag{7}
\]

The local classification immediately gives (3). It also gives the following useful consequences.

* Each singular point contributes at most one before the deduction for relations. In particular, $S(X)-S(X')\le\#\operatorname{Sing}Y-2(n-r)$.
* The sharper bound is $S(X)-S(X')\le-2(n-r)+\sum_p n_p(3-n_p)/2$. Thus fibers with at least four components impose a strictly negative local contribution.
* If there are neither nodes nor ordinary-triple suspensions, then $S(X')\ge S(X)$; the inequality is strict whenever $n>r$ or any $\mu_p>3n_p$.
* With one singular point, positive loss must come from one of the two exceptional types. A lone node cannot have an actual projective Calabi–Yau smoothing because its exceptional class is nonzero and has no full-support relation. The remaining possibility is $n=r=2$, $\mu=4$, with loss one.

For arbitrary forward chains, [cdv-small-transition-loss.md](cdv-small-transition-loss.md) already proves the stronger cumulative control by initial Picard number:

\[
\sum_j\max\{S(X_{j-1})-S(X_j),0\}
\le\max\{\rho(X_0)-2,0\}.
\]

The present local theorem identifies the only singularities that can spend this finite loss budget. It does not bound how many such points can occur across sources of unbounded Picard number, and does not construct an unbounded family of projective circuits.
