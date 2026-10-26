# Interior lattice discreteness and boundary rationality

Date: 2026-10-27. Status: complete elementary deduction, pending separate mathematical review. A common denominator for the values of a homogeneous convex function at interior lattice points already forces the same denominator at boundary lattice points. No boundary arithmetic hypothesis is needed. This supplies the convex step required to use a big-divisor denominator theorem in place of the unrestricted Chern-floor input of [the earlier divisorial fan argument](uniform-sigma-lattice-fan.md).

## Result

Let $V$ be a finite-dimensional real vector space, let $\Gamma\subset V$ be a full lattice, and let $C\subset V$ be a closed full-dimensional convex cone. Put $U=\operatorname{Int}C$. Suppose that $f:C\to\mathbf R$ is finite, convex and positively homogeneous, so $f(tx)=tf(x)$ for $t\ge0$, and that

$$
\lim_{\epsilon\downarrow0}f(x+\epsilon A)=f(x)
\qquad(x\in C)
\tag{1}
$$

for one fixed $A\in U$. The function is continuous on $U$, as is automatic for a finite convex function there. No sign condition on $f$ or pointedness assumption on $C$ is required.

Let $q\in\mathbf Z_{>0}$ and assume only the interior lattice condition

$$
\boxed{f(u)\in q^{-1}\mathbf Z
\qquad(u\in U\cap\Gamma).}
\tag{2}
$$

Let $\mathscr S$ be the set of derivatives $df_x$ at points $x\in U$ where $f$ is differentiable. Then:

* Every $\ell\in\mathscr S$ belongs to $q^{-1}\Gamma^*$, where $\Gamma^*=\operatorname{Hom}(\Gamma,\mathbf Z)$.
* The supporting representation holds on the entire closed cone:

    $$
    \boxed{f(x)=\sup_{\ell\in\mathscr S}\ell(x)
    \qquad(x\in C).}
    \tag{3}
    $$

* Every boundary lattice value also belongs to $q^{-1}\mathbf Z$. More precisely,

    $$
    \boxed{f(u)\in q^{-1}\mathbf Z
    \quad\text{and}\quad
    f(u)=\ell_u(u)\text{ for some }\ell_u\in\mathscr S
    \qquad(u\in C\cap\Gamma).}
    \tag{4}
    $$

* For every finitely generated rational subcone $K\subset C$, there are finitely many $\ell_1,\ldots,\ell_t\in\mathscr S$ such that

    $$
    \boxed{f|_K=\max\{\ell_1,\ldots,\ell_t\}|_K.}
    \tag{5}
    $$

Thus the boundary values and the finite rational maximum are conclusions of (2), not additional premises. The zero-dimensional case is immediate; the proof below treats positive dimension.

## Interior gradient

Fix a basis $e_1,\ldots,e_d$ of $\Gamma$ and a differentiability point $x\in U$. Round the coordinates of $nx$ to obtain $p_n\in\Gamma$ with

$$
r_n:=p_n-nx=O(1).
\tag{6}
$$

For every $j$, both $p_n/n$ and $(p_n+e_j)/n$ lie in $U$ for all sufficiently large $n$, since they converge to its interior point $x$. The cone property then gives $p_n,p_n+e_j\in U\cap\Gamma$.

Differentiability at $x$ means that the error in the linear expansion is $o(\|h\|)$ uniformly as $h\to0$. Apply it to $h=r_n/n$ and $h=(r_n+e_j)/n$, whose norms are $O(1/n)$. Positive homogeneity gives

$$
\begin{aligned}
f(p_n+e_j)-f(p_n)
&=n\left[f\left(x+\frac{r_n+e_j}{n}\right)
         -f\left(x+\frac{r_n}{n}\right)\right]\\
&=df_x(e_j)+o(1).
\end{aligned}
\tag{7}
$$

By (2), every term on the left belongs to the closed discrete set $q^{-1}\mathbf Z$. Its limit therefore belongs to the same set. This holds for each basis vector, proving

$$
\boxed{df_x\in q^{-1}\Gamma^*.}
\tag{8}
$$

Only lattice points of $U$ were used. The differentiability point itself need not be rational.

## Supporting representation

For $\ell=df_x\in\mathscr S$, differentiation of $f(tx)=tf(x)$ at $t=1$ gives Euler's identity $\ell(x)=f(x)$. For any $y\in C$ and $0<t<1$, convexity gives

$$
f(x+t(y-x))\le(1-t)f(x)+tf(y).
$$

After subtracting $f(x)$, dividing by $t$, and taking $t\downarrow0$, one obtains

$$
\ell(y)\le f(y)\qquad(y\in C).
\tag{9}
$$

Thus every derivative is a global supporting linear form, including at boundary points.

Finite convex functions are locally Lipschitz and differentiable almost everywhere on their open domain. In particular, differentiability points are dense in $U$, and their gradients are uniformly bounded on each sufficiently small compact neighborhood in $U$. Given $y\in U$, choose differentiability points $x_i\to y$ in such a neighborhood and write $\ell_i=df_{x_i}$. Then

$$
\ell_i(y)=f(x_i)+\ell_i(y-x_i)\longrightarrow f(y).
\tag{10}
$$

Together with (9), this proves (3) for $y\in U$.

Now fix $y\in C$, possibly on its boundary. Since $A\in U$ and $C$ is a convex cone, $y+\epsilon A\in U$ for every $\epsilon>0$. By the interior representation, choose $\ell_\epsilon\in\mathscr S$ such that

$$
\ell_\epsilon(y+\epsilon A)
\ge f(y+\epsilon A)-\epsilon.
$$

Equation (9) applied to $A$ gives $\ell_\epsilon(A)\le f(A)$, hence

$$
\ell_\epsilon(y)
\ge f(y+\epsilon A)-\epsilon\bigl(1+f(A)\bigr).
\tag{11}
$$

The right side tends to $f(y)$ by (1). Inequality (9) supplies the reverse bound, so (3) holds on all of $C$. The fixed number $f(A)$ may be negative; this does not affect the limit in (11).

## Boundary lattice value

Let $u\in C\cap\Gamma$. By (8),

$$
\{\ell(u):\ell\in\mathscr S\}\subset q^{-1}\mathbf Z.
\tag{12}
$$

This set is nonempty, since differentiability points exist in $U$, and it is bounded above by the finite number $f(u)$. A finite real supremum of a nonempty subset of the discrete set $q^{-1}\mathbf Z$ is attained and belongs to that discrete set. Equation (3) therefore proves both assertions in (4).

There need not be only finitely many supporting forms globally. It is the discreteness of their values at the specified lattice point, together with finiteness of the supremum, that gives attainment.

By homogeneity, if $u\in C\cap V_{\mathbf Q}$ and $mu\in\Gamma$ for a positive integer $m$, then

$$
f(u)\in(qm)^{-1}\mathbf Z.
\tag{13}
$$

## Finite maximum on a rational subcone

Write $K=\sum_{j=1}^s\mathbf R_{\ge0}v_j\subset C$, choosing its generators $v_j\in\Gamma$ by clearing their individual denominators. The case $K=\{0\}$ is immediate. For $\ell\in\mathscr S$, define

$$
b(\ell)=\bigl(qf(v_j)-q\ell(v_j)\bigr)_{j=1}^s
\in\mathbf Z_{\ge0}^s.
\tag{14}
$$

Integrality follows from (4) and (8), and nonnegativity follows from (9). This is the first point where boundary lattice values are needed, and they have already been derived from the interior hypothesis.

Every subset of $\mathbf Z_{\ge0}^s$ has finitely many coordinatewise minimal elements. One direct proof successively extracts an infinite coordinatewise nondecreasing subsequence from any infinite sequence, one coordinate at a time; an infinite set of pairwise incomparable minimal elements is therefore impossible. Every vector of a given subset dominates a minimal vector of that subset, because the coordinate box below it is finite.

Choose $\ell_1,\ldots,\ell_t\in\mathscr S$ representing the minimal vectors of $\{b(\ell):\ell\in\mathscr S\}$. For every $\ell\in\mathscr S$, some $a$ satisfies $b(\ell_a)\le b(\ell)$ coordinatewise, equivalently

$$
\ell_a(v_j)\ge\ell(v_j)\qquad(1\le j\le s).
\tag{15}
$$

It follows that $\ell_a\ge\ell$ on all of $K$. Taking the supremum in (3) proves (5). The forms are rational because $q$ is an integer and $q\ell_a\in\Gamma^*$.

The regions where a particular $\ell_a$ is maximal are rational polyhedral cones, cut out inside $K$ by $(\ell_a-\ell_b)(x)\ge0$. Their common-face refinement gives a finite rational conical subdivision on which $f$ is linear. If $K$ is pointed, this is a finite rational polyhedral fan. No bound on the number of its cones or on their primitive lattice heights is asserted.

## Hypothesis and application boundary

Full-dimensionality is used to round in a basis of the whole lattice while staying in the interior, and to have derivatives that are linear forms on all of $V$. A lower-dimensional version works in $\operatorname{span}_{\mathbf R}C$ if that span is rational and $\Gamma\cap\operatorname{span}_{\mathbf R}C$ is used as its full lattice, with relative interior throughout. An empty ambient interior or a lattice of deficient rank would make (2) inadequate.

Radial continuity is used in (11). Finiteness and convexity alone allow an upward jump at a boundary face, which the interior supporting forms do not detect. Therefore that hypothesis cannot simply be dropped from the boundary claim. Continuity on the open interior does not replace it.

The gradient and value-discreteness statements also hold for a fixed real $q>0$. For that variant, the slopes lie in $q^{-1}\Gamma^*$ but need not be rational unless $q$ is rational. The regions of their finite maximum remain rational because the common factor $q^{-1}$ cancels in every comparison of two slopes. The integer case above is the one needed for a common Cartier-index multiplier.

Applied to a coefficient function $f_E(D)=\sigma_E(h^*D)$, this lemma requires a common denominator only for big integral classes. If that premise is supplied independently by actual finite big-divisor programs, the boundary denominator and finite rational maximum follow without any Chern-floor argument. The lemma does not itself establish the geometric interior denominator premise, construct a nef model, or bound a Hodge number. Those geometric steps must be supplied separately; the conclusion here is the exact interior-to-boundary arithmetic bridge.
