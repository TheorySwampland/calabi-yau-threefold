# Conductor genus bound on the anti-divisor

Date: 2026-10-25. Status: new adjunction theorem and application, pending separate mathematical review. Every low-degree surface fibration on an actual even-cover anti-divisor component has fibre genus at most two. The conclusion allows nonnormal components, noncanonical singularities and multiplicities. It bounds the horizontal conductor contribution; vertical singularity configurations remain uncontrolled.

## Result

Let $U$ be the actual smooth strict Calabi–Yau even-scroll cover, with carried nef-big polarization $L$, and write its anti-invariant divisor as

\[
D=(z=0)=\sum_i m_iD_i\in|L|.
\tag{1}
\]

Use the notation and hypotheses of [the anti-divisor surface fibration theorem](even-cover-anti-divisor-surface-fibration.md), in particular $V\ge730$, $L^3=2V$ and $\sum_i m_i\le6$. For each $i$, let

\[
\rho_i:S_i\longrightarrow D_i^\nu\longrightarrow D_i
\]

be the minimal resolution of the normalization, and put $N_i=\rho_i^*(L|_{D_i})$. The low-degree family gives a morphism $p_i:S_i\to B_i$ with connected fibres already on this minimal resolution. For a general fibre $F_i$, put

\[
e_i=N_iF_i\in\{1,2,3\},\qquad g_i=g(F_i).
\]

There is an effective integral divisor $\Theta_i\ge0$ on $S_i$, consisting of the conductor strict transform and an exceptional contribution, such that

\[
\rho_i^*(D_i|_{D_i})=K_{S_i}+\Theta_i.
\tag{2}
\]

Consequently, for the effective divisor

\[
\Delta_i
=m_i\Theta_i+
\rho_i^*\!\left(\left.\sum_{j\ne i}m_jD_j\right|_{D_i}\right),
\tag{3}
\]

one has

\[
\boxed{N_i=m_iK_{S_i}+\Delta_i,\qquad
e_i=m_i(2g_i-2)+\Delta_iF_i.}
\tag{4}
\]

In particular $g_i\le2$, with the following possibilities:

| Fibre genus | Multiplicity | Horizontal boundary degree |
| --- | --- | --- |
| $0$ | $1\le m_i\le6$ | $\Delta_iF_i=2m_i+e_i\le15$ |
| $1$ | $1\le m_i\le6$ | $\Delta_iF_i=e_i\le3$ |
| $2$ | $m_i=1$, $e_i\in\{2,3\}$ | $\Delta_iF_i=e_i-2\le1$ |

Here horizontal boundary degree counts coefficients and covering degrees over $B_i$. It bounds neither the vertical part of $\Delta_i$ nor the number of its vertical components.

There is a further consequence in genus two:

\[
\boxed{|L|\text{ free and }g_i=2
\quad\Longrightarrow\quad
m_i=1,\ e_i=2,\ \Delta_iF_i=0.}
\tag{5}
\]

Thus every conductor, exceptional-discrepancy and other-component intersection contribution in (3) is vertical in this case. Without freeness, the alternative $g_i=2,e_i=3$ forces a horizontal fixed curve in the restricted system $|N_i|$.

If the whole anti-divisor $D$ is integral and normal and $|L|$ is free, genus two is excluded as well: its minimal resolution has a fibration over $\mathbf P^1$ with general fibre of genus zero or one. Canonical surface singularities were already excluded in the previous note; this additional restriction allows arbitrary normal singularities.

## Effective adjunction on a minimal resolution

The required surface statement holds for every integral effective Cartier divisor $P$ on a smooth threefold with trivial canonical bundle. No normality or singularity hypothesis on $P$ is required.

Adjunction makes $P$ Gorenstein, with $\omega_P\simeq\mathcal O_P(P)$. Let $\nu:\overline P\to P$ be its normalization. Finite duality gives, in codimension one,

\[
K_{\overline P}+C=\nu^*(P|_P),\qquad C\ge0,
\tag{6}
\]

where $C$ is the divisorial conductor, including its multiplicities. This use of the conductor is the normalization duality in [Kollár, *Duality and normalization*, §§48–50](https://arxiv.org/pdf/1811.00042#page=14). Neither $K_{\overline P}$ nor $C$ needs to be separately $\mathbf Q$-Cartier; the right-hand side is Cartier.

Let $\sigma:S\to\overline P$ be the minimal resolution, and write $\rho=\nu\circ\sigma$. With compatible choices of canonical divisors, one has

\[
K_S-\rho^*(P|_P)=-C'+A,
\tag{7}
\]

where $C'\ge0$ is the strict transform of $C$ and $A$ is an integral $\sigma$-exceptional divisor. We claim $A\le0$.

For each exceptional prime curve $E\subset S$, minimality excludes a smooth rational curve with $E^2=-1$. Since the exceptional intersection matrix is negative definite, adjunction gives

\[
K_SE=2p_a(E)-2-E^2\ge0.
\tag{8}
\]

Indeed, if $p_a(E)=0$, the curve is a smooth rational curve and $E^2\le-2$; if $p_a(E)\ge1$, the inequality follows from $E^2<0$. As $C'$ has no exceptional component, $C'E\ge0$. The pulled-back line bundle in (7) has degree zero on $E$, so

\[
AE=K_SE+C'E\ge0
\quad\text{for every exceptional prime }E.
\tag{9}
\]

An elementary negative-definiteness argument now proves $A\le0$. Otherwise write $A=A_+-A_-$ with nonzero effective $A_+$ and disjoint effective supports. Equation (9) gives $AA_+\ge0$, whereas

\[
AA_+=A_+^2-A_-A_+\le A_+^2<0,
\]

a contradiction. Thus $\Theta=C'-A$ is effective and (7) becomes

\[
\boxed{\rho^*(P|_P)=K_S+\Theta,\qquad\Theta\ge0.}
\tag{10}
\]

When $P$ is normal, $\Theta$ is exceptional. For a normal canonical surface it vanishes. The construction of $\Theta$ is on the minimal resolution: an arbitrary additional blowup can introduce a positive canonical discrepancy and should not be substituted into this statement.

## Application to the moving fibre

The low-degree family from the earlier theorem may be lifted directly to the minimal resolution $S_i$. Its numerical class $F_i$ is moving and satisfies

\[
0\le F_i^2\le\frac{(N_iF_i)^2}{N_i^2}<1.
\]

Hence $F_i^2=0$, and distinct general members are disjoint. They define a fibration on this surface without further blowup. The general fibre is smooth by generic smoothness.

Apply (10) with $P=D_i$. For $j\ne i$, the restriction $D_j|_{D_i}$ is an effective Cartier divisor: its defining section does not vanish identically on the integral surface $D_i$. Its pullback to $S_i$ remains effective. Pulling back the equality $L\sim\sum_jm_jD_j$ therefore gives (2)–(3) and the first identity in (4).

A general fibre is not a component of $\Delta_i$, so $\Delta_iF_i\ge0$. Adjunction gives $K_{S_i}F_i=2g_i-2$. Substitution proves the second identity in (4), and $e_i\le3$ gives the displayed table. In particular, genus at least three would require $e_i\ge4m_i\ge4$, which is impossible.

If $g_i=2$ and $e_i=3$, the table gives $m_i=1$ and $\Delta_iF_i=1$. Thus the horizontal part of $\Delta_i$ is one section $\Gamma$ of $p_i$, with coefficient one. On a general fibre,

\[
N_i|_{F_i}\simeq K_{F_i}(p),\qquad p=\Gamma\cap F_i.
\tag{11}
\]

For a genus-two curve, Riemann–Roch gives

\[
h^0(K_{F_i}(p))=2=h^0(K_{F_i}).
\]

The natural inclusion of these section spaces therefore identifies them, and every section of $K_{F_i}(p)$ vanishes at $p$. It follows that every global section of $N_i$ vanishes along $\Gamma$. This is a horizontal fixed curve of the restricted complete system. If $|L|$ is free, its pullback $N_i$ is free, giving a contradiction. Hence (5) follows.

## Normal anti-divisor in the free case

Assume that the whole divisor $D$ is integral and normal and that $|L|$ is free. Let $\rho:S\to D$ be its minimal resolution and set $N=\rho^*(L|_D)$. The fixed curve $C^{\dagger}\simeq\mathbf P^1$ lies in $D$ because its defining section is anti-invariant. The normalization of its strict transform $\widetilde C\subset S$ is $\mathbf P^1$, and the cover construction gives

\[
N\widetilde C=L C^{\dagger}=a=4(r-1)>3.
\tag{12}
\]

The curve $\widetilde C$ cannot be vertical for the fibration $p:S\to B$. Every irreducible component $G$ of a fibre satisfies $NG\le NF=e\le3$, since $N$ is nef and a whole fibre is an effective sum containing $G$. Thus $\mathbf P^1\to B$ is nonconstant and $B\simeq\mathbf P^1$.

Suppose the general fibre has genus two. By (5), $e=2$ and the adjunction divisor $\Theta$ is vertical, so $N|_F\simeq K_F$. Normality and the divisor exact sequence on $U$ give

\[
h^0(S,N)=h^0(D,K_D)=r,\qquad N^2=2V.
\tag{13}
\]

Indeed $\rho_*\mathcal O_S=\mathcal O_D$, while $K_D=L|_D$ and the restriction map $H^0(U,L)\to H^0(D,K_D)$ has one-dimensional kernel and is surjective because $H^1(U,\mathcal O_U)=0$.

Now $\mathcal E=p_*N$ is a rank-two vector bundle on $\mathbf P^1$. Freeness of $N$ forces both summands in its splitting to have nonnegative degree: otherwise all restrictions of global sections to a general fibre would lie in one canonical differential and have a common zero. Thus $\mathcal E$ is globally generated, $\deg\mathcal E=r-2$, and relative evaluation gives a morphism $S\to\mathbf P(\mathcal E)$ of generic degree two with $N$ the pullback of the tautological bundle. Therefore

\[
2V=N^2=2\deg\mathcal E=2(r-2).
\tag{14}
\]

This contradicts $r-2\le V/3$. Hence genus two is impossible in this normal free case, leaving only genus zero or one over $\mathbf P^1$. No bound on the singularities of $D$ follows merely from the type of this fibration.

## Relation to the carried Chern budget

Assume the Chern functional is nonnegative on the pseudoeffective divisor cone of this carried model. The [corrected negative-prime degree theorem](small-polarization-negative-prime-degree-bound.md) supplies this conclusion when $V>8751$ and its endpoint condition covers every negative-Chern prime; the threshold alone no longer supplies it for an arbitrary vertically nonnormal endpoint. Under the stated nonnegativity assumption,

\[
0\le c_2(U)D_i\le36,\qquad
\sum_i m_i c_2(U)D_i=c_2(U)L\le36.
\tag{15}
\]

The genus and horizontal-boundary bounds hold without this extra Chern nonnegativity assumption or volume threshold. Equation (15) can be imposed when that assumption is available, but it does not bound the vertical part of $\Theta_i$ or $\Delta_i$. In particular, no estimate of a local geometric genus or singularity contribution is inferred from the formal adjunction identity alone.

The previous unrestricted fibre-genus uncertainty is therefore reduced to genus zero, one or two, with the explicit conductor budget in the table. A contradiction for all anti-divisors still requires control of vertical singularity configurations, a global extension of one of these surface fibrations, or another geometric input. No base-point-freeness statement is proved, and a possible finite base locus is not removed; (5) and the normal-surface corollary retain their freeness hypothesis. Neither an actual minimum for $L$ nor Chern nonnegativity on a different flop model is assumed here.

The [vertical conductor descent theorem](vertical-conductor-pencil-descent.md) now closes the whole integral anti-divisor case with genus-two fibres of degree two: its boundary is vertical, Hodge index controls the remaining resolution exceptions, and $H^1(\mathcal O_D)=0$ descends the pencil through the full conductor scheme. Separately, [atomic eigenquadric lifting](atomic-eigenquadric-lifting.md) excludes a normal anti-divisor without freeness and forces at least $\lceil(r-8)/2\rceil$ extra normalization sections when an integral nonnormal anti-divisor has a rational fibration base. The rational-base qualification is essential in that last bound. Genus-two degree three, lower-genus fibres, and reducible or nonreduced supports remain.

The later [fibre-parity theorem](anti-divisor-fibre-parity.md) forces degree two for every integral anti-divisor ruling, so the genus-two sector is now entirely closed by vertical conductor descent. In genus zero or one, [fixed-curve normality](lower-genus-fixed-curve-normality.md) makes the divisor regular generically along the fixed rational curve and forces the ruling base to be $\mathbf P^1$. The [quotient-polarization identity](anti-divisor-quotient-polarization-bound.md) then excludes the integral genus-one sector. Thus an integral residual anti-divisor has rational fibres of degree two and at least $V-1$ extra normalization sections, using Riemann–Roch and that quotient identity. When every component has a lower-genus ruling, the same quotient identity gives generic regularity along the fixed curve even for mixed multiplicities, and the subsequent component count is at most five with multiplicity; mixtures containing a genus-two component and global mixed-support exclusion remain open.
