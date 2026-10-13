# Laminarity inside one Green hypersurface family

Date: 2026-10-14. Status: a new derived laminarity theorem in the accepted residual setting. The argument uses quantitative Green approximation to justify saturated restriction and its commutation with a bounded-potential product. It does not use an assertion that arbitrary positive subcurrents of woven currents are woven. Independent review remains pending.

## Result

Let \(U\) be one of the actual orbit Green currents. Let \(P\) be a positive closed \((1,1)\)-current with bounded local potentials in a real nef null class. Use the accepted [quantitative Green graph approximation](quotient-null-transversality.md), [real mixed wovenness](quotient-null-real-woven.md), and [bounded-potential mixed carrier](quotient-null-mixed-carrier.md). They give
\[
U^2=0,\qquad U\wedge P^2=0,
\qquad R:=U\wedge P\text{ is woven}.
\tag{1}
\]

**Theorem.** The mixed curve current \(U\wedge P\) is laminar: it admits a full-trace-mass representation by compatible holomorphic curve plaques. Each plaque is contained in a hypersurface plaque of the laminar Green current \(U\).

For a prescribed countable collection \(P_1,P_2,\ldots\) of such bounded positive null currents, the mixed currents
\[
U\wedge P_1,\ U\wedge P_2,\ldots
\tag{2}
\]
admit one compatible curve family, after discarding zero-measure plaque families. In particular, this applies to any prescribed countable family of canonical currents and their group translates.

The theorem concerns one fixed Green hypersurface family. It does not assert compatibility between every two mixed plaques belonging to different Green currents at points where the corresponding hypersurfaces fail to be transverse. It also does not give a Green hypersurface through almost every point of \(P^2\).

## Compatible Green plaque

All supported hypersurface graph plaques subordinate to the same \(U\) are compatible. Indeed, a proper meeting of two such hypersurfaces would persist on positive-measure parameter neighborhoods. The local bounded-potential geometric intersection would then produce a nonzero positive subcurrent of \(U^2\), contrary to (1). If two connected graph plaques agree on an open piece, the identity theorem gives agreement wherever their graph descriptions overlap.

Fix a relatively compact uniform Green graph box \(B\), and a uniformly laminar current
\[
V=\int [H_a]\,d\nu(a)\le U|_B.
\tag{3}
\]
The hypersurfaces \(H_a\) are pairwise disjoint graphs over one bidisk. Take the supported graph family, with its compact-open topology, and work on a smaller box. For any Borel subset \(E\) of its parameter space, put
\[
A_E=\bigcup_{a\in E}H_a,\qquad f_E=\mathbf1_{A_E}.
\tag{4}
\]
These are Borel sets: the graph parametrization is a continuous injective map from the product of the parameter space and the base bidisk, and its inverse on its image is Borel. The compatibility just proved shows that \(f_E\) is constant along each connected piece of every supported local graph plaque of \(U\) in this box.

## A saturated restriction is closed

**Lemma.** The order-zero current
\[
W_E:=f_EU
\tag{5}
\]
is positive and closed in \(B\). It has locally bounded potentials and the same \(O(r^2)\) graph-defect estimate as \(U\).

**Proof.** The accepted approximation gives local uniformly laminar subcurrents \(U_{r,Q}\le U\), closed in their cells, with
\[
\sum_Q\|U-U_{r,Q}\|_Q\le Cr^2.
\tag{6}
\]
Its constants are uniform under generic grid translation. Use a fixed finite collection of translated grids whose inner cells cover a neighborhood of a given compact subset of \(B\). There is a subordinate smooth partition of unity \(\chi_{r,Q}\), with bounded overlap and
\[
|d\chi_{r,Q}|\le C/r.
\tag{7}
\]
The number of grids is independent of \(r\); hence the sum in (6), now taken over all these grids, is still \(O(r^2)\).

By plaque compatibility, \(f_EU_{r,Q}\) is obtained by selecting entire hypersurface plaques, on each component inside \(B\). It is closed in the relevant cell. For a compactly supported smooth test form \(\psi\) of the degree needed to test \(dW_E\), use \(\sum_Q\chi_{r,Q}=1\) near its support. Local closedness gives
\[
\begin{aligned}
\langle f_EU,d\psi\rangle
&=\sum_Q\langle f_EU,d(\chi_{r,Q}\psi)\rangle\\
&=\sum_Q\langle f_E(U-U_{r,Q}),d(\chi_{r,Q}\psi)\rangle.
\end{aligned}
\tag{8}
\]
The terms containing \(d\chi_{r,Q}\) in the first equality sum to zero. The final expression has absolute value at most
\[
C_\psi(1+r^{-1})\sum_Q\|U-U_{r,Q}\|_Q=O_\psi(r).
\tag{9}
\]
Letting \(r\) tend to zero proves closedness. This proof works for every Borel \(E\), with no regularity of its indicator.

Since \(0\le W_E\le U\) and \(U\) has bounded local potentials, so does \(W_E\): local psh potentials for \(W_E\) and \(U-W_E\) sum, up to a pluriharmonic function, to a bounded potential for \(U\), and local upper bounds for either summand give lower bounds for the other. The selected local graph current \(f_EU_{r,Q}\) is dominated by \(W_E\), and
\[
W_E-f_EU_{r,Q}=f_E(U-U_{r,Q})\ge0.
\tag{10}
\]
It is closed inside the cell and has the mass bound (6). This proves the last assertion. \(\square\)

This is the point at which the quantitative estimate is used. Merely restricting a current to a Borel set would not justify closedness.

## Product commutation

**Lemma.** For every positive closed \((1,1)\)-current \(P\) with locally bounded potentials, without a null-class restriction,
\[
\boxed{\quad (f_EU)\wedge P=f_E(U\wedge P)\quad}
\tag{11}
\]
on the smaller box.

**Proof.** On each graph cell, the bounded-potential restriction formula gives
\[
(f_EU_{r,Q})\wedge P
=f_E(U_{r,Q}\wedge P).
\tag{12}
\]
Apply the one-factor weighted-energy estimate of [mixed-carrier exhaustion](quotient-null-mixed-carrier.md#exhaustion-by-one-hypersurface-family), using the partition from (7). It gives local convergence in trace mass
\[
\sum_Q\chi_{r,Q}U_{r,Q}\wedge P\longrightarrow U\wedge P.
\tag{13}
\]
For clarity, the same estimate works with this finite collection of overlapping grids: Cauchy–Schwarz has only a fixed overlap factor, the total defect remains \(O(r^2)\), and \(|d\chi_{r,Q}|=O(r^{-1})\). The smooth approximation of the local potential in the \(U\wedge\omega\)-weighted Dirichlet norm makes the resulting defect tend to zero. The partition already covers the compact set, so no collar mass is left there.

The preceding lemma permits exactly the same argument for \(W_E\), with its approximants \(f_EU_{r,Q}\). Thus
\[
\sum_Q\chi_{r,Q}(f_EU_{r,Q})\wedge P
\longrightarrow W_E\wedge P
\tag{14}
\]
in trace mass. Multiplication of positive order-zero currents by \(0\le f_E\le1\) is a contraction for this mass convergence. Multiplying (13) by \(f_E\), and using (12) and (14), proves (11). \(\square\)

## Conditional surface current

First take \(E\) to be the entire supported parameter space in (3), and write \(A,W,f\) for the corresponding objects. There is a transverse measure \(\widehat\nu\) such that
\[
W=\int[H_a]\,d\widehat\nu(a),\qquad
\nu\le\widehat\nu.
\tag{15}
\]
Here is a direct justification, including the possible extra mass of \(U\) on those same hypersurfaces. The selected graph approximants show that \(W\) is tangent to the graphs \(H_a\). Disintegrate its trace measure by the unique graph parameter. The preceding closedness lemma applies to every Borel subset of that parameter space. Consequently, testing with a countable dense family of smooth forms shows that almost every conditional current is closed on its hypersurface. A closed positive current of full dimension on a connected complex manifold is a nonnegative constant times its integration current. Absorb that constant into the transverse measure to obtain (15). Finally \(V\le W\), and uniqueness of this disintegration gives \(\nu\le\widehat\nu\).

Write \(P=dd^cp\) locally, with \(p\) bounded and psh, and denote
\[
P_a=dd^c(p|_{H_a}).
\tag{16}
\]
Fubini for a bounded local potential and (15) give
\[
W\wedge P=\int (\iota_a)_*P_a\,d\widehat\nu(a),
\qquad
W\wedge P^2=\int(\iota_a)_*P_a^2\,d\widehat\nu(a).
\tag{17}
\]
All restrictions are defined and locally bounded. Local Chern–Levine–Nirenberg estimates on the uniform graphs supply finite masses on smaller boxes, so these are disintegrations of locally finite currents.

Now use the null assumptions in (1). Every supported graphical woven plaque of \(R=U\wedge P\) which meets a supported \(H_a\) is contained in it as a germ. Otherwise proper curve–hypersurface intersection would persist and give positive mass in
\[
V\wedge R\le U^2\wedge P=0.
\tag{18}
\]
This is the accepted supported-plaque persistence argument. Since each \(H_a\) is an actual graph on the box, analytic continuation makes each connected woven plaque piece either lie in one \(H_a\), or miss \(A\) altogether.

Therefore restricting any fixed graphical woven representation of \(R\) to \(A\) selects entire curve plaques. It gives a woven current \(fR\). Equation (11) identifies that current with \(W\wedge P\). Disintegrate this selected web by its parent hypersurface parameter. Uniqueness of disintegration in (17) shows that
\[
P_a\text{ is woven for }\widehat\nu\text{-almost every }a.
\tag{19}
\]
More explicitly, if the trace mass of \(P_a\) on an inner box is \(m(a)\), the parameter marginal of the web trace is \(m(a)\,d\widehat\nu(a)\). Its conditional web represents \(P_a/m(a)\) when \(m(a)>0\); the zero-mass conditional current is zero. Exhausting by countably many inner boxes gives (19) on each whole graph. This argument avoids an arbitrary-subcurrent heredity assertion for woven currents.

Also \(0\le W\wedge P^2\le U\wedge P^2=0\). The second formula in (17) and positivity yield
\[
P_a^2=0\qquad\text{for }\widehat\nu\text{-almost every }a.
\tag{20}
\]
The surface current \(P_a\) has a bounded local potential. Equations (19)–(20) therefore meet the hypotheses of [de Thélin–Dinh, *Dynamics of automorphisms on compact Kähler manifolds*, Proposition 2.4](https://arxiv.org/html/1009.5796#S2): a woven \((1,1)\)-current with a defined zero self-intersection is laminar. In the present surface case, a proper meeting of two supported conditional curve graphs would persist, contradicting (20). Thus the conclusion applies to the conditional graph representations already obtained, after removing a null family, rather than requiring a new nonmeasurable choice of representation.

Different \(H_a\) are disjoint. Their conditional laminar families consequently combine to make
\[
f(U\wedge P)=W\wedge P
\tag{21}
\]
laminar. In particular (19)–(20) hold for \(\nu\)-almost every hypersurface in the originally selected subcurrent \(V\).

## Exhaustion and common lamination

The mixed-carrier theorem supplies a countable collection of the uniform boxes above whose hypersurface carriers cover \(R\) up to zero trace mass. Indeed their local products \(V\wedge P\) exhaust \(R\), and each is supported on the corresponding \(A\).

Use one fixed countable graphical woven representation of \(R\). The conditional argument makes its curves compatible inside each Green hypersurface carrier, after removing null families. On overlaps the parent Green hypersurfaces coincide whenever they meet. The conditional current is always the same restriction \(P_a\). To compare two selected families near a possible meeting, shrink to a common graph box and restrict to graph-parameter neighborhoods there. Their parent hypersurfaces are compatible, so their union is still a uniform hypersurface family; half the sum of the two corresponding local subcurrents is dominated by \(U\). Apply the saturated-restriction argument to this union. Surface persistence then forbids a proper meeting between the two selected curve families. A countable base of boxes and parameter neighborhoods suffices for all these comparisons. Removing the union of their null exceptional families proves the theorem for \(U\wedge P\).

For the countable statement, choose positive coefficients \(c_j\) so small that
\[
Q=\sum_{j=1}^{\infty}c_jP_j
\tag{22}
\]
has a bounded global potential after fixing a linear smooth cohomological splitting. This is possible by summing the masses and the bounds of normalized potentials with sufficiently small coefficients. Its class remains in the real nef null cone, and all bounded-potential products have the expected convergent positive expansion. In particular,
\[
U\wedge Q=\sum_jc_j(U\wedge P_j).
\tag{23}
\]
Choose as its woven representation the union, with these weights, of fixed woven representations of the summands. The proof above applies to that representation: on each parent Green hypersurface, the conditional sum has bounded potential and square zero, so its supported conditional curve families cannot meet properly. Hence the original mixed currents share one compatible curve family. No general hereditary theorem for subcurrents is needed here either.

For \(P_j=\mathsf P_{g_j^*D}\), canonical equivariance gives
\[
g^*(U\wedge\mathsf P_D)
=g^*U\wedge\mathsf P_{g^*D}.
\tag{24}
\]
Thus pullback transports the resulting mixed laminar current and its almost-everywhere tangent direction to those for the transported Green current. This is a current-level equivariance statement; it does not identify the families belonging to two different Green currents where their hypersurfaces have no transverse meeting.

## Remaining promotion

The new conclusion replaces woven mixed curves by compatible mixed curves inside each fixed Green hypersurface family. It also justifies the actual leafwise restriction \(P_a\), including its woven structure and zero self-intersection, for almost every supported Green hypersurface.

The canonical square \(\mathsf P_D^2\) is woven and its supported curves obey the same incidence rule whenever they meet a supported Green hypersurface. The present proof does not make such meetings occur on a set of full canonical-square trace measure. In particular, equation (11) describes the restriction of \(U\wedge\mathsf P_D\) to a Green carrier; it is not a comparison between \(\mathsf P_D^2\) and \(U\wedge\mathsf P_D\).

Nor does equivariance supply that comparison: it transports the existing mixed carriers and the canonical-square measure simultaneously, without forcing mass onto those carriers. Full canonical-square Green coverage, a second transverse Green hypersurface there, and independence of the normalized canonical square remain unproved.
