# A topological line bundle as a rank one selector

Date: 2026-11-01. Status: new conditional degree criterion and a necessary condition for degree escape; awaiting independent review. Existence of the required line bundle on every metric limit is not established.

## Result

For Picard-one approximants, an actual infinite-order topological complex line bundle on the compact metric limit already bounds the primitive degree. The bundle need not be holomorphic, carry a positive curvature form, or come from an analytic realization. The proof prevents its transferred Chern class from becoming torsion by constructing uniformly Lipschitz Hopf lifts whenever that happens.

Let \(X_i\) be members of the [specified class](../input/56-calabi-yau-threefold-deformation-finiteness.md) with \(\rho(X_i)=1\). Write \(H_i\) for the primitive positive numerical class and \(d_i=H_i^3\). Use the Ricci-flat normalization

\[
[\omega_i]=d_i^{-1/3}c_1(H_i),
\qquad\int_{X_i}\omega_i^3=1,
\qquad\operatorname{diam}(X_i,g_i)\le D,
\]

and suppose \(X_i\) converges to a compact metric space \(Z\) in GH topology.

**Theorem 1.** Use the one-form gap in [metric-regular-period-gap.md](metric-regular-period-gap.md), retaining its ordinary Sun–Wang–Zhang source dependency. If \(Z\) admits a topological complex line bundle \(E\) of infinite order under tensor product, then the sequence \(d_i\) is bounded.

**Theorem 2.** Under the same gap input, if \(d_i\to\infty\), there is one integer \(m>0\), depending on the converging sequence but not on a line bundle, such that

\[
E^{\otimes m}\simeq\mathcal O_Z
\quad\text{for every topological complex line bundle }E\text{ on }Z.
\tag{1}
\]

Thus the entire topological line-bundle group has bounded exponent in such an escaping limit. This is stronger than saying that each individual bundle is torsion. No identification of arbitrary singular cohomology \(H^2(Z,\mathbf Z)\) with bundle classes is assumed.

## A common torsion exponent on the approximants

The ordinary topology input needed here is [Sormani–Wei, *Hausdorff convergence and universal covers*, Theorem 1.4](https://web.math.ucsb.edu/~wei/paper/Sormani-Wei2001.pdf#page=2). For this noncollapsed sequence, it gives, for all sufficiently large \(i\), exact group quotients

\[
\pi_1(X_i)/F_i\simeq\Gamma,
\qquad |F_i|\le N,
\tag{2}
\]

where \(\Gamma\) is the fixed revised fundamental group of \(Z\), and \(N\) is a fixed finite integer. Ordinary and revised fundamental groups need not be identified for the following argument.

Since \(b_1(X_i)=0\), the finitely generated abelian group \(H_1(X_i,\mathbf Z)\) is finite. Abelianizing (2) shows that \(\Gamma_{\rm ab}\) is a fixed finite group. Let \(e\) be its exponent. The kernel of

\[
H_1(X_i,\mathbf Z)\longrightarrow\Gamma_{\rm ab}
\]

is an image of \(F_i\), so its order is at most \(N\). Therefore

\[
m=e\operatorname{lcm}(1,\ldots,N)
\tag{3}
\]

annihilates every \(H_1(X_i,\mathbf Z)\), after discarding finitely many terms. By the universal coefficient theorem it also annihilates

\[
\operatorname{Tor}H^2(X_i,\mathbf Z).
\tag{4}
\]

This does not assume that \(\pi_1(X_i)\) is finite. Its abelianization is the group relevant to (4), and strict CY threefolds can have infinite fundamental group.

## Transfer of an actual line bundle

Let \(E\) be a topological complex line bundle on compact metric \(Z\). A finite trivializing cover and a continuous partition of squares embed \(E^*\) into a finite trivial bundle. The image line supplies a continuous map

\[
F_0:Z\longrightarrow\mathbf P^a,
\qquad E\simeq F_0^*\mathcal O(1).
\tag{5}
\]

This finite-dimensional construction uses the bundle itself and requires no CW or local-contractibility assertion about \(Z\).

Approximate \(F_0\) uniformly by a Lipschitz map \(F:Z\to\mathbf P^a\) in the same homotopy class. Explicitly, embed the projective target smoothly in Euclidean space, use a finite metric-ball cover and Lipschitz partition to average nearby target values, and project from a tubular neighborhood back to the target. Sufficient uniform closeness supplies the homotopy by short target geodesics. Thus \(F^*\mathcal O(1)\simeq E\).

The McShane-extension, scalar smoothing, and tubular-projection part of [the map-transfer construction](metric-projective-limit.md#transfer-to-a-smooth-approximant) then produces smooth maps

\[
F_i:X_i\longrightarrow\mathbf P^a,
\qquad |dF_i|\le C_E,
\tag{6}
\]

converging uniformly to \(F\) in the GH sense. Smoothness or holomorphicity of \(F\) on the regular locus is not needed: the regular-core patching step from the earlier proof is simply omitted. Put

\[
E_i=F_i^*\mathcal O(1),
\qquad\alpha_i=F_i^*\Omega,
\qquad [\Omega]=c_1(\mathcal O(1)).
\tag{7}
\]

The \(\alpha_i\) are real, closed, integral, and uniformly bounded in norm. No claim is made that their \((0,2)\)-parts are small or that their mixed periods are positive.

## Torsion cannot disappear in the limit

**Lemma 3.** If \(c_1(E_i)\) is torsion on infinitely many \(X_i\), then \(E^{\otimes m}\) is trivial, for the fixed integer (3).

**Proof.** Restrict to that subsequence. Equation (4) makes \(E_i^{\otimes m}\) topologically trivial. Let \(\nu_m:\mathbf P^a\to\mathbf P^b\) be the standard degree-\(m\) Veronese map, with the orthonormal monomial normalization for which \(\nu_m^*\Omega_{\mathbf P^b}=m\Omega_{\mathbf P^a}\). Then

\[
G_i=\nu_m\circ F_i,
\qquad G_i^*\mathcal O(-1)\simeq E_i^{-m}
\]

is trivial. Choose a smooth unit frame of this pulled-back tautological line, viewed as a lift of \(G_i\) to the Hopf sphere \(S^{2b+1}\). In that frame the unitary connection has a real connection one-form \(A_i^0\), with

\[
dA_i^0=2\pi m\alpha_i,
\]

up to the harmless common sign convention for the Hopf connection. A scalar unitary gauge puts it in Coulomb gauge,

\[
dA_i=2\pi m\alpha_i,
\qquad d^*A_i=0.
\tag{8}
\]

Indeed, solve the scalar Laplace equation for the gauge function. There is no harmonic one-form ambiguity because \(b_1(X_i)=0\). The one-form gap and Ricci-flat Bochner identity give

\[
\|A_i\|_2\le C\|dA_i\|_2\le C_E,
\qquad\|\nabla A_i\|_2=\|dA_i\|_2.
\tag{9}
\]

The supremum estimate used in [metric-form-correction.md](metric-form-correction.md#a-dirac-estimate-for-the-solution-itself) applies equally to the real de Rham Dirac operator \(\mathscr D=d+d^*\). On a one-form, \(\mathscr D^2=\nabla^*\nabla\) because \(\operatorname{Ric}=0\), while (8) gives \(\mathscr D A_i=2\pi m\alpha_i\). The same weighted test with \((|A_i|^2+k^2)^{(p-2)/2}A_i\), Clifford Leibniz rule, scalar Sobolev inequality, and Moser iteration yield, for any fixed \(s>6\),

\[
\|A_i\|_\infty
\le C(D,s)\bigl(\|A_i\|_2+2\pi m\|\alpha_i\|_s\bigr)
\le C_E'.
\tag{10}
\]

Only the bound for \(\alpha_i\), not a derivative bound for it, is used.

Let \(z_i:X_i\to S^{2b+1}\) be the unit-frame lift in this Coulomb gauge. Its horizontal derivative is controlled by \(dG_i\), and its vertical derivative is \(A_i\). The Hopf connection therefore gives

\[
|dz_i|\le C\bigl(|dG_i|+|A_i|\bigr)\le C_E''.
\tag{11}
\]

The target sphere is fixed and compact. Arzelà–Ascoli for uniformly Lipschitz maps on GH-convergent compact domains gives, after a subsequence, a Lipschitz map \(z:Z\to S^{2b+1}\). Taking the limit in the Hopf projection identity gives

\[
\pi_{\rm Hopf}\circ z=\nu_m\circ F.
\]

Thus \((\nu_m\circ F)^*\mathcal O(-1)=E^{-m}\) has an actual global unit section. This proves \(E^{\otimes m}\simeq\mathcal O_Z\). ∎

The fixed exponent is essential: a sequence of lifts into spheres of unbounded Veronese degree would not give this conclusion. The proof also avoids a claim of arbitrary topological \(H^2\) semicontinuity under GH convergence.

## Rank one quantization

On a Picard-one strict CY threefold, the exponential sequence identifies \(\operatorname{Pic}(X_i)\) with \(H^2(X_i,\mathbf Z)\). Therefore

\[
c_1(E_i)=k_i c_1(H_i)+\text{torsion},
\qquad k_i\in\mathbf Z,
\]

and (7) gives

\[
\int_{X_i}\alpha_i\wedge\omega_i^2
=k_i d_i^{1/3}.
\tag{12}
\]

The absolute value of this integral is uniformly bounded by the norm bound in (6) and the fixed total volume.

If \(E\) has infinite order, Lemma 3 implies that \(c_1(E_i)\) is nontorsion for all sufficiently large \(i\). Hence \(|k_i|\ge1\), and (12) bounds \(d_i\). No sign choice or holomorphic map on \(Z\) is needed. This proves Theorem 1.

If instead \(d_i\to\infty\), equation (12) forces \(k_i=0\) for every sufficiently large \(i\), for each fixed \(E\). Lemma 3 then gives \(E^{\otimes m}\simeq\mathcal O_Z\). The integer \(m\) was fixed in (3) independently of \(E\), proving Theorem 2.

## Production target and boundary

This gives a weaker rank-one production target than a global holomorphic projective map: produce one actual topological line bundle of infinite tensor order on each relevant compact limit. A finite classifying map for that bundle is enough, even if it has no holomorphicity, positive trace, or nonzero differential rank on the regular locus.

No such bundle is produced for an arbitrary limit here. In particular, the parallel Kähler form on the smooth regular locus, or a nonzero analytic harmonic two-form on the RCD limit, does not automatically define an ordinary topological Chern class across the singular set. A de Rham comparison or an extension of that class would be an additional theorem. The statement has deliberately been phrased using actual line bundles rather than an unspecified interpretation of \(H^2(Z)\).

At higher Picard rank, a surviving topological class need not lie in a nef direction. The scalar lattice quantization (12) is the rank-one step that converts survival into a degree bound; the argument does not replace the full-rank holomorphic-map criterion in arbitrary rank.

Both the realization-free one-form gap and its ordinary topology source caveat are retained from [metric-regular-period-gap.md](metric-regular-period-gap.md). The additional ordinary input is Sormani–Wei's fixed-limit finite-kernel theorem (2). The Coulomb-frame estimate and the compactness of Hopf lifts are the new mechanism recorded here. Neither general analytic realization nor the global diameter selector is obtained.
