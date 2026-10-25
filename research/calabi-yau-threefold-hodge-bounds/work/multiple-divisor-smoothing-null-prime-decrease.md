# Null-prime decrease after a divisorial smoothing

Date: 2026-10-25. Status: extension of the [one-divisor extraction argument](single-divisor-smoothing-null-prime-decrease.md) to several exceptional divisors, pending separate mathematical review. An actual smoothing decreases the carried null-prime count whenever at least one contracted centre is a smooth rational curve. A connected monodromy orbit in the generic Dynkin tree supplies the divisor needed in the full-extraction case.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with a carried nef-big Cartier divisor and full-ring morphism

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad A\text{ ample Cartier},
\qquad \dim f^{-1}(y)\le1.
\tag{1}
$$

Suppose there is a projective crepant factorization

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad H=g^*D,\quad D=h^*A,
\tag{2}
$$

with $Z$ canonical Gorenstein, and with exactly $r\ge1$ divisorial exceptional components $E_1,\ldots,E_r$ for $g$. Additional small exceptional curves are allowed without ordinary, disjointness or numerical-span assumptions. Write $e$ for the full carried null-prime count on $X$.

Assume that at least one irreducible component of $g(\bigcup_iE_i)$ is a smooth reduced curve $C\simeq\mathbf P^1$. If $Z$ has an actual projective smoothing to a smooth strict Calabi–Yau threefold $T$, then a sufficiently general smooth fibre satisfies

$$
\boxed{e_T\le e-1.}
\tag{3}
$$

There is no incidence condition on the other exceptional primes, and no requirement that their centres be disjoint, smooth or rational. The existing carried Hilbert-polynomial and actual-minimum transport applies under its stated hypotheses.

The theorem proves counting for an actual smoothing. It does not produce a simultaneous smoothing of several divisors and does not assign a Hodge cost to an arbitrary joint contraction. If the same smoothing already has a Hodge-cost estimate, this argument preserves it because all auxiliary changes use the same smooth general fibre and smooth flops of the source.

## The extraction subset

Use the total-space construction from [the one-divisor theorem](single-divisor-smoothing-null-prime-decrease.md#modify-the-total-family-after-defining-the-generic-primes): after a finite parameter change defining the generic null primes, take a projective small $\mathbf Q$-factorialization of the smoothing total space. Its central fibre is a normal Gorenstein canonical variety $W$ with a crepant map

$$
\phi:W\longrightarrow Z.
\tag{4}
$$

The modified family still smooths $W$ to the same $T$. Horizontal null-prime closures on it have a common Cartier multiple.

The exceptional divisorial valuations of discrepancy zero over $Z$ are exactly the valuations of $E_1,\ldots,E_r$. This follows by computing on the smooth crepant source $X$: every valuation exceptional over $X$ has positive discrepancy. Hence (4) extracts a subset

$$
J\subseteq\{1,\ldots,r\}.
\tag{5}
$$

Every extracted prime has the same curve image as its source counterpart. There is no extracted divisor over a point. Thus $\phi$ has fibres of dimension at most one, even when some centre curves meet.

The carried central model $W\to Y$ has exactly

$$
e-r+|J|
\tag{6}
$$

null prime divisors: the strict transforms of the $e-r$ primes that survived on $Z$, together with the extracted primes indexed by $J$.

If $|J|<r$, the effective-cycle and negative-intersection-matrix argument on this modified family immediately gives

$$
e_T\le e-r+|J|\le e-1.
\tag{7}
$$

Normality and the Cartier multiples on the total space suffice for this step. Terminality of $W$ is unnecessary, and the nonextracted divisors may still correspond to nonisolated singularities of $W$.

## Full extraction and one connected prime

Suppose $J=\{1,\ldots,r\}$. Then $W$ is terminal: every discrepancy-zero exceptional valuation over $Z$ has become a divisor on $W$. Its singularities are isolated Gorenstein cDV singularities.

A projective small $\mathbf Q$-factorialization $p:X'\to W$ is smooth and is connected to $X$ by flops over $Z$. The precise inputs are [Kawamata, *Flops Connect Minimal Models*, Theorem 1](https://arxiv.org/pdf/0704.1013#page=1), and [Kollár, *Flops*, Theorem 2.4, pp. 17–18](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0027763000001240#page=3), which preserves the analytic singularities under terminal Cartier-divisor flops. Thus

$$
X'\xrightarrow{p}W\rightsquigarrow T
\tag{8}
$$

is an actual projective small transition from a smooth source with the same carried null-prime count and Hodge numbers as $X$.

It is enough that one extracted prime $\overline E_i$ have smooth rational image $C_i$ and geometrically connected generic fibre over that image. If $\overline E_i$ were $\mathbf Q$-Cartier, terminal index one would make it Cartier. Rationality and the fibre-dimension bound give

$$
R^1\phi_*\mathcal O_{\overline E_i}=0.
\tag{9}
$$

The connected generic fibre gives a rank-one Stein algebra over $C_i$, and normality of $C_i$ gives

$$
\phi_*\mathcal O_{\overline E_i}=\mathcal O_{C_i}.
\tag{10}
$$

Therefore $H^1(\mathcal O_{\overline E_i})=H^2(\mathcal O_{\overline E_i})=0$. Cartier adjunction and Serre duality give $H^1(\omega_{\overline E_i})=0$, whether or not this surface is normal. The line bundle $\mathcal O_W(\overline E_i)$ extends over the smoothing because $H^2(W,\mathcal O_W)=0$, and its defining section extends because $H^1(W,\mathcal O_W(\overline E_i))=0$.

This forces a horizontal divisor whose proper image in the original total family has central support only on the curve $C_i$. A horizontal three-dimensional divisor has a nonzero central surface cycle, so this is impossible. This is exactly [the nonnormal Cartier-persistence argument](single-divisor-smoothing-null-prime-decrease.md#the-extracted-prime-cannot-be-rationally-cartier); the other extracted divisors do not enter its cohomology calculation.

Hence $\overline E_i$ is not $\mathbf Q$-Cartier. Its strict transform on $X'$ has nonzero intersection with some $p$-contracted curve. The [arbitrary small-transition count theorem](small-transition-null-prime-decrease.md#the-local-cartier-constraint-removes-a-dimension) applied to (8) gives (3).

It remains to supply the connected prime automatically over the stipulated smooth rational centre.

## The centre of a Dynkin tree supplies a connected orbit

At a general point of the chosen curve $C$, the target has a transverse Du Val surface singularity. The smooth crepant resolution restricts to its minimal resolution. This is the generic ADE-slice input used in [the exceptional-curve analysis](minimum-selector-exceptional-curve-rank.md#localization-in-the-required-generality).

After passing to the algebraic closure of $\mathbf C(C)$, the exceptional fibre is a connected ADE tree of smooth rational curves. Monodromy permutes its vertices and preserves their intersection graph. Its vertex orbits correspond to the global exceptional primes dominating $C$.

Every finite tree has a centre consisting of either one vertex or two adjacent vertices. It is characterized by minimizing the maximum graph distance to all vertices, so every graph automorphism preserves it. There are two possibilities.

* If the centre is one vertex, that vertex is fixed by monodromy. Its orbit is a single exceptional curve and is connected.
* If the centre is an edge, monodromy either fixes both endpoints or exchanges them. A fixed endpoint gives a singleton orbit. Otherwise the two adjacent endpoints form one orbit, whose two exceptional curves meet and therefore have connected union.

In every case at least one global prime $E_i$ over $C$ has a geometrically connected generic fibre. The two-vertex case does not require that this prime surface be normal; its geometric generic fibre may itself be a nodal union. That is why the preceding persistence argument was formulated for a possibly nonnormal Cartier surface.

In the full-extraction case, this generic configuration is unchanged on $W$. Both $X$ and $W$ resolve the general transverse Du Val surface minimally; equivalently, the intervening flops affect only special fibres and cannot change the unique generic minimal surface resolution. The corresponding $\overline E_i$ therefore has the required connected geometric generic fibre. Since its image is the chosen smooth $\mathbf P^1$, (9)–(10) apply and complete the proof.

## Scope of the extension

The [one-divisor theorem](single-divisor-smoothing-null-prime-decrease.md#result) is the case $r=1$ and contains the detailed Cartier-persistence proof. The present general conclusion covers joint contractions with arbitrarily many intersecting exceptional primes, provided an actual full smoothing is already available and at least one contracted centre is smooth rational. In the partial-extraction case the sharper bound (7) records how many central prime directions are visibly lost; in the full-extraction case one nonzero small-transition label suffices.

The proof does not treat a collection whose every centre is singular or has positive genus. Replacing such a centre by its rational normalization is not automatic: the extracted surface's Stein algebra can be an intermediate curve, and its first cohomology need not vanish. The new result removes the number-of-exceptional-primes restriction under the stated smooth-rational-centre hypothesis, while leaving simultaneous smoothing existence as a separate geometric problem.
