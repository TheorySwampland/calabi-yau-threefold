# Adjoint Chern budget for a rational conic divisor

Research date: 2026-10-12. Let $X$ be a smooth strict projective Calabi–Yau threefold over $\mathbf C$, let $H$ be an integral ample divisor, and put $c=c_2(X)H$. Suppose $E_1,\ldots,E_n$, with $n\geq1$, are pairwise disjoint smooth rational conic-bundle divisors, with $N_i$ ordinary reducible fibres and

\[
1\leq N_i\leq7.
\]

Then

\[
\boxed{\sum_i(8-N_i)<\frac32c.}
\tag{1}
\]

In particular, a collection consisting entirely of $N_i=2$ divisors has

\[
\boxed{n<\frac c4.}
\tag{2}
\]

For $c=12$, there are at most two such divisors. This controls the previously uncharged $N=2$ rational conic class while retaining the original $H$ and the original Chern degree $c$. Very ampleness, nefness of $-K_{E_i}$, and primitivity of the ambient contractions are not required. If the divisors are type-III exceptional divisors, their ruling classes are independent, so the same count bounds the dimension of their span.

Smooth rational bundles with $N_i=0$ can be included simultaneously: if their number is $n_0$ and the combined collection is nonempty, then

\[
\boxed{4n_0+\sum_{1\leq N_i\leq7}(8-N_i)<\frac32c.}
\tag{1a}
\]

In particular, a collection of $N_i=0$ divisors alone has $n_0<3c/8$, hence $n_0\leq4$ when $c=12$.

The proof below is a deduction from orbifold Campana–Păun positivity, Langer's mixed-nef Bogomolov inequality, and the cone theorem for smooth surfaces. It is recorded pending independent review. The positive uniform charge does not cover intersecting divisors, singular exceptional surfaces, or conic bundles with $N\geq8$; a weaker weighted statement extends to arbitrary genus and arbitrary positive $N$ below.

## General divisor estimate

Let $E_i$ instead be any pairwise disjoint smooth integral divisors on $X$. Write

\[
M_i=H|_{E_i},\qquad m_i=M_i^2>0,\qquad
a_i=-M_iK_{E_i}=-HE_i^2.
\]

Assume $a_i>0$ and choose positive rational numbers $t_i$ such that

\[
M_i+t_iK_{E_i}\quad\text{is nef}.
\tag{3}
\]

Then

\[
\boxed{\sum_i t_i\frac{a_i^2}{m_i}\leq\frac32c.}
\tag{4}
\]

If also $d_i=K_{E_i}^2>0$, surface Hodge index gives $a_i^2\geq d_i m_i$, and therefore

\[
\boxed{\sum_i t_i d_i\leq\frac32c.}
\tag{5}
\]

One may take $t_i$ to be a rational nef threshold when available, but the conic application needs only the fixed choice $t_i=1$.

## Nef correction

Set

\[
D=H+\sum_i t_iE_i.
\]

Adjunction and disjointness give $D|_{E_i}=M_i+t_iK_{E_i}$ numerically. On curves outside the union of the $E_i$, every correction term is nonnegative. Hence $D$ is nef. It is big because it is an ample class plus an effective class.

Nefness in (3) implies

\[
0\leq M_i(M_i+t_iK_{E_i})=m_i-t_i a_i.
\]

Define

\[
r_i=\frac{t_i a_i}{m_i}\in(0,1],\qquad
T_i=m_i-t_i a_i\geq0,\qquad
u_i=2t_i m_i-t_i^2a_i=t_i m_i(2-r_i)>0.
\]

The intersection identities needed below are

\[
E_iDH=T_i,\qquad
U:=D^2H=H^3+\sum_i u_i>\sum_i u_i.
\tag{6}
\]

In particular, $DH$ is a nonzero movable curve class.

## Fractional residue

Choose rational coefficients $0<b_i\leq1$ and put $B=\sum_i b_iE_i$. Since the divisors are smooth and disjoint, $(X,B)$ is log canonical and $K_X+B$ is pseudoeffective.

Use a smooth finite Galois adapted cover $\pi:Y\to X$, writing $\pi^*E_i=e_iR_i$ and choosing $e_i$ so that $e_i(1-b_i)$ is integral. The construction in [Campana–Păun, §5.1–5.2, especially Lemma 5.2 and exact sequence (62), pp. 26–27](https://arxiv.org/pdf/1508.02456v4#page=26), defines the rank-three orbifold cotangent bundle $\mathcal V$ by

\[
0\longrightarrow\mathcal V
\longrightarrow\pi^*\Omega_X^1\!\left(\log\sum_iE_i\right)
\longrightarrow\bigoplus_i\mathcal O_{e_i(1-b_i)R_i}
\longrightarrow0.
\tag{7}
\]

A zero thickening is omitted when $b_i=1$. The theorem permits arbitrary rational coefficients in $[0,1]$, not only coefficients of the form $1-1/e$. Extra branch divisors of the cover do not appear in (7).

Combining (7) with the pulled-back ordinary residue sequence gives the following identity in $K$-theory:

\[
[\mathcal V]=[\pi^*\Omega_X^1]
+\sum_i\left([\mathcal O_Y(-(1-b_i)\pi^*E_i)]
-[\mathcal O_Y(-\pi^*E_i)]\right).
\]

Thus, since $c_1(X)=0$ and $E_iE_j=0$ for $i\ne j$,

\[
\begin{aligned}
c_1(\mathcal V)&=\pi^*\sum_i b_iE_i,\\
c_2(\mathcal V)&=\pi^*\left(c_2(X)+\sum_i b_iE_i^2\right),\\
\frac{\Delta(\mathcal V)\,\pi^*H}{\deg\pi}
&=6c-\sum_i(6b_i-2b_i^2)a_i.
\end{aligned}
\tag{8}
\]

Here $\Delta(\mathcal V)=6c_2(\mathcal V)-2c_1(\mathcal V)^2$. In particular, the term linear in $b_i$ in $c_2$ follows from the explicit thickened residue sequence; it is not obtained by formally replacing a reduced divisor by $b_iE_i$ in an ordinary sheaf.

## Slope estimate

[Campana–Păun, Theorem 1.3, p. 3](https://arxiv.org/pdf/1508.02456v4#page=3), implies that every torsion-free quotient of $\mathcal V$ has nonnegative degree against $\pi^*(DH)$. Therefore all Harder–Narasimhan slopes for the ordered nef polarization $(\pi^*D,\pi^*H)$ are nonnegative.

[Langer, Theorem 3.13, p. 8](https://arxiv.org/pdf/2107.03125v2#page=8), gives nonnegative discriminant against $\pi^*H$ for each semistable factor. The standard discriminant identity and Hodge index consequently give the rank-three estimate

\[
\frac{\Delta(\mathcal V)\,\pi^*H}{\deg\pi}
\geq-\frac{2T^2}{U},\qquad
T=\sum_i b_iT_i.
\tag{9}
\]

For clarity, the coefficient two comes from the elementary inequality

\[
\sum_{\alpha<\beta}s_\alpha s_\beta(\mu_\alpha-\mu_\beta)^2
=3\sum_\alpha s_\alpha\mu_\alpha^2
-\left(\sum_\alpha s_\alpha\mu_\alpha\right)^2
\leq2\left(\sum_\alpha s_\alpha\mu_\alpha\right)^2,
\]

where the factor ranks satisfy $\sum s_\alpha=3$, $s_\alpha\geq1$, and $\mu_\alpha\geq0$. Hodge index bounds each square of a difference of normalized first Chern classes by its slope difference squared divided by $(\pi^*D)^2\pi^*H$. Since both the total slope and this denominator scale by $\deg\pi$, dividing the resulting inequality by $\deg\pi$ gives precisely (9).

Weighted Cauchy–Schwarz and (6) give

\[
\frac{T^2}{U}\leq\sum_i\frac{b_i^2T_i^2}{u_i}.
\]

Combining this with (8)–(9), and using $a_i u_i+T_i^2=m_i^2$, yields

\[
6c\geq\sum_i\left(6b_i a_i
-2b_i^2\frac{m_i^2}{u_i}\right).
\tag{10}
\]

Take the rational coefficients $b_i=r_i=t_i a_i/m_i$. Each summand becomes

\[
t_i\frac{a_i^2}{m_i}
\left(6-\frac{2}{2-r_i}\right)
\geq4t_i\frac{a_i^2}{m_i},
\]

because $0<r_i\leq1$. This proves (4) and hence (5). No strict inequality is asserted: all $T_i$ can vanish, so the strict inequality $U>\sum_i u_i$ need not produce a strict final bound.

## Rational conic application

Let $p:E\to\mathbf P^1$ be a smooth rational conic bundle with $N$ ordinary reducible fibres. Contracting one $(-1)$-component of each reducible fibre gives a smooth ruled surface over $\mathbf P^1$. Consequently

\[
\rho(E)=N+2,\qquad K_E^2=8-N,\qquad K_EF=-2,
\tag{11}
\]

where $F$ is a general fibre. These are also the ordinary-fibre case of [Wilson, Lemma 3.2](https://arxiv.org/pdf/alg-geom/9707008#page=8).

Assume $1\leq N\leq7$. First, $a=-MK_E>0$ for every ample $M$. Indeed, $F$ is nef and $2K_EF=-4$, so $H^0(E,2K_E)=0$. Rational-surface Riemann–Roch and Serre duality give

\[
h^0(E,-K_E)\geq\chi(E,\mathcal O_E(-K_E))
=1+K_E^2>0.
\]

Thus $-K_E$ is a nonzero effective class, even when it is not nef, and has positive intersection with $M$.

Second, $M+K_E$ is nef for every integral ample $M$. The smooth-surface cone theorem classifies a $K_E$-negative extremal contraction as a blowdown of a $(-1)$-curve, a projective-line bundle, or the contraction of $\mathbf P^2$ to a point; see [McKernan, *Classification of Surfaces*, Theorem 7.3, p. 1](https://www.math.ucsd.edu/~jmckerna/Teaching/20-21/Spring/206A/l_7.pdf#page=1). The last two possibilities have Picard number two and one, respectively. Since $\rho(E)=N+2\geq3$, every $K_E$-negative extremal ray is therefore generated by a $(-1)$-curve $A$. Integrality gives

\[
(M+K_E)A=MA-1\geq0.
\]

On the $K_E$-nonnegative part of the cone, $M+K_E$ is also nonnegative. The cone decomposition proves its nefness.

Apply (5) with $t_i=1$ and $d_i=8-N_i$ to obtain the non-strict form of (1). For $N_i=2$, every summand is six. If each $E_i$ is exceptional in $X$, its general ruling fibre satisfies

\[
E_iF_j=-2\delta_{ij},
\]

so these ruling classes are linearly independent in $N_1(X)$.

For $N_i=0$, the surface is a projective-line bundle over $\mathbf P^1$, of Picard number two. The same surface cone theorem bounds the anticanonical degree of each negative extremal generator by two: it is either a $(-1)$-curve or a ruling fibre. Therefore $M_i+\tfrac12K_{E_i}$ is nef for every integral ample $M_i$. Taking $t_i=\tfrac12$ for these surfaces and $t_i=1$ for the others gives the non-strict form of (1a), because $\tfrac12K_{E_i}^2=4$ for $N_i=0$.

## Equality exclusion

Write

\[
W=4n_0+\sum_{1\leq N_i\leq7}(8-N_i).
\]

For a nonempty collection, $W>0$ and the already proved estimate gives $c>0$. Suppose $W=\tfrac32c$. Equality must hold throughout the charge calculation. If $T=\sum_i b_iT_i$ were positive, the strict inequality $U>\sum_i u_i$ in (6) would make the Cauchy estimate strict, a contradiction. Hence every $T_i=0$ and every $b_i=1$.

The nef class $D|_{E_i}=M_i+t_iK_{E_i}$ then has zero intersection with the ample class $M_i$, so it is numerically zero. The boundary coefficients are now all one, and the differential sheaf is the ordinary logarithmic cotangent bundle. Put

\[
\Gamma=6c_2(X)+4\sum_iE_i^2.
\]

For every ample divisor $A$, quotient positivity against $DA$ and the identity $(\sum_iE_i)DA=0$ make that bundle slope-semistable for $(D,A)$. Langer's theorem gives $\Gamma A\geq0$. Equality in the original charge also gives $\Gamma H=0$. Since $H$ is interior to the ample cone, it follows that $\Gamma\equiv0$ as a numerical curve class.

On the other hand, adjunction gives $c_2(X)E_i=c_2(E_i)-K_{E_i}^2=2N_i-4$, and therefore

\[
\begin{aligned}
c_2(X)D
&=c-2n_0+\sum_{1\leq N_i\leq7}(2N_i-4)\\
&\geq c-2(n_0+n_1)\\
&\geq c-\frac W2=\frac c4>0.
\end{aligned}
\]

Here $n_1$ counts the $N_i=1$ surfaces, and $W\geq4(n_0+n_1)$. Since $D|_{E_i}\equiv0$, we obtain $\Gamma D=6c_2(X)D>0$, contradicting $\Gamma\equiv0$. This proves the strict inequalities (1), (1a), and (2).

## General conic weight

Let the smooth conic-bundle divisors instead have arbitrary base genus and arbitrary $N_i\geq1$. Blowing down one component of each singular fibre still gives a ruled surface, so $\rho(E_i)=N_i+2\geq3$. The same cone argument proves $M_i+K_{E_i}$ nef.

All but at most one divisor in a pairwise disjoint collection satisfy $a_i=-HE_i^2>0$. Indeed, the intersection form $q_H(A,B)=HAB$ has signature $(1,\rho(X)-1)$. The classes $E_i$ are pairwise orthogonal and independent, the latter because $E_iF_j=-2\delta_{ij}$. Two independent orthogonal vectors cannot both have nonnegative square. Apply (4) with $t_i=1$ to the subcollection with $a_i>0$ to get

\[
\boxed{\sum_{a_i>0}\frac{a_i^2}{m_i}\leq\frac32c.}
\tag{12}
\]

This bounds a weighted sum, but its individual weights need not have a positive lower bound from surface geometry. In [the balanced surface family](balanced-conic-surface.md#fixed-negative-normal-degree), the rational surface $E_{2m}$ with polarization $\mathcal O(1,m)|_{E_{2m}}$ has $a=4$ and $M^2=6m$, so $a^2/M^2=8/(3m)\to0$. Those examples provide local nonprimitive Calabi–Yau models, not compact primitive realizations. They explain precisely why (12) alone does not supply a uniform count when $K_E^2$ can be nonpositive.

## Scope

The argument supplies a positive cost on the original smooth threefold. It neither smooths a contraction target nor transfers a polarization to another model. In particular, the $N=2$ case is covered even though its elementary Chern pairing $c_2(X)E=2N-4$ vanishes.

For distinct smooth primitive type-III divisors whose chosen rays lie in one birational contraction face, [the intersection-graph extraction theorem](intersecting-type-iii-extraction.md) partitions the collection into three disjoint subcollections. Thus the rational $0\leq N_i\leq7$ budget transfers to that intersecting setting: at $c=12$, the total weight is at most $51$, and a collection with every $N_i=2$ has at most six members. For positive-genus bases in one such face, the divisors with ordinary reducible fibres are already pairwise disjoint, so (12) applies to their entire subcollection without a coloring factor.

The general estimate (4) can still apply when $K_E^2\leq0$ and $-MK_E>0$, but Hodge index then gives no positive uniform lower bound through $K_E^2$. Thus the calculation does not resolve the rational conic cases $N\geq8$ represented in [the surface obstruction](balanced-conic-surface.md), nor does it alter the failure of the different charge studied in [the conic transform note](conic-type-iii-transform.md). At $N=8$, [compact primitive examples](compact-conic-anticanonical-obstruction.md) additionally show that $-K_E$ can be nef but nonsemiample, or have arbitrarily large Halphen index, with fixed $P^3=52$ and $c_2(X)P=100$. Those examples obstruct an anticanonical-pencil reduction; their adjoint weight is the fixed positive number two.

The high-discriminant range occurs in a [compact primitive example with $N=22$](rational-conic-mixed-hodge.md): its exceptional surface has Picard rank $24$, while ambient divisor restrictions span only two dimensions. This example is not equipped with a prescribed very ample $c_2H$, and does not establish degeneration of the weight in (12).

For a specified semiample $c_2$-null direction defining an abelian surface fibration, [the null-direction restriction](abelian-null-conic-restriction.md) gives more control. Along $H+tF$, vertical conic divisors retain their weights; a disjoint collection has at most one horizontal member with $N\geq9$, whose charge eventually becomes nonpositive. A horizontal $N=8$ member instead has semiample $-K_E$ and weight tending to zero at fixed $c_2H$. Existence of this last compact primitive configuration remains unproved there, and the statement concerns one such fibration direction rather than all polarizations or all models.

On a fixed $X$ with $c_2(X)$ strictly positive on every nonzero real nef class, [the sign-finiteness theorem](fixed-model-conic-sign-finiteness.md) shows that all normal primitive type-III divisors satisfying $a=-HE^2\geq0$ form a finite set, even without disjointness. Its constants depend on the full fixed nef cone, so it is not a uniform count at prescribed $c_2H$. With the separate hypothesis that the projective intersection cubic is smooth, [the smooth-cubic theorem](smooth-cubic-type-iii-finiteness.md) gives finiteness for all normal primitive type-III contractions and hence bounds their conic complexity on that $X$. Singular intersection cubics remain outside that argument.
