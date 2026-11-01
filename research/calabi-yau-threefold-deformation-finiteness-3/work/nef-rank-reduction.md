# Rational nef contraction and the canonical core

Date: 2026-11-01. Status: direct deductions from accepted semiampleness and standard birational facts; not independently reviewed. The reductions below do not decide the unrestricted finiteness proposition. No novelty claim relative to all earlier research notes is intended.

## Input

* The geometric class is the smooth connected projective complex threefolds \(X\) with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), as specified in the [authoritative problem](../input/56-calabi-yau-threefold-deformation-finiteness.md).
* Accepted input: [*Numerical Semiampleness of Nef Adjoint Divisors*, Corollary `cor:cy`](../input/openai/numerical-semiampleness/sections/introduction.tex), version 2026-10-03, source commit `1581d4c`, says that every nef \(\mathbf Q\)-Cartier divisor on a projective klt pair with numerically trivial log canonical class has a semiample numerical representative. The representative is on the same variety. We use this supplied result without reproof. The argument needs only numerical semiampleness, so no torsion or \(\operatorname{Pic}^0\) upgrade is required.
* External input: Engel–Filipazzi–Greer–Mauri–Svaldi, [arXiv:2507.00973v1, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8), bounds the fibered CY threefold class. Here a fibration has connected fibers and base dimension one or two.
* Inherited research input: the [preceding unit's status](../../calabi-yau-threefold-deformation-finiteness-2/status.md), pinned by the current [input record](../input/README.md) to `a874b1c`, retains the volume invariant

\[
\eta(X)=\min\{L^3:L\text{ is an integral nef and big line bundle on }X\}
\]

and its boundedness-to-exact-deformation-finiteness implication. That bridge keeps its inherited evidence status; it is not reproved here. The contraction and intersection statements below do not themselves depend on that bridge.

## Fibration criterion

**Proposition 1.** Under accepted numerical semiampleness, a smooth member \(X\) is fibered if and only if it has a nonzero numerical class of a nef \(\mathbf Q\)-Cartier divisor \(D\) with \(D^3=0\).

**Proof.** For a fibration \(f:X\to B\), pull back an ample Cartier divisor from \(B\). Conversely choose a semiample \(L\equiv D\) on \(X\), take a basepoint-free multiple and Stein factorization, and write

\[
mL=f^*A,
\]

where \(A\) is ample on the normal image. Nonzero numerical class excludes a point image. Cube zero excludes a three-dimensional image. Thus \(1\le\dim B\le2\), giving the stipulated fibration. \(\square\)

In particular, semiampleness disposes of the rational nonbig nef sector. It supplies no sections for an irrational real boundary class, and a rational **big** boundary class produces a birational morphism rather than a fibration.

## Canonical core

Call a normal projective threefold \(Z\) a **canonical core** in this note if:

* \(Z\) has canonical singularities, \(K_Z\simeq\mathcal O_Z\), and \(H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0\);
* every nonzero numerical class of a nef \(\mathbf Q\)-Cartier divisor on \(Z\) is ample;
* \(Z\) admits an actual projective crepant birational morphism from a smooth member of the specified class.

The name is only local notation. It is not the established definition of a primitive CY threefold. No terminality or \(\mathbf Q\)-factoriality is included.

**Proposition 2 (actual contraction descent).** Every nonfibered smooth member \(X\) admits a projective crepant birational morphism

\[
\pi:X\longrightarrow Z
\]

to a canonical core. It can be obtained by a sequence of at most \(\rho(X)-1\) nontrivial birational contractions. Every intermediate variety is normal, projective, Gorenstein canonical, has trivial canonical bundle and the same \(H^1(\mathcal O)\) and \(H^2(\mathcal O)\) as \(X\).

**Proof.** Begin with \(W=X\). If every nonzero rational nef class on \(W\) is ample, stop. Otherwise choose a nef \(\mathbf Q\)-Cartier divisor with nonzero nonample class, and use accepted semiampleness on the klt pair \((W,0)\). Its semiample numerical representative defines a connected-fiber morphism

\[
g:W\longrightarrow W'
\]

to a normal projective variety. If its image had dimension one or two, composition with the already constructed contraction from \(X\) would fiber \(X\). Nonzero class rules out dimension zero. Hence \(g\) is birational. It is nontrivial: otherwise the semiample representative would be ample, contradicting numerical nonampleness of the selected class.

Here is the singularity and canonical-bundle argument needed to iterate. Fix a rational top form \(\omega\) on the common function field whose canonical divisor on \(W\) is zero. A proper birational morphism between normal varieties is an isomorphism over generic points of every prime divisor of the target. Consequently the divisor of \(\omega\) on \(W'\) is also zero. Thus \(K_{W'}\) is the zero Cartier divisor, and, with these compatible representatives,

\[
K_W=g^*K_{W'}.
\]

On a resolution \(V\to W\), the discrepancy formula over \(W'\) is therefore the one over \(W\); divisors already on \(W\) contracted by \(g\) have discrepancy zero. All discrepancies are nonnegative. Hence \(W'\) is canonical and in particular klt and rational. Its Cartier canonical divisor and rational singularities make it Gorenstein. Canonical singularities are rational, so comparison with a resolution gives

\[
H^i(W',\mathcal O_{W'})\simeq H^i(W,\mathcal O_W),
\]

including \(i=1,2\). Thus all hypotheses needed at the next step persist. This argument does not require \(W'\) to be \(\mathbf Q\)-factorial; numerical semiampleness is applied only to \(\mathbf Q\)-Cartier divisors.

Finally, a nontrivial projective birational morphism to a normal target contracts a curve. Pullback injects \(N^1(W')\) into \(N^1(W)\), and this image annihilates the contracted curve, whereas an ample divisor on \(W\) does not. Therefore \(\rho(W')<\rho(W)\). Since projective targets have positive Picard number, the process stops after at most \(\rho(X)-1\) contractions. Its composition is the required actual crepant morphism. \(\square\)

The terminal condition says, equivalently under accepted semiampleness, that \(Z\) admits neither a nontrivial birational contraction nor a fibration. Every nonzero rational nef class is interior to the nef cone. The core may have Picard number one; if its Picard number is larger, its nonzero nef boundary contains no rational class. No theorem here excludes this irrational possibility or bounds the core's Picard number. This statement is about the boundary as a whole, not merely its extremal rays.

**Proposition 3 (one rational extremal ray).** If a smooth \(X\) has a nonzero rational extremal ray of \(\operatorname{Nef}(X)\), that ray either produces a fibration or produces a crepant birational morphism to a normal Gorenstein canonical target of Picard number one.

**Proof.** The nonbig case is Proposition 1. In the big case use a semiample representative to obtain \(f:X\to Y\) and an ample rational class \(A\) with \(f^*A\) on the given ray. For every rational class \(B\in N^1(Y)\), both \(A+\epsilon B\) and \(A-\epsilon B\) are ample for sufficiently small rational \(\epsilon>0\). Their pullbacks decompose \(2f^*A\) into nef classes. Extremality forces both pullbacks onto the same ray. Injectivity of \(f^*\) implies that every \(B\) is proportional to \(A\), hence \(\rho(Y)=1\). The canonical assertions follow from the proof of Proposition 2. This includes the identity case when \(\rho(X)=1\). \(\square\)

## Volume transfer

**Proposition 4 (sufficient bounded-core criterion).** Suppose a collection of smooth members admits actual birational morphisms \(\pi_X:X\to Z_X\), where each \(Z_X\) has an ample Cartier divisor \(A_X\) satisfying \(A_X^3\le V\). Then

\[
\eta(X)\le(\pi_X^*A_X)^3=A_X^3\le V.
\]

Indeed, the pullback is integral, nef and big, and the projection formula preserves its cube. This elementary transfer does not need smoothness of the target or any uniform bound on the number of exceptional divisors, resolutions, or intermediate contractions.

Consequently, a uniform upper bound for some ample **Cartier** cube on a chosen accessible canonical core for every nonfibered \(X\), together with the bounded fibered class, suffices for the original target via the inherited \(\eta\) bridge. In particular an algebraically bounded collection of such actual targets would suffice: a finite-type projective bounding family supplies relatively ample line bundles with bounded fiber degree after finitely many strata.

This is only a sufficient criterion. The proof does not descend an arbitrary integral nef-and-big line bundle from \(X\) to an integral ample line bundle on its core, and does not control the needed Cartier multiple. No equivalence with a uniform core bound is asserted. A merely birational correspondence \(X\dashrightarrow Z\) also does not supply the integral nef pullback used above.

## Rank diagnostic

The source here is Nikulin with Shokurov's appendix, [*Diagram Method for 3-Folds and its Application to Kähler Cone and Picard Number of Calabi–Yau 3-Folds, I*, arXiv:alg-geom/9401010v2](https://arxiv.org/pdf/alg-geom/9401010v2), dated 1994-09-12. Theorems 4.3.1 and 4.3.1′ concern smooth CY threefolds. The former gives a small extremal ray or a nonzero **real** nef cube-zero class when \(\rho>40\); the latter bounds \(\rho\le40\) when the nef cone is rational polyhedral, no small extremal ray occurs, and no rational nef cube-zero class occurs. The body of 4.3.1′ explicitly includes “rational”; we retain that hypothesis. The arXiv abstract page still displays the older bound 93, so the versioned PDF is essential.

Combining those sourced statements with Proposition 1 gives the following diagnostic for a smooth \(X\) with \(\rho(X)>40\):

1. \(X\) is fibered and belongs to the bounded fibered class; or
2. \(X\) has a small extremal contraction; or
3. \(X\) is nonfibered and has a nonzero real nef cube-zero class whose ray is irrational.

These alternatives need not be disjoint. If the third alternative occurs, **every** nonzero nef cube-zero class is irrational, since a rational one would put \(X\) in the first alternative. In the rational-polyhedral/no-small-contraction sector this yields

\[
X\text{ nonfibered}\quad\Longrightarrow\quad\rho(X)\le40.
\]

The real alternative cannot be fed into the rational semiampleness theorem. Likewise, having no birational contraction does not by itself imply \(\rho\le40\): the irrational alternative remains. A small flop preserves Picard rank and is not one of the rank-decreasing contractions in Proposition 2. Nothing here extends the constant 40 to the potentially nonterminal, non-\(\mathbf Q\)-factorial cores. The source discusses separate singular-model hypotheses; they are not assumed here.

## Rank-one gap

Even a universal Picard-rank bound would not supply the required volume bound. On a smooth Picard-one member, write

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],\qquad H\text{ ample and primitive}.
\]

Then every nonzero nef integral class is a positive multiple of \(H\), and

\[
\eta(X)=H^3.
\]

The rank bound is already the strongest possible, while the unrestricted upper bound for this integer remains unproved. Such an \(X\) is its own canonical core and has no nontrivial fibration or birational contraction. Thus the core reduction retains the genuine Picard-one difficulty rather than removing it through singular transitions.

The most direct continuation is to seek an intrinsic ample Cartier degree selector on canonical cores admitting smooth crepant resolutions, with the smooth Picard-one case as a necessary test. A second direction is to control the irrational boundary of higher-rank cores. Neither direction is supplied by semiampleness, by the rank diagnostic, or by termination of the finite contraction sequence.
