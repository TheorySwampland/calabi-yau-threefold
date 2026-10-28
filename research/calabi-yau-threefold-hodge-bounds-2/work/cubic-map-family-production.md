# An obstruction to smoothing an extracting cubic presentation

Date: 2026-10-28. Status: new application of a relative canonical-divisor argument to actual map production, with proof below, pending separate mathematical review. The proposed coefficient-smoothing route can only start in a nonextracting intermediate source under the stated family hypotheses. No transverse cubic-map family is produced in the remaining case.

Two finite normalizations must be kept distinct. For a non-Galois cubic inclusion $K\subset F=\mathbf C(X)$ with normal closure $L/K$, they are

$$
V=\operatorname{Norm}_F(S)\longrightarrow S,
\qquad
Z=\operatorname{Norm}_L(X)\longrightarrow X,
\tag{1}
$$

where $S$ is a smooth projective model of $K$ and $X$ is the original smooth strict Calabi–Yau source. The first is the intermediate cubic source, birational to $X$; the second is its quadratic normal-closure normalization over the original $X$.

The existing [canonical-normalization theorem](cubic-residual-bound.md) asks for canonical singularities of $Z$. One possible attempt is to deform the first presentation until its intermediate source becomes an actual smooth Calabi–Yau with a finite cubic morphism to a smooth target. The [finite smooth cubic theorem](cubic-finite-germ-canonical.md) would then supply the desired upper canonicality. The following proposition shows exactly when this attempt has already assumed away the extracted-divisor problem.

## The family obstruction

Let $R$ be the local ring of a smooth complex curve at a point, or an excellent characteristic-zero discrete valuation ring with residue field $\mathbf C$, and let $\pi$ be a uniformizer. Suppose

$$
f:\mathfrak V\longrightarrow\operatorname{Spec}R
\tag{2}
$$

is normal, integral, projective, and flat of relative dimension three. Assume:

* The central fibre $V_0$ is reduced, geometrically integral, and normal.
* There is an integer $m>0$ for which $\mathcal L=\omega_{\mathfrak V/R}^{[m]}$ is invertible and its restriction to $V_0$ is $\omega_{V_0}^{[m]}$.
* The generic fibre is smooth and has trivial canonical bundle. More generally, it suffices that its $m$th canonical power be trivial.
* The central fibre is birational to a smooth projective $X$ with $K_X\simeq\mathcal O_X$.

The second item is the precise relative $\mathbf Q$-Gorenstein and base-change condition used in the proof. A finite algebra family is not assumed to satisfy it automatically.

**Proposition.** Under these hypotheses,

$$
\boxed{K_{V_0}=0\text{ is Cartier},\qquad
V_0\text{ is canonical},\qquad
\text{every prime of }V_0\text{ is represented on }X.}
\tag{3}
$$

In particular, an intermediate normalization $V_0=\operatorname{Norm}_F(S)$ that extracts a prime over the original smooth source cannot occur as this central fibre.

### Extension of the generic pluricanonical section

Choose a nowhere-zero section $s_\eta$ of $\mathcal L|_{V_\eta}$. It is a rational section $s$ of $\mathcal L$ on the integral total space. Its divisor has no horizontal component, because the generic section vanishes nowhere and has no pole. The central fibre is the only vertical prime divisor: it is integral, and every vertical codimension-one subset is contained in its support. Therefore

$$
\operatorname{div}_{\mathfrak V}(s)=aV_0
\quad\text{for some }a\in\mathbf Z.
\tag{4}
$$

Flatness and reducedness identify $V_0$ with the Cartier divisor $\operatorname{div}(\pi)$, with multiplicity one. Hence $\pi^{-a}s$ has divisor zero. On a normal variety a rational section of an invertible sheaf with zero divisor, and its inverse in the dual sheaf, extend across codimension at least two. Thus it is a nowhere-zero global generator of $\mathcal L$:

$$
\mathcal L\simeq\mathcal O_{\mathfrak V}.
$$

The stated $\mathbf Q$-Gorenstein base-change identification then gives

$$
\boxed{mK_{V_0}\sim0.}
\tag{5}
$$

This is the step that would fail if a coefficient family did not carry the required compatible pluricanonical sheaf. It is not an inference from constancy of a Hilbert polynomial or from $h^0(\omega)=1$.

### The original source form on the central normalization

Fix a nowhere-zero volume form $\Omega_X$. Viewed as a rational top form on $V_0$, it defines a canonical Weil divisor

$$
D=\operatorname{div}_{V_0}\Omega_X
=\sum_{P\subset V_0}(A_X(P)-1)P\ge0.
\tag{6}
$$

Smoothness of $X$ gives $A_X(P)\ge1$, with equality exactly when $P$ is represented by a prime divisor on $X$. Equation (5) makes a positive multiple of $D$ principal. A nonzero effective principal divisor cannot exist on an integral projective variety. Hence $D=0$.

This makes the canonical divisor defined by $\Omega_X$ literally zero, and therefore Cartier, on $V_0$. For every divisorial valuation $w$ over $V_0$,

$$
A_{V_0}(w)=1+\operatorname{ord}_w\Omega_X
=A_X(w)\ge1.
\tag{7}
$$

Thus $V_0$ is canonical. At its own primes (6) has coefficient zero, so all of them are represented on $X$. This proves (3).

## Application to coefficient families

Suppose a family of actual finite cubic algebras over a projective target family has intermediate source $\mathfrak V$ as in (2), and its generic source is intended to be the actual smooth Calabi–Yau source of a finite cubic morphism. If the central intermediate source extracts divisors over $X$, the proposition excludes this production mechanism under the specified normality, integral-fibre, and $\mathbf Q$-Gorenstein hypotheses.

A familiar class of coefficient variations lies inside those hypotheses. If a cubic presentation is globally monogenic in the total space of a line bundle $A$ on a smooth target $S$, its equation has the form

$$
t^3+a_2t+a_3=0,
\qquad a_i\in H^0(S,A^i).
\tag{8}
$$

The source is a relative hypersurface, and adjunction gives

$$
\omega_V\simeq p^*(\omega_S\otimes A^2).
\tag{9}
$$

Varying the coefficients in this fixed hypersurface format is a Gorenstein family. If its generic fibre is Calabi–Yau and its normal central source is birational to the original smooth $X$, the preceding argument applies. In the common situation $\omega_S\otimes A^2\simeq\mathcal O_S$, every fibre already has trivial dualizing sheaf by (9), so the central conclusion follows immediately from (6).

Consequently, generic smoothness of a freely varied global cubic equation does not produce a new repair of an extracting intermediate model. The normal integral central member of the same Calabi–Yau hypersurface format was already nonextracting.

If the initial map has degree at most a fixed $M$ and its lower field has a rationally connected model, a nonextracting intermediate source belongs to the inherited [divisorial base criterion](../../calabi-yau-threefold-hodge-bounds/work/rational-map-divisorial-base-criterion.md). It becomes a finite-degree morphism after smooth Calabi–Yau flops and has the previously established bound. Thus this coefficient-family route does not reach the unbounded residual source by the stated procedure.

### What the obstruction leaves open

The proposition does not apply to each of the following distinct situations.

* The family is not relatively $\mathbf Q$-Gorenstein, or the central reflexive canonical power does not satisfy the required base-change identification.
* The central fibre is reducible. A generic pluricanonical section can then have different orders on different components; multiplication by one power of the uniformizer need not remove them all.
* The smooth generic intermediate source is merely birational to a Calabi–Yau and is not itself $K$-trivial. Horizontal exceptional zero divisors of its canonical form then remain in (4). A finite smooth map from a blowup does not by itself give canonical normalization over the original minimal source.
* The object being deformed is the upper normal closure $Z=\operatorname{Norm}_L(X)$. Its canonical class can be big, so its generic canonical bundle is not required to be trivial. The proposition does not prohibit an actual deformation making this upper normalization canonical.
* The lower field is changed by an operation that is not represented by such a compatible flat family of intermediate normalizations.

These are possible directions for further production, not constructions supplied by this result.

## Coordinate freedom is not field deformation

There is a second exact restriction on parameter counts. If the subfield $K\subset F$ remains fixed, changing a primitive element of the cubic extension, applying a Tschirnhaus transformation, or changing coordinates birationally on the lower target does not change its normal closure $L/K$. Uniqueness of finite normalization then fixes the upper cover $Z\to X$ and its reduced branch divisor.

After identifying its trace-zero line bundle $N$, two branch sections presenting the same normalized double cover differ by a nonzero constant: they have the same reduced zero divisor, so their ratio is a nowhere-zero function on projective $X$. Thus all these coordinate directions have zero response in

$$
H^0(X,N^2)/\mathbf Cb.
\tag{10}
$$

In the primitive-element formula $d=-3t^2-4a$, the apparent coefficient variation can therefore be entirely absorbed by square factors and a change of presentation. It must be reduced to the actual normalized branch before it is used in a deformation argument.

For a six-section presentation, changing the rank-six quadratic relation while retaining its support $U\subset H^0(H)$ likewise leaves the subfield generated by all section ratios unchanged. The companion obstruction calculation explicitly removes these certificate directions from the branch-response count.

## The finite-dimensional obstruction in the zero-irregularity sector

The accompanying [cubic-branch-obstruction-space.md](cubic-branch-obstruction-space.md) supplies an obstruction space tied to source deformation data, rather than an asserted vanishing.

For the actual normalized double cover $p:Z\to X$ with trace-zero line bundle $N$ and reduced branch section $b$, let

$$
\mathcal C_b=[\mathcal A_N\xrightarrow{D\mapsto D(b)}N^2]
\tag{11}
$$

be the Atiyah complex of the branch decoration. Locally its differential is $(v,a)\mapsto v(b)+2ab$. Its cohomology sheaves are $T_X(-\log B)$ and the Tjurina sheaf

$$
\mathcal Q_b=N^2/(db(T_X)+b\mathcal O_X).
$$

The exact global tangent sequence is

$$
0\to H^0(N^2)/\mathbf Cb
\to\mathbb H^1(\mathcal C_b)
\to\ker\!\left[H^1(T_X)\to H^1(N^2)\right]\to0.
\tag{12}
$$

Thus moving the source can add at most $h^{2,1}(X)$ first-order branch directions. The local-to-global response fits into

$$
\mathbb H^1(\mathcal C_b)
\xrightarrow{\ell_b}H^0(\mathcal Q_b)
\longrightarrow H^2(T_X(-\log B)).
\tag{13}
$$

For an actual cubic-map family with tangent image $\alpha$ in $\mathbb H^1(\mathcal C_b)$, its local response is $\beta=\ell_b\alpha$. The cokernel has two distinct sources: the global branch obstruction $\operatorname{coker}\ell_b$, and the further failure of globally available branch directions to lie in $\operatorname{im}\alpha$. The latter is the preservation-of-cubic-presentation condition that arbitrary double-cover coefficient variation omits.

When a rank-six relation in $H^0(H)$ supplies the presentation, the source and support dimensions give

$$
\operatorname{rank}\beta
\le h^{2,1}(X)+6\bigl(h^0(H)-6\bigr).
\tag{14}
$$

The linked note gives the sharper formula retaining the multiplication-map and rank-preserving obstruction. For isolated branch singularities of total Tjurina number $\tau$, (14) gives

$$
\dim\operatorname{coker}\beta
\ge\max\{0,\tau-h^{2,1}(X)-6(h^0(H)-6)\}.
\tag{15}
$$

This obstructs an assertion of full local versality when the right side is positive. It does not exclude a smaller direction sufficient to improve the non-klt centres.

Zero irregularity does not remove these spaces. In fact, if $N$ is ample and $Z$ has only isolated singularities, then

$$
\boxed{q(L)=0\text{ automatically},}
\tag{16}
$$

even when $Z$ is non-klt. The double cover is Cohen–Macaulay, so its resolution has $R^1\mu_*\mathcal O=0$ at isolated three-dimensional singularities; Kodaira–Serre vanishing gives $H^1(N^{-1})=0$. The linked note proves (16), distinguishes it from arithmetic irregularity in general, and records the surviving $R^2$ correction. Nonempty branch on a Picard-one source makes $N$ ample, so this limitation applies directly to the isolated-defect Picard-one residual case.

The exact extension-ideal refinement is $q(L)=h^1(N\otimes\mathcal O_X/\mathcal J(X,B/2))$ for ample $N$, proved in [the linked note](cubic-branch-obstruction-space.md#the-exact-multiplier-ideal-contribution) using the complete-system route's anti-invariant canonical sheaf. Thus zero-dimensional non-klt defect already forces zero irregularity; it need not supply any local smoothing direction.

## Outcome for actual family production

The current continuation has not produced an actual cubic-map family transverse to every remaining non-klt centre. It has identified two concrete obstacles to proposed constructions:

* A compatible $\mathbf Q$-Gorenstein coefficient smoothing of the extracting intermediate normalization cannot produce an actual smooth finite Calabi–Yau source; the central model would already have been nonextracting.
* The condition $q(L)=0$ supplies no extra branch-smoothing vanishing in the isolated Picard-one sector. The missing local directions are measured by (13) and by the additional actual-cubic image in (12), not by the selector's self-rigidity.

The [finite smooth cubic theorem](cubic-finite-germ-canonical.md) still identifies the only locus requiring repair: every bad upper-normalization valuation lies outside the full finite smooth region. A successful construction must change that actual complementary geometry while preserving the cubic field realization, evaluate a nonzero useful response through (13), or leave the excluded intermediate-family hypotheses in a controlled way. No universal map or Hodge bound follows from the present obstruction calculation.
