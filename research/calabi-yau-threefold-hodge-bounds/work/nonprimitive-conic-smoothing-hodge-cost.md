# Hodge cost of a nonprimitive conic smoothing

Date: 2026-10-23. Status: new deduction from the conic-blowup cotangent calculation and the topology of a rational surface, pending separate mathematical review. Primitivity is unnecessary for a uniform Hodge-cost bound when a joint contraction has a smooth conic-blowup model with one normal rational exceptional divisor. Every actual smoothing in this scope loses at most four in the Hodge sum, independently of the number of singular conic fibres. The result does not construct that smoothing or decrease the remaining null-prime count.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let

$$
g:X\longrightarrow Z
\tag{1}
$$

be a projective crepant birational morphism with the following properties.

* The exceptional locus is one integral normal rational divisor $E$, whose image is a smooth curve $C\simeq\mathbf P^1$.
* The morphism is the blowup of the reduced curve $C$. The target has canonical hypersurface singularities, and $p=g|_E:E\to C$ is the normal conic bundle in the conic-blowup cotangent calculation.
* The singularities of $E$ are rational double points.

No hypothesis $\rho(X/Z)=1$ is imposed. Write

$$
d=E^3=K_E^2,\qquad
\kappa=\sum_{q\in\operatorname{Sing}(E)}
\operatorname{rank}(\text{the ADE configuration over }q),\qquad
\rho_g=\rho(X/Z).
\tag{2}
$$

If $Z$ has an actual projective smoothing to a smooth strict Calabi–Yau threefold $T$, then

$$
\boxed{
\rho_g\le9-d-\kappa,\qquad
S(T)-S(X)\ge2\kappa-4\ge-4,
\qquad S=h^{1,1}+h^{2,1}.
}
\tag{3}
$$

Thus $S(X)\le S(T)+4$. If $\kappa\ge2$, the Hodge sum does not decrease. More precisely, if $\delta=h^{1,1}(X)-h^{1,1}(T)$, then

$$
\boxed{
e(X)-e(T)=28-4d,\qquad
\Delta h^{2,1}=14-2d-\delta,\qquad
\Delta S=14-2d-2\delta,
\qquad \delta\le\rho_g.
}
\tag{4}
$$

The hypothesis on the conic-blowup model is substantive. An arbitrary simultaneous contraction of several null divisors, or of a divisor together with other curves, has not been shown to admit this model.

## The vertical curve rank

Let $\nu:\widetilde E\to E$ be the minimal resolution. Rational double points are crepant, so

$$
K_{\widetilde E}^2=d.
\tag{5}
$$

The smooth rational surface $\widetilde E$ satisfies $b_1=b_3=0$. Noether's formula and the topological Euler formula therefore give

$$
12=K_{\widetilde E}^2+e(\widetilde E)
=d+2+b_2(\widetilde E),
\qquad b_2(\widetilde E)=10-d.
\tag{6}
$$

The exceptional ADE trees of $\nu$ have independent classes by their negative-definite intersection matrices. They have no first rational homology. Collapsing these trees consequently gives

$$
b_2(E)=b_2(\widetilde E)-\kappa=10-d-\kappa.
\tag{7}
$$

The proper pushforward $p_*:H_2(E,\mathbf Q)\to H_2(C,\mathbf Q)$ has rank one: an ample divisor on $E$ contains a curve dominating $C$, and its pushforward has positive degree. Every curve contracted by $g$ lies in a fibre of $p$ and hence belongs to the kernel of this map. Passing from homology classes on $E$ to numerical curve classes on $X$ can only decrease the dimension of their span. Thus

$$
\rho_g\le\dim\ker p_*=b_2(E)-1=9-d-\kappa.
\tag{8}
$$

This bound allows the distinct components of a singular conic fibre to be numerically independent on $X$. That is exactly the feature excluded by primitivity and needed for a joint contraction to absorb extra small-curve directions.

For a smooth rational conic bundle with $N$ simple degenerate fibres, $d=8-N$ and $\kappa=0$, so (8) becomes $\rho_g\le N+1$. In particular the relative rank may grow with $N$; the Hodge bound below cancels this growth.

## The Euler calculation does not require primitivity

The [normal conic calculation in primitive-transition.md](primitive-transition.md#rational-type-iii-divisor) derives the Euler difference from the blowup and normal-conic hypotheses. Its use of [Gross, *Primitive Calabi–Yau Threefolds*, equation (1.4.4) and the proof of Theorem 1.9](https://arxiv.org/pdf/alg-geom/9512002#page=8) does not require that the relative Picard rank be one. The present statement retains those geometric hypotheses explicitly.

For completeness, write $j:E\hookrightarrow X$, $k=c_1(\omega_E)$ and $f$ for a fibre class on $E$. The cotangent sequence has correction

$$
\mathcal A=[\Omega_{E/C}]-[\omega_E\otimes p^*\mathcal O_C(d-4)],
\qquad k^2=d,\quad kf=-2,\quad f^2=0.
\tag{9}
$$

Since $E$ is rational with rational double points, $\chi(\mathcal O_E)=1$ and its virtual second Chern number is $12-d$. Grothendieck–Riemann–Roch for the Cartier inclusion $j$, with normal bundle $\omega_E$, gives

$$
\int_X\operatorname{ch}_3(j_*\mathcal A)
=-(12-d)+2(d-4)+(6-d)=2d-14.
\tag{10}
$$

The cotangent classes of $X$ and $Z$ have first Chern class zero. Their third Chern-character difference is therefore minus one half of the corresponding tangent third-Chern difference. Hence

$$
e(X)-e_{\mathrm{vir}}(Z)=28-4d.
\tag{11}
$$

The target is a local complete intersection, and virtual Chern numbers are constant in an actual proper smoothing. Thus $e_{\mathrm{vir}}(Z)=e(T)$, proving the Euler equality in (4) on every smoothing component. Neither the rank estimate (8) nor the calculation (9)–(11) assumes existence of a smoothing.

## Picard extension and the uniform cost

The canonical target has rational singularities, so $H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0$. A finite independent collection of Cartier line bundles representing $N^1(Z)$ extends across a sufficiently small smoothing disk and remains independent on the smooth fibre. The [Picard lower-bound argument](primitive-transition.md#picard-lower-bound) uses only these vanishings; replacing the primitive rank difference by $\rho_g$ gives

$$
h^{1,1}(T)\ge\rho(Z)=h^{1,1}(X)-\rho_g,
\qquad \delta\le\rho_g.
\tag{12}
$$

No equality of the Picard ranks of the central and nearby fibres is asserted. In particular, the argument does not assume that the nonprimitive target is $\mathbf Q$-factorial.

The strict Calabi–Yau Euler identity and (11) now give

$$
\Delta S=14-2d-2\delta
\ge14-2d-2(9-d-\kappa)
=2\kappa-4,
\tag{13}
$$

which proves (3). In the smooth-surface case, increasing the conic discriminant count increases both the virtual Euler gain and the possible relative Picard loss, with exactly the cancellation displayed in (13).

## Interaction with the minimum selector

Suppose (1) lies over the carried full-ring model of a high-volume actual minimum selector:

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,\qquad
H=g^*D,\quad D=h^*A,\quad H^3=V>48.
\tag{14}
$$

For an actual canonical projective smoothing, the existing [polarization extension argument](relative-null-prime-exposure-and-polarization.md#extend-the-carried-cartier-polarization) uses $D$ and rational singularities, not primitivity. It preserves the carried nef-big Cartier polarization and its values $(V,c_2H,h^0(H))$. The [reflexive-floor transport theorem](reflexive-floor-polarization-transport.md) likewise preserves the actual minimum $V$ when the source remains in the stated nonfibred branch. Hence a smoothing satisfying the hypotheses above is a permitted minimum-preserving transition with additive Hodge cost at most four.

A smooth flop model may be used before (1), since flops preserve the smooth Hodge numbers and the carried selector. For example, a residual divisor together with adjoining small curves could be brought into a model in which those curves become independent components of singular conic fibres. If the resulting joint contraction is the blowup in (1) and actually smooths, (3) applies. The [primitive cube invariant](primitive-type-iii-cube-flop-invariance.md) does not exclude this operation: the lower-degree exceptional surface need not be primitively contractible.

This statement supplies a cost bound, not the joint contraction or its smoothing. The separate [null-prime specialization theorem](nonprimitive-null-prime-specialization.md) proves a count decrease when every surviving central null prime avoids the singular locus of $Z$; this condition is automatic when $E$ was the sole null prime. It gives a finite chain with total cost at most twenty if its support and actual-smoothing hypotheses hold at every step. Without that support condition, the small-factorialization argument of the [finite primitive program](finite-minimum-type-iii-smoothing.md) cannot be silently extended: it had a primitive two-alternative input. The general existence and count-decrease questions remain open.

No absolute bound for the preserved minimum volume or the final Hodge sum follows from the individual estimate (3). It identifies a broader class of possible transitions whose Hodge cost would remain controlled if the remaining geometric and specialization conditions can be supplied.

The count condition has since been weakened by [curve-slice specialization](curve-slice-null-prime-specialization.md): surviving null primes may meet the singular locus over finitely many points of the carried ample model. In particular, the finite chain with cost at most twenty applies when each contracted conic divisor is the sole null prime over its centre curve, even if distinct centre curves meet at special points. This does not supply the joint smoothing or handle a surviving prime containing the same singular curve.

For smooth rational conic surfaces with simple degenerate fibres and $d\ge5$, [the exact tangent-rank formula](nonprimitive-conic-tangent-rank.md) gives deformation tangent excess $9-d-\rho_g$. Its vanishing excludes smoothing at maximal relative rank. Thus every actual smooth degree-six or degree-five conic smoothing has $\Delta S\ge-2$, improving the general cost-four estimate in that scope. The degree-seven normal conic case has no smoothing at either possible rank. Singular degree-six conic surfaces are not included in that tangent-rank argument.

The smooth degree-six estimate is now sharp with no loss: [the component-class criterion and all-component theorem](degree-six-conic-all-component-neutrality.md) show that relative rank two is smoothable exactly when the two unordered fibre-component pairs agree in $N_1(X)$, and every such smoothing has $\Delta S=0$. Relative rank three is nonsmoothable by the tangent-rank theorem, while rank one already has the primitive neutral formula. Thus every actual smoothing with a smooth rational degree-six conic exceptional surface and two simple fibres is Hodge neutral. This conclusion does not use the smooth-surface tangent formula for singular exceptional surfaces.

For a degree-six conic surface with one $A_1$ point and relative rank two, [the singular-conic pagoda theorem](degree-six-singular-conic-pagoda.md) supplies a primitive width-two small contraction and a neutral chosen smoothing of the full target. Together with the surface-rank bound and the primitive theorem, [the normal degree-six directed reduction](degree-six-conic-all-component-neutrality.md#the-normal-degree-six-directed-reduction) now shows that every smoothable contraction in the normal rational degree-six conic-blowup scope admits a neutral choice. All-component neutrality in the singular rank-two case remains separate.

For a single smooth rational degree-five conic exceptional divisor of relative rank $\rho_g=2$ or $3$, [the discriminant theorem](degree-five-conic-discriminant-smoothing.md) and [resonance obstruction](degree-five-conic-resonance-obstruction.md) give an exact criterion for smoothing the same target. Every actual full smoothing has $(\Delta h^{1,1},\Delta h^{2,1})=(-\rho_g,4-\rho_g)$, hence cost zero or two. The constructed nonresonant smoothing satisfies [null-prime decrease without an incidence assumption](degree-five-conic-null-prime-decrease.md). In the resonant case the full target does not smooth, but a projective nodal face still gives a small removal of cost at most one. These eligible removals, together with the preceding neutral ones, have total cost at most $2e_0\le10$ across at most $e_0\le5$ steps. Producing the degree-five conic model from an arbitrary residual divisor remains open.

The [free conic theorem](free-conic-smoothing.md) now supplies actual full smoothing for every single smooth rational conic-blowup model with $d\le4$, without a relative-rank restriction. It gives the exact change $(-\rho_g,14-2d-\rho_g)$ on every smoothing component. The constructed general free smoothing has [null-prime decrease with no incidence restriction](free-conic-null-prime-decrease.md), so these steps realize the cost-four budget, totaling at most twenty over five removals. The [joint attachment criterion](joint-attachment-conic-blowup.md) constructs such a blowup from an actual joint face with a degree-eight scroll and four transverse ordinary attachments; a primitive degree-seven divisor already needs only two attachments, via the degree-five theorem. Existence of that global joint face remains an explicit geometric condition.
