# Exceptional divisor degree in the excess-one case

Date: 2026-10-13. Status: derived numerical constraint, pending independent review. This note continues the [excess-one contraction argument](ample-bundle-excess-one-fiber.md), without assuming normality of its exceptional divisor.

## Statement

Let $Y$ be a smooth Fano variety with $\rho(Y)=1$, let $E$ be ample of rank $r=n-3$, and assume $\det E=-K_Y$ and $n\ge11$. Suppose the minimum anticanonical degree of a free rational curve is $\ell=r+1$. Write $p:P=\mathbf P_Y(E)\to Y$ for the quotient projectivization and $\xi=\mathcal O_P(1)$.

The [minimal-lift comparison](ample-bundle-minimal-lift-comparison.md) makes

$$
D=(r+1)\xi+p^*K_Y
$$

nef and supporting for the second contraction $\varphi:P\to Z$. The [excess-one argument](ample-bundle-excess-one-fiber.md) makes this contraction divisorial. Let $A$ be its prime exceptional divisor, and write

$$
A\in|b\xi-p^*L|,
\qquad b>0.
$$

Here $A$ dominates $Y$, and $b$ is its relative degree. For a general curve $C$ in the chosen unsplit minimal dominating family and any minimal lift $\widetilde C$, one has

$$
L\cdot C=b+1,
\qquad A\cdot\widetilde C=-1.
\tag{1}
$$

Consequently, as rational divisor classes,

$$
A+\xi=\frac{b+1}{r+1}D.
\tag{2}
$$

In particular, $-A$ and $\xi$ are numerically equivalent over $Z$. This conclusion holds for every $b$; it does not by itself prove $b=1$.

## Restriction to a minimal curve

Let $f:\mathbf P^1\to Y$ normalize a general curve $C$ in the family. Positivity and total degree $r+1$ give

$$
f^*E\simeq\mathcal O(2)\oplus\mathcal O(1)^{\oplus(r-1)}.
$$

Put $a=\deg f^*L$. A defining section of $A$ is a section of $\operatorname{Sym}^bE\otimes L^{-1}$. On $\mathbf P^1$, its component containing $k$ copies of the $\mathcal O(2)$ summand and $b-k$ copies of the $\mathcal O(1)$ summand has degree

$$
b+k-a.
$$

Components of negative degree vanish. If $x$ denotes the coordinate belonging to the $\mathcal O(2)$ summand, the restricted equation is therefore divisible by $x^{a-b}$ whenever $a>b$.

The contracted minimal lifts have $\xi\cdot\widetilde C=1$. Negativity of the prime exceptional divisor on its extremal ray gives

$$
0>A\cdot\widetilde C=b-a,
$$

so $a-b\ge1$.

The divisor $A$ is integral and dominates $Y$. Its generic fiber is reduced, and it is geometrically reduced because the ground field $\mathbf C(Y)$ has characteristic zero. Thus its fibers over a nonempty open subset of $Y$ are geometrically reduced. Choose $C$ meeting this open set. In a general fiber over $C$, the equation $x=0$ defines the hyperplane of minimal quotient directions. Since the fiber of $A$ is reduced, this hyperplane has multiplicity one in its defining equation. The divisibility above forces $a-b\le1$.

Combining the inequalities gives $a=b+1$ and proves (1). Since $\rho(Y)=1$ and $\operatorname{Pic}(Y)$ is torsion free, equality of degrees on $C$ gives

$$
L=\frac{b+1}{r+1}(-K_Y)
\quad\text{in }\operatorname{Pic}(Y)\otimes\mathbf Q,
$$

which proves (2).

## Behavior along the curve

Equation (1) gives a useful more precise restriction. On $\mathbf P_{\mathbf P^1}(f^*E)$ let

$$
B=\mathbf P_{\mathbf P^1}\bigl(\mathcal O(1)^{\oplus(r-1)}\bigr)
\simeq\mathbf P^1\times\mathbf P^{r-2}.
$$

The pullback of $A$ contains $B$ with multiplicity one. If $R$ is the residual divisor, then

$$
[R]=(b-1)(\xi-q^*\mathcal O_{\mathbf P^1}(1)),
\qquad
R|_B\in\bigl|\operatorname{pr}_2^*\mathcal O_{\mathbf P^{r-2}}(b-1)\bigr|.
$$

The last section is nonzero. In coordinates, the term of the equation linear in $x$ is $xP_{b-1}(u)$, where $P_{b-1}$ is independent of the point of $\mathbf P^1$ and is not the zero polynomial. Hence a general constant minimal quotient direction $u$ avoids $R$ along the whole curve. The corresponding minimal lift lies entirely in the smooth locus of $A$: the vertical derivative in the $x$ direction never vanishes there.

This does not exclude the horizontal nonnormal locus identified in the earlier note. For $b>1$, that locus can meet the family of quotient directions along the fixed degree-$b-1$ hypersurface $P_{b-1}=0$, while general minimal lifts avoid it. Thus smoothness along a general contracted minimal curve cannot alone establish normality of $A$.

## Maximal general fiber

There is a direct closure when a general fiber of $A\to\varphi(A)$ has dimension $n=r+3$:

$$
\dim F=n\quad\Longrightarrow\quad b=1.
\tag{3}
$$

Choose an irreducible component $F_0$ of a general fiber meeting the smooth locus of $A$. Such a component exists because that smooth locus is dense in $A$ and dominates $\varphi(A)$. The restriction $p|_{F_0}$ is finite; since $\dim F_0=\dim Y$, it is surjective. Over a nonempty open subset of $Y$ this finite map is étale.

Choose $z\in F_0$ in the smooth locus of $A$, with $y=p(z)$ general, and with $p|_{F_0}$ étale at $z$. The geometric fibers of $A$ over this open subset of $Y$ are reduced unions of $b$ distinct hyperplanes. After a finite étale base change these hyperplanes vary separately, so a point belonging to two of them lies in the singular locus of $A$.

For every minimal curve $C$ through $y$, étaleness at $z$ ensures that $F_0\times_Y C$ has a curve through $z$ dominating $C$. Let $B$ normalize a projective irreducible component of this curve, and let $e$ be its degree over the normalization of $C$. Its image in $P$ is contracted by $\varphi$. Hence $D\cdot B=0$ and

$$
\deg\xi|_B=e.
$$

The quotient defining the map $B\to P$ is therefore a degree-$e$ line quotient of the pullback of $\mathcal O(2)\oplus\mathcal O(1)^{\oplus(r-1)}$. The degree-$2e$ summand has zero map to this quotient, since their Hom line bundle has degree $-e$. Thus $z$ lies in the hyperplane $H_C(y)$ of minimal quotient directions associated with $C$.

This holds for every minimal curve through $y$. The minimal-lift locus equals $A$, so these hyperplanes exhaust the hyperplanes in $A_y$. Therefore $z$ belongs to all $b$ of them. If $b>1$, it lies in the intersection of two local branches of $A$ and is singular, contradicting its choice. This proves (3).

No classification of Mukai pairs of corank four or normality of a general contraction fiber is used in this argument. The conclusion invokes the previously proved relative-degree-one splitting, and the [Mukai split bundle reduction](mukai-split-bundle-rank-reduction.md) then bounds the resulting threefolds.

## Use in the remaining contraction

The ray has length $r$, and its general exceptional fiber has dimension between $r$ and $r+3$. For the submaximal case, in which that dimension is $r+1$, (1) fixes the exceptional intersection parameter to $1$ in [Dewer, *Divisorial Mori contractions of submaximal length*](https://arxiv.org/abs/2411.17549). It eliminates the alternative parameter $2$ before addressing the normality or reducibility of the fiber. The separate [linear-fiber note](ample-bundle-excess-one-linear-fiber.md) develops the geometric consequence and the case of minimum-dimensional general fibers.

Together with that note, (3) leaves only general fiber dimension $r+2$ in the unresolved excess-one branch; the smooth-general-fiber subcase is also settled there. No deduction for the excess-two branch $\ell=r+2$ is claimed here.

The argument here introduces no hypothesis that the fundamental line bundle of $Y$ is globally generated, that the Fano index equals the minimum free degree, or that the exceptional divisor is normal.
