# Nonnegative BCOV charge of a Kulikov boundary

Date: 2026-10-28. Status: new deduction from the published BCOV stratum formula and logarithmic surface BMY inequality; complete proof below, pending independent review. The unrestricted Hodge bound remains unresolved.

Every projective semistable Kulikov degeneration of strict Calabi–Yau threefolds with smooth total space and simple normal crossings central fibre has nonnegative BCOV logarithmic slope. More precisely,

$$
\boxed{12a=\sum_{i<j}e\bigl(D_{ij}\setminus B_{ij}\bigr)\ge0,}
$$

where $D_{ij}=D_i\cap D_j$ runs through the double surfaces and $B_{ij}$ is their reduced triple-curve boundary. Each summand is nonnegative. Consequently such fibres, and germs admitting such models after finite base change, contribute no negative allowance to the global nodal estimate of [persistent-period-geometry.md](persistent-period-geometry.md).

## Precise model

Let $f:\mathcal X\to\Delta$ be a projective flat degeneration with connected fibres over a smooth pointed complex curve germ, with smooth four-dimensional total space. Its smooth fibres are strict smooth projective Calabi–Yau threefolds. Assume

$$
X_0=\sum_{i=1}^{m}D_i
$$

is a reduced simple normal crossings divisor. Thus each $D_i$ is smooth, all its strata are smooth, and at most four components meet at a point. Double surfaces and triple curves may be disconnected; all formulas sum their connected components.

Assume the model is Kulikov in the sense of [Eriksson–Freixas i Montplet–Mourougane, Definition 6.4](https://arxiv.org/pdf/1809.05452v2): the evaluation map

$$
f^*f_*\omega_{\mathcal X/\Delta}\longrightarrow\omega_{\mathcal X/\Delta}
$$

has zero divisor. Over the curve germ the line bundle $f_*\omega_{\mathcal X/\Delta}$ can be trivialized, so $\omega_{\mathcal X/\Delta}\simeq\mathcal O_{\mathcal X}$. Equivalently for the calculation below, the relative canonical bundle is pulled back from the base. A numerical minimality condition sufficient for this assumption is proved in the next section.

For every nonempty double surface set

$$
S=D_{ij},\qquad
B=B_{ij}=\sum_{k\notin\{i,j\}}D_k|_S.
$$

The boundary is reduced SNC. Its crossing points are exactly the quadruple points of $X_0$ lying on $S$. Denote their number by $\nu_{ij}$, and let $Q$ be the total number of quadruple points of the central fibre.

The BCOV slope uses the same normalization as the preceding period note:

$$
a=\lim_{t\to0}\frac{\log\tau_{\mathrm{BCOV}}(X_t)}{\log|t|^2}.
$$

## Numerical recognition of the Kulikov condition

**Lemma.** In the precise model above, before assuming the Kulikov condition, fix one relatively ample Cartier divisor $A$. The following conditions are equivalent:

* The evaluation divisor is zero, so the germ is Kulikov.
* $K_{\mathcal X/\Delta}D_iA^2\ge0$ for every irreducible component $D_i$ of the central fibre.
* $K_{\mathcal X/\Delta}D_iA^2=0$ for every such component.

In particular, relative nefness of $K_{\mathcal X/\Delta}$ is sufficient, but the finitely many displayed degrees for one $A$ already suffice.

**Proof.** The rank-one torsion-free sheaf $f_*\omega_{\mathcal X/\Delta}$ is a line bundle on the smooth curve germ. Choose a generator. Its evaluation is nowhere zero on every smooth Calabi–Yau fibre, so its divisor is

$$
E=\sum_i a_iD_i,\qquad a_i\in\mathbb Z_{\ge0},
\qquad
K_{\mathcal X/\Delta}\sim f^*\lambda+E.
$$

At least one $a_i$ is zero. Otherwise the evaluated section is divisible by the parameter $t$, because the fibre is reduced; dividing by $t$ produces a regular relative canonical section, contradicting that the original section generates $f_*\omega_{\mathcal X/\Delta}$.

For the chosen relatively ample Cartier divisor $A$, define

$$
Q_{ij}=D_iD_jA^2.
$$

For $i\ne j$, this is nonnegative, and it is strictly positive when $D_i$ and $D_j$ meet. Since $\sum_iD_i=X_0$ is a fibre divisor, every row sum of $Q$ is zero. The matrix is therefore the negative weighted graph Laplacian of the connected component-intersection graph. Its kernel consists of constant vectors.

The nonnegative-degree assumption gives

$$
(Qa)_i=ED_iA^2=K_{\mathcal X/\Delta}D_iA^2\ge0
$$

for every $i$. These entries sum to zero, so $Qa=0$. Connectedness of the central fibre makes the component-intersection graph connected. The coefficients $a_i$ are constant, and the existence of a zero coefficient forces them all to vanish. Conversely, a zero evaluation divisor makes the relative canonical bundle a pullback, so all the displayed degrees vanish. This proves the equivalence.

Thus a smooth projective semistable relatively minimal model satisfies the Kulikov hypothesis needed here. The lemma does not assert that a relative MMP ends with smooth total space or an SNC central fibre.

## Double-surface calculation

**Lemma.** For every connected component of a double surface $S$, with its reduced boundary $B$,

$$
K_S+B\sim0,\qquad
e(B)=\nu_S,\qquad
e(S\setminus B)=e(S)-\nu_S\ge0,
$$

where $\nu_S$ is the number of crossings of $B$ on that component. The statement allows $B=\varnothing$.

**Proof.** Adjunction and the principal fibre divisor give

$$
K_S+B
=(K_{\mathcal X}+D_i+D_j+\sum_{k\ne i,j}D_k)|_S
=(K_{\mathcal X}+X_0)|_S\sim0.
$$

This is the log Calabi–Yau stratum identity also used in the proof of [Eriksson–Freixas i Montplet–Mourougane, Proposition 7.1](https://arxiv.org/pdf/1809.05452v2).

Let $C$ be an irreducible component of $B$, and let $v(C)$ count its intersections with the other boundary components. Restricting log adjunction to $C$ gives

$$
2g(C)-2+v(C)=0.
$$

Thus a boundary component is either an elliptic curve meeting no other component or a rational curve meeting the remainder in two points. More directly, summing the displayed identity over all boundary components counts each crossing twice:

$$
\sum_{C\subset B} e(C)=\sum_{C\subset B}v(C)=2\nu_S.
$$

There are no triple intersections on the boundary of the surface. Additivity of Euler characteristic gives

$$
e(B)=\sum_Ce(C)-\nu_S=\nu_S,
\qquad e(S\setminus B)=e(S)-\nu_S.
$$

Finally apply [Langer, Theorem 0.1, or its reduced-SNC specialization in Theorem 0.3](https://arxiv.org/pdf/math/0012180v1). The surface is smooth projective, its coefficient-one SNC pair is log canonical, and $K_S+B\sim0$ has an effective multiple. The logarithmic BMY inequality is

$$
(K_S+B)^2\le3e(S\setminus B).
$$

Its left side is zero, proving nonnegativity. In the explicit form of Langer's Theorem 0.3, the right side divided by three is $c_2(S)+\sum_C(2g(C)-2)+\nu_S=e(S)-\nu_S$, so no orbifold convention at a crossing is being suppressed.

## Local BCOV positivity

**Theorem.** In the precise model,

$$
\boxed{12a=\sum_{i<j}e(D_{ij}\setminus B_{ij})\in\mathbb Z_{\ge0}.}
$$

**Proof.** [Eriksson–Freixas i Montplet–Mourougane, Corollary 7.9](https://arxiv.org/pdf/1809.05452v2) states

$$
12a=e(D^{(2)})-6Q.
$$

Their $D^{(2)}$ is the disjoint union of the intersections indexed by unordered pairs, so $e(D^{(2)})=\sum_{i<j}e(D_{ij})$. Each quadruple point belongs to exactly $\binom42=6$ double surfaces and is one boundary crossing on each. Therefore

$$
\sum_{i<j}\nu_{ij}=6Q.
$$

Subtracting and applying the surface lemma proves the identity and the sign. In particular, the quadruple-point subtraction is exactly the boundary Euler characteristic; it is not an uncontrolled negative term after the boundary surfaces are retained.

Equality holds precisely when every double-surface complement has Euler characteristic zero. No classification of that equality case is needed, and no bound on the number of zero-charge strata follows.

## Finite-base-change descent

The sign conclusion also applies to a degeneration germ that admits the preceding model after a finite base change, provided the model has the same smooth fibres as the base-changed family.

Indeed, for a base change of ramification index $e$, the BCOV logarithmic coefficient is multiplied by $e$. A modification that is an isomorphism on smooth fibres leaves the BCOV function unchanged there. If $a'$ is the coefficient on a semistable SNC Kulikov model, then

$$
a'=ea,\qquad a'\ge0,
$$

so $a\ge0$. No bound on $e$ is necessary for this sign statement.

This defines a useful completion class: each unmarked boundary germ may admit its own finite-base-change SNC Kulikov model. It is not necessary to exhibit those local models simultaneously on the original total space merely to deduce their signs. The existence of such models is an explicit hypothesis, not a consequence asserted here of semistable reduction or of the accepted MMP inputs.

## Global completion consequence

Consider a compact family as in [persistent-period-geometry.md](persistent-period-geometry.md), with non-isotrivial strict Calabi–Yau smooth fibres, smooth projective total space, base genus $g$, $s$ singular values, and $\ell=2g-2+s$. Let $(\rho,h)$ be the Hodge numbers of a smooth fibre and $C(h)=h+2\sqrt h+2$.

Suppose the fibres whose nodes are to be counted are nodal, and every other singular-fibre germ admits a semistable SNC Kulikov model after finite base change, isomorphic over its punctured base. The theorem and descent show that every uncounted BCOV slope is nonnegative. Hence the negative-boundary quantity $E_-$ in the earlier global estimate is zero, and

$$
\boxed{N_{\mathrm{counted}}\le
\pi\ell C(h)\bigl(12+\max\{\rho-h,0\}\bigr).}
$$

This is the same bound as for a completely nodal compact completion. The rest of the boundary may now be reducible with triple curves and quadruple points; its positive contributions only reduce the available node budget.

If all uncounted fibres already have the specified SNC Kulikov models on the original family, write

$$
\mathcal E=\sum_{\text{uncounted fibres}}\sum_{i<j}
e(D_{ij}\setminus B_{ij}).
$$

The global BCOV identity gives the stronger simultaneous budget

$$
\boxed{2N_{\mathrm{counted}}+\mathcal E
\le2\pi\ell C(h)\bigl(12+\max\{\rho-h,0\}\bigr).}
$$

Thus positive double-surface charges and nodes are both controlled by the same global period quantity. This supplies no count of zero-charge components or a bound on $\ell$.

There is a useful version with one counted cDV fibre. Suppose a selected fibre has isolated rational singularities with total Milnor number $\mu_{\mathrm{sel}}$, while every other singular fibre is nodal or admits the Kulikov model after finite base change specified above. The selected fibre is not required to admit a Kulikov reduction. Its slope is $a_{\mathrm{sel}}=\mu_{\mathrm{sel}}/6-\alpha_{\mathrm{sel}}^{1,2}$, with $0\le\alpha_{\mathrm{sel}}^{1,2}\le h$, by [the earlier local formula](persistent-period-geometry.md#published-input). Every other slope is nonnegative, so

$$
\boxed{\mu_{\mathrm{sel}}\le
\pi\ell C(h)\bigl(12+\max\{\rho-h,0\}\bigr)+6h.}
$$

For $b$ selected isolated-rational fibres, the same argument bounds their total Milnor number with the correction $6bh$. Only the selected fibres retain this finite-monodromy correction; the number of the other Kulikov boundary fibres and their possibly unbounded reduction degrees add no negative-slope allowance.

## Remaining production gap

The result removes the negative-boundary hypothesis for a concrete broader completion class. It does not produce a compact completion of bounded logarithmic base degree, nor a smooth SNC Kulikov model of every degeneration. A relative MMP may give a minimal model with singular total space; the double-surface calculation here is not applied to such a model without an additional comparison theorem. Semistable resolution alone need not preserve the Kulikov condition.

The previous statement that the Kulikov stratum expression alone had not supplied a sign is strengthened by the logarithmic BMY argument above. The remaining unknown in this completion class is its existence and the uniform control of the compact base complexity, rather than an additional negative BCOV charge.
