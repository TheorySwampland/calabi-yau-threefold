# Bounded potential and boundary flux

Date: 2026-10-28. Status: new pluripotential cutoff criterion with a complete argument; awaiting independent review. The earlier metric-extraction notes are frozen. This note supplies a local input for the next global obstruction and does not claim that arbitrary unpolarized limits possess local potentials.

## Result

A bounded plurisubharmonic potential on an actual isolated analytic end is enough. No continuity at the missing point, curvature decay, conical coordinate, derivative estimate, or projective compactification is needed.

More precisely, suppose a smooth Kähler form \(\omega\) on a punctured normal analytic germ \(V\setminus\{p\}\) has a single potential \(\varphi\), bounded above and below near \(p\), with

\[
\omega=dd^c\varphi.
\]

For any sufficiently small relatively compact neighborhood \(V_r\) with smooth boundary in the regular locus, the outward boundary flux is

\[
\int_{\partial V_r}d^c\varphi\wedge\omega^2
=\int_{V_r\setminus\{p\}}\omega^3.
\tag{1}
\]

It therefore tends to zero as \(V_r\) shrinks to \(p\). The integral on the right is locally finite as a consequence of boundedness itself. The proof passes to a resolution and uses the Bedford–Taylor measure, which has no mass on the exceptional analytic set.

For a compact complex threefold with finitely many such ends, cutoff of these potentials constructs a smooth compactly supported closed two-form \(\eta\) on the regular part satisfying

\[
\int\eta\wedge\omega^2=\int\omega^3>0.
\tag{2}
\]

Thus the regular part has a compact integral four-cycle with nonzero Kähler-square period. This is the input needed by the frozen [four-period quantization lemma](metric-selector.md#four-period-quantization).

## Primary input

Only the following standard pluripotential statements enter the proof.

* [Demailly, *Complex analytic and differential geometry*, Chapter I, Theorem 5.24](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/agbook.pdf): a plurisubharmonic function on the complement of a closed pluripolar set extends across it if locally bounded above there. Applying this on a resolution to a function bounded on both sides gives a locally bounded extension.
* [Bedford–Taylor, *A new capacity for plurisubharmonic functions*, Acta Math. 149 (1982), equation (2.1), Theorems 2.1, 2.4 and 2.10](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf): locally bounded plurisubharmonic potentials have positive closed wedge products, locally finite mass, the recursive identity \((dd^cu)^k=dd^c(u(dd^cu)^{k-1})\), and compatible decreasing approximation.
* [The same paper, Definition 3.1 and Theorem 6.9](https://www.math.stonybrook.edu/~ebedford/PapersForM655/BTNewCapacity.pdf): pluripolar sets have zero relative capacity. After rescaling a bounded potential into \([0,1]\), the capacity definition shows directly that its top Monge–Ampère measure does not charge a pluripolar set.

These are statements for locally bounded potentials, not only continuous potentials. Analytic subsets are locally pluripolar. All subsequent integration-by-parts identities below are deduced from the recursive current identity; no trace theorem at the singular point is assumed.

## Local flux identity

Fix any convention for \(d^c\) for which \(dd^c\varphi=\omega\); all formulas use that same convention. Let \(V\) be a sufficiently small normal analytic threefold neighborhood with isolated singular point \(p\), and let \(\varphi\) be plurisubharmonic on \(V^*=V\setminus\{p\}\), bounded in absolute value near \(p\), with \(dd^c\varphi=\omega\) there in the current sense. The potential is smooth on \(V^*\): its Euclidean Laplacian in any regular coordinate chart is the smooth trace of \(\omega\), so elliptic regularity applies.

Take a proper resolution

\[
\pi:\widetilde V\longrightarrow V,
\qquad E=\pi^{-1}(p),
\]

which is biholomorphic away from \(E\). The pullback \(\varphi\circ\pi\) extends uniquely to a bounded plurisubharmonic function \(\widetilde\varphi\) across the analytic set \(E\). Put

\[
T=dd^c\widetilde\varphi,
\qquad \mu=T^3.
\tag{3}
\]

The Bedford–Taylor construction makes \(T^2\) a positive closed current and \(\mu\) a locally finite positive measure. On \(\widetilde V\setminus E\) they agree with \(\pi^*\omega^2\) and \(\pi^*\omega^3\). Moreover

\[
\mu(E)=0.
\tag{4}
\]

For completeness, cover a compact part of \(E\) by finitely many coordinate balls. On each ball choose constants \(a<b\) bounding \(\widetilde\varphi\), and rescale to \(v=(\widetilde\varphi-a)/(b-a+1)\in[0,1]\). The measure \((dd^cv)^3\) is bounded above, on Borel sets, by the relative capacity used in Definition 3.1. Theorem 6.9 gives zero capacity to the analytic set in that chart. Scaling back and summing proves (4).

Let \(V_r\Subset V\) contain \(p\), with smooth boundary \(M_r\subset V^*\), and put \(\widetilde V_r=\pi^{-1}(V_r)\). Its boundary is smooth and disjoint from \(E\). Define the degree-five current

\[
S=d^c\bigl(\widetilde\varphi T^2\bigr).
\]

The recursive definition gives

\[
dS=T^3=\mu.
\tag{5}
\]

Near the boundary, every object is smooth and

\[
S=d^c\widetilde\varphi\wedge T^2.
\]

Apply (5) to smooth cutoffs approaching the characteristic function of \(\widetilde V_r\), with all cutoff variation confined to a thin smooth boundary collar. The current is smooth on that collar, and the measure gives the boundary zero mass. Ordinary collar integration therefore gives

\[
\mu(\widetilde V_r)
=\int_{\partial\widetilde V_r}d^c\widetilde\varphi\wedge T^2
=\int_{M_r}d^c\varphi\wedge\omega^2.
\tag{6}
\]

Equation (4) identifies the left side with the volume integral over \(V_r\setminus\{p\}\), proving (1). In particular the flux is nonnegative, even though the integrand need not have a pointwise sign on an arbitrary boundary.

For a nested cofinal sequence \(V_r\downarrow\{p\}\), properness gives \(\widetilde V_r\downarrow E\). Local finiteness and (4) imply

\[
\lim_{r\to0}\int_{M_r}d^c\varphi\wedge\omega^2
=\lim_{r\to0}\mu(\widetilde V_r)
=\mu(E)=0.
\tag{7}
\]

The argument needs no smooth metric distance sphere. After embedding the analytic germ into a Euclidean ball, choose regular values of the restricted squared Euclidean radius; Sard's theorem gives smooth boundaries in \(V^*\) along a sequence tending to the point. Alternatively choose any smooth nested neighborhoods of the exceptional set on the resolution whose boundaries lie outside it. Equation (6) holds for every such neighborhood and is independent of the chosen boundary shape.

## Smooth compact-support construction

Suppose \(Y\) is a compact normal complex threefold, its singular set \(P=\{p_1,\ldots,p_m\}\) is finite, and \(U=Y\setminus P\) has a smooth Kähler form \(\omega\). Around each \(p_a\), assume a single bounded plurisubharmonic potential \(\varphi_a\) for \(\omega\) on a punctured neighborhood. The neighborhoods can be chosen disjoint.

Choose smooth cutoffs \(\chi_a\) supported in those neighborhoods and equal to one near \(p_a\). They can be constructed from ambient coordinate radii. On \(U\), set

\[
\eta=\omega-dd^c\left(\sum_a\chi_a\varphi_a\right)
=\omega-d\left[d^c\left(\sum_a\chi_a\varphi_a\right)\right].
\tag{8}
\]

Since \(\varphi_a\) is smooth on the punctured neighborhood and \(dd^c\varphi_a=\omega\), the form \(\eta\) is smooth, closed, and identically zero near every missing point. It is therefore compactly supported in \(U\). This construction uses the actual potential; it is not merely a claim that an unspecified primitive exists.

There are two equivalent proofs of its pairing.

First exhaust \(U\) by deleting the small neighborhoods \(V_{a,r}\) used above. Their boundaries have the opposite orientation as boundary components of the exhausted core. Stokes gives

\[
\int_U\eta\wedge\omega^2
=\lim_{r\to0}\left[
\int_{U\setminus\bigcup_a V_{a,r}}\omega^3
+\sum_a\int_{\partial V_{a,r}}d^c\varphi_a\wedge\omega^2
\right]
=\int_U\omega^3.
\tag{9}
\]

The sign in front of the outward cap flux is positive. Equation (7) makes the flux terms vanish. Local finiteness near each point and compactness away from them show that the total volume is finite; positivity of the Kähler form makes it strictly positive.

Second, take a compact resolution \(\pi:\widetilde Y\to Y\). The local currents \(dd^c\widetilde\varphi_a\) glue to \(\pi^*\omega\) off the exceptional set, producing a global positive closed \((1,1)\)-current \(T\) with locally bounded potentials. Lift the cutoffs to be constant one near the exceptional set and put \(F=\sum_a\chi_a\widetilde\varphi_a\). Then

\[
\alpha=T-dd^cF
\]

is a smooth closed two-form, zero near the exceptional set, and agrees with the lift of \(\eta\). Locally near the exceptional set the Bedford–Taylor recursion, and elsewhere ordinary smooth calculus, give the global identity

\[
\alpha\wedge T^2=T^3-dd^c(FT^2).
\tag{10}
\]

Integrating the derivative current over the compact manifold gives zero. Since \(T^3\) has no exceptional mass,

\[
\int_U\eta\wedge\omega^2
=\int_{\widetilde Y}\alpha\wedge T^2
=\int_{\widetilde Y}T^3
=\int_U\omega^3>0.
\tag{11}
\]

This second proof avoids all boundary regularity and convergence-of-flux questions. The resolution need not be projective or Kähler: the current identities and the local Bedford–Taylor construction are valid on a complex manifold.

If \([\omega^2]=0\in H^4(U;\mathbf R)\), choose a smooth three-form \(\lambda\) with \(d\lambda=\omega^2\). Compact support of \(\eta\) would give

\[
\int_U\eta\wedge\omega^2
=\int_Ud(\eta\wedge\lambda)=0,
\]

contradicting (11). Thus \([\omega^2]\ne0\). Equivalently the Poincaré dual of \([\eta]\in H_c^2(U;\mathbf R)\) is a compactly supported four-homology class with positive pairing. Real singular homology is generated by integral classes after tensoring with \(\mathbf R\), so one compact integral four-cycle has nonzero period.

## Scope and a sharp distinction

Boundedness here means bounded above **and below on a whole neighborhood of the missing point**. Being locally bounded on each compact subset of the punctured regular locus is automatic for a smooth potential and does not suffice. Continuity at the singular point is unnecessary. The finite-volume assumption is redundant once the bounded analytic potential is supplied.

For comparison, an upper bound alone allows nonzero residual flux even with finite punctured volume. On \(\mathbf C^3\setminus\{0\}\), take

\[
\varphi(z)=\log|z|^2+|z|^2,
\qquad \omega=dd^c\varphi.
\]

The logarithmic term is semipositive and the Euclidean term is strictly positive, so \(\omega\) is Kähler. If \(a=d^c\log|z|^2\) on the unit sphere and \(c=\int_{S^5}a\wedge(da)^2>0\), radial identification gives

\[
\int_{|z|=r}d^c\varphi\wedge\omega^2
=c(1+r^2)^3\longrightarrow c.
\tag{12}
\]

The punctured volume inside radius \(R\) is \(c((1+R^2)^3-1)\), which is finite. Thus finite volume does not remove a logarithmic residue. This example is not Ricci-flat and is not a counterexample to the bounded-potential statement.

The local proof also explains the actual missing geometric input. A formal potential on a tangent cone, a potential defined only on disjoint annuli, or local potentials on many charts along a compact singular curve need not give a single potential on the required punctured end. The compact-support construction needs that global exactness near each removed component. Isolated analytic points with the stated bounded potentials provide it; generic transverse ADE tangent cones alone do not.
