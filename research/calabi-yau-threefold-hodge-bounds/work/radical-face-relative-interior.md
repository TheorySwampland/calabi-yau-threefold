# Relative interior of the radical divisor face

Research date: 2026-10-16. Status: new consequence of cohomological $1$-ampleness and the accepted radical vanishing, pending separate independent review.

## Setting and statement

Keep the canonical residual setting of [The closed divisor null face](closed-divisor-null-face.md). Thus $D$ is nef of numerical dimension two and cohomologically $1$-ample on the projective canonical threefold $Y$, and there is a smooth crepant source $g:X\to Y$. Put

$$
R=\operatorname{rad}q_D,\qquad
W=\mathbf RD+R,\qquad
\mathcal F_D=\overline{\operatorname{Eff}}^1(Y)\cap(D^2)^\perp.
$$

The accepted inputs give

$$
W^3=0,\qquad c_2(X)g^*W=0,
\qquad\mathcal F_D\subseteq W.
\tag{1}
$$

Here $W^3=0$ means that every triple intersection of elements of $W$ is zero. The new conclusion is

$$
\boxed{D\in\operatorname{relint}(\mathcal F_D),\qquad
\operatorname{span}_{\mathbf R}\mathcal F_D=W,\qquad
\dim\mathcal F_D=1+\dim R.}
\tag{2}
$$

In particular, for every $M\in R$ there exists $\epsilon_M>0$ such that $D+tM$ is pseudoeffective whenever $|t|<\epsilon_M$. One can choose a single neighborhood of zero in $R$ that works for all its elements.

At the endpoint with no $D^2$-null prime, every class in this neighborhood is a closed movable divisor class. No assertion that these classes are nef or effective is made.

## A pseudoeffectivity test from $1$-ampleness

Fix an ample Cartier divisor $H$ on $Y$. Let $B\in W$ be a rational class such that

$$
B\text{ is }1\text{-ample},\qquad B^2H>0.
\tag{3}
$$

Replace $B$ by a positive Cartier multiple when applying cohomology; equivalently, let $n$ range over sufficiently divisible positive integers. Rationality of the singularities identifies the Euler characteristic downstairs with that of the pulled-back line bundle on $X$. Smooth Calabi–Yau Riemann–Roch and (1) give

$$
\chi\bigl(Y,\mathcal O_Y(nB+H)\bigr)
=\frac{n^2}{2}B^2H+\frac n2BH^2+\chi\bigl(Y,\mathcal O_Y(H)\bigr).
\tag{4}
$$

Cohomological $1$-ampleness of $B$, applied to the fixed sheaf $\mathcal O_Y(H)$, kills cohomology in degrees at least two for large $n$. Therefore

$$
h^0\bigl(Y,\mathcal O_Y(nB+H)\bigr)
=\chi\bigl(Y,\mathcal O_Y(nB+H)\bigr)
+h^1\bigl(Y,\mathcal O_Y(nB+H)\bigr)>0
$$

for all sufficiently large divisible $n$, because the leading coefficient in (4) is positive. Choose an effective representative $A_n\sim nB+H$. Then

$$
\frac1n[A_n]=B+\frac1nH\longrightarrow B.
$$

Thus $B$ is pseudoeffective. This produces effective approximations with a fixed ample offset; it does not produce an effective multiple of $B$.

## A full neighborhood in the face

The class $D$ satisfies $D^2H>0$. The quadratic inequality in (3) consequently holds in a neighborhood of $D$ in $W$. By [Totaro, Theorem 8.3](https://www.math.ucla.edu/~totaro/papers/public_html/ample.pdf#page=18), the $1$-ample cone is open in $N^1(Y)_{\mathbf R}$, including for singular projective varieties in characteristic zero. Shrink the neighborhood to an open set $U\subset W$ containing $D$ on which both conditions in (3) hold.

The radical $R$ and the space $W$ are rational because $q_D$ has rational coefficients. Rational classes are therefore dense in $U$. The preceding argument makes every rational point of $U$ pseudoeffective; closedness of the pseudoeffective cone gives

$$
U\subseteq\overline{\operatorname{Eff}}^1(Y).
$$

Every point of $W$ has zero $D^2$ pairing. Hence $U\subseteq\mathcal F_D$. Combined with the accepted inclusion $\mathcal F_D\subseteq W$, this proves (2).

At the square-null-prime-free endpoint, the accepted closed-face identity is

$$
\mathcal F_D
=\overline{\operatorname{Mov}}^1(Y)\cap(D^2)^\perp.
$$

Thus the neighborhood just obtained consists entirely of movable limits. Moreover, no nonzero rational class in $\mathcal F_D$ has an effective positive multiple: each prime component of such a representative would have zero $D^2$ pairing, contrary to the endpoint hypothesis.

## Exact geometric interpretation and remaining gap

The radical is therefore identified with the tangent directions to this divisor face modulo scaling:

$$
\boxed{W/\mathbf RD\simeq R,
\qquad\dim R=\dim\mathcal F_D-1.}
\tag{5}
$$

In particular, $R=0$ if and only if $\mathcal F_D=\mathbf R_{\ge0}D$. The forward implication uses (2) and pointedness of the pseudoeffective cone, and the reverse follows from its dimension.

This argument uses cohomology to produce actual effective approximating divisors in every nearby radical direction. It goes beyond the numerical consistency of an abstract cone. It still does not make $D$ a relative interior point of $\operatorname{Nef}(Y)\cap W$. Actual null curves annihilate $R$, and are now known to be disjoint smooth elliptic curves, but normalized positive-$D$-degree curves can approach a limiting class that does not annihilate $R$. Controlling those limits, or proving nefness of this neighborhood by another geometric method, remains necessary for a radical bound or an abundance conclusion.
