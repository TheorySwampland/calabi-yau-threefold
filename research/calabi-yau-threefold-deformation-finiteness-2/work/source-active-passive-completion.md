# The active–passive support-degree criterion

Date: 2026-10-28. Status: a unified reduction for arbitrary reducible and nonreduced full support, with complete arguments at the stated inputs; awaiting independent review. The remaining residual Euler characteristic and mixed-branch variation are not claimed uniformly bounded.

## Result

Passive separation now has a precise interface with the regular divided tangent curve. It does not require treating that residual surface as a new transformed point support.

Write

\[
S=D+R,
\qquad A=A_R,
\qquad
\lambda|_R\simeq\omega_R(A+2D).
\tag{1}
\]

Here \(D\) is the maximal common divisorial vanishing of the actual tangent system, and \(A\) is the zero curve of a regular divided section on the full Cartier scheme \(R\). The [frozen separation theorem](source-nonreduced-passive-separation.md) bounds \(D\) and \(A\), retains all their multiplicities, proves \(HC\le K\), and gives one uniform \(q\) such that \(S+qH\) is nef.

The new intersection calculation reduces full support degree to the single expression

\[
\boxed{\chi(\mathcal O_C)-A^2+
\mathfrak q_{\mathrm{mix}}(S).}
\tag{2}
\]

The term \(\mathfrak q_{\mathrm{mix}}\), defined below, occurs only on passive components removed completely from \(R\), and only when their original node has one branch in \(\Sigma\) and one ordinary branch. All passive-contained residual intersections and all shared passive restrictions are already controlled.

There is also a geometric version. An upper bound for \(\chi(\mathcal O_C)\), together with a uniform degree bound for the remaining one-\(\Sigma\)/one-ordinary projective tangent maps on the bounded curves specified below, bounds the whole support. Both the active fixed-curve error and the omitted passive-pencil error are instances of that same branch-variation problem.

Bounded \(D\) alone does not justify using the regular-support algebra on \(R\). The nef line is the line in (1); \(\lambda(-2D)\) has not been shown nef, and the actual extension remains attached to \(S\). The [algebra companion](source-active-passive-algebra.md) records the bounded annihilator and the remaining cohomology terms without making those substitutions.

## The retained data with every twist

Set

\[
\alpha=\deg(\lambda|_A),\qquad
\beta=\deg\lambda_C,
\qquad \lambda_C\simeq\omega_C(2S).
\]

The separation identities are

\[
\gamma=[A]+[C]-D^2,
\qquad
HA+HC\le K,
\qquad
\alpha+\beta=2b,
\qquad \alpha,\beta\ge0.
\tag{3}
\]

The curve is bounded because its true adjunction formula is

\[
\omega_A\simeq\lambda|_A(-2D),
\qquad
\chi(\mathcal O_A)=DA-\frac\alpha2.
\tag{4}
\]

Thus \(DA\) is bounded, but neither the sign nor the degree contribution of \(D\) is discarded. Likewise

\[
SC=\chi(\mathcal O_C)+\frac\beta2.
\tag{5}
\]

The universal shift gives the useful lower bound

\[
\chi(\mathcal O_C)\ge-qK-b.
\tag{6}
\]

An additional upper bound for this Euler characteristic therefore bounds the full embedded residual schemes, including their nilpotents, by their finite list of Hilbert polynomials. A bound on \(HC\) alone would not give that conclusion.

## Passive intersection is mostly already controlled

Write \(D=\sum_P\nu_PP\). Every \(P\) is a reduced passive prime from a bounded family, and the coefficients \(\nu_P\) are bounded. Its actual residual correction and gradient line are

\[
D_P=C\cap P,
\qquad
M_P=\mathcal O_P(S+D_P),
\qquad M_P\text{ generated and nef},
\qquad M_P^2=0.
\tag{7}
\]

The exact intersection argument in [the companion](source-active-passive-intersection.md#the-chern-identity-along-a-passive-prime) gives

\[
\boxed{S^2P=PC,
\qquad 2S D_P=-PC-D_P^2.}
\tag{8}
\]

All quantities on the right are bounded because \(P,D_P\) are bounded and \(HC\le K\). Together with the nef shift, (8) bounds the full weighted cycle of residual components contained in passive primes; it does not merely bound its reduction.

If \(P\) also remains a component of \(R\), restriction of the regular divided section gives an effective Cartier divisor \(A_P=A|_P\) with \(HA_P\le K\). The Cartier-line transfer theorem and the boundedness of \(P\) bound \(\mathcal O_P(A)\). Since \(\lambda|_P\) is two-torsion,

\[
\mathcal O_P(S)\simeq
\lambda|_P\otimes\mathcal O_P(-D-A)
\tag{9}
\]

is bounded too. Every contribution to \(SD^2\) involving such a shared passive prime is consequently bounded.

For a prime removed completely from \(R\), the diagonal term is

\[
SP^2=K_P M_P-K_P D_P,
\tag{10}
\]

using adjunction in smooth \(K\)-trivial \(Y\). The second term is bounded. The cross terms in \(SD^2\) have a uniform lower bound because \(P P'\) is an effective bounded curve cycle and \(S+qH\) is nef.

The remaining diagonal contribution is therefore measured by

\[
\mathfrak q_{\mathrm{mix}}(S)=
\sum_{P\in\mathcal P_{\mathrm{mix}}}
\nu_P^2\max\{0,-K_P M_P\},
\tag{11}
\]

where \(\mathcal P_{\mathrm{mix}}\) consists of fully removed passive primes with exactly one original branch in \(\Sigma\) and one branch whose component meets the ordinary source open.

The restriction to this branch type is justified in [the passive two-branch analysis](source-active-passive-intersection.md#the-two-branch-alternatives-on-a-passive-prime). Two \(\Sigma\)-branches have constant tangent plane, so \(M_P\) is trivial. Two ordinary branches retain their full node path over the DVR at the generic point of \(P\); the bounded stable-map graph bounds the node discriminant order. The global passive discriminant identity then bounds \(HM_P\), and hence \(|K_PM_P|\). Neither assertion invokes full-support regularity.

Consequently one uniform constant \(B_D\) satisfies

\[
\boxed{-SD^2\le B_D+\mathfrak q_{\mathrm{mix}}(S).}
\tag{12}
\]

This is the exact place where a bounded effective \(D\) by itself would have been insufficient: its self-intersection is paired with the still unknown divisor \(S\).

## One numerical completion criterion

On \(A\), equation (1) gives

\[
SA=\alpha-DA-A^2.
\]

Intersect (3) with \(S\) and use (5):

\[
\boxed{
S\gamma=b+\frac\alpha2-A^2+
\chi(\mathcal O_C)-DA-SD^2.
}
\tag{13}
\]

All terms except the three in (2) are now bounded above at the required sign. Thus a constant \(B\), depending only on the retained bounded frame, satisfies

\[
S\gamma\le2b+B+
\chi(\mathcal O_C)-A^2+\mathfrak q_{\mathrm{mix}}(S).
\tag{14}
\]

**Completion criterion.** If the expression in (2) is at most \(L\) for the collection under consideration, then

\[
\boxed{H^2S\le
18K^2\bigl(2b+B+L+qK\bigr).}
\tag{15}
\]

Indeed apply the retained all-genus nef-functional estimate to \(S+qH\). The whole-support completion theorem then bounds the actual transformed point objects. It retains the original torsion line, residual schemes, and extension classes on \(S\).

One can replace \(\chi(\mathcal O_C)\) in (2), up to a bounded error, by the \(S\)-degree of residual components not contained in any passive prime, because (8) already bounds the other components and \(\beta\le2b\). This is sometimes a more geometric form of the same criterion; no residual multiplicity is removed.

## The active fixed-curve term

Assume for this section that \(\chi(\mathcal O_C)\) has a uniform upper bound. Equation (6) then makes \(C\) bounded. The remaining \(A^2\) estimate can be organized without any additional multiplicity format.

Write the cycle of a general divided tangent divisor as

\[
[A]=M+\sum_Z n_Z[Z],
\]

with \(M\) the moving cycle and \(Z\) the reduced fixed primes. A second general divided section avoids each moving prime, so \(AM\ge0\). This uses only that the divided section is regular on the full \(R\), and retains every \(n_Z\).

There are three already controlled kinds of fixed prime.

* If \(Z\) lies in a passive prime \(P\) that remains a component of \(R\), equation (9) and the bounded Cartier line \(\mathcal O_P(A)\) give a uniform lower bound for \(AZ\). A curve meeting a completely removed passive prime is not placed in this case merely because it lies in \(D\).
* If \(Z\subset C\), the actual dualizing restrictions give

    \[
    \mathcal O_Z(A)\simeq
    \omega_C|_Z\otimes\mathcal O_Z(S-D).
    \tag{16}
    \]

    Boundedness of \(\omega_C\), the nef shift for \(S\), and boundedness of \(D\) give \(AZ\ge-cHZ\). This is the frozen mixed-residual-line argument with its extra \(-D\) retained.
* For every remaining \(Z\not\subset C\), the original tangent determinant vanishes on \(Z\). If \(Z\not\subset D\), this follows from the fixed divided system; if \(Z\subset D\), it follows from the common vanishing itself. Two ordinary node branches give the retained bounded symbolic-order estimate for the intrinsic line \(\mathcal A=\lambda\otimes\omega_S^{-1}\). Two \(\Sigma\)-branches give the exact effective residual-contact line in [source-two-branch-incidence.md](source-two-branch-incidence.md). Since

    \[
    \mathcal O_Z(A)\simeq\mathcal A|_Z\otimes\mathcal O_Z(-D),
    \tag{17}
    \]

    both estimates change only by a bounded degree.

In the third case the sole remaining branch configuration has exactly one \(\Sigma\)-branch. The new [one-fixed-branch formula](source-two-branch-support.md#one-fixed-branch-leaves-one-projective-tangent-map) gives

\[
\deg\mathcal A|_Z=\operatorname{length}D_Z-j_Z,
\qquad
j_Z=\deg\psi_Z\ge0,
\tag{18}
\]

where \(D_Z=C\cap Z\) is the retained Cartier contact and \(\psi_Z\) is the projective direction of the other tangent line modulo the fixed source tangent line. Hence

\[
AZ\ge-j_Z-c_DHZ.
\tag{19}
\]

Let \(\mathcal Z_{\mathrm{mix}}\) be those remaining fixed primes. Summing, and using \(HA\le K\), gives one uniform \(B_A\) such that

\[
\boxed{-A^2\le B_A+
\sum_{Z\in\mathcal Z_{\mathrm{mix}}}n_Zj_Z.}
\tag{20}
\]

Thus the divided curve introduces no new uncontrolled conductor or nilpotent error at this stage. Its unresolved negative self-intersection comes from the specified actual projective tangent maps.

## The same variation on an omitted passive prime

For \(P\in\mathcal P_{\mathrm{mix}}\), its fixed \(\Sigma\)-branch has one constant source tangent line \(U\). The source-gradient plane contains \(U\), so the gradient map factors through

\[
\mathbf P(T_xX/U)\simeq\mathbf P^1.
\]

Its generated pullback line on \(P\) is \(M_P\). On a general integral curve \(Z_P\in|H|_P\), the degree of this projective tangent map is therefore

\[
j_{Z_P}=HM_P.
\tag{21}
\]

The passive primes are bounded, so these curves \(Z_P\) form a bounded embedded family and may be chosen not to be components of \(C\). A uniform ample comparison of \(\pm K_P\) with \(H|_P\), followed by nefness of \(M_P\), bounds \(\max\{0,-K_PM_P\}\) by a fixed multiple of (21).

**Geometric sufficient condition.** A uniform upper bound for \(\chi(\mathcal O_C)\), together with a uniform degree bound for the one-\(\Sigma\)/one-ordinary tangent maps on the curves in (18) and (21), bounds every full support in this actual sector, with arbitrary reducibility and multiplicity.

Equations (20)–(21) bound (2), because the tangent multiplicities have total \(H\)-degree at most \(K\), and the passive coefficients and component count are already bounded. Then (15) applies. This is one interface condition on actual branch variation; it does not require enumerating support multiplicity patterns.

## The original extension algebra remains necessary

The bounded common vanishing has a useful algebraic effect but does not automatically remove the residual-Euler problem. For an actual tangent section \(s\) with this common divisor, its annihilator in the original function algebra is

\[
\operatorname{Ann}_{H^0(\mathcal O_S)}(s)
=H^0(D,\mathcal O_D(-R)).
\tag{22}
\]

The [algebra companion](source-active-passive-algebra.md) bounds this space by filtering the bounded \(D\) through its passive primes. Shared primes use (9); removed primes use the actual inclusion \(\mathcal O_P(-R)\hookrightarrow\mathcal O_P\). Thus an unbounded original function algebra cannot be hidden entirely in the removed common vanishing.

That does not bound its faithful image on the divided section. Define the two remaining actual cohomology dimensions

\[
w=h^0\bigl(R,T|_R\bigr)
=h^0\bigl(R,\mathcal O_R(-D-A)\bigr),
\qquad
\delta=h^1\bigl(D,\mathcal O_D(-R)\bigr).
\tag{23}
\]

The [exact extension calculation](source-active-passive-algebra.md#the-exact-residual-extension-formula), using the original endpoints and their Kodaira–Spencer lift, gives one uniform constant \(B_{\mathrm{alg}}\) such that

\[
\boxed{
h^0(\mathcal O_S)\le w+B_{\mathrm{alg}},
\qquad
\chi(\mathcal O_C)\le SC\le w+\delta+B_{\mathrm{alg}}.
}
\tag{24}
\]

Consequently a bound on

\[
w+\delta-A^2+\mathfrak q_{\mathrm{mix}}(S)
\tag{25}
\]

is another sufficient full-support criterion. This is a statement about the restriction of the original torsion line, not the function algebra of a new point-object support.

All layers contributing to \(\delta\) are bounded on shared passive primes. On a removed prime their only potentially varying factor is the inverse of \(M_P\). Thus the projective tangent-degree bound in (21), combined with the already controlled same-kind branch cases, bounds \(\delta\) as well. It follows that one may replace the residual-Euler hypothesis in the geometric sufficient condition by a uniform bound for \(w\): a bound for \(w\) and the stated one-branch tangent-map degrees suffices for full support boundedness.

These cohomology terms are not known bounded in general. Simplicity does give \(H^2(S,\mathcal A)=0\); the companion retains that useful vanishing and the favorable terms of its exact Euler formula. It also shows that, when \(D=0\), counting the extension budget once improves the mixed-residual estimate to \(SC\le B_0+h^0(\mathcal O_S)+1\), with no change to the frozen regular-support packet.

In particular, the faithful-restriction theorem for a regular full support cannot be applied with \(R\) and \(A\) by replacing the nef line in (1) with \(\omega_R(A)\). Nor may the original point-object extension budget be reassigned to \(R\). The exact \(-2D\) correction and the original endpoints are retained throughout.

The present completion criterion is therefore conditional on explicit residual or endpoint-restriction cohomology and mixed-branch quantities. No actual example with unbounded values of those quantities has been constructed, and no unrestricted full-support or Calabi–Yau boundedness conclusion is claimed.
