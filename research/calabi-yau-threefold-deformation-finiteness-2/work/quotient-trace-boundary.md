# Actual movable geometry at the trace boundary

Date: 2026-10-28. Status: new original-model geometry, an actual fixed-class alternative, and a rational-versus-real minimal-model distinction. The deductions await independent review. Existence of the trace-escaping sequence is inherited from the preceding packet and retains its stated fixed-support selector dependency. No earlier packet is modified.

## The actual boundary class

Work in the cubic-zero branch of [the actual-core theorem](quotient-actual-core-geometry.md): \(Y\) is a smooth projective strict Calabi–Yau threefold with non-elementary actual automorphism action and full rational-point-free Chern-null nef face. Let \(L\) be its real Lorentz core, \(E\) its minimal rational envelope, and assume the intersection cubic vanishes on \(E\). Fix an integral ample class \(H\) and a generic timelike nef class

\[
 \alpha\in L,\qquad
 \nu(\alpha)=2,\qquad c_2(Y)\alpha=0,
 \qquad \langle\alpha\rangle_{\mathbb Q}=E,
 \qquad \alpha^2\in\mathbb R_{>0}\gamma,
 \qquad H\gamma=1.
 \tag{1}
\]

The common ray is irrational in this branch. The preceding totally real field description supplies

\[
 a:N^1(Y)_{\mathbb Q}\longrightarrow\mathbb F,
 \qquad \sigma_0(a_D)=\gamma D,
 \qquad
 \Theta(D)=\operatorname{Tr}_{\mathbb F/\mathbb Q}(a_D).
 \tag{2}
\]

For real classes, \(a\) extends to \(\mathbb F\otimes\mathbb R\); it is essential not to apply field-embedding injectivity to that real extension. Actual ample pushforward tests \(B=p_*A\), with \(p:Z\to Y\) a smooth projective modification, have totally positive \(a_B\). The retained trace escape says

\[
 \frac{\Theta(B_j)}{\gamma B_j}\longrightarrow+\infty.
 \tag{3}
\]

**Theorem 1.** The original source contains a nonzero movable nonbig limit

\[
 \frac{B_j}{H^2B_j}\longrightarrow P,
 \qquad H^2P=1,
 \qquad P\in\overline{\operatorname{Mov}}(Y),
 \qquad \gamma P=0,
 \tag{4}
\]

after passing to a subsequence. Every nonzero member of the exposed movable face

\[
 \mathcal M_\gamma=
 \overline{\operatorname{Mov}}(Y)\cap\gamma^\perp
 \tag{5}
\]

satisfies

\[
 \alpha P^2=0,
 \qquad \alpha P=t_P\alpha^2,
 \qquad t_P>0.
 \tag{6}
\]

Every curve detecting failure of nefness is invisible to the entire rational core:

\[
 PC<0\quad\Longrightarrow\quad \alpha C=0
 \quad\Longrightarrow\quad EC=0.
 \tag{7}
\]

**Proof mechanism.** The pseudoeffective slice \(H^2D=1\) is compact, and every test is movable. The trace is bounded on that slice, so (3) forces \(\gamma P=0\). A big class has positive degree against the nonzero nef square \(\alpha^2\), which proves nonbigness.

Two movable divisors have ordinary intersection in the closed effective curve cone. Hence \(\alpha P^2\ge0\). The limiting Hodge form \(q_\alpha\) is Lorentzian modulo its radical, and \(P\) is orthogonal to its nonradical null vector \(\alpha\). This gives the reverse inequality and equality in (6). Positivity of \(t_P\) follows from \(HP^2\ge0\), \(H^2P>0\), and the ample Hodge form, for which \(\alpha\) is timelike.

The new [movable-limit companion](quotient-movable-null-limit.md#a-quantitative-fixed-curve-inequality) proves a fixed-curve estimate on any smooth projective threefold:

\[
 \beta P^2\ge s_C(P)^2\,\beta C,
 \qquad
 PC<0\Longrightarrow s_C(P)\ge a_C(-PC),
 \tag{8}
\]

where \(\beta\) is nef, \(s_C\) is asymptotic order along the generic point of \(C\), and \(a_C>0\) depends on the fixed curve. It uses the distinguished divisor over the blowup of \(C\), pseudoeffectivity of the restricted divisorial Zariski positive part, lower semicontinuity of the asymptotic order, and proper intersections of general movable members. Applying (8) with \(\beta=\alpha\) proves (7). The last implication uses the minimal rational envelope in (1). No uniform curve constant or smoothness of \(C\) is assumed. \(\square\)

The class in (4) need not retain nonzero trace. Its nonzeroness follows from the original-source degree normalization. It is not automatically rational or nef, and has not been placed on one common birational model with all the tests.

## Finite numerical effectivity fails at nonzero trace

**Proposition 2.** Every class \(D\) with a finite numerical effective real representative and \(\gamma D=0\) satisfies \(a_D=0\). Consequently a member of \(\mathcal M_\gamma\) with nonzero trace has no such representative.

**Proof.** For a rational divisor class, \(\gamma D=\sigma_0(a_D)=0\) implies \(a_D=0\), since \(a_D\in\mathbb F\) and \(\sigma_0\) is an injective field embedding. Now write a finite numerical effective representative as \(D\equiv\sum_i t_iD_i\), with \(t_i>0\) and prime divisors \(D_i\). The nef square \(\gamma\) is nonnegative on every prime. Its degree on the positive sum is zero, so \(\gamma D_i=0\) for every \(i\). Each prime is integral, and linearity gives \(a_D=0\). \(\square\)

Thus a trace-positive boundary limit would be pseudoeffective without being numerically represented by a finite effective real divisor. An effective-boundary minimal-model theorem cannot be applied to that class by silently replacing pseudoeffectivity with effectivity. Neither the class nor a compact Calabi–Yau realizing this outcome is constructed by the argument; it describes what any such actual limit must satisfy.

## Compact transverse orbit and actual fixed class

Let \(\Gamma_0\) be the actual numerical subgroup fixing \(\gamma\). It fixes all field coordinates \(a_D\) and the Chern functional. Define

\[
 R=\{D:DL\subset\mathbb R\gamma\},
 \qquad R_0=\{D:DL=0\}.
 \tag{9}
\]

Theorem 1, applied through the open nef cone in \(L\), gives \(\mathcal M_\gamma\subset R\). The ample Hodge form gives a \(\Gamma_0\)-equivariant splitting

\[
 R=L\perp R_0,
 \qquad q_H|_{R_0}<0.
 \tag{10}
\]

**Theorem 3.** For \(P\in\mathcal M_\gamma\), write \(P=l+n\) in (10). The actual orbit \(\Gamma_0n\) is bounded. Averaging its compact linear closure gives

\[
 n_0\in V_{\mathbb R}^{\Gamma_0}\cap R_0,
 \qquad a_{n_0}=a_P,
 \qquad c_2(Y)n_0=c_2(Y)P\ge0.
 \tag{11}
\]

If either of the last two data is nonzero, then \(n_0\ne0\) and \(Hn_0^2<0\).

**Proof.** For every actual \(g\in\Gamma_0\), movability gives

\[
 0\le H(gP)^2=q_H(l,l)+q_H(gn,gn).
 \tag{12}
\]

This bounds the negative-Hodge norm of the entire orbit. Choose finitely many orbit vectors spanning it; their images remain uniformly bounded, as do the inverse matrices. The closure of this restricted actual representation is compact. Haar averaging preserves the field coordinates and \(c_2\), which vanish on \(L\). Full details are in [the trace-radical companion](quotient-trace-radical.md#a-compact-transverse-orbit). \(\square\)

This average is generally not movable: its strictly negative ample-Hodge square rules that out. When its trace is nonzero, Proposition 2 also excludes numerical effectivity and rationality. Thus the averaging argument produces an actual fixed negative class, not a nef selector.

Normalize the tests instead by \(\Theta(B_j)=1\). If their source degrees have a bounded subsequence, its limit supplies a trace-positive \(P\) and therefore the fixed class (11). If no such fixed class exists, then \(H^2B_j\to\infty\), and every limit (4) lies in the full trace radical:

\[
 a_P=0.
 \tag{13}
\]

Indeed all nonnegative field coordinates of \(a_{B_j}\) sum to one, and division by the diverging source degree kills them all. If \(c_2(Y)\in W_\gamma\), equation (13) gives \(c_2(Y)P=0\). The retained [movable Chern-zero equality](quotient-rank-two-small.md#a-chern-zero-movable-class) then makes \(P\) nef on the original model. It can still be irrational. Under the same condition the common-product character is trivial, so the fixed class in (11), when present, is fixed by the full actual automorphism group.

## Every available negative flop preserves the core

Suppose \(P\in\mathcal M_\gamma\) is nonnef. Choose a nearby rational big movable \(D\) with \(D-P\) ample and with negative degree on a curve where \(P\) is negative. A small effective klt representative of \(D\) supplies a negative extremal contraction. It is small because a movable class cannot be negative on curves covering a divisor or the whole source. Its ray is also \(P\)-negative.

By (7), this ray annihilates \(E\). Every available negative flop is therefore trivial on every triple intersection with an entry in \(E\), as well as on \(c_2|_E\). The nef class \(\alpha\) descends to the common contraction and pulls back nef on the other side. Its square, its minimal rational envelope, and the entire pencil \(q_D|_E\) survive under the strict-transform marking. The original ample \(H\) is only a marking on later models; it is not asserted to stay ample.

Consequently an available negative program cannot remove the trace obstruction by changing the core tensor. If the source admits no projective small contraction annihilating \(E\), every class of \(\mathcal M_\gamma\) is already nef there. This still supplies no rational point of the face.

The exact availability and transport proof, using the klt cone theorem and the small-flop formula, is in [the movable-limit companion](quotient-movable-null-limit.md#availability-of-a-negative-small-contraction). It does not require the original real or rational boundary class to have an effective representative.

## What a rational class supplies

The denominator is the precise missing distinction in termination.

**Theorem 4.** On any smooth projective Calabi–Yau threefold, a nonbig closed-movable real class satisfies

\[
 P^3\le0,
 \qquad
 P^3=0\Longleftrightarrow P\text{ is nef on that model}.
 \tag{14}
\]

If \(mP\) is Cartier, a sequence of available \(P\)-negative smooth flops reaches a nef model after at most \(\lfloor-m^3P^3\rfloor\) steps.

For the present null face, these flops are \(E\)-trivial. At the nef endpoint \(Y'\), the rational transform \(P'\) has numerical dimension one and yields a fibration over a curve by accepted numerical semiampleness.

**Proof.** A big movable rational class has a finite big-boundary MMP. Its negative steps are small and increase its cube, while preserving volume; its nef endpoint has cube equal to volume. Big movable approximation and continuity therefore give \(P^3\le\operatorname{vol}(P)\) on every closed-movable real class. This establishes \(P_j^3\le0\) on every nonbig intermediate model before any claim of nef attainment. One available negative flop strictly increases the cube. This proves the zero-cube criterion for real classes. When \(mP\) is Cartier, each increase is at least \(1/m^3\); the cube cannot cross zero, and a negative step is available whenever the class is nonnef. This proves termination without assuming effectivity of \(P\) or reasoning from an unreached nef endpoint.

For the endpoint claim, both \(\alpha'\) and \(P'\) are nef and all their triple intersections vanish. They are independent, since \(P'\) is rational and \(\alpha'\) has the higher-dimensional minimal rational envelope \(E\). The retained [common-product theorem for a nonbig nef cone](quotient-null-face-geometry.md#one-common-product-ray) puts \((P')^2\) on the common ray \(\gamma\). A nonzero rational \((P')^2\) would make that ray rational, contradicting the cubic-zero residual branch. Hence \((P')^2=0\), and the nonzero nef \(P'\) has numerical dimension one. Apply [the accepted numerical-semiampleness paper, October 3, 2026, Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex) to the projective klt pair \((Y',0)\) with \(K_{Y'}\equiv0\) and the nef rational Cartier divisor \(P'\). Its semiample numerical representative has one-dimensional image and defines the stated fibration. \(\square\)

The proof of the cube–volume inequality and precise primary MMP sources appear in [the companion's cubic-budget section](quotient-movable-null-limit.md#rational-attainment-from-the-cubic-budget). It does not use Chern nonnegativity for termination. Independently, the retained nonnegative movable Chern degree on every intermediate smooth model gives

\[
 N\le\left\lfloor\frac{m\,c_2(Y)P}{2}\right\rfloor,
 \qquad
 0\le-P^3\le\left(\frac{c_2(Y)P}{2}\right)^3.
 \tag{15}
\]

That independent input comes from the already available big movable MMP, Miyaoka at its nef endpoint, the Chern flop formula, and continuity. No withdrawn Type-III estimate enters either budget.

A real negative-cube class need not have a fixed denominator. An infinite available program could have positive cube increments and Chern drops tending to zero, with finite total sums. Neither budget proves termination in that case.

## Equivariant consequence and remaining model problem

Suppose the original fixed source has one nonzero rational \(P\in\mathcal M_\gamma\), with \(mP\) integral. For every finite free quotient \(\pi:Y\to X=Y/G\), its rational norm class \(D_X\) is closed movable, nonbig and nonzero, with

\[
 \pi^*D_X=\sum_{g\in G}g^*P,
 \qquad c_2(X)D_X=c_2(Y)P=:b.
 \tag{16}
\]

Thus every quotient reaches a fibered smooth flop model after at most \(\lfloor mb/2\rfloor\) quotient steps, and

\[
 0\le-D_X^3\le(b/2)^3,
 \qquad 0\le c_2(X')D_{X'}\le b.
 \tag{17}
\]

These constants depend on the chosen rational source class, not on the free subgroup. The quotient flops lift through the finite étale cover, and their lifted negative curves annihilate the full original core. The source models have changed; this is not an assertion of a fibration on \(X\) itself.

Neither a bound for an ample degree of the flopping curves nor a bounded ample polarization on the original quotient has been supplied. A bounded number of steps and the cost (17) therefore do not yet prove boundedness of the original quotients. The required rational member of \(\mathcal M_\gamma\) has also not been produced by the trace-limit argument.

## A separate actual marking in the exceptional branch

The complementary rigidity search gives one automatic piece of compact geometry. On a smooth strict Calabi–Yau threefold, every positive-entropy automorphism has a periodic point of least period at most

\[
 \max\{h^{1,1}(Y),h^{2,1}(Y)\}.
 \tag{18}
\]

The proof in [the geometric-rigidity companion](quotient-core-geometric-rigidity.md#an-automatic-periodic-point-bound) uses the holomorphic Lefschetz formula for \(\Omega_Y^1\). Absence of fixed points for the first indicated number of iterates makes the power sums on \(H^{1,1}\) and \(H^{1,2}\) equal. Newton identities identify the eigenvalue multisets, while the polarized primitive \(H^3\) action is unitary, contradicting positive entropy.

Consequently every finite subgroup with infinite actual normalizer has a nonempty invariant reduced zero-cycle of uniformly bounded length in a bounded source family; one infinite-order centralizer element also preserves that cycle. The marking is not canonical and need not be preserved by the whole normalizer. It does not bound the automorphism graphs or cover finite normalizers.

The exceptional visible algebraic groups have real rank one. The checked higher-rank lattice and maximal entropy-rank torus theorems do not supply a geometric classification of these actual actions. In fact the residual discrete Lorentz action has no actual commuting positive-entropy subgroup of rank two. The compact multiplicity and triality structures therefore remain unexcluded; they cannot be replaced by an assumed connected holomorphic action.

## Exact remaining step and source boundary

The trace obstruction now has actual geometric content: a nonbig movable class on the original source, negative curves annihilating the rational core, a fixed negative-class or full-radical limit alternative, and explicit transport along every available corrective flop. A rational class would supply a birational fibration with controlled Chern and cubic cost. A trace-positive real limit instead fails finite numerical effectivity, and a radical nef limit may remain irrational.

The unresolved choices are to produce a rational point of the movable null face, exclude its non-effective real boundary, prove termination or control of its core-trivial real flop tail, or bound the original quotient models from the resulting birational geometry. No general invariant ample selector or finite-subgroup conjugacy theorem is inferred.

The limit and flop deductions use original-model intersection geometry and the explicitly cited primary asymptotic-vanishing, cone/MMP and small-flop results in the companions. Rational semiampleness is used only at an attained rational nef endpoint, under the accepted input's exact hypotheses. Trace-escape existence retains its inherited fixed-support selector evidence status. The periodic-point argument has its own primary Lefschetz input and does not use that selector. No cone conjecture, arbitrary nef attainment, or withdrawn Type-III Chern bound is used.
