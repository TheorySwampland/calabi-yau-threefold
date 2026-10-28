# Toroidal production of a potential Kulikov boundary

Date: 2026-10-28. Status: complete deduction under the explicit toroidal hypothesis below, pending independent review. This produces a smooth Kulikov model for a class of singular relatively minimal models; it does not produce such a model from an arbitrary dlt minimal model. The unrestricted Hodge bound remains unresolved.

The boundary-sign result in [kulikov-boundary-charge.md](kulikov-boundary-charge.md) assumed the existence of a smooth projective semistable Kulikov model after finite base change. Here that existence follows from a reduced, relatively $K$-trivial toroidal model. The useful point is that toroidal semistable reduction preserves the relative logarithmic canonical line. Because the initial and final fibres are reduced, that line is the ordinary relative canonical line at both ends.

## Precise model

Work over a smooth pointed complex algebraic curve germ $(\Delta,0)$, or its local DVR. Let

$$
f:\mathcal Y\longrightarrow\Delta
$$

be projective and flat, with normal four-dimensional total space and geometrically connected generic fibre. Assume:

* The morphism is smooth over $\Delta^*=\Delta\setminus\{0\}$, with strict smooth projective Calabi–Yau threefold fibres.
* The scheme-theoretic fibre $D=f^{-1}(0)$ is reduced. It is a Cartier divisor.
* The embedding $\mathcal Y\setminus D\subset\mathcal Y$ is toroidal without self-intersections, and $f$ is a toroidal morphism to $\Delta^*\subset\Delta$. The full toroidal boundary is exactly $D$; no horizontal boundary is added.
* $K_{\mathcal Y/\Delta}\sim_{\mathbb Q}0$ over the germ.

The third condition means that étale locally the pair is a toric variety with its full toric boundary, possibly with a smooth factor, and the base parameter is a toric monomial times a unit. The absence of self-intersections gives the ordinary finite cone complex used below. These are hypotheses on the singular model, not conclusions supplied here by a relative MMP.

## Canonical index over a reduced fibre

**Lemma.** Let $f:\mathcal Y\to\Delta$ be normal, projective and flat with geometrically connected smooth generic fibre having trivial canonical bundle. Suppose the special fibre is reduced and $K_{\mathcal Y/\Delta}\sim_{\mathbb Q}0$. Then

$$
K_{\mathcal Y/\Delta}\sim0
$$

as a Weil divisor. In particular the reflexive relative canonical sheaf is trivial and invertible. If $\mathcal Y$ is Cohen–Macaulay, it is a Gorenstein model with trivial relative dualizing line.

**Proof.** Write $R$ for the local DVR, $t$ for a uniformizer and $K$ for its fraction field. A nonzero generator of $H^0(Y_K,\omega_{Y_K/K})$ is nowhere zero on $Y_K$. Regard it as a rational relative canonical form on $\mathcal Y$. Its divisor is vertical:

$$
W=\sum_i c_iD_i,\qquad c_i\in\mathbb Z.
$$

The assumed $\mathbb Q$-linear triviality gives $mW=\operatorname{div}(h)$ for an integer $m>0$ and a rational function $h$ on $\mathcal Y$. Restriction to the proper geometrically connected smooth generic fibre gives a rational function with zero divisor. It is constant, so $h\in K^*$. Write $h=t^ku$ with $u\in R^*$. Reducedness gives

$$
\operatorname{div}(h)=kD=k\sum_iD_i,
\qquad mc_i=k\quad\text{for every }i.
$$

All $c_i$ equal the same integer $c$. Dividing the rational canonical form by $t^c$ makes its divisor zero. This proves the assertion. The final statement uses Cohen–Macaulayness in addition to the invertibility of the canonical sheaf. ∎

Toroidal singularities are Cohen–Macaulay. In the precise model one can also see invertibility directly: the full toroidal log canonical divisor $K_{\mathcal Y}+D$ is Cartier, and $D$ is Cartier. Thus the lemma applies to the ordinary relative dualizing line. No index-one cover of the generic Calabi–Yau fibre is needed.

## Model-production theorem

**Theorem.** A model satisfying the precise hypotheses admits a finite base change $t=s^e$ and a projective toroidal modification of its normalized base change,

$$
\mathcal X\xrightarrow{g}\mathcal Y'
\xrightarrow{\pi}\mathcal Y,
\qquad
f':\mathcal X\longrightarrow\Delta',
$$

such that:

* $\mathcal X$ is smooth and $D_{\mathcal X}=(f')^{-1}(0)$ is reduced simple normal crossings.
* The modification $g$ is an isomorphism over $\Delta'^*$.
* $\omega_{\mathcal X/\Delta'}\simeq\mathcal O_{\mathcal X}$, so $f'$ is a smooth projective semistable Kulikov model of the base-changed family.

No bound on the ramification index $e$ is asserted or required for this existence statement.

**Proof: projective semistable reduction.** Apply the curve-base toroidal semistable reduction theorem of Kempf–Knudsen–Mumford–Saint-Donat. The required version uses a projective subdivision of the toroidal cone complex and a finite lattice alteration from the base. It applies to an already toroidal morphism, so these operations are isomorphisms off the toroidal boundary. For an accessible precise formulation, [Karu, §1.1, Conjecture 1.4 and the paragraph following it](https://arxiv.org/pdf/alg-geom/9711020) states the projective subdivision/lattice-alteration problem and recalls its proved case when the base cone complex has dimension one. This is exactly the case used here.

Locally let $N$ be a toroidal lattice and $\varphi:N\to\mathbb Z$ the height functional defined by $t$. Every boundary ray has strictly positive height, because the entire boundary is vertical. Its primitive generator has height one, because the initial fibre is reduced. Hence each cone has a bounded height-one slice, a lattice polytope. Under $t=s^e$ the lattice becomes

$$
N'=\{v\in N:\varphi(v)\in e\mathbb Z\},
$$

with new height $\varphi/e$. The new height-one slice is the dilation of the old slice by $e$. Compatible regular unimodular subdivisions after a common dilation produce a nonsingular cone complex whose primitive rays all have new height one. Nonsingularity gives smooth total space, height one gives a reduced fibre, and regularity gives a projective modification. The curve-base theorem supplies compatibility across the finite cone complex. The local regular-unimodular ingredient is also stated in [Haase–Paffenholz–Piechnik–Santos, Theorem 4.5](https://arxiv.org/pdf/1405.1687v3).

This gives the first two conclusions, but ordinary semistable reduction by itself would not give the third. The toroidal nature of these particular operations is what supplies it.

**Proof: preservation of the canonical line.** Put

$$
L_{\mathcal Y/\Delta}
=\mathcal O_{\mathcal Y}
\bigl(K_{\mathcal Y}+D-f^*(K_\Delta+[0])\bigr).
$$

This is the relative logarithmic canonical line. Since $D=f^*[0]$ as Cartier divisors,

$$
L_{\mathcal Y/\Delta}=\omega_{\mathcal Y/\Delta}
\simeq\mathcal O_{\mathcal Y}
$$

by the lemma.

Normalized toroidal base change and toroidal subdivision preserve the relative logarithmic canonical line. This can be checked directly on toric charts. The top logarithmic form is a wedge of $d\log$ characters and ordinary differentials in the smooth factors. Subdivision leaves the lattice and this form unchanged. A finite-index lattice inclusion pulls it back with a nonzero constant determinant, which is a unit over $\mathbb C$. The logarithmic base form $dt/t$ pulls back to $e\,ds/s$, again with a nonzero constant factor. Dividing the absolute logarithmic canonical line by the base logarithmic line therefore gives an isomorphism

$$
L_{\mathcal X/\Delta'}
\simeq g^*\pi^*L_{\mathcal Y/\Delta}.
$$

These natural local pullbacks glue. Equivalently, the absolute log canonical ramification formula includes the whole reduced toroidal boundary on both sides, and subtracting the corresponding formula on the base cancels the base ramification.

The final fibre is also reduced, so

$$
\omega_{\mathcal X/\Delta'}
=L_{\mathcal X/\Delta'}
\simeq g^*\pi^*\omega_{\mathcal Y/\Delta}
\simeq\mathcal O_{\mathcal X}.
$$

Connected fibres and trivial relative canonical line make the canonical evaluation map an isomorphism. Thus the model is Kulikov in the sense used by the BCOV stratum formula. ∎

## BCOV consequence

**Corollary.** The original smooth-fibre BCOV function of the precise model has nonnegative logarithmic coefficient

$$
a=\lim_{t\to0}
\frac{\log\tau_{\mathrm{BCOV}}(Y_t)}{\log|t|^2}\ge0.
$$

**Proof.** On the produced Kulikov model, [kulikov-boundary-charge.md](kulikov-boundary-charge.md) proves

$$
12a'=\sum_{i<j}
e\bigl(D_{ij}\setminus B_{ij}\bigr)\ge0.
$$

The modification is an isomorphism on the smooth fibres, while $t=s^e$ multiplies the logarithmic coefficient by $e$. Thus $a'=ea$ and $a\ge0$. ∎

The same conclusion holds if a finite base change of a given germ first admits the toroidal model of the theorem. The model may also be only fibrewise birational to the given smooth Calabi–Yau family: the BCOV birational-invariance argument is recorded separately in [dlt-period-correction.md](dlt-period-correction.md). The core model-production theorem above needs no birational-invariance input because its modifications preserve the smooth fibres themselves.

Consequently, in the compact completion estimate of [persistent-period-geometry.md](persistent-period-geometry.md), an uncounted boundary germ admitting such a toroidal relatively $K$-trivial model contributes zero to the negative-boundary allowance $E_-$. Its reduction degree and the number of strata do not enter that allowance. For counted nodal fibres and all other boundary germs in this class, the existing estimate is therefore

$$
N_{\mathrm{counted}}
\le\pi\ell\bigl(h+2\sqrt h+2\bigr)
\bigl(12+\max\{\rho-h,0\}\bigr),
\qquad
\ell=2g(C)-2+s.
$$

This displayed inequality is inherited; the new conclusion is that the required local potential-Kulikov models are produced from the stated singular toroidal models, rather than included as a separate existence assumption.

## Exact limit

A relative minimal model with reduced dlt fibre need not satisfy the full toroidal hypothesis. Toroidalization or a log resolution of an arbitrary dlt model can introduce positive canonical discrepancies. The preceding pullback argument only works for toroidal modifications of the full toroidal boundary. It does not show that a resolution of a general relatively $K$-trivial dlt model remains relatively $K$-trivial. In particular, the theorem must not be read as a crepant toroidalization theorem for dlt pairs.

The companion [dlt-period-correction.md](dlt-period-correction.md) isolates the actual semistable correction in that unresolved case. For a smooth reduced SNC semistable model with canonical evaluation divisor $E=\sum_i a_iD_i$, it obtains

$$
12\kappa
=\sum_{i<j}e(D_{ij}^{\circ})
-\sum_i a_i e(D_i^{\circ}).
$$

The theorem here constructs a model with $E=0$ in the toroidal sector. Effectivity of $E$ on a general resolution would not by itself determine the sign of the second sum, nor give the log Calabi–Yau adjunction used for the first sum.

Two production questions remain separate: whether actual smoothing germs have suitable relatively $K$-trivial toroidal models, or some larger class with a proved nonnegative BCOV coefficient; and whether one can choose a compact completion with uniformly bounded logarithmic base complexity $\ell$. The local construction controls neither $\ell$ nor the number of zero-charge boundary fibres. The finite base changes used to establish a local sign do not improve the compact-completion complexity. Thus this is a production theorem for a specified boundary sector, not a universal completion theorem or an unconditional Hodge bound.
