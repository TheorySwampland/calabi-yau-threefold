# Contraction of a vertical tail over a Calabi–Yau target

Date: 2026-10-23. Status: new deductions with the proofs below, pending independent review. This note studies the old vertical exceptional divisors carrying the correction term in the [negative-normal-degree identity](negative-normal-degree-fibre-cost.md). It gives a contraction procedure preserving both morphisms, a criterion for eliminating all tails, and exact conditions under which a distinguished terminal blowup survives that procedure. It does not assert that these conditions always hold.

## Setup and result

Let $p:Y\to X$ be a birational morphism from a smooth projective threefold to a smooth projective Calabi–Yau threefold with $\rho(X)=1$. Let $L$ be its primitive ample numerical generator and $H=p^*L$. Suppose $q:Y\to T$ is a global equidimensional morphism with connected genus-$g$ general fibres onto a normal projective surface, with $g\geq2$.

A tail means a smooth rational $(-1)$-component of a fibre on a general smooth transverse surface over a curve $\Gamma\subset T$. Its canonical degree on $Y$ is $-1$. The preceding note proves that its family sweeps a divisor which is both $p$-exceptional and $q$-vertical.

The new conclusions are as follows.

* There is a finite sequence of blowdowns of smooth curves, preserving smoothness and both maps to $X$ and $T$, after which every remaining tail maps onto a rational curve in $X$. Globality, equidimensionality, general fibre, genus and image degree are preserved.
* If every $q$-vertical exceptional divisor has image in $X$ equal to a point or to a curve of positive geometric genus, this procedure eliminates all tails.
* On the original model, the discrepancy and movable-system multiplicities satisfy a strict inequality along every tail. It gives a numerical criterion excluding tails without changing the model. Distinct tails in the same general transverse fibre are disjoint.
* For a distinguished terminal blowup $Y=\operatorname{Bl}_C W$, a removable old tail that changes its exceptional divisor must lie over a point of $X$. Under a precise simple-incidence condition and when $C\to X$ is nonconstant, the terminal blowup presentation survives, with normal degree increased by two. Multiple incidence can instead make the image divisor nonnormal.

## A smooth relative minimal model preserving both maps

Let $Z$ be the normalization of the image of $(p,q):Y\to X\times T$. The induced morphism $Y\to Z$ is projective and birational. Run the $K_Y$-negative extremal-contraction process over $Z$.

Every contracted fibre lies in a fibre of $q$, so has dimension at most one. A $K$-negative birational extremal contraction from a smooth threefold cannot be small; with fibres of dimension at most one it is the blowup of a smooth curve on a smooth threefold. These are the three-dimensional consequences of [Ando, Theorem 2.3 and the argument immediately following it](https://www.math.s.chiba-u.ac.jp/~ando/2EXT.pdf). Thus each step is a blowdown

\[
 \mu_i:Y_i\longrightarrow Y_{i+1}
\]

with smooth projective target, and both $p_i$ and $q_i$ descend. No flip or singular total space occurs in this process. The Picard number decreases at every step, so the process terminates at a smooth projective $Y_{\min}$ with

\[
 K_{Y_{\min}}\text{ nef over }Z.
\tag{1}
\]

The descended $q_i$ remain equidimensional: their fibres are the images of the old one-dimensional fibres. Connectedness follows by pushing forward the structure sheaf. A contracted divisor maps to a curve under $q_i$, since it is a projective-line bundle over its contraction centre. Hence a general $q$-fibre avoids all the contraction loci and is unchanged. The image degree $e=H\cdot F$ is preserved because the map to $X$ also descends.

At the end, a tail $Q$ cannot have $p_{\min}(Q)$ a point: it would be contracted over $Z$ while $K_{Y_{\min}}\cdot Q=-1$, contradicting (1). Every remaining tail therefore maps onto a curve of $X$, and that curve has rational normalization because $Q\simeq\mathbf P^1$.

This gives a concrete sufficient condition for complete elimination. If initially every $q$-vertical exceptional divisor maps to a point or a curve of positive geometric genus, every rational tail is contracted by $p$. No new exceptional divisor is created by the process, and the $p$-image and $q$-image of each surviving divisor are unchanged. The same condition therefore holds at every step, and no tail remains on $Y_{\min}$.

This procedure does not, without further conditions, preserve a chosen exceptional divisor as the exceptional divisor of an ordinary terminal blowup. That issue is addressed below rather than inferred from ambient smoothness.

## Discrepancy and multiplicity along a tail

Write the canonical divisor supplied by the Calabi–Yau volume form as

\[
 K_Y=\sum_i a_iD_i,
 \qquad a_i\in\mathbf Z_{>0},
\tag{2}
\]

where the $D_i$ are the prime $p$-exceptional divisors. For an ample Cartier divisor $A$ on $T$, the movable pushdown of $q^*A$ to $X$ gives

\[
 q^*A\equiv \lambda H-\sum_i d_iD_i,
 \qquad\lambda\in\mathbf Z_{>0},\quad d_i\in\mathbf Z_{\geq0}.
\tag{3}
\]

The $d_i$ are the valuations of a general member of the pushdown system. They are coefficients on the prime exceptional divisors, not coefficients on a total-transform basis.

Let a general tail $Q$ be contained in $D_i$. For $j\ne i$, put $z_j=D_j\cdot Q\geq0$, and put $\varepsilon=H\cdot Q\geq0$. On the transverse surface, the restriction of $D_i$ contains $Q$ with multiplicity one and has no negative intersection with it except $Q^2=-1$. Therefore $D_i\cdot Q\geq-1$. Since (2) gives $K_Y\cdot Q=-1$, equality is forced, and any other components of that restriction are disjoint from $Q$. Consequently

\[
 \boxed{\sum_{j\ne i}a_jz_j=a_i-1,
 \qquad
 \sum_{j\ne i}d_jz_j=\lambda\varepsilon+d_i.}
\tag{4}
\]

In particular, every exceptional divisor meeting $Q$ has

\[
 a_j\leq a_i-1.
\tag{5}
\]

Two tails contained in different exceptional divisors cannot intersect: (5) would give both $a_i>a_j$ and $a_j>a_i$. Tails in the same divisor are disjoint by the equality case above. Thus all tails in a general transverse fibre are pairwise disjoint.

Put $\theta_i=d_i/a_i$. If $\varepsilon+d_i>0$, (4) also forces some $j$ with $z_j>0$ and

\[
 \boxed{a_j<a_i,\qquad \theta_j>\theta_i.}
\tag{6}
\]

Indeed, if every adjacent ratio were at most $\theta_i$, then the second sum in (4) would be at most

\[
 \theta_i(a_i-1)=d_i-\theta_i,
\]

contradicting $\lambda\varepsilon+d_i$ when $\varepsilon+d_i>0$. In particular $a_i=1$ forces $\varepsilon=d_i=0$: discrepancy-one tails are contracted by $p$ and have zero movable-system multiplicity.

One useful no-tail criterion follows directly. Fix $\Gamma\subset T$. Suppose every exceptional divisor $D_i$ vertical over $\Gamma$ has $\theta_i>0$ and its ratio is at least that of every exceptional divisor meeting a general fibre component of $D_i\to\Gamma$. Then there is no tail over $\Gamma$. A simpler sufficient version is that all those vertical ratios have the same positive value and all adjacent exceptional ratios are at most that value.

This is a condition on the original model, so under it the correction term vanishes without changing the terminal normal degree. The criterion is not asserted for an arbitrary movable system. Formula (6) identifies exactly how it can fail: a smaller-discrepancy neighbour has a larger normalized multiplicity.

## Why the surviving tails cannot be removed over the graph

If $p(Q)$ is a curve, no contraction preserving $p$ can contract $Q$. Moreover such a tail is unchanged generically during the process over $Z$.

To see this, consider a step contracting a different tail $Q_0$ on a transverse surface. If its intersection with the current image of $Q$ is $r>0$, surface blowdown gives

\[
 (Q')^2=-1+r^2.
\]

For $r\geq2$ this contradicts the negative semidefiniteness of the fibre intersection matrix. For $r=1$, $Q'$ is a smooth rational component of square zero, hence supports the entire connected fibre, contradicting general genus $g\geq2$. Thus $r=0$ at each step. The rational-curve-centre tail pool is a genuine residual obstruction, not something erased implicitly by the relative minimal model.

## Tracking a distinguished terminal blowup

Assume now that $Y=\operatorname{Bl}_C W$ is the terminal step of the given factorization, with exceptional divisor $E$, and that $p=p_0\pi$. Let an old tail divisor $D\ne E$ be contracted in a step $\mu:Y\to Y'$, with contracted ruling $Q$. Assume $E\cdot Q>0$ for a general such ruling.

Let $D_W$ be the image of $D$ on $W$. The last centre cannot be contained in $D_W$. If it were, the discrepancy of $E$ would satisfy $a_E\geq a_D+1$, whereas (4) applied to $Q$ would give

\[
 a_D\geq1+a_E(E\cdot Q)>a_E.
\]

This is impossible. Hence $C\not\subset D_W$, and

\[
 D=\pi^*D_W,
 \qquad
 D|_E=r_C^*(D_W|_C),
\tag{7}
\]

where $r_C:E\to C$ is the original ruling. Thus $D\cap E$ consists of original ruling fibres, possibly with multiplicities. In particular $D\cdot\ell=0$ for every original ruling $\ell$.

There is a further restriction when $\mu$ preserves $p$. Any component $\ell$ of $D\cap E$ maps to a point of $X$, but maps nontrivially under $q$ because the terminal coefficient $b=q^*A\cdot\ell$ is positive. Since $q$ descends through $\mu$, $\ell$ dominates the contraction centre $B=\mu(D)$. Since $p$ also descends, $p'(B)$ must be a point. Therefore

\[
 \boxed{\text{A removable old tail meeting }E
 \text{ must have }p(D)\text{ a point}.}
\tag{8}
\]

Thus old exceptional divisors lying over curves of $X$ cannot change this terminal divisor generically during the simultaneous contraction process.

## Simple incidence preserves the terminal presentation

Here is a precise sufficient condition for preservation. Assume in addition that

* $E\cdot Q=1$;
* $D\cap E$ is a transverse reduced section of $D\to B$, with no special-point degeneracy;
* the map $C\to X$ is nonconstant.

By (7), that section is one original ruling $\ell_x=r_C^{-1}(x)$ for a point $x\in C$. The blowdown restricts to an isomorphism $E\simeq E'$, where $E'=\mu(E)$ is smooth. Since

\[
 \mu^*E'=E+D,
\]

its normal line bundle changes by

\[
 N_{E'/Y'}\simeq N_{E/Y}\otimes r_C^*\mathcal O_C(x).
\tag{9}
\]

The original ruling still has normal degree $-1$ in $Y'$. Its projective contraction is not automatic from that numerical fact alone, but the nonconstant map $C\to X$ provides a supporting divisor.

Choose an ample divisor $B_Y$ on $Y'$, put $r=B_Y\cdot\ell>0$, and choose an ample divisor $L_X$ on $X$. Then

\[
 P=B_Y+rE'+M p'^*L_X
\tag{10}
\]

is nef and big for sufficiently large $M$, and its zero curves are exactly the original rulings. On $E'$, the first two terms have degree zero on each ruling, so pull back from a line bundle on $C$; the last term makes that line bundle positive because $C\to X$ is nonconstant. Outside $E'$, positivity follows from ampleness of $B_Y$, effectivity of $E'$, and nefness of $p'^*L_X$.

Adjunction gives $K_{Y'}\cdot\ell=-1$. The contraction of the exposed ruling ray is therefore projective and, by the same smooth curve-contraction theorem, is an ordinary blowdown

\[
 \pi':Y'\longrightarrow W'
\]

to a smooth projective threefold. The map $p'$ descends through it because it is constant on the rulings. Thus $Y'=\operatorname{Bl}_C W'$ is again a terminal blowup presentation over the original $X$. If $N=N_{C/W}$ and $N'=N_{C/W'}$, (9) gives

\[
 \boxed{N'\simeq N\otimes\mathcal O_C(x),
 \qquad n'=n+2.}
\tag{11}
\]

The fibration $q'$ and its general image degree are unchanged. The same argument can be repeated while these simple-incidence hypotheses continue to hold. After several steps the normal bundle is twisted by the effective sum of the corresponding points of $C$, and its degree increases by twice that sum's degree.

If the degree reaches zero, the [normal-base degree-zero descent theorem](normal-base-vertical-descent.md) removes the terminal blowup after a base contraction, preserving the two global maps in the stated sense and preserving the general genus and image degree. If all tails are eliminated while the terminal presentation survives, the correction-free inequality of the preceding note applies to the new normal degree. This is a modification of the factorization, not a bound on the original $n$.

## Multiple incidence and the precise limit

For a general contraction, write $\mu^*E'=E+sD$ with $s=E\cdot Q$. On a transverse surface, if a surviving component $G\subset E$ meets a contracted curve $Q$ with intersection multiplicity $r$, then

\[
 \begin{aligned}
 (G')^2&=G^2+r^2,\\
 K_{Y'}\cdot G'&=K_Y\cdot G-r,\\
 p_a(G')&=p_a(G)+\frac{r(r-1)}2.
 \end{aligned}
\tag{12}
\]

When $s\geq2$, the map $E\to E'$ identifies multiple points of a general contracted fibre; even though $Y'$ is smooth, $E'$ can be generically nonnormal along the contraction centre. The old terminal normal bundle is then no longer a valid invariant of $E'$. Formula (12), rather than an unqualified replacement $n\mapsto n'$, must be used.

The simultaneous contraction process therefore resolves the point-image tail part while preserving the actual Calabi–Yau target. It eliminates all tails under the nonrational-centre criterion, and it preserves a terminal presentation under the stated simple-incidence condition. What is not proved is that an arbitrary successive resolution admits these conditions: rational-curve-centre tails and multiple-incidence changes of the terminal divisor remain. No unconditional volume or Hodge bound is claimed here.
