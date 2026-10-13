# Minimal model program for a nef-null support

Date: 2026-10-14. Status: new deduction, pending independent review. The construction applies to any finite collection of prime divisors numerically trivial for a nef class. It requires neither a paired-prime configuration nor a del Pezzo star, and uses no smoothing.

## Result

Let $Y$ be a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$, admitting a smooth projective crepant resolution $h:Z\to Y$. Let $D\in N^1(Y)_{\mathbf R}$ be a nonzero nef nonbig real numerical class. Choose distinct prime divisors $E_1,\ldots,E_p$ with

$$
D|_{E_i}\equiv0,
\qquad E=\sum_{i=1}^pE_i.
\tag{1}
$$

**Dichotomy theorem.** There is a finite sequence of actual projective divisorial contractions and small flops

$$
Y=Y_0\dashrightarrow Y_1\dashrightarrow\cdots\dashrightarrow Y_N
\tag{2}
$$

through $\mathbf Q$-factorial canonical threefolds with trivial canonical class, with compatible smooth projective crepant resolutions, for which exactly one of the following descriptions holds:

* The surviving transform $E_N$ is nonzero, effective, nef and nonbig. A smooth projective model birational to $Y$ then admits a proper algebraic fibration.
* The surviving transform is zero. Every selected prime has been removed by a divisorial contraction, and
  $$
  \rho(Y_N)=\rho(Y)-p.
  \tag{3}
  $$

Throughout (2), $D$ descends or transforms to a nonzero nef nonbig class $D_j$. It restricts numerically to zero on every surviving selected prime. Every small step is $D_j$-trivial; every divisorial step contracts exactly one selected prime. Moreover,

$$
\boxed{D_N^3=D^3=0,\qquad
\operatorname{rank}q_{D_N}=\operatorname{rank}q_D,}
\tag{4}
$$

where $q_D(A,B)=DAB$. If $d$ selected primes were contracted, then

$$
\operatorname{nullity}q_{D_N}
=\operatorname{nullity}q_D-d.
\tag{5}
$$

Writing $h_j:Z_j\to Y_j$ for the compatible smooth resolutions, the Chern pairing on these resolutions is constant:

$$
\boxed{c_2(Z_j)h_j^*D_j=c_2(Z)h^*D.}
\tag{6}
$$

No initial Chern-null assumption is needed. When that pairing is zero, it remains zero. Equation (6) concerns the smooth resolutions and does not identify different notions of a second Chern class on a singular model.

If the birational class contains no smooth projective model admitting a proper fibration, the first alternative is impossible. Thus all $p$ selected primes can be removed, with the exact rank drop (3). The Picard numbers in (3)–(5) are those of the reduced canonical models.

## Actual negative contraction

Choose a sufficiently small positive rational $\epsilon$ so that $(Y,\epsilon E)$ is klt. This is possible because $Y$ is canonical and $E$ is an effective $\mathbf Q$-Cartier divisor. Run the $(K_Y+\epsilon E)$-minimal model program. The klt cone and contraction theorem supplies an actual projective extremal contraction whenever $E$ is not nef; this is a boundary-negative contraction, not a contraction inferred only from an abstract numerical ray. See [Fujino, Theorem 1.4](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2) for the cone, contraction and line-bundle descent statements.

Let $R$ be a negative ray. Since

$$
ER<0,
$$

some selected prime has $E_iR<0$. Every irreducible curve in $R$ is therefore contained in $E_i$: an effective $\mathbf Q$-Cartier divisor has nonnegative intersection with a curve not contained in its support. By (1),

$$
DR=0.
\tag{7}
$$

A contraction of fibre type cannot occur. A general positive-dimensional fibre has a curve through a point outside the proper divisor $\operatorname{Supp}E$. Its intersection with $E$ is nonnegative, contradicting negativity of $E$ on the contracted extremal ray.

If the contraction is divisorial, its exceptional prime is covered by curves of $R$. All these curves lie in a selected $E_i$ with $E_iR<0$, so the exceptional prime equals that $E_i$. Exactly one selected prime is removed; the other selected primes have distinct prime images. The target is $\mathbf Q$-factorial by the divisorial klt MMP. Pushing forward the compatible zero canonical divisor shows that its canonical class is trivial and the morphism is crepant. Its target is consequently canonical, and the Picard number drops by one.

If the contraction is small, its flop exists on the canonical $\mathbf Q$-factorial model by [Kollár, *Flops*, Theorem 6.2, printed p. 31](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=17). It is the log flip directed by the surviving effective divisor $E_j$. It preserves $\mathbf Q$-factoriality and canonicity and is crepant for the boundary-free canonical class. Every surviving selected prime has a strict transform.

## Preservation of the null restriction

For a divisorial step $a:Y_j\to Y_{j+1}$, equation (7) and numerical descent give

$$
D_j=a^*D_{j+1},
$$

where $D_{j+1}$ is nef. If $E_i$ survives, $E_i\to E_i'$ is surjective. Every curve in $E_i'$ is dominated by a curve in $E_i$, after an ample cut if needed, so the projection formula gives

$$
D_{j+1}|_{E_i'}\equiv0.
\tag{8}
$$

For a small step, write its diagram as

$$
Y_j\xrightarrow{q}W\xleftarrow{q^+}Y_{j+1}.
$$

Again $D_j=q^*A$ for a nef real class $A$ on $W$; set $D_{j+1}=(q^+)^*A$. Let $E_i$ be a surviving prime and let $T_i=q(E_i)$. Since $q$ is small, $T_i$ is a surface and is also the image of its transformed prime under $q^+$. Numerical triviality of $D_j|_{E_i}$ descends to $A|_{T_i}$ by the same curve-lifting argument. Pulling back from $T_i$ proves (8) on the other side of the flop. Thus the restriction invariant survives even when the small locus passes through singular points or intersects several selected primes.

The pullback relations preserve nonzeroness, nefness and the cube. For a nef class, vanishing cube is equivalent to nonbigness here, so $D_j$ remains nonbig. Numerical descent works for real classes by the relative numerical exact sequence. For rational Cartier classes it is also realized by line bundles after clearing denominators, using the contraction theorem for the klt boundary above.

## Termination and the smooth resolution

There are at most $p$ divisorial steps. Between any two such steps, the small transformations are directed by the strict transforms of one fixed effective rational divisor on a $\mathbf Q$-factorial canonical threefold. Kollár's Theorem 6.2 terminates each such directed sequence. Therefore the whole program is finite and ends with $E_N$ nef, possibly zero. This does not assert termination of arbitrary undirected flop sequences.

At a divisorial step, compose the current smooth crepant resolution with the contraction. At a small step, [canonical-small-flop-lifting.md](canonical-small-flop-lifting.md) supplies a compatible smooth projective crepant resolution on the other side, obtained by finitely many smooth flops. That lifting theorem permits arbitrary centres and arbitrary exceptional surfaces. Thus a smooth resolution remains available through every step of (2), without replacing the reduced model by its resolution.

## Hessian and Chern transport

A divisorial step removes a prime $F$ with $D_j|_F\equiv0$. The target is $\mathbf Q$-factorial, so the [birational Hessian-rank formula](chern-null-hessian-transport.md#birational-rank-formula) says that this step preserves Hessian rank and removes exactly one radical direction.

A $D$-trivial small flop preserves the whole Hessian form on the canonically identified divisor spaces, even without a Chern assumption. To see this directly on the canonical models, use a common resolution of the small flop. The difference between pullbacks of corresponding divisor classes is supported over the finite set of points which is the image of the small exceptional locus in $W$. The common pullback of $A$ is numerically trivial on every exceptional prime over these points. Consequently every mixed triple-intersection correction containing that pullback vanishes. This proves Hessian-form invariance for the class descending from $W$. Together with the divisorial calculation, it gives (4)–(5).

For (6), the smooth cover is unchanged at a divisorial step, as is its pulled-back nef class. At a small step, all the smooth flops used in the lifting theorem are over the same $W$ and are trivial for the pulled-back class. Their Chern pairing is preserved by the Euler-polynomial argument in [canonical-small-flop-lifting.md](canonical-small-flop-lifting.md#chern-null-divisor-transport). It applies to rational classes by Cartier descent and smooth Riemann–Roch, and then to real numerical classes by linearity. This proves (6).

## The nonzero terminal support

Suppose $E_N\ne0$. It is effective and nef. For an ample divisor $H$ on $Y_N$, the surviving restriction invariant gives

$$
D_NE_NH=0.
\tag{9}
$$

It cannot be big. Otherwise Kodaira's lemma gives $E_N\equiv\delta H+B$ with $\delta>0$ and $B$ effective, whence

$$
D_NE_NH=\delta D_NH^2+D_NBH>0,
$$

because $D_N$ is nonzero nef and $H$ is ample. This contradicts (9).

Pull back $E_N$ to the available smooth crepant resolution $Z_N$. Its pullback is a nonzero effective rational nef nonbig divisor. Threefold log abundance applied to a sufficiently small effective multiple makes it semiample. This is abundance for a nef log canonical divisor $K_{Z_N}+\delta h_N^*E_N$, not an assumption that arbitrary nef divisors are semiample. The precise input is [Keel–Matsuki–McKernan, Theorem 1.1](https://mathweb.ucsd.edu/~jmckerna/Papers/abu.pdf#page=1), with the [Matsuki correction](https://arxiv.org/pdf/math/0302360). The resulting morphism has image dimension one or two, and hence is a proper fibration of a smooth projective model birational to $Y$.

If instead $E_N=0$, no selected prime disappeared under a small map, and each divisorial step removed exactly one. There were therefore precisely $p$ divisorial steps, proving (3).

## Scope

The theorem removes the small-ray sign obstruction to running a program for a finite $D$-trivial effective support. In a birationally nonfibred class, the support must be contracted entirely. This gives an actual rank-decreasing reduction with preserved nef and Hessian data; it does not turn the original support into a nonzero nef divisor.

No finite polyhedral cone, classification of exceptional surfaces, common initial supporting face, smoothing, or initial Chern-null condition is assumed. There is no uniform bound here on the number of smooth flops needed to lift a step, and the reduced model need not retain a polyhedral cone. These issues are separate from the finite directed program and its exact divisorial rank accounting.
