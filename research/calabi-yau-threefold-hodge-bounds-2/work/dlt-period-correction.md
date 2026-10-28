# Canonical discrepancy in a BCOV boundary charge

Date: 2026-10-28. Status: the semistable identity and its discrepancy interpretation below are new deductions from the cited general BCOV formula; the additional positivity classes are applications of published results and the September 2026 preprint specified below. No positivity theorem for every dlt minimal model is claimed. The unrestricted Hodge bound remains unresolved.

The extension from a smooth SNC Kulikov model to a general semistable resolution has an exact missing term. If the evaluation divisor is $E=\sum_i a_iD_i$, then

$$
\boxed{12\kappa_f
=\sum_{i<j}e(D_{ij}^{\circ})-\sum_i a_i e(D_i^{\circ}).}
\tag{1}
$$

Here $D_I^{\circ}$ denotes the stratum where precisely the components indexed by $I$ meet. Thus the canonical discrepancy contributes a weighted Euler characteristic of the open three-dimensional component strata. It cannot be discarded merely because $E$ is effective.

There are also two unconditional enlargements of the positive boundary class from [the Kulikov note](kulikov-boundary-charge.md): one may replace isomorphism of the general fibres by birational equivalence, and one may allow smooth-total-space boundary germs with isolated cA singularities or isolated terminal Brieskorn–Pham singularities. Arbitrary finite reduction degrees are harmless for these sign statements.

## Semistable identity

Let $f:\mathcal X\to\Delta$ be the germ of a projective morphism of smooth algebraic varieties with connected fibres. Assume that $\mathcal X$ has dimension four, that its smooth fibres are strict smooth projective Calabi–Yau threefolds, and that

$$
D=f^{-1}(0)=\sum_{i=1}^m D_i
$$

is reduced SNC. All strata are smooth, possibly disconnected. Write

$$
D_I=\bigcap_{i\in I}D_i,\qquad
D_I^\circ=D_I\setminus\bigcup_{j\notin I}D_j.
$$

The Euler characteristic is the compactly supported topological Euler characteristic; it agrees with the ordinary Euler characteristic for these complex algebraic strata. Let $e_k=\sum_{|I|=k}e(D_I)$, and let $Q=e_4$ be the number of quadruple points.

Choose a generator of $f_*\omega_{\mathcal X/\Delta}$ and let its evaluation divisor be

$$
E=\sum_i a_iD_i,\qquad a_i\in\mathbb Z_{\ge0},\qquad \min_i a_i=0.
$$

The minimum is zero because otherwise the generator could be divided by the base parameter. Locally $K_{\mathcal X/\Delta}\sim E$. Denote by

$$
\kappa_f=\lim_{t\to0}\frac{\log\tau_{\mathrm{BCOV}}(X_t)}{\log|t|^2}
$$

the BCOV slope.

**Theorem.** Under these assumptions, (1) holds. In particular, $12\kappa_f$ is an integer, even when the model is not Kulikov.

**Proof.** Semistability gives unipotent monodromy. [Eriksson–Freixas i Montplet–Mourougane, Theorem 7.6(2), arXiv:1809.05452v2](https://arxiv.org/pdf/1809.05452v2) gives

$$
12\kappa_f
=-2\bigl(e(X_t)-e(D)\bigr)-12\sum_i\chi(\mathcal O_{D_i})
+\int_E c_3(\Omega_{\mathcal X}).
\tag{2}
$$

We used $\chi(\mathcal O_{X_t})=0$. The following transformations of (2) use only adjunction, the SNC structure, and the fact that $D$ is a principal divisor.

The local nearby fibre over a $k$-fold stratum has a factor $(\mathbb C^*)^{k-1}$. Consequently,

$$
e(X_t)=\sum_i e(D_i^\circ)=e_1-2e_2+3e_3-4Q,
\qquad e(D)=e_1-e_2+e_3-Q.
\tag{3}
$$

The alternating structure-sheaf resolution of a reduced SNC divisor, together with flatness and $\chi(\mathcal O_D)=0$, gives

$$
\sum_i\chi(\mathcal O_{D_i})
=\sum_{|I|=2}\chi(\mathcal O_{D_I})
-\sum_{|I|=3}\chi(\mathcal O_{D_I})+Q.
$$

Apply Noether's formula to each double surface and $2\chi(\mathcal O_C)=e(C)$ to each triple curve. Equation (2) becomes

$$
12\kappa_f
=e_2+2e_3-6Q-\sum_{|I|=2}K_{D_I}^2
+\int_Ec_3(\Omega_{\mathcal X}).
\tag{4}
$$

For a double surface $S=D_{ij}$, let $B_S=\sum_{k\ne i,j}D_k|_S$. For a triple curve $C=D_{ijk}$, let $P_C$ be its reduced quadruple-point boundary. Adjunction gives

$$
K_S+B_S=E|_S,
\qquad K_C+P_C=E|_C.
\tag{5}
$$

In the intersection ring write $Z_2=\sum_{i<j}D_iD_j$ and $Z_3=\sum_{i<j<k}D_iD_jD_k$. Each quadruple point lies on four triple curves, so the second identity in (5) yields

$$
e_3=4Q-EZ_3.
\tag{6}
$$

Each triple curve belongs to three double surfaces, hence $\sum_S[B_S]=3Z_3$. There is also the universal identity

$$
\sum_S B_S^2=8Q.
\tag{7}
$$

Indeed, for $C=D_{ijk}$ the sum of its three self-intersection degrees in $D_{ij},D_{ik},D_{jk}$ is $(D_i+D_j+D_k)C=-\deg P_C$, because $\sum D_i=0$. Their total is therefore $-4Q$. The cross terms in $B_S^2$ contribute twice the number of boundary crossings; each quadruple point belongs to six double surfaces, giving $12Q$. This proves (7). It follows that

$$
\sum_SK_S^2=E^2Z_2-6EZ_3+8Q.
\tag{8}
$$

Inclusion–exclusion on the double surfaces gives

$$
\sum_{i<j}e(D_{ij}^\circ)=e_2-3e_3+6Q.
$$

Substitution of (6)–(8) into (4) now gives

$$
12\kappa_f
=\sum_{i<j}e(D_{ij}^\circ)+EZ_3-E^2Z_2
+\int_E c_3(\Omega_{\mathcal X}).
\tag{9}
$$

Set $L=\Omega_{\mathcal X}(\log D)$. The residue sequence implies

$$
c(\Omega_{\mathcal X})=c(L)\prod_i(1-D_i).
$$

Since $\sum_iD_i=0$ and $c_1(L)=E$, its degree-three part is

$$
c_3(\Omega_{\mathcal X})=c_3(L)+EZ_2-Z_3.
$$

The last two terms cancel the explicit intersection correction in (9), leaving

$$
12\kappa_f=\sum_{i<j}e(D_{ij}^\circ)+\int_Ec_3(L).
\tag{10}
$$

On $D_i$, the logarithmic residue sequence has kernel $\Omega_{D_i}(\log(D-D_i)|_{D_i})$ and trivial rank-one quotient. Logarithmic Gauss–Bonnet therefore gives

$$
\int_{D_i}c_3(L)=-e(D_i^\circ).
$$

Substituting $E=\sum a_iD_i$ into (10) proves (1).

For $E=0$, this recovers the identity used in [the smooth Kulikov positivity theorem](kulikov-boundary-charge.md#local-bcov-positivity). That theorem additionally proves each double-stratum Euler characteristic nonnegative. The derivation above does not assume that sign for a general $E$.

## Interpretation on a dlt minimal model

The reduced-fibre assumption eliminates a possible canonical-index distraction.

**Lemma.** Let $\mathcal Z\to\Delta$ be normal, flat, projective, with geometrically connected generic fibre having trivial canonical bundle. Suppose the central fibre is reduced and $K_{\mathcal Z/\Delta}\sim_{\mathbb Q}0$. After shrinking the base germ, $K_{\mathcal Z/\Delta}\sim0$ as a Weil divisor and is Cartier. If the total space is Cohen–Macaulay, it is Gorenstein.

**Proof.** Choose a nowhere vanishing top form on the generic fibre over the base function field. Its relative canonical divisor on $\mathcal Z$ is vertical, say $K=\sum_i c_iZ_i$ with integral coefficients. For some positive integer $m$, write $mK=\operatorname{div}(u)$. On the proper geometrically connected generic fibre, the rational function $u$ has zero divisor, so it is a scalar in the base function field. If its base valuation is $v$, reducedness gives $mc_i=v$ for every component. Thus all $c_i$ are the same integer $c$, and dividing the form by $t^c$ gives a relative canonical divisor zero. A rank-one reflexive canonical sheaf represented by the zero Weil divisor is invertible. The final assertion is the definition of Gorenstein in the Cohen–Macaulay case.

Now suppose $(\mathcal Z,Z_0)$ is dlt and $K_{\mathcal Z/\Delta}\sim_{\mathbb Q}0$, with reduced $Z_0$. Take a finite base change, normalize, and suppose a smooth reduced SNC model $\pi:\mathcal X\to\mathcal Z'$ dominates the normalized model. The discussion applies whenever $K_{\mathcal Z'/\Delta'}\sim0$; this is preserved by the usual normalized base change, since the ramification along the reduced fibre cancels the base ramification in the relative canonical divisor.

Choose compatible canonical divisors. Since the full fibres on both models are reduced Cartier divisors,

$$
\pi^*Z'_0=D,\qquad
K_{\mathcal X/\Delta'}=\pi^*K_{\mathcal Z'/\Delta'}+\sum_i a_iD_i.
\tag{11}
$$

The coefficients on strict transforms are zero. For an exceptional component, its coefficient in (11) is also its log discrepancy with respect to $(\mathcal Z',Z'_0)$, because $\pi^*Z'_0=D$. Log canonicity after normalized base change makes these coefficients nonnegative. Thus the divisor in (11) is precisely the evaluation divisor in (1), with no additional common fibre multiple.

For a base change of ramification index $e$, the exact correction on the original germ is consequently

$$
\boxed{12e\kappa_f
=\sum_{i<j}e(D_{ij}^\circ)-\sum_i a_i e(D_i^\circ).}
\tag{12}
$$

This describes what a resolution with positive canonical discrepancy adds. It does not claim the existence of a crepant smooth resolution of a dlt model. The individual sums in (12) may change under further modifications, but their difference divided by $e$ is independent of them, because it equals the BCOV slope of the fixed punctured family.

Two limitations prevent a formal positivity argument. First, $E\ge0$ on $\mathcal X$ does not make $E|_S$ effective or nef when $S$ is contained in its support; hence (5) does not meet the log-surface BMY hypotheses used in the Kulikov proof. Second, even if the double-stratum Euler characteristics were nonnegative, the weighted open-component term in (12) would remain. Smoothness of the double strata of a singular minimal model does not itself control that term.

## Birational enlargement of the positive class

[Fu–Zhang, Theorem A, *Motivic integration and birational invariance of BCOV invariants*, Selecta Mathematica 29 (2023), 25](https://irma.math.unistra.fr/~lfu/articles/BirBCOV.pdf) proves equality of the BCOV invariant for birational smooth projective Calabi–Yau varieties. The normalization in that paper differs by a constant depending on Betti numbers, and their equality is also equality of the BCOV function used here.

Consequently the following replacement in the earlier Kulikov note is valid.

**Corollary.** Suppose that after a base change $t=u^e$ there is a projective smooth-total-space SNC Kulikov family whose smooth fibres are birational to the original fibres over $u\ne0$. Then the original BCOV slope is nonnegative.

**Proof.** The BCOV functions agree on the punctured disc by birational invariance. If $\kappa'$ is the Kulikov slope, then $\kappa'=e\kappa_f$. The proved Kulikov inequality gives $\kappa'\ge0$.

One only needs fibrewise birational equivalence. No common birational map between the total families is necessary for this argument, and no upper bound for $e$ is needed. This is stronger than requiring a model isomorphic to the original family away from its central fibre.

The same reasoning transfers any other established nonnegative-slope class through finite base change and fibrewise birational equivalence.

## Additional singular boundary class

[Eriksson–Freixas i Montplet, arXiv:2609.12849v1, *Spectrum of singularities, analytic torsion and Calabi–Yau degenerations*](https://arxiv.org/html/2609.12849v1), Theorem 7.6(1), proves positive slope for smooth-total-space Calabi–Yau degenerations whose isolated central singularities are suspensions of plane-curve singularities by an even number of squares. Theorem 7.10 proves positivity for isolated terminal Brieskorn–Pham singularities in relative dimension at least three. These are external theorems, not new results of this note.

In relative dimension three the first class contains every isolated cA singularity: its defining equation has the analytic form

$$
x_1^2+x_2^2+g(x_3,x_4)=0,
$$

with $g$ an arbitrary isolated plane-curve singularity. Thus any projective smooth-total-space strict CY3 germ with only isolated cA central singularities has positive slope if its fibre is singular, and slope zero if it is smooth. One can mix these singularities with terminal Brieskorn–Pham singularities, because the slope is the sum of the local contributions in these isolated terminal cases.

By the preceding birational descent, an uncounted boundary germ may admit such a family after finite base change and fibrewise birational modification. It then has nonnegative slope even if no smooth SNC Kulikov model has been produced.

## Consequence for a compact completion

Retain the compact-family notation of [persistent-period-geometry.md](persistent-period-geometry.md): smooth-fibre Hodge numbers $(\rho,h)$, $\ell=2g(C)-2+|S|$, and

$$
P=\pi\ell\bigl(h+2\sqrt h+2\bigr)
\bigl(12+\max\{\rho-h,0\}\bigr).
$$

The existing global period estimate is $6\sum_s\kappa_s\le P$.

Suppose selected fibres are nodal with total node count $N$. For each unselected boundary germ, it suffices that after some finite base change its smooth fibres are birational to those of either a smooth SNC Kulikov family or a smooth-total-space family with only the isolated singularities in the preceding section. Every unselected slope is then nonnegative, so

$$
\boxed{N\le P.}
\tag{13}
$$

For one selected isolated-rational fibre with total Milnor number $\mu$, the already established local formula $\kappa=\mu/6-\alpha^{1,2}$ and $0\le\alpha^{1,2}\le h$ instead give $\mu\le P+6h$. The new boundary classes add no negative allowance.

For completely general unselected boundary germs, take arbitrary local smooth SNC semistable models after ramification indices $e_s$ and set

$$
\delta_s=
\sum_i a_{s,i}e(D_{s,i}^\circ)
-\sum_{i<j}e(D_{s,ij}^\circ).
$$

Equation (1) converts the exact negative-slope allowance into

$$
\boxed{N\le P+\frac12\sum_{s\text{ unselected}}
\frac{(\delta_s)_+}{e_s}.}
\tag{14}
$$

The quantity $(\delta_s)_+/e_s$ is model independent. Thus extending (13) to all dlt minimal boundaries requires control of this explicit discrepancy–Euler defect, rather than a bound on the reduction degree.

## Remaining sign problem

The 2026 paper's general terminal hypersurface positivity is formulated as Conjecture A′. Even a smooth-total-space degeneration with an irreducible isolated terminal central fibre is already a dlt $K$-trivial model. Therefore a universal dlt sign theorem would, in particular, address the corresponding three-dimensional part of that conjecture. Smooth double strata alone cannot remove this difficulty: in this irreducible case there are no double strata on the dlt model.

The stringy BCOV invariant of a single canonical central variety does not fill this gap. Fu–Zhang's singular-family curvature theorem assumes locally trivial deformation; a smoothing with vanishing cycles is not such a deformation. Their birational invariance is sufficient for the punctured-fibre comparison above, but does not identify a smoothing slope with a positive stringy Euler expression on the central dlt fibre.

The present enlargement is therefore precise: birationally potentially Kulikov boundaries and the proved isolated cA/terminal Brieskorn–Pham boundary classes have no negative charge. General dlt boundaries still require an inequality for (12), while the separate missing global production statement remains a compact completion with uniformly controlled logarithmic base complexity.
