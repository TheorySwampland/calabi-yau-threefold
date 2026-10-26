# A lattice fan for the divisorial negative part

Date: 2026-10-22. Scope corrected and qualitative conclusion restored: 2026-10-27. Status: the [independent big-divisor argument](big-divisor-boundary-rationality.md) supplies the common coefficient denominator without a prime Chern floor, pending separate mathematical review. It restores the discrete-slope representation and finite rational fan on every rational polyhedral subcone. The ample-degree estimate for the negative-part mass is also independent of the floor. The Chern inequalities and numerical program-length bound retain their floor hypothesis. These results do not give a universal Hodge bound.

## Result

Fix a projective crepant resolution $h:X\to Y$ as in the canonical divisor-program theorem: $X$ is a smooth strict projective Calabi–Yau threefold, and $Y$ is projective, $\mathbf Q$-factorial, canonical, with $K_Y\sim0$. Let

$$
V=N^1(Y)_{\mathbf R},\qquad
\Gamma\subset V
$$

be the lattice of integral Cartier numerical classes, and write $C=\overline{\operatorname{Eff}}^1(Y)$ and $U=\operatorname{Big}(Y)=\operatorname{Int}C$. Let $I=I_{\rho(X)}$ be the common index multiplier from [the canonical theorem](canonical-boundary-rationality.md#result).

For each prime divisor $E$ on $X$, define

$$
f_E(D)=\sigma_E(h^*D),\qquad D\in C.
\tag{1}
$$

The common-denominator statement (3) below is supplied for every $D\in C\cap\Gamma$ by [the independent boundary repair](big-divisor-boundary-rationality.md#result). Finite BCHM programs and the common index first give the denominator only on the big integral classes. [Interior lattice discreteness](interior-lattice-boundary-rationality.md#result) then gives the boundary values without a Chern-floor hypothesis. The proof below retains the original convex argument once (3) is available; the common index by itself is not being substituted for these geometric and convex steps.

**Discrete-slope theorem.** There is a set $\mathscr S_E\subset I^{-1}\Gamma^*$ of rational linear forms such that

$$
\boxed{f_E(D)=\sup_{\ell\in\mathscr S_E}\ell(D)
\quad\text{for every }D\in C.}
\tag{2}
$$

Every differentiable gradient of $f_E$ on $U$ belongs to that fixed dual lattice. On each rational polyhedral subcone $K\subset C$, the supremum in (2) is the maximum of finitely many of its linear forms. Moreover, only finitely many primes occur in $N_\sigma(h^*D)$ for $D\in K$. Thus one finite rational polyhedral fan on $K$ makes the entire negative part, and hence the positive part, rational-linear on each cone.

This applies even when $K$ meets the nonbig boundary. It is a statement about the divisorial Zariski decomposition on the fixed smooth source; it does not identify its fan with a decomposition into nef models.

## From coefficient denominators to gradient denominators

The independent big-divisor and interior-lattice arguments supply the common-denominator statement used here:

$$
f_E(D)\in I^{-1}\mathbf Z_{\ge0}
\qquad(D\in C\cap\Gamma).
\tag{3}
$$

The function $f_E$ is finite, convex and positively homogeneous on $C$, continuous on $U$, and satisfies radial continuity from the interior at every boundary point. These are the standard asymptotic-order properties used in the preceding notes.

The following argument applies to any homogeneous convex function $f$ with these properties and lattice values (3). Choose a basis $e_1,\ldots,e_d$ of $\Gamma$. At a differentiability point $x\in U$, choose lattice points $p_n$ by rounding the coordinates of $nx$. Then

$$
p_n/n=x+O(1/n),
$$

and $p_n,p_n+e_j$ lie in $U$ for all sufficiently large $n$. Differentiability at $x$ and homogeneity give

$$
f(p_n+e_j)-f(p_n)
=n\bigl(f(p_n/n+e_j/n)-f(p_n/n)\bigr)
\longrightarrow df_x(e_j).
\tag{4}
$$

The left side belongs to the discrete set $I^{-1}\mathbf Z$. Therefore its limit belongs to that set as well. For every $j$ this proves

$$
df_x\in I^{-1}\Gamma^*.
\tag{5}
$$

This conclusion applies at irrational differentiability points as well as rational ones; the rounding argument does not require differentiability at a lattice point.

Let $\mathscr S$ be the set of these gradients. Convexity and Euler's identity $df_x(x)=f(x)$ show that each $\ell\in\mathscr S$ is a global supporting linear form:

$$
\ell(D)\le f(D)\qquad(D\in U).
$$

Differentiability points are dense, and subgradients are bounded on every compact subset of $U$. Approximation by such points gives $f=\sup_{\ell\in\mathscr S}\ell$ on $U$.

The same representation holds on the boundary. Fix an ample class $A$. Each supporting inequality extends to $D\in C$ by applying it at $D+\epsilon A$ and taking $\epsilon\downarrow0$. Conversely, choose $\ell_\epsilon\in\mathscr S$ with

$$
\ell_\epsilon(D+\epsilon A)
\ge f(D+\epsilon A)-\epsilon.
$$

Since $\ell_\epsilon(A)\le f(A)$,

$$
\ell_\epsilon(D)
\ge f(D+\epsilon A)-\epsilon\bigl(1+f(A)\bigr)
\longrightarrow f(D).
$$

Radial continuity proves (2) on all of $C$.

## A finite fan on a rational cone

Let $K=\sum_{j=1}^{m}\mathbf R_{\ge0}v_j\subset C$, with integral generators $v_j\in\Gamma$. For a slope $\ell\in\mathscr S_E$, form the integer vector

$$
b(\ell)=\bigl(I f_E(v_j)-I\ell(v_j)\bigr)_{j=1}^{m}
\in\mathbf Z_{\ge0}^{m}.
\tag{6}
$$

Dickson's lemma says that any subset of $\mathbf Z_{\ge0}^{m}$ has finitely many coordinatewise minimal elements, and every element lies above a minimal one. One proof observes that every infinite sequence has a coordinatewise nondecreasing subsequence after successively extracting subsequences in its finitely many coordinates; hence an infinite antichain is impossible. A minimal element below a given vector exists in its finite coordinate box.

Choose slopes $\ell_1,\ldots,\ell_t$ representing these minimal vectors. For every $\ell\in\mathscr S_E$, some $\ell_a$ satisfies

$$
\ell_a(v_j)\ge\ell(v_j)\quad\text{for all }j.
$$

It consequently dominates $\ell$ on $K$. Formula (2) becomes

$$
\boxed{f_E|_K=\max\{\ell_1,\ldots,\ell_t\}|_K.}
\tag{7}
$$

This finiteness does not require an interior-neighborhood regularity estimate at the generators of $K$.

There are also only finitely many relevant primes. Homogeneity and subadditivity give

$$
\sigma_E\!\left(h^*\sum_jt_jv_j\right)
\le\sum_jt_j\sigma_E(h^*v_j),\qquad t_j\ge0.
\tag{8}
$$

Thus the support on $K$ lies in the finite union of the supports of $N_\sigma(h^*v_j)$. Refine the finitely many fans defined by (7) for these primes. The resulting finite rational fan makes all coefficients linear simultaneously. Its linear forms have denominators dividing $I$ on $\Gamma$, although the primitive generators of the resulting fan need not have a uniformly bounded lattice height.

## An explicit degree bound for the program

Fix an integral ample divisor $H$ on $X$. For any real pseudoeffective divisor $L$ on $X$, write $L=P_\sigma(L)+\sum_Ea_EE$. Since $P_\sigma(L)$ is pseudoeffective and $H^2E$ is a positive integer for each prime,

$$
H^2L
=H^2P_\sigma(L)+\sum_Ea_EH^2E
\ge\sum_Ea_E=s(L).
\tag{9}
$$

The first inequality below follows from (9) without a Chern-floor assumption. If every prime in $N_\sigma(L)$ has Chern degree at least $-6$, the second inequality follows as well:

$$
\boxed{s(L)\le H^2L,\qquad
(c_2(X)+6H^2)L\ge0.}
\tag{10}
$$

The second inequality uses the assumed floor and the nonnegative Chern pairing of $P_\sigma(L)$. It holds on the entire pseudoeffective cone if the floor holds for every prime on this source. The [corrected floor proof](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) does not establish that unrestricted premise for arbitrary vertically nonnormal Type III endpoints.

Assume the floor hypothesis of the canonical program for the specified rational $D$ on $Y$, put $L=h^*D$, and let $Q=q_0I$ as in that theorem. The number $N$ of actual primitive lower steps then satisfies the coefficient-free bound

$$
\boxed{
N\le
\left\lfloor
\frac Q2\bigl(c_2(X)+8H^2\bigr)h^*D
\right\rfloor.}
\tag{11}
$$

Indeed, the sum of the two budgets there is at most

$$
Q\left(\frac{c_2(X)L}{2}+4s(L)\right)
\le\frac Q2(c_2(X)+8H^2)L.
$$

The right side is nonnegative, since $c_2(X)+8H^2$ is at least $2H^2$ on the pseudoeffective cone by (10). Formula (11) uses only the source Picard rank, a denominator of the specified divisor, and ordinary intersection numbers. Computing the asymptotic negative part is unnecessary for this bound.

On the closed normalized slice $H^2h^*D=1$, (9) gives the uniform bound $s(h^*D)\le1$. This slice is compact. For a direct argument on $X$, choose a numerical divisor basis $B_j$ and $m$ such that $mH\pm B_j$ are ample. Intersection on effective prime surfaces, followed by passage to the closure, gives $|HB_jL|\le mH^2L$ for pseudoeffective $L$. The Hodge index theorem makes the functionals $HB_j$ a coordinate system, so the degree-one slice is bounded and closed. The linear Chern pairing is therefore bounded there as well, so the corrected Chern quantity is uniformly bounded even at an irrational boundary point.

## Boundary regularity and slope accumulation

For a fixed coefficient function $f_E$ and $0\ne\alpha\in\partial C$, the following are equivalent:

* On a neighborhood of $\alpha$ in $C$, the function is the maximum of finitely many linear forms from $I^{-1}\Gamma^*$.
* The function is locally Lipschitz on $C$ at $\alpha$, using a fixed norm on $V$.

The first implication is immediate for a finite maximum of linear functions. For the converse, a relative Lipschitz constant bounds the norm of every gradient at nearby interior differentiability points: sufficiently small variations in every direction stay inside the interior. The gradients belong to the discrete dual lattice by (5), so only finitely many occur. Interior approximation and Lipschitz continuity extend their finite-maximum representation to the boundary.

Consequently, if no finite set of coefficient slopes suffices near $\alpha$, there are interior differentiability points $x_n\to\alpha$ with gradients $\ell_n$ satisfying $\|\ell_n\|\to\infty$. The degree estimate gives local boundedness of $f_E(x_n)$, and Euler's identity gives

$$
\ell_n(x_n)=f_E(x_n).
$$

After taking a subsequence, $u=\lim\ell_n/\|\ell_n\|$ is nonzero and obeys

$$
\boxed{u(\alpha)=0,\qquad u(D)\le0\quad(D\in C).}
\tag{12}
$$

The second assertion follows from the global supporting inequality $\ell_n(D)\le f_E(D)$. Thus any unbounded coefficient slopes approach the negative of a supporting covector of the pseudoeffective cone at the boundary point. Their accumulation has a specified dual-cone direction; it cannot occur at an interior point.

For the optimal canonical endpoint, the only possible negative components of $h^*D$ are the finitely many $h$-exceptional primes, because the entire downstairs pseudoeffective cone is closed movable. Therefore local Lipschitz bounds for these finitely many functions would give a finite collection of repair formulas near any chosen irrational boundary point. The compact-slice value bound in (9) does not by itself establish those Lipschitz bounds.

## Scope toward Hodge boundedness

The independently established common denominator yields discrete slopes and a finite rational Zariski fan on every rational polyhedral subcone, including boundary cones, without a prime Chern floor. The explicit intersection-number bound (11) still uses the corrected canonical program's floor hypothesis. The qualitative restoration does not prove nonnegativity of $c_2+6H^2$ on the entire pseudoeffective cone or restore that numerical step budget. The fan is additional structure beyond individual section-ring finite generation or rationality of individual coefficients.

The remaining issue includes small modifications that change the nef chamber without changing the divisorial negative part. Such chambers are not distinguished by the functions $f_E$. In particular, when the smooth source is already the lower model, all these coefficient functions vanish throughout its closed movable cone; that fact alone says nothing about how many nef chambers cover it.

The follow-up [volume-jet-small-chamber-bound.md](volume-jet-small-chamber-bound.md) supplies a separate criterion for those small chambers: within a fixed smooth birational class, finitely many marked nef cones, bounded integral cubic tensors and bounded $c_2(H)$ for one fixed original ample class are equivalent. Near a boundary point, this is also equivalent to a uniformly Lipschitz volume Hessian on the big movable part of a convex neighbourhood. Such regularity is not universal: the same note derives $\operatorname{vol}(\alpha+t\beta)\asymp t^{3/2}$ for the actual rank-two infinite-birational-automorphism class, forcing an unbounded boundary Hessian. Thus the divisorial $\sigma$-fan and the small-chamber criterion supply distinct controls, and any boundary-regularity approach must apply selectively or accommodate this actual irregularity.

The further [Chern-envelope fan](chern-envelope-rational-fan.md) now gives finite **actual nef-trace covers** on every rational polyhedral movable subcone, including its nonbig real points. Its scalar envelope $\kappa=\inf_jc_j$ identifies the marked nef cones and is locally Lipschitz exactly when only finitely many chambers occur. This remains a result within a fixed birational class. The [hyperbolic Chern calculation](hyperbolic-chern-envelope.md) shows that actual rank-two dynamics can supply the negative-cube sign while preserving an intrinsic Chern height that it cannot reduce; the additional nonpositive-cube cost and the constants controlling it do not yield an absolute selection budget.

At an optimal nonfibered endpoint, every nonzero effective class is big. The [independent rational nonvanishing theorem](big-divisor-boundary-rationality.md#nonvanishing-on-the-rational-boundary) now gives the same conclusion for every nonzero rational pseudoeffective class without the prime floor, so a finite rational polyhedral subcone stays inside the big cone away from the origin. The formerly possible irrational exceptional coefficients over a rational boundary are excluded by that repair. Covering the entire irrational boundary still requires more than the finite fans above. A geometric bound on boundary slope regularity would control repairs, while a separate bound on the small nef-model chambers or on a movable polarization is still needed to reach a uniform Hodge conclusion. No universal rank bound or rational boundary point is produced by this note.
