# Degree-six conic smoothing and all-component neutrality

Date: 2026-10-25. Status: new deduction from the explicit two-node smoothing and the exact deformation tangent dimension, pending separate mathematical review. A balanced degree-six conic contraction of relative Picard rank two has a smooth irreducible deformation base. Every actual smoothing has Hodge change $(-1,+1)$, not merely the smoothing constructed through its two-node partial resolution. The conclusion applies to the stated smooth conic-blowup geometry.

## Result

Let

$$
g:X\longrightarrow Z
\tag{1}
$$

be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume its entire exceptional locus is one smooth rational divisor $E$, its image is $C\simeq\mathbf P^1$, and $g$ is the blowup of the reduced curve $C$ in a target with canonical hypersurface singularities. Suppose

$$
E^3=6,\qquad \rho(X/Z)=2,
\tag{2}
$$

and that $E\to C$ has two simple reducible fibres $A_1+B_1$ and $A_2+B_2$. Assume these fibres are balanced in the ambient numerical curve space: after labeling components,

$$
[A_1]=[A_2],\qquad [B_1]=[B_2]
\quad\text{in }N_1(X).
\tag{3}
$$

Writing $h=h^{2,1}(X)$, the analytic semiuniversal deformation base is smooth:

$$
\boxed{\operatorname{Def}(Z)\simeq(\mathbf C^{h+1},0).}
\tag{4}
$$

Its smooth-fibre locus is nonempty. Every actual projective smoothing $Z\rightsquigarrow T'$ satisfies

$$
\boxed{
h^{1,1}(T')=h^{1,1}(X)-1,\qquad
h^{2,1}(T')=h^{2,1}(X)+1,\qquad
S(T')=S(X).
}
\tag{5}
$$

Thus the possible additive cost two in the general degree-six rank-two estimate does not occur in the balanced case. Relative Picard rank two does not force a Picard drop of two under smoothing.

## Exact criterion in the smooth case

The companion [quadratic relation theorem](degree-six-conic-quadratic-relation.md) proves the converse. In the same smooth conic-blowup and rank-two scope, if the pairs in (3) do not coincide under either labeling, then the full analytic deformation germ is the product of $\operatorname{Def}(X)$ with $\operatorname{Specan}(\mathbf C[u]/(u^2))$. Its reduced locus consists entirely of singular blowdowns, so no actual smoothing exists.

Consequently the component-class relation gives a necessary and sufficient criterion:

| Ambient relation between the two unordered component pairs | Full deformation base | Actual smoothing |
| --- | --- | --- |
| The pairs coincide | Smooth of dimension $h+1$ | Exists; every smoothing has change $(-1,+1)$ |
| The pairs differ | $\operatorname{Def}(X)$ times the dual numbers | None |

The converse uses a normalized nonzero quadratic obstruction and the full blowdown locus. It is not inferred from the cone calculation alone. The forward implication uses the projective two-node contraction and the Euler argument, rather than assuming that a vanishing quadratic obstruction integrates.

## One actual neutral smoothing

The construction is proved in [degree-six-rank-two-flop-geometry.md](degree-six-rank-two-flop-geometry.md#balanced-smoothing-of-the-entire-conic-target). Balance makes the common class of $A_1,A_2$ an extremal ray. Both curves have normal bundle $\mathcal O(-1)^{\oplus2}$ and are disjoint, so its projective contraction is primitive and small:

$$
X\xrightarrow{p}W\longrightarrow Z,
\qquad \operatorname{Sing}(W)=\{\text{two ordinary nodes}\}.
\tag{6}
$$

Numerical curve equality is rational homological equality because $H^2(X)$ is spanned by divisor classes. The full-support relation $[A_1]-[A_2]=0$ therefore gives an actual projective smoothing of $W$. Its smooth fibre $T$ has Hodge change $(-1,+1)$ by the ordinary two-node formula.

The companion proof establishes that this also smooths $Z$ itself. Use the auxiliary polarization $D=g^*B$ for ample Cartier $B$ on $Z$. Its sole null prime is $E$, and $EA_1=EA_2=-1$. The [small-transition count theorem](small-transition-null-prime-decrease.md) makes the continued full-ring map $T\to Z_t$ small. The full-ring family is flat with central fibre $Z$ and remains a local complete intersection after shrinking.

The conic virtual Euler difference and the two-node Euler difference agree:

$$
e(X)-e_{\mathrm{vir}}(Z)=4=e(X)-e(T).
\tag{7}
$$

Virtual Euler number is constant in that flat lci family. A nontrivial small crepant map to an isolated cDV target would give

$$
e(T)-e_{\mathrm{vir}}(Z_t)
=\sum_z(n_z+\mu_z)>0,
\tag{8}
$$

contradicting (7). Thus $T\to Z_t$ is an isomorphism, and the family actually smooths the original $Z$. This verifies the existence input and its Hodge numbers; a local smoothing germ alone would not suffice.

## Equality of dimension and embedding dimension

The [exact tangent-rank theorem](nonprimitive-conic-tangent-rank.md) gives an injective blowdown differential and

$$
\dim\operatorname{coker}\bigl(T\operatorname{Def}(X)
\longrightarrow T\operatorname{Def}(Z)\bigr)
=9-E^3-\rho(X/Z)=1.
\tag{9}
$$

Bogomolov–Tian–Todorov gives $\dim\operatorname{Def}(X)=h$. Consequently $\operatorname{Def}(Z)$ has embedding dimension exactly $h+1$. Realize it as a closed analytic subgerm $B\subset W$, where $W\simeq(\mathbf C^{h+1},0)$ is smooth and minimal.

Take a sufficiently small representative of the semiuniversal family. Versality is open for proper deformations of compact complex spaces; its general statement and deformation-theory scope are recorded in [Buchweitz–Flenner, §6.1, introduction and Theorem 6.1.5](https://grk1670.math.uni-hamburg.de/moduli2013/BuchweitzFlenner-Defotheory.pdf#page=139). The family is therefore formally versal at nearby points representing the smooth fibres $T$ constructed above.

The deformation germ of such a $T$ is smooth of dimension $h^{2,1}(T)=h+1$. A formally versal base at that point has local dimension at least $h+1$: its complete local algebra is formally smooth over a hull for the unobstructed deformation functor. Thus $B$ has a component through the origin of dimension at least $h+1$. Together with the embedding into $W$, this gives

$$
\dim_0 B=\operatorname{embdim}_0 B=h+1.
\tag{10}
$$

Equivalently, let $I\subset\mathbf C\{a_1,\ldots,a_{h+1}\}$ define $B$. A nonzero ideal in this regular local domain has positive height and cuts dimension to at most $h$. Equation (10) therefore forces $I=0$. This proves (4) as an analytic space, including the absence of a nilpotent thickening or a second smaller component.

Only one smoothing with the maximal allowed deformation dimension is used. No prior assertion that all first-order directions integrate is needed; their integrability follows from (4).

## Every smoothing has the same Hodge number

Take a small connected ball representative of the smooth base (4). Properness makes the singular-fibre locus a closed analytic subset. It is proper because the neutral construction supplies a smooth fibre. The complement

$$
U=\{b\in\operatorname{Def}(Z):Z_b\text{ is smooth}\}
\tag{11}
$$

is connected after shrinking: the complement of a proper complex analytic subset in a small ball is path connected.

The family over $U$ is smooth and proper. An ample line bundle on $Z$ extends after shrinking because $H^2(Z,\mathcal O_Z)=0$, and remains ample; hence this is a projective smooth family. Hodge numbers are constant on connected $U$ and equal those of the constructed $T$, proving (5).

Every sufficiently small actual smoothing of $Z$ is induced from its semiuniversal germ. Its noncentral smooth fibres lie in $U$, including a smoothing with higher contact order at the origin. Thus the conclusion concerns every smoothing component and every such arc.

This connectedness argument avoids assuming that the semiuniversal family stays minimal at every nearby point. Open versality is used for the dimension lower bound, and Hodge invariance supplies the all-component conclusion.

## A directed minimum-preserving step

Suppose (1) lies over the full-ring model of an actual minimum-selector polarization $H$, with $H^3=\mu_{\mathrm{mov}}(X)>48$ in the stated nonfibred-source scope. The primitive contraction (6) is over that model. Its intersection vector with the null primes is nonzero because $EA_i=-1$.

The existing small-transition theorem therefore preserves the Hilbert polynomial and actual minimum of $H$, decreases the number of null primes by at least one, and has zero Hodge-sum cost. The auxiliary $D=g^*B$ is used only to show that the original conic target smooths; it does not replace the carried selector $H$.

The result requires a smooth rational conic surface, two simple fibres, the conic-blowup model, relative rank two and ambient balance. Singular degree-six exceptional surfaces require a separate calculation. Higher conic discriminant degree is not covered by the one-extra-tangent argument.

## The normal degree-six directed reduction

The separate [singular-conic pagoda calculation](degree-six-singular-conic-pagoda.md) handles a normal degree-six $E$ with one $A_1$ singularity and relative rank two. Its exact local target is $xy=z^2(z+t^2)$. Contracting either component of the special fibre gives a primitive width-two pagoda, so a neutral actual smoothing exists and removes a null-prime direction. The Euler argument again makes it a smoothing of the full conic target. All-component neutrality is not asserted for this singular case.

In the normal rational conic-blowup scope, degree six has total conic discriminant charge two. The corrected classification gives only two smooth line-pair fibres, one line pair with one $A_1$ singularity, or one double line with two $A_1$ singularities. The vertical-rank bound gives $\rho_g\le3-\kappa$, where $\kappa$ is the surface ADE rank. Combining the present calculation, the pagoda calculation, and the accepted primitive degree-six theorem gives:

| Surface and relative rank | Smoothability conclusion | Hodge conclusion |
| --- | --- | --- |
| Any listed surface, $\rho_g=1$ | Primitive degree-six smoothing exists | Every smoothing is neutral |
| Smooth $E$, $\rho_g=2$, balanced | Smoothing exists | Every smoothing is neutral |
| Smooth $E$, $\rho_g=2$, unbalanced | No smoothing | The full base is the square-zero thickening described above |
| Smooth $E$, $\rho_g=3$ | No smoothing | Maximal-rank tangent obstruction |
| One $A_1$ on $E$, $\rho_g=2$ | Forced width-two smoothing | A neutral smoothing can be chosen |

The double-line case has $\kappa=2$ and hence $\rho_g=1$, so it is already in the first row. Thus whenever a contraction in this normal degree-six conic-blowup scope actually smooths, a Hodge-neutral smoothing can be chosen. Every nonprimitive smoothable case also supplies a primitive small removal over the same carried ample model. These removals use the existing finite null-prime budget and introduce no additive Hodge cost.

What remains here is the all-component Hodge statement for the one-$A_1$, rank-two case, not existence of a neutral directed step. Nonnormal surfaces, additional exceptional curves outside $E$, several exceptional divisors, and larger conic discriminant charge are outside this classification.

