# Globally generated normal extension

Status: complete argument in the stated subclass; pending independent review.

## Statement

Let $X\subset\mathbf P^N$ be a smooth connected strict Calabi–Yau threefold with a nondegenerate, linearly normal embedding, and put $H=\mathcal O_X(1)$. Suppose that its twisted normal bundle

$$
G=N_{X/\mathbf P^N}(-H)
$$

is the restriction of a globally generated vector bundle $B$ on **all** of $\mathbf P^N$. Then $4\le N\le7$, the extension $B$ is a direct sum of positive line bundles, and its splitting type and the numerical invariants of $X$ occur in the following table.

| $N$ | $B$ | $d=H^3$ | $c_2(X)\cdot H$ | $e(X)$ | $(h^{1,1},h^{2,1})$ if $\rho(X)=1$ |
| --- | --- | --- | --- | --- | --- |
| $4$ | $\mathcal O(4)$ | $5$ | $50$ | $-200$ | $(1,101)$ |
| $5$ | $\mathcal O(1)\oplus\mathcal O(3)$ | $8$ | $56$ | $-176$ | $(1,89)$ |
| $5$ | $\mathcal O(2)^{\oplus2}$ | $9$ | $54$ | $-144$ | $(1,73)$ |
| $6$ | $\mathcal O(2)\oplus\mathcal O(1)^{\oplus2}$ | $12$ | $60$ | $-144$ | $(1,73)$ |
| $7$ | $\mathcal O(1)^{\oplus4}$ | $16$ | $64$ | $-128$ | $(1,65)$ |

Consequently this subclass has bounded embedded families and finitely many Hodge pairs, without a Picard-rank assumption. The table agrees with the five classical complete-intersection numerical types; the proof does not assert that normal splitting alone identifies the defining ideal of $X$.

The extra hypothesis is an actual globally generated extension. A virtual class in the image of $K(\mathbf P^N)\to K(X)$ does not supply it. In particular, the result does not close the arbitrary nonsplit ordinary determinantal case with smaller residual rank one.

## Classification input

Write $P(A)$ for the dual of the kernel of the complete evaluation map of a globally generated bundle $A$ on projective space. The required consequence of Anghel–Coandă–Manolache is the following: after removing trivial summands and extending by a trivial bundle, a globally generated bundle can be normalized to have $H^0(F^*)=H^1(F^*)=0$. For $N\ge6$, its indecomposable summands of first Chern class at most four are $\mathcal O(a)$ and $P(\mathcal O(a))$, $1\le a\le4$. For $N=5$, the additional summands with first Chern class four are $\Omega^1_{\mathbf P^5}(2)$ and $P(\Omega^1_{\mathbf P^5}(2))$. These are precisely the portions needed of [Theorem 0.1, Theorem 0.2 and Lemma 1.2](https://arxiv.org/html/1305.3464v3).

## Normal constraint

Let $r=N-3$. Adjunction gives

$$
\operatorname{rank}B=r,\qquad c_1(B)=4h,
$$

where $h=c_1(\mathcal O_{\mathbf P^N}(1))$. Indeed, $c_1(G)=((N+1)-r)H=4H$, and a nonzero integral multiple of $h$ cannot restrict to zero on $X$.

The conormal sequence and the restricted Euler sequence give injections

$$
G^*=N^*_{X/\mathbf P^N}(H)
\hookrightarrow\Omega^1_{\mathbf P^N}(1)|_X
\hookrightarrow\mathcal O_X^{\oplus(N+1)}.
$$

Nondegeneracy means that the restriction map on linear forms has zero kernel, so

$$
H^0(X,G^*)=0.
\tag{1}
$$

A nonzero map from a globally generated bundle on connected projective space to $\mathcal O$ is a split surjection: its composite with the evaluation map is a nonzero vector of constants. Such a map remains nonzero on $X$. Hence (1) implies

$$
H^0(\mathbf P^N,B^*)=0.
\tag{2}
$$

The normalization in the classification input therefore has no final trivial summand and takes the form

$$
0\longrightarrow\mathcal O^{\oplus s}
\longrightarrow F\longrightarrow B\longrightarrow0,
\qquad H^0(F^*)=H^1(F^*)=0.
\tag{3}
$$

In particular $c(F)=c(B)$ and $c_1(F)=4h$. Every indecomposable summand of $F$ has positive first Chern class. A globally generated bundle with $c_1=0$ on projective space is trivial, which is incompatible with $H^0(F^*)=0$.

## Dimension bound

Assume first that $N\ge6$. A dual-span summand has the resolution

$$
0\longrightarrow\mathcal O(-a)
\longrightarrow H^0(\mathcal O(a))^*\otimes\mathcal O
\longrightarrow P(\mathcal O(a))\longrightarrow0,
$$

so its total Chern class is $(1-ah)^{-1}$. Its $N$th Chern coefficient is $a^N>0$. All Chern coefficients of every other allowed summand are nonnegative. Thus the presence of even one such summand would give $c_N(F)>0$, contradicting

$$
c_N(F)=c_N(B)=0
$$

because $\operatorname{rank}B=N-3<N$. Therefore

$$
F=\bigoplus_{i=1}^{\ell}\mathcal O(a_i),
\qquad a_i\ge1,\qquad\sum_i a_i=4,
\qquad\ell\le4.
$$

If $\ell>r$, then $c_{r+1}(F)>0$, whereas $c_{r+1}(B)=0$. Consequently $\ell=r$ and $s=0$ in (3). In particular $B=F$, $r\le4$, and $N\le7$. The positive partitions of four into $r$ parts give the rows for $N=6,7$.

For $N=5$ the rank is two. Every $P(\mathcal O(a))$ summand has positive third Chern coefficient. The exceptional bundle $A=\Omega^1_{\mathbf P^5}(2)$ has

$$
c(A)=\frac{(1+h)^6}{1+2h},
\qquad (c_1,c_2,c_3)(A)=(4,7,6).
$$

Its dual span has $c_3(P(A))=14$, as follows either from $c(P(A))=c(A^*)^{-1}$ or directly from the evaluation sequence. Thus $c_3(B)=0$ excludes every nonsplit normalized summand. Once again $F$ is a positive line-bundle sum; $c_3(F)=0$ and its quotient rank two force $F=B$ to have exactly two summands. These are $(1,3)$ and $(2,2)$. For $N=4$, the rank-one bundle $B$ is automatically $\mathcal O(4)$.

## Invariant

Write $c_2(B)=\beta h^2$ and $c_3(B)=\gamma h^3$. The tangent-normal exact sequence, followed by twisting the rank-$r$ normal bundle by $-H$, gives

$$
c_2(G)=10H^2-c_2(X),
\qquad
c_3(G)=20H^3-6Hc_2(X)-c_3(X).
$$

Hence

$$
c_2(X)=(10-\beta)H^2,
\qquad
e(X)=(20-6(10-\beta)-\gamma)d.
\tag{4}
$$

Kodaira vanishing, Riemann–Roch and linear normality give

$$
N+1=h^0(X,H)=\frac d6+\frac{c_2(X)\cdot H}{12}
=\frac{12-\beta}{12}\,d.
\tag{5}
$$

Substitution of the five positive partitions yields the table. Fixed dimension, ambient dimension at most seven and degree at most sixteen give bounded embedded families. Alternatively, (5) fixes the Hilbert polynomial in each of the five rows. Their smooth loci have finitely many deformation types and therefore finitely many Hodge pairs. If $\rho(X)=1$, strictness gives $h^{1,1}=1$ and $h^{2,1}=1-e(X)/2$.

## Remaining gap

The ordinary residual-rank-one presentation supplies a virtual ambient class for $N(-H)$ after normalizing its kernel line. It does not provide a globally generated ambient bundle of rank $N-3$, nor lift the evaluation map of $N(-H)$ from $X$ to projective space. The classification above applies only after such an actual extension is supplied. Neither the universal conormal vanishing $H^1(N^*)=0$ nor an ambient $K$-class currently supplies that missing step.
