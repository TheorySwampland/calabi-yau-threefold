# Discrepancy and purity for a nonuniruled lower field

Date: 2026-10-28. Status: new valuation comparison with complete argument below, pending separate mathematical review. This records the established part of the low-degree nonuniruled-field investigation at the requested quota pause. It supplies no new uniform Hodge bound.

## Setting

Let $X$ be a smooth connected complex projective variety with $K_X\simeq\mathcal O_X$, put $F=\mathbf C(X)$, and let $R\subset F$ have finite degree $e$. Assume that $R$ has a normal projective canonical model $Q$ with torsion canonical divisor. Here “model” means a projective model of the field, not a canonical model of a big canonical divisor. Let

$$
\pi:Z=\operatorname{Norm}_F(Q)\longrightarrow Q.
$$

The [jet-adjoint construction](jet-adjoint-section-field.md) gives actual lower fields of degree at most nine and leaves a possible nonuniruled degree-two-through-four branch. In the positive-geometric-genus canonical-image case, the separate form-descent argument identifies a $K$-trivial minimal target. The result here starts with that target hypothesis; it does not infer quasi-étaleness from form descent.

## Exact valuation comparison

For every primitive divisorial valuation $v$ of $F$, let $u$ be its primitive restriction to $R$ and let $r=r(v/u)$. Then

$$
\boxed{A_X(v)=rA_Q(u).}
\tag{1}
$$

To prove this, choose a positive integer $m$ with $mK_Q\sim0$ and a nonvanishing rational $m$-pluriform $\eta$ realizing this trivialization. Since $Q$ is canonical, $\eta$ pulls back regularly to a resolution. On a common smooth graph model of the finite field map, its pullback is a regular $m$-pluriform. The space of such pluriforms is one-dimensional because the graph model is birational to $X$. Thus the pullback is a nonzero scalar multiple of $\Omega_X^m$, where $\Omega_X$ is a nowhere-zero volume form on $X$.

On models representing $u$ and $v$, the characteristic-zero ramification formula gives

$$
\frac1m\operatorname{ord}_v(\pi^*\eta)
=r\bigl(A_Q(u)-1\bigr)+(r-1)
=rA_Q(u)-1.
$$

The order of $\Omega_X$ at $v$ is $A_X(v)-1$. Equality of the pluriforms proves (1). The formula includes valuations exceptional over either original model.

## The normalization gate

If $u$ is represented by a prime divisor of $Q$, then $A_Q(u)=1$, so (1) becomes

$$
A_X(v)=r(v/u).
\tag{2}
$$

Smoothness of $X$ implies that a divisorial valuation has log discrepancy one exactly when it is represented by a prime divisor on $X$. Consequently,

$$
\boxed{\pi\text{ is quasi-étale}
\quad\Longleftrightarrow\quad
\text{every prime divisor of }Z\text{ is represented on }X.}
\tag{3}
$$

Thus absence of primes extracted over $X$ is the precise normalization gate. A ramified prime of $Z\to Q$ is necessarily extracted over $X$; the existence of a descended volume form does not exclude it.

Under (3), $Z$ is canonical. Indeed, the quasi-étale finite discrepancy formula gives $A_Z(w)=r(w/u)A_Q(u)\ge1$ for every divisorial valuation over $Z$. Moreover, the rational form $\Omega_X$ has order zero at every prime of $Z$ by (2). It therefore defines the zero canonical Weil divisor on $Z$, so $K_Z$ is Cartier and linearly trivial. Taking the norm of the trivialization also gives $eK_Q\sim0$; hence the order of $K_Q$ divides $e$.

## A separate contraction gate

Let $v$ be represented by a prime divisor on $X$. Equation (1) and canonicality of $Q$ imply

$$
1=rA_Q(u),\qquad r=1,\qquad A_Q(u)=1.
\tag{4}
$$

If its center on $Q$ has codimension at least two, $u$ is therefore a crepant exceptional valuation. In particular, a terminal target $Q$ excludes such a contraction. This statement concerns primes represented on $X$; it does not exclude the opposite phenomenon in (3), namely primes of $Z$ extracted over $X$.

If both gates hold, the birational identification $X\dashrightarrow Z$ is small: the two models represent the same divisorial valuations. A terminal $Q$ together with (3) is a sufficient condition for this conclusion.

## The normal closure and purity

Let $L/R$ be the normal closure of $F/R$. If (3) holds, the normalization of $Q$ in $L$ is again quasi-étale over $Q$: at every prime of $Q$, all intermediate ramification indices are one, so the inertia permutation in the normal closure is trivial. The same finite discrepancy formula makes that normalization canonical.

This alone does not prove that the normalization of the original smooth $X$ in $L$ is étale. A prime of $X$ contracted on $Z$ is absent from the preceding codimension-one check. Under the additional smallness gate, every prime of $X$ is represented on $Z$, so the extension $L/F$ is unramified at all these primes. Purity over smooth $X$ then gives

$$
\boxed{\operatorname{Norm}_L(X)\longrightarrow X\text{ is finite étale}.}
\tag{5}
$$

For example, when $X$ is simply connected, (5) forces $L=F$, so the original extension $F/R$ is Galois. This conclusion requires the two gates, not only the descended volume form.

## Remaining gap

The actual low-degree canonical-image field is not shown here to satisfy (3). Even when it does, purity over the original smooth source retains the contraction/smallness condition. No source-Hodge bound follows merely from the existence of a nonuniruled lower field of degree two through four. Transfer through a volume-preserving quotient and production of a useful integral divisor on a different Calabi–Yau field were not completed in this branch before the pause.
