# A Chern bound for producing a nef trace

Date: 2026-10-22. Status: new deductions from the accepted inputs, the previously recorded big-perturbation argument and the smooth threefold flop formulas; pending independent review. No unchanged proof was independently audited. The result concerns smooth strict projective Calabi–Yau threefolds and primitive projective flops between smooth models.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $\overline{\operatorname{Mov}}^1(X)$ be its closed movable divisor cone, and put

$$
F_X(D)=D^3,\qquad c_X(D)=c_2(X)D,\qquad V_X(D)=\operatorname{vol}_X(D).
$$

Every rational class $D\in\overline{\operatorname{Mov}}^1(X)$ becomes nef after finitely many smooth projective flops. More precisely, if $qD$ is Cartier, every sequence of strictly $D$-negative primitive flops has at most

$$
\boxed{\left\lfloor\frac{q\,c_X(D)}2\right\rfloor}
\tag{1}
$$

steps. Another strictly negative step exists whenever the transform of $D$ is not nef, so an endpoint that is nef can always be reached within this bound. Under accepted numerical semiampleness, the endpoint transform is semiample.

Consequently, the rational cone equality in [accepted-mmp-transition-reduction.md](accepted-mmp-transition-reduction.md) extends to **all rational points of the closed movable cone**:

$$
\boxed{
\overline{\operatorname{Mov}}^1(X)\cap N^1(X)_{\mathbf Q}
=\bigcup_{X\dashrightarrow X'}\operatorname{Nef}(X')_{\mathbf Q}
=\{\text{rational nef traces on }X\}
=\{\text{rational classes with a movable effective multiple}\}.}
\tag{2}
$$

The union is over finite smooth projective flop sequences. This new threefold argument supplies the realization step previously left open in that note. It does not change the quantifiers of the accepted generalized-MMP theorem: (1) comes from a decreasing integral Chern pairing on smooth threefolds, and applies only to strictly negative steps.

For every **real** $D\in\overline{\operatorname{Mov}}^1(X)$ one also has

$$
\boxed{
c_X(D)\ge0,\qquad
0\le V_X(D)-F_X(D)\le\frac{c_X(D)^3}{8}.}
\tag{3}
$$

Equality $V_X(D)=F_X(D)$ holds exactly when $D$ is nef. In particular,

$$
\boxed{
\overline{\operatorname{Mov}}^1(X)\cap c_X^\perp
=\operatorname{Nef}(X)\cap c_X^\perp.}
\tag{4}
$$

The qualitative inequality $V_X(D)\ge D^3$ and the rational nonbig-zero-cube nefness criterion were already proved, in the broader canonical category, in [movable-zero-cube-nefness.md](movable-zero-cube-nefness.md). The new additions here are the Chern bound, the quantitative upper defect bound, rational realization (2), and the real face equality (4). The older [chern-null-movable-chern.md](chern-null-movable-chern.md) concerns a different statement: under additional hypotheses it places $c_2(X)$ in a movable **curve** cone.

## Smooth flop formula

For a primitive flop $X_i\dashrightarrow X_{i+1}$, let $\eta_i$ be the positive primitive numerical class of the contracted ray. Wilson, [*Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, version 4, Proposition 2.1 and equations (2.1.1)–(2.1.2), pp. 3–4](https://arxiv.org/pdf/alg-geom/9707008v4#page=4), gives finitely supported nonnegative integers $n_{i,d}$ such that

$$
\begin{aligned}
D_{i+1}^3-D_i^3
&=-(D_i\eta_i)^3\sum_{d>0}n_{i,d}d^3,\\
c_{X_{i+1}}(D_{i+1})-c_{X_i}(D_i)
&=2(D_i\eta_i)\sum_{d>0}n_{i,d}d.
\end{aligned}
\tag{5}
$$

The integers count the local deformed $(-1,-1)$-curves. At least one is nonzero for a nontrivial flop; equivalently, the strict cube-increase theorem already recorded in [movable-zero-cube-nefness.md](movable-zero-cube-nefness.md) excludes vanishing of the whole first correction in a negative direction. No assumption that the original contraction consists of ordinary nodes is made.

If the flop is strictly $D$-negative, set

$$
a_{i,d}=d(-D_i\eta_i)>0
$$

for each nonzero $n_{i,d}$. Then (5) says that the cube increases by $\sum_dn_{i,d}a_{i,d}^3$, while the Chern pairing decreases by $2\sum_dn_{i,d}a_{i,d}$.

## Nonnegative Chern pairing on the closed movable cone

First take a rational class $A$ in the interior of the movable cone. The existing big-boundary program in [movable-zero-cube-nefness.md](movable-zero-cube-nefness.md#volume-dominates-the-cubic-on-the-closed-movable-cone) gives a finite $A$-negative sequence of smooth flops with nef and big endpoint $A_N$. This is a big effective-boundary application, so it needs neither an initial nef certificate nor nonvanishing on the nonbig boundary.

Miyaoka's nonnegativity gives $c_{X_N}(A_N)\ge0$. Formula (5) therefore gives

$$
c_X(A)=c_{X_N}(A_N)
+2\sum_{i,d}n_{i,d}a_{i,d}\ge0.
\tag{6}
$$

Rational interior classes are dense in the closed movable cone, and $c_X$ is linear and continuous. Thus $c_X(D)\ge0$ for every real closed movable $D$. This argument applies on every smooth flop model separately. It makes no claim of Chern nonnegativity on all pseudoeffective divisors.

## A negative step without an effective representative

Let $D\in\overline{\operatorname{Mov}}^1(X)$ be nonnef and rational. Choose an integral curve $C$ with $DC<0$, an ample rational divisor $H$, and small rational $\epsilon>0$ such that

$$
A=D+\epsilon H,\qquad AC<0.
$$

The class $A$ is rational, big and interior movable. Its known big-boundary program must have a first negative step. That step cannot be divisorial: a divisorial negative ray sweeps its exceptional prime, whereas a closed movable divisor has nonnegative intersection with a general curve of such a sweeping family. It cannot be of fibre type either, since the direction is pseudoeffective. Thus it is a projective small flop. If $\eta$ is its positive ray class, then

$$
D\eta=A\eta-\epsilon H\eta<0.
\tag{7}
$$

This is exactly the first-step device from [movable-zero-cube-nefness.md](movable-zero-cube-nefness.md#one-negative-flop-proves-nefness). It produces a $D$-negative flop without first asserting effectivity or a generalized nef certificate for $D$.

For real $D$, the same conclusion holds by choosing a rational big movable $A$ sufficiently close to $D+\epsilon H$ that $A-D$ remains ample and $AC<0$. Equation (7) is then replaced by $D\eta=A\eta-(A-D)\eta<0$.

## Integral descent and the finite certificate

Now suppose $qD$ is Cartier. Strict transform preserves the Cartier property on the smooth models and preserves the closed movable cone. At every strictly $D$-negative primitive flop,

$$
c_{X_i}(qD_i)-c_{X_{i+1}}(qD_{i+1})
=2\sum_dn_{i,d}\,d(-qD_i\eta_i)\ge2.
\tag{8}
$$

Every summand is a positive integer when its coefficient is nonzero. The Chern pairing on the next model is still nonnegative by (6). It follows that no such sequence can have more than the number of steps in (1).

If the transform is not nef after any finite prefix, the preceding section provides another strictly negative step. Therefore this procedure ends at a nef transform. Notice that no infinite program was obtained by passing to a limit of different rational generalized pairs. The same fixed rational divisor is transformed at every step, and (8) supplies a bound independent of the selected negative rays.

Accepted numerical semiampleness, in the 2026-10-03 input at commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`, now applies on the smooth endpoint. Since $H^1(\mathcal O)=0$, a numerically trivial line bundle is torsion after passing to the relevant rational class, so the actual transform is semiample. Pulling it back to a common resolution produces a finite nef certificate with original trace $D$. Equality of section spaces across flops produces a movable effective multiple on $X$. The remaining inclusions in (2) are those already proved in [accepted-mmp-transition-reduction.md](accepted-mmp-transition-reduction.md).

This bound does not control arbitrary sequences containing $D$-trivial flops, or give a constant uniform in $X$ and $D$. The denominator $q$ and initial Chern pairing remain in (1).

## Quantitative cube defect

For a rational interior movable class $A$, use the finite program in (6). Its endpoint is nef, hence

$$
V_X(A)-A^3=\sum_{i,d}n_{i,d}a_{i,d}^3,
\qquad
\sum_{i,d}n_{i,d}a_{i,d}
=\frac{c_X(A)-c_{X_N}(A_N)}2
\le\frac{c_X(A)}2.
\tag{9}
$$

Each $n_{i,d}$ is a nonnegative integer. Expand it as repetition of the positive number $a_{i,d}$ and use $\sum_jx_j^3\le(\sum_jx_j)^3$. This proves

$$
0\le V_X(A)-A^3\le\frac{c_X(A)^3}{8}.
$$

Continuity of volume, including at the boundary of the big cone, extends the inequality to every real closed movable class, giving (3).

If such a real $D$ is nonnef, choose one negative flop by (7). The strict cube increase and the old volume-domination inequality on its endpoint give

$$
V_X(D)=V_{X_1}(D_1)\ge D_1^3>D^3.
\tag{10}
$$

Conversely, nefness gives $V_X(D)=D^3$. This proves the equality characterization. When $c_X(D)=0$, (3) forces equality, hence nefness. This proves (4).

One further necessary numerical condition for closed movability is

$$
\boxed{D^3+\frac{(c_2(X)D)^3}{8}\ge0,}
\tag{11}
$$

because $V_X(D)\ge0$. The cone of classes satisfying (11) is only an outer numerical constraint, not asserted to equal the movable cone.

## Arithmetic approximation and the next production target

Suppose $\alpha$ is an irrational nef class with $\alpha^3=0$ and small walls accumulate at its ray. A rational approximation $D$ satisfying the **original** cubic equation $D^3=0$ and lying in the closed movable cone has two possibilities.

* If $D$ is nef and nonzero, accepted semiampleness already supplies a fibration.
* If $D$ is nonnef, (10) gives $V_X(D)>0$: the flops strictly increase its cube, so this approximation is big.

Thus arithmetic density on the original intersection cubic does not create a new nonbig class merely by placing its rational point in an adjacent movable chamber. This obstruction is now independent of any missing certificate. Every rational closed movable class already has the certificate by (2).

For an integral closed movable $D$, equations (9) are an exact finite test:

$$
V_X(D)=D^3+\sum_{i,d}n_{i,d}\,d^3(-D_i\eta_i)^3.
\tag{12}
$$

A nonbig nonnef class must have a strictly negative original cube precisely cancelled by the positive correction. It lies on the zero locus of the endpoint cubic, transported across the actual flop sequence; it need not lie on the original cubic hypersurface. High rank does not identify the relevant endpoint chamber or force a rational point into its nonbig boundary.

There is nevertheless a weaker production target sufficient for the original Hodge problem. Suppose a collection of target threefolds has, on each member, a nonzero **integral** closed movable divisor $D$ with

$$
D^3\le0,\qquad c_2(X)D\le C
\tag{13}
$$

for one fixed finite $C$. Then (1) gives at most $\lfloor C/2\rfloor$ strictly negative flops, and (3) gives

$$
0\le V_X(D)\le C^3/8.
\tag{14}
$$

If $V_X(D)=0$, its nonzero semiample endpoint gives a fibration, so the known fibred bound applies. If $V_X(D)>0$, it is an integer at the smooth nef endpoint, and [movable-volume-saturation.md](movable-volume-saturation.md) gives birational and Hodge boundedness from the uniform upper volume in (14). Thus (13) is a sufficient general selection statement; exact zero volume and a supplied higher nef model are unnecessary.

The follow-up [integral-movable-chern-selection.md](integral-movable-chern-selection.md) isolates a further obstruction: near a Chern-null nef null direction, integral ample approximations can have exactly fixed Chern degree while their cubes diverge positively. Bounded-offset nonpositive-cube candidates must instead approach a degenerate intersection locus. In the nonfibred residual with $\rho>36$, Chern divisibility bounds every positive integral movable Chern degree from below; divisibility greater than six, combined with the prime-divisor floor, forces Chern nonnegativity on the entire pseudoeffective cone. These deductions leave the simultaneous selection required in (13) open.

The missing part is producing the integral movable classes in (13) with a uniform Chern bound. Rational approximation by itself may have unbounded denominators, so after clearing denominators both the Chern pairing in (1) and the volume in (14) can grow. No assertion here supplies bounded denominators, bounded Chern degree, or rational points on an irrational movable face. The original Hodge-bound goal remains unresolved, but finite nef-trace realization is no longer a separate obstruction for rational closed movable classes on smooth threefolds.
