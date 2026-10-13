# Tangent stability at a canonical boundary

Date: 2026-10-14. Status: deduction from holonomy and determinant positivity, with a residual application; pending independent review.

## Result

Let $Y$ be a normal projective $\mathbf Q$-factorial canonical threefold with

$$
K_Y\equiv0,\qquad\widetilde q(Y)=0.
$$

Let $\alpha$ lie in the interior of the dual cone to the pseudoeffective divisor cone, equivalently the interior of the movable curve cone. Then for every $m\ge1$,

$$
\boxed{\operatorname{Sym}^{[m]}\mathcal T_Y
\text{ and }
\operatorname{Sym}^{[m]}\Omega_Y^{[1]}
\text{ are }\alpha\text{-stable of slope zero}.}
\tag{1}
$$

Here reflexive symmetric power means the double dual of the usual symmetric power, and

$$
\mu_\alpha(\mathcal F)=\frac{c_1(\mathcal F)\alpha}{\operatorname{rk}\mathcal F}.
$$

In particular, let $D$ be nef with $D^2H>0$ for an ample Cartier divisor $H$, and assume that no prime divisor $E$ has $D|_E\equiv0$. The [boundary movable-class criterion](canonical-boundary-movable-class.md) gives $DH\in\operatorname{int}\overline{\operatorname{Mov}}_1(Y)$, so (1) applies to $\alpha=DH$.

The Chern-null equality is not used in this conclusion. Neither are the nonsemiampleness of $D$ nor the finiteness of $\pi_1(Y_{\mathrm{reg}})$, once $\widetilde q(Y)=0$ is known.

## Holonomy input

[Greb–Guenancia–Kebekus, Proposition 7.9](https://msp.org/gt/2019/23-4/gt-v23-n4-p08-s.pdf#page=38) decomposes the tangent sheaf after a quasi-étale cover into an abelian part and strongly stable factors of ranks $n_i\ge3$ with holonomy $\mathrm{SU}(n_i)$, or even ranks $2m_j\ge2$ with holonomy $\mathrm{Sp}(m_j)$. Zero augmented irregularity removes the abelian part. Dimension three leaves exactly one rank-three factor. Thus the restricted holonomy on $Y_{\mathrm{reg}}$ is $\mathrm{SU}(3)$ in its standard representation.

Their [Theorem 8.1](https://msp.org/gt/2019/23-4/gt-v23-n4-p08-s.pdf#page=39) makes reflexive tensor sheaves polystable, with parallel stable summands. Since each symmetric power of the standard $\mathrm{SU}(3)$ representation is irreducible, the sheaves in (1) are stable for every ample polarization. Their first Chern classes are numerically zero. We next extend that stability to $\alpha$ by controlling the determinants of arbitrary subsheaves.

## Determinant positivity

Set $\mathcal E_m=\operatorname{Sym}^{[m]}\mathcal T_Y$, and let

$$
0\ne\mathcal F\subsetneq\mathcal E_m
$$

be a saturated subsheaf of rank strictly smaller than $\operatorname{rk}\mathcal E_m$. There is a torsion-free quotient of $(\Omega_Y^{[1]})^{[\otimes m]}$ that agrees with $\mathcal F^*$ in codimension one. Indeed, on the locus where the sheaves are locally free, dualize the inclusion of $\mathcal F$ and compose the resulting map with the surjection from the tensor power to the symmetric power. Saturation ensures surjectivity at every codimension-one point.

Choose a smooth projective resolution $g:W\to Y$. It is non-uniruled: $q(Y)=0$ makes every numerically trivial Cartier line bundle torsion, so $K_Y\sim_{\mathbf Q}0$; canonical discrepancies then give an effective multiple of $K_W$. In the residual application, one can simply take the already supplied smooth Calabi–Yau source. The corresponding generic kernel extends to a saturated coherent subsheaf of $(\Omega_W^1)^{\otimes m}$; write $\mathcal Q$ for its torsion-free quotient. Over the locus where $g$ is an isomorphism, $\mathcal Q$ and $\mathcal F^*$ agree in codimension one. Consequently

$$
g_*c_1(\mathcal Q)=-c_1(\mathcal F)
\tag{2}
$$

as divisor classes downstairs: any discrepancy is supported on $g$-exceptional divisors.

[Campana–Peternell, Theorem 0.1](https://www.numdam.org/article/BSMF_2011__139_1_41_0.pdf#page=3) says that the determinant of every torsion-free quotient of a tensor power of the cotangent bundle of a non-uniruled smooth projective variety is pseudoeffective. Apply it to $\mathcal Q$. Pushforward preserves the pseudoeffective cone of divisor classes here, giving

$$
\boxed{-c_1(\mathcal F)\in\overline{\operatorname{Eff}}^{\,1}(Y).}
\tag{3}
$$

For completeness, the numerical pushforward used in (3) is well defined because $Y$ is $\mathbf Q$-factorial: a numerically trivial divisor upstairs pushes to a divisor whose intersection with every pair of ample Cartier divisors downstairs vanishes, hence to a numerically trivial divisor. Pushforward is then continuous and takes effective divisors to effective divisors. The last numerical criterion is [Greb–Kebekus–Peternell, Lemma 4.1](https://arxiv.org/pdf/1110.5250#page=7).

Ample stability from the previous section also gives

$$
c_1(\mathcal F)H^2<0.
$$

Thus the pseudoeffective class in (3) is nonzero. Strict positivity of $\alpha$ on every nonzero pseudoeffective class yields $c_1(\mathcal F)\alpha<0$, proving stability of $\mathcal E_m$. Dual stability proves the assertion for $\operatorname{Sym}^{[m]}\Omega_Y^{[1]}$.

## Quantitative form

In the prime-free boundary setting, the cone criterion supplies a constant $\varepsilon>0$, depending on $Y,D,H$, such that

$$
DH\,B\ge\varepsilon H^2B
\qquad\text{for every }B\in\overline{\operatorname{Eff}}^{\,1}(Y).
$$

For the subsheaves above this gives

$$
\mu_{DH}(\mathcal F)
\le\varepsilon\mu_{H^2}(\mathcal F)<0.
\tag{4}
$$

If $D$ and $H$ are Cartier, the intersection $c_1(\mathcal F)DH$ is an integer even when the determinant is merely a rank-one reflexive sheaf: it is the intersection of an integral Weil divisor with two Cartier divisors. Therefore

$$
\mu_{DH}(\mathcal F)\le-\frac1{\operatorname{rk}\mathcal F}.
\tag{5}
$$

For a rational Cartier $D$, the same conclusion applies after clearing its denominator. These constants supply strict slope separation on the fixed model; they are not uniform bounds across the research class.

## Residual consequence and limit

The [augmented-irregularity argument](canonical-augmented-irregularity.md) forces $\widetilde q(Y)=0$ for the residual nonsemiample divisor. Thus its tangent and reflexive cotangent sheaves, and all their reflexive symmetric powers, satisfy (1) for $\alpha=DH$. In particular, the tangent sheaf has no proper saturated subsheaf of zero $DH$-slope. A proposed flat foliation with numerically trivial determinant would contradict this fact.

There is a separate established restriction: [Gachet, Theorem 1.2](https://arxiv.org/pdf/2009.10044v2#page=2) says that pseudoeffectivity of either $\mathcal T_Y$ or $\Omega_Y^{[1]}$ would force positive augmented irregularity. Hence both are non-pseudoeffective in the residual sector. Pseudoeffectivity here is Gachet's sheaf notion, not the determinant positivity in (3).

No flatness conclusion follows here from an additional equality $\widehat c_2(\mathcal T_Y)D=0$. Known flatness criteria use an ample divisor in the Chern-class test. In particular, [Iwai–Matsumura–Müller, Proposition 2.10 and Corollary 2.11](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/plms.70104) retain ample Chern-testing classes even when a nef divisor appears in a slope hypothesis. Moreover, the original equality $c_2(X)g^*D=0$ is a statement upstairs and must not silently be replaced by an orbifold equality downstairs.

This note establishes the boundary stability restriction. It does not prove semiampleness, a fibration, or a bound for the residual singular-curve genera or Hodge numbers.
