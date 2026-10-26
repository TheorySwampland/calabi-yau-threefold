# Conductor growth in a sparse wall tail

Date: 2026-10-27. Status: a geometric criterion turning cofinal bounded exceptional incidence into eventual bounded incidence, and hence into unique movable lifts under full rational rank. The criterion is a uniform bound for the global sections of the normalization conductor quotient of each fixed rigid prime; eventual normality is sufficient. Under full rational rank, failure of lift uniqueness would require cubically growing conductor on a Chern-negligible family of actual walls. Neither finite birational group nor the available logarithmic budgets are presently known to supply that bound. The deductions await independent mathematical review; termination and unrestricted deformation finiteness remain unresolved.

## Result

Use the actual divergent-wall setup of [the logarithmic budget theorem](general-positive-slope-wall-selection.md). In particular, \(X\) is a smooth strict projective Calabi–Yau threefold, \(D\) is a nonbig closed movable class, the second mixed negative-wall moment diverges, and \(\mu(D)=0\). Assume \(\operatorname{Bir}(X)\) is finite. Write

\[
F=\overline{\operatorname{Eff}}(X)\cap\ker\xi_D,
\qquad G=F\cap\overline{\operatorname{Mov}}(X),
\qquad S=\operatorname{span}_{\mathbb R}G.
\tag{SW1}
\]

The actual primes in \(F\) are a finite independent list \(E_1,\ldots,E_k\), and

\[
K=\operatorname{span}_{\mathbb R}\{E_1,\ldots,E_k\}.
\]

Let \(E_{i,j}\subset X_j\) be their strict transforms along the smooth directed history. Let \(q_i\) be the irregularity of a smooth projective resolution of \(E_{i,j}\); this is independent of \(j\). For the normalization, put

\[
\nu_{i,j}:\overline E_{i,j}\longrightarrow E_{i,j},
\qquad
\mathcal Q_{i,j}
=\nu_{i,j*}\mathcal O_{\overline E_{i,j}}/\mathcal O_{E_{i,j}},
\qquad
\kappa_{i,j}=h^0(E_{i,j},\mathcal Q_{i,j}).
\tag{SW2}
\]

Suppose for each \(i\) there is a finite constant \(M_i\) such that

\[
\kappa_{i,j}\le M_i
\quad\text{for all sufficiently large }j.
\tag{SW3}
\]

Then every sufficiently late primitive wall class \(\beta_j\) satisfies

\[
\boxed{
|E_i\beta_j|\bigl(|E_i\beta_j|^2-1\bigr)
\le6(q_i+M_i).
}
\tag{SW4}
\]

Thus the entire late exceptional incidence vector lies in a fixed finite integral set. This is an eventual assertion, unlike the cofinal bound \(T_\beta\le12\) from the logarithmic budget. It allows arbitrary residue contact, reducible centers, and the general positive local flop spectrum.

Every real \(V\in S\cap K\) consequently has finite support on the actual \(D\)-negative wall set. If the minimal rational envelope of \(D\) is all of \(N^1(X)_{\mathbb R}\), then

\[
\boxed{S\cap K=0.}
\tag{SW5}
\]

The target obtained by contracting all the fixed primes therefore has a unique closed movable lift for every class of its descended face; the lift is linear on the face span. The existing initial-slope transport applies with any number of exceptional primes.

Eventual normality gives (SW3) with \(M_i=0\). More particularly, if the late transforms are normal and \(q_i=0\), then

\[
E_i\beta_j\in\{-1,0,1\},
\qquad
E_i\beta_j\ne0\Longrightarrow W_{\beta_j}=w_{\beta_j}.
\tag{SW6}
\]

The criterion only asks for bounded \(\kappa_{i,j}\); it does not require normality, a fixed conductor support, or bounded local singularity type. It also does not prove termination: incidences may remain nonzero for individual exceptional primes, and the case \(k=0\) is untouched.

## Cohomology of a rigid prime

First consider one prime \(E_j\), without any wall-energy assumption. The [finite fixed-face reduction](general-divergent-face-reduction.md) gives

\[
h^0(X_j,\mathcal O_{X_j}(E_j))=1.
\tag{SW7}
\]

Alternatively, (SW7) follows on every small modification from its validity on the original model: sections of corresponding rank-one reflexive sheaves are unchanged across an isomorphism in codimension one. Since \(E_j\) is Cartier on a smooth threefold, it is a projective integral Gorenstein surface. Adjunction and \(K_{X_j}\simeq\mathcal O_{X_j}\) give

\[
0\longrightarrow\mathcal O_{X_j}
\longrightarrow\mathcal O_{X_j}(E_j)
\longrightarrow\omega_{E_j}\longrightarrow0.
\]

The first two spaces of global sections both have dimension one, and \(H^1(X_j,\mathcal O_{X_j})=0\). Hence \(H^0(E_j,\omega_{E_j})=0\). Serre duality on the Gorenstein surface gives

\[
h^2(E_j,\mathcal O_{E_j})=0,
\qquad
\chi(\mathcal O_{E_j})=1-h^1(E_j,\mathcal O_{E_j})\le1.
\tag{SW8}
\]

No normality has been used.

Let \(\nu_j:\overline E_j\to E_j\) be the normalization and \(\mathcal Q_j\) its quotient in (SW2). The quotient has support of dimension at most one. The normalization exact sequence and (SW8) therefore imply \(H^2(\overline E_j,\mathcal O_{\overline E_j})=0\). Both integral projective surfaces have only constant global functions, so the same sequence gives

\[
0\longrightarrow H^0(\mathcal Q_j)
\longrightarrow H^1(\mathcal O_{E_j})
\longrightarrow H^1(\mathcal O_{\overline E_j})
\longrightarrow H^1(\mathcal Q_j)
\longrightarrow0.
\tag{SW9}
\]

Take a smooth projective resolution \(\pi_j:\widetilde E_j\to\overline E_j\). Since the target is normal, \(\pi_{j*}\mathcal O_{\widetilde E_j}=\mathcal O_{\overline E_j}\), while \(R^1\pi_{j*}\mathcal O_{\widetilde E_j}\) is supported at finitely many points. The Leray sequence injects \(H^1(\mathcal O_{\overline E_j})\) into \(H^1(\mathcal O_{\widetilde E_j})\). All the \(\widetilde E_j\) are birational smooth projective surfaces, so their irregularity is one fixed integer \(q\). Consequently

\[
\boxed{
\kappa_j\le h^1(\mathcal O_{E_j})\le\kappa_j+q.
}
\tag{SW10}
\]

This separates the two possible sources of irregularity. The normalization contributes at most the fixed \(q\); unbounded \(h^1(\mathcal O_{E_j})\) is exactly unbounded global conductor contribution.

For a normal transform, \(\kappa_j=0\), so \(0\le h^1(\mathcal O_{E_j})\le q\). If \(q=0\), (SW9) gives the more precise identity

\[
\boxed{
h^1(\mathcal O_{E_j})=h^0(\mathcal Q_j),
\qquad H^1(\mathcal Q_j)=0,
\qquad \chi(\mathcal O_{E_j})=1-h^0(\mathcal Q_j).
}
\tag{SW11}
\]

The resolution Leray sequence also shows that every normal transform with \(q=0\) has rational singularities: both \(H^1(\mathcal O_{\widetilde E_j})\) and \(H^2(\mathcal O_{\overline E_j})\) vanish, so \(R^1\pi_{j*}\mathcal O_{\widetilde E_j}=0\). The boundedness argument does not require this additional conclusion.

## Arithmetic genus across an actual wall

At a rank-one smooth flop, orient the primitive wall class \(\beta\) as effective before the flop, and put \(e=E\beta\in\mathbb Z\). With the accepted local multiplicities,

\[
w_\beta=\sum_{d\ge1}d\,n_{d,\beta},
\qquad
W_\beta=\sum_{d\ge1}d^3n_{d,\beta},
\qquad W_\beta\ge w_\beta\ge1.
\tag{SW12}
\]

The cubic and Chern transport formulas are

\[
(E^+)^3=E^3-W_\beta e^3,
\qquad
c_2(X^+)E^+=c_2(X)E+2w_\beta e.
\tag{SW13}
\]

These are sums over the actual local spectrum; a reducible center does not require choosing a smooth irreducible replacement. Riemann–Roch on the smooth Calabi–Yau ambient space gives

\[
\chi(\mathcal O_E)=\frac{2E^3+c_2(X)E}{12}.
\]

Combining this identity with (SW8) and (SW13) yields the exact integer jump

\[
\boxed{
\delta_\beta(E):=
h^1(\mathcal O_{E^+})-h^1(\mathcal O_E)
=\frac{W_\beta e^3-w_\beta e}{6}.
}
\tag{SW14}
\]

Integrality is also visible term by term from \((de)^3-de\in6\mathbb Z\). For \(|e|\ge1\),

\[
6|\delta_\beta(E)|
=|e|\bigl(W_\beta e^2-w_\beta\bigr)
\ge |e|\bigl(|e|^2-1\bigr).
\tag{SW15}
\]

Under (SW3), both endpoint \(h^1\) values lie in \([0,q+M]\), so \(|\delta_\beta(E)|\le q+M\). This proves (SW4), including \(e=0\). If \(q=M=0\), the jump is zero. A nonzero \(e\) must then satisfy \(W_\beta e^2=w_\beta\), which proves (SW6).

The same argument gives an explicit necessary singularity increase without assuming boundedness:

\[
\boxed{
\max(\kappa_j,\kappa_{j+1})
\ge\frac{|e_j|(|e_j|^2-1)}6-q.
}
\tag{SW16}
\]

Indeed, the maximum of the two nonnegative \(h^1\) values is at least the absolute value of their difference, and (SW10) then applies. Large exceptional incidence therefore forces cubic growth of conductor sections on at least one of the adjacent actual models. Growth of the fixed normalization irregularity cannot account for it.

## From bounded incidence to a unique lift

The stronger movable-face moment is

\[
\sum_{\beta\in J_D}W_\beta h_\beta(V\beta)^2<\infty
\qquad(V\in S),
\qquad h_\beta=H\beta\in\mathbb Z_{>0}.
\tag{SW17}
\]

Let \(V=\sum_i v_iE_i\in S\cap K\), allowing arbitrary real coefficients. By (SW4), the sufficiently late numbers \(V\beta\) belong to one fixed finite set. Its nonzero elements have a positive minimum absolute value. Since \(W_\beta h_\beta\ge1\), (SW17) permits only finitely many nonzero values. Thus \(V\beta=0\) on every sufficiently late wall.

Let \(W(V)\) be the smallest rational subspace containing \(V\). Because \(K\) is rational, \(W(V)\subseteq K\). Each rational wall functional annihilating \(V\) annihilates \(W(V)\), so every rational \(U\in W(V)\) has finite wall support. Moreover \(K\subseteq\operatorname{rad}Q_{\mathcal E}\), using \(\mu(D)=0\). After crossing all the finitely many walls with \(U\beta\ne0\), the actual cubic formula gives

\[
D_YU_Y^2=Q_{\mathcal E}(U,U)=0.
\tag{SW18}
\]

Under full rational rank of \(D\), the rational functional \(U_Y^2\) must vanish identically. The [exceptional-square rigidity lemma](general-reduced-face-geometry.md#exceptional-square-rigidity) then forces \(U=0\). If \(V\ne0\), its rational envelope would contain a nonzero rational vector. This contradiction proves (SW5).

Pushforward to the fixed-face contraction has kernel \(K\) and maps \(G\) onto the target face. Its restriction to \(S\) is therefore injective, giving the asserted unique linear lift. On a simultaneous smooth morphism model \(g:Y\to T\), it is \(U\mapsto P_\sigma(g^*U)\). The [existing positive-product argument](general-residue-wall-lift-rigidity.md#the-resulting-target-statement) gives the initial-slope transport without any further incidence assumption.

There is a useful contrapositive. Under full rational rank, if \(S\cap K\ne0\), choose \(0\ne V\in S\cap K\). Its nonzero wall support must be infinite, and its incidence vectors must escape every finite integral set. By (SW16), at least one fixed prime has unbounded, cubically large conductor spikes on that support. At the same time, the [Chern concentration theorem](general-positive-slope-wall-selection.md#concentration-on-the-rational-annihilator) says

\[
\frac{\sum_{V\beta\ne0}w_\beta\min(a_\beta,t h_\beta)}
{\sum_\beta w_\beta\min(a_\beta,t h_\beta)}
\longrightarrow0.
\tag{SW19}
\]

Thus failure of lift uniqueness would be carried by actual walls of asymptotically zero normalized Chern mass and by unbounded conductor on a fixed finite set of surfaces. This is stronger than simply leaving an arbitrary irrational cancellation in \(K\).

## What the logarithmic budget controls

For one initial prime \(E\), set

\[
\phi_\beta(t)=\min(a_\beta,t h_\beta),
\qquad
B(t)=\sum_\beta w_\beta\phi_\beta(t).
\]

The exact subboundary budget gives

\[
\sum_\beta W_\beta\phi_\beta(t)(E\beta)^2
\le3B(t)+\frac32tHZ_E.
\tag{SW20}
\]

It supplies a weighted fractional variation bound for the arithmetic genus. From (SW14),

\[
|\delta_\beta(E)|^{2/3}
\le6^{-2/3}W_\beta^{2/3}(E\beta)^2
\le6^{-2/3}W_\beta(E\beta)^2.
\]

Consequently

\[
\boxed{
\sum_\beta\phi_\beta(t)|\delta_\beta(E)|^{2/3}
\le6^{-2/3}\left(3B(t)+\frac32tHZ_E\right).
}
\tag{SW21}
\]

This does not give a bound for the unweighted partial sums of the signed integer jumps in (SW14), or for \(\sup_j\kappa_j\). The weights shrink along the remaining wall tail, and the controlled power is \(2/3\). Averaging over all reduced subboundaries produces the established quadratic incidence budget; it does not remove these features. The sharper positive-slope transverse estimate \(R_t(E)=o(c_2(Y_t)L_t)\) likewise does not supply an unweighted genus estimate.

There is a stronger conclusion at an individual zero \(\Psi_E\) step. The [zero-wall descent theorem](general-reflexive-zero-wall-descent.md#result) makes the logarithmic sheaf a pullback vector bundle near the contraction. Its determinant is \(\mathcal O(E)\), hence

\[
\Psi_E D=\Psi_{E^+}D^+
\Longrightarrow EC=0
\quad\text{for every contracted curve }C.
\tag{SW22}
\]

In particular, the arithmetic genus is unchanged. If every prime logarithmic sheaf has zero \(\Psi\) cost on a late tail, every exceptional incidence is zero there. The finite weighted \(\Psi\) budgets have not been upgraded to this eventual-zero statement. Zero normalized-discriminant cost \(\Theta\) is weaker: its equality case permits a determinant twist and does not imply (SW22).

The [actual negative-weight matrix theorem](general-mixed-initial-invariant.md#what-exactness-adds-to-the-weights) gives \(NE_iE_j\succeq0\) and \(N^3>0\) for a nonzero actual \(N=N_\sigma(L)\), when \(L|_{\operatorname{Supp}N}\equiv0\) and a finite directed history to the specified common nef endpoint is available. Those hypotheses are separate from the present infinite noneffective tail. Even within that theorem, the conclusion is a lower sign for \(NB^2\); it supplies no upper bound for \(2E_i^3+c_2E_i\), nor the lower bound for this expression needed to bound \(h^1(\mathcal O_{E_i})\). No conductor bound is obtained from it here.

## A compact conductor obstruction

[Gendler–Kim–McAllister–Moritz–Stillman, *Superpotentials from Singular Divisors*, §5.1, equations (5.20)–(5.21)](https://arxiv.org/pdf/2204.06566#page=25) exhibit a compact Calabi–Yau flop orbit of rigid irreducible divisors \(E^{(\ell)}\), exceptional on suitable models, with

\[
h^\bullet(\mathcal O_{\overline E^{(\ell)}})=(1,0,0),
\qquad
h^1(\mathcal O_{E^{(\ell)}})
=2(\ell+1)\ell(\ell-1)(\ell-2).
\tag{SW23}
\]

By (SW11), these are unbounded conductor-section dimensions. Fixed normalization cohomology, rigidity and exceptional origin do not by themselves give (SW3).

This example has infinite birational group. Indeed, its two quadratic \(\mathbb P^1\) projections give deck involutions fixing the base class \(H_3\), with

\[
\tau_1^*H_1=-H_1+2H_2+4H_3,
\qquad
\tau_2^*H_2=2H_1-H_2+4H_3,
\]

and each fixes the other fiber class. The product acts, in a suitable order, by

\[
\begin{pmatrix}-1&-2&0\\2&3&0\\4&12&1\end{pmatrix}
=\Lambda^2,
\]

which has infinite order. This uses the actual quadratic projections from equation (5.9), not an inference from equality of topological invariants. No finite-\(\operatorname{Bir}\) example, zero-envelope tail, or counterexample to the present criterion is claimed.

## Containment does not preserve normality

There is also an explicit local geometric limitation. In the Atiyah model

\[
X=\operatorname{Tot}\bigl(\mathcal O_{\mathbb P^1}(-1)^{\oplus2}\bigr),
\]

choose a surjection

\[
\mathcal O(-1)^{\oplus2}\twoheadrightarrow\mathcal O(m),
\qquad m\ge1,
\]

given by two sections of \(\mathcal O(m+1)\) with no common zero. Its kernel is \(\mathcal O(-m-2)\). The total space of the kernel is a smooth divisor \(E\subset X\), contains the zero section \(C\), and has \(EC=m\).

On the common blow-up, the strict transform of \(E\) is isomorphic to \(E\), because \(C\) is Cartier in that surface. Its intersection with the exceptional \(\mathbb P^1\times\mathbb P^1\) is the graph of a degree-\(m+1\) map. The opposite contraction maps this graph onto the new exceptional curve with degree \(m+1\). The induced map from \(E\) to its strict transform \(E^+\) is proper, finite and birational, so it is the normalization. Since the degree on the conductor curve is greater than one, \(E^+\) is nonnormal there.

Both centers are contained in the corresponding divisors, and \(X\setminus E\simeq X^+\setminus E^+\). Thus containment, an unchanged complement, and an unchanged normalization do not preserve normality. This is an actual local flop construction, not a compact finite-\(\operatorname{Bir}\) realization; no projective arithmetic-genus computation is inferred from its noncompact total space. It also need not have zero \(\Psi\) cost: here \(EC=m\ne0\), in agreement with (SW22).

## Remaining mechanism

The new sufficient input is a bound on global conductor sections of the fixed rigid primes. It is weaker than eventual normality and stronger than the cofinal incidence conclusion currently supplied by the logarithmic budget. Under full rational rank it would settle all exceptional movable-lift ambiguity, but it would still leave the noneffective movable tail on the reduced target.

Finite birational group has so far supplied a finite list of primes and their joint contraction. A further argument must control how their nonnormal structures change across the sparse charged walls, or eliminate those walls by another geometric mechanism. Neither fixed normalization irregularity, zero normalized-discriminant descent alone, containment of the centers, the supported-weight matrix sign, nor the present weighted charge bounds supplies that missing control.

Continuation on 2026-10-27, thirty-seventh batch: The [local-threshold criterion](general-finite-birational-conductor.md) supplies incidence bounds from an lc coefficient and makes conductor growth coincide with threshold collapse on the relevant negative side. Actual type-III contractibility gives coefficient one while it persists. Fixed-target vertical tails and the stated weak-del-Pezzo contained tails terminate; general finite-Bir attainment remains open.
