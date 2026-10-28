# Source topology in non-isotrivial endpoint production

Date: 2026-10-28. Status: the deductions below have complete arguments from the specified inputs and await independent review. They constrain actual non-isotrivial constructions; no universal bounded endpoint, inverse transition, or cone smoothing is produced.

The continuation beyond [primitive-endpoint-selection.md](primitive-endpoint-selection.md) gives three restrictions. Every projective smoothing of the full projective Calabi–Yau cone deforms its boundary into an anticanonical section of a smooth Fano fourfold, even without a grading hypothesis. A rational-singularity model of a projective bundle over $X$ cannot become Fano through a Du Bois smoothing, because it retains $H^3(\mathcal O)$. Finally, smooth del Pezzo divisorial transitions can change the fundamental group only by killing normally generated involutions on the resolution side. Their arbitrary zigzags preserve all odd-order finite quotients.

These statements distinguish genuine obstructions from the still-missing existence step. In particular, neither a nonzero negative-weight tangent vector nor an allowed numerical Hodge change constructs an actual smoothing.

## Provenance and setting

Throughout, $X$ is a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Its fundamental group is not assumed finite or trivial.

The inherited [filtered-cone smoothing theorem](../../calabi-yau-threefold-hodge-bounds/work/filtered-cone-smoothing.md) already compactifies an actual negatively graded affine cone smoothing to a smooth Fano fourfold containing the original $X$. Its recorded review status is retained. The first theorem below removes the grading hypothesis for a **projective** smoothing. Its boundary conclusion is a deformation of $X$, rather than necessarily an embedding of the original $X$.

The inherited [negative-weight integration criterion](../../calabi-yau-threefold-hodge-bounds/work/negative-weight-extension-integration.md), [dimension criterion](../../calabi-yau-threefold-hodge-bounds/work/negative-direction-dimension-criterion.md), and [Picard-marked obstruction calculation](../../calabi-yau-threefold-hodge-bounds/work/picard-marked-negative-obstruction.md) already give actual canonical Fano extensions under their stated cohomological hypotheses. None of those hypotheses is re-audited or silently promoted to a universal nonvanishing or unobstructedness assertion.

The $H^3(\mathcal O)$ argument was identified in collaboration with the stable-selector route and its tangent-bridge child. It is recorded here because it obstructs a non-isotrivial extension of the projective-bundle construction in [primitive-endpoint-production.md](primitive-endpoint-production.md).

## Every projective cone smoothing supplies an anticanonical deformation

Let $L$ be an ample line bundle and use the full section ring

$$
R=\bigoplus_{j\ge0}H^0(X,L^j).
$$

Let

$$
C=\operatorname{Proj}R[z],\qquad \deg z=1,
$$

be the full projective cone. Its infinity divisor $(z=0)$ is the original $(X,L)$.

**Theorem.** Suppose $\pi:\mathcal C\to B$ is an actual flat projective family over a smooth pointed complex curve $(B,0)$, with $\mathcal C_0\simeq C$ and smooth nearby fibres. After shrinking around $0$:

1. $\pi$ is Gorenstein and $\mathcal A=\omega_{\mathcal C/B}^{-1}$ is a relatively ample line bundle.
2. The section $z$ extends to a section of $\mathcal A$ whose zero divisor $\mathcal D\to B$ is a smooth projective family with $\mathcal D_0=X$.
3. Each nearby $F_t=\mathcal C_t$ is a smooth Fano fourfold and

    $$
    D_t:=\mathcal D_t\in|-K_{F_t}|,
    \qquad
    (D_t,\mathcal A|_{D_t})
    \text{ is a polarized deformation of }(X,L).
    $$

No separate $\mathbf Q$-Gorenstein, equivariance, filtered-algebra, or negative-weight hypothesis is required.

**Proof.** Strictness, Kodaira vanishing, and Serre duality give

$$
H^1(X,L^j)=H^2(X,L^j)=0
\quad\text{for every }j\in\mathbf Z.
$$

Thus the full section ring is Cohen–Macaulay with $\omega_R\simeq R$. Adjoining $z$ gives

$$
\omega_{R[z]}\simeq R[z](-1).
$$

Consequently the projective cone is Gorenstein and

$$
\omega_C\simeq\mathcal O_C(-1),
\qquad
H^1(C,\mathcal O_C(1))=0.
$$

Here $\mathcal O_C(1)$ is invertible and ample even when $R$ is not generated in degree one. Near the infinity divisor, the full-section-ring construction has no weighted stabilizer; off that divisor, $z$ trivializes $\mathcal O_C(1)$. This is the boundary argument already supplied in the inherited filtered-cone theorem.

For a flat morphism, the relative Gorenstein locus is open; see [Stacks Project, Lemma 48.25.10](https://stacks.math.columbia.edu/tag/0C08). It contains the whole proper central fibre. Properness therefore permits shrinking $B$ so that the entire family lies in this locus. The relative dualizing sheaf is then invertible and restricts to the dualizing sheaf of every fibre, by [relative duality and base change](https://stacks.math.columbia.edu/tag/0E2S). Thus $\mathcal A|_C=\mathcal O_C(1)$. [Openness of relative ampleness](https://stacks.math.columbia.edu/tag/0D2S) makes $\mathcal A$ relatively ample after a further shrinking.

The vanishing of $H^1(C,\mathcal O_C(1))$ and cohomology-and-base-change extend $z$ to a section of $\mathcal A$. Its central zero divisor is exactly the smooth Cartier divisor $X$. The extended zero scheme is a relative effective Cartier divisor and is flat near the central fibre. Smoothness is open, and its central fibre is proper, so a final shrinking makes $\mathcal D\to B$ smooth and projective. Adjunction gives

$$
K_{D_t}=(K_{F_t}+D_t)|_{D_t}\sim0.
$$

The two structure-sheaf vanishings persist near $0$, so $D_t$ is strict. Since $\mathcal A|_{F_t}=-K_{F_t}$ is ample, $F_t$ is Fano. $\square$

### Topological and integral obstruction

Smooth Fano manifolds are simply connected, and Lefschetz for the smooth ample divisor $D_t\subset F_t$ gives

$$
\pi_1(D_t)\simeq\pi_1(F_t)=1,
\qquad
\operatorname{Pic}(F_t)\xrightarrow{\sim}\operatorname{Pic}(D_t).
$$

The standard smooth-Fano input follows from [Campana and Kollár–Miyaoka–Mori](https://doi.org/10.4310/jdg/1214453188). Smooth deformation identifies the fundamental groups of $D_t$ and $X$. Moreover, the exponential sequence identifies the integral Picard group of each strict smooth fibre with its integral second cohomology, so integral divisibility of the polarization is preserved by this deformation.

Therefore every projective smoothing in the theorem satisfies

$$
\boxed{\pi_1(X)=1,\qquad
L=M^q\text{ for a line bundle }M,\ q\ge1
\ \Longrightarrow\ q\le5.}
$$

For the second assertion, transport $M$ to $D_t$ and extend it to $F_t$ by the Picard isomorphism. It is an ample $q$th root of $-K_{F_t}$. The smooth fourfold Fano index is at most five; for a primary formulation implying this bound, see [Fujino–Miyamoto, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/projective-space5.pdf).

If, additionally, $\rho(X)=1$, then $\rho(D_t)=\rho(F_t)=1$. In this rank-one sector,

$$
\boxed{L^3=(-K_{F_t})^4\le625.}
$$

The precise primary volume theorem is [Hwang, On the degrees of Fano four-folds of Picard number 1, J. reine angew. Math. 556 (2003), 225–235](https://doi.org/10.1515/CRLL.2003.023). The author also states this dimension-four Picard-one result in the introduction to [Log canonical thresholds of divisors on Fano manifolds of Picard number 1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/4C517C8CF39098AF1345C54FC8B1A443/S0010437X06002454a.pdf/log_canonical_thresholds_of_divisors_on_fano_manifolds_of_picard_number_1.pdf#page=2).

The number $625$ is not asserted in higher Picard rank. The index bound controls divisibility, not the primitive degree. In arbitrary Picard rank, boundedness of smooth Fano fourfolds gives a qualitative universal upper bound for $L^3$, sufficient for the Hodge question by the ample-volume criterion.

In particular, a nontrivial fundamental group excludes **every projective smoothing** of the full cone, and the full cone of $M^q$ has no projective smoothing for $q\ge6$. These conclusions extend the inherited negative-weight obstruction to projective smoothings without a grading.

If nearby fourfolds are canonical Gorenstein but singular, the same section argument gives a deformation into the bounded canonical-extension class. The simply-connectedness conclusion is then unavailable: canonical quotient hosts can have nontrivial source fundamental group. An unrestricted affine smoothing also lies outside this theorem unless it is actually compactified by a projective family with the specified central cone.

## A canonical contraction–smoothing cannot turn a source bundle into Fano

Let $\mathcal E$ have rank at least two on $X$, and put $P=\mathbf P_X(\mathcal E)$. The projective-bundle formula gives

$$
H^3(P,\mathcal O_P)\simeq H^3(X,\mathcal O_X)\simeq\mathbf C.
$$

**Proposition.** Let $Y$ be any normal projective variety with rational singularities birational to $P$. If $Y$ is the central fibre of a flat proper family, then every sufficiently nearby smooth fibre $W$ satisfies

$$
\boxed{h^3(W,\mathcal O_W)=1.}
$$

In particular $W$ cannot be smooth Fano or smooth weak Fano.

**Proof.** Take a smooth common resolution of $Y$ and $P$. Birational invariance on smooth projective varieties and rational singularities give

$$
H^3(Y,\mathcal O_Y)\simeq H^3(P,\mathcal O_P)\simeq\mathbf C.
$$

Rational singularities are Du Bois. The Du Bois cohomology-and-base-change theorem makes $h^i(\mathcal O)$ locally constant in a flat proper family near such a central fibre; see [Kollár, Families of Varieties of General Type, August 30, 2021 draft, Theorem 2.63 and Corollary 2.65](https://web.math.princeton.edu/~kollar/FromMyHomePage/modbook.pdf#page=102). Thus $h^3(W,\mathcal O_W)=1$.

For a smooth weak Fano variety, $-K_W$ is nef and big, so Kawamata–Viehweg vanishing gives $H^i(W,\mathcal O_W)=0$ for every $i>0$. This is a contradiction. $\square$

The proposition allows non-isotrivial families. It also persists through any finite sequence of smooth birational replacements, passage to rational-singularity birational models, and proper deformations through Du Bois fibres. Therefore appending canonical smoothings to an ordinary klt MMP on a projective bundle does not escape the earlier maximal-rationally-connected-quotient obstruction by changing the complex structure.

The projective cone is the relevant escape from the hypothesis, not a counterexample: its vertex is nonrational. Its contraction can lose $H^3(\mathcal O)$, and the cone itself has $H^3(C,\mathcal O_C)=0$. The first theorem then controls what an actual subsequent projective smoothing would require. An unrelated categorical Fano host or a Cayley construction over a different ambient base is not excluded by this proposition.

## Odd-order topology survives the controlled inverse transition

Consider an actual projective primitive type-II transition

$$
V\xrightarrow{f}Y\rightsquigarrow W
$$

between smooth strict Calabi–Yau threefolds. Assume that the exceptional locus is one **smooth** del Pezzo surface $E$, contracted to an isolated point, and that the displayed projective smoothing exists.

Let $U$ be a small resolved neighbourhood, $F$ its actual smoothing Milnor fibre, $L=\partial U=\partial F$ their common link, and $M$ the common exterior in the compact threefolds. The standard neighbourhood and excision setup is [Rossi, §2 and §5.3](https://arxiv.org/pdf/1001.0457v3).

### The local fundamental group

Adjunction gives $N_{E/V}=K_E$. Since $E$ is smooth, its tubular boundary is the circle bundle of $K_E$. A smooth del Pezzo surface is simply connected. The homotopy sequence of this circle bundle consequently gives

$$
\pi_1(L)\simeq\mathbf Z/i(E)\mathbf Z,
\qquad
i(E)=\gcd\{(-K_E)\cdot\gamma:\gamma\in H_2(E,\mathbf Z)\}.
$$

The smooth del Pezzo classification gives

$$
i(E)=
\begin{cases}
3,&E\simeq\mathbf P^2,\\
2,&E\simeq\mathbf P^1\times\mathbf P^1,\\
1,&\text{otherwise}.
\end{cases}
$$

The $\mathbf P^2$ contracted germ is rigid and has no smoothing; the smooth $\mathbf F_1$ case is also nonsmoothable. These local exclusions are inherited in [type-ii-smoothing-depth.md](../../calabi-yau-threefold-hodge-bounds/work/type-ii-smoothing-depth.md#positive-case), with primary source [Gross, §5.5](https://arxiv.org/pdf/alg-geom/9506022v2). Thus $i(E)$ is one or two for every actual transition in the present scope.

The Milnor fibre is a Stein domain of complex dimension three. Its boundary inclusion induces an isomorphism

$$
\pi_1(L)\xrightarrow{\sim}\pi_1(F).
$$

One way to see this is to use a strictly plurisubharmonic Morse function, whose handles have index at most three. The dual handle decomposition relative to the boundary has only handles of index at least three, which do not change the fundamental group. This Stein Lefschetz statement is explicitly recalled in [Nemirovskii–Shafikov, Uniformization of strictly pseudoconvex domains I, §1 and §2.3](https://math.sci.uwo.ca/~shafikov/papers/izvest-8.pdf#page=2).

### The global quotient

Since $U$ retracts onto the simply connected $E$, van Kampen gives

$$
\pi_1(V)=\pi_1(M)/\langle\!\langle\operatorname{im}\pi_1(L)\rangle\!\rangle.
$$

The boundary-to-Milnor-fibre isomorphism instead gives

$$
\pi_1(W)=\pi_1(M)*_{\pi_1(L)}\pi_1(F)\simeq\pi_1(M).
$$

Hence there is a natural surjection, up to the usual choices of base paths,

$$
\boxed{\pi_1(W)\twoheadrightarrow\pi_1(V),}
$$

whose kernel is normally generated by one element of order dividing $i(E)\le2$. If $E\not\simeq\mathbf P^1\times\mathbf P^1$, it is an isomorphism.

For any finite group $G$ of odd order, a homomorphism to $G$ kills that normal generator. Precomposition therefore identifies

$$
\operatorname{Hom}(\pi_1(V),G)
\simeq
\operatorname{Hom}(\pi_1(W),G).
$$

Equivalently, the maximal pro-odd completions are isomorphic. Abelianizing and inverting two also gives

$$
\boxed{H_1(V,\mathbf Z[1/2])\simeq H_1(W,\mathbf Z[1/2]).}
$$

For strict smooth Calabi–Yau threefolds, $b_1=0$, so this last group records precisely the odd-primary torsion in integral first homology.

### Arbitrary changes of direction

Both invariant statements persist through arbitrary finite zigzags of the specified type-II transitions. They also persist when the following bridges are inserted:

* smooth projective deformation;
* smooth Calabi–Yau flops;
* actual small transitions with smooth small resolution and isolated terminal Gorenstein cDV target.

For the last operation, the link of the isolated threefold hypersurface singularity is simply connected, the smoothing Milnor fibre is simply connected, and the resolved exceptional neighbourhood retracts onto a tree of rational curves. Van Kampen therefore preserves the entire fundamental group. Smooth birational replacements and smooth deformation likewise preserve it.

This is a restriction on actual non-isotrivial paths, independent of their Hodge gain and independent of how often their orientation is reversed. A source with a nontrivial odd-order finite quotient cannot reach a simply connected endpoint through these operations. In particular, reversing the controlled smooth-del-Pezzo arrows does not generally repair the fundamental-group obstruction to a smooth Fano anticanonical endpoint.

The bounded fibred class is not assumed simply connected. For that class, the conclusion is that a reachable endpoint must have the same pro-odd group and odd-primary first homology, not that every source is excluded. Singular exceptional surfaces, general type-III contractions, and more general canonical singularities are outside this invariance theorem and may change the conclusion.

## Remaining global deformation image

The preceding results concern actual families and actual transitions. They do not force a global deformation image to meet a local smoothing component.

For a simply connected primitive rank-one source with primitive polarization, the new fundamental-group and divisibility obstructions may both vanish. The inherited negative-cone criteria still require either appropriate obstruction vanishings or a proved dimension inequality for the actual weighted Kuranishi equations. Their finite weight cutoff does not itself provide a nonzero common zero, and a nonzero tangent class does not supply one. The earlier [negative-weight semiregularity calculation](../../calabi-yau-threefold-hodge-bounds/work/negative-weight-semiregularity-gap.md) already explains why ordinary proper BTT cannot fill this step on the punctured cone.

Likewise, smoothability theorems for a specified primitive divisorial contraction begin with the exceptional divisor and contraction already present. A rank-one source has no such contraction, so an inverse route must first produce an actual singular member of its deformation family with an appropriate projective crepant resolution. Neither the accepted MMP nor the local smoothing classification supplies that singular member.

The outstanding task remains an actual non-isotrivial production mechanism for the residual source, or a direct Hodge estimate there. The new cone theorem makes unrestricted projective cone smoothing a substantially constrained candidate; the $H^3(\mathcal O)$ proposition closes the canonical contraction–smoothing version of the universal bundle construction; and the pro-odd invariant identifies topology that the presently controlled inverse transitions cannot alter. No universal completion claim is made.
