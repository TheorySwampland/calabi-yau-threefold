# Null-prime decrease for a free conic smoothing

Date: 2026-10-25. Status: new application of the nonsplit transverse-family argument to the actual free conic smoothing. This removes the surviving-divisor incidence restriction for the smooth rational conic-blowup model with at least four simple degenerate fibres. Together with the free-quotient lifting theorem, it supplies an actual removal at cost at most four.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,\qquad
H=g^*D,\quad D=h^*A
\tag{1}
$$

factor a carried full-ring morphism, with $A$ ample Cartier and all fibres of $X\to Y$ of dimension at most one. Assume that the entire exceptional locus of $g$ is one smooth rational divisor $E$, that $g(E)=C\simeq\mathbf P^1$, that $Z$ has canonical hypersurface singularities, and that $g$ is the blowup of the reduced curve $C$.

Assume the conic bundle $E\to C$ has $N$ simple line-pair fibres and

$$
N\ge4,\qquad d=E^3=8-N\le4.
\tag{2}
$$

Let $e$ be the number of null primes of $H$ on $X$. The [free conic smoothing theorem](free-conic-smoothing.md) constructs an actual projective smoothing of $Z$ by lifting a general section of $K_C^2(B)$, where $B$ is the reduced degree-$N$ discriminant divisor.

For a sufficiently general smooth fibre $T$ of such a smoothing, the continued carried divisor has null-prime count

$$
\boxed{e_T\le e-1.}
\tag{3}
$$

There is no condition on the intersections of the surviving null primes with $C$. In particular they are allowed to contain $C$.

Writing $\rho=\rho(X/Z)$, the smoothing theorem gives

$$
\begin{aligned}
\Delta h^{1,1}&=-\rho,\\
\Delta h^{2,1}&=2N-2-\rho,\\
\Delta S&=2N-2-2\rho\ge-4,
\end{aligned}
\qquad \rho\le N+1.
\tag{4}
$$

Under the existing nonfibred-source transport hypotheses, the carried Hilbert polynomial and actual minimum $H^3=\mu_{\mathrm{mov}}(X)>48$ are preserved. Thus (3)–(4) give an actual admissible removal with uniform additive Hodge cost at most four.

## The free coefficient has odd valuation

Choose the free first-order section

$$
s\in H^0\bigl(C,K_C^2(B)\bigr),
\qquad
K_C^2(B)\simeq\mathcal O_{\mathbf P^1}(N-4),
\tag{5}
$$

to be nonzero at each point of $B$ and to have only simple zeros elsewhere. Such sections form a nonempty Zariski-open subset: the line bundle is globally generated, and in degree zero a nonzero section is nowhere zero.

At the generic point of $C$, let $k=\mathbf C(C)$ and choose a nonzero rational differential $\omega$. Regard $s$ as a meromorphic quadratic differential and put

$$
a_1=\frac{s}{4\omega^2}\in k^*.
\tag{6}
$$

The harmless constant $4$ records the same volume normalization as in the degree-five computation. Only its square class is used.

For every marked point $p\in B$, nonvanishing in the fibre of $K_C^2(B)$ means that the meromorphic differential $s$ has a simple pole there. Dividing by $\omega^2$ changes the valuation by an even integer. Hence

$$
\operatorname{ord}_p(a_1)\equiv1\pmod2,
\qquad a_1\notin k^{*2}.
\tag{7}
$$

This conclusion already follows from one marked point. The additional simple zeros are needed for actual smoothness in the free conic theorem, not for the local class-group argument here.

Complete the actual projective family over $\mathbf C[[\epsilon]]$ and algebraize it, retaining the carried line bundle, as in [the degree-five null-prime proof](degree-five-conic-null-prime-decrease.md#keep-the-function-field-of-the-centre). At the algebraic generic point of $C$, the formal Morse lemma gives

$$
\widehat{\mathcal O}_{\mathcal Z,\eta_C}
\simeq
k[[x,y,z,\epsilon]]/
\bigl(xy-z^2+a(\epsilon)\bigr),
\qquad
a(\epsilon)=\epsilon a_1+O(\epsilon^2).
\tag{8}
$$

The linear coefficient is exactly the lifted free quotient section. Torsion first-order directions can contribute a term linear in $z$; completing the square changes only the second and higher powers of $\epsilon$, so it leaves the square class in (6) unchanged.

The crucial difference from the degree-five argument is that the free coefficient appears at first order. Its odd valuation along the marked fibres supplies the same nonsplit algebraic transverse family.

## Cartier multiples after defining the generic divisors

Let $F_{1,\bar\eta},\ldots,F_{q,\bar\eta}$ be the null primes on the geometric generic smooth fibre. Make a finite base change defining all of them, and then, if necessary, make one further quadratic parameter base change. We may thereby write

$$
\epsilon=b u^{2m}+O(u^{2m+1}),
\qquad b\in\mathbf C^*,\quad m\ge1.
\tag{9}
$$

This is an allowed change of the parameter, not a cover of $C$. Its residue field at the generic centre remains $k$. Since $b$ is a square in $\mathbf C$, (8) becomes

$$
a(u)=u^{2m}\bigl(b a_1+O(u)\bigr),
\qquad b a_1\notin k^{*2}.
\tag{10}
$$

The [nonsplit cA class-group calculation](degree-five-conic-null-prime-decrease.md#a-nonsplit-transverse-family-is-rationally-factorial) therefore applies verbatim. Over $k(\sqrt{b a_1})$ the two formal factors split; the split class group is $\mathbf Z$, and its Galois involution exchanges the two opposite generators. Norm gives

$$
2\operatorname{Cl}
\left(\widehat{\mathcal O}_{\mathcal Z,\eta_C}\right)=0.
\tag{11}
$$

Consequently twice each horizontal closure $\mathcal F_i$ is Cartier at the algebraic generic point of $C$, and faithful flatness descends that property from its completion.

The total family, also after (9), is normal and a four-dimensional local complete intersection. It is regular outside the central curve because its general fibre is smooth and the central fibre is smooth away from $C$. For each fixed $\mathcal F_i$, the remaining failure of $\mathcal O(2\mathcal F_i)$ to be invertible is supported at finitely many closed points of $C$.

At any such point, the reflexive sheaf is invertible on the punctured spectrum. [Grothendieck parafactoriality, Stacks Project, Proposition 52.27.6](https://stacks.math.columbia.edu/tag/0F2I), makes that punctured Picard group zero for a four-dimensional complete intersection. Normality then extends the trivialization across the point. Thus

$$
2\mathcal F_i
\quad\text{is Cartier near the whole central fibre.}
\tag{12}
$$

The category is the algebraized projective family. No factoriality claim is made for closed-point analytic completions, where a local analytic square root of the coefficient can exist.

## Specialization forces the decrease

Write $P_1,\ldots,P_{e-1}$ for the $h$-exceptional prime divisors. The effective-cycle specialization argument gives

$$
[\mathcal F_{i,0}]
=\sum_{j=1}^{e-1}m_{ij}P_j,\qquad
m_{ij}\ge0.
\tag{13}
$$

Indeed $D^2[\mathcal F_{i,0}]=D_\eta^2F_{i,\eta}=0$, whereas nefness makes every prime summand nonnegative and a prime mapping onto a surface in $Y$ contributes positively. This support argument needs no Cartier assumption.

The matrix $D_\eta F_{i,\eta}F_{j,\eta}$ is negative definite on the smooth generic fibre. A general carried surface meets its exceptional divisors in independent sums of curves in negative-definite ADE configurations. The relative full-ring map still has fibres of dimension at most one after shrinking.

Equation (12) makes the central restrictions $2\sum_jm_{ij}P_j$ actual Cartier divisors. Flat triple intersections therefore identify their intersection matrix with four times that generic negative-definite matrix. A dependence among the rows $(m_{ij})$ would create a kernel vector, which is impossible. Hence $q\le e-1$, proving (3).

This proof neither requires the individual $P_j$ to be Cartier nor bounds how they meet $C$. It uses Cartier multiples of the particular divisors that arise from the generic fibre.

## Uniform budget and the remaining existence question

Starting from the high-volume minimum-selector branch with $e_0\le5$, allow these free conic removals together with the established primitive removals, rank-two small removals, and controlled degree-five and degree-six conic steps. Each actual removal decreases the current null-prime count, and each has Hodge cost at most four. The accepted intermediate generic smooth deformations and relative flops do not replenish this count. Therefore

$$
\boxed{
\text{number of removals}\le e_0\le5,\qquad
\sum_{\mathrm{steps}}\max\{S_{\mathrm{before}}-S_{\mathrm{after}},0\}
\le4e_0\le20.
}
\tag{14}
$$

The improvement over the earlier conditional cost-four statement is the actual smoothing and count-decrease theorem for every smooth rational conic-blowup model with at least four simple degenerate fibres, including maximal relative Picard rank and arbitrary incidence with surviving null primes.

This still requires the stated global contraction. It does not show that independent ordinary flops adjoining a residual degree-seven or degree-eight divisor necessarily belong to one projective joint face, or that an arbitrary transformed divisor admits this blowup description. Singular or nonnormal exceptional surfaces, multiple exceptional divisors, and extra contracted curves outside $E$ remain outside the theorem. No absolute Hodge bound follows from the finite budget alone.

The [mixed conic-and-node extension](conic-node-null-prime-decrease.md) now allows disjoint outside ordinary-node curves whose classes lie in the conic fibre span. Its free quotient still lifts, a small-factorialization argument proves full smoothability, and the same Cartier-specialization mechanism gives null-prime decrease. The [one-prime movable-face theorem](one-prime-movable-face-production.md) produces that fibre-span contraction under its explicit clean-wall and ordinary outside-fibre hypotheses, without an initial joint-face assumption.

