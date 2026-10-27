# Bounded central fiber and the K3 family route

Date: 2026-10-27. Status: derived reduction, pending mathematical review. The general central-fiber-to-smoothing statement is proved below. For the distinguished initial integral ample-cap route, [dlt-k3-link-family.md](dlt-k3-link-family.md) now supplies proper marked component families with bounded boundary data. Under the route's prior actual-geometric inputs, this gives bounded shortened projective central fibers and all their projective smoothings. It does not assert projective boundedness of the individual internal links.

## Result

There are two useful implications.

* A bounded family of connected reduced projective complex schemes \(F\) with \(H^2(F,\mathcal O_F)=0\) has a bounded family of smooth projective one-parameter smoothings. In particular, all Hodge numbers of those smoothings are uniformly bounded.
* In the actual K3-chain setting of [dlt-k3-link-root-defect.md](dlt-k3-link-root-defect.md), after the contractions in [dlt-k3-zero-link-contraction.md](dlt-k3-zero-link-contraction.md), the proper marked link families of [dlt-k3-link-family.md](dlt-k3-link-family.md), together with the bounded cap input, give bounded shortened projective central fibers and all their projective smoothings. This uses the route's prior actual-geometric hypotheses and the distinguished initial integral ample class; projective boundedness of each internal link is not required.

The second implication uses the actual varying normal classes

\[
P_j=A+E_{\le j},\qquad A\text{ ample Cartier},\quad E_{\le j}\ge0,
\tag{1}
\]

on the common minimal K3 resolution. It does not identify the polarizations or the \(P_j\) at different interfaces. The initial integral ample class in (1) is part of the distinguished-cap hypothesis of this route.

Thus total-space thickness, including the exponent in \(xy=t^m\), is not an independent obstruction after boundedness of the underlying shortened central varieties is established. The proper marked family theorem now supplies the model input for this route. No claim is made that every strict Calabi–Yau threefold admits such a degeneration.

## Extension through every smoothing

Let \(\mathcal F\to T\) be a finite-type projective family containing the central varieties under consideration. After finite stratification and a sufficiently high power of a relative polarization, choose very ample line bundles \(L_F\) with

\[
H^i(F,L_F)=0\quad(i>0)
\]

and only finitely many Hilbert polynomials \(Q_F(m)=\chi(F,L_F^m)\). This is a choice from the bounded central family, independent of any eventual smoothing.

Consider any proper flat one-parameter projective smoothing \(\mathcal X\to(C,0)\) with central fiber \(F\). The obstruction to extending a line bundle across a square-zero infinitesimal thickening belongs to \(H^2(F,\mathcal O_F)\). Its vanishing gives a lift of \(L_F\) along every infinitesimal direction of this particular smoothing. Algebraically, the relative Picard space is smooth at \([L_F]\), so the lift exists after an étale neighborhood of \(0\); analytically one can shrink the disk. The relevant existence and smoothness statements are [Kleiman, *The Picard Scheme*, Theorem 4.18.6 and Proposition 5.19](https://arxiv.org/pdf/math/0504020). No smoothness or normality of \(F\) is required for this obstruction calculation.

Let \(\mathcal L\) be the extension. Vanishing of higher cohomology, formation of sections, and very ampleness hold near the central fiber after shrinking. Hence \(\mathcal L\) embeds this part of the smoothing in \(\mathbb P^{Q_F(1)-1}\), with Hilbert polynomial \(Q_F\). Equivalently, over a complete discrete valuation ring one can first extend formally and use existence for coherent sheaves to algebraize, then use the same relative embedding argument.

Only finitely many pairs \((Q_F,Q_F(1)-1)\) occur. The smooth fibers therefore lie in finitely many finite-type Hilbert schemes. Hodge numbers are locally constant in their smooth projective loci, so they take finitely many values. A neighborhood of \(0\) is sufficient: on a connected punctured smoothing curve the Hodge numbers of the smooth fibers are constant.

The quantifier is over every smoothing of every selected central fiber. It is not necessary to choose one preferred smoothing component or to compare integral cohomology across a singularity.

## Coherent cohomology after zero-block contraction

Use the contraction

\[
g:\mathcal X\longrightarrow\mathcal Y,
\qquad g^*F'=F
\tag{2}
\]

constructed in the zero-link note. Both total spaces are canonical, hence have rational singularities. A common resolution gives

\[
Rg_*\mathcal O_{\mathcal X}=\mathcal O_{\mathcal Y}.
\]

The projection formula for the Cartier divisor \(F'\), applied to the defining exact sequence of \(F\), now gives

\[
Rg_{0*}\mathcal O_F=\mathcal O_{F'},
\qquad
H^i(F',\mathcal O_{F'})=H^i(F,\mathcal O_F).
\tag{3}
\]

In particular, the strict Calabi–Yau coherent vanishings already established for the original dlt fiber imply

\[
H^1(F',\mathcal O_{F'})=H^2(F',\mathcal O_{F'})=0.
\tag{4}
\]

There is also a direct singularity check: \((\mathcal Y,F')\) is log canonical and \(F'\) is a reduced union of its log canonical centers, so \(F'\) is Du Bois by [Kollár–Kovács, *Log canonical singularities are Du Bois*, Theorem 1.4](https://arxiv.org/pdf/0902.0648). Equation (3) supplies the required vanishings without an additional nearby-cycle calculation.

The fiber \(F'\) is Cohen–Macaulay because it is Cartier in the Gorenstein canonical total space. It has ordinary double crossings at the generic points of its double surfaces, including those produced by the transverse \(A_m\) contractions. Together with seminormality, this makes it demi-normal. Its normalization components are the surviving original normal varieties, and its reduced conductor consists of their unchanged Du Val K3 boundaries. There is no triple stratum.

Consequently \(F'\) is precisely the pushout of those components along the actual boundary isomorphisms. Once the component pairs and those isomorphisms are fixed, the underlying central scheme carries no additional parameter recording the transverse exponent \(m\). The total space and nearby-cycle complex can still depend on \(m\), but the extension argument above applies to all such smoothings of the same central scheme.

## Boundary data from bounded component varieties

This section retains a sufficient criterion under the stronger assumption that the actual surviving component varieties form a bounded projective family. The defect estimate bounds their number after zero-block contraction; the known cap families are included in this assumption when assembling the chain. Choose very ample Cartier divisors \(L_V\) from finitely many polarized families. The actual route can instead use the bounded boundary data supplied directly by the proper marked families, as recorded after (9).

For an internal component,

\[
K_V+D_-+D_+\sim0,
\]

and the two boundaries are disjoint Du Val K3 surfaces. A cap has the same relation with one boundary. Put \(d=L_V^3\). As in [dlt-k3-cap-degree.md](dlt-k3-cap-degree.md), two general hyperplanes cut a smooth curve avoiding \(\operatorname{Sing}V\). Its genus \(g\) is determined by the Hilbert polynomial of \((V,L_V)\), and adjunction gives

\[
L_V^2\cdot\sum D_i=2d+2-2g.
\tag{5}
\]

Each \(e_i=L_V^2D_i\) is a positive integer. Thus the individual \(e_i\) belong to a finite set. For \(h_i=L_V|_{D_i}\),

\[
\chi(D_i,\mathcal O_{D_i}(mh_i))=\frac{e_i}{2}m^2+2.
\tag{6}
\]

Relative Hilbert schemes with the finite list (6) bound the marked pairs \((V,D_-,D_+)\), or \((V,D)\) for a cap. Disjointness is imposed on an open locus.

The actual reflexive normal modules are bounded coherent data on these pair families. Indeed, if \(I_D\) is the ideal of the marked prime boundary, then on a normal fiber

\[
M_D=\mathcal N_{D/V}
=\mathcal Hom(I_D,\mathcal O_V)/\mathcal O_V.
\tag{7}
\]

After a finite stratification, the coherent Hom and quotient constructions in (7) commute with passage to fibers and are flat over the parameter stratum. To see the base-change assertion directly, use a finite presentation of \(I_D\) on a finite affine cover, express Hom as a kernel between finite free modules, and apply generic flatness to the relevant cokernels; then use Noetherian induction. The normal module is reflexive of rank one on every actual Du Val boundary, as established in the reflexive-cap note.

It follows that the Hilbert polynomials of \(M_D\otimes\mathcal O_D(mh)\) belong to a finite list. Their linear coefficient is

\[
h\cdot c_1(M_D).
\tag{8}
\]

For example, (8) follows by taking a general curve in \(|h|\), avoiding the finitely many singular points, and applying curve Riemann–Roch to the first difference of the Hilbert polynomial. Thus no singular surface Riemann–Roch formula is needed.

Let \(\pi:S\to D\) be the minimal resolution and write \(h\) also for \(\pi^*h\). At the corresponding interface the actual positive class \(P_j\) is the \(\mathbb Q\)-pullback of either \(M_D\) or its reflexive dual, according to the orientation. Therefore one uniform constant \(C\) satisfies

\[
0<h\cdot P_j\le C
\tag{9}
\]

for all such polarized component boundaries. Positivity uses (1). This controls the normal degree measured by each component's own polarization; it does not require those polarizations to agree after gluing.

For the actual links, [dlt-k3-link-family.md](dlt-k3-link-family.md) supplies proper marked component families whose boundary surfaces have bounded projective polarizations and satisfy (9). These are exactly the inputs used below; the boundary polarizations need not extend to a bounded ample bundle on the whole internal link.

## Degree of the actual gluing graph

Fix one interface and write \(P=P_j\). Take its surface Zariski decomposition

\[
P=Q+N,
\qquad Q\text{ nef},\quad N\ge0,\quad Q\cdot N=0,
\tag{10}
\]

where the support of \(N\) has negative definite intersection matrix. Existence and uniqueness are the usual surface theorem; a concise primary proof is [Bauer, *A simple proof for the existence of Zariski decompositions on surfaces*](https://arxiv.org/pdf/0712.1576).

Here \(P=A+E\), with \(A\) ample and \(E\ge0\). The inequality \(N\le E\) has a short direct proof. If \(N_1=(N-E)_+\ne0\) and \(N_2=(E-N)_+\), then

\[
A=Q+N_1-N_2,
\qquad
A\cdot N_1=N_1^2-N_1\cdot N_2<0.
\]

This contradicts ampleness, because \(N_1\) is supported in the negative definite support of \(N\), \(Q\cdot N_1=0\), and \(N_1,N_2\) have no common component. Hence

\[
Q=A+(E-N),
\qquad
Q^2\ge A^2\ge2.
\tag{11}
\]

The first inequality uses nefness of \(Q\), effectiveness of \(E-N\), and ampleness of \(A\). For any pulled-back boundary polarization \(h\), (9) gives

\[
0<h\cdot Q\le h\cdot P\le C.
\tag{12}
\]

An actual boundary gluing \(\varphi:D_l\to D_r\) identifies the positive normal classes by the actual normal-duality relation. This remains true across a removed zero block, whose transported positive class is constant. The unique lift of \(\varphi\) to the minimal K3 resolutions therefore identifies \(P\), and uniqueness of (10) identifies \(Q\).

On that common resolution let \(x=h_l\) and \(y=\varphi^*h_r\). Hodge index, with the positive class \(Q\), gives

\[
x\cdot y
\le\frac{(x\cdot Q)(y\cdot Q)}{Q^2}
+\sqrt{\left(\frac{(x\cdot Q)^2}{Q^2}-x^2\right)
\left(\frac{(y\cdot Q)^2}{Q^2}-y^2\right)}
\le\frac{2(x\cdot Q)(y\cdot Q)}{Q^2}
\le C^2.
\tag{13}
\]

Both \(x\) and \(y\) are nef and big, so the displayed estimates apply. The bounded boundary squares, supplied by (5)–(6) or directly by the proper marked families, together with (13), bound the square of \(x+y\), which is the degree of the graph polarization on \(\Gamma_\varphi\). The graph itself is a Du Val K3 surface, with Hilbert polynomial

\[
\chi(\Gamma_\varphi,\mathcal O(m,m))
=\frac{(x+y)^2}{2}m^2+2.
\tag{14}
\]

Thus the actual gluing graphs occur in finitely many relative Hilbert schemes. Restricting to the loci where both projections are isomorphisms gives finite-type families of gluings containing every actual gluing map. The larger parameter family need not impose normal compatibility: compatibility was used to obtain the uniform degree bound for the maps of interest.

This removes a possible independent problem from boundary automorphisms of unbounded degree. The argument uses a different \(Q_j\) at each interface, determined by that interface's actual normal class.

## Proper gluing and projective boundedness

There are boundedly many surviving components and finitely many pair and graph parameter families. Taking their finite products and the required incidence loci gives finite-type gluing data for the entire shortened path.

The pushout along successive closed boundary embeddings exists as a scheme. One can use [Ferrand, *Conducteur, descente et pincement*, Theorem 5.4](https://www.numdam.org/item/BSMF_2003__131_4_553_0.pdf), or the closed-immersion form [Stacks, Lemma 37.67.8](https://stacks.math.columbia.edu/tag/0ECH). There is a normalization exact sequence

\[
0\longrightarrow\mathcal O_{\mathcal F}
\longrightarrow\bigoplus_i\mathcal O_{\mathcal V_i}
\longrightarrow\bigoplus_j\mathcal O_{\mathcal D_j}
\longrightarrow0.
\tag{15}
\]

After flattening the component and conductor families, (15) proves flatness of the pushout and compatibility with base change. It is proper over the parameter base: its finite normalization is proper, and the pushout is separated and of finite type. This yields a finite-type proper family containing all underlying shortened central schemes.

The proper component families and their pushout need not carry relative ample line bundles. Here the coherent vanishing supplies the extra step. Restrict the parameter space to the open locus with \(H^2(\mathcal O)=0\), and to the reduced connected fibers near the points of interest. At any projective fiber, choose an ample line bundle. Picard smoothness extends it over an étale neighborhood, and ampleness is open, so that neighborhood carries a relative ample line bundle. The images of these neighborhoods are open and cover the projective-fiber locus.

The parameter base is Noetherian, so this open locus is quasi-compact. Finitely many such étale neighborhoods suffice. Choose each of finite type and take a sufficiently high power of its relative ample bundle. They give finitely many projective families containing every projective fiber in the locus. In particular the actual shortened central fibers are bounded as projective varieties. This argument establishes existence of bounded compatible polarizations; it does not assume one common class on all the components at the start.

Combining (4) with the smoothing argument proves the component-family implication. The available model input below supplies it for the distinguished initial integral ample-cap route.

## Model family input

The cap-degree and root-defect bounds provide bounded marked K3 data and bound the number of nonzero-defect components. The actual equivariant chart choices are controlled by [dlt-k3-link-polyhedral-grid.md](dlt-k3-link-polyhedral-grid.md). The separate promotion theorem in [dlt-k3-link-family.md](dlt-k3-link-family.md) gives the sufficient model input in the following form:

> The actual nonzero-defect internal links arising from these bounded data occur in finitely many proper families with marked boundaries, bounded boundary polarizations, and bounded actual normal degrees.

This does not assert projective boundedness of the individual internal links. With the inherited cap bound, zero-block contraction, and the prior actual-geometric hypotheses, it completes the bounded-central-family and projective-smoothing conclusion for the distinguished initial integral ample-cap route. Boundary markings, gluing automorphism degrees, compatible central polarizations, and total-space thickness require no additional boundedness assumptions. There is no universal degeneration-reduction claim.

There is a narrower crepancy observation that may support an alternative approach. Fix the actual two end cells, their identification in the ruled function field, and the set of prime divisorial valuations of a completed link. Two completions with those data are isomorphic in codimension one and agree on whole neighborhoods of their boundaries. On a common resolution, the pullbacks of the boundary divisors agree: a valuation centered on a boundary is measured in the same end cell, while all other valuations have coefficient zero in both pullbacks. Choosing the same rational log volume form gives \(K_V=-D_--D_+\), so the two canonical divisors have equal pullbacks as well. Thus this birational change is small and \(K\)-equivalent, supported away from the fixed end cells.

That observation does not assert that all such canonical models are related by ordinary projective flops, or that their ordinary cohomology or smoothing topology is invariant. It also does not identify a bounded reference completion with exactly the required end cells. A cohomological replacement for actual-model boundedness would need an additional theorem addressing those points. The proper marked family theorem completes the present route without invoking that replacement or a separate nearby-cycle calculation.
