# Reflexive cotangent duality defect

Date: 2026-10-16. Status: new deduction from the accepted canonical residual and section bounds, pending separate independent review.

## Result

Let $g:X\to Y$ be the endpoint in [Null-prime wall elimination](null-prime-wall-elimination.md). Thus $Y$ is a normal projective $\mathbf Q$-factorial canonical threefold, $K_Y\sim0$, and $X$ is a simply connected smooth projective crepant Calabi–Yau source. The nef Cartier divisor $D$ is cohomologically $1$-ample and satisfies

$$
\nu(D)=2,\qquad c_2(X)g^*D=0,\qquad \kappa(Y,D)=-\infty.
$$

No prime divisor of $Y$ has zero $D^2$ pairing. Put

$$
R=\operatorname{rad}q_D,\qquad q_D(A,B)=DAB,\qquad
W=\mathbf RD+R,
$$

and write $\Omega_Y^{[p]}=(\Omega_Y^p)^{**}$. Then

$$
\boxed{\Omega_Y^{[1]}\text{ and }\Omega_Y^{[2]}
\text{ are maximal Cohen–Macaulay}.}
\tag{1}
$$

In particular,

$$
\mathcal E xt_Y^i(\Omega_Y^{[p]},\mathcal O_Y)=0
\qquad(p=1,2,\ i>0).
\tag{2}
$$

Fix a norm on the Cartier radical lattice. There are constants $A,B>0$ such that

$$
\boxed{
H^q\bigl(Y,\Omega_Y^{[p]}(mD+M)\bigr)=0
\quad\text{if }|m|\ge A\|M\|+B,
}
\tag{3}
$$

for every integral Cartier $M\in R$, every $0\le p,q\le3$, with $\Omega_Y^{[0]}=\Omega_Y^{[3]}=\mathcal O_Y$.

Every isolated singularity of $Y$ is infinitesimally rigid. Consequently $Y$ has no isolated singularity that is a local complete intersection; in particular it has no isolated hypersurface or isolated cDV singularity.

These conclusions do not bound $\dim R$ or prove semiampleness. In (1), maximal Cohen–Macaulay does not mean locally free.

## Accepted input

The [radical-twist calculation](radical-twist-acyclicity.md#two-parameter-euler-characteristic) supplies

$$
\chi\bigl(Y,\Omega_Y^{[1]}(mD+M)\bigr)=0
\qquad(m\in\mathbf Z,\ M\in R\text{ Cartier}).
\tag{4}
$$

The [endpoint section theorem](null-prime-wall-elimination.md#a-finite-total-of-twisted-differential-sections) bounds the total of twisted one- and two-form sections over all downstairs line-bundle classes with zero $D^2$ pairing. In particular,

$$
H^0\bigl(Y,\Omega_Y^{[2]}(mD)\bigr)=0
\qquad(m\gg0).
\tag{5}
$$

Here the downstairs section space is identified with its smooth-source space by extension of reflexive differentials. The volume form identifies

$$
(\Omega_Y^{[1]})^*\simeq\mathcal T_Y\simeq\Omega_Y^{[2]}.
\tag{6}
$$

The quantitative bounds and the section strip in [Uniform radical acyclicity](uniform-radical-acyclicity-lead.md) apply to each of these fixed coherent sheaves and their radical line-bundle twists. No previous duality statement for a non-locally-free sheaf is assumed.

## Local duality defect

Consider a reflexive coherent sheaf $F$ on $Y$. Canonical singularities are Cohen–Macaulay, and $K_Y\sim0$ is Cartier. Thus $Y$ is Gorenstein, with dualizing sheaf $\omega_Y\simeq\mathcal O_Y$. This Gorenstein hypothesis is needed below.

For a point $y$, let $A=\mathcal O_{Y,y}$, $d=\dim A$, and $F_y$ be its finite local module. Normality and reflexivity give

$$
\operatorname{depth}_A F_y\ge\min\{2,d\}.
\tag{7}
$$

Over the Gorenstein local ring $A$, local duality identifies the completion of $\operatorname{Ext}_A^i(F_y,A)$ with the Matlis dual of $H_{\mathfrak m}^{d-i}(F_y)$. Therefore

$$
\operatorname{Ext}_A^i(F_y,A)=0
\qquad(i>d-\operatorname{depth}_A F_y).
\tag{8}
$$

One may use [Stacks, Lemma 47.18.4](https://stacks.math.columbia.edu/tag/0A81) for local duality, or the depth characterization in [Stacks, Lemma 47.16.5](https://stacks.math.columbia.edu/tag/0A7M). Faithful flatness of completion transfers the vanishing back to $A$.

At every nonclosed point, $d\le2$, so (7) makes $F_y$ maximal Cohen–Macaulay and all its positive Ext modules vanish. This includes the generic points of singular curves. At closed points, $d=3$, and (7)–(8) kill Ext in degrees at least two. Consequently

$$
\mathcal E xt_Y^i(F,\mathcal O_Y)=0\quad(i\ge2),\qquad
Q_F:=\mathcal E xt_Y^1(F,\mathcal O_Y)
\text{ has finite support}.
\tag{9}
$$

The support assertion follows from Gorenstein local duality and the local dimensions, even when $Y$ has singular curves. It does not follow from reflexivity alone on an arbitrary singular threefold.

The derived dual has only the two cohomology sheaves $F^*$ in degree zero and $Q_F$ in degree one. For every Cartier divisor $B$, proper duality with dualizing complex $\mathcal O_Y[3]$ gives

$$
\begin{aligned}
\chi\bigl(Y,R\mathcal H om_Y(F,\mathcal O_Y)(B)\bigr)
&=-\chi(Y,F(-B)),\\
\chi(Y,F^*(B))
&=-\chi(Y,F(-B))+\operatorname{length}Q_F.
\end{aligned}
\tag{10}
$$

The global duality statement used here is [Stacks, Lemma 48.27.1](https://stacks.math.columbia.edu/tag/0FVU). The finite-support term has the same Euler characteristic after every line-bundle twist.

## Vanishing of the defect

Apply (10) to $F=\Omega_Y^{[1]}$ and $B=mD$. Equations (4) and (6) give

$$
\chi\bigl(Y,\Omega_Y^{[2]}(mD)\bigr)
=\operatorname{length}Q_F\ge0.
\tag{11}
$$

For $m\gg0$, (5) kills degree zero and cohomological $1$-ampleness kills all degrees at least two. Hence

$$
\operatorname{length}Q_F
=-h^1\bigl(Y,\Omega_Y^{[2]}(mD)\bigr)\le0.
\tag{12}
$$

Thus $Q_F=0$. Together with (9), local duality makes $F$ maximal Cohen–Macaulay at every point. Duality over a Gorenstein local ring preserves maximal Cohen–Macaulay modules; this is [Stacks, Lemma 47.16.7](https://stacks.math.columbia.edu/tag/0A7M). Therefore $F^*=\Omega_Y^{[2]}$ is maximal Cohen–Macaulay as well, proving (1)–(2).

This is a general criterion: on a normal projective Gorenstein threefold with trivial dualizing sheaf and a cohomologically $1$-ample divisor $D$, a reflexive $F$ has no duality defect whenever $\chi(F(-mD))=0$ and $H^0(F^*(mD))=0$ for all sufficiently large $m$.

## Both twist directions

After (2), equation (10) and the accepted identity (4) give

$$
\chi\bigl(Y,\Omega_Y^{[2]}(mD+M)\bigr)=0
\qquad(m\in\mathbf Z,\ M\in R\text{ Cartier}).
\tag{13}
$$

The uniform section strip for the smooth-source two-form representation, followed by projection to $Y$, kills degree zero when $m\ge A_0\|M\|+B_0$. The quantitative $1$-ampleness estimate in the accepted uniform-acyclicity note kills all degrees at least two after enlarging these constants. Equation (13) then kills degree one. This proves the positive-$m$ half of (3) for $p=2$; the positive-$m$ statement for $p=1$ was already available.

Because the higher sheaf Ext groups now vanish, global duality takes the ordinary cohomological form

$$
H^q\bigl(Y,\Omega_Y^{[1]}(B)\bigr)^*
\simeq
H^{3-q}\bigl(Y,\Omega_Y^{[2]}(-B)\bigr),
\tag{14}
$$

and the analogous formula with $1$ and $2$ interchanged. Replacing $(m,M)$ by $(-m,-M)$ proves the negative-$m$ half. The scalar statement for $p=0,3$ is the accepted uniform scalar acyclicity. A common enlargement of the constants proves (3).

## Isolated singularity

Let $y$ be an isolated singular point, $A=\mathcal O_{Y,y}$, and $\Omega=\Omega^1_{A/\mathbf C}$. Put $F=\Omega^{**}$ and $J=\operatorname{im}(\Omega\to F)$. Both the kernel and cokernel of $\Omega\to F$ have finite length, because this map is an isomorphism away from $y$.

For every finite-length $A$-module $V$, Gorenstein local duality in dimension three gives

$$
\operatorname{Ext}_A^i(V,A)=0\qquad(i<3).
\tag{15}
$$

Apply this to the two exact sequences defining $J$. Their Ext sequences give

$$
\operatorname{Ext}_A^1(F,A)
\simeq\operatorname{Ext}_A^1(J,A)
\simeq\operatorname{Ext}_A^1(\Omega,A).
\tag{16}
$$

The left group vanishes by (2). The right group is the first-order local deformation space $T_A^1$. To spell out this last identification, choose a smooth local presentation $A=S/I$. The kernel of

$$
I/I^2\longrightarrow\Omega^1_{S/\mathbf C}\otimes_S A
$$

vanishes off the singular point and has finite length. Its Hom into the domain $A$ is zero. Thus dualizing identifies the cokernel defining $T_A^1$ with $\operatorname{Ext}_A^1(\Omega,A)$. The presentation formula is [Stacks, Remark 91.2.4](https://stacks.math.columbia.edu/tag/08S3). We obtain

$$
\boxed{T_A^1=0.}
\tag{17}
$$

Suppose additionally that this isolated singularity is a local complete intersection. In a minimal completed presentation

$$
\widehat A=\mathbf C[[x_1,\ldots,x_n]]/(f_1,\ldots,f_c),
\qquad f_i\in(x_1,\ldots,x_n)^2,
$$

the first deformation module is the cokernel of the Jacobian map $\widehat A^n\to\widehat A^c$. At a singular point $c>0$, and every matrix entry lies in the maximal ideal. Hence this cokernel has nonzero reduction modulo that ideal. It cannot vanish, contradicting (17). This excludes every isolated local-complete-intersection singularity.

If the singular locus contains a curve through $y$, the kernel or cokernel of $\Omega\to\Omega^{**}$ need not have finite length. Its degree-two Ext can then be nonzero, so (16) need not hold. No rigidity statement for a nonisolated singularity is claimed.

## Remaining obstruction

The endpoint now has genuine duality for its reflexive one- and two-forms and a symmetric cone of acyclic twists in $W$. An isolated singularity must be locally rigid, so isolated hypersurface smoothing mechanisms are absent there.

The cubic and Chern functional already vanish on $W$, and these vanishings make the scalar and differential Euler polynomials zero throughout the radical directions. Two-sided acyclicity realizes those zero polynomials without introducing sections. It supplies no injection from $R$ into a bounded space and no rank estimate. Nor does maximal Cohen–Macaulayness imply local freeness or eliminate rigid isolated singularities and nonisolated singular loci. A further geometric mechanism is still needed to bound the radical or force abundance.
