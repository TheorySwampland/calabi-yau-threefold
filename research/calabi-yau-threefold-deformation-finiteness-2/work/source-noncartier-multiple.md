# Source transport controls every multiple non-Cartier fixed prime

Date: 2026-10-28. Status: new deduction in the retained actual nodal ideal-kernel sector, awaiting independent review. The frozen [node-retention theorem](source-stable-map-tail.md) and [Hilbert-tail completion](source-tail-hilbert-limit.md) are used as given. Earlier notes remain unchanged.

## Result

Let \(S\subset Y\) be the full normal integral divisorial transposed fiber at a noncommon source point \(x\). Thus its surface multiplicity is one. Keep the actual residual lci curve \(C\), the bounded parameter polarization \(H\), and the actual Cartier tangent divisor

\[
A=M+F,\qquad F=\sum_R n_RR,
\qquad HA\le K,
\qquad \lambda=\mathcal O_S(S+A)\text{ nef}.
\tag{N1}
\]

The moving divisor \(M\) and fixed primes \(R\) may be Weil rather than Cartier. For a fixed prime outside \(C\), the actual node geometry gives \(\lambda R=0\).

**Theorem.** The support divisors and actual transformed point objects are bounded in the original parameter frame in each of the following two cases:

* The residual curve \(C\) meets \(S\) properly.
* The whole residual scheme \(C\subset S\) is an effective Cartier divisor.

There is no Cartier or \(\mathbf Q\)-Cartier hypothesis on any fixed prime, including primes of coefficient at least two. The theorem holds for all \(1\le b\le49\) in the supplied actual-kernel sector.

The new point is an actual source-transport inequality. If a branch of the original node over an integral fixed parameter curve \(R\not\subset C\) lies in the nonflat locus \(\Sigma\), then

\[
\boxed{AR\ge0.}
\tag{N2}
\]

This does not use the multiplicity \(n_R\), a Cartier index, a component adjunction formula, or a bound on the node smoothing order. Moving the source point along the fixed branch replaces those missing local bounds.

## Why bounded coefficients alone are insufficient

A bounded nonreduced Cartier curve can lie on normal surfaces with unbounded support-equation defect, even when its reduced prime has Cartier index two. In the smooth local ambient threefold with coordinates \((x,y,z)\), put

\[
S_m=(x^2+y^2+xz^m=0),\qquad R=(x,y),\qquad A=(x)|_{S_m}.
\tag{N3}
\]

Then \(S_m\) is a normal \(A_{2m-1}\) surface germ, \(A=2R\), and the embedded curve has the fixed ideal \((x,y^2)\), independent of \(m\). Along \(R\),

\[
d(x^2+y^2+xz^m)|_R=z^m\,dx.
\tag{N4}
\]

Thus the support conormal loses order \(m\) at the origin. The reduced prime has index two, but the relevant defect is still unbounded. The [local algebra companion](source-noncartier-multiple-algebra.md) derives the numerical correction and gives a local nodal incidence realizing the same defect with a constant nonflat kernel branch.

This is a local comparison, not a counterexample to the actual projective ideal-kernel theorem. It identifies why an index argument or a bounded ribbon filtration alone would not prove the desired estimate. The projectivity of \(R\) and the full source family enter the replacement below.

## Transport the full divisor along the fixed source branch

Suppose a branch at the original node \(x\) lies, for general parameter in \(R\), in a source component contained in \(\Sigma\). There are only finitely many curve components of \(\Sigma\) and finitely many branches at \(x\), so one fixed integral source curve \(\Gamma\subset\Sigma\) supplies this branch generically. Closedness of the incidence gives

\[
\Gamma\times R\subset\mathcal Z.
\tag{N5}
\]

Normalize \(\Gamma\) at the chosen branch over \(x\), and let \(T\) be its local DVR, with special point \(0\) and generic point \(\eta\). The branch is immersed because it is a branch of an ordinary node. Its generic source point is noncommon and nonflat.

Close the generic full divisorial fiber in the regular product \(Y\times T\), retaining its multiplicities, and denote that horizontal Cartier divisor by \(\mathcal S\). It is flat and proper over \(T\). Its special divisor is a nonzero subdivisor of the full special fiber. Since that full divisorial fiber is the integral multiplicity-one \(S\),

\[
\mathcal S_0=S.
\tag{N6}
\]

Concretely, the special cycle is \(mS\) for \(m\ge1\), and inclusion in the actual fiber, whose generic vanishing order along \(S\) is one, forces \(m=1\). This is the same horizontal divisor argument as the retained nonflat-arc specialization, but here its divisor line is kept throughout the transport.

Near the generic point of \(R\) and the special point of \(T\), factor the incidence equations through \(\mathcal S\):

\[
f_t=h_ta_t,\qquad g_t=h_tb_t.
\tag{N7}
\]

At \(t=0\), the pair \((a_0,b_0)\) is the actual residual pair up to units. Since \(R\not\subset C\), one coefficient is a unit at its generic point. That coefficient remains a unit locally in the total family. Both incidence equations vanish on \(R\times T\) by (N5), so their common factor \(h_t\) must vanish there. Consequently

\[
R_\eta\subset S_\eta,
\qquad R_\eta\not\subset C_\eta.
\tag{N8}
\]

The line \(\mathcal O(\mathcal S)|_{R\times T}\) also shows

\[
S_\eta R_\eta=SR.
\tag{N9}
\]

This is transport on the one original parameter variety, not passage to a birationally modified frame.

## Degree-zero minors trivialize the transported conormal

Pull the original invertible relative dualizing sheaf \(\omega_{\mathcal Z/Y}\) to \(R\times T\) using (N5). Its degree on the constant parameter curve is unchanged by source transport. At \(0\) it is the degree-zero line \(\lambda|_R\), so its generic restriction \(\lambda_\eta\) has degree zero as well.

Let \(\nu:\overline R\to R\) be the normalization. The actual rank-two source conormal at \(\eta\) has a gradient map

\[
E_\eta|_{R_\eta}\longrightarrow
T_\eta^*X\otimes\mathcal O_{R_\eta},
\qquad \det E_\eta=\lambda_\eta^{-1}.
\tag{N10}
\]

Its generic rank is two. Indeed, a reduced nodal original curve has only finitely many nodes on its component \(\Gamma\); the relative singular locus cannot contain the whole two-dimensional product \(\Gamma\times R\).

After pullback to the smooth projective \(\overline R_\eta\), some maximal minor of (N10) is a nonzero section of the degree-zero line \(\nu^*\lambda_\eta\). It has no zero and trivializes that line. Every other minor is a constant multiple of it. Hence the Plücker image is one fixed two-plane, and the entire conormal bundle becomes trivial:

\[
\nu^*(E_\eta|_{R_\eta})\simeq\mathcal O_{\overline R_\eta}^{\oplus2}.
\tag{N11}
\]

The actual parameter conormal map remains generically nonzero by (N7)–(N8):

\[
E_\eta|_{R_\eta}\longrightarrow\mathcal O_{R_\eta}(-S_\eta).
\tag{N12}
\]

After normalization, (N11)–(N12) give a nonzero global section of \(\mathcal O_{\overline R_\eta}(-S_\eta)\). Thus \(-S_\eta R_\eta\ge0\). Since \(\lambda R=(S+A)R=0\), equation (N9) yields

\[
AR=-SR=-S_\eta R_\eta\ge0,
\]

proving (N2). The [transport companion](source-noncartier-multiple-hessian.md) records the full argument and its hypotheses. Normality of \(S\) is not needed for this transport lemma itself; it enters the numerical summation below.

## Every fixed prime now has a lower intersection bound

For any reduced fixed prime \(R\not\subset C\), there are two exhaustive alternatives at the generic original node.

* At least one branch component lies in \(\Sigma\). Source transport gives \(AR\ge0\).
* Both branch components meet the ordinary source open. The frozen node-retention theorem bounds the full symbolic smoothing order by one uniform \(B_{\mathrm{map}}\). The [bounded symbolic-jet theorem](source-pencil-discriminant.md#result) then gives \(AR\ge-aHR\) for one uniform \(a=a(B_{\mathrm{map}})\ge0\).

The second theorem applies to a reduced integral curve in the bounded embedded family; it requires neither a smooth curve nor a Cartier prime on \(S\). Its smoothing-line correction is \(\mathcal O_R(A-D_R)\) with \(D_R\ge0\), so finite residual contact has the favorable sign. Therefore

\[
\boxed{AR\ge-aHR\quad\text{for every fixed prime outside }C.}
\tag{N13}
\]

The coefficient \(n_R\) never entered this dichotomy. This removes the specific multiply occurring non-Cartier gap without imposing any index bound.

## Sum on the normal support

For a moving Weil divisor on a normal surface, the retained Mumford numerical-intersection argument gives \(AM\ge0\): two general moving members have no common prime, and intersections of distinct effective primes are nonnegative. Since the full \(A\) is Cartier, its pairing with a prime is the actual line-bundle degree, so

\[
A^2=AM+\sum_Rn_RAR.
\tag{N14}
\]

If \(C\) meets \(S\) properly, every fixed prime is outside \(C\), and (N13) gives

\[
\boxed{A^2\ge-a\sum_Rn_RHR\ge-aK.}
\tag{N15}
\]

Outside the already bounded complete-system surface-image case, the retained residual estimate is \(SC\le K+2\). With \(0\le b_A\le b\), the actual curve pairing and the normal nef shift give

\[
\begin{aligned}
S\gamma&=2b_A-A^2+SC\le2b+aK+K+2,\\
H^2S+3H^3&\le18d^2(3d+S\gamma).
\end{aligned}
\tag{N16}
\]

Thus one bound for the proper-residual sector is

\[
\boxed{H^2S\le
\max\left\{K^2,\ 18K^2(3K+2b+aK+K+2)\right\}.}
\tag{N17}
\]

If the whole residual scheme \(C\subset S\) is effective Cartier, the retained residual-normal theorem bounds \(AR\) on every reduced prime inside \(C\). Enlarge \(a\) to include this bound and apply (N13) only outside \(C\). Equation (N15) still follows. Using \(SC\le K^2/16\) instead gives, with the already bounded complete-system case included,

\[
\boxed{H^2S\le
\max\left\{K^2,\ 18K^2\left(3K+2b+aK+\frac{K^2}{16}\right)\right\}.}
\tag{N18}
\]

If the actual tangent system is zero, the established passive-support theorem already supplies its degree bound. The full support-degree criterion then bounds all torsion lines, residual schemes, and actual extension point objects. This proves the stated theorem.

Compared with the frozen tail bound, the multiple-component adjunction term \(2K(K-3)_+\) is no longer needed: (N13) controls each actual Cartier pairing \(AR\) directly.

## The normality-free input for an integral support

The transport proof above needs only integrality and multiplicity one of the full support; it never uses normality of \(S\). The other side of the fixed-prime dichotomy also extends without normality. Here is the precise dependency check on the [symbolic-jet theorem](source-pencil-discriminant.md).

For an integral fixed \(R\not\subset C\), the source gradient has rank one at its generic point and hence everywhere on reduced \(R\), since the rank condition is closed and original nodalness excludes rank zero. Its kernel is a line subbundle of \(E|_R\). The torsion-line map \(\mathcal O_R(-A)\to E|_R\) lands in that kernel and is generically nonzero. Its zero divisor is the same finite effective Cartier \(D_R\), giving the intrinsic smoothing line

\[
\mathcal L_R\simeq\mathcal O_R(A-D_R).
\tag{N19}
\]

No normality or regularity of \(S\) along \(R\) is needed for these vector-bundle statements.

At the generic point of \(R\), a unit residual coefficient permits generators with \(f(0,y)=h(y)\), \(g(0,y)=0\), even if \(h\) has zero differential because \(S\) is nonnormal there. The nonzero source derivative of \(f\) can be eliminated. The remaining equation has a nondegenerate binary source node Hessian. Its critical value satisfies \(\Delta=d\Delta=0\) along \(R\): the original value \(g(0,y)\) vanishes identically and its whole source derivative vanishes on \(R\). Thus the generic symbolic order is still at least two. This reasoning uses a source implicit-function step, not \(h\) as a smooth parameter coordinate.

The formal discriminant line, its symbolic leading section, and the finite-type bounds for normalized symbolic layers concern only the integral curve \(R\) in the smooth ambient \(Y\). Their proofs are unchanged. Hence bounded node order still implies

\[
AR\ge\deg D_R-aHR\ge-aHR
\tag{N20}
\]

for a multiple or non-Cartier fixed prime on an integral nonnormal support as well.

There is also a direct replacement for the moving-part positivity. For each prime component \(P\) of the moving cycle of a general tangent divisor, choose another Cartier tangent divisor \(A'\sim A\) that does not contain \(P\). Restricting its defining section gives a nonzero section of \(\mathcal O_P(A)\), so \(AP\ge0\). Summing over the moving cycle gives \(AM\ge0\) without defining a self-intersection of a moving Weil divisor. Therefore the cycle identity (N14) and bound (N15) also hold on integral nonnormal supports.

These are precisely the transport, symbolic-jet, and intersection inputs for the broader integral-support completion in [source-conductor-movement.md](source-conductor-movement.md), combined with the uniform nef shift and residual estimates of [source-active-normalization.md](source-active-normalization.md). The explicit constants (N17)–(N18) above retain the earlier normal-support shift; the broader theorem uses its own uniform shift constant.

## Remaining boundary

The full special support must be integral and have multiplicity one. A reducible or nonreduced full surface can let the transported horizontal divisor specialize to only part of the support, so (N6) is not asserted there. If \(R\subset C\), the unit residual coefficient used in (N7) is unavailable; those primes are included only under the separate whole-contained-Cartier residual theorem. General mixed residual schemes are not covered.

The new normality-free argument above supplies the fixed-prime and moving-cycle inputs for integral nonnormal supports; the broader nef shift and final numerical bound are recorded in the linked companion notes. Reducible or nonreduced full supports and arbitrary contained or mixed residual schemes still require additional conclusions. Universal existence of the ideal-kernel presentation and the unrestricted exact smooth-projective Calabi–Yau threefold deformation-finiteness proposition remain unresolved.
