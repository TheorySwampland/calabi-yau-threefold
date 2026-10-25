# Null-prime decrease after smoothing one exceptional divisor

Date: 2026-10-25. Status: deduction from total-space factorialization, the unique crepant divisorial valuation, and the existing small-transition count theorem, pending separate mathematical review. This removes the degree-four even-discriminant restriction from normal-conic prime counting. The argument uses the given actual smoothing and does not require a nonsquare transverse coefficient. The companion [multiple-divisor theorem](multiple-divisor-smoothing-null-prime-decrease.md) extends this special case to joint contractions with at least one smooth rational centre.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with a carried nef-big Cartier divisor and full-ring morphism

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad A\text{ ample Cartier},
\qquad \dim f^{-1}(y)\le1.
\tag{1}
$$

Write $e$ for its null-prime count. Suppose $f$ factors as

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad H=g^*D,\quad D=h^*A,
\tag{2}
$$

where $g$ is projective and crepant, $Z$ is canonical Gorenstein, and the divisorial exceptional locus of $g$ is exactly one prime $E$. Assume

$$
g(E)=C\simeq\mathbf P^1
\tag{3}
$$

is a smooth reduced curve. Additional small exceptional curves are allowed; they need not be ordinary, disjoint, or numerically contained in the fibre span of $E$.

Let $\mathcal Z\to\Delta$ be an actual projective smoothing of $Z$, with smooth general fibre $T$ and the continued carried Cartier divisor. Then a sufficiently general smooth fibre satisfies

$$
\boxed{e_T\le e-1.}
\tag{4}
$$

No incidence condition on the surviving central null primes and no discriminant-parity condition are required. The usual carried Hilbert-polynomial and actual-minimum transport conclusions remain valid under their established nonfibred-source hypotheses. The present statement treats exactly one exceptional prime; the [general version](multiple-divisor-smoothing-null-prime-decrease.md#result) allows several and uses the centre of a generic Dynkin tree to supply the necessary connected prime.

The smoothing is an input to this general theorem. In the [normal rational Du Val conic scope](normal-conic-free-smoothing.md), it has already been constructed for $E^3\le4$. Combining the two results gives an actual removal with

$$
\boxed{
e_T\le e-1,\qquad \Delta S\ge2\kappa-4\ge-4,
}
\tag{5}
$$

where $\kappa$ is the surface ADE rank. In particular (5) includes the degree-four discriminants $4p$ and $2p+2q$ even when other null primes contain $C$. The earlier nonsquare condition was sufficient for its particular specialization proof; it is unnecessary for the resulting count theorem.

## Modify the total family after defining the generic primes

Make a finite parameter base change defining the null primes on the geometric generic smooth fibre. Use the projective-family algebraization and relative model framework of [relative-generic-model-replacement.md](relative-generic-model-replacement.md#small-factorialization-and-movable-extension). The normal total family and its central Cartier fibre form a plt pair: the central variety is klt, and inversion of adjunction applies. Take a projective small $\mathbf Q$-factorialization

$$
\Phi:\mathcal W\longrightarrow\mathcal Z.
\tag{6}
$$

This is the same [BCHM small-factorialization input](https://arxiv.org/pdf/math/0610203#page=10) used in the existing total-space construction. Over the noncentral smooth fibres, $\Phi$ is an isomorphism. Indeed a projective small map to a locally factorial target cannot contract a curve: the pushforward of a relatively ample divisor is Cartier, and its pullback would have degree zero on that curve.

Smallness means that the central Cartier fibre $W$ of $\mathcal W$ is the strict transform of $Z$, with multiplicity one. Crepancy of the plt pairs and adjunction make $W$ reduced, irreducible, normal and Gorenstein canonical. Its central map

$$
\phi:W\longrightarrow Z
\tag{7}
$$

is projective and crepant. The family $\mathcal W\to\Delta$ is flat and is an actual smoothing of $W$ to the same smooth general fibre $T$.

Every horizontal generic null-prime closure on $\mathcal W$ is $\mathbf Q$-Cartier. For the finite collection under consideration, choose a common Cartier multiple. This supplies the specialization of triple intersections on $W$ even when the corresponding closures on the original family are not Cartier.

## There are only two divisorial possibilities

The valuation defined by $E$ is the only exceptional divisorial valuation over $Z$ with discrepancy zero. To see this, compute discrepancies on the smooth crepant model $X$. A valuation whose centre on $X$ has codimension at least two has positive discrepancy because $X$ is terminal. An exceptional valuation whose centre is a divisor on $X$ must be the valuation of a $g$-exceptional prime, and there is exactly one such prime.

Therefore (7) has either no exceptional prime divisor, or exactly one, denoted $\overline E$, with the same valuation as $E$ and image $C$. In either case its fibres have dimension at most one. A two-dimensional fibre would contain a prime exceptional divisor mapping to a point, which is unavailable.

These statements permit arbitrary additional small exceptional loci. They do not reduce (7) to only the two morphisms $X\to Z$ and $Z\to Z$.

## No extracted divisor gives the count immediately

First suppose $\phi$ extracts no divisor. The exceptional primes of the carried central map $W\to Y$ are then precisely the strict transforms of the $e-1$ surviving primes on $Z$.

Let $F_{1,\eta},\ldots,F_{q,\eta}$ be the generic null primes, and take their horizontal closures on $\mathcal W$. Effective-cycle specialization gives

$$
[F_{a,0}]=\sum_{j=1}^{e-1}m_{aj}[P_j],\qquad m_{aj}\ge0.
\tag{8}
$$

The support assertion follows because the carried square has degree zero on this effective cycle and strictly positive degree on any prime mapping to a surface in $Y$.

A common Cartier multiple of the closures makes their central restrictions actual Cartier divisors on $W$. Their triple-intersection matrix specializes from the negative-definite matrix of generic null primes, obtained by cutting with a general carried surface. A dependence among the coefficient rows in (8) would give a kernel vector of that matrix. Hence the rows are independent and $q\le e-1$.

This is the established effective-cycle and negative-Gram argument, applied on the modified family. It does not require that the small central map (7) be an isomorphism.

## Extracting the divisor produces a terminal small target

Now suppose $\phi$ extracts $\overline E$. The central variety $W$ is terminal. In fact the only discrepancy-zero exceptional valuation over $Z$ has become a divisor on $W$; any valuation exceptional over $W$ consequently has positive discrepancy. Since $W$ is Gorenstein, its singularities are isolated cDV hypersurface singularities.

Take a projective small $\mathbf Q$-factorialization

$$
p:X'\longrightarrow W.
\tag{9}
$$

Both $X'$ and $X$ are $\mathbf Q$-factorial terminal minimal models over $Z$, with trivial relative canonical class. [Kawamata, *Flops Connect Minimal Models*, Theorem 1](https://arxiv.org/pdf/0704.1013#page=1), connects them by flops over $Z$. These flops preserve smoothness in dimension three: [Kollár, *Flops*, Theorem 2.4, pp. 17–18](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0027763000001240#page=3), proves that terminal Cartier-divisor flops preserve the analytic singularities. Starting with smooth $X$, every intermediate model, including $X'$, is smooth.

Thus (9), together with the family $\mathcal W$, is an actual projective small transition

$$
X'\xrightarrow{p}W\rightsquigarrow T.
\tag{10}
$$

The relative flops preserve the carried full ring, the null-prime count $e$, and the smooth Hodge numbers. In particular the general fibre $T$ in (10) is the same general fibre used in the original divisorial smoothing, rather than a newly chosen variety whose Hodge cost would need a different calculation.

It remains to prove that at least one null-prime label of this small contraction is nonzero. The extracted prime supplies that label.

## The extracted prime cannot be rationally Cartier

Suppose, for contradiction, that $\overline E$ is $\mathbf Q$-Cartier on $W$. It is then Cartier. The precise local index statement is [Prokhorov, *The Degree of $\mathbf Q$-Fano Threefolds*, Lemma 2.2.1, p. 3](https://archive.mpim-bonn.mpg.de/1843/1/preprint_2006_125.pdf#page=3): at a terminal threefold point of index $r$, every $\mathbf Q$-Cartier Weil divisor becomes Cartier after multiplication by $r$. Here $r=1$. Equivalently, the local class group of an isolated Gorenstein terminal hypersurface has no torsion.

We do not assume that $\overline E$ is normal. The cohomology needed for divisor persistence follows from its actual contraction. Rationality of the singularities gives $R^1\phi_*\mathcal O_W=0$. Since (7) has fibres of dimension at most one, $R^2\phi_*\mathcal O_W(-\overline E)=0$. The exact sequence of the effective Cartier divisor gives

$$
R^1\phi_*\mathcal O_{\overline E}=0.
\tag{11}
$$

Also

$$
\phi_*\mathcal O_{\overline E}=\mathcal O_C.
\tag{12}
$$

For this, the generic fibre of $\phi$ over $C$ is connected and is supported on $\overline E$: every component dominating $C$ would otherwise give another exceptional prime divisor. Its reduced geometric generic fibre is connected, so it has only constant global functions. The Stein algebra of the integral $\overline E\to C$ is therefore a finite rank-one algebra contained in $\mathbf C(C)$. Normality of the smooth curve $C$ makes it $\mathcal O_C$. This argument allows nonnormal $\overline E$.

Equations (11)–(12) and $C\simeq\mathbf P^1$ imply

$$
H^1(\overline E,\mathcal O_{\overline E})=
H^2(\overline E,\mathcal O_{\overline E})=0.
\tag{13}
$$

Cartier adjunction on the Gorenstein Calabi–Yau $W$ gives

$$
N_{\overline E/W}
=\mathcal O_{\overline E}(\overline E)
=\omega_{\overline E},\qquad
H^1(\overline E,N_{\overline E/W})=0
\tag{14}
$$

by Serre duality for the possibly nonnormal Gorenstein surface. There is a direct line-bundle proof of persistence in this possibly singular ambient space. Rationality gives $H^1(W,\mathcal O_W)=H^2(W,\mathcal O_W)=0$, so $\mathcal O_W(\overline E)$ extends over the smoothing disk. The sequence

$$
0\longrightarrow\mathcal O_W\longrightarrow\mathcal O_W(\overline E)
\longrightarrow\omega_{\overline E}\longrightarrow0
$$

and (14) give $H^1(W,\mathcal O_W(\overline E))=0$. Cohomology and base change therefore extend its central defining section. Its zero locus is a horizontal family of effective Cartier divisors $\mathcal E\subset\mathcal W$, after shrinking. Flatness follows from the central section being a nonzerodivisor. This avoids any smooth-ambient assumption in the divisor-persistence step.

This is impossible. The small map $\Phi$ cannot contract the horizontal divisor $\mathcal E$, so its proper image is a horizontal three-dimensional divisor in $\mathcal Z$. Its central support is contained in

$$
\Phi(\mathcal E_0)=\phi(\overline E)=C,
\tag{15}
$$

which has dimension one. But the central parameter on an integral horizontal three-dimensional component is a nonzero nonunit; its zero set has a nonzero two-dimensional component. Properness makes this central zero set part of the central image in (15), a contradiction.

We conclude that $\overline E$ is not $\mathbf Q$-Cartier.

## The small transition consumes a null-prime direction

Let $E'\subset X'$ be the strict transform of $\overline E$. If $E'$ had degree zero on every curve contracted by (9), relative numerical descent would make $\overline E$ rationally Cartier. One way to see the descent is to apply relative basepoint freeness to the $p$-numerically trivial Cartier divisor $E'$ on the smooth crepant source: a multiple descends to a Cartier divisor on $W$, because its relative morphism is constant on every contracted curve. Smallness identifies that descended divisor with the same multiple of $\overline E$.

Therefore some contracted curve $\Gamma$ satisfies

$$
E'\cdot\Gamma\ne0.
\tag{16}
$$

The prime $E'$ is null for the carried polarization, since it maps to the same curve in $Y$ as the original $E$. Hence the null-prime intersection matrix of the actual small transition (10) has positive rank. The accepted [small-transition null-prime theorem](small-transition-null-prime-decrease.md#the-local-cartier-constraint-removes-a-dimension), which applies to arbitrary actual small cDV smoothings, yields

$$
e_T\le e-\operatorname{rank}(E_j'\cdot\Gamma_i)\le e-1.
\tag{17}
$$

This completes the extracted-divisor case and proves (4).

The argument establishes a projective small contraction and uses its actual smoothing. It does not infer the existence of a contraction from a local curve diagram, and it does not require a primitive or rank-two small face.

## The even-discriminant conic case

For a degree-four normal rational Du Val conic divisor, the existing free-section theorem supplies a full smoothing. If its discriminant is $4p$ or $2p+2q$, the nonzero first-order free coefficient is a square in $\mathbf C(C)$ after the appropriate parameter change. Adding higher free jets cannot change that leading square class into a nonsquare: a unit with square constant coefficient has a formal square root in characteristic zero. Thus simply adjusting higher terms of that same type of arc would not repair the former proof.

The present theorem instead applies the two cases above to that actual smoothing. Either the central modification leaves the one-divisor loss visible directly, or it produces an actual small transition with the missing Cartier direction detected by (16). Both give (4).

The Hodge cost is unchanged because both cases use the same smooth general fibre $T$, and the auxiliary source $X'$ differs from $X$ only by smooth flops. Consequently the existing inequality $\Delta S\ge2\kappa-4$ combines with the unrestricted count to prove (5), with no parity exception. The same conclusion applies to every actual smoothing in the stated one-exceptional-prime, smooth-rational-centre scope.

The remaining hypotheses are substantive. Neither this theorem nor its [multiple-divisor extension](multiple-divisor-smoothing-null-prime-decrease.md#scope-of-the-extension) constructs a smoothing when none has been established. The companion removes the one-exceptional-prime restriction whenever at least one contracted centre is smooth rational; it does not cover configurations whose every centre is singular or has positive genus. The present special case removes the counting restriction for the already constructed normal-conic smoothings and for other actual smoothings satisfying (1)–(3).
