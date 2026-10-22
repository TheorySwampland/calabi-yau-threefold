# A fibration from a unipotent birational symmetry

Date: 2026-10-22. Status: new deduction using the accepted numerical-semiampleness input and the rational closed-movable realization theorem of this unit, pending independent review. No Picard-rank bound, Chern-degree bound or cone conjecture is assumed. No isolated example is constructed.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Suppose a birational self-map $f$ acts with infinite order on the numerical divisor lattice and that all eigenvalues of this action have absolute value one. Then a smooth projective Calabi–Yau model obtained from $X$ by finitely many flops admits a proper fibration over a curve or surface.

More concretely, a positive power $g=f^r$ has nontrivial unipotent action

$$
T=g^*=I+N\quad\text{on }\Lambda=N^1(X)_{\mathbf Z}.
$$

If $k$ is maximal with $N^k\ne0$, choose an integral ample divisor $H$ with $N^kH\ne0$. Then

$$
\boxed{L=N^kH\in\Lambda\setminus\{0\},\qquad
L\in\overline{\operatorname{Mov}}^1(X),\qquad
\operatorname{vol}_X(L)=0.}
\tag{1}
$$

Thus the symmetry produces the rational movable class required by the earlier criterion. Initial effectivity and a higher nef certificate are unnecessary. The resulting fibration can be taken equivariant, as a rational fibration on $X$, for a positive power of $f$.

In particular, the Hodge numbers of the entire subclass in this theorem are uniformly bounded by the known fibred bound and birational invariance. The theorem does not assert the existence of such a symmetry from infinitely many small contraction walls.

## Birational action and volume

A birational map between smooth projective Calabi–Yau threefolds is a composition of projective flops and is an isomorphism in codimension one; the source and precise smooth-model statement are recorded in [bounded-birational-cy-model.md](bounded-birational-cy-model.md#smoothness-of-the-required-representative). Strict transform therefore gives an integral automorphism of $\Lambda$. It preserves the closed movable cone and all complete section spaces of corresponding Cartier divisors, hence their volumes. These facts are also used in [movable-volume-saturation.md](movable-volume-saturation.md).

For a self-map, strict transform is functorial on this divisor space, so $(g^m)^*=T^m$. Thus

$$
T^mH\in\overline{\operatorname{Mov}}^1(X),\qquad
\operatorname{vol}_X(T^mH)=H^3
\quad(m\in\mathbf Z).
\tag{2}
$$

The ordinary cubic on the fixed $X$ need not be preserved by a birational self-map. The proof below deliberately uses the birationally invariant volume instead of replacing it by that cubic away from the nef cone.

## The integral leading term

Because $T$ is an integral unipotent matrix, $N=T-I$ is integral and nilpotent. The proper rational subspace $\ker N^k$ cannot contain the ample cone, so the integral ample $H$ in the result exists. The binomial expansion gives

$$
T^mH=\sum_{j=0}^{k}\binom mjN^jH,
\qquad
\frac{T^mH}{m^k}\longrightarrow\frac{L}{k!}.
\tag{3}
$$

Closedness of the movable cone proves that $L$ is closed movable. It is integral and nonzero by construction. Volume is homogeneous of degree three and continuous on the pseudoeffective cone, including its boundary. Using (2),

$$
\operatorname{vol}_X\left(\frac{L}{k!}\right)
=\lim_{m\to\infty}\operatorname{vol}_X\left(\frac{T^mH}{m^k}\right)
=\lim_{m\to\infty}\frac{H^3}{m^{3k}}=0.
\tag{4}
$$

The continuity input is the one already recorded in [movable-zero-cube-nefness.md](movable-zero-cube-nefness.md#volume-dominates-the-cubic-on-the-closed-movable-cone), citing [Lazarsfeld–Mustaţă, Remark 4.13](https://arxiv.org/pdf/0805.4559#page=32). This proves (1).

There is a useful consistency restriction: $k$ is even. Applying (3) to negative iterates gives $(-1)^kL/k!$ in the same closed movable cone. That cone is pointed, so odd $k$ would put both $L$ and $-L$ in it. Hence $k\ge2$ is even. No bound on $k$ independent of the divisor rank is claimed.

## Nef realization and the fibration

Apply [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) to the integral class $L$. There is a finite sequence of smooth projective flops

$$
X\dashrightarrow X'
$$

such that the strict transform $L'$ is nef; the number of strictly $L$-negative primitive steps is at most $\lfloor c_2(X)L/2\rfloor$. This is a class-dependent bound, not an additional assumption.

The accepted 2026-10-03 numerical-semiampleness theorem, at commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`, applies to $(X',0)$. Since $H^1(X',\mathcal O_{X'})=0$, numerical semiampleness upgrades to actual semiampleness after taking a multiple, as recorded in [accepted-semiampleness-branch-closure.md](accepted-semiampleness-branch-closure.md). The divisor $L'$ is nonzero and its volume is zero by (4) and flop invariance. Its semiample map, followed by Stein factorization, consequently has base dimension one or two.

This proves the theorem. The known uniform Hodge bound for fibred threefolds applies to $X'$, and flops preserve the Hodge numbers; see [geometric-reduction.md](geometric-reduction.md#fibration-reduction) for the precise saturation statement and the Engel–Filipazzi–Greer–Mauri–Svaldi source. No effective numerical value of that bound is needed.

Finally, $TL=L$. After clearing the finite numerically trivial torsion in the Picard group, a multiple of $L$ is invariant up to linear equivalence under $g$. The induced graded automorphism of its finitely generated section ring acts on the normalized semiample base. Thus the rational fibration on $X$ is preserved by $g$; conjugating to $X'$ makes the fibration a morphism, without asserting that the conjugated birational self-map is regular.

## From spectral radius one to a unipotent power

Suppose $f^*$ has spectral radius one. Its eigenvalues are algebraic integers, all their algebraic conjugates occur among roots of its integral characteristic polynomial, and the determinant is $\pm1$. Hence all eigenvalues have absolute value one. Kronecker's theorem makes them roots of unity, so a positive power is unipotent.

If the original numerical action has infinite order, this power is nontrivial and (1) applies. This gives the exact group-theoretic consequence

$$
\boxed{
X\text{ has no fibred smooth Calabi–Yau birational model}
\Longrightarrow
\text{every infinite-order numerical birational action has spectral radius }>1.}
\tag{5}
$$

The formulation in terms of numerical action can also be replaced by infinite order of the self-map. Indeed, the kernel of

$$
\operatorname{Bir}(X)\longrightarrow\operatorname{GL}(\Lambda)
$$

is finite. To see this, choose an ample Cartier divisor $H$. Every map in the kernel has pullback numerically equivalent to $H$. Since the numerically trivial Picard subgroup is finite, one common multiple $mH$ is preserved up to linear equivalence by the entire kernel. Make $mH$ very ample. Equality of section spaces under the codimension-one isomorphism realizes every kernel element by a projective linear automorphism of this embedding, so it is regular. The polarized automorphism group is finite: its Lie algebra is

$$
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0,
$$

and it is an algebraic group of finite type. Thus an infinite-order self-map cannot have finite-order numerical action. Consequently every infinite-order birational self-map of spectral radius one belongs to the fibred branch covered by the theorem.

## A restriction from the shape of the Chern-null face

Put

$$
Z_X=\operatorname{Nef}(X)\cap c_2(X)^\perp.
$$

**Corollary.** If $X$ itself has no proper algebraic fibration and $\dim\operatorname{span}Z_X\le1$, then $\operatorname{Aut}(X)$ is finite.

For a regular automorphism with spectral radius greater than one, the cone Perron–Frobenius theorem gives a nonzero nef eigenclass $\alpha_+$ with eigenvalue $\lambda>1$. Its inverse has spectral radius $\mu>1$ as well, since the integral action has determinant $\pm1$, and gives a nef eigenclass $\alpha_-$ with inverse eigenvalue $\mu$. The two classes are not proportional. Regular automorphisms preserve $c_2(X)$, so both classes lie in $Z_X$. This contradicts its assumed dimension. The use of nef eigenvectors and Chern invariance is the standard one appearing, for example, in [Lazić–Oguiso–Peternell, Proposition 2.4 and Proposition 3.1](https://arxiv.org/pdf/1310.8151#page=3); only the cone linear algebra, not that paper's rank-three classification, is used here.

A regular automorphism of infinite order and spectral radius one instead gives the leading term (3) directly in the nef cone. Accepted semiampleness then gives a proper fibration on $X$ itself, again a contradiction. Thus all numerical automorphism actions have finite order. A torsion subgroup of $\operatorname{GL}(\Lambda)$ is finite: reduction modulo three is injective on it because the level-three congruence subgroup has no nontrivial torsion. This elementary form of Serre's lemma is stated in [Szendrői, Lemma 2.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf#page=4). Together with the finite kernel above, this proves the corollary.

For this face-shape sector, [Szendrői, Corollary 4.5](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf#page=10) further implies that, on the fixed $X$, only finitely many integral ample classes have cube at most any prescribed constant. Therefore **every** sequence of distinct integral ample classes on that fixed model has cubes tending to infinity, even if their Chern degrees are fixed. This upgrades the particular ample-translate recurrence in [integral-movable-chern-selection.md](integral-movable-chern-selection.md) to arbitrary ample sequences in the present sector. It does not assert finiteness for nonnef movable classes or for varying threefolds.

The follow-up [chern-null-face-singular-quadric.md](chern-null-face-singular-quadric.md) constrains this face when **all its classes are nonbig**: a span of dimension $d\ge2$ forces a singular quadric of dimension $d-2$ in the actual intersection cubic. In the nonfibred class, the rational Chern hyperplane also gives $d\le\rho-2$ for $\rho\ge2$, with $d=0$ at rank one. Hence the residual with $\rho\le3$ has finite regular automorphism group; infinite regular automorphism group in that rank range lies in the fibred or classified big-Chern-null bounded branch.

## Remaining geometric production

The theorem supplies an actual integral nonbig movable divisor whenever an infinite unipotent numerical birational symmetry is present. The result requires no bound on $c_2(X)L$, because exact nonbigness already leads to the uniformly bounded fibred class.

[wilson-affine-pair-fibration.md](wilson-affine-pair-fibration.md) extends this production mechanism: an actual big-Wilson root pair with cross-intersection product four gives an explicit integral nonbig movable divisor on the central model, while an infinite small Wilson group gives an integral nef zero-cube divisor on a very general deformation, including its positive-entropy case. Both branches have uniformly bounded Hodge numbers through fibred saturation. High Picard rank has not been shown to force either hypothesis.

What remains unproved is that high Picard rank or infinitely many small walls supplies such a symmetry, or any other polynomially growing integral orbit whose leading term can be used in (3). Wall accumulation by itself is not a birational self-map, and infinitely many marked flop chambers need not include repeated isomorphism classes. Even when a birational self-map exists, a positive spectral radius can produce irrational leading eigenvectors instead of the integral nilpotent leading term used here.

Thus the residual group action has a sharper form: its infinite-order elements must have spectral radius greater than one, and a nonfibred model with at most one Chern-null nef direction has finite regular automorphism group. These conclusions neither bound Picard rank nor settle the independent bounded-rank deformation-dimension problem.
