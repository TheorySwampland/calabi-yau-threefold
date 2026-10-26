# Canonical place and torus action on a singular K3 link

Date: 2026-10-27. Status: derived structural theorem, pending mathematical review. The construction below supplies an equivariant canonical model dominating the divisorial data of an arbitrary canonical plt K3 link. It does not prove boundedness of singular links or of their smoothings.

## Setting

Let \(V\) be a normal projective complex threefold, and let \(D_0,D_\infty\) be disjoint prime divisors. Assume that

\[
(V,D_0+D_\infty)\text{ is canonical and plt},
\qquad
K_V+D_0+D_\infty\sim0,
\tag{1}
\]

that the two boundaries are \(\mathbb Q\)-Cartier Du Val K3 surfaces, and that their differents vanish. Here “canonical” concerns exceptional divisors; the two coefficient-one boundary divisors have ordinary discrepancy \(-1\).

These hypotheses hold for the internal components in the actual index-one dlt chain considered in [dlt-k3-chain-reflexive-cap.md](dlt-k3-chain-reflexive-cap.md). The disconnected-boundary reduction gives a common smooth minimal K3 surface \(S\), a birational ruling

\[
\mathbb C(V)=\mathbb C(S)(t),
\]

and the two boundary valuations are \(t=0\) and \(t=\infty\). The boundary identifications lift to the minimal resolutions of \(D_0\) and \(D_\infty\). This is the existing application of [Filipazzi–Svaldi, Theorem 1.1 and the standard-link discussion](https://arxiv.org/html/2010.08018v3).

For a divisor \(F\) exceptional over a pair \((X,B)\), write \(a(F;X,B)\) for its ordinary discrepancy. A canonical place in this note means \(a(F;X,B)=0\), equivalently log discrepancy one.

## Structural theorem

Choose any split projective-line bundle \(P\to S\), with its two standard sections \(B_0,B_\infty\), and identify its generic fiber with the ruling above. Then the following statements hold.

* The pairs \((P,B_0+B_\infty)\) and \((V,D_0+D_\infty)\) are log crepant birational.
* Every prime divisor on \(V\) that is exceptional over \(P\) has center a prime curve in one of \(B_0,B_\infty\). At the generic point of that curve, its valuation has weights \((a,1)\), with \(a\ge1\), in a boundary-normal parameter and a parameter cutting out the curve inside the boundary. No such divisor has point center on \(P\).
* There is a projective normal Gorenstein canonical threefold \(Y\), obtained from \(P\) by finitely many ordinary blowups of prime curves in the current strict transforms of the boundary sections, such that \(Y\) is smooth near both boundary sections and \(Y\dashrightarrow V\) is a birational contraction. In particular, every prime divisor of \(V\) appears on \(Y\).
* The fiberwise \(\mathbb G_m\)-action on \(P\) lifts to \(Y\) and descends to a regular algebraic action on \(V\). It fixes both \(D_i\) pointwise and has generic normal weights \(+1,-1\).

The phrase “birational contraction” allows small indeterminacy: the inverse map extracts no prime divisors. It does not assert that \(Y\dashrightarrow V\) is a morphism or that its small steps have controlled topology.

## Log-crepant comparison

Choose a rational three-form \(\eta\) on \(V\) with

\[
\operatorname{div}_V(\eta)=-D_0-D_\infty.
\]

Let \(\beta\) be a nonzero holomorphic two-form on \(S\). On the generic ruling, a logarithmic form with exactly the two boundary poles is of the form

\[
\eta=h\,\beta\wedge\frac{dt}{t},
\qquad h\in\mathbb C(S)^*.
\]

Its residue on \(D_0\) extends to a nowhere-zero two-form on its minimal K3 resolution. Therefore \(h\) is constant. Rescale \(\beta\) to make \(h=1\).

The same form on any split bundle \(P\) has divisor \(-B_0-B_\infty\). Indeed, multiplying a local fiber coordinate by a base transition function does not alter \(\beta\wedge dt/t\). Thus, using canonical divisors defined by this same rational form,

\[
K_P+B_0+B_\infty=0,
\qquad
K_V+D_0+D_\infty=0
\tag{2}
\]

as actual divisors. Their pullbacks to a common resolution agree. This proves log crepancy directly and does not require a claim that an arbitrary split bundle is isomorphic to the standard link.

If a prime divisor \(F\) on \(V\) is exceptional over \(P\), it is not one of the two boundaries. Consequently (2) gives

\[
a(F;P,B_0+B_\infty)=a(F;V,D_0+D_\infty)=0.
\tag{3}
\]

## Canonical valuation

For the smooth pair \((P,B_0+B_\infty)\), the two boundary components are disjoint. At a center of codimension \(c\) contained in one boundary, the minimal log discrepancy is \(c-1\); outside the boundary it is \(c\). An exceptional canonical place therefore has a codimension-two center inside a boundary. In particular, a point on a boundary has minimal log discrepancy two, so it cannot be the center in (3).

Let \(C\subset B_0\) be that prime curve. At its generic point, use regular parameters \((u,c)\), where \(u=0\) defines \(B_0\) and \(c=0\) cuts out \(C\) on \(B_0\). The valuation problem is two-dimensional over \(\mathbb C(C)\).

Blowing up the intersection \(u=c=0\) gives a canonical place. After that blowup, the only point at which another discrepancy-zero blowup can occur is the intersection of the new exceptional curve with the strict transform of \(u=0\). Blowing up a point outside that strict boundary gives positive discrepancy, which cannot subsequently decrease to zero. Repeating the boundary intersection produces exactly

\[
v_{C,a}(u)=a,
\qquad
v_{C,a}(c)=1,
\qquad a=1,2,\ldots.
\tag{4}
\]

Equivalently, for a primitive monomial valuation with weights \((a,b)\),

\[
a(v;P,B_0+B_\infty)=(a+b-1)-a=b-1.
\]

The preceding blowup argument shows that equality zero yields precisely the chain (4), not additional nonmonomial valuations. The valuation is intrinsic: changing lifts of the parameter \(c\) does not change this successive-boundary-intersection construction. The same description holds at \(B_\infty\).

This classifies exceptional canonical places over the smooth ruled model. A divisor exceptional over both \(P\) and \(V\) may have point center on the singular target \(V\), while its center on \(P\) is one of these boundary curves. A canonical place over \(V\) may also already be a prime divisor on \(P\). It would be incorrect to exclude point-centered crepant extractions over \(V\) itself.

## Canonical model by boundary blowup

Only finitely many prime divisors of \(V\) are exceptional over \(P\). For every boundary curve occurring in their description (4), take the largest required integer \(a\). Blow up that curve in the boundary successively up to that integer. It is harmless for this construction to retain intermediate canonical places not appearing on \(V\).

A prime curve \(C\) on a smooth K3 surface can be singular. The blowup construction still has the claimed properties. Locally near the boundary, the ambient threefold is smooth with coordinates \((s,t,u)\), the boundary is \(u=0\), and \(C\) is defined by

\[
u=g(s,t)=0,
\]

where \(g=0\) is a reduced integral curve germ. The blowup of the complete-intersection ideal \((u,g)\) has charts

\[
u=g(s,t)w,
\qquad
g(s,t)=uv.
\tag{5}
\]

The first chart is smooth, contains the entire strict boundary locally, and identifies that boundary with \(u/g=w=0\) over the original surface. The second chart is a normal Gorenstein hypersurface. Its singular locus has codimension at least two, since \(g\) is reduced; the hypersurface is Cohen–Macaulay. The exceptional divisor is irreducible over \(C\), with no additional prime divisor over a point of \(C\).

Writing \(p\) for this blowup and \(E\) for its exceptional divisor, the complete-intersection blowup formula and the boundary transform give

\[
K_{Y'}=p^*K_Y+E,
\qquad
B'_0=p^*B_0-E.
\tag{6}
\]

Thus the blowup is log crepant. The pair remains canonical and plt, and the underlying variety remains canonical: every discrepancy of the variety is the corresponding pair discrepancy plus a nonnegative boundary order. Its canonical divisor is Cartier by (6). The unchanged second boundary stays disjoint. The smooth chart in (5) permits the next blowup without encountering an ambient singularity on the boundary.

The construction works for intersecting curves as well: every strict boundary remains the original smooth surface, and every new blowup has its center inside its smooth neighborhood. All centers are invariant under the fiber-scaling action because that action fixes the boundary pointwise. Hence the resulting \(Y\) is equivariant, normal, projective, Gorenstein canonical, and smooth near both boundaries.

By construction all prime divisors of \(V\) occur on \(Y\): those already present on \(P\) survive as strict transforms, and the others were extracted. Therefore \(Y\dashrightarrow V\) is a birational contraction. It is log crepant by (2) and (6).

For bookkeeping, if \(A_0,A_\infty\) are the sums of the boundary curves counted with the numbers of blowups, then

\[
N_{B_0/Y}=N_{B_0/P}(-A_0),
\qquad
N_{B_\infty/Y}=N_{B_\infty/P}(-A_\infty),
\]

and therefore

\[
N_{B_0/Y}\otimes N_{B_\infty/Y}
=\mathcal O_S(-A_0-A_\infty).
\tag{7}
\]

Equation (7) concerns the constructed model \(Y\). A later contraction can change its boundary normals, so \(A_0+A_\infty\) has not been identified with the actual defect of \(V\).

## Descent of the action

Apply [Moraga, Lemma 2.17](https://arxiv.org/html/2405.18516#S2.SS5), with base a point, to the equivariant lc pair \((Y,B_0+B_\infty)\) and its birational contraction to the plt pair \((V,D_0+D_\infty)\). The lemma descends the torus action to \(V\). The action on the function field is the original scaling of \(t\), so it is effective, fixes both boundaries, and has the stated generic normal weights.

Moraga's Lemma 2.18 also makes every exceptional canonical place of the target pair invariant. The constructive classification above is more specific about the centers and weights when viewed on the smooth ruled model. Neither assertion supplies a singular Białynicki–Birula line-bundle description of an entire boundary neighborhood.

## Remaining numerical and topological gap

The theorem replaces arbitrary divisorial extractions by explicit data: prime curves on one smooth K3 surface, an end label, and a positive integer weight. Two further controls are needed before this becomes a boundedness argument.

First, the data must be bounded by the **actual** two-boundary normal defect. Choosing an arbitrary split bundle can introduce unnecessary elementary transformations, and the construction deliberately retains intermediate valuations. An effective defect on \(Y\) alone does not show that those operations consume the final cap budget. A useful next step would choose the ruled model in accordance with the actual boundary normal and compare the two canonical contractions on the boundary resolutions.

The most delicate part of that comparison is supported on the exceptional ADE curves of

\[
S\longrightarrow D_0,
\qquad
S\longrightarrow D_\infty.
\]

A polarization pulled back from a singular boundary has degree zero on its exceptional curves. For such a curve \(R\),

\[
H\cdot(aR)=0\quad\text{for every }a\ge1.
\]

Thus a bounded positive degree budget does not bound these coefficients. The bounded rank of the ADE configurations also does not bound their multiplicities. This is a failure of that numerical argument, not a construction of links with arbitrarily large admissible weights. Additional constraints from the actual two-boundary canonical contraction, the reflexive normal modules, or their root-lattice matching are still required.

Second, bounded divisorial data does not itself control the singular birational contraction \(Y\dashrightarrow V\). Small exceptional curves introduce no prime divisors and hence are absent from the list (4). Smooth projective \(K\)-equivalent models have the cohomological comparison used in [link-conic-bound.md](link-conic-bound.md), but that result does not bound all singular small models or the vanishing-cycle contribution of their smoothings. Log crepancy in (2) is also weaker than equality of the ordinary canonical pullbacks when the boundary pullbacks change.

Accordingly, the established conclusion is a canonical-place classification and a regular torus action for the full singular internal-link class. The ADE coefficient bound and the topology of singular small models remain open in this route; no singular-link Hodge bound or general Calabi–Yau Hodge bound follows from this note.
