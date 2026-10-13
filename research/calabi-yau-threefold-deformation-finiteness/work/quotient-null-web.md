# A finite common-null web must have one branch

Date: 2026-10-13. Status: derived local-to-global criterion with a complete elementary proof. Its analytic-web and full-support hypotheses are not established for the residual Green collection. The final residual contradiction also uses the residue-theorem input already isolated in the foliation-obstruction note.

A finite holomorphic web cannot provide an intermediate alternative between the measured common-null disks and one coherent foliation: if every branch is null for the bounded relative-interior current, then the web has degree one. Two distinct holomorphic null directions would force the square of that current to vanish. The qualification is that nullness must hold throughout the branch flowboxes. An analytic closure of measured tangent support does not by itself give that extension, even when the measured support is analytically dense.

## Setting

Use the residual setting of [quotient-null-foliation.md](quotient-null-foliation.md) and [quotient-null-lamination.md](quotient-null-lamination.md). In particular, \(X\) is a smooth projective threefold, and a finite positive sum of Hölder Green currents gives a positive closed \((1,1)\)-current \(P\) with
\[
[P]\in\operatorname{relint}K,\qquad P^2\ne0,\qquad P^3=0.
\tag{1}
\]
We may and do choose the sum to include positive multiples of the two currents \(T_+,T_-\) belonging to a fixed hyperbolic automorphism. Indeed, adding those two nef classes to an already chosen relative-interior class preserves relative interior. Thus
\[
P=aT_++bT_-+P',\qquad a,b>0,\qquad P'\ge0,
\tag{2}
\]
where all summands have locally bounded potentials. Let
\[
R=T_+\wedge T_-,\qquad [R]=\kappa c_2(X),\qquad \kappa>0.
\tag{3}
\]
The square \(P^2\) and its trace measure do not charge proper analytic subsets, by the bounded-potential Bedford–Taylor property already used in the preceding notes.

A reduced finite holomorphic web of lines means here a closed analytic subset
\[
Z\subset\mathbb P(T_X)
\]
whose components dominate \(X\) and whose projection is generically finite of degree \(m\). On the complement \(X^\circ\) of a proper analytic subset, it is a finite unramified covering, and locally it consists of \(m\) distinct holomorphic line subbundles of \(T_X\). Every such line subbundle is integrable. We say that a branch is \(P\)-null if every local leaf disk has harmonic restriction of a local bounded psh potential for \(P\). This definition is independent of the chosen potential. In the residual setting the potentials are continuous.

## Local rank obstruction

**Lemma.** Let \(P\) be a positive closed \((1,1)\)-current with locally bounded potentials on a complex threefold. If two distinct nonsingular holomorphic line fields are \(P\)-null on an open set \(U\), then \(P^2=0\) on \(U\).

**Proof.** First consider one such line field and take holomorphic flowbox coordinates with generator \(\partial/\partial z_1\). Harmonicity on every leaf implies that the \(1\bar1\) coefficient of \(P\) is zero as a distribution. Positivity of the Hermitian matrix of measure coefficients then makes every \(1\bar j\) and \(j\bar1\) coefficient zero: this follows from the Cauchy–Schwarz inequality for positive matrix-valued measures. Closedness consequently makes all remaining coefficients independent of \(z_1\) and \(\bar z_1\). Hence
\[
P=p^*S,\qquad p(z_1,z_2,z_3)=(z_2,z_3),
\tag{4}
\]
for a positive closed current \(S\) on the transverse surface. It has locally bounded potentials, obtained by restricting a bounded potential for \(P\) to a transverse section. This is also the standard flowbox pullback argument used in [quotient-null-numerical-foliation.md](quotient-null-numerical-foliation.md#rank-bound-from-the-bounded-metric).

Let \(w\) generate the second line field. Nullness and positivity similarly give \(\iota_wP=0\). Since \(w\) is independent of \(\partial/\partial z_1\), its projection to the transverse surface is nonzero near the point under consideration. Fixing the leaf coordinate \(z_1=t_0\) supplies a nonvanishing holomorphic transverse vector field \(w_{t_0}\) annihilating \(S\). To justify the fixed-coordinate operation, write the contraction identity using (4): the coefficients of \(S\) are independent of \(z_1\), whereas the coefficients of \(w\) vary holomorphically. Their pairing with any transverse test form depends continuously on \(z_1\), and vanishes distributionally in that parameter; it therefore vanishes for every \(t_0\).

Applying the first flowbox argument to \(w_{t_0}\), the current \(S\) is pulled back from a current on a one-dimensional transverse disk. Consequently \(P\) is locally a holomorphic pullback of a \((1,1)\)-current on a curve. Its Bedford–Taylor square is zero. Equivalently, regularize a bounded one-variable psh potential and observe that every smooth approximating form has square zero. This proves the assertion at every point of \(U\). \(\square\)

The argument does not assume that the span of the two given line fields is involutive. If their brackets enlarge the span, closedness only adds further null directions.

## Web collapse

**Theorem.** Suppose \(P^2\ne0\), \(P\) has locally bounded potentials, and \(Z\) is a reduced finite holomorphic web all of whose regular branches are \(P\)-null. Then \(Z\to X\) has generic degree one. Its unique direction defines a saturated rank-one coherent foliation on \(X\).

**Proof.** If the degree were at least two, every point of \(X^\circ\) would have two distinct local holomorphic null directions. The lemma would give \(P^2=0\) there. Thus \(P^2\) would be supported on \(X\setminus X^\circ\), a proper analytic subset. The bounded-potential product charges no such subset, so \(P^2=0\) on \(X\), a contradiction.

For degree one, the closed analytic graph \(Z\) determines a meromorphic section of \(\mathbb P(T_X)\). Its direction extends by saturation to a rank-one coherent subsheaf of \(T_X\). Rank-one distributions are involutive on their regular locus; saturation extends the bracket condition across the singular set. This gives the asserted coherent foliation. \(\square\)

**Residual consequence.** If the web \(Z\) is also preserved by the actual group \(\Gamma\), the resulting foliation \(\mathcal F\) is \(\Gamma\)-invariant. By (2), its \(P\)-nullness implies separate nullness for \(T_+\) and \(T_-\): the restrictions of all three positive summands to each leaf disk are positive, and their sum is zero. The flowbox pullback argument then makes
\[
R=T_+\wedge T_-
\]
a directed curve current for \(\mathcal F\). The general residue bridge in [quotient-null-foliation-obstruction.md](quotient-null-foliation-obstruction.md#stronger-bridge-through-the-segre-class) excludes precisely such an invariant foliation, on the McQuillan preprint-theorem input stated there.

This consequence does not require identifying the resulting foliation with Eckl's maximal numerical foliation or checking all of Eckl's almost-positive test currents. If the resulting foliation is regular or has only isolated nondegenerate singularities, the published elementary residue calculation in the same note already gives the contradiction without that stronger preprint input.

## A sufficient full-support test

The branchwise nullness required above can be checked from measured plaques if their transverse support is full. Continuity of the potential is essential to this elementary formulation.

**Lemma.** Let \(p:U\simeq\Delta\times B\to B\) be a holomorphic flowbox, \(u\) a continuous psh function on \(U\), and \(\mu\) a positive transverse measure with \(\operatorname{supp}\mu=B\). If \(u|_{\Delta\times\{t\}}\) is harmonic for \(\mu\)-almost every \(t\), then it is harmonic for every \(t\in B\).

**Proof.** For any smooth compactly supported test function \(\chi\) on a smaller leaf disk, the distributional pairing
\[
t\longmapsto
\int_\Delta u(z,t)\,dd^c\chi(z)
\tag{5}
\]
is continuous. It vanishes almost everywhere for \(\mu\). A continuous function vanishing almost everywhere for a measure of full support vanishes everywhere. Apply this to every test function, or first to a countable dense family. \(\square\)

Thus one sufficient new geometric statement would be the following: the common-null plaque family admits a finite analytic web extension such that, in every local sheet, its measured plaques are dense in the full transverse parameter space. The lemma converts the existing almost-everywhere harmonicity into the branchwise hypothesis of the theorem. Local decompositions of a lifted directed current into branch currents with full transverse support would suffice as well.

This test asks for the actual topological support in each sheet. Replacing it by analytic or Zariski density is invalid.

## Why analytic closure alone is insufficient

There is an elementary local example even with a smooth curve current. Take
\[
U=\Delta_{1/2}\times\Delta\times\Delta,
\qquad
u(z)=\max\{|z_1|^2+|z_2|^2-1/2,0\},
\qquad P=dd^cu.
\tag{6}
\]
Let \(p:U\to\Delta\times\Delta\) project to \((z_2,z_3)\), and let \(\mu\) be a nonzero smooth nonnegative top-degree measure supported in \(\{|z_2|<1/4\}\) and positive on a nonempty open set. The smooth positive closed curve current
\[
S=p^*\mu
\tag{7}
\]
is an integral of the leaf disks of \(\partial/\partial z_1\). On every plaque in its support, \(u=0\), since
\[
|z_1|^2+|z_2|^2<1/4+1/16<1/2.
\]
In particular \(P\wedge S=0\).

The tangent support of \(S\) contains an open subset of the graph of the holomorphic line field \(\partial/\partial z_1\). Its smallest closed analytic envelope in \(\mathbb P(T_U)\) is therefore that entire graph, a degree-one holomorphic web. Nevertheless, on the open set \(\{|z_2|^2>1/2\}\),
\[
u=|z_1|^2+|z_2|^2-1/2,
\]
whose restriction to the same line field is strictly subharmonic. The analytic web extension is not \(P\)-null. Also \(P^2\ne0\) on this latter open set.

This example is local and does not satisfy the full residual dynamical or cohomological assumptions. Its role is to isolate the failed implication: analytic closure of a measured null family, even when that closure already has degree one and the current has smooth trace, does not propagate nullness beyond the measured transverse support. Consequently the existing woven Green-current construction still needs a support or continuation theorem before the web-collapse criterion can be applied.
