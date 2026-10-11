# Logarithmic budget for a type-II contraction

Research date: 2026-10-12. This note proves a bound for **all smooth primitive type-II exceptional divisors on a fixed smooth projective Calabi–Yau threefold**, including the degrees at most six that are not controlled by the direct correction in [type-ii-chern-budget.md](type-ii-chern-budget.md). The proof uses logarithmic generic semipositivity and Bogomolov's inequality for a mixed nef polarization; it requires no smoothing.

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be an integral ample divisor, and put $c=c_2(X)\cdot H>0$. If $E_1,\ldots,E_n$ are distinct smooth exceptional divisors of primitive type-II contractions, write

\[
d_i=K_{E_i}^2,
\qquad
H|_{E_i}\equiv a_i(-K_{E_i}),
\qquad a_i\in\mathbf Q_{>0}.
\]

Then

\[
\boxed{\sum_i a_i d_i\leq\frac32c.}
\tag{1}
\]

If equality holds for a nonempty collection, **every $E_i$ is $\mathbf P^2$**. If $H$ is very ample, each summand is at least three, giving

\[
\boxed{n\leq\left\lfloor\frac c2\right\rfloor.}
\tag{2}
\]

At $c=12$, the equality case and the classification of birational $c_2$-contractions improve this to

\[
\boxed{n\leq5.}
\tag{3}
\]

These are deductions from the cited theorems, rather than statements quoted verbatim from them. They do not bound the full Picard number.

## Nef support

Primitivity means that the numerical image of the curves on $E_i$ is one-dimensional. Adjunction gives $E_i|_{E_i}=K_{E_i}$, and therefore the restriction of every divisor class on $X$ to $E_i$ is numerically proportional to $K_{E_i}$. In particular the positive rational coefficient $a_i$ above exists.

The divisors $E_i$ are pairwise disjoint. Indeed, a nonempty intersection of distinct divisors on a smooth threefold contains a curve. Its nonzero numerical class would lie in both contracted extremal rays, so those rays would coincide, contradicting the irreducibility of the exceptional divisor of a primitive divisorial contraction. This disjointness statement is also recorded in [Nikulin, Lemma 1.2.5](https://arxiv.org/pdf/alg-geom/9401010).

Set

\[
B=\sum_i E_i,
\qquad
D=H+\sum_i a_iE_i.
\tag{4}
\]

For every curve contained in $E_i$ one has $D\cdot C=0$. For any other curve, effectivity of the $E_i$ gives $D\cdot C\geq H\cdot C>0$. Thus $D$ is nef and $D|_{E_i}\equiv0$ for every $i$. Moreover

\[
D^3=H^3+\sum_i a_i^3d_i>0,
\tag{5}
\]

so $D$ is big. A common multiple can be used whenever an integral nef divisor is required below.

## Logarithmic inequality

Because $B$ is a disjoint union of smooth divisors, the logarithmic cotangent sheaf

\[
\mathcal V=\Omega_X^1(\log B)
\]

is a vector bundle of rank three. Let $A$ be any integral ample divisor and put $\alpha=D\cdot A$. This is a nonzero movable curve class: it is a limit of complete intersections of ample classes, and $D^2A>0$.

The smooth pair $(X,B)$ is log canonical and $K_X+B=B$ is effective. [Campana–Păun, *Foliations with Positive Slopes and Birational Stability of Orbifold Cotangent Bundles*, Theorem 1.3, p. 3](https://arxiv.org/pdf/1508.02456) therefore gives nonnegative $\alpha$-degree for every torsion-free quotient of $\mathcal V$. Here the boundary coefficients are all one, so the orbifold cotangent bundle is the ordinary logarithmic cotangent bundle and no nontrivial adapted cover is needed. On the other hand,

\[
c_1(\mathcal V)\cdot\alpha=B\cdot D\cdot A=0.
\]

Consequently $\mathcal V$ is slope-semistable for the mixed nef polarization $(D,A)$, with slope zero.

[Langer, *On Boundedness of Semistable Sheaves*, Theorem 3.13, p. 8](https://arxiv.org/pdf/2107.03125) applies directly: in characteristic zero, for a slope-semistable torsion-free sheaf and a nef tuple $(D_1,\ldots,D_{n-1})$ with numerically nonzero product,

\[
\Delta(\mathcal V)\cdot D_2\cdots D_{n-1}\geq0.
\]

Taking $(D_1,D_2)=(D,A)$ gives $\Delta(\mathcal V)\cdot A\geq0$. No restriction theorem or limiting Harder–Narasimhan argument is needed.

The residue sequence

\[
0\longrightarrow\Omega_X^1\longrightarrow\mathcal V
\longrightarrow\bigoplus_i\mathcal O_{E_i}\longrightarrow0
\]

and the equalities $c_1(X)=0$, $E_iE_j=0$ for $i\ne j$ give

\[
c_1(\mathcal V)=B,
\qquad
c_2(\mathcal V)=c_2(X)+\sum_iE_i^2.
\]

Since $\Delta(\mathcal V)=6c_2(\mathcal V)-2c_1(\mathcal V)^2$, we have proved

\[
\Gamma:=6c_2(X)+4\sum_iE_i^2
\quad\text{satisfies}\quad
\Gamma\cdot A\geq0
\quad\text{for every ample }A.
\tag{6}
\]

In particular $\Gamma\in\overline{\mathrm{NE}}(X)$. Taking $A=H$ and using $HE_i^2=-a_id_i$ yields (1).

## Equality

If equality holds in (1), then $\Gamma\cdot H=0$. A nonzero class in the closed cone of curves has strictly positive intersection with an ample divisor, hence $\Gamma\equiv0$.

Adjunction and the Noether formula on the rational surface $E_j$ give

\[
c_2(X)\cdot E_j=12-2d_j.
\]

Pairing (6) with $E_j$ therefore gives

\[
0=\Gamma\cdot E_j
=6(12-2d_j)+4d_j
=72-8d_j.
\tag{7}
\]

Thus $d_j=9$, so every $E_j$ is $\mathbf P^2$. In particular (1) is strict whenever the selected collection contains a smooth exceptional divisor other than $\mathbf P^2$.

## Very ample restriction

Assume now that $H$ is very ample. Its restriction to each $E_i$ is very ample as a line bundle. The resulting minimum weights are as follows.

| Exceptional surface | Degree $d_i$ | Minimum $a_i$ | Minimum $a_id_i$ |
| --- | ---: | ---: | ---: |
| Degree-one del Pezzo | 1 | 3 | 3 |
| Degree-two del Pezzo | 2 | 2 | 4 |
| Degree-three del Pezzo | 3 | 1 | 3 |
| Degree-four del Pezzo | 4 | 1 | 4 |
| Degree-five del Pezzo | 5 | 1 | 5 |
| Degree-six del Pezzo | 6 | 1 | 6 |
| Degree-seven del Pezzo | 7 | 1 | 7 |
| $\mathbb F_1$ | 8 | 1 | 8 |
| $\mathbf P^1\times\mathbf P^1$ | 8 | $1/2$ | 4 |
| $\mathbf P^2$ | 9 | $1/3$ | 3 |

For $d_i\leq7$ and for $\mathbb F_1$, an anticanonical degree-one curve forces $a_i$ to be integral. The only additional lower bounds needed are elementary. For a smooth del Pezzo surface of degree $d$, Kodaira vanishing and Riemann–Roch give

\[
h^0(E,-aK_E)=1+\frac{d\,a(a+1)}2.
\]

When $d=1$, $a=1$ gives only two sections, and $a=2$ would embed $E$ as a smooth quartic surface in $\mathbf P^3$, contradicting adjunction. When $d=2$, $a=1$ gives three sections and would embed $E$ into $\mathbf P^2$, which is impossible. For $\mathbf P^1\times\mathbf P^1$, proportionality and integrality give $H|_E=\mathcal O(k,k)$ and $a=k/2$. For $\mathbf P^2$, they give $H|_E=\mathcal O(k)$ and $a=k/3$, with $k\geq1$.

Each weight is therefore at least three, proving (2). At $c=12$, any collection containing a non-plane divisor has integer total weight at most seventeen and hence at most five members.

If there were six smooth primitive type-II exceptional divisors at $c=12$, every weight would equal three and equality would hold in (1). By (7), all six would be planes, with $H|_{E_i}=\mathcal O_{\mathbf P^2}(1)$. The divisor $D=H+\frac13\sum_iE_i$ then satisfies

\[
c_2(X)\cdot D=12+\frac13\sum_{i=1}^6(-6)=0.
\]

Its associated birational contraction has relative Picard rank six: the contracted curve classes are independent, as pairing them with the $E_i$ gives a diagonal matrix with nonzero diagonal. [Oguiso–Sakurai, Theorem 3.4](https://arxiv.org/pdf/math/9909175#page=26) classifies nontrivial birational $c_2$-contractions and gives only relative ranks $21,27,9,3$; see the detailed application in [type-ii-chern-budget.md](type-ii-chern-budget.md). Rank six is excluded, proving (3).

For a collection of a single degree at $c=12$, the strictness in (7) gives the sharper counts

\[
\begin{array}{c|rrrrrrr}
d&1&2&3&4&5&6&7\\\hline
\text{maximum number}&5&4&5&4&3&2&2.
\end{array}
\]

In particular the degree-six bound improves to **two**, superseding the weaker Euler-based count in [degree-six-smoothing-budget.md](degree-six-smoothing-budget.md).

## Null nef class

The same argument also controls nef classes annihilated by $c_2(X)$, without assuming semiampleness. Let $F$ be any real nef divisor class with $c_2(X)\cdot F=0$. Primitivity gives $F|_{E_i}\equiv b_i(-K_{E_i})$ with $b_i\geq0$. Since $\Gamma$ is pseudoeffective and $F$ is nef,

\[
0\leq\Gamma\cdot F
=4\sum_iE_i^2F
=-4\sum_i b_id_i\leq0.
\]

Thus every $b_i$ is zero:

\[
\boxed{F\text{ nef},\quad c_2(X)\cdot F=0
\quad\Longrightarrow\quad F|_{E_i}\equiv0\text{ for every smooth primitive type-II }E_i.}
\]

In particular, adding a $c_2$-null nef direction to a polarization cannot increase its restriction coefficient on these exceptional divisors.

## Smoothing coefficient

The corrected nef divisor in (4) has

\[
c_2(X)\cdot D=c+\sum_i a_i(12-2d_i)
\le c+10\sum_i a_id_i\le16c.
\]

The first equality uses the smooth-surface Noether calculation above, and $12-2d_i\le10d_i$ for $d_i\ge1$. Thus the lower-degree correction cannot increase the Chern pairing arbitrarily on one fixed model with fixed initial $c$. Whenever a compatible smoothing extends this descended polarization, flat Riemann–Roch preserves its corrected pairing.

This does not control an arbitrarily long chain of transitions. At the level of numerical transition rules, repeating a degree-three contraction with $a=1$ permits

\[
c_n=12+6n,\qquad e_n=e_0-24n,\qquad H_n^3=H_0^3+3n.
\]

For $H_0^3$ a positive multiple of six, the congruence $2H_n^3+c_n\equiv0\pmod{12}$ holds. The weight inequality $3\le3c_n/2$ also holds. An arbitrarily long finite path of length $N$ can satisfy Hodge positivity by taking $e_0=0$ and

\[
h^{1,1}_n=N+1-n,\qquad h^{2,1}_n=N+1+11n
\quad(0\le n\le N).
\]

These are formal numerical data, not constructed Calabi–Yau varieties. They show why the one-model contraction budget and the factor-sixteen Chern increase do not by themselves close an induction on Picard number. A uniform terminal bound or an additional geometric restriction on such paths is still needed.

## Scope

The logarithmic proof of (1) works already for ample $H$; very ampleness is used only for the minimum weights in the table. Neither the proof nor the equality classification requires a smoothing or simple connectedness.

The argument concerns smooth primitive type-II divisors on the given model. It does not yet cover singular del Pezzo exceptional divisors, type-III contractions, small contractions, or divisor classes not accounted for by such exceptional loci. Consequently it does not prove a bound for the whole Picard number or for both Hodge numbers.

The proof deliberately uses the exact Campana–Păun and Langer statements above. It does not invoke the older general logarithmic Chern inequality whose proof has a documented gap.
