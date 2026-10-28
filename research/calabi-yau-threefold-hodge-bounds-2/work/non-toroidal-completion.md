# An obstruction to universal semistable Kulikov production

Date: 2026-10-28. Status: complete structural deduction from the cited Hodge-metric theorem and established BCOV facts, pending independent review. This rules out one proposed universal model-production mechanism. It does not prove the uniform Hodge bound or produce a uniformly controlled compact completion.

The missing extension of [dlt-boundary-production.md](dlt-boundary-production.md) to every reduced dlt relatively $K$-trivial model cannot take the form of a smooth semistable SNC Kulikov model after finite base change. Already every nontrivial smooth-total-space nodal CY3 degeneration obstructs that conclusion. This applies to an entire degeneration class, without constructing an isolated CY example.

The obstruction uses two invariants of the punctured family: the logarithmic growth exponent $\beta_{\mathrm{top}}$ of the top Hodge metric, and the BCOV logarithmic slope $\kappa$. A smooth semistable SNC Kulikov model with $\beta_{\mathrm{top}}=0$ must be a smooth filling. Therefore

$$
\boxed{\beta_{\mathrm{top}}=0\ \text{and}\ \kappa\ne0
\quad\Longrightarrow\quad
\text{no potential smooth semistable SNC Kulikov model}.}
\tag{1}
$$

The implication remains valid when the proposed model is only birational over the punctured base, after an arbitrary finite base change.

## The top Hodge exponent

Let $f^*:\mathcal X^*\to\Delta^*$ be an algebraic projective family of connected strict smooth Calabi–Yau threefolds over a punctured smooth curve germ. For a meromorphic frame $\eta$ of its top Hodge line, write

$$
\|\eta(t)\|_{L^2}^2
=|t|^{-2\alpha}\bigl(\log|t|^{-1}\bigr)^{\beta_{\mathrm{top}}}
\exp(O(1)).
\tag{2}
$$

The power exponent $\alpha$ depends on the meromorphic frame. The logarithmic exponent $\beta_{\mathrm{top}}$ does not. [Eriksson–Freixas i Montplet–Mourougane, Theorem A and Proposition 2.5, arXiv:1611.03017v1](https://arxiv.org/pdf/1611.03017) identify $3+\beta_{\mathrm{top}}$ with the weight of the one-dimensional top Hodge piece of the limiting mixed Hodge structure. In particular $\beta_{\mathrm{top}}\in\{0,1,2,3\}$.

Two invariances will be used.

* Under $t=s^e$, the term $\log\log|t|^{-1}$ changes by the constant $\log e$. Changing the frame after base change contributes only a multiple of $\log|s|$ and a bounded term. Thus $\beta_{\mathrm{top}}$ is unchanged.
* A birational map between the generic smooth Calabi–Yau fibres identifies their one-dimensional spaces of volume forms and their $L^2$ integrals. This can be checked on a common resolution, where pullback leaves the integral unchanged. Frames differ by a scalar meromorphic function on the base, so their logarithmic exponents agree.

Here birational equivalence means equivalence of generic fibres over the function field of the base, possibly after finite extension. This supplies a common punctured-family comparison; no assertion about an arbitrarily chosen collection of unrelated fibrewise correspondences is needed.

## What semistable Kulikov geometry forces

**Lemma.** Suppose $g:\mathcal Y\to\Delta$ is projective and semistable, $\mathcal Y$ is smooth, its central fibre $D=\sum_iD_i$ is reduced SNC and connected, and $\omega_{\mathcal Y/\Delta}\simeq\mathcal O_{\mathcal Y}$. Put

$$
m=\max\{|I|:D_I=\bigcap_{i\in I}D_i\ne\varnothing\}.
$$

Then

$$
\beta_{\mathrm{top}}=m-1.
\tag{3}
$$

Consequently $\beta_{\mathrm{top}}=0$ if and only if $g$ is smooth near the central fibre.

**Proof.** A nowhere vanishing relative canonical section has no evaluation divisor. In the log-canonical-threshold notation of [Eriksson–Freixas i Montplet–Mourougane, §2.2 and Proposition 2.1](https://arxiv.org/pdf/1611.03017), every fibre multiplicity and every numerator of the corresponding weight equal one. Hence every component realizes the minimum weight, and the degeneracy index is exactly $m-1$. Their metric formula gives (3).

The local analytic content is also explicit. At a point where exactly $r$ components meet, semistability gives

$$
t=z_1\cdots z_r.
$$

A local generator of the relative canonical line restricts to the nearby fibre as a nowhere vanishing unit times

$$
\frac{dz_1}{z_1}\wedge\cdots\wedge
\frac{dz_{r-1}}{z_{r-1}}\wedge dz_{r+1}\wedge\cdots\wedge dz_4.
$$

Its squared integral has order $(\log|t|^{-1})^{r-1}$. The leading contribution is positive. A finite chart covering gives the upper order $m-1$, and a chart through an $m$-fold stratum gives the matching lower order. In particular, even one double stratum forces logarithmic growth.

If $m=1$, distinct components are disjoint. Connectedness of the fibre leaves a single component, which is smooth by the SNC assumption. The local semistable equation is then $t=z_1$, so $g$ is smooth. The converse is immediate. ∎

This lemma is dimension-independent for Calabi–Yau families; the threefold specialization is sufficient here. It must not be confused with the weaker use of the word Kulikov for a smooth-total-space family whose canonical evaluation divisor is zero but whose central fibre is not SNC.

## Obstruction theorem

**Theorem.** Let $f^*$ be as above, and suppose $\beta_{\mathrm{top}}=0$. If, after some finite base change, the generic family is birational to a projective smooth-total-space semistable SNC Kulikov family, that family is a smooth filling. In particular its original BCOV slope satisfies $\kappa_f=0$.

**Proof.** The two invariances preserve $\beta_{\mathrm{top}}=0$ on the proposed model. The lemma makes this model smooth over the full curve germ. The BCOV invariant is continuous in a smooth projective family, so its logarithmic slope $\kappa'$ is zero.

Birational invariance of the BCOV invariant on smooth Calabi–Yau fibres, together with a base change of ramification index $e$, gives

$$
\kappa'=e\kappa_f.
$$

These are the same comparisons used in [dlt-period-correction.md, Birational enlargement](dlt-period-correction.md#birational-enlargement-of-the-positive-class), based on Fu–Zhang's birational invariance theorem. Since $e>0$, the original slope is zero as well. This proves the theorem and (1). ∎

A finite-monodromy degeneration is one source of $\beta_{\mathrm{top}}=0$: after killing finite monodromy, the limiting Hodge structure is pure of weight three. The obstruction is stronger than this special case, since $\beta_{\mathrm{top}}$ can vanish when the full middle-cohomology monodromy is nontrivial.

## The nodal consequence

**Corollary.** Let $f:\mathcal X\to\Delta$ be a projective CY3 degeneration with smooth total space and with a central fibre having exactly $N>0$ ordinary double points and no other singularities. Then its punctured family admits no smooth projective semistable SNC Kulikov model after any finite base change, even up to birational equivalence over the punctured base.

**Proof.** For isolated ordinary quadratic singularities in relative dimension at least two, the top Hodge norm extends continuously and is nonzero; thus $\beta_{\mathrm{top}}=0$. This is the ordinary-quadratic specialization in [Eriksson–Freixas i Montplet–Mourougane, Theorem A and §2.3](https://arxiv.org/pdf/1611.03017). The already established nodal BCOV formula gives

$$
\kappa_f=\frac N6>0.
$$

Apply (1). ∎

These examples of model type are already within the proposed universal dlt input: the central fibre is normal and terminal, so the pair consisting of the smooth total space and its central fibre is plt, hence dlt. It is reduced. Its canonical evaluation divisor is zero: any such divisor is vertical, and a connected fibre with only isolated singularities is irreducible, so the evaluation divisor would otherwise contain a whole fibre. Locally on the base this gives $K_{\mathcal X/\Delta}\sim0$.

Thus the desired strengthening “every reduced dlt relatively $K$-trivial model becomes smooth semistable SNC and remains relatively $K$-trivial after finite base change” is false. The obstruction does not depend on a bound for the base-change degree.

Combining this corollary with [dlt-boundary-production.md](dlt-boundary-production.md) also rules out a relatively $K$-trivial model with reduced full vertical toroidal boundary for these punctured families after any finite base change, under the strict toroidal/projective hypotheses of that theorem. Such a model would produce the forbidden smooth semistable SNC Kulikov model.

## Effect on the global route

This closes a proposed escape from the discrepancy term: arbitrary dlt singularities cannot all be removed while retaining the precise smooth semistable geometry used in the logarithmic surface-BMY proof. In the nodal case every smooth semistable model has a nonzero canonical evaluation divisor, even though the original nonsimple-normal-crossings model has evaluation divisor zero.

The obstruction is not an obstruction to nonnegative BCOV slope: nodal degenerations have strictly positive slope. It is also not an obstruction to the existing compact completion class, which already allows nodal fibres separately from potentially semistable Kulikov fibres. The relevant universal task is therefore to treat the non-toroidal boundary charge directly, or to select completions in a sufficiently broad class that includes these unavoidable finite-top-Hodge-growth degenerations.

No control of the compact logarithmic base complexity $\ell$ follows. The complementary period search located genuine projective Hodge compactifications for each finite type polarized CY moduli space, but no bound for the Hodge degree, boundary intersection count, or family-lifting cover. A general curve can avoid high-codimension boundary strata; it need not avoid divisorial gain-one circuits or yield boundary germs with known geometric models. No new universal compactification selector was obtained in this batch.

The advance here is a precise impossibility result for universal semistable Kulikov/toroidal model production. The unrestricted Hodge bound, the sign or sufficient aggregate control of general non-toroidal boundary charges, and uniform compact-completion complexity remain open.
