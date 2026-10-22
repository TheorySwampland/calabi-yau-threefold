# A hyperbolic Chern envelope and integral selection

Date: 2026-10-22. Status: new deductions from the accepted smooth movable termination and flop formulas, the existing Chern-envelope construction, and the rank-two hyperbolic volume profile. The unchanged inputs are used without a new audit. This note gives an obstruction on every member of an actual geometric class, not a new isolated example. It does not prove a uniform Hodge bound.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with Picard number two and infinite birational automorphism group. Write $\Gamma=N^1(X)_{\mathbf Z}$ modulo torsion and $\mathcal C=\overline{\operatorname{Mov}}^1(X)$. Choose a hyperbolic integral action $T$ with

$$
T\alpha=\lambda\alpha,\qquad T\beta=\lambda^{-1}\beta,
\qquad \lambda>1,\qquad
\mathcal C=\mathbf R_{\ge0}\alpha+\mathbf R_{\ge0}\beta.
\tag{1}
$$

Both boundary rays are irrational, and the interior is big. These are the class-wide facts in [Hoff–Stenger, Remark 2.2 and Theorem 2.4](https://arxiv.org/html/2111.13521v2#S2), already used in [volume-jet-small-chamber-bound.md](volume-jet-small-chamber-bound.md).

For a marked smooth flop model $X_j$, let $F_j(D)=D_j^3$ and $c_j(D)=c_2(X_j)D_j$. There is a positive, continuous, concave, homogeneous, piecewise-linear function on $\operatorname{int}\mathcal C$,

$$
\kappa(D)=\min_j c_j(D),
\tag{2}
$$

whose minimum is attained by every model on which $D$ is nef. It is invariant under $T$. Consequently

$$
\boxed{
\kappa(x\alpha+y\beta)
=\sqrt{xy}\,P_\kappa\!\left(\frac{\log(x/y)}{2\log\lambda}\right),
\qquad x,y>0,}
\tag{3}
$$

where $P_\kappa$ is positive, continuous and one-periodic. In particular, on this fixed birational class there are constants $0<a_X\le b_X<\infty$ with

$$
a_X\operatorname{vol}(D)^{1/3}
\le\min_j c_j(D)
\le b_X\operatorname{vol}(D)^{1/3}.
\tag{4}
$$

Thus changing the model, taking a birational orbit and approaching an irrational boundary cannot reduce the intrinsic Chern scale of a high-volume integral class. There are primitive integral ample classes $D_k$ on this same $X$ for which

$$
\min_{j,n\in\mathbf Z}c_j(T^nD_k)
=\kappa(D_k)\longrightarrow\infty.
\tag{5}
$$

Every such orbit nevertheless contains classes of strictly negative original cube. Therefore negative-cube production and bounded-Chern production are distinct requirements even in this actual geometric setting.

## The endpoint Chern value

The envelope in (2) was constructed for ordinary flops in [chern-movable-escape.md](chern-movable-escape.md#chern-function). The accepted general smooth flop formulas and termination result in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) give the same construction without the ordinary-node restriction.

The companion [chern-envelope-rational-fan.md](chern-envelope-rational-fan.md) extends the envelope to the full real closed movable cone and proves the exact equality $\kappa(D)=c_j(D)$ if and only if $D$ is nef on $X_j$. It also gives a finite cover by actual nef traces on every rational polyhedral subcone, including its nonbig real points. This local finite-cover statement is compatible with the irrational hyperbolic boundary behaviour studied here.

First take rational big movable $D$. Its nef endpoint exists. The endpoint Chern evaluation is independent of the endpoint: after clearing denominators, nef-big vanishing and Riemann–Roch give

$$
h^0(Y,mD_Y)=\frac{m^3\operatorname{vol}(D)}6+
\frac{m\,c_2(Y)D_Y}{12}.
\tag{6}
$$

Both the section space and the volume are unchanged by the marking. Hence all nef endpoints have the same linear Chern evaluation, denoted $\kappa(D)$.

Starting instead on any smooth model $X_j$, a $D$-negative program decreases the Chern pairing until it reaches that endpoint value. This proves $c_j(D)\ge\kappa(D)$, with equality on every nef model, and proves (2) on rational points. Local finiteness of the chamber decomposition in the big movable cone, together with the fact that the Chern jump vanishes on its flop wall, extends $\kappa$ continuously to real big movable classes. It is linear on each nef chamber, and (2) extends by continuity. An infimum of linear functions is concave. Composing markings with a birational self-map permutes the set of marked models, so $\kappa(TD)=\kappa(D)$.

Positivity needs a separate observation. Each $c_j$ is nonnegative on the entire common closed movable cone by the accepted Chern-descent argument. No $c_j$ can vanish identically in the present hyperbolic class. If it did, the accepted defect estimate would force

$$
\operatorname{vol}(D)=F_j(D)\qquad(D\in\mathcal C).
$$

The resulting nonzero binary cubic would be invariant under $T$. In eigen-coordinates its monomials have weights $\lambda^3,\lambda,\lambda^{-1},\lambda^{-3}$, none equal to one. Invariance would therefore force every coefficient to vanish, contradicting positive interior volume. A nonzero linear functional nonnegative on a full-dimensional cone is strictly positive in its interior. Since a nef model attains (2), this proves $\kappa(D)>0$ there. Moreover, each $c_j$ is rational, so its kernel cannot contain either irrational boundary ray; therefore $c_j(\alpha),c_j(\beta)>0$ as well.

## The periodic profile

Set

$$
P_\kappa(s)=\kappa(\lambda^s\alpha+\lambda^{-s}\beta).
$$

The $T$-invariance makes this function one-periodic. Its positivity and continuity give positive finite upper and lower bounds on a period. Homogeneity then proves (3). The volume profile already derived in [volume-jet-small-chamber-bound.md](volume-jet-small-chamber-bound.md#the-rank-two-boundary-profile) is

$$
\operatorname{vol}(x\alpha+y\beta)
=(xy)^{3/2}P_V\!\left(\frac{\log(x/y)}{2\log\lambda}\right),
\tag{7}
$$

with $P_V$ also positive, continuous and periodic. The ratio $P_\kappa/P_V^{1/3}$ has positive finite extrema, proving (4).

In particular, $\kappa$ extends continuously by zero to both movable boundary rays and satisfies

$$
\kappa(\alpha+t\beta)\asymp_X\sqrt t.
\tag{8}
$$

Every individual marked Chern functional is strictly positive at $\alpha$, whereas their envelope vanishes there. No finite set of marked Chern functionals realizes the envelope in a neighbourhood of that boundary point.

For comparison, the Chern value on the fixed original model has an exact elementary orbit formula. Write $a=c_0(\alpha)>0$, $b=c_0(\beta)>0$ and $D=x\alpha+y\beta$. Then

$$
c_0(T^nD)=ax\lambda^n+by\lambda^{-n}.
$$

Minimizing first over real $n$, then choosing a nearest integer, gives

$$
\boxed{
2\sqrt{abxy}\le\min_{n\in\mathbf Z}c_0(T^nD)
\le(\sqrt\lambda+\lambda^{-1/2})\sqrt{abxy}.}
\tag{9}
$$

Rescaling an orbit toward a boundary ray makes the displayed value small only by destroying the original integral scale. Primitivity is preserved by every integral unimodular $T^n$; it does not supply the missing rescaling.

## An integral quadratic height

The invariant $xy$ has an integral arithmetic normalization. In an integral basis, write

$$
T=\begin{pmatrix}p&q\\r&s\end{pmatrix}\in\operatorname{SL}_2(\mathbf Z).
$$

The nonzero integral quadratic form

$$
Q_0(u,v)=\det\bigl((u,v),T(u,v)\bigr)
=ru^2+(s-p)uv-qv^2
\tag{10}
$$

is $T$-invariant. Choose its sign positive on $\operatorname{int}\mathcal C$ and divide its coefficients by their greatest common divisor, obtaining a primitive integral form $Q$. Its discriminant is a positive nonsquare, and in eigen-coordinates $Q(x\alpha+y\beta)=\gamma xy$ for one $\gamma>0$.

For every nonzero integral closed movable class, irrationality of the boundary implies

$$
D\in\operatorname{int}\mathcal C,\qquad Q(D)\in\mathbf Z_{>0}.
$$

Equations (3) and (7) now give, with constants depending on $X$ and the normalization,

$$
\kappa(D)\asymp_X\sqrt{Q(D)},\qquad
\operatorname{vol}(D)\asymp_X Q(D)^{3/2}.
\tag{11}
$$

This yields a Northcott property modulo the hyperbolic action: for every finite $B$, there are only finitely many $T$-orbits of nonzero integral closed movable classes with $\kappa(D)\le B$. Indeed, that bound gives $xy\le C_XB^2$. Apply a power of $T$ so that $1\le x/y\le\lambda^2$. Both coordinates of this representative are then bounded, so lattice discreteness leaves finitely many representatives. No uniform bound on their number or on their smallest height over varying threefolds follows.

For an explicit primitive sequence within the fixed threefold, choose an integral basis $H,E$ with $H$ ample. The classes

$$
D_k=kH+E
\tag{12}
$$

are primitive and ample for all sufficiently large $k$. Therefore

$$
\kappa(D_k)=c_0(D_k)=k\,c_0(H)+c_0(E)\longrightarrow\infty,
\qquad
\operatorname{vol}(D_k)\sim k^3H^3.
\tag{13}
$$

Equation (2) and $T$-invariance prove (5). This is not the elementary obstruction from multiplying a fixed integral class: every $D_k$ is primitive.

## The cost of a nonpositive cube

There is an additional lower cost for imposing the desired sign condition. For integral big movable $D$ on any smooth model $X_j$, write the strictly negative flop correction with each multiplicity repeated as a list of positive integers $a_i$. The accepted smooth flop formulas give the exact identities

$$
M_j(D):=\frac{c_j(D)-\kappa(D)}2=\sum_i a_i\in\mathbf Z_{\ge0},
\qquad
\operatorname{vol}(D)-F_j(D)=\sum_i a_i^3\le M_j(D)^3.
\tag{14}
$$

Consequently

$$
\boxed{
F_j(D)\le0\ \Longrightarrow\
c_j(D)\ge\kappa(D)+2\left\lceil\operatorname{vol}(D)^{1/3}\right\rceil.}
\tag{15}
$$

The volume here is a positive integer because it is the cube of the integral nef transform on a smooth endpoint. The lower bound in (15) applies simultaneously to all marked models and to the entire birational orbit of $D$.

The sign constraint is nevertheless attainable on every orbit in the present rank-two class. Neither $\alpha$ nor $\beta$ can be nef on a smooth model. If, for example, $\alpha$ were nef on $X_j$ and $H$ were ample there, then $\alpha+tH$ would be nef and its volume would be a cubic polynomial in $t$. Formula (7) makes this volume comparable to $t^{3/2}$ as $t\downarrow0$, which no nonzero polynomial can satisfy. The accepted real volume-equality criterion therefore gives

$$
F_j(\alpha)<0,\qquad F_j(\beta)<0.
\tag{16}
$$

For fixed $D=x\alpha+y\beta$ in the interior,

$$
\lambda^{-3n}F_0(T^nD)\longrightarrow x^3F_0(\alpha)<0
\qquad(n\longrightarrow+\infty).
\tag{17}
$$

The analogous negative limit holds toward the other boundary. Thus both sufficiently distant tails of the orbit have negative original cube, while their original Chern values diverge by (9).

One can state the fixed-class consequence directly in the language of the selection problem. For nonzero integral $D\in\mathcal C$, define

$$
\mu(D)=\min\{c_j(D):F_j(D)\le0\}.
\tag{18}
$$

The set is nonempty by (17), applied to marked copies of $X$, and its nonnegative integral values have a minimum. There is a constant $K_X<\infty$ such that

$$
\kappa(D)+2\left\lceil\operatorname{vol}(D)^{1/3}\right\rceil
\le\mu(D)\le K_X\kappa(D).
\tag{19}
$$

For the upper bound, reduce $D$ by $T$ and positive real scaling to the compact set $xy=1$, $1\le x/y\le\lambda^2$. The convergence in (17) is uniform on that set, so one fixed sufficiently large power of $T$ gives negative cube throughout it. The Chern value after that power is bounded above there, while $\kappa$ has a positive minimum. Undoing the scaling and orbit reduction proves the claim. The power of $T$ and the ratio bound both depend on the fixed threefold.

## Remaining selection issue

The rank-two dynamics supplies negative-cube integral movable classes and a finite arithmetic search modulo $T$ below any prescribed Chern budget. It supplies no absolute budget: the relevant quadratic minimum, the Chern profile, the cubic profile and the hyperbolic fundamental interval vary with the threefold. Equation (19) proves that, within one fixed birational class, adding the nonpositive-cube requirement changes the intrinsic Chern scale by only a class-dependent factor; (15) quantifies its unavoidable lower cost.

For the sufficient selection target in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md#arithmetic-approximation-and-the-next-production-target), a genuinely uniform argument must therefore produce an integral class of small intrinsic height or control these class-dependent constants. Taking farther orbit points, choosing a different smooth model, or normalizing toward an irrational boundary does not achieve that by itself. This is a limitation of those operations, not a counterexample to the existence of some uniformly bounded selector across all Calabi–Yau threefolds.
