# Smoothing a paired del Pezzo contraction of low degree

Date: 2026-10-14. Scope updated: 2026-10-27. Status: a deduction, pending independent review. This note treats a projective contraction whose entire exceptional locus is one normal Gorenstein del Pezzo surface. It does not assume that the contraction is primitive. The [paired-prime normality theorem](paired-prime-normality.md#result) verifies the normal Du Val hypothesis for every paired prime in [the active-facet reduction](chern-null-active-facet.md). Thus the theorem applies to the exact contraction of any single paired prime of degree one, two, or four. Simultaneous projectivity and the exact exceptional-locus hypothesis remain separate.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $f:X\to Y$ be a projective birational contraction with exceptional locus a normal Gorenstein del Pezzo surface $E$, contracted to one point $p$. Assume $E$ has only Du Val singularities and put $d=E^3=K_E^2$.

If $d\in\{1,2,4\}$, then $Y$ admits a projective smoothing to a smooth strict Calabi–Yau threefold $X_t$. This conclusion holds when $\rho(X/Y)=2$, even though the target is then not $\mathbf Q$-factorial.

In the relative-Picard-number-two case,

$$
h^{1,1}(X_t)=h^{1,1}(X)-2.
\tag{1}
$$

Let $s$ be the total rank of the Du Val root systems on $E$, and let $\mu$ be the Milnor number of $(Y,p)$. Then

$$
e(X)-e(X_t)=11-d-s+\mu,
\qquad
h^{2,1}(X_t)-h^{2,1}(X)
=\frac{11-d-s+\mu}{2}-2.
\tag{2}
$$

For smooth $E$, the values are explicit:

| $d$ | $\mu$ | $e(X)-e(X_t)$ | $h^{2,1}(X_t)-h^{2,1}(X)$ | Change in $h^{1,1}+h^{2,1}$ |
| --- | --- | --- | --- | --- |
| $1$ | $50$ | $60$ | $28$ | $26$ |
| $2$ | $27$ | $36$ | $16$ | $14$ |
| $4$ | $9$ | $16$ | $6$ | $4$ |

The last two columns use relative Picard number two. They must not be replaced by the primitive-contraction values.

Every degree-eight paired prime is now identified with $\mathbf P^1\times\mathbf P^1$ by [paired-prime normality](paired-prime-normality.md#result). Its local germ is smoothable, but the exact contraction of a single paired prime is globally nonsmoothable; see [the degree-eight obstruction](degree-eight-ruling-obstruction.md). Consequently the paired possibilities cannot all be removed by smoothing one exceptional surface at a time. Normality does not supply an exact simultaneous projective contraction of a selected collection.

## Local equation without primitivity

Adjunction gives

$$
\mathcal O_E(E)=\omega_E.
\tag{3}
$$

Since $-K_E$ is ample and every contracted curve lies in $E$, the line bundle $\mathcal O_X(-E)$ is relatively ample for $f$. Work over the analytic germ $(Y,p)$, and set

$$
I_n=f_*\mathcal O_X(-nE),\qquad n\ge0.
$$

Relative Kawamata–Viehweg vanishing on the smooth threefold gives

$$
R^if_*\mathcal O_X(-(n+1)E)=0
\quad(i>0, n\ge0).
$$

Pushing forward the restriction sequence and using (3) therefore gives an isomorphism of graded rings

$$
\operatorname{gr}_I\mathcal O_{Y,p}
\cong\bigoplus_{n\ge0}H^0(E,\omega_E^{-n}).
\tag{4}
$$

The degree-zero quotient is $\mathbf C$, since $E$ is connected; thus $I_1$ is the maximal ideal. The filtration need not be the ordinary powers of that ideal. In degrees one and two it is precisely the weighted filtration that is useful here. The relative ampleness of $-E$ and formal functions identify its completion with the completed local ring at $p$.

For a normal Gorenstein del Pezzo surface with Du Val singularities, the anticanonical ring has the following complete-intersection presentations:

$$
\begin{array}{c|c|c}
d&\text{weight of generator}&\text{weight of relation}\\
\hline
1&(1,1,2,3)&6\\
2&(1,1,1,2)&4\\
4&(1,1,1,1,1)&(2,2).
\end{array}
\tag{5}
$$

The degree-four model is the intersection of two quadrics in $\mathbf P^4$; the other two are a weighted sextic and weighted quartic. These standard anticanonical presentations, including the normal singular case, are recorded in [Rossi, §5.1.4 and §§5.1.7–5.1.8](https://arxiv.org/pdf/1001.0457#page=21), with the original surface-classification references there.

Lift the generators in (5) through the complete filtration in (4). They give a surjection from the formal power-series ring on the same number of variables to $\widehat{\mathcal O}_{Y,p}$. Lift the one or two displayed relations successively, correcting their higher-weight terms. Completeness permits the correction at every weight. Their initial forms generate the associated graded kernel, so the lifted relations generate the whole kernel: subtract initial terms successively from any kernel element and pass to the limit. Their initial forms are a regular sequence, hence the lifts remain a regular sequence. Thus $(Y,p)$ is a local complete intersection. This argument uses the exceptional divisor and its normal bundle, not a primitive contraction theorem.

The target is rational and Gorenstein. One can see rationality directly by applying formal functions to the filtration by multiples of $E$: the successive quotients are $\omega_E^{-n}$, whose positive cohomology vanishes, including $n=0$ because $E$ is rational. Consequently $R^if_*\mathcal O_X=0$ for $i>0$. Rational duality gives $\omega_Y=f_*\omega_X=\mathcal O_Y$. The contraction is crepant and $Y$ is canonical. It is isolated because $f$ is an isomorphism outside $E$.

The point cannot be an ordinary double point. Such a threefold singularity is terminal, whereas the exceptional divisor $E$ has discrepancy zero.

## Global smoothing

[Gross, *Deforming Calabi–Yau Threefolds*, Theorem 3.8, pp. 28–29](https://arxiv.org/pdf/alg-geom/9506022#page=28) applies to a birational contraction from a nonsingular Calabi–Yau threefold to a variety with isolated canonical complete-intersection singularities. It smooths every singular point other than a possible ordinary double point. It assumes neither primitivity nor $\mathbf Q$-factoriality of the target.

The preceding local calculation checks its hypotheses and excludes the ordinary-double-point exception. Therefore $Y$ is smoothable. Since rationality gives $H^2(Y,\mathcal O_Y)=H^2(X,\mathcal O_X)=0$, an ample line bundle on $Y$ extends along a sufficiently small smoothing disk. Relative ampleness is open, so the smoothing may be taken projective. The smooth fibers have trivial canonical bundle and $H^1(\mathcal O)=H^2(\mathcal O)=0$.

This argument also applies to a projective contraction of finitely many disjoint such surfaces when the displayed points are all its singularities. The existence of that simultaneous projective contraction must be checked separately; disjointness alone is not asserted to supply it.

Gross's non-complete-intersection theorem has a different scope: his Theorem 4.3 assumes a $\mathbf Q$-factorial target. His primitive type-II theorem, Theorem 5.8, obtains that hypothesis from primitivity. Neither theorem supplies a smoothing of a degree-eight contraction with two independent ruling classes.

## Topological change

Take a small neighborhood of $p$ and its preimage. The latter retracts onto $E$. The Milnor fiber $F$ of the isolated complete-intersection threefold singularity has the homotopy type of a bouquet of three-spheres. In particular,

$$
H_1(F,\mathbf Q)=H_2(F,\mathbf Q)=0,
\qquad e(F)=1-\mu.
\tag{6}
$$

The minimal resolution of $E$ is a weak del Pezzo surface of degree $d$, of Euler characteristic $12-d$. Collapsing its Du Val trees subtracts their total rank $s$, giving

$$
e(E)=12-d-s.
\tag{7}
$$

Excision therefore gives $e(X)-e(X_t)=e(E)-e(F)$, proving the first formula in (2).

For the second Betti number, collapsing $E$ gives the exact sequence

$$
H_2(E,\mathbf Q)\longrightarrow H_2(X,\mathbf Q)
\longrightarrow H_2(Y,\mathbf Q)\longrightarrow0,
\tag{8}
$$

since $H_1(E,\mathbf Q)=0$. Its first image has rank $\rho(X/Y)=2$: all classes on a rational del Pezzo surface come from curves, and on the strict Calabi–Yau threefold numerical and rational homological curve relations agree by the Lefschetz $(1,1)$ theorem and Poincaré duality. Collapsing the Milnor fiber in the smoothing and using (6) identifies $H_2(X_t,\mathbf Q)$ with $H_2(Y,\mathbf Q)$. This proves (1). The identity $e=2(h^{1,1}-h^{2,1})$ proves the remaining formula in (2).

If $E$ is smooth, the weighted initial complete intersection in (5) has an isolated singularity. The higher-weight terms in the lifted equations do not change its Milnor number. For $d=1,2$, the weighted homogeneous hypersurface formula gives

$$
\mu_1=(6-1)^2(6/2-1)(6/3-1)=50,
\qquad
\mu_2=(4-1)^3(4/2-1)=27.
$$

For the intersection of two quadrics in five variables the Milnor number is $9$. These values and their local calculations are also given in [Rossi, Remark 5.6 and the examples in §5.4](https://arxiv.org/pdf/1001.0457#page=28). Together with (7), they give the table.

When $E$ is singular, its weighted anticanonical cone is not an isolated singularity. The smooth-surface Milnor calculation consequently cannot be applied merely by retaining the degree. Formula (2) remains valid with the actual $\mu$; no unproved formula for $\mu$ in terms of $d$ and $s$ is used here.

## Remaining transfer question

Existence of the smoothing and the loss of two Picard classes do not by themselves preserve a nef divisor on $X$ as a nef divisor on $X_t$. A divisor numerically trivial on $E$ lies in the correct descending numerical subspace, but its descent, extension, and nefness require their own argument. The present result supplies the smoothing step for degrees one, two, and four; it does not assert nef abundance or complete the Chern-null reduction.
