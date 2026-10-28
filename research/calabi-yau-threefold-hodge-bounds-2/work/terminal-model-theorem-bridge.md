# Direct theorem applications on a terminal small ample model

Date: 2026-10-28. Starting state: `876fc24`. Status: exact applications of the primary Chang–Lopez theorem and a new corollary of [the singular-jet inequality](small-model-chern-bound.md), retaining that note's pending-review status. No additional external rank theorem is used here, and no absolute Hodge bound is proved.

Let $f:X\to Y$ be a projective small crepant resolution, where $X$ is a smooth strict projective Calabi–Yau threefold and $Y$ has isolated terminal Gorenstein singularities. The [small-map Hodge comparison](nef-model-hodge-transfer.md) identifies $H^k(X,\mathbf Q)$ with $IH^k(Y,\mathbf Q)$ as pure Hodge structures. In particular every bound for $h^{2,1}(X)$ below is a bound for $ih^{2,1}(Y)$.

## Cancellation of the exceptional Picard contribution

Let $A$ be very ample on $Y$. At each singular point $p$, let $n_p$ count the irreducible curves in its reduced exceptional fibre and let $\mu_p$ be the threefold Milnor number. Put

$$
d=A^3,\quad c=c_2(X)f^*A,\quad
N=\sum_p n_p,\quad M=\sum_p\mu_p,
$$

and let $r=\rho(X)-\rho(Y)$, where $\rho(Y)$ counts Cartier divisor classes. Numerically trivial line-bundle descent gives the usual relative Picard dimension, so $r$ is the dimension of the span of the exceptional curve classes. In particular $r\le N$. The [local cDV inequality](small-resolution-euler-charge.md) gives $\mu_p\ge n_p$, so $M\ge N$.

The singular-jet theorem gives $0\le c\le10d$ and the nonnegative correction

$$
Q(d,c)=20d(1-s)^2(1+2s),\qquad
s=\sqrt{1-\frac{c}{10d}}.
$$

Writing $k=N-r\ge0$ and $\delta=(M-N)/2\ge0$, the singular-jet estimate becomes

$$
\boxed{
h^{2,1}(X)\le\rho(Y)+3c-k-\delta-\frac{Q(d,c)}2
\le\rho(Y)+3c-\frac{Q(d,c)}2.
}
\tag{1}
$$

This follows by substituting $e(X)=2(\rho(X)-h^{2,1}(X))$ into $e(X)+6c\ge M+N+Q(d,c)$. The exceptional Picard rank is absorbed by the local correction. With an arbitrary ample Cartier $A_0$, the universal embedding multiple $16A_0$ gives the weaker but uniform coefficient $48c_2(X)f^*A_0$ in place of $3c$.

The correction in (1) absorbs the relative Picard rank, leaving the Cartier Picard number of $Y$. It does not bound that remaining term absolutely. In particular, the estimate is not a substitute for a Picard-number or minimum-volume bound.

## Earlier primary application

[Chang–Lopez, *A linear bound on the Euler number of threefolds of Calabi–Yau and of general type*, Manuscripta Mathematica 105 (2001), Theorem 1.1](https://www.researchgate.net/publication/226400252_A_linear_bound_on_the_Euler_number_of_threefolds_of_Calabi-Yau_and_of_general_type) already applies to $L=f^*A$ on the smooth source when $A$ embeds $Y$. Its general curve section is smooth, hence satisfies their ordinary-singularity condition, and a small map contracts no divisor to a point. For $N_A=h^0(X,L)-1\ge7$, their equation (1.1) and $N_A+1=(2d+c)/12$ give

$$
h^{2,1}(X)\le
\min\left\{6d+\frac52c+11,\frac{13}{2}d+\frac54c+32\right\}.
\tag{2}
$$

This is a direct application to a nef pullback, without extending a smooth theorem to a singular source. It retains volume dependence and is weaker than the new singular-jet result in the low-Chern residual regime. The author-uploaded text above contains the complete primary article; its published DOI is [10.1007/PL00005873](https://doi.org/10.1007/PL00005873).

The independent [conditional top-form Hodge bound](conditional-top-form-hodge-bound.md) uses a different October manuscript that is outside the adopted input authority. Its conclusion is kept separate from the direct applications in this note.
