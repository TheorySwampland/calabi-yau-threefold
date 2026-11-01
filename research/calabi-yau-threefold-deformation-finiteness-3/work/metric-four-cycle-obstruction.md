# A four-cycle mass bound needs additional geometry

Date: 2026-11-01. Status: new elementary Riemannian construction and source-scope analysis, awaiting independent review. No counterexample to Calabi–Yau deformation finiteness is claimed.

## Result

There are smooth metrics \(g_j\) on the fixed manifold \(\mathbf{CP}^3\) such that

\[
\operatorname{Vol}(\mathbf{CP}^3,g_j)=\frac16,
\qquad
\operatorname{diam}(\mathbf{CP}^3,g_j)\le D_0,
\qquad
\operatorname{stsys}_4(\mathbf{CP}^3,g_j)\longrightarrow\infty.
\tag{1}
\]

In fact, the mass of **every** integral four-cycle with nonzero real homology class tends uniformly to infinity. The underlying manifold is simply connected, has \(b_2=b_4=1\), and has a degree-two integral generator with nonzero cube. Thus volume, diameter, and this rank-one topology do not by themselves produce a controlled four-cycle.

The metrics in (1) have no asserted Ricci lower bound and exhibit local collapse. The construction leaves the desired noncollapsed Ricci-flat Kähler implication open. The available width theorems reviewed below also do not supply that implication, for specific dimension, filling, and homology-component reasons.

## Relation to the rank-one Calabi–Yau target

Let \(X\) be a strict projective Calabi–Yau threefold with Picard number one, primitive ample generator \(H\), and

\[
d=H^3,\qquad [\omega]=d^{-1/3}H,
\qquad \int_X\omega^3=1.
\]

The [inherited lattice-selection note](../../calabi-yau-threefold-deformation-finiteness-2/work/metric-lattice-selection.md) gives

\[
\operatorname{Mass}(Z)\ge\frac12d^{1/3}
\quad\text{if }[Z]\ne0\text{ in }H_4(X,\mathbf R),
\qquad
\operatorname{stsys}_4(X,g)=\frac12d^{1/3}.
\tag{2}
\]

Consequently, an upper bound \(\operatorname{stsys}_4(X,g)\le C(D)\) would imply \(d\le8C(D)^3\). The exact inherited identity \(\operatorname{stsys}_2\operatorname{stsys}_4=1/2\) explains why a usual cup-product inequality alone does not give this upper bound. Neither (2) nor the associated carrier criterion is counted as a new result here.

## A fixed-topology construction

Consider the standard twistor bundle

\[
S^2\longrightarrow\mathbf{CP}^3
\xrightarrow{\;p\;}\mathbf{HP}^1\simeq S^4.
\tag{3}
\]

It sends a complex line in \(\mathbf C^4\simeq\mathbf H^2\) to its quaternionic span. This explicit description appears in [Armstrong, *The twistor discriminant locus of the Fermat cubic*, §2, printed p. 487](https://nyjm.albany.edu/j/2015/21-22p.pdf#page=3). The structure group acts by rotations on the round \(S^2\).

**Proposition.** For any fixed \(V>0\), there are smooth metrics \(g_j\) on \(\mathbf{CP}^3\), a finite constant \(D_0\), and numbers \(A_j\to\infty\) such that

\[
\operatorname{Vol}(g_j)=V,\qquad
\operatorname{diam}(g_j)\le D_0,
\qquad
\operatorname{Mass}_{g_j}(Z)\ge A_j
\tag{4}
\]

for every integral four-cycle \(Z\) with nonzero real homology class.

**Proof.** First choose smooth metrics \(h_j\) on \(S^4\) satisfying

\[
\operatorname{diam}(S^4,h_j)\le D_B,
\qquad
A_j:=\operatorname{Vol}(S^4,h_j)\longrightarrow\infty.
\tag{5}
\]

An elementary construction attaches \(j\) round four-sphere regions, each retaining a fixed positive volume, to a small central region by short smooth necks. All attachments form a tree, so the resulting manifold is a connected sum of four-spheres and hence is diffeomorphic to \(S^4\). Every point remains within a fixed distance of the central region, giving the diameter bound. The disjoint round regions give the volume divergence. Neck radii can tend to zero; no curvature bound is imposed. The construction may retain, in each round region, a ball of one fixed radius with its original round metric and with a fixed positive distance from the neck.

Fix a principal connection for (3), independent of \(j\). Give the horizontal distribution the lifted metric \(h_j\), give each fiber a round metric of radius \(r_j\), and declare these distributions orthogonal. Choose

\[
4\pi r_j^2=\frac{V}{A_j}.
\tag{6}
\]

The resulting connection metric \(g_j\) makes \(p\) a Riemannian submersion, with every fiber having area \(V/A_j\). The volume formula is therefore

\[
\operatorname{Vol}(g_j)=4\pi r_j^2 A_j=V.
\tag{7}
\]

To join two points upstairs, lift a minimizing base geodesic horizontally and then join its endpoint to the target within a fiber. Hence

\[
\operatorname{diam}(g_j)
\le D_B+\pi r_j.
\tag{8}
\]

Now let \(\nu_j\) be the oriented volume form of \((S^4,h_j)\). The smooth form

\[
\beta_j=p^*\nu_j
\tag{9}
\]

is closed and has comass one: a Riemannian submersion does not increase the volume of any projected four-plane, and equality holds on an oriented horizontal four-plane.

The Gysin sequence of the oriented sphere bundle gives an isomorphism

\[
p^*:H^4(S^4,\mathbf Z)\xrightarrow{\;\sim\;}
H^4(\mathbf{CP}^3,\mathbf Z),
\tag{10}
\]

because the neighboring groups in the relevant segment are \(H^1(S^4,\mathbf Z)=H^2(S^4,\mathbf Z)=0\). If \(u\) generates \(H^4(S^4,\mathbf Z)\) with \(\langle u,[S^4]\rangle=1\), then

\[
[\beta_j]=A_jp^*u.
\tag{11}
\]

For a generator \(z\) of \(H_4(\mathbf{CP}^3,\mathbf Z)\), fix its sign so that \(\langle p^*u,z\rangle=1\). Every integral four-cycle with nonzero real class represents \(mz\) for some nonzero integer \(m\). The comass estimate gives

\[
\operatorname{Mass}_{g_j}(Z)
\ge\left|\int_Z\beta_j\right|
=|m|A_j\ge A_j.
\tag{12}
\]

The same inequality for cycles representing multiples of \(z\), followed by division by the multiplicity and passage to the stable norm, gives \(\operatorname{stsys}_4(g_j)\ge A_j\). This proves (4), and \(V=1/6\) gives (1). ∎

## The missing Ricci condition is substantive

The construction has an explicit failure of local noncollapse. Let \(q_j\) lie in a retained round base region, and choose a fixed radius \(\rho>0\) so that \(B_{h_j}(q_j,\rho)\) stays in that region. For any \(x_j\in p^{-1}(q_j)\), the submersion is distance nonincreasing and therefore

\[
B_{g_j}(x_j,\rho)
\subset p^{-1}\bigl(B_{h_j}(q_j,\rho)\bigr).
\]

Writing \(C_\rho\) for the fixed round four-ball volume, fiber integration gives

\[
\operatorname{Vol}_{g_j}B(x_j,\rho)
\le \frac{V}{A_j}C_\rho\longrightarrow0.
\tag{13}
\]

This is incompatible with any uniform Ricci lower bound together with (7) and (8), by Bishop–Gromov comparison. In particular, the example cannot be promoted to a Ricci-flat or Ricci-nonnegative counterexample. It only excludes an argument that discards the curvature-derived control of local geometry and retains volume, diameter, and rank-one topology.

## Why a width estimate does not yet select the required class

For integral cycles with the flat topology, path components of the cycle space are labeled by homology:

\[
\pi_0\bigl(\mathcal Z_4(X;\mathbf Z)\bigr)
\simeq H_4(X;\mathbf Z).
\tag{14}
\]

Thus a connected min–max family based at the zero cycle consists entirely of nullhomologous four-cycles. A nontrivial family may detect higher homology through Almgren's isomorphism without any individual member representing a nonzero class in \(H_4\). An upper bound for such a family's maximum mass therefore does not bound the quantity in (2).

The following source distinctions matter for this application:

| Source | Available statement | Limitation here |
| --- | --- | --- |
| [Glynn-Adey–Liokumovich, *Width, Ricci curvature, and minimal hypersurfaces*, Corollary 1.4 and Theorem 7.1](https://arxiv.org/pdf/1408.3656) | Under \(\operatorname{Ric}\ge0\), \(W_p(M^n)\le C(n)p^{1/n}\operatorname{Vol}(M)^{(n-1)/n}\). | The cycles have dimension \(n-1\), hence five in real dimension six. The index \(p\) counts parameters. Definition 2.4 uses the component of the zero cycle. |
| [Nabutovsky–Rotman–Sabourau, *Sweepouts of closed Riemannian manifolds*, Theorems 1.17 and 8.3](https://arxiv.org/pdf/2007.14954) | Higher-dimensional homology waist is bounded using compositions of filling functions \(FH_1,\ldots,FH_{p-1}\). | Four-dimensional waist requires filling control through \(FH_3\). Those hypotheses are not supplied by the proposed six-dimensional Ricci-flat assumptions. Definition 1.16 ranges over all cycles, so a filling function becomes infinite once its argument includes a nonbounding cycle. |
| [Wu–Zhu, *An upper bound for the smallest area of a minimal surface in manifolds of dimension four*, Theorems 1.1 and 1.6](https://arxiv.org/pdf/1702.07034) | A first filling-function estimate and a bounded-area stationary two-varifold, for closed real four-manifolds with \(H_1(M;\mathbf Z)=0\), \(|\operatorname{Ric}|\le3\), volume bounded below, and diameter bounded above. | The ambient dimension is four. A stationary varifold also need not define a nonzero integral homology class. |
| [Tsiamis, *Sharp systolic inequalities for Kähler manifolds*, Theorem 1.8](https://arxiv.org/html/2605.20178v1#S1) | Bounds for volume and higher stable systolic products under positive total scalar curvature, with additional nef-cone hypotheses. | Ricci-flat Kähler metrics have zero total scalar curvature, so the displayed inverse-scalar-curvature bound provides no finite estimate. |

The filling-function observation is not an assertion that every argument occurring in those composed bounds necessarily reaches the first nonbounding cycle. The point is that the needed finite filling estimates have not been established under the present assumptions. The width discussion likewise does not assert that no useful four-cycle theorem exists; it identifies why these specific sources do not establish one.

## Remaining target

For the normalized rank-one Calabi–Yau sequence, the missing assertion is still

\[
\operatorname{stsys}_4(X,g)\le C(D)
\qquad\text{when }\operatorname{Ric}(g)=0,
\quad\operatorname{diam}(g)\le D.
\tag{15}
\]

A bounded-mass integral representative in a nonzero fourth-homology class would be a stronger sufficient conclusion. The explicit construction above shows why a proof of (15) must retain substantive geometric input. Neither the fixed-topology example nor the checked width results settle (15).
