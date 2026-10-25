# Geometry and volume of a reduced movable face

Date: 2026-10-25.

Status: a new exclusion of positive augmented irregularity, an exceptional-square rigidity lemma, and volume transport through the actual divergent-face contraction. The deductions await independent mathematical review. The unrestricted deformation-finiteness problem remains unresolved.

Continuation: [residue vanishing and movable-lift rigidity](general-residue-wall-lift-rigidity.md) treats divergent wall histories with finite birational group, zero Chern infimum, and the stated smooth irreducible flop types whose centers avoid the other residue components. It bounds late exceptional intersection vectors; full rational rank of the contact then gives unique linear movable lifts for any exceptional rank and transfers the initial volume slope. General residue contacts, reducible centers, and contacts without full rational rank remain unresolved.

## Result

The [divergent-face reduction](general-divergent-face-reduction.md) produces an actual projective \(\mathbb Q\)-factorial canonical threefold \(T\), with \(K_T\sim0\) and finite birational group, and a nonzero exposed face

\[
F_T=\overline{\operatorname{Eff}}(T)\cap\ker\xi_T,
\qquad
F_T\subseteq\overline{\operatorname{Mov}}(T),
\qquad
F_T\cap\operatorname{Eff}(T)=\{0\}.
\tag{1}
\]

Here \(\operatorname{Eff}\) is the unclosed cone of classes of effective real divisors. The following statements concern this actual target, without assuming a target wall system.

* A projective \(\mathbb Q\)-factorial canonical threefold with \(K\equiv0\), finite birational group, and a face as in (1) has
    \[
    \boxed{\widetilde q(T)=0.}
    \tag{2}
    \]
    Neither a zero Chern infimum nor zero initial volume slope is required.
* On a smooth Calabi–Yau source, no nonzero real class in the span of the jointly contracted prime divisors can have ordinary numerical square zero. In the divergent setup, if \(D\) has full rational rank, this excludes every rational direction in the intersection of the exceptional span with the span of the movable source face. With one exceptional prime, the movable lift from \(F_T\) is consequently unique and linear.
* Quadratic-ratio divergence passes to \(T\) for any number of exceptional primes:
    \[
    \frac{\operatorname{vol}_T(D_T+tA)}{t^2}\longrightarrow\infty
    \quad\text{for every big class }A\text{ on }T.
    \tag{3}
    \]
    With one exceptional prime and full rational rank, the initial volume slope also transfers exactly. In particular, a source zero-slope class gives
    \[
    \operatorname{vol}_T(D_T+tA)=o(t),
    \qquad
    \frac{\operatorname{vol}_T(D_T+tA)}{t^2}\longrightarrow\infty
    \tag{4}
    \]
    for every big \(A\). In this case \(D_T\) is not nef on any projective \(\mathbb Q\)-factorial small modification of \(T\).

The last conclusion is an obstruction to using nef-target selection in that stratum, not a contradiction to the existence of the original source. For several exceptional primes, irrational movable-lift differences remain uncontrolled.

## A product cover would give an effective class

We first prove (2) in the stated generality. Suppose instead that \(\widetilde q(T)>0\).

By [Greb–Kebekus–Peternell, *Étale fundamental groups of Kawamata log terminal spaces*, Theorem 1.5](https://arxiv.org/pdf/1307.5718#page=3), there is a finite Galois quasi-étale cover \(Y\to T\) such that every finite quasi-étale cover of \(Y\) is étale. The latter formulation follows from the theorem's extension property for finite étale covers of \(Y_{\mathrm{reg}}\), together with uniqueness of normalization.

Apply [Greb–Kebekus–Peternell, *Singular spaces with trivial canonical class*, Corollary 3.6 and equation (3.6.6)](https://arxiv.org/pdf/1110.5250#page=6). There is a finite quasi-étale cover

\[
P=A\times S\longrightarrow Y,
\tag{5}
\]

where \(A\) is abelian, \(\dim A=\widetilde q(Y)=\widetilde q(T)\), and \(S\) is canonical with trivial canonical sheaf and \(\widetilde q(S)=0\). Augmented irregularity is unchanged by a finite quasi-étale cover: normalized fiber products give one inequality, and finite pullback injects on first cohomology for the other. The cover in (5) is étale by the choice of \(Y\).

In dimension three, \(P\) is either an abelian threefold or

\[
P=E\times S,
\tag{6}
\]

where \(E\) is elliptic and \(S\) is a canonical K3 surface. Indeed, a one-dimensional residual factor with trivial canonical bundle would itself be elliptic, contrary to its zero augmented irregularity. A two-dimensional residual factor has Du Val singularities, and its crepant minimal resolution is a smooth K3 surface.

One must also make the product cover Galois over \(T\). Take the normal Galois closure \(\overline P\to T\) of \(P\to T\). It remains quasi-étale, since finite composita of extensions unramified at codimension-one valuations remain unramified there. It dominates \(Y\), so \(\overline P\to Y\), and hence \(\overline P\to P\), is étale. A connected finite étale cover of an abelian variety is abelian. A canonical K3 surface has trivial étale fundamental group: pull an étale cover back to its smooth K3 resolution, where it is trivial. Thus a connected finite étale cover of (6) is again \(E'\times S\), for an elliptic isogeny \(E'\to E\). Consequently

\[
T=\overline P/G
\tag{7}
\]

is literally a finite quotient of one of these products, rather than merely birational to one.

[Gachet, *Well-clipped cones under finite quotients and applications to the cone conjecture*, Theorem 1.4](https://arxiv.org/pdf/2504.01753v4#page=2) proves the movable cone conjecture for these finite quotients. The theorem permits canonical symplectic factors; its Betti-number restriction is waived in dimension two. [Example 6.3](https://arxiv.org/pdf/2504.01753v4#page=44) explicitly includes an elliptic curve times a canonical K3 surface and non-free finite actions.

The cone in that statement is

\[
\operatorname{Mov}^{+}(T)
=\operatorname{Conv}_{\mathbb R}
\left(\overline{\operatorname{Mov}}(T)\cap N^1(T)_{\mathbb Q}\right),
\tag{8}
\]

not an assumed effective movable cone. The theorem gives a rational polyhedral fundamental cone \(\Pi\) with

\[
\operatorname{Mov}^{+}(T)
=\bigcup_{g\in\operatorname{PsAut}^{*}(T)}g\Pi.
\tag{9}
\]

The group in (9) is finite because it is an image of a subgroup of \(\operatorname{Bir}(T)\). The union is therefore closed. Its convexity makes it a rational polyhedral cone, generated by the union of finitely many rational generating sets. Rational interior movable classes are dense in the closed movable cone, so

\[
\overline{\operatorname{Mov}}(T)
=\operatorname{Mov}^{+}(T)
\quad\text{is rational polyhedral}.
\tag{10}
\]

There is no nonvanishing assumption hidden in this closure step.

For completeness, rational classes in this cone are actually numerically effective. On an abelian variety, the closed movable cone equals the nef cone, and every rational nef class has an effective representative after a numerically trivial twist: it is the pullback of an ample class from an abelian quotient. On \(E\times S\), the vanishing \(q(S)=0\) gives

\[
N^1(E\times S)_{\mathbb Q}
=p_E^*N^1(E)_{\mathbb Q}\oplus p_S^*N^1(S)_{\mathbb Q}.
\tag{11}
\]

Restriction of a movable system to a general \(S\)-fiber is a movable surface system and hence nef; restriction to a general elliptic fiber has nonnegative degree. Thus closed movable classes on the product are nef. Conversely nef classes are limits of ample classes. A rational nef class on the K3 factor is numerically effective by Riemann–Roch on its smooth crepant resolution, followed by pushforward; its negative has no sections unless the class is zero. The elliptic summand is numerically represented by a nonnegative multiple of a point.

Finite quotient pullback identifies the nef and closed movable cones with the invariant cones upstairs, as in [Gachet, the finite-quotient cone identities preceding Definition 1.1](https://arxiv.org/pdf/2504.01753v4#page=1). Hence

\[
\overline{\operatorname{Mov}}(T)=\operatorname{Nef}(T).
\tag{12}
\]

If \(U\) is rational nef on \(T\), represent its pullback to \(\overline P\) by an effective rational divisor \(\Delta\). The class of \(p_*\Delta/\deg p\) is \(U\), so \(U\in\operatorname{Eff}(T)\). This pushforward handles possible numerically trivial twists upstairs; semiampleness on the canonical target is not being assumed.

Finally, (1) gives

\[
F_T=\overline{\operatorname{Mov}}(T)\cap\ker\xi_T.
\tag{13}
\]

A nonzero exposed face of the rational polyhedral cone (10) contains a nonzero rational generator. Equations (12) and the preceding effectivity argument put that generator in \(\operatorname{Eff}(T)\), contradicting (1). This proves (2). For the target of the divergent reduction, finiteness of \(\operatorname{Bir}(T)\) follows from finiteness of \(\operatorname{Bir}(X)\) by birational conjugation.

## Exceptional-square rigidity

The next lemma is independent of the energy and Chern hypotheses.

**Lemma.** Let \(X\dashrightarrow T\) be a projective crepant birational contraction from a smooth projective Calabi–Yau threefold to a projective \(\mathbb Q\)-factorial canonical threefold. Let \(E_1,\ldots,E_k\) be exactly its contracted prime divisors. If

\[
V\in\operatorname{span}_{\mathbb R}\{E_1,\ldots,E_k\},
\qquad V_X^2\equiv0,
\tag{14}
\]

then \(V=0\). The same assertion holds on every smooth marked small modification of \(X\).

Choose a sufficiently divisible ample divisor \(A_T\) on \(T\). Its strict-transform system on \(X\) has no fixed divisor: a general member downstairs avoids the generic point of every exceptional center. Its class \(A\) is big and movable, and its section ring is the section ring of \(A_T\). The accepted finite descent for a rational big movable class supplies an \(A\)-directed sequence of smooth flops to a smooth model \(Y\) on which \(A_Y\) is nef. The associated semiample morphism is

\[
g:Y\longrightarrow T,
\qquad A_Y=g^*A_T.
\tag{15}
\]

Thus a smooth simultaneous morphism model exists for the specified contraction. This construction uses the section ring of one ample target divisor; it does not reconstruct the target's wall system.

For each crossed wall, orient \(\beta\) as the effective curve class before the flop. The directed condition is \(A\beta<0\). The polarized flop formula gives

\[
(AV^2)_{\mathrm{after}}-(AV^2)_{\mathrm{before}}
=-W_\beta(A\beta)(V\beta)^2\ge0.
\tag{16}
\]

Starting from (14), this yields \(g^*A_T\,V_Y^2\ge0\). Exceptional negativity gives the reverse inequality. More precisely, a general surface section through a general point of each exceptional image curve identifies its coefficient with the negative-definite intersection form of the exceptional curves of a surface resolution. Distinct image curves do not mix in this one-cycle calculation; divisors mapping to points contribute zero. Therefore

\[
g^*A_T\,V_Y^2\le0,
\tag{17}
\]

and its kernel in the exceptional span is exactly the span of the point-exceptional divisors.

Every nonnegative increment in (16) must vanish. Hence \(V\beta=0\) for every crossed wall. The ordinary square itself is consequently unchanged by those flops, so \(V_Y^2\equiv0\). Equality in (17) puts \(V_Y\) in the point-exceptional span. Cut \(Y\) by a general very ample smooth surface. The intersections with those divisors are curves contracted by the induced map to the normalization of the image surface, and their intersection matrix is negative definite. A nonzero \(V_Y\) would therefore satisfy \(BV_Y^2<0\) for that very ample \(B\), contradicting \(V_Y^2\equiv0\). This proves the lemma.

## Rational directions in a movable-lift fiber

Return to the divergent source setup. Write

\[
F=\overline{\operatorname{Eff}}(X)\cap\mathcal E_D,
\qquad G=F\cap\overline{\operatorname{Mov}}(X),
\qquad S=\operatorname{span}_{\mathbb R}G.
\tag{18}
\]

The accepted divergent calculation makes \(Q_{\mathcal E}\le0\) on the finite-energy hyperplane and puts every \(U\in G\) in its radical. This last statement uses movability, not \(\mu(D)=0\).

There is a stronger moment for these movable classes. Put \(u_\beta=U\beta\). Since \(Q_{\mathcal E}(U,U)=0\), the exact wall formula becomes

\[
Q_t(U,U)
=t\left(HU^2-\sum_{\mathrm{head}}W_\beta h_\beta u_\beta^2\right)
-\sum_{\mathrm{tail}}W_\beta a_\beta u_\beta^2.
\tag{19}
\]

Movability gives \(Q_t(U,U)\ge0\), so

\[
\sum_{\beta\in J_D}W_\beta h_\beta(U\beta)^2
\le HU^2<\infty.
\tag{20}
\]

By taking differences and finite linear combinations, the series in (20) is finite for every \(U\in S\). If \(U\) is rational, choose \(m>0\) with \(mU\) integral. Both \(W_\beta\) and \(h_\beta\) are positive integers. A nonzero summand is then at least \(1/m^2\), and consequently

\[
\#\{\beta\in J_D:U\beta\ne0\}<\infty
\qquad(U\in S\cap N^1(X)_{\mathbb Q}).
\tag{21}
\]

Assume now that the minimal rational envelope of \(D\) is all of \(N^1(X)_{\mathbb R}\). On a sufficiently late smooth wall model \(Y\), all the finitely many walls in (21) have been crossed. Since \(U\in\operatorname{rad}Q_{\mathcal E}\),

\[
D_YU_Y^2=Q_{\mathcal E}(U,U)=0.
\tag{22}
\]

The functional \(U_Y^2\) is rational. Full rational rank of \(D_Y\) therefore implies

\[
U_Y^2\equiv0.
\tag{23}
\]

Let \(K\) be the rational span of the prime divisors contracted to \(T\). The exceptional-square lemma excludes (23) for nonzero \(U\in K\). Thus

\[
\boxed{S\cap K\cap N^1(X)_{\mathbb Q}=\{0\}.}
\tag{24}
\]

This excludes rational directions in the span of movable-lift differences. It does not make that span rational, and so does not prove its vanishing when \(\dim K>1\).

If exactly one prime is contracted, \(K\) is a rational line. A nonzero \(S\cap K\) would contain its rational generator, contradicting (24). The quotient map is therefore injective on \(S\). The preceding face reduction gives \(\pi(G)=F_T\), so every class in \(F_T\) has a unique movable lift, and the inverse is linear on \(\operatorname{span}F_T\).

On the smooth morphism model (15), divisorial Zariski decomposition now identifies that inverse as

\[
U\longmapsto P_\sigma(g^*U)
\qquad(U\in F_T).
\tag{25}
\]

Indeed, the pullback lies in the source face, its negative part is exceptional because \(U\) is movable, and its positive part is a movable lift. In particular,

\[
P_\sigma(g^*D_T)=D_Y.
\tag{26}
\]

The exceptional coefficient is linear along \(F_T\). Rationality of that linear map, and control of its transverse variation, are not asserted.

## Transfer of the initial slope

Continue with one exceptional prime and full rational rank. Positive products are unchanged on removing the divisorial negative part, by [Lehmann, Proposition 4.13](https://arxiv.org/pdf/1103.0440#page=16). Equation (26) gives

\[
\left\langle(g^*D_T)^2\right\rangle
=\left\langle D_Y^2\right\rangle
=\ell_D.
\tag{27}
\]

For an ample class \(A_T\), its pullback is big. The boundary positive product permits any big perturbing class, by [Boucksom–Favre–Jonsson, Definition 2.10](https://arxiv.org/pdf/math/0608260#page=14). Volume differentiation, [their Theorem A](https://arxiv.org/pdf/math/0608260#page=2), and birational invariance therefore give

\[
\lim_{t\downarrow0}
\frac{\operatorname{vol}_T(D_T+tA_T)}t
=3\ell_D\cdot g^*A_T.
\tag{28}
\]

The nonbig volume at \(t=0\) is zero. More explicitly, the derivative for \(t>0\) converges to the right side of (28), and integration gives the displayed limit. This proof takes place on the smooth morphism model and requires no positive-product theory on a singular target beyond birational volume invariance.

The divergent-source functional has the form \(\ell_D=\lambda\xi_D\), with \(\lambda\ge0\). Since \(\xi_D\) descends,

\[
\lim_{t\downarrow0}
\frac{\operatorname{vol}_T(D_T+tA_T)}t
=3\lambda\xi_T(A_T).
\tag{29}
\]

The nonzero supporting functional is positive on every ample target class. Thus zero initial slope is equivalent on source and target, and positive initial slope remains positive. If \(\lambda=0\), the same proof applies to any big \(A_T\), since its pullback is big, and gives \(\operatorname{vol}_T(D_T+tA_T)=o(t)\).

## Transfer of quadratic-ratio divergence

This step permits any number of exceptional primes and does not use uniqueness of movable lifts, full rational rank, or a Chern-zero hypothesis.

Use the simultaneous smooth morphism model \(g:Y\to T\). The closed movable class \(D_Y\) satisfies

\[
g^*D_T=D_Y+N,
\qquad N\ge0\text{ exceptional}.
\tag{30}
\]

For a rational movable system, its total pullback from the target differs from its strict transform by an effective exceptional divisor. Approximation gives (30) for the closed movable class.

Choose an effective exceptional divisor \(R\) with \(-R\) relatively ample. One construction is \(R=g^*g_*B-B\), where \(B\) is ample on \(Y\): it is exceptional, \(-R\) is relatively ample, and negativity makes \(R\) effective. For any ample \(A_T\) and sufficiently small \(\epsilon>0\),

\[
A_Y=g^*A_T-\epsilon R
\quad\text{is ample}.
\tag{31}
\]

Then

\[
g^*(D_T+tA_T)-(D_Y+tA_Y)
=N+t\epsilon R\ge0.
\tag{32}
\]

Monotonicity and birational invariance of volume give

\[
\operatorname{vol}_T(D_T+tA_T)
\ge\operatorname{vol}_Y(D_Y+tA_Y).
\tag{33}
\]

The divergent-source cubic estimate says that the right side divided by \(t^2\) tends to infinity. No fresh wall analysis is necessary after changing the smooth seed or the big perturbing direction: the strict transform of a big class remains big, and any big class \(B\) numerically dominates \(\delta H\) for some \(\delta>0\), since \(B-\delta H\) is pseudoeffective. Hence

\[
\operatorname{vol}(D+tB)
\ge\operatorname{vol}(D+\delta tH).
\tag{34}
\]

Equations (33)–(34) prove (3) for every big target direction.

When the one-prime full-rank hypotheses and source zero slope also hold, (29) and (3) give (4). Suppose \(T\dashrightarrow T'\) were a projective \(\mathbb Q\)-factorial small modification on which \(D_{T'}\) were nef. For an ample \(A'\) on \(T'\), its strict transform \(A\) on \(T\) is big. Volumes of corresponding divisors are equal across the small modification. Thus (4) applies to

\[
\operatorname{vol}_{T'}(D_{T'}+tA')
=(D_{T'}+tA')^3.
\tag{35}
\]

The zero linear slope forces \(D_{T'}^2A'=0\), and the right side of (35) is then \(O(t^2)\). This contradicts its divergent quadratic ratio. Therefore no such nef model exists.

## Remaining scope

The surviving canonical face has zero augmented irregularity. Its residual geometry cannot be delegated to a product cover. Exceptional-square rigidity gives a genuine restriction on rational lift directions, and the volume lower bound survives every finite divisorial removal.

For several exceptional primes, (24) still allows an irrational subspace of movable-lift differences. Without its elimination, the positive part of \(g^*D_T\) need not be identified with the chosen source class, so the equality of initial slopes is not asserted there. None of these results proves a rational effective point in the remaining face, a general zero-Chern-to-zero-slope implication, or the original deformation-finiteness statement.
