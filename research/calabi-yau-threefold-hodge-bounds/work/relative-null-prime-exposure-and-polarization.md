# Relative null-prime exposure and polarization

Date: 2026-10-23; scope corrected 2026-10-27. Status: new deduction from the relative divisor program, canonical smoothing, and reflexive-floor transport, pending separate mathematical review. An exceptional prime of the actual minimum-selector morphism can be exposed by flops over that same target. The resulting primitive contraction is of type III. The smooth-centre and degree conclusions require normality or the explicit conic hypotheses below. An actual smoothing carries the original Cartier polarization with its complete Hilbert polynomial unchanged, and its cube remains the actual minimum when the initial minimum exceeds forty-eight. This supplies the individual step used in the finite contraction procedure; it does not itself prove termination after a bounded number of steps.

## Setting and result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth birational model. Let $H$ attain the minimum positive integral movable volume, and suppose its actual full-ring morphism is

$$
f:X\longrightarrow Y,\qquad H\simeq f^*A,
\qquad V=H^3>48,
\tag{1}
$$

with $A$ ample Cartier and every fibre of $f$ of dimension at most one. These are established properties in the high-volume branch of [minimum-selector-exceptional-curve-rank.md](minimum-selector-exceptional-curve-rank.md). Let $E$ be an exceptional prime of $f$.

There is a diagram

$$
X\dashrightarrow X'
\xrightarrow{g}Z\xrightarrow{h}Y
\tag{2}
$$

with the following properties.

* The first map is a finite sequence of smooth projective flops over $Y$. The strict transform $H'$ is $f'^*A$ for $f'=h\circ g$, so all these flops are $H$-trivial.
* The map $g$ is a primitive crepant divisorial contraction whose only exceptional divisor is the strict transform $E'$. It contracts $E'$ to a curve and has no separate small exceptional locus.
* The line bundle

    $$
    D=h^*A\quad\text{on }Z
    \tag{3}
    $$

    is Cartier, nef, big, and semiample, and $H'=g^*D$. The original full-ring model remains $Y$ through the flop sequence.

If $X$ satisfies the generic period condition of [generic-period-orthogonality-and-semismall-genus.md](generic-period-orthogonality-and-semismall-genus.md), the normalization of the primitive image curve and its component covers are rational. Put $d=(E')^3$. If $E'$ is normal, its image is smooth, $d\le8$, and $d\le6$ supplies an actual projective smoothing of $Z$ to a smooth strict projective Calabi–Yau threefold $T$. The standard nonnormal conic case has $d=7$. No corresponding smooth-centre, degree-seven classification, or smoothing conclusion is asserted for an arbitrary nonnormal exposure.

For any actual projective smoothing of $Z$, the line bundle $D$ extends, after shrinking the parameter curve, to nef-big Cartier line bundles $H_t$ on the smooth fibres. They satisfy

$$
\boxed{
H_t^3=V,\qquad
c_2(T_t)H_t=c_2(X)H,\qquad
h^0(T_t,nH_t)=h^0(X,nH)\quad(n\ge1).
}
\tag{4}
$$

Moreover,

$$
\boxed{\mu_{\mathrm{mov}}(T_t)=V,}
\tag{5}
$$

so the carried line bundle is still an actual minimum selector. Equality (5) uses the new [reflexive-floor transport theorem](reflexive-floor-polarization-transport.md), rather than an assertion that every Picard class specializes integrally to the original singular fibre.

## Expose the prime over the fixed target

Choose a sufficiently small rational $\varepsilon>0$ so that $(X,\varepsilon E)$ is klt. Run its divisor program over $Y$. The accepted generalized minimal-model input applies; equivalently, in this birational relative setting the effective divisor $\varepsilon E$ is relatively big and a relative good minimal model exists. This is the relative form of the [finite canonical divisor program](canonical-boundary-rationality.md).

Since $K_X\sim0$, the negative steps are precisely $E$-negative steps. A small step is a crepant flop, and three-dimensional smooth-flop preservation keeps its source and target smooth. Because the program is over $Y$, the pullback of $A$ is trivial on every contracted curve. Its strict transform on each model is exactly the pullback of $A$ by the morphism to $Y$.

Any divisorial step must contract $E$ itself. Indeed, the curves of a negative extremal ray have negative intersection with the effective transform of $E$. Such a curve is contained in $E$. If a different prime were the exceptional divisor, those curves would cover that prime, forcing it to equal $E$.

A divisorial step must eventually occur. If the program reached a nef model without contracting $E$, its surviving transform would be a nonzero effective divisor exceptional over $Y$ and nef over $Y$. The negativity lemma forbids this. A fibre-type endpoint over $Y$ is impossible because every model in the program is birational to the three-dimensional target $Y$.

Stop at the first divisorial contraction. It has relative Picard number one and only the exceptional prime $E'$. Every contracted curve lies in $E'$: the extremal ray is $E'$-negative, and a curve outside its effective support cannot have negative intersection. Thus no additional small exceptional locus is present.

The map is over $Y$, and the image of the generic point of $E'$ in $Y$ is the same curve as that of $E$ before the flops. Hence $g(E')$ cannot be a point. This proves that $g$ is primitive type III and proves (2)–(3).

The flop sequence preserves the section ring of $H$ and its minimum movable volume. Its full-ring model is therefore still $Y$. Nef-big vanishing and Riemann–Roch then show that both $H^3$ and $c_2H$ are unchanged; one does not need a separate flop correction formula for the Chern pairing.

## Rational normalization and the conic degree

The period condition persists through the flops in (2). The contraction $g$ is semismall: its only positive-dimensional fibres are curves over its image curve. The Hodge-compatible semismall argument in [generic-period-orthogonality-and-semismall-genus.md](generic-period-orthogonality-and-semismall-genus.md#semismallness-removes-the-entire-curve-genus-term) therefore makes every component cover of $g$ rational. In particular the normalization ruling base of $E'$ and the normalization of the image curve are rational. This does not prove smoothness of the image curve.

Suppose $E'$ is normal. Primitivity makes $-E'$ relatively ample; relative vanishing gives $(g|_{E'})_*\mathcal O_{E'}=\mathcal O_{g(E')}$. The Stein base of the normal surface is normal, so $g(E')$ is smooth and hence is $\mathbf P^1$. The smooth-centre blowup and conic argument applies, as explained in [the normal-endpoint cube theorem](primitive-type-iii-cube-flop-invariance.md#the-generic-fibre-class-survives-every-small-step). Its surface singularities are rational double points, and the conic-fibre calculation gives

$$
d=8-\text{a nonnegative total singular-fibre charge}\le8.
\tag{6}
$$

The corrected formula, including double fibres with $D_n$ singularities, is [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Lemmas 3.1–3.2](https://arxiv.org/pdf/alg-geom/9707008#page=8).

If $E'$ instead has the explicit smooth-centre nonnormal conic geometry of [the conductor theorem](nonnormal-type-iii-conductor.md#result), its normalization is ruled over the smooth degree-two component cover. Both base curves are rational here. The cover has exactly two branch values, and that theorem gives $d=7$. This is the two-double-fibre case studied in [Gross, Theorem 1.4(a)](https://arxiv.org/pdf/alg-geom/9512002#page=7) and [Wilson, §3](https://arxiv.org/pdf/alg-geom/9707008#page=7). The hypothesis is not supplied by nonnormality alone; the [Brown–Wemyss source correction](ca-centre-saturation-exclusion.md#withdrawal-of-the-primitive-factor-source-claim) explains the missing singular-centre possibility.

Assume now that $E'$ is normal and $d\le6$. [Gross, Theorem 0.4 and Theorem 1.7](https://arxiv.org/pdf/alg-geom/9512002) supplies the smoothing in this normal rational scope. The strict projective smoothing and its Hodge-sum sign are in the established scope of [primitive-transition.md](primitive-transition.md): every such smoothing has

$$
\Delta\bigl(h^{1,1}+h^{2,1}\bigr)\ge12-2d\ge0.
\tag{7}
$$

The normal cases $d=7,8$ are not declared smoothable by this argument. Arbitrary singular-centre nonnormal exposures are a further remaining case; their degree is not classified here.

## Extend the carried Cartier polarization

Let

$$
\pi:\mathcal Z\longrightarrow\Delta,
\qquad \mathcal Z_0=Z
\tag{8}
$$

be an actual projective smoothing in the stated scope. Since $g$ is crepant and $Z$ is canonical, its singularities are rational. Hence

$$
H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0.
\tag{9}
$$

The vanishing of $H^2$ removes the line-bundle extension obstruction, and $H^1=0$ removes infinitesimal ambiguity. Thus $D$ extends to a line bundle $\mathcal D$ after shrinking the disc. An ample line bundle on $Z$ extends as well, which gives the usual projective preparation if one begins with the analytic smoothing.

Choose one positive integer $m$ for which $mA$ is globally generated. Then $mD=h^*(mA)$ is globally generated. Since $D$ is nef and big and $Z$ is klt with $K_Z\sim0$, Kawamata–Viehweg gives

$$
H^i(Z,mD)=0\quad(i>0).
\tag{10}
$$

Cohomology and base change identify $\pi_*\mathcal O_{\mathcal Z}(m\mathcal D)$ with a vector bundle near zero. Its evaluation map is surjective on the central fibre. The cokernel has proper support over the disc and misses zero, so it is zero after shrinking. Thus the same $m\mathcal D$ is relatively generated. Every $H_t=\mathcal D|_{T_t}$ is nef and semiample.

Flat intersection preserves the positive cube $H_t^3=D^3=V$, so $H_t$ is big. Its full section ring gives a birational semiample contraction on the smooth fibre. This establishes positivity on one fixed neighborhood of zero; no intersection of infinitely many neighborhoods is required.

For every integer $n$, flatness of the actual line bundle gives

$$
\begin{aligned}
\chi(T_t,nH_t)
&=\chi(Z,nD)\\
&=\chi(X',nH')\\
&=\frac{V}{6}n^3+\frac{c_2(X)H}{12}n.
\end{aligned}
\tag{11}
$$

The middle equality uses the rational singularities of $Z$, projection formula, and $H'=g^*D$. Comparing the smooth Calabi–Yau Riemann–Roch polynomial on $T_t$ proves the first two equalities in (4). Since the line bundles on both smooth fibres are nef and big, vanishing for every positive $n$ proves the section equality in (4).

In particular the high-Chern parameter, when used, remains unchanged:

$$
j=\frac{c_2(X)H-2V}{4}
=\frac{c_2(T_t)H_t-2H_t^3}{4}.
\tag{12}
$$

The multiplication maps of the section ring need not be unchanged; (4) asserts equality of its graded dimensions and numerical polarization data.

## The carried divisor remains an actual minimum

The forward construction gives $\mu_{\mathrm{mov}}(T_t)\le H_t^3=V$. Conversely, [reflexive-floor-polarization-transport.md](reflexive-floor-polarization-transport.md) applies to the actual canonical smoothing (8), with the nonfibred source $X'$, and gives

$$
V=\mu_{\mathrm{mov}}(X')
\le\max\{48,\mu_{\mathrm{mov}}(T_t)\}.
\tag{13}
$$

Since $V>48$, these two inequalities force (5). This is an equality of the actual minima, beyond preservation of the cube of one specified polarization. No assertion that the full nef cone or a specified divisor class on a different generic flop model specializes unchanged is needed.

Thus the selector's volume, Chern degree, number of sections, and minimum property survive the individual contraction-and-smoothing step. The [finite-step note](finite-minimum-type-iii-smoothing.md) treats the separate question of controlling how many exceptional primes can remain after a smoothing. That count does not follow from the extension of $D$ alone.

## Remaining issue

The construction preserves the actual selector and exposes a chosen null prime over its fixed full-ring target. It yields a nondecreasing Hodge-sum transition when the exposed divisor is normal and rational with degree at most six. It does not show that every null prime admits such an exposure, remove the normal degree-seven/eight possibilities, or classify singular-centre nonnormal exposures.

The subsequent target can still have isolated small exceptional curves and special-point geometry. Neither (4) nor (5) supplies an absolute value for the preserved minimum $V$. A terminal volume bound or a further mechanism handling those remaining configurations is still required for the original Hodge-sum proposition.

Follow-up (2026-10-23; scope corrected 2026-10-27): the [primitive cube theorem](primitive-type-iii-cube-flop-invariance.md) prevents the same normal degree-seven/eight residue from becoming a normal primitive divisor of degree at most six over this fixed target. Generic line-pair preservation gives a separate obstruction for the standard nonnormal conic residue. The [deformation-persistence theorem](rational-null-prime-deformation-persistence.md) preserves the exposed normal rational primitive contraction and its cube under small smooth deformation; its stated cohomological argument also covers the explicit rational nonnormal conic surface. The [residual numerical calculation](residual-ruled-divisor-numerical-obstruction.md) explains why the immediate modifications $H-E$ and $H+kE$ supply no replacement moving system in its specified scope. These statements do not settle arbitrary nonnormal exposures, simultaneous contractions, or changes of target or polarization.
