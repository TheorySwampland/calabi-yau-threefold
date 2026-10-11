# Chern budget for a type-II contraction

Research date: 2026-10-12. This note gives a partial answer to the fixed-$c_2\cdot H$ question in [fixed-chern.md](fixed-chern.md). Let $X$ be a smooth strict projective Calabi–Yau threefold and $H$ an integral ample divisor. Write $c=c_2(X)\cdot H>0$. Among the exceptional divisors of primitive contractions to points, at most $c/2$ can be smooth del Pezzo surfaces of degree at least seven. When $c=12$, the stronger bound is **five**. The argument already works for ample $H$, so it applies to very ample $H$.

This does not bound the full Picard number. The stronger [reduced-divisor budget](reduced-type-ii-budget.md) now bounds all primitive type-II divisors by five at $c=12$ with $H$ very ample, including singular and nonnormal ones. Its [smooth refinement](logarithmic-type-ii-budget.md) bounds degree-six divisors by two. The correction below and the [smoothing budget](degree-six-smoothing-budget.md) remain valid alternative mechanisms; degree six has zero cost only in this particular direct correction.

## Nef correction

Let $E_1,\ldots,E_n$ be distinct smooth del Pezzo exceptional divisors of primitive type-II contractions on $X$, with $d_i=K_{E_i}^2$. They are pairwise disjoint. Indeed, a curve in $E_i\cap E_j$ would belong to both contracted extremal rays, making those rays equal. The same observation is recorded in [Nikulin, *Diagram Method for 3-Folds and its Application to Kähler Cone and Picard Number of Calabi–Yau 3-Folds*, Lemma 1.2.5](https://arxiv.org/pdf/alg-geom/9401010).

Every curve on $E_i$ belongs to its one contracted numerical ray. Adjunction gives $E_i|_{E_i}=K_{E_i}$, so there is a positive rational number $a_i$ such that

\[
H|_{E_i}\equiv a_i(-K_{E_i}).
\]

Set

\[
D=H+\sum_{i=1}^n a_iE_i.
\tag{1}
\]

For a curve inside $E_i$, one has $D\cdot C=0$. For a curve outside the union of the $E_i$, each $E_i\cdot C\geq0$, so $D\cdot C\geq H\cdot C>0$. Therefore $D$ is nef, and its null curves are exactly the curves in the selected exceptional divisors. Moreover disjointness gives

\[
\begin{aligned}
D^3
&=H^3+\sum_i\left(3a_iH^2E_i+3a_i^2HE_i^2+a_i^3E_i^3\right)\\
&=H^3+\sum_i a_i^3d_i>0,
\end{aligned}
\tag{2}
\]

because $H^2E_i=a_i^2d_i$, $HE_i^2=-a_id_i$ and $E_i^3=d_i$. Thus $D$ is also big. A sufficiently divisible multiple defines a birational contraction whose entire exceptional locus is the selected union.

The contracted rays are linearly independent: pairing a curve from each ray with the $E_j$ gives a diagonal matrix with nonzero negative diagonal. Consequently this simultaneous contraction has relative Picard rank $n$.

## Positive cost

Adjunction and the Noether formula on the rational surface $E_i$ give

\[
c_2(X)\cdot E_i=e(E_i)-K_{E_i}^2=12-2d_i.
\]

Since $c_2(X)$ is nonnegative on nef classes, applying [Miyaoka's Chern-class nonnegativity theorem](https://doi.org/10.2969/aspm/01010449) to (1) gives

\[
0\leq c_2(X)\cdot D
=c-\sum_i a_i(2d_i-12).
\]

Hence

\[
\boxed{\sum_i a_i(2d_i-12)\leq c.}
\tag{3}
\]

Restrict now to $d_i\geq7$. The classification of smooth del Pezzo surfaces and integrality of $H|_{E_i}$ give the following possibilities.

| Exceptional surface | Degree | Polarization restriction | Cost in (3) |
| --- | ---: | --- | ---: |
| $\mathbf P^2$ | $9$ | $k\mathcal O(1)$, $a_i=k/3$ | $2k$ |
| $\mathbf P^1\times\mathbf P^1$ | $8$ | $\mathcal O(k,k)$, $a_i=k/2$ | $2k$ |
| $\mathbb F_1$ | $8$ | $k(-K)$, $a_i=k$ | $4k$ |
| Degree-seven del Pezzo surface | $7$ | $k(-K)$, $a_i=k$ | $2k$ |

Here $k$ is a positive integer. In the last two cases, an anticanonical degree-one curve shows directly that $a_i$ is integral. Thus each selected divisor costs at least two, proving

\[
\boxed{n\leq\left\lfloor\frac c2\right\rfloor.}
\tag{4}
\]

## The endpoint at twelve

Suppose $c=12$ and there are six such divisors. Every term in (3) must then equal two and $c_2(X)\cdot D=0$. The nef and big divisor $D$ defines a nontrivial birational $c_2$-contraction of relative Picard rank six.

[Oguiso–Sakurai, *Calabi–Yau Threefolds of Quotient Type*, Theorem 3.4, printed pp. 26–27](https://arxiv.org/pdf/math/9909175#page=26) classifies every nontrivial birational $c_2$-contraction up to isomorphism of morphisms. Its four possibilities have source and target Picard ranks

\[
(24,3),\quad(36,9),\quad(12,3),\quad(4,1).
\]

Their relative ranks are therefore $21,27,9,3$; none is six. The theorem has no maximality requirement and does not merely classify the source up to a sequence of flops. It applies directly to the contraction defined by $D$, giving a contradiction. Thus

\[
\boxed{c_2(X)\cdot H=12
\quad\Longrightarrow\quad
\#\{\,\text{smooth type-II exceptional }E:K_E^2\geq7\,\}\leq5.}
\tag{5}
\]

No assumption on the fundamental group is needed for this argument.

## Degree-six obstruction

For a smooth degree-six del Pezzo exceptional divisor,

\[
c_2(X)\cdot E=0.
\]

In the correction (1), $a_i$ is a positive integer, because $E_i$ has anticanonical degree-one curves. If all selected divisors have degree six, the same construction gives

\[
\boxed{c_2(X)\cdot D=c,\qquad
D^3=H^3+6\sum_i a_i^3.}
\tag{6}
\]

Thus the correction simultaneously contracts all these independent exceptional rays while leaving the $c_2$ pairing unchanged. Very ampleness of the restrictions does not remove the issue: $-K_{E_i}$ itself is very ample in degree six.

The equality $c_2(X)\cdot E_i=0$ does not make $E_i$ a $c_2$-contraction divisor; $E_i$ is not nef. The corrected supporting divisor $D$ in (6) has positive pairing $c$, so the zero-pairing classification used at the endpoint does not apply.

This is an exact limitation of the direct pairing argument, not a construction of arbitrarily many degree-six divisors. The needed global information is supplied in [degree-six-smoothing-budget.md](degree-six-smoothing-budget.md): successive primitive smoothings preserve the pairing, and Euler bounds yield $6n<63c$ when the initial $H$ is very ample. Lower-degree type-II divisors, type-III contractions, small contractions and Picard directions unrelated to divisorial contractions remain outside these bounds. The full fixed-$c$ Picard-bound question remains open in this investigation.
