# Surface fibration on the even-cover anti-divisor

Date: 2026-10-25. Status: new geometric consequence, pending separate mathematical review. Every prime component of the actual even-scroll cover's anti-invariant divisor has a resolution fibred by curves of polarization degree at most three. Neither freeness nor a minimum property on the cover is needed. If the carried polarization is free, the anti-invariant divisor cannot be a normal surface with canonical singularities: its crepant resolution would have a genus-two fibration contradicting its canonical volume. Worse singularities, nonnormality, and multiplicities remain possible in this argument.

## Result

Retain the construction in [even-scroll-cover-reduction.md](even-scroll-cover-reduction.md) and [even-cover-birational-polarization.md](even-cover-birational-polarization.md). Write $M=X^{\dagger}$ for the smooth strict Calabi–Yau cover, $L=H^{\dagger}$, and $\iota$ for its involution. Thus

\[
L^3=2V,\qquad V\ge730,\qquad
H^0(M,L)=H^0(M,L)^+\oplus\mathbf Cw,
\qquad \dim H^0(M,L)^+=r,
\tag{1}
\]

where $w$ is anti-invariant and the fixed locus of $\iota$ is the single curve $C^{\dagger}\simeq\mathbf P^1$. The complete system is birational, and every prime divisor $P\subset M$ satisfies

\[
L^2P\ge\delta:=r-3\ge\frac V3-4>9.
\tag{2}
\]

Let

\[
D=(w=0)=\sum_j m_jD_j\in|L|,
\qquad m_j\ge1,
\tag{3}
\]

be its prime decomposition. Then, for each $D_j$, there is a smooth projective resolution $\rho_j:S_j\to D_j$ and a surjective morphism with connected fibres

\[
p_j:S_j\longrightarrow B_j
\tag{4}
\]

to a smooth projective curve, whose general fibre $F_j$ satisfies

\[
\boxed{1\le(\rho_j^*L)F_j\le3.}
\tag{5}
\]

Furthermore,

\[
\boxed{\sum_jm_j\le6.}
\tag{6}
\]

If $|L|$ is free, one has the additional conclusion

\[
\boxed{D\text{ is not a normal surface with canonical singularities}.}
\tag{7}
\]

In that free case, $D$ is among the divisorial nonnormality loci of the first image: its general points are identified with their distinct involution partners. Without freeness, the conclusion concerns the anti-invariant divisor itself and makes no conductor claim for the possibly nonfinite rational first map.

## Nonseparation forces a small curve

The complete system $|L|$ has no fixed divisor. Indeed, for a prime $P\subset M$, its finite image on the intermediate quotient is a prime whose strict transform on the original smooth source is distinct from the contracted divisor $E$. The original system $|H|$ is movable, so some source section does not vanish at the generic point of that strict transform. Its invariant pullback does not vanish at the generic point of $P$.

Let $\phi:M\dashrightarrow Z\subset\mathbf P^r$ be the rational map defined by $|L|$. In coordinates adapted to (1), the involution changes the sign of the last coordinate and fixes the other coordinates. Therefore, for a general point $p$ of any $D_j$, both $p$ and $\iota p$ lie in the map domain and

\[
\phi(p)=\phi(\iota p).
\tag{8}
\]

The invariant coordinates do not all vanish at such a point, since $w(p)=0$ and $p$ is not a base point. The points $p$ and $\iota p$ are distinct because the fixed locus has dimension one.

Use the same point-separation criterion and numerical margin as in the [birational-polarization proof](even-cover-birational-polarization.md#point-separation): [Fujita, Theorem 2.7](https://arxiv.org/pdf/alg-geom/9411001#page=5), with

\[
d_1=4,\qquad d_2=V/4,\qquad d_3=2V.
\tag{9}
\]

The surface condition holds everywhere by (2), and the volume condition holds by (1). Its two strict numerical inequalities hold for $V\ge730$. Consequently, if every integral curve through either of two distinct points has $L$-degree at least four, $|L|$ separates those points.

Apply the contrapositive to $p,\iota p$ in (8). Some integral curve through one of these points has $L$-degree at most three. Since $\iota^*L\simeq L$, applying $\iota$ when necessary gives such a curve through $p$ itself. At a general point of $D_j$ the curve has positive $L$-degree: the full-ring morphism of $L$ is small, so its exceptional curves do not cover a divisor. Thus every general point of $D_j$ lies on an integral curve of degree one, two, or three. Fujita's criterion is used in its nef form, as in the cited birationality proof; freeness is unnecessary.

## One family sweeps the component

The preceding curves can be placed in finitely many families without a minimum or freeness assumption on $L$. Use its normal ample model:

\[
M\xrightarrow{f^{\dagger}}T,
\qquad L=(f^{\dagger})^*A,
\tag{10}
\]

where $A$ is ample and $f^{\dagger}$ is small. The target $T$ has isolated terminal singularities. In particular, $f^{\dagger}$ is an isomorphism outside finitely many target points.

Choose a positive integer $k$ for which $kA$ is very ample. The image on $T$ of every positive-degree curve under consideration is an integral curve of $kA$-degree at most $3k$. Such curves lie in finitely many components of the projective Chow varieties of these bounded degrees. Passing to the integral-curve loci, taking graph closures of strict transforms over the isomorphism locus in (10), and stratifying the parameter spaces gives finitely many algebraic curve families on $M$. Their evaluation-image closures are closed subsets of $M$. This construction uses an ample divisor on $T$, so it also covers curves on an anti-divisor component that might occur in the support of a particular big-divisor decomposition on $M$.

None of these families covers $M$. Indeed, the [inherited covering-degree inequality](even-cover-birational-polarization.md#covering-curves-and-a-common-open-set) says that a covering family of $L$-degree $e$ would imply

\[
V\le27e^3\le729,
\tag{11}
\]

contradicting $V\ge730$. Therefore their evaluation-image closures are proper. Because finitely many of them contain all the general points of $D_j$, at least one is the surface $D_j$ itself. Its general curve is contained in $D_j$ and moves in a family covering that surface. Curves supported in the finitely many exceptional fibres of (10) have already been excluded and do not affect this argument.

## Hodge index makes the family a fibration

Take a smooth projective resolution $\rho:S\to D_j$ and put $N=\rho^*(L|_{D_j})$. This is nef and big, with

\[
N^2=L^2D_j\ge\delta>9.
\tag{12}
\]

After restricting the family obtained above to a connected dense parameter stratum, its strict transforms on $S$ are integral moving curves of one numerical class, denoted $F$. Their degree satisfies $1\le NF\le3$.

Two distinct general members have nonnegative intersection, so $F^2\ge0$. Hodge index gives

\[
0\le F^2\le\frac{(NF)^2}{N^2}
\le\frac9\delta<1.
\tag{13}
\]

The intersection number is integral, hence $F^2=0$. Distinct general members are therefore disjoint. They define a rational fibration of $S$ over the normalization of their one-dimensional parameter image; after resolving this rational map and taking Stein factorization, one obtains (4). General fibres are the strict transforms of the original integral curves, so resolving the map does not change their $L$-degree. This proves (5).

Finally, (2) and (3) give

\[
\delta\sum_jm_j\le\sum_jm_jL^2D_j=L^3=2V.
\]

Since $2V/(V/3-4)<7$ for $V>84$, equation (6) follows.

## A smooth anti-divisor contradicts freeness

Assume now that $|L|$ is free and that the divisor $D$ itself is smooth. Nef-big vanishing on the smooth strict Calabi–Yau $M$, together with Serre duality and the divisor exact sequences, gives

\[
h^0(\mathcal O_D)=1,\qquad h^1(\mathcal O_D)=0,
\qquad K_D=L|_D,\qquad h^0(K_D)=r,
\qquad K_D^2=2V.
\tag{14}
\]

Thus $D$ is connected and hence irreducible. Its canonical bundle is nef, big, and free. On the already smooth $D$, the moving curves constructed above have square zero and are pairwise disjoint. Their fibration therefore has no indeterminacy: two general fibres through an indeterminacy point would have positive intersection. Write this morphism as $p:D\to B$.

The general fibre $F$ is smooth by generic smoothness. Adjunction and (5) yield

\[
2g(F)-2=(K_D+F)F=K_DF\in\{1,2,3\}.
\]

Consequently $g(F)=2$ and $K_DF=2$. Connected fibres imply $H^1(B,\mathcal O_B)\hookrightarrow H^1(D,\mathcal O_D)=0$, so $B\simeq\mathbf P^1$.

The sheaf $\mathcal E=p_*K_D$ is torsion-free of rank two on $\mathbf P^1$, hence is a vector bundle and splits as

\[
\mathcal E\simeq\mathcal O_{\mathbf P^1}(a)\oplus
\mathcal O_{\mathbf P^1}(b).
\tag{15}
\]

Both $a$ and $b$ are nonnegative. Otherwise the restrictions of all global canonical sections to a general genus-two fibre would span at most a one-dimensional space. A nonzero canonical differential on that fibre has a zero divisor of degree two, contradicting freeness of $K_D$.

It follows that $\mathcal E$ is globally generated and that

\[
a+b=h^0(\mathcal E)-2=r-2.
\tag{16}
\]

The relative evaluation $p^*\mathcal E\to K_D$ is surjective: its image contains the evaluations of all global canonical sections, which generate $K_D$. In the quotient convention it defines a morphism

\[
j:D\longrightarrow\mathbf P_{\mathbf P^1}(\mathcal E),
\qquad K_D=j^*\mathcal O_{\mathbf P(\mathcal E)}(1).
\tag{17}
\]

On a general fibre, this is the canonical map of a genus-two curve, of degree two onto $\mathbf P^1$. Thus $j$ is dominant and generically finite of degree two. Projection formula and the projective-bundle intersection relation give

\[
2V=K_D^2=2\deg\mathcal E=2(r-2).
\tag{18}
\]

But the cover identity $r=V/3+c^{\dagger}/12-1$, with $c^{\dagger}\le36$, gives $r-2\le V/3$. Equation (18) is impossible. This proves the smooth case of (7).

## Canonical surface singularity

The same exclusion holds if $D$ is normal with canonical surface singularities, equivalently Du Val singularities. The divisor exact sequences still give $h^0(\mathcal O_D)=1$, so normality makes $D$ connected and irreducible. Let $\rho:S\to D$ be its minimal resolution. Du Val singularities are rational and this resolution is crepant; hence

\[
K_S=\rho^*K_D=\rho^*(L|_D),\qquad
h^1(\mathcal O_S)=0,\qquad h^0(K_S)=r,
\qquad K_S^2=2V.
\tag{19}
\]

In particular $K_S$ is nef, big, and free. Apply the moving-curve and Hodge-index argument on this minimal resolution itself. The curves of $K_S$-degree at most three have square zero and give a fibration on $S$, with no additional blowup needed. Adjunction makes its general fibre genus two, and $h^1(\mathcal O_S)=0$ makes its base $\mathbf P^1$. The rank-two pushforward and relative canonical morphism in (15)–(18), now on $S$, again give $K_S^2=2(r-2)$, contradicting (19) and $r-2\le V/3$. This proves (7) in full.

## Remaining scope

For anti-divisors with worse than canonical singularities, nonnormality, or multiplicities, the base curves $B_j$ and the genera of the fibres in (4) are not bounded by this argument. A small degree for a nef polarization does not by itself determine the genus of a curve on a resolution of such a component. The genus-two calculation used the smooth-divisor adjunction in (14) or its crepant pullback in (19), not merely the existence of a low-degree family.

The fibrations occur on the resolutions of the anti-divisor components. They have not been extended to a fibration of the threefold or to a smooth birational model of the original source. They therefore do not contradict the source's nonfibred hypothesis. The result confines every actual even-scroll cover to at most six weighted anti-divisor components carrying (4)–(5), and rules out a normal anti-divisor with canonical singularities when $|L|$ is free. It leaves the remaining singular anti-divisor cases and the needed negative cone tangent construction open.

The subsequent [conductor adjunction theorem](anti-divisor-conductor-genus-bound.md) removes the fibre-genus uncertainty: every component fibre has genus at most two, with explicit horizontal-boundary degree bounds, allowing nonnormal, noncanonical and multiple components. For an integral normal anti-divisor with free $L$, only rational or elliptic fibres over $\mathbf P^1$ remain. Independently, the [fixed-curve singularity theorem](even-cover-fixed-curve-singularity.md) removes freeness from the smooth anti-divisor exclusion and forces any normal canonical anti-divisor into a bielliptic genus-two configuration with $A_{2k}$ singularities on the fixed curve and a vertical fixed exceptional curve. Vertical singularity and branch configurations, threefold fibration extension, and the complete base locus remain unresolved.
