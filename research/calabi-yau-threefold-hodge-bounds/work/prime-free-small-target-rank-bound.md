# A small target of Cartier Picard rank at most thirteen

Date: 2026-10-27. Status: an application of the classical Wilson and Heath-Brown–Wilson contraction theorem, with an independent weaker arithmetic derivation retained below. The rank-thirteen conclusion is not a new improvement of their theorem. This note makes its actual common small target and exact relative-rank consequence explicit at a prime-free canonical endpoint. It does not assert that the target is smoothable or that its singularities have bounded complexity.

## Result

Let $Y$ be a normal projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$, admitting a projective crepant morphism $h:X\to Y$ from a smooth strict projective Calabi–Yau threefold. Assume that every nonzero effective real divisor on $Y$ is big. The fixed-endpoint theorem does not require a nonfibred hypothesis or the accepted numerical-semiampleness input.

Then there is a projective birational contraction with connected fibres

$$
\boxed{g:Y\longrightarrow Z,\qquad \rho(Z)\le13,}
\tag{1}
$$

where $Z$ is normal, projective and canonical, $K_Z\sim0$, and $g$ is small. In particular

$$
\boxed{\rho(Y/Z)=\rho(Y)-\rho(Z)\ge\rho(Y)-13.}
\tag{2}
$$

The target is not assumed $\mathbf Q$-factorial. If $g$ is nontrivial, it cannot be $\mathbf Q$-factorial because its source is $\mathbf Q$-factorial and $g$ is small. No terminalization is performed.

The hypotheses supply $h:X\to Y$; this note does not construct a prime-free endpoint. Let $e$ be the number of exceptional primes of this supplied $h$. Since both $X$ and $Y$ are $\mathbf Q$-factorial, $\rho(Y)=\rho(X)-e$. The composite gives an actual projective crepant contraction

$$
X\xrightarrow{h}Y\xrightarrow{g}Z,
\qquad \rho(Z)\le13,
\tag{3}
$$

with precisely the same $e$ exceptional primes as $h$ and with the additional small rank in (2). For the endpoint furnished by the [maximal-nonbig-support construction](nonbig-support-terminal-reduction.md), $e=p(X)$. Its production uses the accepted terminating MMP for an effective nonbig klt boundary, log abundance and smooth crepant lifting; it does not use a prime Chern floor or arbitrary rational-boundary realization. Thus the many small directions required by the slice theorem can indeed be collected into one projective target on that prime-free canonical endpoint.

## The minimal Cartier-rank target

Consider all projective birational contractions from this fixed $Y$ to normal projective targets, including the identity. Choose

$$
g:Y\longrightarrow Z
\tag{4}
$$

for which $\rho(Z)$ is minimal. This is an actual morphism: the set of possible positive integer ranks is nonempty and has a minimum. No infinite limiting process or choice of a finite set of marked models is involved.

Every contraction in this collection is small. Indeed, if a prime $E\subset Y$ were contracted, normality of the target would give

$$
H^0(Y,\mathcal O_Y(mE))=\mathbf C
\quad(m\ge0).
\tag{5}
$$

A rational function allowed poles only along an exceptional prime is regular outside a codimension-at-least-two set downstairs, and extends across that set. Properness makes it constant. Hence $E$ would not be big, contrary to the hypothesis.

As $g$ is small, a compatible rational volume form has zero Weil divisor on $Z$. Thus $K_Z\sim0$ is Cartier and $K_Y=g^*K_Z$. Discrepancy comparison on a common resolution shows that $Z$ is canonical. In particular it is klt, and $X\to Z$ is a smooth projective crepant source.

There is also exact transport of the prime condition through this possibly non-$\mathbf Q$-factorial target. For every prime $F\subset Z$, let $E\subset Y$ be its strict transform. The codimension-one identification and normality give

$$
H^0(Z,\mathcal O_Z(mF))=H^0(Y,\mathcal O_Y(mE))
\quad(m\ge0).
\tag{6}
$$

Here the left side is the reflexive Weil sheaf; no Cartier assertion about $F$ is made. Its section growth is big because $E$ is big. Consequently a further projective birational contraction of $Z$ cannot contract a prime either: (5) would contradict (6).

Minimality of $\rho(Z)$ excludes every nontrivial projective birational contraction $\varphi:Z\to W$, even before using this last prime observation. Such a morphism has a contracted curve, since a finite birational morphism to normal $W$ is an isomorphism. Pullback $N^1(W)\to N^1(Z)$ is injective, and its image is annihilated by that curve; an ample class on $Z$ is not. Hence

$$
\rho(W)<\rho(Z),
$$

while $\varphi\circ g$ belongs to the original collection, a contradiction. This argument uses Cartier numerical divisor spaces and does not require factoriality of either target.

## The classical rank bound

The relevant precursor already allows non-$\mathbf Q$-factorial canonical targets. [Wilson, *Calabi–Yau manifolds with large Picard number*, Invent. Math. 98 (1989), p. 140, Main Theorem](https://gdz.sub.uni-goettingen.de/content/PPN356556735_0098/1000/0/00000146.jpg), gives a target of rank at most nineteen. His [p. 142 definition and Theorem 1.1](https://gdz.sub.uni-goettingen.de/content/PPN356556735_0098/1000/0/00000148.jpg) apply to a projective canonical Gorenstein model with a smooth strict crepant source, define the descended Chern functional by

$$
c_{2,Z}(D)=c_2(X)\cdot(g\circ h)^*D,
\qquad D\in N^1(Z),
$$

and explicitly allow non-$\mathbf Q$-factorial targets. [Heath-Brown–Wilson, *Calabi–Yau threefolds with $\rho>13$*, Math. Ann. 294 (1992), p. 49, Theorem and Remark (2)](https://gdz.sub.uni-goettingen.de/content/PPN235181684_0294/1000/0/00000055.jpg), improves the threshold: if $\rho(Z)>13$ and $c_{2,Z}$ is nonzero, such a model has a further projective birational contraction. This contradicts the minimality just proved.

If $c_{2,Z}=0$, choose ample Cartier $A$ on $Z$. Its pullback to $X$ is big and nef with zero Chern pairing, and its section-ring contraction is exactly $X\to Z$. The birational $c_2$-contraction structure theorem makes $Z$ a finite quotient $A_0/G$ of an abelian threefold. The nontrivial case is [Oguiso–Sakurai, Theorem 3.4](https://arxiv.org/pdf/math/9909175#page=26), restated without any reliance on the completeness of the old finite classification in [Gleißner–Kotonski, introduction, p. 1](https://arxiv.org/pdf/2204.01414#page=1); the isomorphism case is the Type A characterization in Oguiso–Sakurai's introduction. Finite pullback injects Cartier numerical divisor spaces, so

$$
\rho(Z)\le\rho(A_0)\le h^{1,1}(A_0)=9.
$$

Both cases prove (1). In particular, no prime Chern floor, rational pseudoeffective-boundary realization, or semiampleness conjecture is needed for this rank bound.

## The entire nef boundary is nonbig

Let $B\in\operatorname{Nef}(Z)\setminus\operatorname{Amp}(Z)$ be a real big class. The big-boundary lemma in [the slice theorem](small-ray-cubic-slice-codimension.md#a-big-nef-boundary-detects-an-actual-ray) applies to any normal projective klt $K$-trivial variety, without a $\mathbf Q$-factorial hypothesis. It supplies a projective primitive birational contraction of $Z$, contradicting minimality.

To spell out the required singular-model input, choose an effective rational Cartier divisor $E$ with $B-E$ ample, then a small rational $t>0$ so that $(Z,tE)$ is klt. A sufficiently small rational ample $A$ makes $B-tE-A$ ample. The finite cone decomposition for $(Z,tE)$ writes any nonzero $B$-null curve class as a sum of finitely many $(K_Z+tE)$-negative rays; its residual $(tE+A)$-nonnegative part must vanish because it has positive $B$-degree. Some actual ray is $B$-null. Its contraction is birational since an effective boundary cannot be negative on a covering family of contracted curves.

The primary theorem is [Fujino, *Non-vanishing theorem for log canonical pairs*, Theorem 1.4(ii)–(iii), final version 2009-12-01, p. 2](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2). Its hypotheses are a normal projective log canonical pair with rational boundary; it imposes no $\mathbf Q$-factoriality. The argument applies the theorem to $(Z,tE)$, not to the real divisor $B$ as a log boundary.

We have proved

$$
\boxed{\partial\operatorname{Nef}(Z)\setminus\{0\}
\subseteq\{D:D^3=0\}.}
\tag{7}
$$

## An independent rank-eighteen derivation

For comparison, the following argument gives the weaker bound eighteen under the additional hypothesis that the smooth source has no fibration and using accepted numerical semiampleness. It is retained to record the direct link between the real nef boundary and cubic approximation. It does not improve the classical rank-thirteen theorem above.

Put $r=\rho(Z)$, choose an ample Cartier class $H$, and let $F(D)=D^3$ on $N^1(Z)_{\mathbf R}$. The Cartier Hodge-index form $HD_1D_2$ has signature $(1,r-1)$, also for normal singular $Z$. The surface-section proof is given in [the slice theorem](small-ray-cubic-slice-codimension.md#hodge-index-on-the-canonical-endpoint): integral surfaces through an arbitrary curve, followed by normalization and resolution, show that the null space on $H^2D=0$ is zero. This proof uses Cartier divisors and does not use $\mathbf Q$-factoriality.

The Hessian of $F$ at $H$ is therefore nondegenerate, so $F$ is nonconical. If $r\ge19$, it is geometrically reduced. The boundary of the full-dimensional pointed nef cone has a nonzero convex hypersurface patch of dimension $r-1$. By (7) this patch is contained in $F=0$, whereas the singular locus of the reduced cubic has real dimension at most $r-2$. Hence some point of the boundary patch is a smooth real zero of $F$.

Near that point the patch is relatively open in the cubic hypersurface. As detailed in the slice theorem, the derivative in the ample direction is positive there; the implicit function theorem identifies the cubic graph with the convex boundary graph. The primary arithmetic input, [Swarbrick Jones, *Weak approximation for cubic hypersurfaces of large dimension*, Theorem A, p. 1355](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf#page=4), gives rational points dense near this smooth real zero if $F$ is geometrically integral. In the reducible case, the nondegenerate Hessian forces the quadratic factor to have rank at least $r-2$; the Meyer and rational-parametrization argument recorded in [high-rank cubic approximation](high-rank-cubic-boundary.md#arithmetic-input) gives the same real density. Thus

$$
0\ne D\in\operatorname{Nef}(Z)\cap N^1(Z)_{\mathbf Q},
\qquad D^3=0.
\tag{8}
$$

Pull back to smooth $X$. The nonzero rational class $(g\circ h)^*D$ is nef with cube zero. Accepted numerical semiampleness and $H^1(X,\mathcal O_X)=0$ make a positive integral multiple semiample, as in [the accepted branch closure](accepted-semiampleness-branch-closure.md#exact-source-and-conversion). Its Stein morphism is a proper fibration over a curve or surface. This contradicts the additional nonfibred hypothesis. Therefore $r\le18$, the advertised independent weaker bound.

## Relative rank and the exceptional face

The relative-rank equality in (2) can be justified directly in the singular-target setting. Let $A_Y$ and $A_Z$ be ample Cartier divisors. Birationality gives an effective divisor

$$
G\sim m g^*A_Z-A_Y
$$

for sufficiently large $m$. For small rational $\epsilon>0$, $(Y,\epsilon G)$ is klt, and $K_Y+\epsilon G$ is strictly negative on every $g$-contracted curve. The contracted cone is the exposed face cut out by $g^*A_Z$. Fujino's Theorem 1.4(iv) therefore descends every Cartier divisor numerically trivial on this face. Over $\mathbf Q$, its common annihilator is exactly $g^*N^1(Z)_{\mathbf Q}$, giving (2). The face is rational polyhedral because the negative cone theorem applies relatively.

Thus the contraction in (1) has an actual relative curve space of dimension at least $\rho(Y)-13$. In the prime-free setting, all its exceptional loci have dimension at most one. It is not merely a statement about the span of unrelated rays.

## Scope of the new reduction

The same classical argument works for every normal projective canonical $K$-trivial threefold admitting a smooth strict projective crepant source, without the prime assumption and without $\mathbf Q$-factoriality. Minimize Cartier rank among its projective birational contractions, including the identity. The descended volume form and the smooth crepant source make every target canonical and $K$-trivial, even when a contraction is divisorial. The preceding Chern dichotomy then gives a target of rank at most thirteen. In particular this recovers the classical direct-source theorem for every smooth strict projective Calabi–Yau threefold, with no fibration alternative required. The prime-free hypothesis is what makes (1) small and preserves the exceptional-prime count in (3).

The case $c_{2,Z}=0$ also controls the topology of the actual smooth source. If $X\to Z$ is nontrivial, [Gleißner–Kotonski, Theorem 1.1 and its following paragraph](https://arxiv.org/pdf/2204.01414#page=2), gives eight quotient targets with rigid crepant resolutions. Their source Hodge pairs are $(24,0)$, $(36,0)$, $(12,0)$ or $(4,0)$, according to the four possible group types; the Picard calculations are also in [Oguiso–Sakurai, Theorem 3.4](https://arxiv.org/pdf/math/9909175#page=26). If the composite is an isomorphism, its Type A source has pair $(2,2)$ or $(3,3)$ by their Theorem 0.1. Consequently

$$
\boxed{c_{2,Z}=0\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le36.}
\tag{9}
$$

This is a classical classification consequence for the actual composite contraction. The unresolved relative-topology branch therefore has $c_{2,Z}\ne0$.

If $Y=X$ is already smooth and has no nonbig prime, (1) is an actual small contraction from a smooth source of relative rank at least $\rho(X)-13$. Its target is then terminal Gorenstein and has isolated cDV singularities. Additional established saturation can be applied only within its stated scope; no nodality or smoothability follows just from the present construction.

For a singular canonical $Y$, its small target $Z$ can retain the nonterminal singular locus already present on $Y$. The composite from $X$ then has both the old exceptional primes and the new relative small directions. An arbitrary small smoothing theorem for smooth sources does not apply to $Y\to Z$ without further work.

Even a nodal common target need not be smoothable: its exceptional curve classes can be independent. A smoothable nodal target may have large circuits and Hodge loss. Neither issue is solved by (1)–(2). What is established is common-target production with a bounded Cartier Picard rank; bounding its singularities and attachments, or producing a controlled transition from it, remains the next geometric task.
