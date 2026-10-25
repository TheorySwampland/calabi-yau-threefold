# A coupled curve bound for the minimum selector

Date: 2026-10-25. Status: new source-volume deduction, pending separate mathematical review. Keeping the doubled-pencil section inequality coupled to the curve genus improves the unrestricted linear deficit coefficient. The doubled-pencil projection is allowed to enter the next Castelnuovo quotient range; there is no need to first obtain a separate gonality gap.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model, and let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad
J=\frac{c-2V}{4},\qquad d=\max\{0,-J\}.
\tag{1}
$$

Then

$$
\boxed{V\le\max\{729,\,40d+420\}.}
\tag{2}
$$

In particular, the established source range $V\ge730$ satisfies

$$
\boxed{J\le-8,\qquad 10c\le19V+420.}
\tag{3}
$$

Thus an unbounded-volume sequence has $\limsup c/V\le19/10$. Also

$$
\boxed{c\ge2V-28\quad\Longrightarrow\quad V\le729.}
\tag{4}
$$

This improves the [previous linear deficit theorem](linear-deficit-canonical-volume-bound.md). It does not bound the remaining sources of lower Chern ratio, and it does not assume the Cartier-spinor conditions of the separate $7/4$ theorem.

## A larger degree range on the same ruled surface

We need a slight extension of the [surface estimate for the doubled pencil](parameterized-double-pencil-section-bound.md#surface-estimate-at-the-smaller-ambient-threshold). Suppose that $S\subset\mathbf P^R$ is an integral nondegenerate surface and $T\subset S$ is an integral nondegenerate curve, with

$$
R\ge10,\qquad \deg S\le R,\qquad \deg T\le6R-10.
\tag{5}
$$

Then

$$
\boxed{\operatorname{gon}(\widetilde T)\le22.}
\tag{6}
$$

The surface-resolution and adjunction argument in the cited lemma depends on $R$ and $\deg S$, not on the smaller degree bound previously placed on $T$. It gives a ruled smooth model with hyperplane pullback $L$ of ruling degree one. Write $s_0=L^2\in\{R-1,R\}$ and let $B$ be the ruling base. If $s_0=R-1$, then $B$ is rational; if $s_0=R$, it has genus at most one. The reduced singular curve of the original surface has degree at most one, so nondegeneracy prevents $T$ from being a component of it. The strict transform is therefore birational to $T$.

Let $u$ be the degree of that transform over $B$, and write $D=\deg T$. If $u\le1$ the assertion is immediate. Otherwise adjunction and Riemann–Hurwitz give $u s_0\le2D$, exactly as in the cited lemma. When $s_0=R-1$,

$$
u\le\left\lfloor\frac{12R-20}{R-1}\right\rfloor\le11.
$$

When $s_0=R$ the same inequality gives $u\le\lfloor12-20/R\rfloor\le11$. Composing with a degree-at-most-two pencil on $B$ proves (6).

## Doubled-pencil birationality at the lower threshold

Let $C$ be a smooth curve of gonality $k$, with a complete gonality pencil $E$. Let $a\ge2$ be an integer and suppose

$$
k\ge6a+12,\qquad
h^0(2E)\ge\left\lfloor\frac k2\right\rfloor-a+1.
\tag{7}
$$

Set

$$
p=k\bmod2,\qquad R=\left\lfloor\frac k2\right\rfloor-a,
\qquad v=4a+2p.
\tag{8}
$$

Then

$$
R\ge2a+6\ge10,\qquad 8\le v\le2R-10,
\qquad 2k=4R+v.
\tag{9}
$$

We claim that $|2E|$ is birational. Project its image generally to $\mathbf P^R$, preserving its normalization. If the map degree is $\delta$, the projected image has degree $e=(4R+v)/\delta\ge R$, so (9) gives $\delta\le5$. Ordinary Castelnuovo and pullback of a pencil on the normalized image give the following exclusions.

* For $\delta=2$, the Castelnuovo quotient is two: $e=2R+v/2$ and $v/2\le R-5$. Hence the image genus is at most $R+v+1$. Its gonality is at most half its genus plus $3/2$, rounded down, and therefore

  $$
  k\le R+v+4<2R+v/2=k,
  \tag{10}
  $$

  where strictness follows from $R\ge2a+6>v/2+4$.

* For $\delta=3$, one has $e\le2R-4$, so the quotient is one and the image genus is at most $(R+v)/3$. This gives $k\le(R+v+9)/2<2R+v/2$ because $R>3$.
* For $\delta=4$, integrality forces $p=0$, and the quotient-one genus bound is $a$. Thus $k\le2a+6<2R+2a$.
* For $\delta=5$, nondegeneracy requires $v\ge R$. The quotient is again one, with image genus at most $(v-R)/5$. Hence $k\le(v-R+15)/2<2R+v/2$.

These are contradictions, proving birationality. The Brill–Noether pencil bound and ordinary Castelnuovo inputs are the same as in the [previous doubled-pencil birationality proof](parameterized-double-pencil-section-bound.md#birationality-of-the-doubled-pencil). The new point is that the degree-five case is allowed a positive genus bound and still gives a contradiction.

## The two higher-Castelnuovo quotients

Under (7), the birational doubled-pencil image has degree $4R+v$ in $\mathbf P^R$. Write

$$
\lambda=\left\lfloor\frac{4R+v-1}{R+1}\right\rfloor,
\qquad e_2=4R+v-1-\lambda(R+1),
\qquad
\mu=\max\left\{0,\left\lfloor\frac{e_2-R+4}{2}\right\rfloor\right\}.
\tag{11}
$$

By (9), $\lambda$ is four or five. [Petrakiev, formula (9) and Theorem 2.16(a), page 7](https://arxiv.org/pdf/math/0604517#page=7) use

$$
\pi_2(4R+v,R)
=\binom{\lambda}{2}(R+1)+\lambda(e_2+2)+\mu.
\tag{12}
$$

If $g(C)>\pi_2$, the image lies on an integral nondegenerate surface of degree at most $R$. The theorem applies since $R\ge10$ and $4R+v\ge2R+3$. The curve degree is at most $6R-10$, so (6) would give $k\le22$, contradicting (7). Consequently

$$
\boxed{g(C)\le\pi_2(4R+v,R).}
\tag{13}
$$

The exact alternatives in (12) are

$$
\begin{array}{c|c|c}
\lambda&\text{range}&\pi_2\\ \hline
4&v\le R+5&3k+10a+5p-6+\mu,\quad0\le\mu\le2\\
5&v\ge R+6&\frac52k+15a+\frac{15}2p-10.
\end{array}
\tag{14}
$$

For $\lambda=5$, its range also gives

$$
k\le10a+5p-12,
\qquad \pi_2\le40a-20.
\tag{15}
$$

In the quotient-four row, retaining $\mu$ matters in the three boundary values excluded by the former narrower projection range.

## Coupling the actual subtheta curve

Use the actual canonical moving-curve data, with a different symbol $c_0$ for its degree defect:

$$
h^0(A)=b+2,\qquad \deg A=3b+c_0,\qquad
K_C=2A+D_0,\qquad \deg D_0=2t,
\tag{16}
$$

$$
c_0\ge2,\qquad t\ge0,\qquad
w=c_0+t\le s,\qquad s\ge12,
\qquad g(C)=3b+w+1.
\tag{17}
$$

The series $A$ is complete, free and birational. Suppose

$$
b>5s,\qquad a=\max\{2,w-2\},\qquad
k\ge6a+12=\max\{24,6w\}.
\tag{18}
$$

Let $n=h^0(A-E)$, $\epsilon=2n+k-2b-4$, and let $N$ be the complete moving residual of $A-E$. The subtheta trace pairing gives $\epsilon\ge0$. The [actual residual argument](parameterized-canonical-moving-volume-bound.md#residual-birationality-with-variable-discrepancy) applies with the following explicit weaker numerical hypotheses: $b>5s\ge5c_0$ and $k\ge\max\{24,6w\}$. Its nondegeneracy estimates bound the residual map degree by four. The degree-three, degree-four and quotient-two double-cover alternatives respectively require

$$
3k\le2c_0+12,\qquad
k\le-b+c_0+8,\qquad k\le2c_0+2,
\tag{19}
$$

which contradict (18). The quotient-one double-cover argument uses only $b>c_0$, $\epsilon\ge0$, and birationality of $A$: Castelnuovo–Severi makes the pencil descend, and the quotient line of the pushed-forward $A$ has negative degree. Thus it too is excluded. This establishes that $N$ is birational without imposing $k\ge10(s-2)$.

The same residual section count and Riemann–Roch give, with $q=h^0(2E)$,

$$
q\ge\frac k2+\frac{3\epsilon}{2}+3-w
\ge\left\lfloor\frac k2\right\rfloor-a+1.
\tag{20}
$$

In particular (7) holds, so the doubled pencil is birational. The [function-field Petri theorem](gonal-function-field-linear-petri-bound.md) now applies, with no circular use of (13).

Put $u=h^0(A-2E)$ and let $h$ be the actual pencil-quotient dimension. The pencil trick gives $h+\epsilon=k-b-2+u$. If $u\le1$, the field theorem and (20) imply

$$
\frac k2+3-w\le q\le2k-2b.
$$

Together with the established $k\le b+c_0$, this gives $b\le3c_0+2w-6\le5s-6$, contrary to (18). Hence $u\ge2$. Clifford applied to $A-2E$ gives

$$
h+\epsilon\le\frac{b-k+c_0+1}{2},\qquad
q\le b-k+c_0+3.
$$

Combining with (20) yields the coupled inequality

$$
\boxed{3k\le2b+2c_0+2w.}
\tag{21}
$$

No separate bound $k\le b-L$ is introduced.

## The coupled section bound

Apply (13)–(15) with the value of $a$ in (18). In the quotient-four case, (14) gives $\pi_2\le3k+10a+1$. Substituting (21) and $g(C)=3b+w+1$ in (13) gives

$$
b\le2c_0+w+10a.
\tag{22}
$$

If $w\ge4$, then $a=w-2$ and the right side is at most $13w-20$. If $w=2$ or $3$, it is at most $29$.

In the quotient-five case, (13) and (15) give

$$
3b+w+1\le40a-20.
\tag{23}
$$

For $w\ge4$ this gives $b\le13w-34$. For $w\le3$ it gives an even smaller absolute bound. Since $s\ge12$, all cases prove

$$
\boxed{b>5s,\quad k\ge\max\{24,6w\}
\quad\Longrightarrow\quad b\le13s-20.}
\tag{24}
$$

The gain is from using the Petri section inequality inside the higher-Castelnuovo comparison, rather than paying for an intermediate gonality gap.

## Transfer to the threefold

For $V\ge730$, the [all-Chern section theorem](all-chern-canonical-section-normality.md) and [canonical moving-curve construction](canonical-moving-volume-bound.md#the-actual-canonical-moving-curve) supply (16)–(17), with

$$
s=d+12,\qquad b=r-4,\qquad V\le3b+s,
\qquad \beta\le s-2.
\tag{25}
$$

They also supply the [minimum-specific pencil transfer](minimum-selector-linear-pencil-transfer.md): $3V\le16k+4\beta$. There are three exhaustive cases.

* If $b\le5s$, then $V\le16s\le40s-60$.
* If $b>5s$ and $k<\max\{24,6w\}$, then $k\le6s-1$ because $s\ge12$ and $w\le s$. Thus $3V\le100s-24\le3(40s-60)$.
* In the remaining case, (24) gives $V\le3(13s-20)+s=40s-60$.

Therefore

$$
V\le40s-60=40d+420
\tag{26}
$$

throughout the large-volume source range. Since $d$ is an integer, $V\ge730$ forces $d\ge8$. In particular $J<0$, so $d=(2V-c)/4$. Substitution in (26) proves $10c\le19V+420$. The complementary range $V\le729$ completes (2), and (4) follows because $d\le7$ would give $40d+420\le700$.

The result does not settle the absolute Hodge bound. It strengthens the restriction on any hypothetical unbounded minimum-volume sequence while leaving the lower-ratio geometric production problem in place.
