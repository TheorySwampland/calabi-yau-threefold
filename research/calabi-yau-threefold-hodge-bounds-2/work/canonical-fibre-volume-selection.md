# Canonical fibre volume and the base discrepancy needed for selection

Date: 2026-10-28. Status: new quantitative comparison for an actual integral pencil trace, with proof below; pending separate mathematical review. It converts a bound for generic canonical volume into an explicit bound for the specified movable divisor once its base discrepancy is retained. Together with the exact canonical-graph calculation, it identifies the degeneration that a genuinely smaller-volume pencil must exploit. No universal production of that degeneration or of a bounded generic canonical volume is proved.

## The actual pencil and its threshold

Let $X$ be a smooth strict complex projective Calabi–Yau threefold. Suppose it has a rational map to a curve with connected generic fibre, and let $D$ be the integral movable trace of a degree-one divisor on its normal Stein base. The base is $\mathbf P^1$, since $H^1(X,\mathcal O_X)=0$.

If $D$ is not big, the supplied directed MMP and abundance results already give a fibred smooth Calabi–Yau flop model. Consider the big case. A directed sequence of smooth flops makes $D$ nef and big, preserving its sections, volume, and rational pencil. Work on that nef model and write

$$
d=D^3=\operatorname{vol}(D)>0.
$$

Resolve the complete base ideal of the chosen two-section pencil, not the complete linear system $|D|$:

$$
a:W\longrightarrow X,
\qquad g:W\longrightarrow\mathbf P^1,
\qquad F=g^*\mathcal O_{\mathbf P^1}(1),
$$

$$
a^*D=F+B,
\qquad B\ge0\text{ is }a\text{-exceptional},
\qquad K_W=E\ge0.
\tag{1}
$$

The canonical divisor is defined by pulling back a nowhere-zero volume form on $X$. Every exceptional prime of $a$ occurs in $E$ with positive integral coefficient. Define

$$
\boxed{\tau=\min_{P\subset\operatorname{Supp}B}
\frac{\operatorname{coeff}_P(E)}{\operatorname{coeff}_P(B)}.}
\tag{2}
$$

This is the canonical threshold of the actual pencil base ideal, using the canonical discrepancy $A_X(P)-1$, rather than the log discrepancy $A_X(P)$. Equivalently, it is the largest coefficient for which $E-\tau B$ is effective on a log resolution.

Further resolution preserves that inequality: the new base divisor is the pullback of $B$, while the new canonical divisor is the pullback of $E$ plus an effective relative canonical divisor. Thus (2) is independent of a further dominating resolution, and detects every exceptional valuation. In the big case,

$$
0<\tau\le1.
\tag{3}
$$

Positivity follows from the finite positive coefficients in (2). For the upper bound, a big two-section system without a fixed divisor cannot be base point free: otherwise $D$ would be pulled back from a curve and would have cube zero. Its codimension-two complete-intersection base therefore has a curve component. Blowing up the smooth generic point of that component has canonical discrepancy one and positive integral base order, so its ratio is at most one.

Let $Y=W_\eta$ be the smooth projective generic surface and put

$$
v=\operatorname{vol}_Y(K_Y)>0.
$$

The exact graph theorem makes $Y$ general type in the current big-trace case. The value $v$ is the intrinsic canonical volume of this resolved generic surface.

## A bound for the specified movable divisor

**Theorem.** The preceding actual data satisfy

$$
\boxed{
2\tau^2(3-\tau)d
\le\operatorname{vol}_W(K_{W/\mathbf P^1})
\le6v,
\qquad
d\le\frac{3v}{\tau^2(3-\tau)}.
}
\tag{4}
$$

The upper relative-canonical estimate is the [bounded generic-fibre theorem](generic-fibre-support-production.md), derived there from Popa–Schnell global generation and the unique pluricanonical section of a Calabi–Yau birational model. The new part is the lower bound, which retains the actual base divisor instead of comparing a noncrepant image polarization with a source trace in the wrong direction.

By (1) and (2),

$$
K_{W/\mathbf P^1}=E+2F
\ge\tau B+2F
=\tau a^*D+(2-\tau)F.
\tag{5}
$$

The right-hand side is nef and big: $a^*D$ and $F$ are nef, $a^*D$ is big, and $0<\tau\le1$. Volume monotonicity therefore gives a lower bound by its ordinary cube. Since $F$ is pulled back from a curve,

$$
F^2=0,
\qquad (a^*D)^2F=D^2a_*F=D^3=d.
$$

Expanding the cube in (5) yields

$$
\begin{aligned}
\bigl(\tau a^*D+(2-\tau)F\bigr)^3
&=\tau^3d+3\tau^2(2-\tau)d\\
&=2\tau^2(3-\tau)d.
\end{aligned}
$$

This proves the first inequality in (4); combining it with the relative-canonical upper bound proves the rest.

No normality or Du Val assumption on the generic member as a divisor on the nef source is used. All of its normalization, resolution, and canonical-volume loss are permitted, while their relevant base-order/discrepancy price enters through $\tau$.

## An exact descent test

Let $H$ be any current integral big movable divisor, with volume $V$. A genuinely different rational pencil has an explicit integral movable trace $D$, as above. If its actual invariants satisfy

$$
\boxed{3v<V\tau^2(3-\tau),}
\tag{6}
$$

then (4) proves $\operatorname{vol}(D)<V$. Thus the trace of that pencil itself supplies a strict integral movable-volume decrease. No bounded-family replacement and no unspecified conversion from a birational image to a polarization are needed for this conclusion.

For a uniform lower threshold $\tau\ge\tau_0>0$ and a fibre-volume bound $v\le G$, the specified trace has the explicit bound

$$
\operatorname{vol}(D)
\le\frac{3G}{\tau_0^2(3-\tau_0)},
\tag{7}
$$

because $t^2(3-t)$ is increasing on $(0,1]$. The earlier generic-fibre theorem already gives a qualitative boundedness conclusion from $v\le G$ without a threshold hypothesis; (7) additionally bounds the actual trace selected by the given pencil.

The test (6) must be verified for an actual pencil. The theorem does not assert that varying a minimum-selector pencil makes (6) hold.

## What minimizing the fibre volume forces

Let $\mu=\mu_{\rm mov}(X)$ be the minimum positive integral movable volume. Every big pencil trace satisfies $d\ge\mu$. Thus (4) gives

$$
\tau^2(3-\tau)\le\frac{3v}{\mu},
\qquad
\boxed{\tau\le\sqrt{\frac{3v}{2\mu}}.}
\tag{8}
$$

Consequently, along a source sequence with $\mu\to\infty$, any choice of pencils for which $v/\mu\to0$ must have canonical base thresholds tending to zero. Equivalently, an exceptional base valuation must have an unbounded ratio of base order to canonical discrepancy. A sublinear generic canonical volume cannot arise while all such ratios remain uniformly controlled.

This distinguishes two quantities often lost in a high-multiplicity construction. Large multiplicity on an exceptional divisor can reduce the canonical volume of a resolved generic member, but it also reduces $\tau$ and weakens the comparison back to an integral source divisor. A small noncrepant relative-canonical image alone does not establish the strict trace decrease (6).

## Why a canonical member removes the proposed special-fibre correction

The [relative canonical selector splitting theorem](relative-canonical-selector-splitting.md) proves a stronger exact calculation for a nef-big section-atomic $H$ whose pencil contains one normal Du Val member. That single member makes the entire lci pencil graph canonical Gorenstein, including its bad special fibres. On a smooth graph resolution,

$$
E_n=g_*\omega_{W/\mathbf P^1}^{\otimes n}
\simeq\bigoplus_{j=0}^n
\bigl(R/(s,t)\bigr)_j\otimes\mathcal O(2n-j),
\tag{9}
$$

where $R=\bigoplus_{m\ge0}H^0(X,mH)$. Its multiplication filtration retains the actual quotient algebra $R/(s,t)$, not merely its dimensions. In particular,

$$
\boxed{v=H^3,
\qquad \operatorname{vol}(K_{W/\mathbf P^1})=4H^3.}
\tag{10}
$$

Here the canonical base threshold is $\tau=1$: inversion of adjunction gives $E\ge B$, while (3) gives the reverse upper bound on the threshold. Thus the lower bound of (4) is attained in this canonical-member setting. Bad special fibres do not contribute a hidden torsion correction which could lower the generic canonical volume while preserving these hypotheses.

The prior [selector-pencil Hilbert theorem](selector-pencil-support.md) also excludes an embedded deformation escape inside the same degree-one pencil component. Therefore a useful canonical-volume drop on the chosen source must leave this setting, for example through an all-noncanonical special pencil or a different integral movable class. The existence of such a pencil with the quantitative advantage (6) is not supplied by the splitting calculation.

## Remaining production problem

The new result is a fully explicit relation between generic canonical volume, the actual base-order/discrepancy threshold, and the specified integral movable trace. It supplies a precise strict-descent test and proves that sublinear fibre-volume selection requires increasingly noncanonical base geometry.

No general theorem currently bounds $v$ for an actual selector or canonical-orbit pencil, forces (6), or controls the threshold price of a proposed singular pencil. Relative splitting and its multiplication algebra remain compatible with the large-volume canonical-member family in (9)–(10). The remaining task is to produce an actual different pencil and control both its canonical-volume loss and its base discrepancy, or find another operation yielding an integral movable class of smaller volume. The unrestricted Hodge-bound proposition remains unresolved.
