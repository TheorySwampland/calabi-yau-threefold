# Degree-five smoothing decreases the null-prime count

Date: 2026-10-25. Status: new deduction from the nonsquare transverse deformation, a local class-group calculation and four-dimensional parafactoriality, pending separate mathematical review. A direct nonresonant degree-five conic smoothing decreases the number of carried null primes even when the surviving primes meet the contracted centre generically. No incidence or disjointness condition is needed in this scope.

## Result

Assume the single smooth rational conic-blowup setting of [degree-five-conic-discriminant-smoothing.md](degree-five-conic-discriminant-smoothing.md). Thus

$$
g:X\longrightarrow Z,\qquad E^3=5,\qquad
g(E)=C\simeq\mathbf P^1,\qquad
\rho=\rho(X/Z)\in\{2,3\},
\tag{1}
$$

where $X$ is a smooth strict projective Calabi–Yau threefold, the entire exceptional locus of $g$ is the smooth divisor $E$, and $g$ blows up the reduced curve $C$ in a canonical hypersurface target. Let $W$ be its normalized extra tangent space and choose $\tau\in W$ with $\Delta(\tau)\ne0$.

Suppose also that $g$ lies over a carried full-ring model,

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,\qquad
H=g^*D,\quad D=h^*A,\qquad A\text{ ample Cartier},
\tag{2}
$$

that the fibres of $X\to Y$ have dimension at most one, and that there are $e$ null prime divisors on $X$. Continue $D$ across the actual projective smoothing supplied by $\tau$, and write $e_t$ for the null-prime count on a sufficiently general smooth fibre $T$. Then

$$
\boxed{
e_t\le e-1,\qquad
\Delta S=4-2\rho\ge-2.
}
\tag{3}
$$

The Hodge equality is the earlier discriminant theorem. The new assertion is the prime decrease, including the case where the remaining null primes on $Z$ contain $C$.

Under the established nonfibred-source and minimum-transport hypotheses, $H^3=\mu_{\mathrm{mov}}(X)>48$ remains the actual minimum on $T$, with the same carried Hilbert polynomial. Thus (3) is an admissible removal with additive Hodge cost at most two.

## Keep the function field of the centre

Work with the completion of the actual projective smoothing over $\mathbf C[[\epsilon]]$. The projective formal family algebraizes over this complete discrete valuation ring: an ample line bundle extends because $H^2(Z,\mathcal O_Z)=0$, and [Grothendieck algebraization, Stacks Project, Theorem 30.28.4](https://stacks.math.columbia.edu/tag/089A), applies. The algebraization preserves the formal local equations and the carried line bundle.

This passage retains the algebraic generic point of $C$, with residue field

$$
k=\mathbf C(C)=\mathbf C(t).
\tag{4}
$$

That point must not be replaced by an individual complex point before studying its divisor class group. A square root available in a small analytic disk around one point of $C$ need not be rational along the entire curve.

The family is a local complete intersection, since its central fibre is a hypersurface and this property is open in a flat deformation. Its generic fibre is smooth by the discriminant theorem. Outside $C$ the central fibre is smooth, so the total space is regular there. Consequently the total space is normal: it is Cohen–Macaulay, and its singular locus is contained in a curve of codimension three. These statements remain true after any finite parameter base change.

## The transverse square class is nonsquare

At the generic point of $C$, the parameterized formal Morse lemma gives

$$
\widehat{\mathcal O}_{\mathcal Z,\eta_C}
\simeq
k[[x,y,z,\epsilon]]/
\bigl(xy-z^2+a(\epsilon)\bigr),
\qquad
a(\epsilon)=\epsilon^2s+O(\epsilon^3).
\tag{5}
$$

The normalized calculation in the discriminant note identifies the square class of the leading coefficient as

$$
s=
\frac{P_\tau(t)}{4t^2(t-1)^2}
\quad\text{in }k^*/k^{*2},
\qquad
P_\tau(t)=
\tau_\infty^2t^2+
(\tau_1^2-\tau_0^2-\tau_\infty^2)t+
\tau_0^2.
\tag{6}
$$

For completeness, in a local conic chart $xy-tz^2+\epsilon^2q_{\mathrm{raw}}+\cdots$, dividing by $t$ and replacing $y$ by $y/t$ puts the quadratic form in the normalization used in (5). The free deformation frame is $e\mapsto4(dt)^2/t$, so its scalar coefficient becomes $q_{\mathrm{raw}}/t=s_\tau/(4(dt)^2)$. This is (6). Changes of rational coordinates or of the rational differential frame multiply it by squares.

The binary quadratic associated with $P_\tau$ has two distinct zeros because $\Delta(\tau)\ne0$. As a rational function on $\mathbf P^1$, (6) therefore has odd valuation at those two zeros, including a zero at infinity if the affine polynomial is linear. The denominator has only even valuations. Hence

$$
s\notin k^{*2}.
\tag{7}
$$

After a finite parameter base change, write $\epsilon=b u^m+O(u^{m+1})$, with $b\in\mathbf C^*$. The new coefficient has leading term $b^2s\,u^{2m}$. Thus its leading square class is still (7). This remains true for every base change needed to define the geometric generic null divisors.

## A nonsplit transverse family is rationally factorial

We use the following elementary local calculation. Let $k$ be a characteristic-zero field, let $s\in k^*$ be nonsquare, and let

$$
R=k[[x,y,z,u]]/
\bigl(xy-z^2+a(u)\bigr),
\qquad
a(u)=u^{2m}(s+O(u)),\qquad m\ge1.
\tag{8}
$$

Then

$$
2\operatorname{Cl}(R)=0.
\tag{9}
$$

In particular $R$ is $\mathbf Q$-factorial.

Here is a proof that does not require $k$ to be algebraically closed. Over $k'=k(\sqrt{s})$, the series $a(u)$ has a square root $\beta(u)=u^m c(u)$ with $c(u)$ a unit. Rescaling $x,y,z$ by units identifies the base-changed ring with the split ring

$$
R'=k'[[x,y,z,u]]/(xy-z^2+u^{2m}).
\tag{10}
$$

Its class group is infinite cyclic, generated by the prime $(x,z-u^m)$, while $(x,z+u^m)$ represents the opposite class. This is the usual cA class-group calculation; [Johnson–Kollár, *Arc spaces of cA-type singularities*, §13, formula (13.2)](https://www.journalofsingularities.com/volume7/johnson-kollar.pdf#page=6), records its factorization form.

The field-independent calculation can also be seen directly. Blowing up $(x,z-u^m)$ gives a small resolution with exceptional fibre $\mathbf P^1_{k'}$. Its two charts are smooth: one chart satisfies $x=v(z-u^m)$ and $vy=z+u^m$, hence has free coordinates $(v,y,u)$. The normal bundle of the exceptional curve is $\mathcal O(-1)^{\oplus2}$ for $m=1$, and $\mathcal O\oplus\mathcal O(-2)$ for $m\ge2$. Consequently $H^1(\mathbf P^1,\operatorname{Sym}^nN^*)=0$ for all $n\ge1$. The [exact sequence of units for a first-order thickening](https://stacks.math.columbia.edu/tag/0C6Q) therefore identifies the Picard group of each successive infinitesimal neighbourhood with $\operatorname{Pic}(\mathbf P^1)=\mathbf Z$. [Formal existence over the complete local base](https://stacks.math.columbia.edu/tag/088E) gives the same Picard group on the resolution; the reduced exceptional-fibre and maximal-ideal filtrations are cofinal. Since the resolution is smooth and small, this is $\operatorname{Cl}(R')$.

The nontrivial element of $\operatorname{Gal}(k'/k)$ exchanges the two factors $z-\beta(u)$ and $z+\beta(u)$. It therefore acts by $-1$ on this infinite cyclic group. Pullback sends every class from $\operatorname{Cl}(R)$ into the invariant subgroup, which is zero. Norm after pullback multiplies a divisor class by two, proving (9).

Applying (8)–(9) to (5), including after any finite parameter base change, shows that twice any Weil divisor is Cartier at the generic point of $C$. The assertion descends from the completed local ring: completion is faithfully flat, and invertibility of the corresponding reflexive square descends.

## Parafactoriality removes the remaining closed points

Let $\mathcal F$ be any fixed horizontal prime divisor on a chosen finite base change of the total family. Its reflexive square $\mathcal O_{\mathcal Z}(2\mathcal F)$ is invertible at $\eta_C$ by (9). It is also invertible off $C$, since the total space is regular there.

The noninvertibility locus is closed. Its intersection with the central fibre is therefore a finite set of closed points of $C$. At such a point $p$, pass to the local four-dimensional ring

$$
A=\mathcal O_{\mathcal Z,p}.
\tag{11}
$$

After removing the other finitely many points, $\mathcal O(2\mathcal F)$ is invertible on the punctured spectrum of $A$. The ring $A$ is a local complete intersection of dimension four. [Grothendieck parafactoriality, Stacks Project, Proposition 52.27.6](https://stacks.math.columbia.edu/tag/0F2I), says that the Picard group of that punctured spectrum is zero. Thus this invertible restriction is trivial. Normality and reflexivity extend the trivialization across $p$.

It follows that $2\mathcal F$ is Cartier near the whole central fibre. Properness then gives a common neighbourhood for any finite list of such divisors. This is a divisor-by-divisor argument; no uniform choice of a small factorialization is assumed. All Cartier loci here are taken on the algebraized family. The argument does not assert that the analytic completion at every closed point is factorial: an analytic square root of $s(t)$ on a small disk can split the transverse class group there without making a global algebraic divisor along $C$.

## Specialization bounds the null primes

Let $F_{1,\bar\eta},\ldots,F_{q,\bar\eta}$ be the null primes on the geometric generic smooth fibre. Choose one finite parameter base change defining all of them, and take their horizontal closures $\mathcal F_i$.

The effective-cycle argument in [nonprimitive-null-prime-specialization.md](nonprimitive-null-prime-specialization.md#specialization-without-a-cartier-assumption) shows that every central cycle is supported on the $h$-exceptional primes $P_1,\ldots,P_{e-1}$. Indeed,

$$
D^2[\mathcal F_{i,0}]=0,
\qquad
[\mathcal F_{i,0}]=\sum_{j=1}^{e-1}m_{ij}P_j,
\qquad m_{ij}\ge0.
\tag{12}
$$

Nefness makes every summand nonnegative, and a prime mapping to a surface in $Y$ has positive intersection, so it cannot occur.

The preceding section supplies actual Cartier divisors $2\mathcal F_i$. Their central restrictions are therefore the Cartier cycles $2\sum_jm_{ij}P_j$, even though the individual $P_j$ may be non-Cartier.

On the generic smooth fibre the Gram matrix

$$
B_{ij}=D_\eta F_{i,\eta}F_{j,\eta}
\tag{13}
$$

is negative definite: a general carried surface cuts the exceptional divisors into independent sums in negative-definite transverse ADE configurations. The relative full-ring contraction continues to have fibres of dimension at most one after shrinking.

Flat triple intersection of the Cartier multiples specializes $4B$ to the intersection matrix of their central restrictions. If the $q$ rows $(m_{ij})$ were dependent over $\mathbf Q$, that matrix would have a kernel vector. Negative definiteness forbids this. Hence $q\le e-1$, proving (3).

The proof does not require the individual surviving divisors to be Cartier, or their intersections with $C$ to be finite. The nonsplit transverse deformation supplies exactly the Cartier multiples missing from the earlier incidence argument.

## The resulting finite cost

Combine these direct degree-five removals with the established primitive removals, the [rank-two small removal](rank-two-small-null-prime-budget.md), and the degree-five resonant nodal removals identified by the [small-face arrangement](degree-five-conic-small-face-arrangement.md). Every such removal decreases the current null-prime count by at least one, and every step costs at most two in $S$.

The intermediate generic smooth deformations and smooth relative flops retain the existing nonreplenishment property. Starting from the high-volume selector with $e_0\le5$ therefore gives

$$
\boxed{
\text{number of removals}\le e_0\le5,\qquad
\sum_{\mathrm{steps}}\max\{S_{\mathrm{before}}-S_{\mathrm{after}},0\}
\le2e_0\le10.
}
\tag{14}
$$

This budget is conditional on the existence of an eligible contraction at each stage and on the stated minimum-transport scope. It does not show that arbitrary degree-seven or degree-eight residual divisors can be brought into the degree-five conic configuration. Singular or nonnormal exceptional divisors, extra exceptional curves outside $E$, and joint contractions of several divisors also remain outside the present local calculation. No universal Hodge bound is asserted.

