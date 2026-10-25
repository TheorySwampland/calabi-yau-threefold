# Endpoint theta moving-gonality annihilator

Date: 2026-10-25. Status: a new global constraint on suitably selected actual normal classes, pending separate mathematical review. A gonality map chosen from a dominating relative family deforms with every double-hyperplane curve motion. Its two normal obstruction classes therefore annihilate an additional multiplication image. This produces a smaller quotient than the original multiplication defect, but no bound on the dimension of that quotient is proved here.

Subsequent endpoint conclusion: the [Petri quadratic closure](endpoint-theta-petri-quadratic-closure.md) excludes the remaining actual bands by $h^0(2E)\ge119$ and $h^0(2E)\le9$. The [quadratic-hull closure](endpoint-theta-quadratic-hull-closure.md), using the [double-pencil section bound](endpoint-theta-double-pencil-section-bound.md), supplies an independent exclusion. Together with the [final-band reduction](endpoint-theta-final-gonality-band.md) and [full theta-family closure](endpoint-theta-rank-six-closure.md), these close the established nonfibred minimum-selector endpoint, pending review. They do not establish a universal dimension bound for $Q_{\mathrm{mov}}$; the relative-pencil selection in this note remains part of its annihilator statement.

## Result

Work in the established free birational minimum-selector endpoint on a smooth strict Calabi–Yau threefold $X$. Let $C$ be a sufficiently general smooth double-hyperplane section and write

$$
A=H|_C,\qquad K_C=2A,\qquad
E=\phi^*\mathcal O_{\mathbf P^1}(1),\qquad k=\deg E.
\tag{1}
$$

The gonality map $\phi:C\to\mathbf P^1$ can be selected at a general point of an irreducible component of relative degree-$k$ maps dominating the family of such curves. This selection is part of the statement; no assertion about every special gonality pencil is needed.

Let $F$ be the fixed divisor of $|A-E|$ and put

$$
P=E+F,\qquad M=A-P,\qquad T=H^0(M).
\tag{2}
$$

The [extra-net exclusion](endpoint-theta-extra-net-double-cover-exclusion.md#result) gives $h^0(P)=2$ for every gonality pencil in this endpoint.

Let $\eta_1,\eta_2\in H^1(2P-A)$ be the two actual normal classes from the [normal-Gaussian factorization](endpoint-theta-normal-gaussian-factorization.md). Then

$$
\boxed{a\eta_i=0\text{ in }H^1(2P)
\quad\text{for every }a\in H^0(A),\quad i=1,2.}
\tag{3}
$$

In addition to the existing multiplication map, define

$$
\begin{aligned}
\mu_P &:H^0(M)\otimes H^0(A+M)\longrightarrow H^0(A+2M),\\
\nu_P &:H^0(A)\otimes H^0(2M)\longrightarrow H^0(A+2M),\\
Q_{\mathrm{mov}}&=
\frac{H^0(A+2M)}{\operatorname{im}\mu_P+\operatorname{im}\nu_P}.
\end{aligned}
\tag{4}
$$

The two actual normal classes belong to

$$
\boxed{\eta_1,\eta_2\in Q_{\mathrm{mov}}^*.}
\tag{5}
$$

Thus a bound $\dim Q_{\mathrm{mov}}\le1$ would imply dependence of the actual normal classes and close the full theta family by the [conditional Hodge-closure argument](endpoint-theta-boundary-multiplication-defect.md#conditional-hodge-closure). Such a bound remains unproved.

## Selecting a pencil that moves with the curve

Let $B$ be the nonempty open subset of $\operatorname{Gr}(2,H^0(X,H))$ parametrizing smooth double-hyperplane curves in the required smooth locus. Its universal curve is a smooth projective family over $B$. Work on an irreducible component of $B$; in the present Grassmannian setup $B$ is irreducible.

Let $k$ be the gonality of its geometric generic fibre. A degree-$k$ map of that fibre to $\mathbf P^1$ is defined over a finite extension of the function field and spreads out after a generically finite base change. Equivalently, the relative parameter space of degree-$k$ maps has an irreducible component $D$ dominating $B$. One can construct this finite-type parameter space as the open locus of graphs in the relative Hilbert scheme of the universal curve times $\mathbf P^1$; the degree fixes the graph's Hilbert polynomial.

For each smaller positive degree, the corresponding parameter space has no component dominating $B$. There are only finitely many smaller degrees. Removing their image closures makes the gonality of every remaining curve equal to $k$. Thus the selected maps are actual gonality maps on a dense open family, rather than higher-degree pencils.

Replace $D$ by its reduced structure and then by a nonempty smooth open subset. Generic smoothness in characteristic zero makes the differential of $D\to B$ surjective at a general point. For the standard generic-smoothness statement, see [Vakil, *Foundations of Algebraic Geometry*, Classes 51–52, §3.3](https://math.stanford.edu/~vakil/0506-216/216class5152.pdf#page=8). Consequently every first-order deformation of the selected curve inside $B$ lifts to a first-order deformation of the pair $(C,\phi)$.

This argument does not require $D\to B$ to be finite or the gonality pencil to be unique. Target automorphisms cause no problem: using maps to the fixed $\mathbf P^1$ retains those directions in $D$.

## All normal sections occur as curve motions

Choose defining hyperplanes $\ell_1,\ell_2$ for $C$. The complete-intersection normal bundle is

$$
N_{C/X}=A\oplus A.
\tag{6}
$$

The restriction map identifies

$$
H^0(X,H)/\langle\ell_1,\ell_2\rangle\simeq H^0(C,A).
$$

This is the established restriction isomorphism for the endpoint double-hyperplane curve. It can also be read from its Koszul sequence, using the standard Calabi–Yau vanishing for $H$.

The Grassmannian tangent space is therefore

$$
T_{B,[C]}
\simeq\operatorname{Hom}\!\left(
\langle\ell_1,\ell_2\rangle,
H^0(X,H)/\langle\ell_1,\ell_2\rangle\right)
\simeq H^0(A)^{\oplus2}.
\tag{7}
$$

Under the chosen normal basis, perturbing the two equations by sections restricting to $a_1,a_2$ realizes the normal displacement $(a_1,a_2)$. Thus the dominating relative family supplies first-order deformations of $\phi$ along every element of $H^0(N_{C/X})$.

## The obstruction calculation

Before the fixed-divisor modification, let

$$
\eta_i^E\in H^1(2E-A)
\tag{8}
$$

be the obstruction classes of the gonality map in the two linear normal directions. In the notation of the Gaussian note, these are $\rho_E\kappa_i$, where $\kappa_i$ are the conormal extension classes and $\rho_E=f\,dg-g\,df$.

The obstruction to deforming $\phi$ along a global normal displacement $(a_1,a_2)$ is

$$
a_1\eta_1^E+a_2\eta_2^E\in H^1(\phi^*T_{\mathbf P^1})=H^1(2E).
\tag{9}
$$

One can verify (9) on a local cover of $C$. Choose first-order retractions of the displaced curve onto $C$. Differences of the retractions form the Kodaira–Spencer cocycle obtained by multiplying the two normal conormal cocycles by $a_1,a_2$. Applying $d\phi$ to that cocycle is the obstruction to gluing the local extensions of $\phi$, giving exactly (9).

Every displacement in (7) has an extension of the map by the dominating-family selection. Hence (9) is zero for all $a_1,a_2$. Taking one component at a time gives

$$
H^0(A)\eta_i^E=0\quad\text{in }H^1(2E).
\tag{10}
$$

The fixed-divisor modification is $\eta_i=\sigma_F^2\eta_i^E$. Multiplication by $\sigma_F^2$ carries (10) to (3). No assumption that the divisor $F$ extends to a fixed divisor on the threefold is used.

## The extra multiplication image

Serre duality identifies the transpose of

$$
H^1(2P-A)\longrightarrow
H^0(A)^*\otimes H^1(2P)
$$

with

$$
H^0(A)\otimes H^0(K_C-2P)
\longrightarrow H^0(K_C+A-2P).
\tag{11}
$$

Since $K_C=2A$ and $A=M+P$, this is precisely $\nu_P$ in (4). Thus (3) says that both normal classes annihilate $\operatorname{im}\nu_P$.

The [boundary multiplication theorem](endpoint-theta-boundary-multiplication-defect.md#the-full-theta-scroll-syzygy) already places them in $(\operatorname{coker}\mu_P)^*$. They therefore annihilate the sum of the two images, proving (5).

This condition comes from the actual moving linear-section family on $X$. The [formal Calabi–Yau normal realization](endpoint-theta-formal-calabi-yau-normal-realization.md) and the [two-parameter curve-bundle realization](endpoint-theta-second-order-plucker-limit.md) do not supply the dominating relative family used in (9)–(10).

## What the new condition can detect

Only sections of $2M$ not generated by products of sections of $M$ can add a condition. If

$$
\operatorname{Sym}^2H^0(M)\longrightarrow H^0(2M)
\quad\text{is surjective},
\tag{12}
$$

then every generator $a(t_1t_2)$ of $\operatorname{im}\nu_P$ is also $t_1(at_2)\in\operatorname{im}\mu_P$. Consequently

$$
\operatorname{im}\nu_P\subseteq\operatorname{im}\mu_P,
\qquad Q_{\mathrm{mov}}=\operatorname{coker}\mu_P
\quad\text{under (12).}
\tag{13}
$$

In that case moving gonality gives no additional first-order annihilator. No quadratic-normality assumption is made here.

There is also an exact module description of the remaining issue. Use the complete section module $N=\bigoplus_{j\ge0}H^0(P+jM)$ and a basepoint-free pencil $\langle u,v\rangle\subset H^0(M)$ as in the [Artinian multiplication calculation](endpoint-theta-artinian-multiplication-obstruction.md). Put

$$
R_M=\bigoplus_{j\ge0}H^0(jM),\qquad
\overline R=R_M/(u,v)R_M,\qquad
\overline N=N/(u,v)N,\qquad
U=H^0(M)/\langle u,v\rangle.
\tag{14}
$$

The balanced pairing identifies $(\operatorname{coker}\mu_P)^*$ with the degree-one elements killed by $U$. Including $\nu_P$ gives the smaller space

$$
\boxed{
Q_{\mathrm{mov}}^*
\simeq
\{z\in\overline N_1:
Uz=0\text{ and }\overline R_2z=0\}.
}
\tag{15}
$$

Indeed, modulo $\mu_P$, the extra products are exactly $\overline R_2\overline N_1\subset\overline N_3$. Balance for multiplication by a degree-two section identifies their annihilator with the second condition in (15). Products already in $\operatorname{Sym}^2U$ kill every $z$ with $Uz=0$, recovering (13).

At the two-dimensional middle-piece boundary, the original degree-one socle has dimension $\kappa=b-n\ge120$. The new target is the kernel of the action of the additional degree-two ring generators on that space. Neither an upper bound of one for this kernel nor rank at most one for the two actual classes inside it is proved here.

## Conditional full-family consequence

If the selected pencil satisfies $\dim Q_{\mathrm{mov}}\le1$, (5) makes the two actual normal classes dependent. Since $h^0(P)=2$, the boundary theorem then makes every member of a general fixed-section theta star have rank at most six. The normal classes and (4) are independent of that fixed section, so the same holds on a dense set of first sections. Closedness of the rank-at-most-six locus extends the conclusion to all lifted determinants. The [full theta-family closure](endpoint-theta-rank-six-closure.md#result) applies.

The moving-gonality condition therefore supplies a new global restriction and a precise multiplication target. It does not establish the required quotient bound or the dependence of the actual normal classes, and it yields no unconditional Hodge or volume bound.

When $F=\varepsilon=0$, the [moving-socle identification](endpoint-theta-moving-socle-identification.md) further identifies the kernel in (15) with the intersection of the residual degree-one socle and the degree-one socle of the actual theta section ring modulo $\langle uf,ug,vf,vg\rangle$. That reformulation retains the selected relative pencil and makes no separate dimension or rank claim.
