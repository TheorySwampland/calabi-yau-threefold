# Polarization cost across an actual small transition

Date: 2026-10-28. Status: an effective comparison under movable specialization, and an exact obstruction to splitting a circuit by perturbing its global smoothing curve; pending separate mathematical review. The general fixed-divisor case and a uniform Hodge bound remain unresolved.

An endpoint polarization need not specialize to a nef divisor on the resolved source. If it specializes to a movable divisor, however, the entire cost of making it nef is bounded by its endpoint second-Chern pairing. For an actual small transition with endpoint pair $(v,c')$, this gives

$$
\boxed{v(X)\le v+\left\lfloor\frac{c'}2\right\rfloor^3,}
\tag{1}
$$

where $v(X)$ is the attained minimum positive integral movable volume on smooth flop models of the source. The hypothesis is movability, not nefness, of the specialized line bundle. Its fixed divisorial part is the remaining obstruction to this explicit comparison.

## Actual smoothing and specialization

Let

$$
f:X\longrightarrow Y,
\qquad \mathcal Y\longrightarrow\Delta
\tag{2}
$$

be a projective small crepant resolution from a smooth strict Calabi–Yau threefold, followed by an actual flat projective smoothing of the isolated terminal Gorenstein threefold $Y=Y_0$. Write $W=Y_t$ for a general smooth fibre. Let $\mathcal L$ be a line bundle on the smoothing family whose restriction $L$ to general smooth fibres is nef and big. Put

$$
L_0=\mathcal L|_Y,
\qquad D=f^*L_0,
\qquad v=L^3>0,
\qquad c'=c_2(W)L\ge0.
\tag{3}
$$

This concerns a new endpoint line bundle. It does not attempt to transport a source line bundle of nonzero degree on a disappearing exceptional curve.

For isolated three-dimensional hypersurface smoothings, the specialization isomorphism $H^2(Y,\mathbf Z)\simeq H^2(W,\mathbf Z)$ follows from the common exterior: the links are simply connected, and the Milnor fibres have vanishing first and second reduced cohomology. The exponential sequence and $H^1(\mathcal O)=H^2(\mathcal O)=0$ identify these groups with the respective Picard groups. A central line bundle extends after shrinking by the same vanishing of $H^2(\mathcal O_Y)$. Thus a line bundle on a general fibre can be treated in (3) after the usual local base choice. Alternatively, one may retain $\mathcal L$ as explicit family data. The argument does not identify positivity cones under this Picard comparison.

The divisor $D$ is big. Indeed, semicontinuity gives $h^0(X,mD)=h^0(Y,mL_0)\ge h^0(W,mL)$, whose growth is cubic. Rational singularities and flatness give

$$
\chi(X,mD)=\chi(Y,mL_0)=\chi(W,mL)
\quad(m\in\mathbf Z).
$$

Riemann–Roch therefore yields the exact numerical identities

$$
\boxed{D^3=v,\qquad c_2(X)D=c'.}
\tag{4}
$$

The first number is the cubic on $X$. It need not equal $\operatorname{vol}_X(D)$ when $D$ is not nef. The local Milnor and exceptional-curve charge affects the Euler characteristic of the threefold; it does not add a correction to either coefficient in (4).

## A Chern budget for all directed flops

**Theorem.** Assume in addition that $D$ is movable. There is a finite sequence of projective $D$-negative primitive flops

$$
X=X_0\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_s=X^+
\tag{5}
$$

between smooth Calabi–Yau threefolds, after which the integral transform $D^+$ is nef and big. There are nonnegative integers $B$ and $\Phi$ such that

$$
\begin{aligned}
(D^+)^3&=v+\Phi,\\
c_2(X^+)D^+&=c'-2B,\\
0\le s\le B&\le\left\lfloor\frac{c'}2\right\rfloor,
\qquad B\le\Phi\le B^3.
\end{aligned}
\tag{6}
$$

For $B=0$, the convention in the last inequalities is $\Phi=0$. In particular (1) holds.

**Proof.** A big movable divisor on a smooth Calabi–Yau threefold admits a nef model by a terminating directed threefold MMP. Its steps are small: a negative extremal contraction of a divisor would put that divisor in the stable base locus, contrary to movability. Thus the steps are flops, and smooth threefold flops preserve smoothness. This uses the standard threefold nef-model construction; it does not require a bound on the cone or on the number of chambers in advance.

For a primitive flop at stage $j$, let $\eta_j$ be the primitive contracted class in $H_2(X_j,\mathbf Z)/\operatorname{Tors}$. Set $a_j=-D_j\eta_j>0$. This is a positive integer because $D_j$ is an actual line bundle. In [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4, Proposition 2.1 and equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008), the local splitting multiplicities $n_{j,d}$ are nonnegative integers, with finitely many nonzero terms. The formulas give

$$
\begin{aligned}
D_{j+1}^3-D_j^3
&=\sum_{d>0}n_{j,d}(d a_j)^3,\\
c_2(X_j)D_j-c_2(X_{j+1})D_{j+1}
&=2\sum_{d>0}n_{j,d}d a_j.
\end{aligned}
\tag{7}
$$

These formulas apply to arbitrary smooth threefold flops. They do not assume that the original exceptional fibre is already a disjoint collection of ordinary node curves; the local deformation in Wilson's proof is used only to compute its numerical contributions.

Define

$$
B=\sum_{j,d}n_{j,d}d a_j,
\qquad
\Phi=\sum_{j,d}n_{j,d}(d a_j)^3.
\tag{8}
$$

Telescoping (7), followed by (4), gives the first two identities in (6). Since $D^+$ is nef, $c_2(X^+)D^+\ge0$, and hence $B\le c'/2$. Every nontrivial primitive flop contributes at least one positive integer to $B$, giving $s\le B$. Finally, each integer $d a_j$ is at least one, so $B\le\Phi$; expanding the cube of the sum of these integers, with their multiplicities, gives $\Phi\le B^3$.

The divisor $D^+$ is integral and nef-big on a smooth flop model of $X$. Thus $v(X)\le(D^+)^3=v+\Phi$, proving (1). ∎

This is a global cost estimate for the actual additional flops needed by the new polarization. It is independent of the number of nodes in (2), and does not count the original contraction's relative rank as part of $s$. In fact $D$ has degree zero on every original $f$-exceptional curve. The directed MMP addresses the other failure of nefness created by specializing the new endpoint choice.

## Exact section cost and a minimum-volume reset

Small modifications preserve sections. Kawamata–Viehweg vanishing applies to $D^+$ and $L$, so (6) gives, for every $m\ge1$,

$$
\boxed{
h^0(X,mD)-h^0(W,mL)
=\frac{m^3\Phi-mB}{6}.
}
\tag{9}
$$

The right side is a nonnegative integer: it is the sum of $n_{j,d}((m d a_j)^3-m d a_j)/6$. Equivalently, it is $h^1(X,mD)-h^2(X,mD)$, since $D$ is big and therefore $h^3(X,mD)=h^0(X,-mD)=0$. Thus the same finite Chern budget controls the entire cubic section-growth defect, not only the last nef volume.

If $V=v(X)>v$, movable specialization forces

$$
\boxed{c'\ge2(V-v)^{1/3}.}
\tag{10}
$$

A proposed reset to a much smaller endpoint minimum must therefore pay this second-Chern cost, or its specialization must have a fixed divisorial part. For $c'=0$, no directed flop is possible and $D$ is already nef; then $v(X)\le v$.

A concrete sufficient condition for the theorem is that some specialized multiple $|mD|$ has no fixed divisor. In particular, if the source has no prime effective divisor $E$ with $h^0(X,kE)=1$ for every $k\ge1$, then every big divisor is movable and the condition holds. Indeed, a prime divisor in a stable fixed part must have that property: a multiple of $E$ with a member not containing $E$ would remove it from a sufficiently divisible multiple of the original linear system. No assertion is made that a general small-transition source satisfies this condition.

When $L$ is an actual endpoint minimum to which the existing residual feedback applies, one may substitute $c'<48v^{3/4}-36$ in (1). It gives the explicit one-step estimate $V<v+13824v^{9/4}$. This is an effective comparison in the movable-specialization sector. It does not replace the inherited, stronger in scope but non-effective, backward boundedness theorem for an actually bounded algebraic endpoint collection.

## Rational production when fixed divisors remain

The companion [rational polarization-transfer theorem](singular-polarization-comparison.md) supplies an actual nef class even when $D$ is not movable, under the additional hypothesis that the smoothing total space in (2) is smooth. It runs the new endpoint divisor's relative MMP on that fourfold total space. The resulting central fibre is a possibly nonterminal Gorenstein canonical model $Y'$, and its smooth crepant terminalization $X'\to Y'$ is related to $X$ by projective flops.

For a nodal full transition this smooth-total representative can actually be chosen: the full-support relation gives a first-order direction transverse to every node discriminant, and unobstructedness integrates it. The original and transverse smooth endpoints lie in the same connected smoothing locus and have the same nef-model numerical spectrum. Thus the companion's [nodal representative corollary](singular-polarization-comparison.md#nodal-smoothing-representative) applies the construction to every actual projective nodal full transition, after this justified choice. It does not assert the same replacement for every nonnodal cDV smoothing.

The construction produces a rational nef-big divisor $P$ on $X'$ with

$$
P^3=v,\qquad c_2(X')P=c',
\qquad \rho(Y')=\rho(W).
\tag{11}
$$

It also applies when the endpoint minimum is nef only on a smooth flop model of $W$. This is not an asserted identification of the singular-transition Picard lattices with the larger source lattice: $P$ can be fractional.

Writing $r=\rho(X)-\rho(W)$, all denominators of $P$ occur in its coefficients along at most $r$ exceptional prime divisors of $X'\to Y'$. If $dP$ is its least positive integral multiple, then

$$
\boxed{v(X)\le d^3v.}
\tag{12}
$$

For a transition induced by a source minimum, the inherited class gives $v(W)\le v(X)$. Applying (12) to an endpoint minimum therefore gives

$$
v(W)\le v(X)\le d^3v(W).
\tag{13}
$$

A genuine decrease $v(W)<v(X)$ forces $d>1$. In particular, it forces a fractional crepant divisorial correction in this relative nef-model construction. If its final central crepant resolution is small, the pullback of the integral Weil central divisor is integral on the smooth model, and the minimum volumes agree.

This denominator is not identified with the original Brauer detector obstruction. No bound for it by $r$, node number, or Milnor sum has been proved. The individual primitive-contraction index estimates cannot simply be multiplied through an uncontrolled sequence of nonterminal canonical models. The construction locates the cost; it does not eliminate it. Formula (1) gives a separate effective comparison whenever the original specialization is movable.

There is also an exact comparison without a relative MMP when $\rho(W)=1$. Suppose the full transition is induced by $H=f^*A$ with $H^3=v(X)$. The integral Picard comparison makes $\operatorname{Pic}(Y)$ modulo torsion rank one. If $A$ were a multiple $m>1$ of its positive primitive generator, that generator would be ample and its pullback would have smaller positive movable volume on $X$. Thus $A$ is primitive modulo torsion. It remains primitive and ample on $W$. A smooth rank-one Calabi–Yau threefold has no nontrivial projective flop, so this primitive ample class attains $v(W)$ and

$$
\boxed{\rho(W)=1\quad\Longrightarrow\quad v(W)=v(X)}
\tag{14}
$$

for this source-minimum-induced transition. Torsion twists do not affect the numerical argument. This equality is conditional on the actual transition and its specified source minimum; it does not produce a rank-one endpoint.

## A circuit cannot be split by a nearby global perturbation

There is a separate exact obstruction to trying to avoid the large-circuit rank cost by choosing a more generic smoothing curve.

**Theorem.** Suppose $f:X\to Y$ is an actual projective small resolution of a nodal strict Calabi–Yau threefold with exactly $N$ nodes, and its complete exceptional configuration is a circuit: the curve classes have rank $N-1$, and their unique relation up to scale has every coefficient nonzero. In the Kuranishi germ $B=\operatorname{Def}(Y)$, the discriminants associated to the $N$ labelled nodes are all the same smooth hypersurface germ. More precisely, there is a local equation $z$ and units $u_i$ such that the local node-smoothing parameters satisfy

$$
s_i=u_i z\qquad(1\le i\le N).
\tag{15}
$$

**Proof.** By terminal Calabi–Yau unobstructedness, $B$ is smooth. [Namikawa, *Stratified local moduli of Calabi–Yau threefolds*, Proposition 2.3](https://archive.mpim-bonn.mpg.de/id/eprint/3412/1/preprint_1995_6.pdf#page=10) identifies $\operatorname{Def}(X)$ with a smooth closed subgerm $S\subset B$. The resolved ordinary-node curves persist, so every $s_i$ vanishes on $S$.

The Friedman local-to-global tangent sequence identifies the image of

$$
T_0B\longrightarrow\bigoplus_{i=1}^N T^1_{Y,p_i}\simeq\mathbf C^N
$$

with the exceptional-curve relation space, up to the nonzero choices of local coordinates. Its kernel is $T_0S$. The circuit hypothesis therefore says that $S$ has codimension one in $B$, and every differential $ds_i$ is nonzero. These are the same exact deformation inputs underlying [the recorded smoothing criterion](small-model-smoothing-criterion.md#exact-criterion), not a substituted abstract relation configuration.

Each $D_i=\{s_i=0\}$ is consequently a smooth hypersurface germ containing the smooth hypersurface $S$. Their germs are equal. Since $s_i$ has a simple zero, their ideals are generated by associates: $s_i=u_i z$ with $u_i$ a unit. ∎

All sufficiently small deformations are smooth away from the tracked node neighbourhoods. Hence a nearby fibre in this germ has either all $N$ labelled nodes or none. Pulling back (15) to any analytic curve in $B$ makes all node parameters vanish at the same base points, with the same vanishing orders. Perturbing the global curve within this germ cannot distribute the nodes among different singular fibres. A transverse curve produces one fibre containing all of them; a higher-order contact does not separate them.

This tests global separation of critical values, which is different from the earlier controlled-coalescence calculation. It is also different from the already inherited actual circuit factorization and integral monodromy-charge results, which are not rederived here. The statement assumes an existing projective Calabi–Yau circuit and asserts no circuits of unbounded size. It does not prohibit a genuinely different projective target, a passage outside this local deformation germ, or the recorded remote activation construction.

## Remaining production step

The quantitative theorem removes arbitrary flop length from the movable-specialization case. With smooth total space, the relative construction handles fixed divisors at the price of an integral denominator supported on at most the actual Picard drop many crepant divisors. The circuit theorem prevents a generic choice of nearby smoothing curve from resolving the independent rank obstacle. None bounds that denominator, the integral Brauer detector order, or the cost of making a new target projective. Those costs cannot be discarded by rational independence or by a complete-local construction.

For a general singular transition, the unresolved step is a controlled treatment of the fixed divisorial specialization or an actual target-changing operation whose global charge is bounded. The preceding smooth-deformation spectrum theorem is not being extended across (2), and no uniform Hodge bound follows from (1) without additional geometric production.
