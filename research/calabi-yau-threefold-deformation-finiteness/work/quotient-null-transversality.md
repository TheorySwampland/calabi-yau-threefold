# Laminarity of the null curve current

Date: 2026-10-14. Status: new derived geometric-exhaustion and laminarity theorem. The quantitative graph construction is adapted explicitly from the cited primary source; the one-factor intersection estimate and assembly argument are proved below. Independent review remains pending. No coherent holomorphic foliation or full-support theorem is claimed.

The residual mixed Green products, and the orbit square \(P^2\), are laminar curve currents. Their compatible curve plaques come from transverse intersections of supported ambient Green hypersurface plaques. The missing quantitative input is available: the smooth dynamic divisors have projection ramification of the same order as their volume, so the bounded-geometry construction has an \(O(r^2)\) discarded-mass estimate. Intersecting once with a current having continuous potentials preserves exhaustion. This removes the geometric-coverage gap left in [quotient-null-orbit-support.md](quotient-null-orbit-support.md#exact-continuation-problem).

## Setting

Use the residual setting established in [quotient-null-lamination.md](quotient-null-lamination.md). Let \(f\) be a chosen hyperbolic automorphism or the inverse of one of its conjugates. Its expanding factor is \(\lambda>1\), and its action satisfies
\[
\|(f^n)^*|_{H^2(X)}\|+\|(f^n)^*|_{H^4(X)}\|=O(\lambda^n).
\tag{1}
\]
Its expanding Green current \(U\) has Hölder potentials and \(U^2=0\). If \(A\) is the very ample seed divisor and \(A_0\in|A|\) is smooth, write
\[
D_n=f^{-n}(A_0),\qquad A_n=[D_n]=(f^n)^*A.
\]
The actual automorphism preserves the smooth volume associated to a holomorphic three-form. The accepted Poincaré–Lelong argument consequently gives
\[
\lambda^{-n}[D_n]\longrightarrow U.
\tag{2}
\]
All \(D_n\) are smooth. Here volume preservation establishes the divisor-current limit; it is not used to transfer almost-everywhere assertions between different measures.

Fix a very ample divisor \(H\), independent of \(n\), and use its projective embedding. The degree and volume of \(D_n\) are comparable to
\[
d_n=A_nH^2\asymp\lambda^n.
\tag{3}
\]
The lower asymptotic follows from the nonzero nef limiting class of \(U\), whose pairing with \(H^2\) is positive.

## Quantitative graph approximation

Strong approximation here means a rate for the mass lost when retaining plaques of fixed size. This is stronger than wovenness.

**Proposition.** On every relatively compact coordinate region, \(U\) admits piecewise closed positive subcurrents \(U_r\le U\), uniformly laminar inside subdivision cells of size comparable to \(r\), such that
\[
\sum_Q\int_Q(U-U_{r,Q})\wedge\omega^2\le Cr^2.
\tag{4}
\]
Here \(U_{r,Q}\) denotes the current in a cell \(Q\), and \(\omega\) is a fixed smooth Kähler form. The graph construction permits generic translates of the subdivision, with constants uniform in the translation. Global closedness across cell boundaries is not asserted.

**Proof.** Choose finitely many generic linear projections from the projective embedding to \(\mathbb P^2\), in the general position used to detect the mass of complex surfaces. Their centers can avoid every \(D_n\), since the sequence is countable. For each such projection \(\pi\), the restriction
\[
\pi_n:D_n\longrightarrow\mathbb P^2
\]
is a finite morphism of degree \(d_n\): its pulled-back hyperplane bundle is \(H|_{D_n}\), which is ample. A positive-dimensional fiber would contradict that ampleness.

The ramification divisor satisfies
\[
\operatorname{Ram}(\pi_n)
 =K_{D_n}-\pi_n^*K_{\mathbb P^2}
 =(A_n+3H)|_{D_n},
\tag{5}
\]
by adjunction and \(K_X\simeq\mathcal O_X\). Its degree is therefore
\[
\operatorname{Ram}(\pi_n)\cdot H|_{D_n}
=A_n^2H+3A_nH^2=O(\lambda^n)=O(d_n).
\tag{6}
\]
Equation (1) controls the first term because \(A_n^2=(f^n)^*(A^2)\).

For a generic line \(L\subset\mathbb P^2\), the inverse-image curve has area comparable to \(d_n\), and its map to \(L\) has total ramification bounded by (6). These are the two inputs in the bad-branch estimate of [Dujardin, *Fatou directions*, Lemma 4.4](https://arxiv.org/pdf/1006.0882#page=18): branching and excessive area account for \(O(d_n)\) bad branches, yielding averaged \(O(d_nr^2)\) loss over squares of side \(r\).

The same source's Lemma 4.5 assembles slice inverse branches into actual surface graphs by Sibony–Wong extension; equations (11)–(12) give discarded surface volume \(O(d_nr^2)\). Theorem 4.3 is stated for images of projective spaces. The substitution here is explicit: its proof's slice-area and ramification bounds are supplied by (3) and (6). No projective-space parametrization of \(D_n\) is assumed. Remark 4.6 also states the \(O(r^2)\) estimate for the tangent-lift criterion.

Normalize the graphical pieces by \(\lambda^n\), use (3), and pass to subsequences at countably many scales and cells. Compactness gives \(U_{r,Q}\le U\) and (4); the graphs remain in \(X\). They are uniformly laminar: the approximants are embedded hypersurfaces of \(X\), and any proper intersection of two distinct limiting graph plaques on a smaller common box would persist in the approximants. Thus limiting plaques are disjoint or coincide. Box refinements for flowboxes retain (4), up to a fixed constant. \(\square\)

This construction produces ambient hypersurface graphs. Merely proving strong approximation after restricting to a surface would leave a separate lifting problem for the slice disks.

## Domination preserves continuity

**Lemma.** If \(0\le B\le A\) are closed positive \((1,1)\)-currents on a coordinate ball and \(A\) has continuous local potentials, then \(B\) has continuous local potentials.

**Proof.** Take psh potentials \(b,c\) for \(B,A-B\), and a continuous psh potential \(a\) for \(A\). Then \(b+c=a+h\) for a pluriharmonic function \(h\). Local upper bounds for \(b,c\) and a lower bound for \(a+h\) give lower bounds for both on smaller balls. Since \(b,c\) are upper semicontinuous and finite,
\[
b=(a+h)-c
\]
is also lower semicontinuous, hence continuous. \(\square\)

Thus every \(U_{r,Q}\) has continuous potentials on its cell. A common Hölder modulus for these subcurrents is not needed.

## One continuous factor

**Lemma.** Let \(U\) be a positive closed \((1,1)\)-current on a threefold chart admitting (4), and let \(V\) have continuous local potentials. Then \(U\wedge V\) is exhausted in trace mass by \(U_{r,Q}\wedge V\) on the subdivision cells.

Precisely, for every compact \(K\) and \(\varepsilon>0\), sufficiently fine generically translated subdivisions and smaller inner cells give positive product measures dominated by
\[
\mu=U\wedge V\wedge\omega
\]
whose total mass on a neighborhood of \(K\) misses at most \(\varepsilon\) of \(\mu|_K\).

**Proof.** Write \(V=dd^cv\) on a slightly larger chart. Choose an inner-cell factor \(0<t<1\). Averaging over grid translations makes the union of collars \(Q\setminus tQ\) have arbitrarily small \(\mu\)-mass when \(t\) is close to one. Generic translations also make the cell boundaries null. Estimate (4) is uniform under these translations.

On each cell put \(E_Q=U-U_{r,Q}\ge0\); it is closed there. Choose a smooth cutoff \(\chi_Q\) supported in \(Q\), equal to one on \(tQ\), with
\[
|dd^c\chi_Q|\le C_t r^{-2}\omega.
\]
If \(x_Q\) is the center, integration by parts gives
\[
\begin{aligned}
\int_Q\chi_Q E_Q\wedge V\wedge\omega
&=\int_Q\bigl(v-v(x_Q)\bigr)\,
             dd^c\chi_Q\wedge E_Q\wedge\omega\\
&\le C_t r^{-2}\operatorname{osc}_{Q}v
             \int_QE_Q\wedge\omega^2.
\end{aligned}
\tag{7}
\]
The identity follows first by smooth approximation of \(v\), then by continuity; \(E_Q,\omega\) are closed and the cutoff is compactly supported.

Summing and using (4) yields
\[
\sum_Q\int_{tQ}(U-U_{r,Q})\wedge V\wedge\omega
\le C_t\,\operatorname{osc}_v(Cr)\longrightarrow0.
\tag{8}
\]
For an \(\alpha\)-Hölder potential, the bound is \(O_t(r^\alpha)\). First reduce the collar mass by choosing \(t\), then reduce (8) by choosing \(r\). Positivity proves the claim. \(\square\)

This requires one integration by parts against one scalar continuous potential. The extra smooth factor \(\omega\) changes neither the argument nor the \(r^{-2}\) cost. It applies to this mixed \((1,1)\)-by-\((1,1)\) product on a threefold. It does not establish the general higher-codimension intersection theorem, which can involve several singular factors.

## Transverse-pair coverage

**Theorem.** Let \(U,V\) be any two currents from the selected group orbit of \(T_+\) and \(T_-\). The trace measure of \(U\wedge V\) is carried by points where supported plaques of local uniformly laminar subcurrents of \(U\) and \(V\) meet transversely.

Equivalently, up to zero trace measure, their mixed product is exhausted by actual ambient transverse hypersurface intersections.

**Proof.** Both currents have continuous potentials and (4). Apply the one-factor lemma to \(U\), with fixed factor \(V\). On finitely many relatively compact inner cells, \(U_{r,Q}\wedge V\) accounts for all but a prescribed small trace mass of \(U\wedge V\) on a compact region.

Fix this first scale. The continuity lemma applies to \(U_{r,Q}\). Apply the one-factor lemma again, now to the approximation of \(V\), using \(U_{r,Q}\) as the fixed continuous factor. The second scale can depend on the first; its total error over the finitely many inner cells can be arbitrarily small. We obtain products of two cellwise uniformly laminar subcurrents dominated by \(U\wedge V\), with arbitrarily small trace-mass deficit.

[Dujardin, *The supports of higher bifurcation currents*, Theorem 3.1](https://arxiv.org/pdf/1202.3249#page=7) identifies products of uniformly laminar hypersurface currents with bounded potentials in any dimension with the integral of their proper plaque intersections. Almost every nonzero intersection has multiplicity one and is transverse along its regular part. Its singular locus has zero curve area. Parameters outside the transverse-measure supports can likewise be discarded.

Every approximating product is therefore carried by the asserted transverse-pair set. Choose countably many approximations with deficits tending to zero, and exhaust the chart by compact subsets. Their carriers form a measurable union of full trace measure, or equivalently a full set in the completed trace measure. A countable coordinate cover proves the theorem globally. \(\square\)

No comparison with canonical smooth volume and no hyperbolic measure of maximal entropy is used in this theorem.

## Consequence for the orbit square

Let \(P\) be the Hölder orbit-sum current of [quotient-null-orbit-support.md](quotient-null-orbit-support.md), with positive square expansion
\[
P^2=\sum_{i,j}a_i a_j\,U_i\wedge U_j,\qquad a_i>0,
\tag{9}
\]
where the \(U_i\) are individual orbit Green currents. The expansion converges in mass on compact \(X\).

**Corollary.** Almost every point for the trace measure of \(P^2\) lies on a transverse pair of supported orbit Green hypersurface plaques.

**Proof.** Apply the theorem to each term of the countable positive sum (9). The union of the countably many carriers has full measure for the sum. Zero pair products require no carrier. \(\square\)

The preceding note's incidence theorem identifies the germ of every supported woven plaque through such a point with this transverse hypersurface intersection. Its compatibility theorem makes the geometric curve germ unique among all supported transverse-pair intersections there. We therefore obtain a compatible geometric null-curve carrier of full \(P^2\) trace measure.

This is stronger than individual laminarity or wovenness of mixed products. Those qualitative statements have no rate like (4); the proof of (8) needs that rate.

## Laminar assembly

The preceding construction gives positive geometric subcurrents with arbitrarily small trace-mass deficit. This additional structure, together with compatibility of their supported plaques, proves laminarity; a full-measure carrier alone would not suffice.

**Lemma.** Let \(R\) be a positive closed curve current on a complex manifold. Suppose it admits piecewise uniformly laminar positive subcurrents of arbitrarily small trace-mass deficit on compact regions. Suppose, moreover, that all their supported curve plaques are mutually compatible: any two meeting plaques coincide as germs. Then \(R\) is laminar.

**Proof.** Work on a relatively compact chart and choose a countable sequence of the approximants whose mass deficits tend to zero. Their cell boundaries may be taken of zero \(R\)-trace measure. Restrict to relatively compact flowboxes and finite subcollections at each stage, losing arbitrarily little additional mass. Thus every finite stage uses finitely many compact graph families and finitely many boundaries.

On a smaller box where two of these graph families meet, their compatibility gives one common curve lamination. Each current is determined there by a positive transverse measure. If those measures are \(\nu_1,\nu_2\), define their maximum using the reference measure \(\nu_1+\nu_2\):
\[
\nu_1\vee\nu_2
=\max\left\{\frac{d\nu_1}{d(\nu_1+\nu_2)},
             \frac{d\nu_2}{d(\nu_1+\nu_2)}\right\}
  (\nu_1+\nu_2).
\tag{10}
\]
This definition is unchanged by a holonomy coordinate change. The maximum is therefore holonomy invariant and defines a closed uniformly laminar current on that box. It agrees with the available current on portions where only one family is present. Finite compatible compact graph families can be treated in common smaller flowboxes, so this operation patches away from their finitely many cell boundaries.

The maximum remains dominated by \(R\). Indeed, write all coefficient measures relative to the trace measure of \(R\). At points where both laminar subcurrents contribute they have the same tangent line. Their positive matrix densities are scalar multiples of the same rank-one matrix; the larger of the two is still bounded by the positive matrix density of \(R\). At other points there is only one density to consider.

Take successive maxima, refining the finite cell partitions at every stage. This produces increasing positive currents \(L_m\le R\), piecewise uniformly laminar and closed off those boundaries. Each \(L_m\) dominates every previously used approximation wherever it is defined. Since the original mass deficits tend to zero, \(L_m\to R\) in trace mass on compact subsets. The boundaries have zero \(R\)-trace measure. This is a laminar presentation: equivalently, the compatible measured graph families give a representation by integration over compatible local curve plaques. \(\square\)

**Theorem.** Every mixed orbit Green product \(U_i\wedge U_j\), and the orbit square \(P^2\), is a laminar curve current.

**Proof.** The two-scale approximation in the transversality theorem gives the subcurrents required by the assembly lemma. Their intersection-curve plaques are compatible, including between different orbit pairs, by the supported-plaque incidence theorem in [quotient-null-orbit-support.md](quotient-null-orbit-support.md#a-proper-supported-intersection-is-impossible). Thus each mixed product is laminar.

For \(P^2\), truncate the positive sum (9), then approximate its finitely many terms to arbitrarily small total trace-mass error. The tail mass tends to zero. All resulting plaques are still mutually compatible. Applying the assembly lemma once more proves the assertion. \(\square\)

## Invariant measurable direction

Let \(\mu=P^2\wedge\omega\). Enlarge the countable plaque collection above by all its translates under the finitely generated countable group \(G\). Translated hypersurface subcurrents remain subordinate to orbit Green currents, so compatibility is preserved. Their transverse-intersection carrier is now \(G\)-invariant and has full \(\mu\)-measure.

At each carrier point let \(\ell_x\subset T_xX\) be the tangent line of its unique intersection-curve germ. The line is measurable for the completed trace measure: on each compact graph family, evaluation of the tangent is continuous, and the countably many resulting measurable descriptions agree wherever they overlap. By uniqueness,
\[
d a_x(\ell_x)=\ell_{a(x)}\qquad(a\in G)
\tag{11}
\]
on this invariant carrier.

The measure class is also invariant. The current-order inequalities for \(P\) give
\[
e^{-2s|a|}P^2\le a^*P^2\le e^{2s|a|}P^2,
\]
and \(a^*\omega\) is comparable to \(\omega\) on compact \(X\). Hence \(a^*\mu\) and \(\mu\) are mutually absolutely continuous. This makes (11) an invariant measurable line field for the trace-measure class, in addition to the compatible laminar plaque representation.

Neither measurability nor the existence of analytic plaques proves that this field is a coherent holomorphic subsheaf of \(T_X\).

## Remaining extension

The geometric-coverage requirement is now supplied, and the residual orbit square is laminar with an invariant measurable tangent line. Two tasks remain before the web-collapse theorem of [quotient-null-web.md](quotient-null-web.md) applies: the compatible curve-germ assignment must extend to a finite analytic web, and its measured plaques must have full transverse support in each extended sheet.

A full-measure carrier for \(P^2\) need not be all of \(X\), an open set, or an analytic subset. Compatibility of curve germs does not prove holomorphic dependence on a transverse parameter. Consequently this note produces no coherent foliation and does not contradict the residual case by itself.
