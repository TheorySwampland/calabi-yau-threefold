# Relative adjoint rigidity and the pencil obstruction

Author: Lacia. Date: 2026-10-28. Status: direct deductions and a precise primary-theorem interface; not independently reviewed.

## Result

A universal ample pencil does produce a lower-dimensional base, but it does not produce a Calabi–Yau fibration to which bounded polarized Calabi–Yau fibration results apply. Its general fiber has positive canonical volume, and this obstruction survives birational changes of the fiber, effective boundary corrections and an absolute nef b-part.

More generally, if a smooth projective variety with trivial canonical bundle has Picard number one, no normal projective variety in its birational class admits a nontrivial fibration whose generalized adjoint has effective boundary, an absolute nef b-part and relatively anti-nef adjoint. This includes relatively numerically trivial adjoints. The general-type-fiber input is the already inherited Amerik–Campana theorem; the generalized-adjoint exclusion below is a direct deduction. It does not require a new MMP assertion.

This rules out a universal reduction of the unrestricted question to such positive-dimensional fibrations. It does not bound primitive polarization volumes or supply an infinite deformation family.

## Smooth modification

**Proposition.** Let \(X\) be smooth projective with \(K_X\simeq\mathcal O_X\), let \(p:W\to X\) be a projective birational morphism with \(W\) smooth, and let \(f:W\to T\) be a projective contraction with \(0<\dim T<\dim W\). Suppose that \(\Delta\ge0\) is a real divisor on \(W\), \(P\) is an absolute nef real Cartier divisor on \(W\), and

\[
-(K_W+\Delta+P)\quad\text{is nef over }T.
\tag{1}
\]

Then every \(p\)-exceptional prime divisor is \(f\)-vertical. For a smooth general fiber \(F\) of \(f\),

\[
K_F\simeq\mathcal O_F,\qquad \Delta|_F=0,\qquad P|_F\equiv0.
\tag{2}
\]

In particular, such data do not exist when \(\rho(X)=1\).

**Proof.** Choose the canonical divisor on \(W\) obtained from a nowhere-zero top form on \(X\). Since \(X\) is smooth,

\[
K_W=\sum_i a_iE_i,\qquad a_i>0,
\tag{3}
\]

where the \(E_i\) are precisely the \(p\)-exceptional primes. The normal bundle of a smooth general fiber \(F\) is trivial, so \(K_F=K_W|_F\ge0\). Let \(r=\dim F\) and let \(A_F\) be an ample divisor on \(F\). Restriction of (1) gives

\[
0\ge (K_F+\Delta|_F+P|_F)A_F^{r-1}\ge0.
\tag{4}
\]

An effective nonzero divisor has positive degree against \(A_F^{r-1}\), and a nef divisor has nonnegative degree. Thus both effective divisors in (4) vanish, while \(P|_F\equiv0\). The latter follows from the usual numerical characterization of a nef divisor of zero ample degree. Equation (3), with strictly positive coefficients, now implies that every \(E_i\) misses a general fiber and hence is vertical. This proves (2).

For the Picard-one conclusion, take a very ample divisor \(A\) on \(T\) and set

\[
L=p_*f^*A.
\tag{5}
\]

Using a general member gives a nonzero effective Cartier divisor \(L\) on \(X\), and the moving pullback formula is

\[
p^*L=f^*A+\sum_i b_iE_i,\qquad b_i\ge0.
\tag{6}
\]

All \(E_i\) are vertical. Restricting (6) to a general fiber gives \(p^*L|_F\simeq\mathcal O_F\). But \(L\) is ample because it is nonzero effective and \(\rho(X)=1\), whereas \(F\) meets the locus where \(p\) is an isomorphism. Its pullback to \(F\) therefore has positive top self-intersection. This is a contradiction. ∎

The boundary in this proposition is effective on the same smooth determination model on which \(P\) is nef. One cannot simply pull back an arbitrary generalized pair and assume that its crepant boundary remains effective. The next argument handles a different, explicitly stated situation and does not make that assumption.

## Birational generalized presentation

We use [Amerik–Campana, *Fibrations méromorphes sur certaines variétés à fibré canonique trivial*, arXiv:math/0510299v6, Theorem 2.1, printed pp. 5–6](https://arxiv.org/pdf/math/0510299v6): a nontrivial rational fibration of a smooth projective variety with \(K_X=0\) and cyclic Néron–Severi group has general fiber of general type. Their numerical argument applies when \(\rho(X)=1\), including Néron–Severi torsion. This extension was already recorded in the pinned predecessor's [Galois-cover note](../../calabi-yau-threefold-deformation-finiteness/work/primitive-isotrivial-galois-obstruction.md), at commit `8fd695b`; it is retained input here.

The following elementary lemma is the interface with generalized pairs.

**Lemma.** Let \(q:F\to V\) be a projective birational morphism, where \(F\) is smooth projective of general type and \(V\) is normal projective. Let \(\Theta\ge0\) be a real Weil divisor on \(V\), and let \(P_F\) be nef on \(F\). Suppose

\[
D_V=K_V+\Theta+q_*P_F
\tag{7}
\]

is real Cartier. Then \(D_V\) is not anti-nef.

**Proof.** If it were anti-nef, take an ample Cartier divisor \(A_V\) on \(V\) and write \(H=q^*A_V\). With compatible canonical divisors and \(\Theta_F\) the strict transform, there is a \(q\)-exceptional real divisor \(E\), whose sign is unrestricted, such that

\[
K_F+\Theta_F+P_F=q^*D_V+E.
\tag{8}
\]

Let \(r=\dim F\). Exceptional intersection vanishes, so

\[
(K_F+\Theta_F+P_F)H^{r-1}=D_VA_V^{r-1}\le0.
\tag{9}
\]

The left side is strictly positive. Indeed, \(K_F\) is big, so it is numerically an ample real divisor plus an effective real divisor; its intersection with \(H^{r-1}\) is positive. The other two terms are nonnegative because \(H\) is nef, \(\Theta_F\) is effective and \(P_F\) is nef. This contradicts (9). The curve case is the same degree calculation, with no exceptional divisors. ∎

**Corollary.** Let \(X\) be smooth projective with \(K_X\simeq\mathcal O_X\) and \(\rho(X)=1\). There do not exist all of the following data:

* A normal projective \(Z\) birational to \(X\).
* A projective contraction \(f:Z\to T\), with \(0<\dim T<\dim Z\).
* An effective real boundary \(\Delta_Z\) and an absolute nef real Cartier b-divisor \(\mathbf M\), determined on a projective birational model, such that \(D_Z=K_Z+\Delta_Z+M_Z\) is real Cartier and \(-D_Z\) is nef over \(T\).

**Proof.** Resolve the graph of \(X\dashrightarrow Z\to T\) on a smooth model that also determines \(\mathbf M\). After restricting to a sufficiently general point of the smooth base locus, its fiber \(F\) is smooth and maps birationally to the normal general fiber \(V\) of \(Z\to T\). Amerik–Campana makes \(F\) general type. The effective boundary restricts effectively to \(V\), and the determination of the absolute nef b-divisor restricts to a nef divisor on \(F\). Relative anti-nefness makes the restricted adjoint on \(V\) anti-nef. The lemma gives a contradiction. ∎

Normality and the divisor restriction statements may equivalently be formulated on the geometric generic fiber; in characteristic zero they also hold over a sufficiently general closed point after shrinking the base. The proof does not assume that a crepant boundary on \(F\) is effective. It only uses the effective strict transform of the actual boundary on \(V\), and the arbitrary exceptional error in (8) disappears under intersection.

The conclusion concerns fibrations with lower-dimensional base. It makes no assertion about generically finite maps, covering webs, or a deformation to a different birational class. A nef part only relative to some other morphism is also outside the stated hypotheses.

## Actual pencil

Let \(X\subset\mathbf P^4\) be a smooth quintic threefold and \(H=\mathcal O_X(1)\). It is a smooth projective member of the target class, with \(\rho(X)=1\), \(K_X=0\) and \(H^3=5\). Choose a general pencil of hyperplanes with smooth base curve

\[
C=D_0\cap D_1\subset X.
\]

Let \(p:W=\operatorname{Bl}_C X\to X\), with exceptional divisor \(E\). The pencil defines \(f:W\to\mathbf P^1\), and

\[
K_W=E,\qquad f^*\mathcal O_{\mathbf P^1}(1)=p^*H-E.
\tag{10}
\]

A smooth general fiber \(F\) is isomorphic to a smooth quintic surface in \(\mathbf P^3\): blowing up the Cartier curve \(C\subset D_t\) leaves \(D_t\) unchanged. Adjunction gives

\[
K_F=H|_F=E|_F,\qquad K_F^2=5.
\tag{11}
\]

Consequently, for every effective \(\Delta\) and nef \(P\) on \(W\),

\[
(K_F+\Delta|_F+P|_F)H|_F\ge5.
\tag{12}
\]

This fibration cannot be generalized Calabi–Yau with these data. For any ample Cartier divisor \(H\) on a smooth projective Calabi–Yau threefold, choose \(m\) sufficiently large that \(mH\) is very ample. A general pencil in \(|mH|\) then has smooth base curve and smooth general member, and the same calculation gives

\[
K_F=mH|_F,\qquad K_F^2=m^3H^3>0.
\tag{13}
\]

Replacing the fiber by a birational model preserves its general type, so the preceding lemma excludes an effective generalized correction even after such a replacement. The formal cancellation \(K_W-E=0\) in (10) uses the negative boundary \(-E\), outside the authorized effective-boundary input.

## Supplied theorem interface

The supplied [generalized minimal-model theorem](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex), `thm:main`, fixes the nef b-divisor and requires effective rational boundary. On the smooth pencil blowup, \(K_W=E\ge0\); adding effective boundary and an absolute nef divisor keeps the adjoint pseudoeffective. The existence theorem therefore enters its minimal-model alternative, not a Mori-fiber-space alternative. The zero-boundary program can recover the original Calabi–Yau birational class; it does not retain the pencil as a Calabi–Yau fibration.

The supplied abundance and numerical-semiampleness theorems can then act on appropriate nef adjoints. They do not change the positive Kodaira dimension of the already constructed pencil fibers. The corollary shows that choosing a different birational generalized presentation cannot repair this interface in Picard number one.

The remaining universal problem is therefore not the formal availability of a lower-dimensional rational map. It is the production of geometric data of a different kind, or a bound in the rank-one sector itself. No new upper bound for \(\eta(X)\) is obtained here.
