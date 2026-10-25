# Elliptic height bounds the negative plane norm mass

Date: 2026-10-25. Status: new source-relevant coefficient bound, pending separate mathematical review. In the two-plane simple-elliptic sector, positive Mordell–Weil height of the numerical kernel bounds its common negative norm coefficient. The kernel need not be $\mathbf Q$-Cartier and need not have a reflexive pencil. The proof compares quadratic height growth with linear growth of the degree of an actual effective divisor supplied by the source norm relation.

## Setting and result

Let $T=(2,3)\subset Q^4\subset\mathbf P^5$ be normal. Suppose two contained planes $\Pi_+,\Pi_-$ meet in a line $\Gamma$, and the generic transverse singularity along $\Gamma$ is simple elliptic of type $\widetilde E_7$. Assume its minimal transverse resolution has one elliptic curve of square $-2$, and the strict transforms of the two planes meet it transversely at distinct points. Suppose no other singular curve on either plane changes their general section matrix.

Choose a smooth projective resolution $\mu:W\to T$ which agrees generically along $\Gamma$ with that transverse resolution. Denote its distinguished exceptional divisor by $E$. After resolving $E$ and the remaining special fibres as part of $W$, it is a smooth projective surface fibred over $\Gamma$. Its two plane traces give sections, and its generic fibre is elliptic. All other exceptional divisors restrict to divisors on $E$ supported over finitely many points of $\Gamma$.

Put

$$
S_\pm=\widetilde\Pi_\pm|_E,\qquad
N=E|_E,\qquad
\Delta=S_++S_-+N.
\tag{1}
$$

Vertical components in $S_\pm$ are harmless. The generic fibre $F$ satisfies $S_\pm F=1$ and $NF=-2$, so $\Delta F=0$. On the relatively minimal elliptic model of $E$, let $v$ be the projection orthogonal to the fibre, a zero section, and the nonidentity components of reducible fibres. Assume

$$
\boxed{\mathfrak h(\Delta):=-v(\Delta)^2>0.}
\tag{2}
$$

A nontorsion restriction of $\Delta$ to a nonisotrivial generic elliptic fibre suffices. More generally the needed condition is exactly positive height; a nontorsion class in a constant elliptic trace is not automatically covered.

Fix $K_0$. Suppose there is an effective integral Weil divisor $D_T$ containing neither plane and satisfying

$$
D_T\sim kh+n_+\Pi_++n_-\Pi_-,
\qquad 0\le k\le K_0,
\qquad n_\pm\in\mathbf Z_{\ge0}.
\tag{3}
$$

Then $n_+$ and $n_-$ are bounded in terms of the fixed resolved marked configuration and $K_0$. The bound is uniform in a bounded resolved family with finite marked intersection types. A precise family interface is given below.

In the actual minimum-selector branch, the bounded hypersurface replacement applied to the signed norm relation supplies (3) whenever these two planes carry all the unbounded negative plane mass and the remaining negative degree is bounded. Consequently this sector has bounded complete branch degree and hence uniformly bounded source Hodge numbers in the stated fixed-target or uniform-family scope.

This does not make the kernel Cartier or produce sections of its reflexive powers. Positive height is used to bound the possible coefficients in (3).

## Height of an effective divisor with bounded fibre degree

Let $f:Y\to B$ be a smooth relatively minimal complex elliptic surface with a section $O$, fibre class $F$, and

$$
\chi=\chi(\mathcal O_Y),\qquad
\kappa=\chi+2g(B)-2,\qquad
\kappa_+=\max\{\kappa,0\}.
$$

The canonical bundle formula and section adjunction give

$$
K_Y\equiv\kappa F,\qquad O^2=-\chi.
\tag{4}
$$

These standard inputs are recorded in [Schütt–Shioda, *Elliptic Surfaces*, Theorem 6.8 and Corollary 6.9](https://arxiv.org/pdf/0907.0298#page=26). Let $A$ be ample and choose an integer $m>0$ such that $mA-O$ is nef.

For every effective integral divisor $C$ with $d=CF$, its projection satisfies

$$
\boxed{
-v(C)^2\le(\kappa_++\chi+2)d^2+2dm\,AC.
}
\tag{5}
$$

To prove this, remove the vertical components and write the remaining divisor as $C_h=\sum_i m_iB_i$, where $B_i$ are distinct integral horizontal curves and $d_i=B_iF\ge1$. Removing vertical components changes neither $d$ nor $v(C)$, and $AC_h\le AC$.

Adjunction and $p_a(B_i)\ge0$ give

$$
B_i^2\ge-K_YB_i-2\ge-\kappa_+d_i-2.
$$

Distinct effective curves have nonnegative intersection. Since $\sum_i m_id_i=d$, both $\sum_i m_i^2d_i$ and $\sum_i m_i^2$ are at most $d^2$. Hence

$$
C_h^2\ge-(\kappa_++2)d^2.
\tag{6}
$$

Write its orthogonal decomposition as

$$
C_h=dO+bF+R+v(C),
$$

where $R$ belongs to the negative-definite lattice of nonidentity fibre components. The section is disjoint from those components, so $b=C_hO+d\chi$. Therefore

$$
-v(C)^2
=-C_h^2+\chi d^2+2d(C_hO)+R^2
\le-C_h^2+\chi d^2+2dm\,AC.
\tag{7}
$$

Here $R^2\le0$ and $C_hO\le mAC_h\le mAC$. Combining (6) and (7) proves (5). In particular, for bounded $d$, height grows at most linearly in ample degree.

The projection is the usual Mordell–Weil projection. Its negative intersection pairing is positive definite on the nonconstant Mordell–Weil part; for the nonisotrivial case its kernel on sections is torsion. See [Schütt–Shioda, Proposition 11.4 and Theorem 11.5](https://arxiv.org/pdf/0907.0298#page=50), or [Shioda, *On the Mordell–Weil lattices*, Theorem 8.6](https://rikkyo.repo.nii.ac.jp/record/10027/files/AA00610867_39-02_05.pdf#page=18). No finite-order conclusion is drawn for a degree-zero class lying in an elliptic trace.

## The bounded transverse contact

Take a sufficiently general hyperplane section of $T$. On its resolution, denote the elliptic exceptional curve by $F$ and the two strict plane lines by $A_+,A_-$. The transverse hypotheses give

$$
A_\pm^2=-1,\qquad F^2=-2,\qquad
A_\pm F=1,\qquad A_+A_-=0.
$$

Thus their Mumford matrix and integral numerical kernel pullback are

$$
M=\frac12\begin{pmatrix}-1&1\\1&-1\end{pmatrix},
\qquad
P=A_++A_-+F,
\qquad P^2=0.
\tag{8}
$$

The divisor $P$ is nef: its intersection with each component is zero and with every other integral curve is nonnegative. These calculations are the geometric data used in [the non-Cartier cubic obstruction](cubic-noncartier-kernel-obstruction.md#generic-transverse-resolution); they are hypotheses of the present sector, not conclusions from arbitrary non-klt singularities.

Intersect (3) with the two plane lines using numerical pullback. Since $D_T$ contains neither plane, its intersections with these distinct curves are nonnegative. Consequently

$$
0\le k+\frac{n_--n_+}{2},\qquad
0\le k+\frac{n_+-n_-}{2},
\qquad
\boxed{|n_+-n_-|\le2k.}
\tag{9}
$$

Let $\widetilde D_T$ be the strict transform on $W$ and put

$$
C=\widetilde D_T|_E\ge0,\qquad d_0=CF.
$$

On the transverse surface, numerical pullback of $D_T$ pairs with $P$ to give $2k$. Its exceptional part is orthogonal to $P$. The strict transform has none of $A_+,A_-,F$ as a component, so its intersections with each of those three curves are nonnegative. Therefore

$$
\boxed{0\le d_0\le2k\le2K_0.}
\tag{10}
$$

This is the crucial bounded horizontal degree on the global elliptic surface $E$. It holds even when the local degree-zero restriction of $P$ is nontorsion.

## Linear ample degree on the elliptic surface

Fix an ample divisor $A_W$ on $W$, and choose $m_W$ such that $m_WA_W-E$ is nef. Write $\widetilde h=\mu^*h$ and

$$
\delta=\deg D_T=h^2D_T=6k+n_++n_-.
\tag{11}
$$

There is a hypersurface of degree at most $\delta$ on projective space whose restriction to $T$ contains $D_T$ and is not identically zero. Apply the [bounded hypersurface replacement](plane-intersection-graph-norm-bound.md#bounded-hypersurface-replacement) to each prime surface component, then take the product with its multiplicity. If needed, multiply by further general linear forms to obtain degree exactly $\delta$.

The pullback of this Cartier hypersurface contains $\widetilde D_T$. Hence

$$
A_W^2\widetilde D_T\le\delta A_W^2\widetilde h.
$$

Nefness of $m_WA_W-E$ gives

$$
\begin{aligned}
(A_W|_E)C
&=A_WE\widetilde D_T\\
&\le m_WA_W^2\widetilde D_T
\le c_0\delta,
\qquad c_0=m_WA_W^2\widetilde h.
\end{aligned}
\tag{12}
$$

This bound controls the actual effective intersection curve, including its multiplicities. It is not a bound inferred from its numerical fibre degree alone.

Pass to the relatively minimal elliptic model $\psi:E\to E_{\min}$. The divisor $\psi_*C$ is effective, has the same fibre degree, and has the same Mordell–Weil projection. If $A_{\min}$ is ample, choose $b$ with $bA_W|_E-\psi^*A_{\min}$ nef. Then

$$
A_{\min}\psi_*C\le b(A_W|_E)C\le bc_0\delta.
\tag{13}
$$

Applying (5) on $E_{\min}$, with $d_0\le2K_0$, proves that there are constants $u_0,u_1$ depending only on the fixed resolved marked data and $K_0$ such that

$$
\boxed{-v(C)^2\le u_0\delta+u_1.}
\tag{14}
$$

All subsequent projections are understood on this relatively minimal model.

## Quadratic growth of the kernel coefficient

Restrict the strict-transform version of the linear equivalence (3) to $E$. The other exceptional divisors have vertical restrictions, and $\widetilde h|_E$ is pulled back from $\Gamma$. Therefore they have zero Mordell–Weil projection. There is an integer coefficient $r_E$ such that

$$
[C]=k[\widetilde h|_E]+n_+[S_+]+n_-[S_-]+r_E[N]
+\text{vertical class}.
\tag{15}
$$

Intersecting with $F$ gives

$$
r_E=\frac{n_++n_--d_0}{2}.
\tag{16}
$$

Set

$$
n=\min\{n_+,n_-\},\qquad
n_+=n+a,\quad n_-=n+b.
$$

By (9), $a,b\ge0$, one of them is zero, and $a,b\le2K_0$. Combining (1) and (15)–(16),

$$
\boxed{
v(C)=n\,v(\Delta)+w,
\quad
w=a\,v(S_+)+b\,v(S_-)
+\frac{a+b-d_0}{2}\,v(N).
}
\tag{17}
$$

The possible coefficients in $w$ form a finite set because $a,b,d_0$ are bounded integers. Thus its height norm is bounded, say $\|w\|\le B_0$. Also

$$
\delta=6k+2n+a+b\le2n+10K_0.
$$

Equations (14) and (17) imply, for fixed constants $\alpha,\beta$,

$$
\|n\,v(\Delta)+w\|^2\le\alpha n+\beta.
\tag{18}
$$

The triangle inequality in the positive-definite height space gives

$$
n^2\mathfrak h(\Delta)
\le2\alpha n+2\beta+2B_0^2.
\tag{19}
$$

Since $\mathfrak h(\Delta)>0$, this bounds $n$. Equation (9) then bounds both $n_+$ and $n_-$. For instance one may take

$$
n\le
\frac{\alpha+\sqrt{\alpha^2+2\mathfrak h(\Delta)(\beta+B_0^2)}}
{\mathfrak h(\Delta)}.
\tag{20}
$$

The constants need not be computed for the boundedness application. The decisive distinction is quadratic growth in (19) against linear growth in (18).

## Actual norm application

Retain the actual-relation hypotheses of [the Gorenstein discrepancy budget](gorenstein-rees-discrepancy-bound.md): a free birational high-Chern minimum selector, three-dimensional genuine rank-six image, positive-degree generically lci base curves, and zero generic full-evaluation excess. Null base curves and point-supported defects are unrestricted.

Assume the normal cubic target has the two-plane geometry above and the remaining negative norm part has bounded degree. In the standard notation,

$$
e\Gamma_+\sim eh+e\Gamma_-,\qquad
e\Gamma_-=n_+\Pi_++n_-\Pi_-+R,
\qquad h^2R\le C_0,
\qquad e\le8,
\tag{21}
$$

where $R$ contains neither plane and the positive and negative parts have disjoint support. The accepted safe value is $C_0=546838$ when the pair contains every point-centred negative plane image.

If at most one of the two planes has negative norm coefficient, its one-by-one matrix is $(-1/2)$, and [the numerical norm bound](singular-plane-numerical-norm-bound.md#numerical-criterion) already bounds that coefficient in terms of $C_0$. For the remaining case assume $n_+,n_->0$. Disjointness of the positive and negative supports then ensures that $\Gamma_+$ contains neither plane.

Choose a Cartier hypersurface $G\ge R$, avoiding the two planes, with $G\sim mh$ and $m\le C_0$. Then

$$
D_T=e\Gamma_++G-R
\sim(m+e)h+n_+\Pi_++n_-\Pi_-
$$

is effective and contains neither plane. Thus (3) holds with $K_0=C_0+8$. The coefficient theorem bounds $n_++n_-$. The complete branch-support estimate becomes

$$
\deg B_{\rm total}\le757956+n_++n_-.
\tag{22}
$$

The established tame-cover compactification and birational Hodge injection now give the Hodge bound for sources in this sector, with constants depending on the fixed target or the uniform resolved family below.

No relation between plane rigidity and coefficient boundedness is assumed. The extra input is the effective divisor in (3), which comes from the actual signed norm relation and the bounded safe negative remainder. If other point-plane images have unbounded negative coefficients, their terms must also be controlled before applying this two-plane theorem.

## Uniform family interface

The proof is uniform for a finite collection of bounded resolved marked families carrying the morphism $W\to T$, the smooth distinguished surface $E\to\Gamma$, the two plane traces, and ample polarizations as above. After finite base change and stratification one keeps the relevant fibre components and divisor intersection data fixed. Relative ampleness then makes the choices in (12)–(13) uniform.

The trivial elliptic lattice has an integral nonsingular Gram matrix, formed from the section–fibre block and the negative fibre-component blocks. Its inverse controls the denominators of $v(\Delta)$. With finitely many marked intersection types, every positive value $-v(\Delta)^2$ therefore has a common positive lower bound. The finite offset list in (17), the height estimate, and the quadratic bound (20) are consequently uniform.

This is the usual generic-spreading and finite-stratification interface: resolve the generic members of a bounded embedded family with their markings, spread the resolution and the smooth elliptic surface over an open stratum, and continue on the smaller-dimensional complement. The family conclusion requires these resolved geometric data and their finite intersection types. It is not deduced merely from the single transverse matrix in (8), and it is not a claim that every numerical kernel has positive height.

## The recorded non-Cartier target

The [previously recorded cubic target](cubic-noncartier-kernel-obstruction.md) has exactly the two planes above, the transverse matrix (8), and nontorsion generic kernel restriction. Its exceptional elliptic surface is rational: the already recorded Weierstrass equation can be solved rationally for its base parameter. Hence its smooth elliptic model has $q=0$.

For a degree-zero generic-fibre divisor on an elliptic surface with $q=0$, zero Mordell–Weil projection would make its numerical class vertical. After clearing the fibre-lattice denominators, its difference from a vertical divisor would be numerically trivial and therefore torsion. Its restriction to the generic fibre would consequently be torsion. The recorded nontorsion class rules this out, so (2) holds.

Thus that fixed target cannot carry unbounded negative plane norm mass from actual sources satisfying (21). Its kernel remains non-$\mathbf Q$-Cartier and all its positive reflexive powers remain rigid, exactly as previously proved. The new statement concerns the source norm coefficient sector, and neither constructs a Calabi–Yau source nor changes those target-side obstruction facts.

The [cubic trace-exclusion theorem](cubic-elliptic-trace-exclusion.md) strengthens the rationality statement to every cubic two-plane $\widetilde E_7$ configuration in this note. Its weighted exceptional surface admits an explicit rational parametrization, including when special fibres are bad. Thus a height-zero kernel in this sector is torsion of order at most six; under the stated absence of other singular curves on the planes, that order gives an actual Cartier pencil on a general section. The source volume bound in the torsion case retains orthogonality to every point-centred plane image. Bounded negative norm coefficients on additional planes do not supply that condition.

The [several-kernel theorem](multiple-plane-height-norm-bound.md) removes the two-plane limit from the positive-height mechanism. For a negative-semidefinite marked matrix, each connected zero block has one potential unbounded scalar. Distinct blocks cannot meet the same connected exceptional configuration. One positive-height witness for each block therefore bounds all negative coefficients simultaneously. Its final extension uses an intersection-height estimate on arbitrary fibred exceptional surfaces, without an elliptic section or a single-exceptional-curve assumption. The effective signed norm and bounded resolved-family hypotheses remain explicit.

Residual cases include zero-height traces outside the proved cubic pair geometry, unwitnessed zero blocks, and a positive eigenvalue whose source vertical correction is not yet controlled.

These are residual questions for the norm method. The independent [canonical moving-volume bound](canonical-moving-volume-bound.md) now closes the entire actual high-Chern minimum-selector branch used here, even with arbitrary base, and extends to $c_2(X)H\ge2H^3-8$. The norm qualifications are therefore no longer active obstructions to that branch's Hodge bound.
