# Unramified normal closure and the conjugate intersection error

Date: 2026-10-23. Status: new mechanism and reduction. An unramified normal closure eliminates the conjugate intersection error even when exceptional coordinate images span the full projective space. The proof uses the common volume form on finite étale Calabi–Yau covers. The corresponding uniruled-quotient Hodge bound follows from the existing quotient theorem; the new contribution is the exact vanishing mechanism and the localization of the remaining obstruction to a nongalois projection with a divisorially ramified normal closure.

## Setting

Retain the rank-six projection setting of the [mixed-base linkage budget](minimum-selector-mixed-linkage-budget.md). In particular, $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is a free birational minimum movable-volume selector in the high-Chern range, and a general relation has three-dimensional image and generically lci curve base. Write

$$
K=\mathbf C(T),
\qquad F=\mathbf C(X),
\qquad e=[F:K]\le12,
\qquad d=H^3.
\tag{1}
$$

Let $\widehat K/K$ be the normal closure, with Galois group $G$, and put $n=[\widehat K:F]$. Let

$$
u:\widehat X\longrightarrow X
\tag{2}
$$

be the normalization of $X$ in $\widehat K$. This is a finite morphism, even though the coordinate map $X\dashrightarrow T$ may be rational.

On a smooth projective equivariant common resolution $Z$, the conjugate maps to $X$ give

$$
\pi_\sigma:Z\longrightarrow X,
\qquad A_\sigma=\pi_\sigma^*H,
\qquad A_\sigma\sim\widehat L+D_\sigma,
\qquad A_\sigma^3=nd,
\tag{3}
$$

as in the [conjugate-plane reduction](minimum-selector-conjugate-plane-reduction.md). Here $\widehat L$ is the common coordinate pullback and $D_\sigma$ is the effective coordinate-base divisor. The possible error in comparing conjugates is

$$
\mathcal E_{\tau\sigma}
=A_\tau^2A_\sigma-nd
=A_\tau^2D_\sigma\ge0.
\tag{4}
$$

Only components of $D_\sigma$ which dominate genuine source divisors under $\pi_\tau$ contribute to (4).

## Vanishing theorem

**Theorem.** Suppose $u$ is unramified at every codimension-one point of the smooth $X$. Then

$$
\boxed{\mathcal E_{\tau\sigma}=0,
\qquad D_\tau=D_\sigma
\quad\text{for every }\sigma,\tau.}
\tag{5}
$$

There is no hypothesis on the projective span of the exceptional coordinate images.

By [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB), the finite map $u$ is étale everywhere. Thus $\widehat X$ is smooth projective and

$$
K_{\widehat X}\simeq u^*K_X\simeq\mathcal O_{\widehat X}.
\tag{6}
$$

The same holds for every conjugate normalization model $\widehat X_\sigma\to X$, since the normal-closure field extensions are conjugate. Factor the maps in (3) as

$$
Z\xrightarrow{r_\sigma}\widehat X_\sigma\longrightarrow X,
\tag{7}
$$

where $r_\sigma$ is birational and the second map is finite étale.

Choose a nowhere-vanishing volume form on each $\widehat X_\sigma$. Their pullbacks to $Z$ are nonzero global sections of $K_Z$. Birational invariance and (6) give $h^0(Z,K_Z)=1$, so these pullbacks agree up to nonzero constants. Their effective zero divisors are exactly the relative canonical divisors $K_{Z/\widehat X_\sigma}$. It follows that

$$
K_{Z/\widehat X_\sigma}=K_{Z/\widehat X_\tau},
\qquad
\operatorname{Exc}(r_\sigma)=\operatorname{Exc}(r_\tau)
\text{ in codimension one}.
\tag{8}
$$

Every component of $D_\sigma$ maps to the coordinate base of $X$, which has codimension at least two. Since $\widehat X_\sigma\to X$ is finite, it is exceptional for $r_\sigma$. Equation (8) makes it exceptional for every $r_\tau$, and hence contracted to dimension at most one by every $\pi_\tau$. Therefore

$$
\boxed{A_\tau^2D_\sigma=0.}
\tag{9}
$$

Now $A_\tau^2A_\sigma=A_\tau^3=A_\sigma^3=nd$. Equality in the Khovanskii–Teissier inequality makes $A_\tau\equiv A_\sigma$. Their effective base divisors differ by an exceptional numerically trivial divisor for $r_\tau$. The negativity lemma applied to both signs gives $D_\tau=D_\sigma$, exactly as in the [previous equality argument](minimum-selector-conjugate-plane-reduction.md#equality-of-conjugate-coordinate-divisors). This proves (5).

The volume-form proof of (8) gives the required codimension-one invariance directly; it does not require constructing a regular finite-group action on a smooth Calabi–Yau model.

## Branch coefficient consequence

The common divisor in (5) is $G$-invariant. Galois transitivity over a prime $P$ of the normalized target therefore gives

$$
\boxed{q_i/\rho_i=q_j/\rho_j
\quad\text{for every pair of inverse divisors over }P,}
\tag{10}
$$

where $q_i$ is its coordinate-base coefficient, taken to be zero on a nonexceptional source branch, and $\rho_i$ is the generic ramification index. Indeed, on a normal-closure prime above the branch, both numerator and denominator are multiplied by the same intermediate ramification index, while $G$ preserves the resulting coefficient.

In particular, an exceptional surface image cannot have a genuine source-divisor branch above the same normalized target prime. For a mixed plane prime which has a curve-centered branch, the accepted bound $b_C\le44$ gives

$$
\boxed{\max_{i\mapsto P}q_i/\rho_i\le44.}
\tag{11}
$$

This conclusion now applies without the earlier sufficient restriction that every exceptional image span at most a projective $3$-space.

If $F/K$ itself is Galois, then $\widehat K=F$ and (2) is the identity, so the theorem applies automatically. In particular it applies to every projection of degree one or two. This is a new explanation for vanishing of the conjugate error in that case, rather than a new Hodge-boundedness theorem for Galois quotients.

## Integration with the uniruled quotient theorem

Suppose $T$ is uniruled and the hypothesis of the vanishing theorem holds. The normal-closure group acts by birational selfmaps on the smooth projective $K$-trivial $\widehat X$, and its invariant field is $K=\mathbf C(T)$.

If $\pi_1(X)$ is finite, then $\pi_1(\widehat X)$ is finite. Hence $h^1(\widehat X,\mathcal O_{\widehat X})=0$, and Serre duality with (6) also gives $h^2(\widehat X,\mathcal O_{\widehat X})=0$. Thus $\widehat X$ is strict. The existing [finite birational quotient theorem](birational-quotient-regularization.md#result) applies to $(\widehat X,G)$ because its quotient is birational to the uniruled $T$. It supplies a uniform Hodge bound for $\widehat X$.

Finite étale pullback $H^k(X,\mathbf Q)\to H^k(\widehat X,\mathbf Q)$ is split injective by trace divided by $n$, and respects Hodge types. The same uniform bound therefore holds for $X$. If $\pi_1(X)$ is infinite, the [existing infinite-fundamental-group reduction](geometric-reduction.md#infinite-fundamental-group) already gives its Hodge bound.

Thus the unramified-normal-closure case of an uniruled target is covered by existing quotient and fundamental-group results. The argument does not infer that a general rational finite-degree map is a quotient by a birational group on $X$ itself.

## Remaining obstruction

The still-uncontrolled conjugate-error case is now restricted to

$$
\boxed{e\ge3,
\qquad F/K\text{ nongalois},
\qquad\widehat X\to X\text{ divisorially ramified}.}
\tag{12}
$$

The last condition means ramification at a genuine prime divisor of the smooth $X$. If no such divisor existed, purity would make the cover étale and (5) would apply. This is a necessary obstruction, not a claim that ramification always creates positive conjugate error.

In the ramified case the conjugate normalization models no longer have trivial canonical bundle. The pulled-back source volume forms on $Z$ may span a space of dimension greater than one, so their zero divisors need not agree. The exact error remains

$$
\mathcal E_{\tau\sigma}
=A_\tau^2D_{\sigma,\tau}^{\mathrm{div}},
\tag{13}
$$

where the right side is supported over nonplane images spanning a projective $4$- or $5$-space. The established image-degree and charge bounds control $\widehat L^2D_{\sigma,\tau}^{\mathrm{div}}$, not the intersection with $A_\tau^2$. Finite normal-closure degree alone does not bound the divisor orders of ratios of the conjugate volume forms. A ramification estimate relating these two intersection products is still required for the general uniruled branch.
