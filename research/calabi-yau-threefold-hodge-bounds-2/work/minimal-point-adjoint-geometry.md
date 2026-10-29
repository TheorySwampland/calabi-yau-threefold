# Exact adjoint repair on a point presentation

Date: 2026-10-28. Assigned baseline: f74f431. Status: one actual ring-preserving contraction and a scoped comparison of the two attained adjoint minima; pending separate mathematical review. Equality of the minima is proved only when the new minimum has the stated point presentation.

## Result

Let $X_0$ be a smooth strict projective Calabi–Yau threefold, and let

$$
\pi:T=\operatorname{Bl}_{\{p_1,\ldots,p_N\}}X_0\longrightarrow X_0
$$

be the simultaneous blowup of distinct points. Suppose an integral nef-big divisor has the form

$$
M=\pi^*H-\sum_i s_iE_i,
\qquad s_i\in\mathbf Z_{\ge0}.
\tag{1}
$$

Every integral nef-big divisor on this blowup has this form, with nef-big source trace $H$; the nonnegative weights follow by testing lines in the exceptional planes. Put $D=K_T^\Omega+M$, which is big but need not be nef.

**Lemma.** Contract exactly the exceptional planes whose weights satisfy $s_i\le2$, obtaining $f:T\to T_0$. On $T_0$ there are actual integral nef-big divisors

$$
\boxed{
M_0=\pi_0^*H-\sum_{s_i\ge3}s_iE_i^0,
\qquad
L_0=M_0+K_{T_0}^\Omega
=\pi_0^*H-\sum_{s_i\ge3}(s_i-2)E_i^0.
}
\tag{2}
$$

Moreover their complete section rings satisfy

$$
\boxed{
R(T,K_T+M)=R(T_0,L_0),
\qquad
\operatorname{vol}_T(K_T+M)=L_0^3\in\mathbf Z_{>0}.
}
\tag{3}
$$

Thus every polarized-adjoint volume arising from this point presentation is an actual objective for the older admissible minimum, with no index or volume increase.

In particular, if a pair attaining the [new minimum](adjoint-endpoint-generation.md)

$$
\beta(X)=\min\operatorname{vol}(K_T+M)
$$

has presentation (1) over a smooth Calabi–Yau model birational to $X$, then

$$
\boxed{\beta(X)=\mu_{\rm adj}(X).}
\tag{4}
$$

No assertion is made that every $\beta$-minimizer has this presentation, or that an arbitrary $\mu_{\rm adj}$-minimizing point presentation also minimizes $\beta$ globally.

## Both nef-big conditions are actual

First, the source trace $H$ is nef. For any source curve, its strict transform has nonnegative $M$-degree, and forgetting its nonnegative point multiplicity conditions only increases that degree. The cube identity

$$
H^3=M^3+\sum_i s_i^3>0
$$

makes $H$ big.

Forgetting the low-weight centres similarly preserves nefness of $M_0$. More explicitly, on $T$ the pullback $f^*M_0-M$ is effective exceptional. A curve outside those exceptional planes therefore has nonnegative $f^*M_0$-degree, while a curve in a discarded plane has degree zero. The restrictions on retained planes keep their positive degrees $s_i$. Also

$$
\boxed{M_0^3=M^3+\sum_{s_i\le2}s_i^3>0.}
\tag{5}
$$

Thus $M_0$ is nef-big. On a curve outside the retained exceptional planes, $L_0=M_0+2\sum E_i^0$ has nonnegative degree. On a retained plane,

$$
L_0|_{E_i^0}=\mathcal O_{\mathbf P^2}(s_i-2)
$$

has positive degree. Hence $L_0$ is nef, and its effective difference from the big divisor $M_0$ makes it big. This proves both conditions required by $\mu_{\rm adj}$ on the new smooth model.

## Equality of the complete adjoint rings

The canonical point discrepancy is two, so the exact divisor identity is

$$
\boxed{
K_T^\Omega+M
=f^*L_0+\sum_{s_i\le2}(2-s_i)E_i.
}
\tag{6}
$$

The correction is effective and $f$-exceptional. For every $m\ge0$,

$$
f_*\mathcal O_T\left(m\sum_{s_i\le2}(2-s_i)E_i\right)
=\mathcal O_{T_0}.
\tag{7}
$$

Indeed a rational function allowed poles only along these exceptional planes has no pole along a prime divisor downstairs. Normality extends it across the finitely many omitted points. Projection formula applied to (6) gives equality of every degree-$m$ section space, compatible with multiplication. This proves the ring equality in (3), not only equality of leading numerical terms. Since $L_0$ is nef-big, its volume is its integral cube.

## The comparison of the minima

For arbitrary sources the accepted relation is only $\beta\le\mu_{\rm adj}$. If (1) attains $\beta$, equation (3) supplies an actual admissible pair of the same objective. Therefore

$$
\mu_{\rm adj}(X)\le L_0^3
=\beta(X)\le\mu_{\rm adj}(X),
$$

proving (4).

One can also restrict both definitions to simultaneous distinct-point blowups of smooth Calabi–Yau models. Their sets of objective values agree: every polarized-adjoint point value is converted by (2)–(3), and every admissible point pair is already a polarized-adjoint pair with nef part $L-K$. This restricted set consists of positive integers. A nonintegral global value of $\beta$, if one occurs, therefore cannot be attained by a presentation (1).

Under the additional actual small terminal Gorenstein ample presentation for $H$ required by [the direct disjoint-centre Hodge theorem](direct-hodge-production.md#result-and-actual-model), the produced point pair gives the explicit consequence

$$
\boxed{
h^{1,1}(X_0)+h^{2,1}(X_0)
\le3\,625\,470\,240\,\beta(X_0)+57\,022-2N_{\ge3},
}
\tag{8}
$$

when (1) attains $\beta$. Here $N_{\ge3}$ counts the retained centres. The cited theorem's ample-model hypothesis is retained; it is not supplied for every trace by this contraction.

## What happens to the secondary normalization

Let $a=M^3$, and let $N_1,N_2$ count the discarded weights one and two. Equation (5) reads

$$
\boxed{M_0^3=a+N_1+8N_2.}
\tag{9}
$$

The new admissible model has the same primary polarized-adjoint value, but generally does not minimize the secondary nef cube. Its exact objective is

$$
\boxed{
\operatorname{vol}(K_T+M)
=a+N_1+8N_2
+\sum_{s_i\ge3}\bigl(s_i^3-(s_i-2)^3\bigr).
}
\tag{10}
$$

Consequently a small value of the secondary $a$ does not bound the repaired objective: both the discarded low-weight count and the retained canonical gap remain. No numerical charge inequality from a nef adjoint was applied to the original possibly non-nef $K_T+M$; those inequalities become available only after the actual repair (2).

The operation resolves the adjoint-nef endpoint question for the stated point presentation and proves the scoped equality (4). It does not prove point presentation of the global $\beta$-minimum, control the residual canonical contribution in (10), or yield an absolute Hodge bound.
