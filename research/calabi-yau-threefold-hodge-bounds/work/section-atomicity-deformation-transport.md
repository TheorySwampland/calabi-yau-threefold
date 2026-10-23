# Section atomicity and deformation transport

Date: 2026-10-23. Status: new deduction, pending separate mathematical review. The section exclusion used by a minimum selector is an open geometric property. Its transport is independent of minimum-volume transport. A degree comparison also preserves birationality of the first complete map in the relevant high-volume range. The subsequent reflexive-floor theorem now preserves a carried actual minimum above volume forty-eight, as recorded at the end of this note.

## The section condition

For an integral projective threefold $X$ and a line bundle $L$, call its complete section system atomic if every two-dimensional subspace of $H^0(X,L)$ has base locus of dimension at most one. On a smooth threefold this is equivalent to

$$
\boxed{h^0(X,L-E)\le1\quad\text{for every nonzero effective divisor }E.}
\tag{1}
$$

A common divisorial component of two independent sections violates (1), and conversely any violation supplies such a pencil. On a normal singular threefold the base-locus definition makes sense without requiring its prime divisors to be Cartier. The [minimum-selector section exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion) supplies this property on the smooth source.

Let $p:\mathcal X\to T$ be a flat projective family of geometrically integral threefolds with a line bundle $\mathcal L$. Suppose $\mathcal R_1=p_*\mathcal L$ is locally free and commutes with base change. Then

$$
\boxed{\{t\in T:|\mathcal L_t|\text{ is atomic}\}\text{ is open}.}
\tag{2}
$$

Indeed, form the relative Grassmannian $G=\operatorname{Gr}_T(2,\mathcal R_1)$ with its universal rank-two subbundle. The common-zero scheme of its evaluation is a closed subscheme $\mathcal B\subset\mathcal X\times_TG$, proper over $G$. The locus of fibres of dimension at least two is closed by [Stacks, Lemma 37.30.5](https://stacks.math.columbia.edu/tag/0D4I). Its image in $T$ is closed because $G\to T$ is proper. Its complement is precisely (2). No boundedness assumption on possible prime divisors is needed.

## Low-rank relation transport

If $\mathcal R_2=p_*\mathcal L^2$ also commutes with base change, multiplication is a vector-bundle map

$$
\mu:\operatorname{Sym}^2\mathcal R_1\longrightarrow\mathcal R_2.
\tag{3}
$$

For any fixed integer $k$, intersect its projective kernel with the closed symmetric rank-at-most-$k$ locus in $\mathbf P_T(\operatorname{Sym}^2\mathcal R_1)$. This is proper over $T$, so its image is closed. Consequently absence of nonzero rank-at-most-four quadratic relations is open, independently of any claim about volume minimality.

On a smooth fibre atomicity already implies that absence. A rank-three or rank-four relation gives the usual factorization

$$
L=A+2D\quad\text{or}\quad L=A+D_1+D_2,
\qquad A\ge0,
\tag{4}
$$

with nonzero moving pencils $D,D_i$, as in [the low-rank factorization](rank-six-complete-base-selection-obstruction.md#a-minimum-movable-selector-has-no-rank-at-most-four). Choose a prime component of an effective member of one pencil. The other pencil gives at least two sections after subtracting that component, contradicting (1). This uses the section condition itself, not the mixed-volume minimum inequality.

## Birationality along a smoothing curve

Let the base now be a smooth pointed curve, or the spectrum of a discrete valuation ring. Assume the section bundle commutes with base change, the general fibre is smooth, and $L_t$ is nef and big with constant cube $V$. Suppose the central complete image is three-dimensional of degree $d_0$, with

$$
\boxed{d_0>V/2.}
\tag{5}
$$

Then the general complete map is birational.

To prove this, take the reduced closure $\mathcal Z$ of the generic complete image in the relative projective space. It is flat over the discrete valuation ring: its local rings are torsion free over that ring, hence flat by [Stacks, Lemma 15.22.10](https://stacks.math.columbia.edu/tag/0549). The relative evaluation is defined on the central base-free open. Flatness of $\mathcal X$ makes that open specialize from the generic fibre, so its image lies in $\mathcal Z_0$. Thus the central complete image is contained in $\mathcal Z_0$.

Flatness preserves the degree of $\mathcal Z_t$. In particular its generic dimension is at least three and hence exactly three, and

$$
d_0\le d_\eta:=\deg\mathcal Z_\eta.
\tag{6}
$$

Resolve the generic complete map and write the pulled-back polarization as its free moving part $M$ plus an effective fixed divisor. If the generic degree of the map is $e$, volume monotonicity gives

$$
e\,d_\eta=M^3\le V.
\tag{7}
$$

Equations (5)–(7) force $e=1$. This argument tolerates extra components or nonreduced structure in $\mathcal Z_0$; they only increase its total degree. It applies to the high-Chern selector image with $d_0=V-\beta$, $\beta\le5$, once $V>10$.

## Controlled-transition interface

Consider the [controlled-rank null-base transition](null-base-controlled-rank-transition.md), starting from a minimum selector $H$ and passing through a partial small target $Z$ with descended nef-big line bundle $L_Z$. Flops over the original ample model preserve section spaces and prime valuations. A divisorial common base of a pencil on $Z$ would pull back to one on the smooth source. Thus $|L_Z|$ is atomic.

The line bundle extends to the projective smoothing. Positive-twist vanishing on the rational central target and on nearby smooth Calabi–Yau fibres makes $\mathcal R_1,\mathcal R_2$ locally free with base change. A generated positive multiple remains generated by openness of evaluation on the proper family, so the extended line bundle stays nef; its positive cube is constant. Equations (2)–(3) therefore preserve atomicity and absence of rank-at-most-four relations. Equations (5)–(7) preserve birationality in the high-volume selector range. The construction also preserves

$$
(L_t^3,c_2(X_t)L_t,h^0(X_t,L_t)).
\tag{8}
$$

Several later arguments consequently survive without re-establishing minimum volume. The [positive-prime and fibre-dimension theorem](minimum-selector-positive-prime-degree.md) uses only (1), nefness and Riemann–Roch once section exclusion is available. So do the [exceptional-curve rank bound](minimum-selector-exceptional-curve-rank.md) and the degree-floor part of the [nef cutoff](nef-big-locally-trivial-weight-cutoff.md). Exact rank-six existence follows from the transported low-rank exclusion and the unchanged numerical data. Their other explicitly stated hypotheses must still be imposed.

Openness alone does not transport the mixed-intersection minimum inequality or minimum volume. The separate [reflexive-floor transport theorem](reflexive-floor-polarization-transport.md) now supplies that missing conclusion for the controlled transition: if the source has no fibred smooth birational model and $V=\mu_{\mathrm{mov}}(X)>48$, then the carried nef-big Cartier divisor satisfies

$$
\mu_{\mathrm{mov}}(X_t)=L_t^3=V.
\tag{9}
$$

Indeed, the theorem gives $V\le\max\{48,\mu_{\mathrm{mov}}(X_t)\}$, while the carried divisor gives the reverse upper bound $\mu_{\mathrm{mov}}(X_t)\le V$. If the endpoint also has no fibred smooth birational model, every nonzero integral movable class there is big. Actual minimality therefore restores the usual mixed-volume inequality

$$
L_t^2D\ge V
\quad\text{for every nonzero integral movable class }D.
\tag{10}
$$

Thus the high-volume controlled endpoint retains both section atomicity and the actual minimum-selector inequality. The transition's Hodge-cost estimate still comes from its controlled relative rank, independently of openness or the minimum-volume comparison. A fibred endpoint belongs to the separately bounded fibred branch.
