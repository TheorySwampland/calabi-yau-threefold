# Volume selection from divisorial ramification

Date: 2026-10-22. Status: a new uniform movable-volume bound for a structural branch of the exact smooth strict Calabi–Yau threefold class, together with an obstruction to obtaining the required boundary by birational modification. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

Write \(\mathcal C\) for the class in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md), and retain the [birational volume](general-period-count.md#a-birationally-invariant-volume)

\[
\beta(X)=\min\{\operatorname{vol}_X(M):M\text{ is integral, big and movable}\}.
\tag{1}
\]

No numerical invariant, Picard rank, group order, polarization or construction format is fixed below.

## Positive result

**Theorem.** There is a constant \(V_{\mathrm{ram}}\) with the following property. Suppose \(X\in\mathcal C\) admits a faithful finite cyclic action such that the ramification divisor of its quotient map is big. Then

\[
\beta(X)\le V_{\mathrm{ram}}.
\tag{2}
\]

More precisely, there are universal constants \(N,V_0\) and a positive integer \(m\) such that the ramification divisor \(R\) itself satisfies

\[
\operatorname{vol}_X(R)\le NV_0,
\tag{3}
\]

and the moving part \(M\) of \(|mR|\) is integral, big and movable, with

\[
\operatorname{vol}_X(M)\le m^3NV_0.
\tag{4}
\]

Thus this supplies an actual divisor-selection mechanism on the threefold. It does not assume the upper volume bound it concludes. The action need not be free away from one branch divisor, and its total order need not be bounded.

**Proof.** Let \(G\) be the cyclic group and \(q:X\to Z=X/G\) its quotient. For each ramified prime divisor \(D\subset X\), let \(I_D\subset G\) be its divisorial inertia group and put \(e_D=|I_D|\). The ramification divisor and quotient boundary are

\[
R=\sum_D(e_D-1)D,
\qquad
\Delta_Z=\sum_B\left(1-\frac1{e_B}\right)B,
\tag{5}
\]

where the second sum runs through branch divisors and the inertia order is constant above each such divisor. The finite-cover canonical formula gives

\[
K_X=q^*(K_Z+\Delta_Z),\qquad R=q^*\Delta_Z.
\tag{6}
\]

The pair \((Z,\Delta_Z)\) is klt: the discrepancy formula for a finite morphism multiplies downstairs log discrepancies by positive ramification indices and compares them with those of the smooth cover \((X,0)\). Moreover, \(K_Z+\Delta_Z\sim_{\mathbb Q}0\), for example by the norm applied to (6). Its coefficients lie in the fixed DCC set

\[
I=\left\{1-\frac1e:e\ge2\right\}\subset[0,1).
\tag{7}
\]

Two inputs from [Hacon–McKernan–Xu, *ACC for log canonical thresholds*, Theorem 1.5 and §2, Theorem B](https://arxiv.org/pdf/1208.4150) now apply. Theorem 1.5 restricts the coefficients of numerically trivial lc pairs to a finite subset of the given DCC set. Theorem B bounds boundary volumes for projective klt numerically trivial pairs with coefficients in a fixed DCC subset of \([0,1)\). In particular, neither conclusion asks for a chosen polarization or a pre-existing upper volume bound.

The first theorem supplies a finite set \(E\subset\mathbb Z_{\ge2}\), depending only on dimension three, containing every \(e_D\). Define

\[
N=\operatorname{lcm}(E),\qquad
H=\langle I_D:D\text{ ramified}\rangle\subset G.
\tag{8}
\]

Because \(G\) is cyclic,

\[
|H|=\operatorname{lcm}\{e_D:D\text{ ramified}\}\mid N.
\tag{9}
\]

Consider the intermediate quotient \(p:X\to Y=X/H\). At every prime divisor of \(X\), its inertia subgroup for \(H\) is the intersection of its inertia subgroup for \(G\) with \(H\). Every divisorial inertia group was included in \(H\). Therefore the ramification divisor of \(p\) is exactly the original \(R\), including its multiplicities. This step removes any residual cyclic quotient that is unramified in codimension one; bounding individual inertia orders alone would not bound \(|G|\).

Let \(\Delta_Y\) be the quotient boundary for \(p\). As above,

\[
(Y,\Delta_Y)\text{ is klt},\qquad
K_Y+\Delta_Y\sim_{\mathbb Q}0,
\qquad p^*\Delta_Y=R.
\tag{10}
\]

Its coefficients remain in \(I\). Theorem B supplies a constant \(V_0\), depending only on dimension three and (7), such that \(\operatorname{vol}_Y(\Delta_Y)\le V_0\). Volume scales by the degree of a finite surjective morphism, so

\[
\operatorname{vol}_X(R)
=|H|\operatorname{vol}_Y(\Delta_Y)
\le NV_0.
\tag{11}
\]

This proves (3). It is not an application of a claimed bound for anticanonical volumes of arbitrary varieties of Fano type: the klt log Calabi–Yau boundary, with its controlled coefficients, is the hypothesis used. As an additional check, the pair in (10) is \(1/N\)-lc, since a divisorial valuation lifts through a cover of degree at most \(N\) to a valuation over smooth \(X\). Nefness of \(-K_Y\) is not needed.

The divisor \(R\) is integral Cartier because \(X\) is smooth, and is big by hypothesis. Apply [Birkar, *Geometry of polarised varieties*, arXiv:2006.11238v2, Corollary 1.4](https://arxiv.org/pdf/2006.11238#page=5) to the klt Calabi–Yau pair \((X,0)\), coefficient set \(\{0\}\), and big integral divisor \(R\). It gives a positive integer \(m=m(3)\) such that \(|mR|\) defines a birational map. This corollary explicitly permits a divisor that is not nef.

Write

\[
|mR|=F+|M|,
\tag{12}
\]

where \(F\) is its fixed divisor. Both \(F\) and \(M\) are integral Cartier divisors. The complete system \(|M|\) has no fixed divisorial component and defines the same birational map, so \(M\) is movable and big. Multiplication by the canonical section of \(kF\) injects \(H^0(X,kM)\) into \(H^0(X,kmR)\) for every positive integer \(k\). Hence

\[
\operatorname{vol}_X(M)
\le\operatorname{vol}_X(mR)
=m^3\operatorname{vol}_X(R)
\le m^3NV_0.
\tag{13}
\]

This proves (4) and the theorem with \(V_{\mathrm{ram}}=m^3NV_0\). No assertion that removing the fixed part preserves asymptotic volume is required. \(\square\)

By the [bounded-representative lemma](general-period-count.md#a-birationally-invariant-volume), the resulting birational classes have an algebraically bounded collection of smooth strict representatives. The theorem does not by itself bound all smooth models in those classes.

## Rank-one consequence

**Corollary.** The rank-one strict Calabi–Yau threefolds having a nonidentity automorphism whose fixed locus contains a divisor form an algebraically bounded collection. The same holds for their entire smooth projective deformation saturation. In particular their primitive ample cubes have one universal upper bound.

**Proof.** First, every automorphism of a rank-one strict threefold has finite order. Its numerical action preserves the unique ample ray and hence the primitive integral ample class. If \(t\) kills the finite torsion subgroup of \(\operatorname{Pic}(X)\), every automorphism preserves the ample line bundle \(H^{\otimes t}\). The polarized automorphism group is an algebraic group of finite type, while

\[
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0
\tag{14}
\]

by contraction with a nowhere-vanishing three-form and the strict cohomology condition. Thus this group is finite.

Let \(g\ne1\) fix a divisor. The cyclic quotient has a nonzero effective ramification divisor. On a rank-one projective variety every nonzero effective divisor is ample: its numerical class is a positive multiple of the ample generator, with positivity detected by intersection against \(H^2\). Thus \(R\) is big and the theorem applies.

For the primitive ample generator \(H\), put \(d=H^3\). Every integral big movable divisor has free class \(aH\) for a positive integer \(a\), and \(H\) itself is allowed in (1). Therefore

\[
\beta(X)=d\le V_{\mathrm{ram}}.
\tag{15}
\]

The [rank-one reduction](numerical-route.md#rank-one-reduction) proves that both rank one and the primitive cube are invariant under the exact smooth projective deformation relation. Every member of the deformation saturation still has an ample primitive generator of degree bounded by (15). The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) then supplies algebraic boundedness. \(\square\)

The symmetry need only occur at one member of a deformation class; it need not survive at a very general member. Conversely, any hypothetical sequence of rank-one strict threefolds with unbounded primitive cube eventually leaves every deformation class containing such a divisorial symmetry. This is a restriction on possible counterexamples, not a construction of one.

For a direct check of the volume identity, the Fermat quintic admits \(x_0\mapsto\zeta_5x_0\). Its quotient is \(\mathbb P^3\), with boundary \(\tfrac45 B\) on a quintic surface. If \(H\) is the quintic hyperplane class, then \(R=4H\), so \(\operatorname{vol}_X(R)=4^3\cdot5=320\). Downstairs the boundary is numerically \(4\mathcal O_{\mathbb P^3}(1)\), of volume 64, and the cover has degree five. This example checks (11); the proof of the theorem is independent of a construction format.

## Why birational modification does not manufacture the boundary

The positive proof crosses to a finite quotient. A direct attempt to create a nonzero log Calabi–Yau boundary on a birational model cannot do the same work, even if a nef generalized part is allowed.

**Lemma.** Let \(X\) be smooth projective with \(K_X\simeq\mathcal O_X\). Let \(W\) be a projective \(\mathbb Q\)-factorial normal variety birational to \(X\), let \(B\ge0\), and let \(\mathbf M\) be a globally b-nef real Cartier b-divisor. Suppose

\[
K_W+B+M_W\equiv0.
\tag{16}
\]

Then \(B=0\), \(K_W\sim0\), \(W\) is canonical, and \(\mathbf M\) descends to a numerically trivial divisor on \(W\).

**Proof.** Choose a common smooth resolution \(P\) dominating \(X\) and \(W\), high enough that \(\mathbf M\) descends to a nef divisor \(M_P\). Pullback of the nowhere-vanishing top form on \(X\) gives an effective canonical divisor \(K_P\). Its pushforward to \(W\) is an effective canonical divisor \(K_W\). The trace \(M_W\) is pseudoeffective, being the pushforward of a nef divisor.

Intersect (16) with a sufficiently high power of an ample divisor on \(W\). Every term has nonnegative degree, and every nonzero effective divisor has strictly positive degree. Therefore \(K_W=B=0\) as the chosen divisors, and \(M_W\equiv0\). In particular \(K_W\) is Cartier and linearly trivial.

Write \(q:P\to W\). The divisor \(M_P-q^*M_W\) is \(q\)-exceptional and \(q\)-nef. The negativity lemma gives

\[
M_P=q^*M_W-E,\qquad E\ge0\text{ exceptional}.
\tag{17}
\]

Since \(M_W\equiv0\), intersecting (17) with an ample power on \(P\) makes the nef left side nonnegative and the right side strictly negative unless \(E=0\). Thus \(E=0\), proving descent. Finally \(K_P-q^*K_W=K_P\ge0\), so all discrepancies of \(W\) are nonnegative. \(\square\)

The lemma requires global b-nefness, not merely relative nefness over an auxiliary base. It explains why existence of generalized minimal models or numerical semiampleness, at their accepted hypotheses, does not create the nonzero boundary used in (10). A birational change retains the top form; a ramified finite quotient changes the canonical formula.

## Remaining global question

No argument here produces a finite cyclic action with big ramification on an arbitrary strict Calabi–Yau threefold or on some member of every deformation class. In rank one, the remaining classes may have only automorphisms with fixed loci of codimension at least two, or no nonidentity automorphism on any member. In higher rank a nonzero ramification divisor need not be big.

The theorem therefore resolves a genuine part of the universal volume-selection problem, without turning (2) into a general claim. The unrestricted positive route still needs a source of a bounded-volume integral big divisor outside this ramified branch, together with the separate finiteness of smooth models in each birational class identified in [the exact global target](general-period-count.md#exact-separation-of-the-global-target).
