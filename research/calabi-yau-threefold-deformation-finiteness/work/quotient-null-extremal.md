# Extremal second-Chern current and the measurable null-potential factor

Date: 2026-10-14. Status: new derived decomposition and analytic nonconcentration theorem. The result isolates the remaining transverse freedom of null metrics. It does not prove ambient metric uniqueness or nonvanishing.

Every positive closed second-Chern current admits a decomposition into genuinely extremal positive closed currents. Every null-metric potential difference is constant on each extreme component, possibly with value \(-\infty\). Moderateness of the original current makes these constants finite simultaneously for any prescribed countable family. In the residual geometry, almost every component also charges no proper analytic subset. The chosen potentials define a canonical conditional decomposition independent of the Choquet representation; full support and moderation of individual components remain unproved.

## Setting

Retain the residual threefold and the accepted bounded-potential currents from [quotient-null-interior-rigidity.md](quotient-null-interior-rigidity.md). Thus
\[
H^2(X,\mathbb R)=N^1(X)_{\mathbb R},\qquad
W=\ker(c_2(X)\cdot-),\qquad \dim W=3.
\]
Fix positive closed currents \(P_1,P_2,P_3\), with Hölder potentials and linearly independent classes spanning \(W\), and put
\[
P_0=P_1+P_2+P_3,\qquad D_0=[P_0].
\tag{1}
\]
For \(\alpha=\sum_i a_i[P_i]\in W\), use the linear reference
\[
\mathcal P(\alpha)=\sum_i a_iP_i.
\]
Every positive closed \((1,1)\)-current \(Q\) of class \(\alpha\) has a global potential difference
\[
Q=\mathcal P(\alpha)+dd^c\varphi_Q,\qquad \varphi_Q\le0,
\tag{2}
\]
with an additive constant fixed. The reference need not be positive.

Fix a Kähler form \(\omega\) and a positive multiple \(\beta\) of \(c_2(X)\) with \(\beta\cdot[\omega]=1\). Let
\[
\mathcal C=\{S\ge0:\ dS=0,\ [S]=\beta\},
\qquad \sigma_S=S\wedge\omega.
\tag{3}
\]
Thus every \(\sigma_S\) is a probability measure. Normalize the accepted moderate current \(R=T_+\wedge T_-\) to belong to \(\mathcal C\). One may instead use the normalized moderate orbit square.

The accepted truncation theorem has the following scope:
\[
d\bigl(F(\varphi_Q)S\bigr)=0
\quad
\text{for every }S\in\mathcal C
\text{ and every bounded Borel }F.
\tag{4}
\]
No moderation of \(S\) is required. The bounded \(P_i\) have zero product with \(S\); embedding a small multiple of \(Q\) into the class \(D_0\), as in the cited note, reduces (4) to its compact Dirichlet lemma. The value \(-\infty\) is permitted.

## A compact face of the current cone

**Proposition.** The set \(\mathcal C\) is a compact metrizable face of the compact convex set of all positive closed curve currents of \(\omega\)-mass one. Its extreme points generate extreme rays of the full cone of positive closed curve currents.

**Proof.** Positivity and fixed mass give weak compactness. On this mass-bounded set the weak topology is metrizable using countably many dense smooth test forms. Closedness and the cohomology condition are weakly closed.

Suppose \(S\in\mathcal C\) and
\[
S=S_1+S_2,\qquad S_i\ge0,\qquad dS_i=0.
\]
Each \(P_j\wedge S_i\) is positive. Their sum \(P_j\wedge S\) has zero mass, hence
\[
[P_j]\cdot[S_i]=0\qquad(j=1,2,3).
\]
Poincaré duality and the hyperplane property of \(W\) put \([S_i]\) on the \(c_2(X)\) ray. Its mass determines the nonnegative coefficient. Each nonzero \(S_i\), after mass normalization, belongs to \(\mathcal C\). This proves both assertions. \(\square\)

The compact metrizable Choquet theorem gives a probability measure \(\pi\) on
\[
\mathcal E=\operatorname{Ext}(\mathcal C)
\]
such that
\[
R=\int_{\mathcal E}S\,d\pi(S).
\tag{5}
\]
The extreme boundary is \(G_\delta\), hence standard Borel. The primary input is [Choquet, *Existence et unicité des représentations intégrales au moyen des points extrémaux dans les cônes convexes*, §6, Théorème 1, p. 41](https://numdam.org/item/SB_1956-1958__4__33_0.pdf#page=10); the \(G_\delta\) assertion appears in §4, p. 39. The measure \(\pi\) need not be unique.

## Constancy on an extreme component

**Theorem.** For every \(S\in\mathcal E\) and every potential difference (2), there is
\[
a_Q(S)\in[-\infty,0]
\quad\text{such that}\quad
\varphi_Q=a_Q(S)\quad \sigma_S\text{-almost everywhere}.
\tag{6}
\]
For any prescribed countable collection \((Q_j)_{j\ge1}\), every measure (5) has a set of full measure on which all \(a_{Q_j}(S)\) are finite.

**Proof.** For a Borel set \(B\subset[-\infty,0]\), (4) makes
\[
S_B=\mathbf1_{\{\varphi_Q\in B\}}S
\]
a positive closed subcurrent. The face proposition puts its class on the same ray. If \(t=\sigma_S(\varphi_Q\in B)\) lies strictly between zero and one, then
\[
S=t\,\frac{S_B}{t}+(1-t)\,\frac{S-S_B}{1-t}
\]
is a nontrivial decomposition in \(\mathcal C\): equality \(S_B=tS\) would make an indicator equal \(t\) almost everywhere. Extremality excludes this. The distribution of \(e^{\varphi_Q}\) on \([0,1]\) is therefore a point mass, proving (6).

For a fixed \(j\), moderation of \(\sigma_R\) and boundedness of the reference potential give
\[
\int_X(-\varphi_{Q_j})\,d\sigma_R<\infty.
\]
Taking traces in (5) and using Tonelli,
\[
\int_{\mathcal E}\left(\int_X(-\varphi_{Q_j})\,d\sigma_S\right)d\pi(S)<\infty.
\tag{7}
\]
Thus \(a_{Q_j}(S)\) is finite almost surely. Intersect these full-measure sets over \(j\). \(\square\)

Constancy holds separately for every potential and every extreme current. Countability enters only in selecting a common full-measure family of components with finite constants.

There is a quantitative selection statement. If
\[
\int_X e^{-\alpha_j\varphi_{Q_j}}\,d\sigma_R\le C_j,\qquad \alpha_j>0,
\]
then
\[
\pi\{S:-a_{Q_j}(S)>t\}\le C_j e^{-\alpha_jt}.
\tag{8}
\]
For positive weights \(w_j\) summing to one, a set of measure at least \(1-\delta\) satisfies simultaneously
\[
-a_{Q_j}(S)\le\alpha_j^{-1}\log\frac{C_j}{\delta w_j}.
\tag{9}
\]
These are prescribed moment bounds, not uniform moderation of the selected component.

## Analytic support rigidity

The residual geometry supplies more than abstract Choquet theory. Choose the independently established rational nef class in the relative interior of the null face, and scale it to an integral divisor class \(D\). It satisfies
\[
D^2=\kappa c_2(X),\qquad \kappa>0,
\qquad
D^2\cdot V>0
\quad\text{for every prime divisor }V.
\tag{10}
\]
The last inequality follows from the established absence of effective \(c_2\)-null divisors. The following result needs only nefness and the last condition in (10).

**Theorem.** Let \(X\) be a smooth projective threefold and \(D\) a nef divisor with \(D^2\cdot V>0\) for every prime divisor \(V\). Then:

* Every positive closed curve current \(S\) with \(D\cdot[S]=0\), supported on a proper analytic subset, is a finite nonnegative linear combination of currents of integration over \(D\)-null curves.
* There are finitely many integral \(D\)-null curves of each fixed ample degree, and therefore only countably many in total.
* For every positive closed \(D\)-null current \(S\) and every proper analytic subset \(A\),
    \[
    \mathbf1_A S=\sum_{k=1}^r b_k[C_k],
    \qquad b_k\ge0,\qquad D\cdot C_k=0.
    \tag{11}
    \]

**Proof.** First consider a smooth projective surface \(Y\), a nef class \(L\) with \(L^2>0\), and a positive closed \((1,1)\)-current \(T\) with \(L\cdot[T]=0\). Its Siu decomposition is
\[
T=\sum_C\nu(T,C)[C]+T_{\mathrm{res}}.
\tag{12}
\]
The residual class is modified nef: the residual current itself meets the defining condition for every approximation parameter. On a surface a modified nef class is nef. These two inputs are [Boucksom, *Divisorial Zariski decompositions on compact complex manifolds*, Definition 2.2(ii), Remark 2, and Theorem 4.1](https://www.numdam.org/article/ASENS_2004_4_37_1_45_0.pdf#page=7).

All terms in (12) pair nonnegatively with \(L\), so \(L\cdot[T_{\mathrm{res}}]=0\). Hodge index makes \(L^\perp\) negative definite, whereas nefness gives \([T_{\mathrm{res}}]^2\ge0\). Thus its class is zero; positivity then gives \(T_{\mathrm{res}}=0\). Every remaining curve is \(L\)-null.

There are finitely many such curves on \(Y\). Their numerical classes are linearly independent: a relation would give numerically equivalent effective real divisors \(E,F\) with disjoint components, and then \(E^2=E\cdot F\ge0\), contrary to Hodge index for the nonzero \(L\)-orthogonal class of \(E\). A relation of only one sign is impossible by intersection with an ample class. Their number is consequently at most \(\rho(Y)-1\). This proves finite divisoriality of \(T\).

Now suppose \(\operatorname{supp}S\subset V\), where \(V\) is an irreducible surface in \(X\). Analytic restrictions of positive closed currents are positive closed: apply the Skoda–El Mir extension theorem to the complement and subtract. An explicit reference is [Demailly, *\(L^2\) vanishing theorems for positive line bundles and adjunction theory*, Corollary 1.19](https://arxiv.org/pdf/alg-geom/9410022#page=11). Splitting off the part on \(Z=\operatorname{Sing}V\), the support theorem gives
\[
S=\sum_{C\subset Z}b_C[C]+S_0,\qquad \mathbf1_ZS_0=0.
\tag{13}
\]
There are finitely many curve components in \(Z\); a positive closed curve current supported on finitely many points vanishes. Nefness makes every positive closed summand in (13) \(D\)-orthogonal.

Choose an embedded projective resolution \(\pi:X'\to X\), isomorphic outside \(Z\), with smooth strict transform \(j:\widetilde V\hookrightarrow X'\). The strict transform \(S'_0\) exists with finite mass and is positive closed. This is precisely [Alessandrini–Bassanelli, *Transforms of currents by modifications and 1-convex manifolds*, Theorem 4.1 and Proposition 4.6](https://ir.library.osaka-u.ac.jp/repo/ouka/all/5464/1576ojm.pdf#page=15): the exceptional divisor is compact, \(X'\) is Kähler, and \(S_0\) has no mass on the center.

The current \(S'_0\) is supported on the smooth submanifold \(\widetilde V\), so it equals \(j_*T\) for a positive closed \((1,1)\)-current \(T\) there. Locally, normal coordinates \(f\) satisfy \(fS'_0=0\); closedness gives \(df\wedge S'_0=0\), yielding this intrinsic current. Its pushforward is \(S_0\). Therefore
\[
L=(\pi\circ j)^*D,\qquad
L^2=D^2\cdot V>0,\qquad
L\cdot[T]=D\cdot[S_0]=0.
\]
The smooth-surface argument makes \(T\) a finite sum of \(L\)-null curves. Push forward; exceptional curves mapping to points contribute zero. This proves the assertion for \(V\). Successive analytic restrictions treat the finitely many surface and curve components of a general proper analytic support. Applying the result to \(\mathbf1_A S\) proves (11).

Finally, a positive-dimensional family of distinct integral \(D\)-null curves contains a one-dimensional parameter subfamily, which sweeps an irreducible surface \(V\). All but finitely many members avoid being contained in \(\operatorname{Sing}V\); their distinct strict transforms would give infinitely many null curves for the nef and big class \(D|_{\widetilde V}\), contradicting the surface result. For each fixed ample degree the Chow variety is of finite type, the integral-cycle locus is open, and degree against \(D\) is constant on a connected component. Hence an integral null cycle must be an isolated Chow point; there are finitely many in each degree. \(\square\)

Neither the nef dimension \(n(D)=3\) nor the particular class \(c_2(X)\) was required in this theorem.

**Corollary.** In every representation (5), almost every component \(S\) charges no proper analytic subset of \(X\), simultaneously for all such subsets. Its support is therefore Zariski dense. The same conclusion holds for any barycentric representation of \(R\) by elements of \(\mathcal C\), whether or not they are extreme.

**Proof.** Enumerate the null curves as \(C_1,C_2,\ldots\). The trace of \(R\) gives each zero mass, so
\[
0=\sigma_R(C_k)=\int_{\mathcal E}\sigma_S(C_k)\,d\pi(S).
\]
The integrands are nonnegative Borel functions of \(S\). Countability provides a common full-measure set on which all these masses vanish. For each such \(S\), formula (11) then makes \(\mathbf1_A S=0\) for every proper analytic \(A\). \(\square\)

This is a simultaneous analytic nonconcentration theorem. It does not claim absence of mass on arbitrary pluripolar sets, full topological support, or zero pointwise Lelong numbers.

## A canonical conditional current

Fix the countable family of potentials and define
\[
\Phi:X\longrightarrow Y=[0,1]^{\mathbb N},
\qquad
\Phi(x)=\bigl(e^{\varphi_{Q_j}(x)}\bigr)_{j\ge1},
\qquad
\eta=\Phi_*\sigma_R.
\tag{14}
\]

**Theorem.** There is an \(\eta\)-almost everywhere unique measurable family \(R_y\in\mathcal C\) such that
\[
\sigma_{R_y}\bigl(\Phi^{-1}\{y\}\bigr)=1
\tag{15}
\]
and, for every bounded Borel function \(h\) on \(Y\),
\[
h(\Phi)R=\int_Yh(y)R_y\,d\eta(y).
\tag{16}
\]
Every current \(h(\Phi)R\) is closed. The family is independent of the chosen Choquet measure, and every such measure refines it.

**Proof.** For \(S\in\mathcal E\), put
\[
c_j(S)=\int_Xe^{\varphi_{Q_j}}\,d\sigma_S,\qquad
c(S)=(c_j(S))_{j\ge1}.
\]
The map from currents to their trace measures is weakly continuous, and integration of a bounded Borel function is Borel on the probability-measure space, by the functional monotone-class theorem. Thus \(c\) is Borel. Constancy and countability give
\[
\Phi=c(S)\quad \sigma_S\text{-almost everywhere}.
\tag{17}
\]
Consequently \(c_*\pi=\eta\).

Disintegrate the standard Borel probability space \((\mathcal E,\pi)\) over \(c\):
\[
\pi=\int_Y\pi_y\,d\eta(y),\qquad
\pi_y(c^{-1}\{y\})=1.
\]
Let \(R_y\) be the barycenter of \(\pi_y\). Compact convexity gives \(R_y\in\mathcal C\). Equations (15)–(16) follow from (17) and Fubini. Positivity and bounded mass justify testing these identities against bounded Borel scalar multiples of smooth forms.

For uniqueness, (16) tested against a fixed smooth form determines its scalar conditional integral almost everywhere. A countable dense set of smooth forms determines a current, so any two families agree outside one \(\eta\)-null set. The data \(\Phi,\eta,R\) do not depend on \(\pi\), proving independence. \(\square\)

The currents \(R_y\) are unsplittable by the selected potential observables, all of which are constant on each conditional component. They need not be extreme in \(\mathcal C\): further decomposition can occur within a fiber of \(\Phi\). By the analytic-support corollary, almost every \(R_y\) also charges no proper analytic subset.

## Regularity need not survive extremal selection

The following product is a counterexample to a general inheritance principle, not a residual threefold.

Let \(E\) be an elliptic curve, \(Y\) a projective K3 surface, and \(X=E\times Y\), with projection \(p:X\to Y\). Normalize \(\int_E\omega_E=1\) and use a product Kähler form. Then
\[
c_2(X)=p^*c_2(Y)=24[E\times\{y\}].
\]
The positive closed currents in the fiber class are exactly
\[
S_\nu=\int_Y[E\times\{y\}]\,d\nu(y),
\qquad \nu\in\operatorname{Prob}(Y).
\tag{18}
\]

Indeed, \(p^*\omega_Y\wedge S=0\) for every such current. In its positive tangent-matrix description, the zero trace against this semipositive form forces every tangent direction into the elliptic factor; positivity also eliminates mixed entries. Closedness makes the remaining scalar measure translation invariant in the elliptic coordinate. It is Haar area times a uniquely determined transverse probability measure, giving (18).

Thus this cone is affinely isomorphic to \(\operatorname{Prob}(Y)\), and its extreme points are exactly the fiber currents. A smooth strictly positive probability volume form \(\nu\) gives a smooth full-support barycenter \(S_\nu=p^*\nu\) with moderate trace. Every extreme component is carried by an analytic curve. Even uniqueness of the Choquet representation does not preserve moderation, full support, or absence of pluripolar mass.

The same example shows why the countable-family qualification is necessary. For each \(y\), choose an \(\omega_Y\)-psh function \(\psi_y\) with \(\psi_y(y)=-\infty\). It can have zero Lelong numbers: a small, smoothly patched multiple of
\[
-(-\log|z-y|)^a,\qquad 0<a<1,
\]
provides such a singularity. The positive current
\[
p^*\omega_Y+dd^c(p^*\psi_y)
\]
has null-class potential difference identically \(-\infty\) on \([E\times\{y\}]\). No component has finite constants for all null potentials, although each prescribed countable family is finite on almost every component.

This product has infinite fundamental group and effective null divisors. The residual analytic-support theorem above excludes its algebraic-fiber failure mode, while leaving possible concentration on nonalgebraic pluripolar sets unresolved.

## Stationarity and extremality are separate conditions

Let \(G\) be the selected group of actual automorphisms and
\[
\mathscr L S=\sum_{g\in A}p_g\,g^*S,
\qquad p_g>0,\qquad \sum_{g\in A}p_g=1,
\tag{19}
\]
where \(A\) is a finite generating set. Each \(g^*\) preserves \(\mathcal C\) because it preserves \(c_2(X)\). Cesàro averages of \(\mathscr L^nS\) have a stationary cluster point by compactness.

If a stationary \(S\) is extreme in \(\mathcal C\), however, (19) is a convex decomposition inside \(\mathcal C\), so
\[
g^*S=S\qquad(g\in A),
\tag{20}
\]
and hence for all \(g\in G\). Conversely an invariant extreme current is stationary. Selecting an extreme stationary current would therefore supply the stronger common-invariance property; averaging alone does not select one.

An extreme point of the compact convex stationary subset need not be extreme in \(\mathcal C\). A two-point simplex with its vertices exchanged already has a unique stationary point, the midpoint. The averaged \((1,1)\)-potential contraction of [quotient-null-markov.md](quotient-null-markov.md) does not remove this distinction for second-Chern currents.

## Remaining determination problem

The residual setting now supplies extremal components with no mass on any proper analytic subset, and finite constant values for every member of a prescribed countable family of null potentials. These conclusions strengthen the earlier local plaque statement without asserting ambient constancy.

Zariski-dense support is weaker than full support and does not determine general quasi-psh functions. For continuous potential differences, full topological support of one extreme component would suffice; for arbitrary differences, a stronger determination property is needed. Neither has been established.

The measurable map (14) also need not be an algebraic or holomorphic quotient. Its conditional currents can lose regularity. Further progress must use the residual geometry or the actual group action to control these components beyond analytic nonconcentration, rather than infer that control from Choquet theory or stationary averaging alone.
