# Finite smoothing of the minimum-selector exceptional divisor

Date: 2026-10-23; downstream scope corrected 2026-10-27. Status: new deduction from the primitive type-III deformation theorem, specialization of effective divisor cycles, and the accepted minimum-volume transport, pending separate mathematical review. A normal rational primitive type-III smoothing over the continued ample model removes at least one exceptional prime from a finite budget. The original polarization, its Hilbert polynomial, and its actual high-volume minimum survive. Thus there are at most five successful steps in the minimum-selector branch. This does not show that every exceptional prime admits such a step or that the endpoint is small.

## Result

Start in the high-volume nonfibred branch with a smooth strict projective Calabi–Yau threefold and its actual minimum selector

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad
H^3=\mu_{\mathrm{mov}}(X)=V\ge730.
\tag{1}
$$

Here $A$ is the ample Cartier line bundle of the full-ring model, and all fibres of $f$ have dimension at most one. Put

$$
c=c_2(X)H,\qquad r=h^0(X,H),\qquad
e=\#\{\text{$f$-exceptional prime divisors}\}.
\tag{2}
$$

The [curve-rank bound](minimum-selector-exceptional-curve-rank.md) gives $e\le5$. The source can be chosen with the [generic period property](generic-period-orthogonality-and-semismall-genus.md), so its exceptional component covers, and the resolutions of its exceptional prime divisors, are rational.

An **admissible step** consists of smooth flops over the current full-ring model, followed by a primitive contraction

$$
X'\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad f'=h\circ g,
\tag{3}
$$

whose exceptional divisor $E$ is normal and rational, whose image is a curve, and whose cube satisfies

$$
d=E^3\le6.
\tag{4}
$$

It is followed by an actual projective smoothing of $Z$, choosing a sufficiently general smooth fibre. The [relative exposure note](relative-null-prime-exposure-and-polarization.md) supplies the primitive contraction of a selected exceptional prime by an $E$-directed program over $Y$. Normality and (4) are additional eligibility conditions, rather than consequences of exposure alone.

For every admissible step, the smooth target $X_1$ has a carried Cartier nef-big divisor $H_1$, with full-ring morphism $f_1:X_1\to Y_1$, such that

$$
\boxed{
\begin{gathered}
H_1^3=V,\qquad c_2(X_1)H_1=c,\qquad
h^0(X_1,mH_1)=\frac V6m^3+\frac c{12}m\quad(m\ge1),\\
\mu_{\mathrm{mov}}(X_1)=V,\qquad
\dim f_1^{-1}(y)\le1,\qquad e_1\le e-1,\\
S(X_1)-S(X)=12-2d\ge0,
\qquad S=h^{1,1}+h^{2,1}.
\end{gathered}}
\tag{5}
$$

The minimum statement assumes the current source has no fibred smooth projective birational model. If a fibred branch is reached, its separate bound applies. Smooth projective deformations carrying $H$, and smooth flops over its full-ring model, may be inserted between admissible steps; sufficiently general such deformations cannot increase $e$.

Consequently any chain that continues in the nonfibred branch has at most its initial $e\le5$ admissible smoothing steps. Throughout the chain the same continued polarization is an actual minimum with the same $(V,c,r)$, and the smooth Hodge sum never decreases. A maximal-length such chain exists because its possible lengths form a nonempty subset of $\{0,\ldots,e\}$.

## Carry the same polarization

The normal primitive scope gives a conic bundle $E\to C$ over a smooth curve. Smoothness also follows directly from relative vanishing and the normal Stein base, as recorded in [the corrected exposure note](relative-null-prime-exposure-and-polarization.md#rational-normalization-and-the-conic-degree). Since $E$ is rational, $C\simeq\mathbf P^1$. The smoothing exists by [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.7, p. 13](https://arxiv.org/pdf/alg-geom/9512002#page=13).

Set

$$
L=h^*A\quad\text{on }Z,
\qquad g^*L=H'.
\tag{6}
$$

The rational singularities of $Z$ give $H^2(Z,\mathcal O_Z)=0$, so $L$ extends across a small smoothing family $p:\mathcal Z\to T$. Choose $q>0$ so that $qL$ is generated. Kawamata–Viehweg vanishing on the canonical central fibre gives $H^1(Z,qL)=0$. Base change and the openness of surjectivity of the evaluation map therefore make $qL_t$ generated near the central point. Its constant positive cube makes $L_t$ nef and big.

The section spaces of every positive multiple commute with base change after this one shrinking: nef-big vanishing applies to every positive multiple on the central and nearby fibres. The relative full section ring hence defines a family of contractions

$$
\mathfrak h:\mathcal Z\longrightarrow\mathcal Y,
\qquad h_0=h,
\tag{7}
$$

whose smooth-fibre restriction is the full-ring morphism of $L_t$. The fibres of $h$ have dimension at most one, since $f'=h\circ g$ has that property. The locus of points belonging to fibres of (7) of dimension at least two is closed, and its image in $T$ is closed by properness. It misses the central point. Shrinking once more proves the fibre-dimension assertion in (5).

Projection formula and $Rg_*\mathcal O_{X'}=\mathcal O_Z$ identify the central Euler polynomial with that of $H'$. Flatness and vanishing then give

$$
h^0(Z_t,mL_t)=\chi(Z_t,mL_t)
=\chi(X',mH')=\frac V6m^3+\frac c{12}m.
\tag{8}
$$

The flops over $Y$ preserve the section ring of $H$, so $H'$ has the same polynomial as the original $H$. Formula (8) proves preservation of $(V,c,r)$.

Finally [reflexive-floor-polarization-transport.md](reflexive-floor-polarization-transport.md) proves, for this actual canonical smoothing and a nonfibred source,

$$
\mu_{\mathrm{mov}}(X')
\le\max\{48,\mu_{\mathrm{mov}}(Z_t)\}.
\tag{9}
$$

The left side equals $V>48$, while $L_t$ gives $\mu_{\mathrm{mov}}(Z_t)\le V$. Thus equality holds, proving that the carried divisor is still an actual minimum. No new minimization is inserted into the chain.

## The smoothing total space needs no central extraction

The following point permits specialization of every generic exceptional prime without replacing the central fibre by a model with additional exceptional divisors.

**Lemma.** For the normal rational primitive contraction in (3), after a finite base change and shrinking, a projective small $\mathbf Q$-factorialization of a smoothing total space is an isomorphism near the central fibre. In particular the closure of every divisor on the geometric generic fibre is $\mathbf Q$-Cartier on a suitable common finite base change near that fibre.

**Proof.** Make any finite base change needed to define the finitely many generic divisors under consideration. The central fibre remains $Z$. Its hypersurface canonical singularities and the smooth generic fibre give a normal Gorenstein total space and a plt pair with the central Cartier fibre. The total space is terminal near that fibre by the same inversion-of-adjunction argument used in the [relative repair construction](rational-nef-smoothing-transport.md). Take a projective small $\mathbf Q$-factorialization

$$
\phi:\mathcal W\longrightarrow\mathcal Z.
\tag{10}
$$

The central fibre $W_0$ is normal, and $W_0\to Z$ is crepant. The primitive two-alternative argument in the proof of [Gross, Lemma 1.6, pp. 12–13](https://arxiv.org/pdf/alg-geom/9512002#page=12) applies: $W_0$ is either $Z$ itself or the original resolution $X'$. Here normality of $E$ gives the blowup description required there. Equivalently, the central partial crepant model has either no exceptional divisor or the unique exceptional divisor of the primitive contraction; a smooth crepant terminal model over $Z$ is $X'$, and relative Picard rank one leaves no intermediate projective contraction.

Suppose $W_0\simeq X'$. Then $\mathcal W\to T$ is smooth near the central fibre. The normal conic surface $E$ has rational double points, and rationality gives $H^1(E,\mathcal O_E)=0$. Adjunction and

$$
0\longrightarrow\mathcal O_{X'}
\longrightarrow\mathcal O_{X'}(E)
\longrightarrow\omega_E\longrightarrow0
\tag{11}
$$

give $H^1(X',\mathcal O_{X'}(E))=0$. Extend $\mathcal O_{X'}(E)$ over the smooth family using $H^2(X',\mathcal O_{X'})=0$. Base change lifts its defining section, producing an effective horizontal Cartier divisor $\mathcal E\subset\mathcal W$ with central fibre $E$.

Because $\phi$ is small, $\phi(\mathcal E)$ is a horizontal divisor of dimension three. Properness gives

$$
\phi(\mathcal E)\cap Z=\phi(E)=C.
\tag{12}
$$

This is impossible: a nonempty fibre over the central point of the three-dimensional horizontal variety $\phi(\mathcal E)\to T$ has dimension at least two, whereas $C$ is a curve. Therefore $W_0=Z$. The nonisomorphism locus of (10) is proper over $T$ and misses the central fibre, so it disappears after shrinking. This proves the lemma. The same argument works after each chosen finite base change. $\square$

This is a statement about the total family, not just $\mathbf Q$-factoriality of its smooth generic fibre or of the central variety. Those weaker assertions would not justify extension of all generic divisor closures.

## Specialization reduces the exceptional-prime count

Exactly $e-1$ prime divisors are exceptional for $h:Z\to Y$: they are the images of the $f'$-exceptional primes other than $E$. Let

$$
F_{1,\eta},\ldots,F_{s,\eta}
\tag{13}
$$

be the exceptional primes of the full-ring contraction of the geometric generic smooth fibre. Define them over one finite base change, and let $\mathcal F_i$ be their closures. By the lemma, these are $\mathbf Q$-Cartier. Choose a common positive integer $u$ making all $u\mathcal F_i$ Cartier near the central fibre. They are effective and horizontal, so their central restrictions give nonzero effective rational divisor cycles

$$
F_{i,0}=\frac1u(u\mathcal F_i)|_Z.
\tag{14}
$$

Flat intersection and exceptionality give

$$
L^2F_{i,0}=L_\eta^2F_{i,\eta}=0.
\tag{15}
$$

For a prime divisor $D\subset Z$ whose image under $h$ is a surface, $L^2D=A^2h_*D>0$. Every coefficient in (14) is nonnegative. Hence each $F_{i,0}$ is supported on the $e-1$ exceptional primes of $h$.

The matrix

$$
B_{ij}=L_\eta F_{i,\eta}F_{j,\eta}
\tag{16}
$$

is negative definite. Indeed, cut by a general sufficiently divisible member of the polarization. It avoids the finite special strata and meets every exceptional centre transversely. On the resulting surface, the exceptional curves over each point have a negative-definite ADE intersection matrix. The restrictions of distinct prime divisors in (13) have nonempty disjoint sets of irreducible components; the corresponding independent sums therefore inherit a negative-definite matrix. Dividing by the positive multiple used for the cut gives (16).

Flat triple intersection gives

$$
B_{ij}=L F_{i,0}F_{j,0}.
\tag{17}
$$

If the cycles $F_{i,0}$ satisfied a nonzero rational linear relation, that relation would produce a kernel vector for (17), contradicting negative definiteness. They are therefore linearly independent in the vector space generated by the $e-1$ central exceptional primes. Consequently

$$
\boxed{s\le e-1.}
\tag{18}
$$

The target fibre is chosen sufficiently general to have this geometric generic divisor behaviour. For an algebraic curve family one may exclude the images of the countably many Hilbert components that do not dominate the curve; the projective analytic version uses the analogous local relative parameter spaces. The claim is not that every special smooth fibre has the same exceptional-prime count.

## Hodge change of one successful step

The [primitive transition calculation](primitive-transition.md#rational-type-iii-divisor) gives, for every smoothing of the normal rational target in (3),

$$
e(X')-e(Z_t)=28-4d>0.
\tag{19}
$$

Write $\delta=h^{1,1}(X')-h^{1,1}(Z_t)$. The primitive Picard lower bound gives $\delta\le1$, while the [canonical transition defect theorem](transition-defect-repair-index.md) gives $\delta\ge0$ and proves that $\delta=0$ implies deformation/flop equivalence. Such equivalence preserves the Euler characteristic, contradicting (19). Hence $\delta=1$.

The strict Calabi–Yau Euler identity now yields

$$
\Delta h^{1,1}=-1,\qquad
\Delta h^{2,1}=13-2d,\qquad
\Delta S=12-2d\ge0.
\tag{20}
$$

This is a nonnegative forward change, so the loss when transferring an upper bound from the eventual smooth endpoint back to the starting source is zero. No absolute upper bound for the gain is asserted: $d$ has no lower bound in this argument.

## Insert a generic deformation without restarting the budget

On a small smooth projective deformation of the current source, extend its current $H$. The generation and vanishing argument preceding (7) preserves its nef-big property, full section polynomial, and the fibre-dimension bound. The [movable-volume saturation theorem](movable-volume-saturation.md) preserves the actual minimum, so the carried $H$ remains an actual minimum on this smooth deformation as well.

The exceptional count cannot increase on a sufficiently general fibre. Repeat (13)–(17) with the smooth central source itself: the total space is smooth, so the divisor closures are Cartier without using the lemma, and their effective specializations are supported on the original $e$ null primes. Negative definiteness gives $e_{\mathrm{gen}}\le e$.

One can therefore choose a very general point of a full local deformation chart with the period property, while retaining this same $H$. Its exceptional component covers are again rational by [generic-period-orthogonality-and-semismall-genus.md](generic-period-orthogonality-and-semismall-genus.md). Smooth flops over the carried full-ring model preserve $H$, its section ring, and the number of exceptional prime divisors. These operations neither consume a smoothing step nor replenish the exceptional-prime budget.

## Endpoint and remaining issue

Choose a maximal-length chain of admissible steps, allowing the intermediate smooth deformations and flops just described. Its length is at most five, and its endpoint admits no further step of this specified kind. This is an existence statement about a finite chain; it does not require an algorithm for recognizing every possible contraction or smoothing.

The endpoint may still have normal rational primitive type-III divisors of degree seven or eight, or nonnormal exceptional divisors outside the stated normal-step argument. Gross's sufficient smoothability theorem does not justify replacing these cases by an automatically available nondecreasing smoothing. Nor does bounded generic transverse ADE rank bound their unramified special-fibre complexity.

If every exceptional divisor happens to be removed by the admissible chain, the final full-ring morphism is small. In general, the theorem only isolates a residual divisorial endpoint with no further admissible step. It gives neither an absolute bound for $V$ nor a bound for the endpoint's intersection-Hodge sum. Thus it supplies a finite controlled reduction while leaving the original absolute Hodge-bound question unresolved.

Follow-up (2026-10-23; scope corrected 2026-10-27): [primitive cube invariance](primitive-type-iii-cube-flop-invariance.md) preserves the cube between two normal primitive exposures of the same prime over the fixed full-ring target. A standard nonnormal conic exposure with generic line-pair fibre cannot acquire a normal endpoint. The earlier unrestricted claim that normality is preserved at every primitive endpoint is withdrawn; an arbitrary nonnormal exposure does not determine eligibility. [Deformation persistence](rational-null-prime-deformation-persistence.md) preserves an exposed normal rational primitive contraction and its cube; its explicit rational nonnormal conic case satisfies the separately stated cohomological criterion. Equality of the whole exceptional-prime count needs that criterion for every prime. The [residual divisor calculation](residual-ruled-divisor-numerical-obstruction.md) supplies the stated section obstruction in its conic scope. None of these conclusions excludes a nonprimitive simultaneous transition or a changed target or polarization.

The [small-transition theorem](small-transition-null-prime-decrease.md) now adds eligible primitive type-I steps: a small ray meeting a null prime nontrivially, except for the nonsmoothable single-node case, admits a minimum-preserving nondecreasing smoothing and decreases the null-prime count. Such steps can be mixed with the steps above within the same initial budget of five. A separate [joint conic cost bound](nonprimitive-conic-smoothing-hodge-cost.md) gives loss at most four per actual nonprimitive conic smoothing; its [count decrease](nonprimitive-null-prime-specialization.md) requires the surviving null primes to avoid the singular locus of the contracted target. These results do not assert existence of an eligible step at every residual endpoint. The [even-scroll cover reduction](even-scroll-cover-reduction.md) supplies another conditional endpoint route when the degree-eight prime has an actual Picard-group square root.
