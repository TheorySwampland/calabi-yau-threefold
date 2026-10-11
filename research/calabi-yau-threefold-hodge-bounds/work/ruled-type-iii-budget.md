# Chern budget for a ruled type-III divisor

Research date: 2026-10-12. This note controls a class of positive-genus type-III directions left open by [type-iii-chern-budget.md](type-iii-chern-budget.md). The exceptional divisors may have arbitrarily large base genus, but must be pairwise disjoint smooth projective-line bundles. An elementary transform of the tangent bundle gives a positive charge after allowing, and estimating, its slope instability.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be an integral ample divisor, and put $c=c_2(X)H$. Let $E_1,\ldots,E_n$ be pairwise disjoint exceptional divisors of primitive type-III contractions. Assume each ruling

\[
p_i:E_i\longrightarrow C_i
\]

is a smooth $\mathbf P^1$-bundle and $g_i=g(C_i)\geq1$. For a ruling fibre $F_i$, put

\[
d_i=H F_i,\qquad s_i=\frac{H^2E_i}{d_i},\qquad t_i=g_i-1.
\]

Then $d_i,s_i$ are positive integers, $t_i\geq0$, and, for a nonempty collection,

\[
\boxed{\sum_i s_i<\frac95c.}
\tag{1}
\]

In particular $c=12$ permits at most **21** such divisors. Their fibre classes are independent, so this is also a bound for the dimension of their span in $N_1(X)$. Very ampleness is not needed. For genus one alone, the sharper existing orbifold estimate should be used instead.

The result is a derived consequence of Campana–Păun semipositivity and Langer's mixed-nef Bogomolov inequality. It does not control intersecting configurations, singular fibres, nonnormal divisors, small contractions, or the whole Picard number.

## Nef correction

On $E_i$, write

\[
S_i^2=-e_i,\quad S_iF_i=1,\quad F_i^2=0,\quad
H|_{E_i}\equiv d_iS_i+b_iF_i.
\]

Here $b_i,d_i,e_i$ are integers. The ruled-surface formulas give

\[
\begin{aligned}
K_{E_i}&\equiv-2S_i+(2t_i-e_i)F_i,\\
s_i&=2b_i-d_ie_i>0,\\
H E_i^2&=-s_i+2d_it_i,\\
E_i^3&=-8t_i.
\end{aligned}
\tag{2}
\]

Set

\[
D=H+\sum_i\frac{d_i}{2}E_i.
\]

Adjunction and (2) give

\[
D|_{E_i}\equiv\left(\frac{s_i}{2}+d_it_i\right)F_i.
\tag{3}
\]

This is nef and has positive degree on every horizontal curve. Outside the exceptional divisors, the correction has nonnegative intersection with every curve. Thus $D$ is nef and big, and its null curves are exactly the ruling fibres.

Define

\[
u_i=\frac34d_i^2s_i+\frac12d_i^3t_i,
\qquad T_i=d_i\left(\frac{s_i}{2}+d_it_i\right).
\]

Disjointness and (2)–(3) imply

\[
U:=D^2H=D^3=H^3+\sum_i u_i>\sum_i u_i>0,
\qquad
\left(\sum_iE_i\right)DH=\sum_iT_i.
\tag{4}
\]

All denominators in $D$ can be cleared when applying statements formulated for integral nef divisors.

## Elementary transform

Let $j_i:E_i\hookrightarrow X$ denote inclusion, and form the surjection

\[
\Omega_X^1\longrightarrow\bigoplus_i j_{i*}\Omega^1_{E_i/C_i}.
\]

It is the composite of the conormal quotient and the relative cotangent quotient. The latter is a line bundle because $p_i$ is smooth. As the divisors are disjoint, its kernel $\mathcal W$ is locally free: locally the elementary transform replaces one basis vector by a local equation of $E_i$ times that vector.

Put $\mathcal V=\mathcal W^*$. Dualizing the elementary-transform sequence gives

\[
0\longrightarrow T_X\longrightarrow\mathcal V
\longrightarrow\bigoplus_i j_{i*}p_i^*\omega_{C_i}
\longrightarrow0.
\tag{5}
\]

Indeed the residue line is

\[
(\Omega^1_{E_i/C_i})^*\otimes\mathcal O_{E_i}(E_i)
=\omega_{E_i/C_i}^{-1}\otimes\omega_{E_i}
=p_i^*\omega_{C_i}.
\]

The volume form identifies $T_X\simeq\Omega_X^2$, a quotient of $(\Omega_X^1)^{\otimes2}$. By [Campana–Păun, Theorem 1.3 with zero boundary](https://arxiv.org/pdf/1508.02456v4#page=3), every torsion-free quotient of $T_X$ has pseudoeffective determinant. The same is true for every torsion-free quotient $\mathcal Q$ of $\mathcal V$: its subsheaf $\operatorname{im}(T_X\to\mathcal Q)$ has the same generic rank and pseudoeffective determinant, and the divisorial difference of determinants is effective.

Consequently every Harder–Narasimhan slope of $\mathcal V$ for the mixed nef polarization $(D,H)$ is nonnegative. Unlike the type-II argument, their total degree need not vanish; the next section controls precisely this error.

From (5), or from the defining elementary transform, one obtains

\[
\begin{aligned}
c_1(\mathcal V)&=\sum_iE_i,\\
c_2(\mathcal V)&=c_2(X)+\sum_i\left(E_i^2-j_{i*}p_i^*K_{C_i}\right).
\end{aligned}
\]

Here $j_{i*}p_i^*K_{C_i}$ denotes the codimension-two class of that divisor on $E_i$. Therefore

\[
\boxed{\Delta(\mathcal V)H
=6c-4\sum_i(s_i+d_it_i).}
\tag{6}
\]

The subtraction of the base canonical class is the new contribution. Ordinary logarithmic differentials have a different genus term and do not yield this estimate.

## Slope error

For completeness, the precise rank-three estimate needed here is derived directly. Let $\mathcal Q_\alpha$ be the torsion-free Harder–Narasimhan factors of $\mathcal V$ for $(D,H)$, with ranks $r_\alpha$ and slopes

\[
\mu_\alpha=\frac{c_1(\mathcal Q_\alpha)DH}{r_\alpha}\geq0.
\]

Put $T=\sum_\alpha r_\alpha\mu_\alpha=c_1(\mathcal V)DH$. [Langer, Theorem 3.13](https://arxiv.org/pdf/2107.03125v2#page=8), applied to the ordered nef tuple $(D,H)$, gives $\Delta(\mathcal Q_\alpha)H\geq0$. The discriminant identity for a filtration and Hodge index on a smooth surface in a sufficiently ample multiple of $H$ then give

\[
\begin{aligned}
\Delta(\mathcal V)H
&\geq-\sum_{\alpha<\beta}r_\alpha r_\beta
\left(\frac{c_1(\mathcal Q_\alpha)}{r_\alpha}
-\frac{c_1(\mathcal Q_\beta)}{r_\beta}\right)^2H\\
&\geq-\frac{\sum_{\alpha<\beta}r_\alpha r_\beta
(\mu_\alpha-\mu_\beta)^2}{D^2H}\\
&=-\frac{3\sum_\alpha r_\alpha\mu_\alpha^2-T^2}{U}
\geq-\frac{2T^2}{U}.
\end{aligned}
\tag{7}
\]

The last inequality uses $r_\alpha\geq1$, $\mu_\alpha\geq0$, and $\sum r_\alpha\mu_\alpha=T$, which imply $\sum r_\alpha\mu_\alpha^2\leq T^2$. This argument does not assume semistability of $\mathcal V$ itself or any restriction theorem for mixed polarizations.

## Positive charge

Equations (4), (6), and (7) yield

\[
6c\geq4\sum_i(s_i+d_it_i)-\frac{2(\sum_iT_i)^2}{U}.
\]

Since $U>\sum_i u_i$, weighted Cauchy–Schwarz gives the strict inequality

\[
6c>\sum_i\left(4s_i+4d_it_i-\frac{2T_i^2}{u_i}\right).
\tag{8}
\]

Writing $x_i=d_it_i/s_i\geq0$, the summand is

\[
s_i\left(4+4x_i-
\frac{2(\tfrac12+x_i)^2}{\tfrac34+\tfrac12x_i}\right)
=s_i\frac{\tfrac52+3x_i}{\tfrac34+\tfrac12x_i}
\geq\frac{10}{3}s_i.
\]

Thus $6c>\tfrac{10}{3}\sum_i s_i$, proving (1). The ruling fibres are independent because $E_iF_j=-2\delta_{ij}$.

## Scope of the remaining gap

This supplies a numerical rank charge for pairwise disjoint smooth bundles over curves of every positive genus. It removes the formerly uncontrolled positive-genus Chern increase in this specific case without passing the polarization through a contraction or a smoothing.

For intersecting exceptional divisors, the simultaneous elementary transform and its Chern calculation acquire intersection terms, so the diagonal estimate (4) does not apply directly. However, [the common-face extraction theorem](intersecting-type-iii-extraction.md) shows that distinct smooth primitive type-III divisors with positive-genus bases in one birational contraction face have a forest as their intersection graph. Partitioning it into two disjoint subcollections transfers the present bundle bound, giving at most $42$ chosen independent rays when $c=12$. The same note gives a fixed polarized example showing why this extraction cannot be asserted for the full collection of divisors without the common-face hypothesis.

For conic bundles with ordinary singular fibres, [the reflexive transform calculation](conic-type-iii-transform.md) identifies the extra discriminant term, but its sign does not yield the present positive charge. Within one birational face and with positive-genus bases, the divisors having such fibres are pairwise disjoint leaves; they therefore satisfy [the general adjoint weighted budget](adjoint-conic-budget.md#general-conic-weight) directly. A uniform lower bound for those weights, and a bound for the full Picard number including independent small-contraction directions, remain unresolved.
