# Nef-big locally trivial weight cutoff

Date: 2026-10-23. Status: new deduction from the nef HN annihilator, the minimum-selector divisor degree floor, and extension of reflexive differentials; pending separate mathematical review. It gives an explicit cutoff for the locally trivial sheaf-cohomology part on the ample model, including a model with a singular curve. For the actual minimum with $V\ge137$ and $c\le2V+24$, the cutoff is uniformly $m\ge7$. General nef-big polarizations can retain a local point-supported tail; the actual minimum with at least three sections has no such tail.

## Result

Let $X$ be a smooth complex projective threefold with $K_X\simeq\mathcal O_X$, and let $H$ be a nef and big integral divisor. Put

$$
V=H^3\in\mathbf Z_{>0},\qquad c=c_2(X)H\in\mathbf Z_{\ge0}.
$$

Let $f:X\to Y$ be its birational semiample contraction. The divisor itself descends:

$$
H=f^*A,\qquad A\text{ an ample Cartier divisor on }Y.
\tag{1}
$$

The target is canonical Gorenstein with $K_Y\simeq\mathcal O_Y$, and $f$ is crepant. For every integer $m\ge2$ satisfying

$$
\boxed{c<m-\frac1V,}
\tag{2}
$$

one has

$$
\boxed{H^1\!\left(Y,T_Y\otimes\mathcal O_Y(-mA)\right)=0.}
\tag{3}
$$

Here $T_Y=\mathcal Hom(\Omega_Y^1,\mathcal O_Y)$ is the reflexive tangent sheaf. The conclusion concerns this sheaf-cohomology group, the locally trivial term in deformation theory with the indicated twist. It does not identify the entire cotangent-complex deformation group of a singular polarized cone with that term.

A uniform numerical form of (2) is

$$
\begin{array}{ll}
m\ge c+2,&\text{for every }V\ge1;\\
m\ge\max\{2,c+1\},&\text{if }V>1.
\end{array}
\tag{4}
$$

There is no isolated-singularity, minimum-selector, very-ampleness, or Picard-rank hypothesis in (3). If $f$ has no exceptional prime divisor, the same range gives the stronger statement

$$
\boxed{H^1(X,T_X(-mH))=0.}
\tag{5}
$$

In particular (5) applies to an ample $H$ and to a small ample-model contraction. For an ample selector admitting the earlier very ample curve argument, its much smaller cutoff remains preferable.

For the actual minimum selector in the strict nonfibred smooth-birational setting, $V\ge137$ and $c\le2V+24$ give (3) uniformly for every $m\ge7$. Every class in the smooth-source group is then supported on an exceptional divisor; if $f$ has no exceptional prime divisor, the whole group vanishes. The degree argument proving this refinement appears below. Independently, at least three sections exclude every point-contracted divisor, so the entire smooth-source negative group vanishes eventually, with no uniform onset yet asserted.

## Cartier descent and tangent pushforward

The base-point-free theorem makes $nH$ globally generated for every sufficiently large integer $n$. The adjacent-power argument in [nef-big fourfold extension](nef-big-fourfold-extension.md#semiampleness-and-cartier-descent) applies directly to the present threefold: the morphisms associated to $nH$ and $(n+1)H$ are constant on connected $f$-fibres, so they descend to line bundles $A_n,A_{n+1}$ on $Y$. Their ratio descends $H$. Since some positive multiple descends to an ample bundle, that ratio is ample. Thus (1) has no Veronese index or residue-class ambiguity.

A nowhere-vanishing volume form on $X$ has zero divisor on the normal target. It therefore trivializes the Cartier canonical divisor of $Y$. Pullback has zero divisor on $X$, so $f$ is crepant; discrepancies on a resolution dominating $X$ show that $Y$ is canonical. This is the same canonical-model argument as in [nef-big fourfold extension](nef-big-fourfold-extension.md#canonical-section-and-ambient-gorenstein-property).

The extension theorem for klt singularities gives

$$
f_*\Omega_X^2=\Omega_Y^{[2]}.
\tag{6}
$$

This is [Greb–Kebekus–Kovács–Peternell, *Differential Forms on Log Canonical Spaces*, Theorem 1.4](https://arxiv.org/abs/1003.2913), or its general extension theorem with empty non-klt locus. It applies to any resolution; a common log resolution reduces the statement to the log-resolution formulation. Contraction with the compatible volume forms identifies $T_X$ with $\Omega_X^2$ and $T_Y$ with $\Omega_Y^{[2]}$. Hence

$$
\boxed{f_*T_X=T_Y.}
\tag{7}
$$

The identification uses reflexive differentials on $Y$. Replacing them by ordinary Kähler differentials along the singular curve would be unjustified.

## The integer degree forces exceptional support

Suppose $0\ne\xi\in H^1(X,T_X(-mH))$ and (2) holds. The identity

$$
\frac{m^2V}{4}-\left(m-\frac1V\right)
=\frac{(mV-2)^2}{4V}\ge0
\tag{8}
$$

shows that $c<m^2V/4$. The [nef-big annihilator theorem](nef-big-negative-tangent-annihilator.md#result) therefore supplies a nonzero effective $D$ with $d\xi=0$ and

$$
e=H^2D\in\mathbf Z_{\ge0},\qquad
e<\frac{mV}{2},\qquad
c\ge me-\frac{e^2}{V}.
\tag{9}
$$

The function $u\mapsto mu-u^2/V$ is strictly increasing on $[0,mV/2)$. If $e\ge1$, then $mV/2>1$ and (9) gives

$$
c\ge m-\frac1V,
$$

contrary to (2). In the endpoint $mV/2=1$, the strict inequality in (9) already gives $e<1$. Thus in every case

$$
\boxed{H^2D=0.}
\tag{10}
$$

Every prime component of $D$ is $f$-exceptional: for a prime $E$, the projection formula gives $H^2E=A^2f_*E$, which is positive exactly when $f(E)$ is a divisor. Multiplication by $d$ is invertible away from $D$, so

$$
\xi|_{X\setminus D}=0.
\tag{11}
$$

This proves that every negative tangent class in the range (2) is supported on an exceptional divisor. If there is no exceptional prime divisor, $D$ cannot exist, proving (5). The argument permits small exceptional curves in that case.

## Removal of the locally trivial part

Choose a closed subset $Z\subset Y$ of codimension at least two such that $f$ is an isomorphism over $U=Y\setminus Z$ and $Z$ contains the images of all exceptional divisors. The low-degree Leray sequence, (1), and (7) give an injection

$$
H^1(Y,T_Y(-mA))\lhook\joinrel\longrightarrow H^1(X,T_X(-mH)).
\tag{12}
$$

For a reflexive coherent sheaf $G$ on a normal variety and a subset of codimension at least two, the depth condition gives $\mathcal H_Z^0(G)=\mathcal H_Z^1(G)=0$. The local-to-global sequence consequently gives

$$
H_Z^1(Y,G)=0,\qquad
H^1(Y,G)\lhook\joinrel\longrightarrow H^1(U,G|_U).
\tag{13}
$$

Apply this to $G=T_Y(-mA)$, which remains reflexive. Any nonzero class in the source of (12) would have a nonzero image $\xi$. By (10)–(11), that image restricts to zero on $f^{-1}(U)\simeq U$. Naturality of restriction in Leray says that the original class restricts to zero in the right group of (13), contradicting injectivity. This proves (3).

One can phrase the conclusion as follows: beyond (2), none of the surviving negative tangent classes is supplied by the locally trivial sheaf-cohomology term on the ample model. This is stronger than eventual Serre vanishing because it supplies the explicit numerical cutoff (4) and remains valid along a singular curve.

## The actual minimum gives a uniform cutoff

Suppose now that $H$ represents the actual minimum positive integral movable volume in the strict nonfibred smooth-birational setting. Write

$$
r=h^0(X,H)=\frac{2V+c}{12},\qquad
\delta=r-3=\frac{2V+c-36}{12}.
\tag{14}
$$

The [minimum-selector positive prime degree theorem](minimum-selector-positive-prime-degree.md) proves that every prime $E$ of positive $H^2$-degree satisfies

$$
\boxed{H^2E\ge\delta.}
\tag{15}
$$

Its argument does not require $H$ to be free: $h^0(H-E)\le1$ by minimality, and on a resolution of $E$ the nef and big restriction $L$ has $h^0(L)\ge r-1$ and $h^0(L)\le L^2+2$. The latter elementary surface estimate handles both a surface image and a pencil after resolving the linear system. Thus (15) applies to the general nef-big actual selector.

Assume $V\ge137$ and $0\le c\le2V+24$. These imply

$$
0<\delta\le\frac V3-1<V,
\qquad c<\frac{49V}{4}.
\tag{16}
$$

Suppose that a weight $m\ge7$ class has a determinant divisor of positive degree $e$. At least one component has positive degree, so (15) gives $e\ge\delta$. Since $e<mV/2$, monotonicity in (9) would force

$$
c\ge me-\frac{e^2}{V}
\ge7\delta-\frac{\delta^2}{V}.
\tag{17}
$$

For fixed $V$, the difference $7\delta-\delta^2/V-c$ is strictly decreasing as a function of $c$ throughout (16): its derivative is $-5/12-\delta/(6V)$. Its minimum therefore occurs at $c=2V+24$, where $\delta=V/3-1$, and equals

$$
7\delta-\frac{\delta^2}{V}-c
\ge\frac{2V}{9}-\frac{91}{3}-\frac1V>0
\qquad(V\ge137).
\tag{18}
$$

This contradicts (17). Therefore the annihilator is wholly exceptional for every $m\ge7$. Applying the same restriction-injectivity argument proves

$$
\boxed{
V\ge137,\quad c\le2V+24
\quad\Longrightarrow\quad
H^1(Y,T_Y(-mA))=0\quad(m\ge7).
}
\tag{19}
$$

Using the full quadratic inequality is relevant: the coarser inequality $(m-1)e<c$ gives a cutoff $m\ge8$ in the high-volume regime. Equation (18) removes that extra weight. The estimate alone does not eliminate weight $-6$ throughout $c\le2V+24$: at the limiting ratio $c/V=2$, one has $\delta/V\to1/3$ and $6\delta/V-(\delta/V)^2\to17/9<2$.

## Remaining local term

Serre duality and positive-twist Leray identify the eventual full tail as

$$
H^1(X,T_X(-mH))^*
\simeq H^0\!\left(Y,R^2f_*\Omega_X^1\otimes\mathcal O_Y(mA)\right)
\qquad(m\gg0).
\tag{20}
$$

The sheaf $R^2f_*\Omega_X^1$ has finite support at images of surface fibres. Its eventual contribution is therefore a constant dimension, not a growing Hilbert polynomial. The precise result, including a singular curve and non-SNC exceptional fibres, is proved in [nef-big negative-weight local tail](nef-big-negative-weight-local-tail.md): it is a reduced skyscraper with local dimension equal to the sum of the resolution irregularities of the original exceptional surface components mapped to that point. In general this sheaf need not vanish even when $Y$ is rational and $f$ is crepant.

For the actual minimum, the [exceptional-image and fibre-dimension theorem](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension) removes the point term when $r\ge3$. If $f(E)$ were a point for a prime $E$, then $H|_E\simeq\mathcal O_E$ and restriction would give $h^0(H-E)\ge r-1\ge2$, contradicting the minimum's all-effective-divisor section exclusion. Thus all fibres have dimension at most one and

$$
\boxed{
R^2f_*\Omega_X^1=0,\qquad
H^1(X,T_X(-mH))=0\quad(m\gg0).
}
\tag{21}
$$

Riemann–Roch shows $r\le2\Rightarrow V\le12$, so (21) applies to every actual minimum with $V\ge13$. The exact local-tail theorem is useful for general nef-big polarizations, but (21) requires no classification or bound for exceptional surface irregularity.

Equation (20) is asymptotic. Neither (2) nor the uniform cutoff (19) by itself establishes (20) at that same threshold, bounds the dimensions of the remaining finitely many negative weights, or replaces the local sheaf by the singularity smoothing sheaf $\mathcal T_Y^1$. Those are separate assertions.

For the actual minimum selector in the range of (19), the locally trivial negative term is confined to weights $-1,\ldots,-6$, and the high-weight problem is supported on divisors mapped to curves. Equation (21) shows that this remaining problem occupies only finitely many weights on each fixed model. A uniform cutoff for that curve-supported part and bounds for the surviving groups remain open. These conclusions do not complete a Fano extension or an absolute Hodge-number bound.

## Whole-group follow-up

The [uniform negative-weight theorem](nef-big-negative-weight-uniform-vanishing.md) closes the curve-supported remainder on a general representative with exceptional resolution irregularity at most one: under $V\ge137$ and $c\le2V+24$, the entire $H^1(X,T_X(-mH))$ vanishes for $m\ge7$. The [period-general choice](generic-period-orthogonality-and-semismall-genus.md) supplies the stronger irregularity-zero condition. The actual HN quotient, together with the exact semismall direct image, excludes a class confined to point torsion. Singular-target local deformation remains separate; the [conic discriminant calculation](a1-discriminant-negative-weight-local-term.md) describes one such residual term without asserting global lifting.
