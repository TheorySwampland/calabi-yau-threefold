# Gorenstein Rees discrepancy and the null-curve budget

Date: 2026-10-23. Status: proved extension of the smooth-center discrepancy estimate. Finite duality replaces the ordinary Jacobian calculation and permits Rees centers on the canonical Gorenstein ample model. This transfers the bounded-target Hodge arguments to the stated positive-curve-lci, zero-evaluation-excess setting with arbitrary null-base structure.

## Local estimate

Let $(R,\mathfrak m)$ be a normal Gorenstein local domain of dimension $c$, essentially of finite type over a characteristic-zero field. Let $v$ be a normalized Rees valuation of a nonzero ideal $I\subset R$, centered at the closed point, and write $q=v(I)>0$. Then

$$
\boxed{A_R(v)\le cq.}
\tag{1}
$$

The discrepancy is defined using a generator of the invertible canonical module of $R$. Canonical singularities are not needed for the local upper bound; they will ensure nonnegative relative canonical coefficients in the global application.

First suppose $I$ is primary. Choose a parameter reduction $J=(f_1,\ldots,f_c)\subset I$. The normalized blow-ups and Rees valuations of $I$ and $J$ agree, and $v(J)=q$. The existence and reduction facts are the same as in the [smooth-center proof](minimum-selector-exceptional-discrepancy-budget.md#a-local-rees-discrepancy-estimate).

After completion and choice of a coefficient field $k$, the parameter map gives a finite inclusion

$$
S=k[[f_1,\ldots,f_c]]\subset R.
\tag{2}
$$

It is flat because $R$ is Cohen–Macaulay and $S$ is regular of the same dimension. It is a finite Gorenstein map: the parameter fibres are zero-dimensional Gorenstein rings. The relative dualizing module is invertible, and finite duality identifies it with $\operatorname{Hom}_S(R,S)$. The trace functional supplies a regular section, nonzero at the generic point. These facts, including its interpretation as the effective different, are recorded in [Stacks Project, §49.16, Lemma 49.16.1 and Remarks 49.16.2–3](https://stacks.math.columbia.edu/tag/0C14); the finite dualizing-module description is [§49.2](https://stacks.math.columbia.edu/tag/0BUK).

Choose a generator $\Omega_R$ of $\omega_R$. On the common function field, write the pullback of the base volume form as

$$
df_1\wedge\cdots\wedge df_c=J_{R/S}\Omega_R,
\qquad 0\ne J_{R/S}\in R.
\tag{3}
$$

The membership $J_{R/S}\in R$ follows from the regular trace section just described. It does not assume that the module of Kähler differentials of $R$ is locally free.

The normalized blow-up of $J$ is finite over the blow-up of the maximal ideal of $S$. Therefore $v$ lies over the ordinary exceptional valuation $w$ of $S$, with

$$
v|_{\operatorname{Frac}S}=q w.
\tag{4}
$$

The base volume form has order $c-1$ at $w$. Characteristic zero gives tame different exponent $q-1$ along the corresponding divisorial discrete valuation. Hence its pullback has order $q(c-1)+(q-1)=cq-1$. Comparing with (3) gives

$$
A_R(v)-1+v(J_{R/S})=cq-1,
\qquad
A_R(v)=cq-v(J_{R/S})\le cq.
\tag{5}
$$

For nonprimary $I$, choose $N$ with $Nv(\mathfrak m)>q$ and replace $I$ by $I+\mathfrak m^N$. The generator image of the chosen Rees prime has dimension $c-1$: normalization is finite over the ordinary blow-up, whose closed fibre embeds in the generator projective space. After dividing by a generator of value $q$, every added coordinate vanishes on that prime. Its image and dimension are unchanged, so the prime remains a Rees prime of the primary ideal, with the same $q$. This proves (1) in general.

## Application on the ample model

Use the hypotheses of [null-curve nonplane charge](null-curve-nonplane-charge-bound.md). Thus $X$ is smooth strict Calabi–Yau, $H$ is a free birational minimum selector with $c_2(X)H\ge2H^3$, and

$$
f:X\longrightarrow Z,\qquad H=f^*A
\tag{6}
$$

is its crepant Gorenstein cDV ample model, with fibres of dimension at most one. Fix an actual genuine rank-six relation with three-dimensional image. Assume every positive-$H$-degree base curve is generically lci and that the canonical full-evaluation excess is $\gamma=0$. Null base curves may have arbitrary non-lci or nonreduced structure. Neither the existence of the relation nor $\gamma=0$ is inferred here from a numerical theta estimate.

On a smooth resolution of the normalized coordinate graph over $Z$, use $L=\pi^*A-\sum q_FF$. Every divisor whose coordinate image is a surface is a Rees prime over $Z$; further-resolution divisors have coordinate image of dimension at most one. Crepancy gives

$$
A_X(F)=A_Z(F).
\tag{7}
$$

Localizing at a generic center and applying (1) therefore gives

$$
A_X(F)\le2q_F\quad\text{for curve centers on }Z,
\qquad
A_X(F)\le3q_F\quad\text{for point centers on }Z.
\tag{8}
$$

A divisor above a null curve on $X$ whose image in $Z$ is a point belongs to the second case. The classification is by its center on $Z$.

The established charges on this normalized graph are

$$
b_C\le44,
\qquad \mu_{P,\mathrm{np}}\le182250,
\qquad \mu_{\mathrm{np}}\le182294.
\tag{9}
$$

Write $K_{\mathrm{safe}}$ for the relative canonical components with surface image, excluding those centered at points of $Z$ whose images are planes. Equations (8)–(9) give

$$
\boxed{L^2K_{\mathrm{safe}}
\le2b_C+3\mu_{P,\mathrm{np}}
\le546838.}
\tag{10}
$$

The coarser bound $3\mu_{\mathrm{np}}\le546882$ is also valid for the nonplane contribution. All components used in (10) have been accounted for on the normalized graph over $Z$; no uncontrolled additional charge from a contracted null curve is omitted.

## Transfer of the bounded-target conclusion

Let $e\le12$ be the map degree and let $J_{\mathrm{pp}}$ be the degree of the negative norm boundary restricted to plane images with a point-centered Rees prime over $Z$. By (10),

$$
\deg\Gamma^-\le J_{\mathrm{pp}}+\frac{546838}{e}.
\tag{11}
$$

The coordinate image has degree at most $48$, and the reduced exceptional surface union, including all target planes, has degree at most $209942$. Applying the [negative-mass branch bound](norm-negative-mass-branch-bound.md) yields

$$
\boxed{\deg B_{\mathrm{total}}
\le209942+12(2\cdot48+2)+546838+eJ_{\mathrm{pp}}
=757956+eJ_{\mathrm{pp}}.}
\tag{12}
$$

One may use the rounder bound $758000+eJ_{\mathrm{pp}}$. Thus the nonuniruled-target conclusion, the effective-norm or bounded-negative-mass criterion, the [normal canonical target theorem](uniform-mori-chamber-rigid-boundary-bound.md), and the [normal $\mathbf Q$-factorial target theorem](minimum-selector-q-factorial-target-bound.md) carry over to the present source hypotheses. Their target arguments require the bounded graph data and minimum-selector plane rigidity; both remain available here. In the canonical Fano chamber argument, replace the compact offset bound by $8+546838/e$.

The [normalization conductor estimate](minimum-selector-normalization-conductor-budget.md) and [intrinsic low-degree quadric reduction](general-quadric-canonical-reduction.md) concern the target alone and are unchanged. The general uniruled nonnormal or normal non-klt, non-$\mathbf Q$-factorial target case still requires control of $J_{\mathrm{pp}}$. This note does not establish $\gamma=0$ for every actual relation, generic lci structure on positive-degree curves, or freeness of every minimum selector.

## Plane-graph continuation

Under this note's actual-relation source hypotheses, the [plane graph theorem](plane-intersection-graph-norm-bound.md) applies with bounded remainder $C=546838$ and at most $27648$ negatively marked planes. If each marked plane meets the target singular locus in a finite set and the graph spectral radius is less than $A-1$, it bounds $eJ_{\rm pp}$ and hence the complete branch degree and both source Hodge numbers. The maximum-valence condition at most $A-2$ gives the explicit branch bound $757956+27648\cdot546862$. No such graph or singular-locus condition is asserted automatically.
