# Divisorial transition and backward depth

Research date: 2026-10-16; Type III scope corrected 2026-10-27. Status: new derivation and synthesis, pending independent mathematical review. This note extends the backward method in [backward-small-transition-bound.md](backward-small-transition-bound.md) to a specified divisorial class. Its Type III cost conclusion covers the normal-conic and explicit standard nonnormal-conic cases, not arbitrary singular-centre primitive contractions. It does not assert boundedness for unrestricted divisorial ancestors.

Batch-thirty-three update: [the uniform split A_n common-contraction theorem](uniform-an-common-contraction.md) extends all-component cost control to a genuine intersecting nonprimitive family with arbitrary analytic neighborhood. Genus zero is unsmoothable, genus one is deformation-neutral, and genus at least two gives gain n(n+1)(q−1)−n at least n squared and Picard loss n. Crossings, jumping transverse type, monodromy and additional point-exceptional pieces remain outside this extension.

Batch-thirty-two update: [the full nonnormal degree-seven type-II calculation](nonnormal-seven-type-ii-miniversal.md) excludes the last primitive type-II zero-gain case. Every actual primitive type-II smoothing is positive-cost. The Type III positive-cost or deformation-neutral conclusion applies in the normal-conic and explicit standard nonnormal-conic scope. It does not complete an unrestricted primitive Type III classification or prove boundedness for unrestricted intersecting or nonprimitive divisorial ancestors.

Batch-thirty-one update: [the rational nonnormal type-III formal calculation](rational-nonnormal-type-iii-obstruction.md) excludes every smoothing of the standard rational nonnormal degree-seven conic case. Together with the conductor theorem and the normal-conic results, this gives positive cost or deformation neutrality in that specified Type III scope. [The degree-six type-II calculation](degree-six-type-ii-miniversal.md) gives gains one and two on its two components for all five singular normal surface types. The possible type-II zero-gain residual at this stage was only nonnormal degree seven; unrestricted intersecting divisorial ancestor boundedness is not proved.

Batch-thirty update: [the nonnormal conductor theorem](nonnormal-type-iii-conductor.md) extends the all-component Euler calculation to the explicit smooth-centre nonnormal conic geometry. Higher normalization genus gives positive gain and its étale elliptic case has all-component deformation neutrality; the rational degree-seven conic case was subsequently handled above. [The degree-seven type-II calculation](degree-seven-type-ii-miniversal.md) also gives gain one on every normal degree-seven smoothing. These enlarge the specified positive-cost/neutral arrows without proving unrestricted divisorial ancestor boundedness. The [source correction](ca-centre-saturation-exclusion.md#withdrawal-of-the-primitive-factor-source-claim) explains why the conic scope cannot be replaced by arbitrary nonnormal primitive Type III geometry.

## Result

Let

\[
f:X\longrightarrow Y\rightsquigarrow Z
\]

be an actual projective transition between smooth projective strict Calabi–Yau threefolds, with a primitive type-III contraction, normal exceptional divisor $E$, and image curve $C$. Set

\[
q=g(C),\qquad d=E^3,\qquad N=8(1-q)-d.
\]

The integer $N\geq0$ measures the singular fibers of the conic bundle $E\to C$. It is zero precisely when this is a smooth $\mathbf P^1$-bundle. For **every smoothing component** of $Y$,

\[
\boxed{
e(X)-e(Z)=28(1-q)-4d=4(q-1+N).
}
\tag{1}
\]

Consequently, with $a=h^{1,1}(Z)-h^{1,1}(X)$ and $g=h^{2,1}(Z)-h^{2,1}(X)$,

\[
\boxed{g=a+2(q-1+N)\geq 2q-3+2N.}
\tag{2}
\]

In particular, every such smoothing has $g\geq1$ in each of the following cases:

* $q\geq2$;
* $q=1$ and $N\geq1$;
* $q=0$ and $N\geq2$, equivalently $d\leq6$.

The genus-zero case recovers the accepted calculation in [primitive-transition.md](primitive-transition.md); the new point here is the all-component formula in every genus. No holomorphic deformation to nodes or identification of the smoothing component is required for (1).

For $q=1,N=0$, **every** smoothing is deformation equivalent to $X$ and has $(a,g)=(0,0)$, by [elliptic-scroll-smoothing-neutrality.md](elliptic-scroll-smoothing-neutrality.md). That note also proves that the normal rational case $q=N=0$, equivalently $d=8$, is unsmoothable. Thus the only normal type-III case still outside a positive-cost-or-deformation-equivalence conclusion here is $q=0,N=1$, equivalently $d=7$.

## Cotangent calculation

Write $p:E\to C$ and $j:E\hookrightarrow X$. In the normal primitive scope, relative vanishing gives $p_*\mathcal O_E=\mathcal O_C$ and the normal Stein base makes $C$ smooth. The exceptional divisor is a conic bundle with rational double points, and $f$ is the reduced-centre blowup. Thus the unrestricted historical smooth-centre assertion is not needed. The target has hypersurface singularities along $C$. The local cotangent calculation in [Gross, *Primitive Calabi–Yau Threefolds*, proof of Theorem 1.4, equation (1.4.4), PDF pp. 8–11](https://arxiv.org/pdf/alg-geom/9512002#page=8) gives

\[
0\longrightarrow j_*G\longrightarrow f^*\Omega_Y^1
\longrightarrow\Omega_X^1
\longrightarrow j_*\Omega_{E/C}^1\longrightarrow0,
\tag{3}
\]

where $G$ is invertible on $E$. The local calculation does not require $C$ to be rational. Only the subsequent degree computation in that source uses $C\simeq\mathbf P^1$; the corresponding computation for arbitrary $q$ follows below.

Put $V=I_C/I_C^2$. This is a rank-three vector bundle, with

\[
V\simeq p_*\omega_E^{-1},\qquad R^1p_*\omega_E^{-1}=0.
\]

Since $E$ has rational double points and is birationally ruled over $C$,

\[
\chi(\mathcal O_E)=1-q,\qquad
\chi(\omega_E^{-1})=d+1-q.
\]

Riemann–Roch on $C$ therefore gives

\[
\deg V=d-2(1-q).
\tag{4}
\]

The conormal sequence on $C$ identifies

\[
\det(\Omega_Y^1|_C)=\det V\otimes\omega_C=:M,
\qquad
\deg M=d-4(1-q)=:m.
\tag{5}
\]

The same restriction-and-determinant argument as in (3) then gives

\[
G\simeq\omega_E\otimes p^*M.
\tag{6}
\]

For completeness, the determinant of the restricted image of $f^*\Omega_Y^1\to\Omega_X^1$ is $\omega_E^{-1}$. Comparing it with $p^*(\det V\otimes\omega_C)$ proves (6) on the smooth locus of $E$. Both sides are invertible, and normality extends the identification across the finitely many surface singularities.

Let $k=c_1(\omega_E)$ and let $F$ denote the numerical divisor class of a fiber of $p$. Then

\[
k^2=d,\qquad kF=-2,\qquad F^2=0.
\]

Because $E$ is a Cartier divisor in smooth $X$, its cotangent complex is perfect. Its ordinary cotangent sheaf has the same class in $K$-theory: the local conormal presentation is left injective. Riemann–Roch supplies

\[
\int_Ec_2^{\mathrm{vir}}(E)=12(1-q)-d.
\tag{7}
\]

For the rank-zero class

\[
A=[\Omega_{E/C}^1]-[G]
\]

one obtains

\[
\begin{aligned}
\operatorname{ch}_1(A)&=\bigl(6(1-q)-d\bigr)F,\\
\operatorname{ch}_2(A)&=-c_2^{\mathrm{vir}}(E)-m kF.
\end{aligned}
\tag{8}
\]

Grothendieck–Riemann–Roch for $j$, whose normal line bundle is $\omega_E$, gives

\[
\begin{aligned}
\int_X\operatorname{ch}_3(j_*A)
&=\int_E\left(\operatorname{ch}_2(A)
-\frac{k}{2}\operatorname{ch}_1(A)\right)\\
&=-\bigl(12(1-q)-d\bigr)+2\bigl(d-4(1-q)\bigr)
+6(1-q)-d\\
&=2d-14(1-q).
\end{aligned}
\tag{9}
\]

Pulling the local hypersurface cotangent presentation of $Y$ back to integral $X$ preserves its left injection. Thus $[f^*\Omega_Y^1]=[Lf^*L_Y]$, and (3) identifies $j_*A$ with the difference of the cotangent classes of $X$ and $Y$. Both have first Chern class zero. Since the degree-three Chern character of such a rank-three cotangent class is $-c_3(T)/2$, equation (9) proves

\[
e(X)-e_{\mathrm{vir}}(Y)=28(1-q)-4d.
\]

A smoothing of a local complete intersection is locally complete intersection after shrinking the base. Virtual Chern numbers are constant in this flat family, so $e_{\mathrm{vir}}(Y)=e(Z)$ for every smoothing component. This proves (1).

To see $N\geq0$ geometrically, the minimal resolution of $E$ is obtained from a relatively minimal ruled surface over $C$ by $N$ blowups. Equivalently, in the notation for singular conic fibers in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants*, Lemma 3.2](https://arxiv.org/pdf/alg-geom/9707008#page=8),

\[
N=\sum_{r\geq0}a_r(r+1)+\sum_{s\geq2}b_s s.
\tag{10}
\]

Every singular fiber contributes positively. In particular, $N=0$ implies that $E\to C$ is smooth.

## Picard comparison

Rational singularities give $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$. A basis of the rational Picard group of $Y$ extends to nearby smoothing fibers and remains independent. Hence

\[
\rho(Z)\geq\rho(Y)=\rho(X)-1,
\]

as proved in the Picard comparison of [primitive-transition.md](primitive-transition.md). Thus $a\geq-1$. The strict Calabi–Yau identity $e=2(h^{1,1}-h^{2,1})$, together with (1), gives (2).

This uses only an inequality for $\rho(Z)$. In particular, it does not impose a Picard drop of one on elliptic-scroll smoothings.

For a smooth ruled divisor over a curve of genus $q>1$, the compatible nodal branch contracts $2q-2$ curves of rank one. On that branch,

\[
(a,g)=(-1,2q-3),
\]

so (2) is sharp. This is consistent with, but not needed for, the all-component argument.

The zero-cost elliptic case occurs on actual compact projective threefolds. For example, [Grzelakowski, *Type III contractions and quintic threefolds*, Theorem 3.7 and Table 2](https://arxiv.org/pdf/2010.13866#page=23) constructs the Picard-number-three threefold $X_3$ from a quintic containing a cone over a smooth plane cubic. It has a primitive contraction of the resulting smooth elliptic ruled divisor. The neutrality theorem therefore applies to its smoothings. No claim of arbitrarily long chains of such examples is needed: this one case already rules out charging every nontrivial divisorial contraction a positive amount in any potential depending only on the Hodge pair.

## Simultaneous disjoint contraction

There is a useful multiexceptional extension with an explicit hypothesis. Suppose $f:X\to Y$ contracts pairwise disjoint normal divisors $E_1,\ldots,E_k$ to pairwise disjoint curves, and each local contraction is the restriction of a primitive type-III contraction on $X$. Assume these are all exceptional loci. Put

\[
q_i=g(C_i),\quad d_i=E_i^3,\quad N_i=8(1-q_i)-d_i.
\]

The contracted curve space has rank $k$: the individual primitive rays generate it, and their independence follows by intersecting with the disjoint exceptional divisors. The cotangent contributions in (3) have disjoint supports and add. Every projective smoothing therefore satisfies

\[
\begin{aligned}
e(X)-e(Z)&=4\sum_i(q_i-1+N_i),\\
g&\geq\sum_i(2q_i-3+2N_i).
\end{aligned}
\tag{11}
\]

If every pair $(q_i,N_i)$ lies in the positive class of the result, then $g\geq k$. This statement does not factor the actual smoothing into $k$ primitive transitions. Intersecting exceptional divisors, or a contraction with larger local relative Picard rank, are outside (11).

## Canonical predecessor

The one-step predecessor argument in [backward-small-transition-bound.md](backward-small-transition-bound.md) extends to any projective smoothing with irreducible normal **canonical Gorenstein** central fiber and any smooth strict Calabi–Yau source birational to that fiber. It does not depend on the exceptional locus being small.

Indeed, the initial total space and its central Cartier divisor form a plt pair by inversion of adjunction: canonical singularities of the central fiber are klt. The relative canonical bundle is trivial, as in [relative-generic-model-replacement.md](relative-generic-model-replacement.md). The small $\mathbf Q$-factorialization and the movable, relatively big divisor MMP used there therefore apply. Their hypotheses require klt total space and a big boundary; central terminality is unnecessary. The principal central divisor and the relative canonical divisor are preserved under the small crepant modifications. Adjunction produces an irreducible normal Gorenstein canonical replacement of the central fiber, birational to the original one, with the prescribed bounded generic polarization.

Jiao's degeneration theorem then gives the same conclusion:

\[
\mathscr C\text{ birationally bounded}
\quad\Longrightarrow\quad
\operatorname{Pre}_{\mathrm{can}}(\mathscr C)
\text{ birationally bounded}.
\tag{12}
\]

The named endpoint-to-generic-fiber argument is unchanged. There is no bound on contraction rank, number of exceptional divisors, or number of relative MMP steps in this one-step assertion. The central singularities being canonical Gorenstein, the existence of an actual projective smoothing, and the boundedness of the smooth endpoint models are the relevant requirements.

## Backward consequence

Let $\mathscr F$ be a bounded algebraic collection of smooth strict Calabi–Yau threefolds and let $H$ bound their $h^{2,1}$. Allow actual transitions of the following types:

* nontrivial projective small transitions covered by [backward-small-transition-bound.md](backward-small-transition-bound.md);
* normal primitive type-III transitions in the positive class of (2), on any smoothing component;
* simultaneous disjoint contractions satisfying (11), with every local pair in that positive class;
* primitive type-II contractions on any of the positive branches proved in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md), including every branch for a smooth exceptional surface, a normal exceptional surface of degree at most five, a normal elliptic exceptional surface, or the singular degree-eight quadric cone;
* any additional canonical-Gorenstein transition class for which every allowed smoothing is separately known to have $\Delta h^{2,1}\geq1$.

Permit intervening flops, and require the terminal endpoint to be birational to a member of $\mathscr F$. Then every chain has at most $H$ transitions, because $h^{2,1}$ increases by at least one at each step. Iterating (12) at most $H$ times proves birational boundedness of all smooth vertices. Thus all their Hodge numbers are bounded.

Using the deformation-saturation result in [deformation-saturated-backward-bound.md](deformation-saturated-backward-bound.md), the same induction permits arbitrary intervening smooth deformations and flops and endpoints in the deformation-and-birational saturation of $\mathscr F$. In particular, arbitrary normal elliptic-scroll transitions, on every smoothing component, are absorbed into that saturation operation, with no positive-cost step counted. The number of positive-cost stages is at most $H$; the total number of inserted neutral arrows need not be estimated. Counting every nontrivial contraction as one unit of $h^{2,1}$ would be false.

There is also a cumulative geometric budget for the positive normal type-III divisors, including those contracted simultaneously in (11). Let $K$ be their total number along the chain. Summing (2) or (11) gives

\[
\sum_i(2q_i-3+2N_i)\leq H,
\qquad
K\leq H,
\qquad
\sum_i(q_i+N_i)\leq2H.
\tag{13}
\]

Thus neither the number of these exceptional divisors nor their total base genus and singular-fiber contribution can grow along chains with bounded terminal $h^{2,1}$. Neutral elliptic scrolls are omitted from this sum and handled by deformation saturation.

## Remaining gap

This gives an extension of the bounded-terminal theorem, not a bounded terminal catalogue or a proof of universal reachability.

The remaining normal type-III case in the original Euler calculation was rational with $d=7$. Its exact Euler difference is zero, so $g=a$ on any hypothetical smoothing. Normal rational $d=8$ is unsmoothable by the independent deformation argument in the elliptic-scroll note. Gross's sufficient smoothability theorem in the normal rational scope does not settle degrees seven and eight; their nonsmoothability requires the separate companion arguments. No negative-gain actual example is supplied here. Singular-centre nonnormal primitive contractions remain outside the conic calculation.

For arbitrary type-II smoothing components, the companion note proves nonnegative gain. The singular degree-eight quadric cone has gain one on every branch, by the [local contraction classification](quadric-cone-local-classification.md) and [all-component quotient smoothing theorem](quadric-cone-quotient-smoothing.md). The remaining possible zero cases have singular normal exceptional degree six or seven, or nonnormal degree seven, and satisfy exactly

\[
b_3(F)=0,\qquad b_2(F)=b_2(E)-1\leq2.
\]

Their existence is not asserted. Such a step would lower $h^{1,1}$ by one without changing $h^{2,1}$, so it could not be absorbed as a smooth deformation and could not be assigned a unit cost. Singular-centre nonnormal Type III divisors and general intersecting multiexceptional contractions require additional analysis beyond the present conic calculations; the standard smooth-centre nonnormal case is covered by the companion conductor theorem.

Finally, [Gross, Theorem 3.4, PDF pp. 23–24](https://arxiv.org/pdf/alg-geom/9512002#page=23) suggests a different route: compressing suitable directed chains to one canonical degeneration, using fourfold birational modifications. His induction selects a general smooth fiber and a contraction there. The present note does not use it to compress arbitrary prescribed chains with named endpoints or arbitrary changes of smoothing component. Such a compression statement needs those compatibility issues resolved before it can replace the finite-depth argument.
