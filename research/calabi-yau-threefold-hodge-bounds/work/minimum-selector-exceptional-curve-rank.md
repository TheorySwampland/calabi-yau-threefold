# Exceptional curve rank of a minimum selector

Date: 2026-10-23. Status: new deduction from the actual minimum-selector restriction bound and orbifold Chern localization, pending separate mathematical review. Under the established high-volume Chern ceiling, the full-ring ample model has total generic transverse ADE rank at most five, at most four singular curve components, and at most five exceptional prime divisors. The statement allows monodromy, nonnormal exceptional divisors, singular image curves, and arbitrary special points. It does not bound isolated small exceptional curves or the Picard number of the target.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $H$ be an integral nef divisor attaining the minimum positive integral movable volume, and write

$$
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

Let

$$
f:X\longrightarrow Y,\qquad H\simeq f^*A
\tag{2}
$$

be its full-ring ample model, where $A$ is an actual ample Cartier line bundle. Assume

$$
V\ge730,\qquad 0\le c\le2V+24.
\tag{3}
$$

The Chern-poor interval satisfies the second condition automatically, while the high-Chern interval has this ceiling by [primary-canonical-image-scroll-exclusion.md](primary-canonical-image-scroll-exclusion.md). No freeness of $|H|$ is assumed.

Write $\Gamma_1,\ldots,\Gamma_b$ for the irreducible components of the one-dimensional singular locus of $Y$. At a general point of $\Gamma_i$, let $N_i$ be the geometric transverse ADE rank and let $G_i\subset\mathrm{SL}_2(\mathbf C)$ be the corresponding local group. Put $a_i=A\cdot\Gamma_i$. Then

$$
\boxed{
a_i\ge r-2,\qquad
\sum_{i=1}^{b}\left(N_i+1-\frac1{|G_i|}\right)
\le\frac{c}{r-2}\le6+\frac{72}{V}.
}
\tag{4}
$$

Consequently

$$
\boxed{
\sum_iN_i\le5,\qquad b\le4,\qquad
\#\operatorname{Exc}_{\mathrm{div}}(f)\le5.
}
\tag{5}
$$

There is no prime divisor mapping to a point, and every fibre of $f$ has dimension at most one. The possible nonempty multisets of generic ADE types are confined to the following finite list:

| Number of curve components | Possible generic ADE multiset |
| --- | --- |
| One | $A_1,A_2,A_3,A_4,A_5,D_4,D_5$ |
| Two | $A_1+A_1,\ A_1+A_2,\ A_1+A_3,\ A_2+A_2$ |
| Three | $A_1+A_1+A_1,\ A_1+A_1+A_2$ |
| Four | $A_1+A_1+A_1+A_1$ |

This is a restriction on generic transverse type, not an assertion that each listed configuration is realized or that its special fibres are classified.

If there are four curve components, write $t_i=a_i-(r-2)\ge0$. There is the stronger residual budget

$$
\boxed{
\widehat c_2(Y)A+\frac32\sum_{i=1}^4t_i
=\frac{c-2V+24}{2}\le24,
\qquad
\sum_{i=1}^4g(\Gamma_i^\nu)\le\sum_{i=1}^4t_i\le16.
}
\tag{6}
$$

Here $\Gamma_i^\nu$ denotes the smooth normalization. In particular four components force $c\ge2V-24$. Their singular-point complexity is not bounded by the normalization-genus statement.

## Minimum volume supplies the degree on each centre

The [positive-prime-degree note](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension) proves the needed geometry without assuming that the first complete system is free. The actual Cartier descent in (2) comes from descending adjacent sufficiently large basepoint-free powers of $H$. It is also recorded in [nef-big-locally-trivial-weight-cutoff.md](nef-big-locally-trivial-weight-cutoff.md#cartier-descent-and-tangent-pushforward).

Minimum volume gives

$$
h^0(X,H-E)\le1
\quad\text{for every nonzero effective divisor }E.
\tag{7}
$$

If a prime $E$ mapped to a point, then $H|_E$ would be trivial, so restriction could have rank at most one. Since $r\ge3$, this would give $h^0(H-E)\ge r-1\ge2$, contradicting (7). Thus no such prime exists. A two-dimensional fibre in a threefold would contain a prime divisor, so all fibres have dimension at most one.

For a prime $E$ dominating a curve $\Gamma$, restriction to $E$ has image dimension at least $r-1$. These sections come from $H^0(Y,A)$ and factor through $\Gamma$. Their pullbacks to $\Gamma^\nu$ remain independent. The elementary curve bound $h^0(M)\le\deg M+1$ therefore gives

$$
A\cdot\Gamma\ge r-2.
\tag{8}
$$

Every singular curve component has an exceptional divisor above it: a general transverse Du Val surface requires at least one exceptional curve in its smooth crepant resolution. Thus (8) applies to every $\Gamma_i$ in (4). Diagram monodromy does not change this conclusion.

## Localization in the required generality

The target $Y$ is projective Gorenstein canonical with $K_Y\sim0$. [Graf–Kirschner, *Finite quotients of three-dimensional complex tori*, Ann. Inst. Fourier 70 (2020), Lemma 5.8, p. 896](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=17) gives a local product of a smooth curve and a canonical surface singularity away from finitely many points. The surface singularity is Du Val. Their [Proposition 6.9, pp. 905–906](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=26) gives

$$
\widehat c_2(Y)A\ge0
\tag{9}
$$

for every ample line bundle on any projective klt threefold with numerically trivial canonical class. This positivity requires no global quotient presentation or uniform singularity assumption.

For clarity, the exact localization identity used here is

$$
\boxed{
c_2(X)f^*A
=\widehat c_2(Y)A+
\sum_i\left(N_i+1-\frac1{|G_i|}\right)(A\cdot\Gamma_i).
}
\tag{10}
$$

It is the general formula already established in [type-iii-chern-budget.md](type-iii-chern-budget.md#orbifold-localization), rather than only that note's application to smooth elliptic ruled divisors. Here is its slicing argument in the present scope.

Choose a sufficiently large integer $q$ and a general $T\in|qA|$ avoiding the finite exceptional set above and the singular or intersection points of the curve components. It meets each $\Gamma_i$ transversely in $q a_i$ points. Its pullback $\widetilde T$ is the minimal resolution of the resulting Du Val surface singularities. At each such point the exceptional tree has Euler number $N_i+1$, while the orbifold point has Euler contribution $1/|G_i|$. Hence

$$
c_2(\widetilde T)-\widehat c_2(T)
=\sum_iqa_i\left(N_i+1-\frac1{|G_i|}\right).
\tag{11}
$$

Adjunction on the smooth source and on the quotient surface charts gives

$$
c_2(\widetilde T)=q\,c_2(X)H+q^3A^3,
\qquad
\widehat c_2(T)=q\,\widehat c_2(Y)A+q^3A^3.
\tag{12}
$$

Subtracting and dividing by $q$ proves (10). The general slice avoids isolated singularities and special points, so they supply no additional correction to this degree-two pairing. No bound on the number or complexity of those points has been used or proved. Monodromy only permutes the geometric exceptional curves; every transverse slice still has the full ADE Euler correction.

## The absolute rank budget

Combine (8)–(10), using $r-2>0$, to obtain

$$
\sum_i\left(N_i+1-\frac1{|G_i|}\right)
\le\frac{c}{r-2}
=\frac{12c}{2V+c-24}.
\tag{13}
$$

For fixed $V>12$, the last expression increases with $c$. Substituting the ceiling in (3) gives

$$
\frac{12c}{2V+c-24}
\le\frac{12(2V+24)}{4V}
=6+\frac{72}{V}
\le6+\frac{36}{365}<\frac{13}{2}.
\tag{14}
$$

Every nontrivial ADE group has order at least two. If $N=\sum_iN_i$ and the singular curve locus is nonempty, then

$$
N+\frac b2
\le\sum_i\left(N_i+1-\frac1{|G_i|}\right)
<\frac{13}{2}.
\tag{15}
$$

Thus $N\ge6$ is impossible. Also each summand is at least $3/2$, so (14) gives $b\le4$. If the curve locus is empty, both conclusions are immediate.

At a general point of $\Gamma_i$, each global exceptional prime corresponds to a monodromy orbit in its $N_i$ geometric exceptional curves. Its number of such primes is therefore at most $N_i$. Since point-centred exceptional primes have already been excluded, this proves the final assertion of (5).

The finite type table uses the slightly stronger upper bound in (14), which is less than $63/10$. For fixed rank $N_i$, type $A_{N_i}$ has the smallest local charge; its value is $N_i+1-1/(N_i+1)$. A total rank of five on two or more curve components costs at least

$$
\left(1+1-\frac12\right)
+\left(4+1-\frac15\right)=\frac{63}{10},
\tag{16}
$$

and is excluded. Total rank five is therefore confined to one component, of type $A_5$ or $D_5$. The partitions of total rank at most four give precisely the remaining entries in the table. Types of rank at least six, including every $E$ type, are excluded.

## Four components leave a bounded residual

When $b=4$, the table forces four $A_1$ components, each of charge $3/2$. Set $t_i=a_i-(r-2)$. Equation (10) becomes

$$
\begin{aligned}
\widehat c_2(Y)A+\frac32\sum_i t_i
&=c-6(r-2)\\
&=\frac{c-2V+24}{2}.
\end{aligned}
\tag{17}
$$

Each term on the left is nonnegative, and (3) bounds the right side by twenty-four. Therefore $\sum t_i\le16$, and in particular $a_i\le r+14$.

Let $M_i=A|_{\Gamma_i^\nu}$ and $g_i=g(\Gamma_i^\nu)$. Its section space has dimension at least $r-1$ by the restriction argument. If it were special, the classical Clifford inequality would give

$$
r-1\le h^0(M_i)\le\frac{a_i}{2}+1\le\frac{r+16}{2}.
\tag{18}
$$

This is impossible for $r>18$. That range follows from (1), (3), and $c\ge0$, since $r\ge\lceil730/6\rceil=122$. Thus $H^1(M_i)=0$, and Riemann–Roch gives

$$
g_i=a_i+1-h^0(M_i)\le a_i-r+2=t_i.
\tag{19}
$$

Summing proves the genus assertion in (6). Only the normalization genus is controlled. Neither the arithmetic genus of a singular centre nor the number of its special points follows from (19).

## Scope of the remaining geometry

The bound concerns all exceptional divisors of this actual minimum-selector ample-model morphism, rather than only a selected disjoint configuration. It allows nonnormal exceptional surfaces, ramified diagram monodromy, singular curve centres, and intersecting centres because the Chern pairing is computed on a general surface away from their finitely many special points.

It does not bound the number or total numerical rank of isolated small exceptional curves. A one-dimensional fibre over an isolated singular point may have arbitrarily complicated curve support without appearing in (10). It also does not bound the Picard number of $Y$, the number of special points on its singular curves, or the total number of exceptional curves cut out on a surface $T$: the latter count contains the factors $q a_i$, which can grow with $V$.

Consequently (5) removes unbounded generic divisorial ADE rank from the remaining minimum-selector geometry. The global Hodge-sum problem still requires control of the target and of the residual small and special-point geometry; no absolute Hodge bound is asserted here.

## Period and centre follow-up

The [generic-period theorem](generic-period-orthogonality-and-semismall-genus.md) chooses a Hodge-equivalent source on which every semismall component cover is rational. The exact [semismall transfer](minimum-selector-semismall-hodge-transfer.md) therefore makes the Hodge-sum correction equal to the number of exceptional primes, at most five. Diagram folding has total ramification degree at most four. This does not bound the target intersection cohomology or unramified special fibres. For four transverse $A_1$ centres on arbitrary representatives, the [joint defect budget](four-a1-centre-defect-budget.md) strengthens the genus bound to the sum of normalization genus, intrinsic delta invariant and restricted complete-base length at most sixteen.
