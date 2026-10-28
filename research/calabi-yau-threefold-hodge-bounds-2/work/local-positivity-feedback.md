# Point packing and Chern feedback

Date: 2026-10-28. Status: exact bundle and intersection deductions continuing commit `7e68658`, pending separate mathematical review. The calculation tests a proposed feedback from the new minimum-selector point packing. It supplies an actual semiample adjoint on the blowup, but no smaller integral movable class on the Calabi–Yau source and no new absolute Hodge bound.

The new full-kernel Chern estimate is recorded separately in [normal-selector-feedback.md](normal-selector-feedback.md). It leaves only a possible escaping regime with $c_2(X)H/H^3\to0$. The point-blowup calculations below neither duplicate that estimate nor convert its sublinearity into an absolute bound.

## The actual point blowup

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be integral nef and big, and put

$$
V=H^3,\qquad c=c_2(X)H,\qquad e=\int_Xc_3(X).
$$

Blow up $N$ distinct smooth points:

$$
a:Y\longrightarrow X,\qquad E=\sum_{i=1}^N E_i,
\qquad E_i\simeq\mathbf P^2.
$$

The exceptional planes are disjoint, $E_i|_{E_i}=\mathcal O_{\mathbf P^2}(-1)$, and

$$
K_Y=2E,\qquad E_i^3=1,\qquad
(a^*H)^2E_i=a^*HE_i^2=0.
\tag{1}
$$

Suppose the published multipoint positivity input used in [minimum-degree-production.md](minimum-degree-production.md#producing-the-nef-comparison-class) supplies

$$
Q_t=a^*H-tE\quad\text{nef and big},\qquad t\in\mathbf Q_{>0}.
$$

Then

$$
\boxed{Q_t^3=V-Nt^3,\qquad a_*Q_t=H.}
\tag{2}
$$

The strict inequality in the first formula is on the blowup. The exceptional restrictions have positive degree $t$, so $Q_t$ does not descend to a line bundle on $X$.

## A semiample adjoint still has the original trace

Assume $t\ge2$ is integral and define

$$
A=K_Y+Q_t=a^*H-(t-2)E.
\tag{3}
$$

This is nef, because

$$
A=\frac{t-2}{t}Q_t+\frac2t a^*H.
$$

It is big, and $A-K_Y=Q_t$ is nef and big. The ordinary basepoint-free theorem therefore makes $A$ semiample. Thus the available positivity does produce an actual adjoint morphism, with

$$
\boxed{A^3=V-N(t-2)^3.}
\tag{4}
$$

In the existing packing regime $t\asymp V^{1/4}$, $N\asymp V^{1/4}$ and $Q_t^3=O(V^{3/4})$, equation (4) is also $O(V^{3/4})$, since

$$
A^3-Q_t^3=N(6t^2-12t+8)=O(V^{3/4}).
$$

Nevertheless, the canonical program has the explicit blowdown $a:Y\to X$, and its divisor trace is $a_*A=H$. The restoration cost is exact:

$$
\boxed{A+\frac{t-2}{2}K_Y=a^*H,\qquad
V-A^3=N(t-2)^3.}
\tag{5}
$$

Hence even a genuinely semiample low-volume adjoint on this point blowup does not contradict the original minimum. Its lost cube is restored on descending the exceptional planes. This issue is present before any unresolved singularity, termination, or normalization question.

## The logarithmic cotangent has zero discriminant charge

There is an exact isomorphism

$$
\boxed{\Omega_Y^1(\log E)\simeq a^*\Omega_X^1\otimes\mathcal O_Y(E).}
\tag{6}
$$

In a point-blowup chart $x_1=u$, $x_j=uv_j$ for $j=2,3$, the divided pullbacks

$$
u^{-1}dx_1=du/u,\qquad
u^{-1}dx_j=v_jdu/u+dv_j
$$

form a frame of the logarithmic cotangent bundle. This identifies the natural map in (6) locally along each exceptional plane; it is already an isomorphism away from $E$.

Write $B=\Omega_Y^1(\log E)$. The rank-three twisting formulas, $c_1(X)=0$, and the logarithmic residue sequence give

$$
\begin{aligned}
c_1(B)&=3E,\\
c_2(B)&=a^*c_2(X)+3E^2,\\
c_2(Y)&=a^*c_2(X),\\
6c_2(B)-2c_1(B)^2&=6a^*c_2(X).
\end{aligned}
\tag{7}
$$

Consequently,

$$
\boxed{
c_2(Y)Q_t=c,\qquad
\bigl(6c_2(B)-2c_1(B)^2\bigr)Q_t=6c,
\qquad
c_2(B)Q_t=c-3Nt.
}
\tag{8}
$$

The logarithmic Bogomolov discriminant has exactly zero contribution from the number or weights of the packed points. Even if a semistability theorem supplied its nonnegativity, the resulting numerical inequality would only be $c\ge0$.

The last term in (8) must not be declared nonnegative by a log-Chern positivity theorem without its hypotheses. Here $\det B=K_Y+E=3E$ is not nef, and

$$
B|_{E_i}\simeq\mathcal O_{\mathbf P^2}(-1)^{\oplus3}.
\tag{9}
$$

The possible negativity in (8) occurs on actual blowups. For any fixed ample $H$, Küchle's multipoint bound, in the precise form already used in [selector-volume-deficit.md](selector-volume-deficit.md#published-multipoint-positivity-in-the-required-range), permits rational $t_N\asymp V^{1/3}N^{-1/3}$ with $Q_{t_N}$ nef and big for arbitrarily large $N$. Then $Nt_N\to\infty$, and $c_2(B)Q_{t_N}<0$ for large $N$. Thus pseudoeffectivity of $K_Y+E$ alone cannot provide the missing log-Chern inequality.

## What higher Chern positivity would require

Higher Chern numbers do retain point terms. For example,

$$
\int_Yc_3(B)=-e+N.
$$

However, (9) prevents applying nef-bundle Schur positivity to $B$ itself. For a positive integer $k$ with $kt$ integral, consider instead

$$
F=B\otimes\mathcal O_Y(kQ_t)
=a^*\Omega_X^1\otimes\mathcal O_Y(T),
\qquad
T=k a^*H-rE,\quad r=kt-1,
$$

and put $R=T^3=k^3V-Nr^3$. Direct Chern calculation gives

$$
\begin{aligned}
\int_Yc_3(F)&=R+kc-e,\\
\int_Y(c_1c_2-c_3)(F)&=8R+2kc+e,\\
\int_Y(c_1^3-2c_1c_2+c_3)(F)&=10R-5kc-e.
\end{aligned}
\tag{10}
$$

Nefness or global generation of this vector bundle would yield corresponding inequalities, but scalar nefness of $Q_t$ supplies neither condition. For $r\ge0$, its sections are differential-valued sections

$$
H^0\left(X,\Omega_X^1(kH)\otimes\bigcap_i I_{q_i}^{,r}\right).
\tag{11}
$$

The known scalar jet kernel in $H^0(X,H)$ does not generate (11). In the automatic pullback twist

$$
B\otimes\mathcal O_Y(k a^*H-E)=a^*\Omega_X^1(kH),
$$

all packed-point terms disappear again. Therefore (10) isolates an additional geometric positivity requirement; it is not an available Chern bound under the present scalar Seshadri hypotheses.

## Remaining feedback requirement

The local positivity supplies real lower-volume divisors and an actual semiample adjoint on a smooth birational model. Equations (5) and (8) explain why two direct feedback attempts stop: returning to the Calabi–Yau minimum restores the missing cube, while the logarithmic discriminant gives no charge per point.

An absolute bound would require a new input that survives this return: a different integral movable trace, a controlled change of the Calabi–Yau source, or a differential-bundle positivity statement strong enough to constrain the source invariants. The supplied scalar packing and adjoint results do not establish such an input. No absolute Chern, Euler, Hodge, or minimum-volume bound is obtained in this continuation.
