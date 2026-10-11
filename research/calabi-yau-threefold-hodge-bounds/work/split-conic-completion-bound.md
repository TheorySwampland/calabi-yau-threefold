# Split conic completion bound

## Result

The unbounded local conic models in [the balanced surface construction](balanced-conic-surface.md) cannot be completed by an arbitrary anticanonical quartic in their natural split projective bundle. Smoothness at infinity imposes a bound before any primitive-contraction assumption is used.

Work over $\mathbf C$. Put

\[
V=\mathcal O_{\mathbf P^1}(a)\oplus\mathcal O_{\mathbf P^1}(b)\oplus\mathcal O_{\mathbf P^1}(c),
\qquad a\geq b\geq c,
\]

and let $W=\mathbf P_{\mathrm{lines}}(\mathcal O\oplus V)$. Its section $C_0$ corresponding to the summand $\mathcal O$ has normal bundle $V$. Suppose that an anticanonical hypersurface $Y\subset W$ has multiplicity two along $C_0$ and is smooth away from $C_0$. Suppose also that its quadratic normal term has only simple determinant zeros, so blowing up $C_0$ gives a smooth conic exceptional divisor $E\to\mathbf P^1$ with $N$ ordinary reducible fibres. Then

\[
\boxed{N\leq16.}
\tag{1}
\]

More precisely, either $N\leq12$, or

\[
(a,b,c)=(3,2,2),\quad N=13,
\qquad\text{or}\qquad
(a,b,c)=(4,3,3),\quad N=16.
\tag{2}
\]

For the balanced local model $V=\mathcal O(n-2)^{\oplus3}$, the same completion therefore requires $n\leq4$, equivalently $N=3n\leq12$.

This is a restriction on the specified compactification, not a universal bound for primitive type-III contractions. The proof uses the additional geometry of its divisor at infinity. The bound $16$ is attained by smooth compact strict Calabi–Yau threefolds in this construction; the argument below does not determine whether their displayed contraction is primitive.

## Equation and discriminant

Write $v=a+b+c$. With the convention of projectivizing lines,

\[
-K_W=\mathcal O_W(4)\otimes\pi^*\mathcal O_{\mathbf P^1}(v+2).
\]

Let $x_0$ denote the coordinate of the trivial summand, and let $x_a,x_b,x_c$ denote the normal coordinates of weights $a,b,c$. Multiplicity two along $C_0$ gives an equation

\[
P=x_0^2q_2+x_0q_3+q_4=0,
\tag{3}
\]

where

\[
q_j\in H^0\!\left(\mathbf P^1,\operatorname{Sym}^jV^*\otimes\mathcal O(v+2)\right).
\]

Thus the coefficient of a monomial $x_a^{\alpha}x_b^{\beta}x_c^{\gamma}$ has degree

\[
v+2-\alpha a-\beta b-\gamma c.
\tag{4}
\]

The determinant of $q_2$ is a section of

\[
(\det V^*)^{\otimes2}\otimes\mathcal O(3v+6)
\simeq\mathcal O(v+6).
\]

Under the simple-degeneration assumption this gives

\[
N=v+6.
\tag{5}
\]

## Constraint at infinity

If $a\leq2$, then $v\leq6$, which proves $N\leq12$. Hence assume $a>2$.

First suppose $a=b$. At infinity consider the subscroll $T=\mathbf P(\mathcal O(a)\oplus\mathcal O(a))$, with $x_0=x_c=0$. Every coefficient of $q_4|_T$ has degree

\[
v+2-4a=c+2-2a<0,
\]

so $T\subset Y$. The normal derivatives of $q_4$ in the $x_c$ direction have coefficients of degree

\[
v+2-3a-c=2-a<0,
\]

and therefore vanish. All derivatives tangent to $T$ also vanish. The only possible remaining derivative of (3) is the $x_0$ derivative, namely $q_3|_T$. On every fibre $T_t\simeq\mathbf P^1$, it is a homogeneous binary cubic and has a zero. At such a zero every derivative of $P$ vanishes, contradicting smoothness away from $C_0$. The same argument applies when all three weights equal $a$ by choosing a two-summand subscroll. Consequently $a>b$.

Now consider the section $T_a=\mathbf P(\mathcal O(a))$ at infinity. The coefficient of $x_a^4$ has negative degree, and the coefficients of $x_a^3x_b$ and $x_a^3x_c$ have degree at most

\[
b+2-2a<0.
\]

Thus $T_a\subset Y$, and again the only possible nonzero derivative is the $x_0$ derivative. On $T_a$ this is the coefficient of $x_a^3$ in $q_3$, a section of

\[
\mathcal O(b+c+2-2a).
\]

Because $b,c\leq a-1$, its degree is at most zero. Smoothness at every point of $T_a$ requires a nonzero constant coefficient, forcing

\[
b=c=a-1.
\tag{6}
\]

For these weights $v+2=3a$, and every coefficient of $q_4$ has degree at most

\[
3a-4(a-1)=4-a.
\]

If $a>4$, then $q_4=0$ and (3) is divisible by $x_0$. On the infinity divisor its other factor restricts to the cubic $q_3$, which has a zero on each projective-plane fibre. The two factors meet there, so $Y$ is singular away from $C_0$. Hence $a\leq4$. Combining this with (6) proves (1) and (2).

## Sharp compact construction

Take $(a,b,c)=(4,3,3)$, so $v+2=12$. Choose $q_2$ generally. Its matrix entries have degrees $4$, $5$, or $6$, so values and first base derivatives can be prescribed independently. A general quadratic form has no rank-one fibre, and its determinant has sixteen simple zeros: the rank-one locus has codimension three in the space of symmetric matrices, while determinant vanishing together with a vanishing base derivative imposes two independent conditions. Consequently

\[
E=\{q_2=0\}\subset\mathbf P(V)
\]

is a smooth conic bundle with sixteen ordinary reducible fibres.

Choose the coefficient of $x_a^3$ in $q_3$ to be a nonzero constant. The allowed quartic $q_4$ is a constant binary quartic in $x_b,x_c$; choose it with four distinct projective roots. At infinity, if $(x_b,x_c)\ne(0,0)$, its nonzero binary derivative makes $Y$ smooth. At the remaining section $T_a$, the $x_0$ derivative is the chosen nonzero multiple of $x_a^3$. Thus $Y$ is smooth everywhere at infinity.

Away from infinity and $C_0$, the varying quadratic terms have no common zero: a nonzero normal vector has a nonzero quadratic monomial, whose coefficient can take an arbitrary value at the chosen base point. Bertini therefore makes a general such $Y$ smooth there as well.

Let $\widetilde W\to W$ be the blowup of $C_0$ and let $X$ be the strict transform of $Y$. Its equation near the exceptional divisor is

\[
q_2+r q_3+r^2q_4=0.
\]

Smoothness of $E$ makes $X$ smooth along the exceptional divisor. The ambient blowup has discrepancy two and $Y$ has multiplicity two, so adjunction gives $K_X\simeq\mathcal O_X$. Moreover, $\widetilde W$ is a smooth rational fourfold. The anticanonical exact sequence and Serre duality give

\[
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

Thus $X$ is a smooth projective strict Calabi–Yau threefold. Its contraction to $Y$ has the displayed smooth rational conic divisor with $N=16$.

## Scope

The additional restriction comes from extending the local quadratic equation to a compact anticanonical equation: high normal weights remove quartic terms and force singularities at infinity. It is not detected by the local conic surface or by its adjoint weight alone.

The proof neither bounds $N$ outside this projective-bundle class nor bounds the original $c_2(X)H$. It does not identify the global restriction image $\operatorname{Pic}(X)\to\operatorname{Pic}(E)$ in the sharp example, so primitivity is not claimed. All calculations and constructions above are derived directly; the only linked input is the local family whose proposed completion is being tested.
