# Free smoothing of a normal conic contraction

Date: 2026-10-25. Status: extension of the free-section argument to normal rational conic exceptional surfaces with Du Val singularities, pending separate mathematical review. The whole target smooths when the cube is at most four. The subsequent [one-divisor specialization theorem](single-divisor-smoothing-null-prime-decrease.md) removes the original parity limitation and makes every constructed smoothing decrease the carried null-prime count.

## Result

Let $g:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume that its entire exceptional locus is one integral normal rational divisor $E$, that $g(E)=C\simeq\mathbf P^1$, and that $g$ is the blowup of the reduced smooth curve $C$ in a target with canonical hypersurface singularities. Assume that $p=g|_E:E\to C$ is a flat plane-conic bundle and that $E$ has only Du Val singularities. Put

$$
d=E^3=K_E^2\le4,\qquad
\kappa=\sum_{x\in\operatorname{Sing}(E)}\operatorname{rank}(\mathrm{ADE}_x),\qquad
\rho=\rho(X/Z).
\tag{1}
$$

Let $\Delta_C$ be the scheme-theoretic discriminant divisor of the conic bundle; its multiplicities are retained. Then:

* The natural free-quotient map is surjective:

$$
T\operatorname{Def}(Z)\twoheadrightarrow
H^0(C,\mathscr L),\qquad
\mathscr L\simeq\mathcal O_C(4-d)\simeq K_C^2(\Delta_C).
\tag{2}
$$

* The entire analytic deformation base is smooth. A general section in (2), chosen nonzero at every dissident point and with simple zeros elsewhere, lifts and integrates to an actual projective smoothing of the original target $Z$.
* Every actual smoothing to a smooth strict Calabi–Yau threefold $T$ satisfies

$$
\boxed{
\Delta S\ge2\kappa-4\ge-4.
}
\tag{3}
$$

No smoothness assumption on $E$ is imposed. In particular the local smoothing statement includes line-pair fibres meeting at a surface singularity and doubled fibres with Du Val singularities.

Suppose in addition that $X\to Z\to Y$ lies over the carried full-ring model, with carried Cartier divisor $H=g^*D$, and that all fibres of $X\to Y$ have dimension at most one. Under the established minimum-transport hypotheses, the constructed smoothing preserves the carried Hilbert polynomial and actual minimum volume. The [one-divisor specialization theorem](single-divisor-smoothing-null-prime-decrease.md) now gives $e_T\le e_X-1$ without an incidence or discriminant-parity condition. In particular $e_X=1$ gives $e_T=0$.

The direct nonsquare proof below remains useful when $d<4$ or a discriminant multiplicity is odd. The new theorem handles the all-even degree-four case by factorialization and an actual small transition, using the same smooth general fibre. No exact singular-surface deformation-dimension formula is asserted.

## The free quotient records a unit perturbation

The reduced singular locus of $Z$ is exactly $C$. Away from finitely many dissident points its analytic transverse type is $A_1$. In a local hypersurface chart $F=0$, let $I_C$ be the reduced curve ideal and $J_F$ the Jacobian ideal. Since $J_F\subset I_C$, restriction of perturbing equations gives

$$
0\longrightarrow I_C/J_F\longrightarrow
\mathcal O_Z/J_F\longrightarrow\mathcal O_C\longrightarrow0.
\tag{4}
$$

The first term has finite length because $J_F=I_C$ at every transverse $A_1$ product point. It is exactly the maximal zero-dimensional submodule, since $\mathcal O_C$ is pure. Thus the quotient of $\mathcal T_Z^1$ by its finite-support torsion is an invertible sheaf on $C$, and its value is the restriction to $C$ of the first-order perturbation.

In particular a nonzero free value at a dissident point means that the perturbation is a unit at that point. The [unit-section lemma](unit-free-section-smoothing.md#the-free-quotient-is-the-coefficient-on-the-curve) proves this identification, including compatibility with any other finite-kernel quotient onto a line bundle on $C$. There is no additional vanishing factor at a singular conic fibre.

For completeness, the line bundle and the discriminant can be identified without classifying the special fibres. Put $V=I_C/I_C^2$, the rank-three conormal bundle, and let $R$ be the line of local hypersurface equations restricted to $C$. The transverse quadratic part is a map $R\to\operatorname{Sym}^2V$. Adjunction and the trivial canonical bundle give

$$
R=K_C\otimes\det V,
\qquad
\mathscr L=R^{-1}.
\tag{5}
$$

The relative anticanonical embedding of the conic identifies $V=p_*\omega_E^{-1}$. Rationality, Du Val Riemann–Roch and fibre cohomology give $\deg V=d-2$. Hence $\deg R=d-4$ and $\mathscr L=\mathcal O_C(4-d)$.

The determinant of the quadratic form cuts out the possibly nonreduced discriminant, with

$$
\mathcal O_C(\Delta_C)
=(\det V)^2\otimes R^{-3},
\qquad \deg\Delta_C=8-d.
\tag{6}
$$

Combining (5)–(6) gives $K_C^2(\Delta_C)=R^{-1}=\mathscr L$, as in (2). The calculation keeps doubled and higher-multiplicity discriminant points.

## Global lifting retains the normal surface case

Let $j:E\hookrightarrow X$, and put

$$
B=j_*\Omega_{E/C}^1,
\quad A=\ker(\Omega_X^1\to B),
\quad M=g^*\Omega_Z^1.
$$

The conic-blowup cotangent sequences are

$$
0\longrightarrow A\longrightarrow\Omega_X^1\longrightarrow B\longrightarrow0,
\tag{7}
$$

$$
0\longrightarrow G\longrightarrow M\longrightarrow A\longrightarrow0,
\qquad
G=j_*\bigl(\omega_E\otimes p^*\mathscr L^{-1}\bigr).
\tag{8}
$$

These are the normal-surface sequences in [Gross, *Primitive Calabi–Yau Threefolds*, equation (1.4.4) and the calculation of $G$, pp. 8–11](https://arxiv.org/pdf/alg-geom/9512002#page=8). The proof of his Theorem 1.9 explicitly uses them without primitivity. Their use here requires the stipulated smooth source and actual reduced-centre blowup.

One can see why the kernel in (8) is still invertible on singular $E$. In a local blowup chart the pulled-back hypersurface relation has a common exceptional factor $z$, so its differential presentation is $\mathcal O_X^4/\mathcal O_X(zh)$. The residual vector $h$ has no divisorial common factor. The torsion submodule is $\mathcal O_Xh/\mathcal O_Xzh\simeq\mathcal O_E$, even if $h$ vanishes in higher codimension. Adjunction supplies the transition bundle in (8). This step does not require the conic surface itself to be smooth.

Dualizing (8) globally gives

$$
\operatorname{Ext}^1_X(M,\mathcal O_X)
\longrightarrow\operatorname{Ext}^1_X(G,\mathcal O_X)
\xrightarrow{\delta}\operatorname{Ext}^2_X(A,\mathcal O_X).
\tag{9}
$$

Rational singularities and the cotangent comparison identify the first group with $T\operatorname{Def}(Z)$. Cartier-divisor duality identifies the second with $H^0(C,\mathscr L)$.

The map $\delta$ is zero. Here the needed vanishing $H^0(E,\Omega_{E/C}^1)=0$ remains valid for every normal rational Du Val conic surface, including the higher doubled-fibre types: [the relative-differential lemma](unit-free-section-smoothing.md#global-relative-differential-vanishing) proves it using torsion-freeness of $\Omega_E^1$, rationality of its resolution, and the nonzero fibre Chern class. It does not use the old restricted doubled-fibre classification.

Consequently (7) embeds $H^1(X,A)$ into $H^1(X,\Omega_X^1)$. A class in its image restricts on a resolution of $E$ to a multiple of the fibre class, so it has degree zero on every $g$-contracted curve. Such ambient divisor classes are generated over $\mathbf C$ by pullbacks from $Z$; their $d\log$ classes lift through $H^1(X,M)$. Thus the boundary $H^1(X,A)\to H^2(X,G)$ is zero. Serre duality proves

$$
\delta=0.
\tag{10}
$$

This is the connecting-map argument in [Gross, diagram (1.7.2) and the proof of Theorem 1.9, pp. 18–19](https://arxiv.org/pdf/alg-geom/9512002#page=18), with the normal-surface vanishing just justified. It proves surjectivity in (9).

Finally this surjection is the coefficient map in (4), rather than an unrelated line-bundle quotient. The local presentation above gives the inclusion $G\hookrightarrow M$ by the residual vector $h$; the map of its two one-relation resolutions is the identity in relation degree. The induced Ext map therefore sends a perturbing equation to its restriction to $z=0$. After pushforward this is its restriction to $C$. Equivalently, the natural local-to-global Ext diagram commutes with the finite-kernel pure quotient (4). Thus the global surjection supplies exactly the nonzero values needed in the local smoothing lemma.

## Integration gives full smoothing

The torsion in $\mathcal T_Z^1$ has finite support and its quotient is $\mathscr L$. Since $d\le4$,

$$
H^1(Z,\mathcal T_Z^1)=H^1(C,\mathscr L)=0.
\tag{11}
$$

The target is locally a hypersurface, so the formal local obstruction group is this first cohomology group. Canonical Calabi–Yau unobstructedness, [Gross, *Deforming Calabi–Yau Threefolds*, Theorem 2.2 and Remark 2.17 in the 2025 revision](https://arxiv.org/pdf/alg-geom/9506022#page=15), makes $\operatorname{Def}(Z)$ smooth. No target factoriality or primitivity is required.

Choose a section $s$ of $\mathscr L$ which is nonzero at every dissident point and whose zeros elsewhere are simple. Such sections form a nonempty open set because $\deg\mathscr L=4-d\ge0$. Lift $s$ using (9)–(10), and integrate it in the smooth base.

At a dissident point, the free value is a unit first-order perturbation. The total family is therefore smooth there. The parameter function on this smooth germ has zero as its only sufficiently small critical value: it is constant on each irreducible component of its analytic critical locus, and every component of the germ meets the central point. Hence every sufficiently small nonzero fibre is smooth near that point. At an ordinary transverse $A_1$ point, the Morse normal form and the simple-zero condition exclude a singular fibre point in the same way as in [the unit-section lemma](unit-free-section-smoothing.md#a-simple-zero-on-the-generic-locus-also-smooths).

Compactness of $C$ gives a common punctured parameter disk. The rest of the central target was smooth, so properness proves full smoothness of the nearby target. An ample Cartier line bundle extends because $H^2(Z,\mathcal O_Z)=0$ and remains ample. The resulting smoothing is projective and retains the strict Calabi–Yau conditions.

The original target itself has now been smoothed. Gross's weaker partial-resolution conclusion is not being substituted for this local argument.

## Hodge cost and the sole-prime removal

The established [normal-conic Hodge-cost theorem](nonprimitive-conic-smoothing-hodge-cost.md) applies to the actual smoothing just constructed. If $\delta=h^{1,1}(X)-h^{1,1}(T)$, it gives

$$
\rho\le9-d-\kappa,\qquad
\delta\le\rho,\qquad
\Delta S=14-2d-2\delta\ge2\kappa-4.
\tag{12}
$$

This proves (3), including nondecrease when $\kappa\ge2$.

Suppose $E$ is the sole carried null prime. Then $Z\to Y$ has no exceptional prime divisor. A hypothetical null prime on the geometric generic smooth fibre has, after a finite parameter change, a horizontal closure with a nonzero effective central surface cycle. Constancy of the carried square degree makes every component of that cycle null on $Z$. There is no such central prime, a contradiction. This is exactly [effective-cycle specialization before any Cartier assumption](nonprimitive-null-prime-specialization.md#specialization-without-a-cartier-assumption). Therefore

$$
\boxed{e_X=1\quad\Longrightarrow\quad e_T=0.}
\tag{13}
$$

Neither a square-root obstruction nor Cartierness of the horizontal closures enters (13). Thus every normal conic contraction in the theorem is an actual sole-prime removal of cost at most four, including the even-discriminant degree-four cases.

The carried Cartier extension and the established reflexive-floor transport preserve the Hilbert polynomial and actual minimum in their stated nonfibred-source scope. No lower Chern bound or even-cover hypothesis is used.

## The direct nonsquare proof

For the stronger count with arbitrary surviving central primes, retain the scheme-theoretic divisor $\Delta_C$ in (6). Choose the same good free section $s$ and a nonzero rational differential $\omega$ on $C$. The generic transverse coefficient has square class

$$
a_1=\frac{s}{4\omega^2}\in\mathbf C(C)^*/\mathbf C(C)^{*2}.
\tag{14}
$$

This is the volume-normalized coefficient from the quadratic conormal construction (5)–(6). Changing the rational differential or the normalized transverse coordinates multiplies it by a square. At a marked point where $s$ is nonzero as a section of $K_C^2(\Delta_C)$,

$$
\operatorname{ord}_p(a_1)\equiv-\operatorname{mult}_p\Delta_C\pmod2.
\tag{15}
$$

Every simple zero of $s$ away from the discriminant also gives odd valuation.

If $d<4$, the degree $4-d$ is positive, so the selected section has at least one simple zero. If $d=4$ and some discriminant multiplicity is odd, (15) gives an odd valuation instead. In either case $a_1$ is nonsquare. The [nonsplit transverse-family and parafactoriality proof](free-conic-null-prime-decrease.md#cartier-multiples-after-defining-the-generic-divisors) applies without requiring smoothness of $E$: after the necessary finite parameter changes, horizontal divisor closures have Cartier multiples at the generic point of $C$, and four-dimensional complete-intersection parafactoriality extends these multiples over its remaining closed points. Effective-cycle support and the negative-definite carried intersection matrix then give

$$
e_T\le e_X-1.
\tag{16}
$$

For $d=4$, the remaining discriminant possibilities with all multiplicities even are $\Delta_C=4p$ or $\Delta_C=2p+2q$. The chosen free section is then nowhere zero, and (14) has only even valuations, hence is a square over $\mathbf C(C)$. The nonsplit class-group proof cannot be invoked. The [one-divisor specialization theorem](single-divisor-smoothing-null-prime-decrease.md#the-even-discriminant-conic-case) supplies (16) in precisely this remaining case: a total-space factorialization either leaves the divisor unextracted, allowing direct cycle counting, or extracts it and produces an actual small transition with a nonzero null-prime label. The smooth general fibre and its Hodge cost are unchanged. Thus arbitrary surviving-prime incidence and all discriminant multiplicities are now covered.

The theorem requires an actual smooth-source reduced-centre blowup. A surface appearing only as the relative anticanonical image of a smooth divisor does not by itself supply that threefold model. Additional exceptional divisors, extra isolated small curves, nonnormal conic surfaces, and singular centre curves remain outside the statement.
