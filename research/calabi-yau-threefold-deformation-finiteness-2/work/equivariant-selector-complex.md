# A polarization graph for an equivariant selector

Date: 2026-10-28. Status: exploratory deduction with an explicit sufficient condition and an actual obstruction to automatic weak systolicity. No unconditional equivariant selector is produced.

## Result

The bounded numerical orbit theorem in [integral boundary selection](integral-boundary-selection.md) allows a precise combinatorial formulation of the missing equivariant step.

For positive integers \(\kappa,C\), let \(\mathcal V_\kappa(X)\) be the integral ample numerical classes \(L\) on \(X\in\mathcal C\) with \(L^3\le\kappa\). Define a graph \(\mathscr G_{\kappa,C}(X)\) on this vertex set by

\[
L\sim M\quad\Longleftrightarrow\quad
L\ne M\text{ and }(L+M)^3\le C.
\tag{1}
\]

Let \(\mathscr F_{\kappa,C}(X)\) be its flag completion: a finite collection is a simplex when all distinct pairs are adjacent.

The following statements are proved below.

* For fixed \(\kappa,C\), the graph has uniformly bounded degree, finitely many orbits under the actual automorphism group, and finite simplex stabilizers. Its flag completion has uniformly bounded dimension and finitely many simplex orbits.
* A finite group preserving a clique fixes its integral ample sum. That sum has cube bounded by a function of \(\kappa,C\), independently of the group order.
* For fixed \(X\) and a nonempty \(\mathcal V_\kappa(X)\), the graph is connected for some finite \(C\) if and only if the numerical image of \(\operatorname{Aut}(X)\) is finitely generated.
* A finite invariant dismantlable induced subgraph supplies the needed invariant clique. An equivariant rule giving finite dismantlable hulls would therefore provide a bounded equivariant selector.
* The flag completion is not automatically weakly systolic: an actual Enriques CY example gives an induced four-cycle in \(\mathscr G_{6,C}\) for \(240\le C<432\).

The uniform finite-degree and clique-volume bounds are consequences of positivity and bounded polarized topology. They do not supply dismantlable hulls or connectivity.

## Local finiteness and uniform degree

Fix a vertex \(A\), and put \(a=A^3\). Every neighbor \(L\) satisfies

\[
0<A^2L\le C/3,
\qquad AL^2\ge0.
\tag{2}
\]

Indeed, all terms in the expansion of \((A+L)^3\) are nonnegative. Write

\[
u=A^2L,\qquad L=\frac uaA+w,\qquad A^2w=0.
\tag{3}
\]

The Hodge index theorem makes \(-Aw^2\) positive definite on \(A^2w=0\), and (2) yields

\[
0<u\le C/3,
\qquad -Aw^2\le\frac{u^2}{a}.
\tag{4}
\]

This is a bounded ellipsoid segment, so it contains finitely many integral numerical classes. Thus the graph is locally finite.

The bound is uniform over \(X\) and \(A\). Polarized strict CY threefolds with \(A^3\le\kappa\) lie in finitely many smooth polarized families, as used in the [uniform orbit proof](integral-boundary-selection.md#uniform-orbit-count). The integral second-cohomology lattice, cup-product cubic, and marked class \(A\) have finitely many types up to isomorphism. On each type, (4) contains a finite number of lattice points. Consequently there is a finite integer

\[
R(\kappa,C)
\tag{5}
\]

bounding the size of every closed graph neighborhood. It also bounds every clique size.

The action has finitely many vertex orbits by the bounded ample orbit theorem. Finite neighborhoods then imply finitely many edge orbits and finitely many clique orbits. A clique stabilizer fixes the sum of its vertices, an integral ample class. Such a polarized automorphism group is finite on a strict CY threefold. The same conclusion for the numerical image follows directly from the positive-definite form constructed in the [arithmetic return argument](integral-boundary-selection.md#arithmetic-return-forces-geometric-symmetry).

## A pairwise bound controls a clique sum

Let \(\sigma=\{L_1,\ldots,L_r\}\) be a clique, choose \(A=L_1\), and set \(T=\sum_iL_i\). Then

\[
A^2T\le a+(r-1)C/3.
\tag{6}
\]

For ample \(A\) and nef \(T\), the Khovanskii–Teissier inequalities give

\[
(A^2T)^2\ge A^3(AT^2),\qquad
(AT^2)^2\ge(A^2T)T^3.
\]

Combining them yields

\[
T^3\le\frac{(A^2T)^3}{(A^3)^2}
\le\frac{\bigl(a+(r-1)C/3\bigr)^3}{a^2}.
\tag{7}
\]

Since \(1\le a\le\kappa\) and \(r\le R(\kappa,C)\), one may use the uniform bound

\[
T^3\le
D(\kappa,C):=
\left\lceil\bigl(\kappa+(R(\kappa,C)-1)C/3\bigr)^3\right\rceil.
\tag{8}
\]

If a finite group \(G\le\operatorname{Aut}(X)\) preserves \(\sigma\) setwise, it fixes the numerical class \(T\). This gives an invariant integral ample class of bounded cube without inserting \(|G|\) into (8).

This is a statement about numerical invariance. To obtain an actually linearized line bundle, choose a line-bundle lift \(\mathcal L\) of \(T\) and take \(\bigotimes_{g\in G}g^*\mathcal L\). Its permutation linearization is canonical, and its numerical class is \(|G|T\). The extra cube factor is \(|G|^3\); bounding the group order is a separate input.

The use of a flag completion is deliberate. Pairwise bounds do not say that the sum of a clique already has cube at most the edge threshold \(C\). Formula (8) supplies the controlled enlargement needed to use a fixed-clique theorem.

## Connectivity has an exact group-theoretic content

Write \(\Gamma_X\) for the numerical image of \(\operatorname{Aut}(X)\), and assume \(\mathcal V_\kappa(X)\ne\varnothing\).

**Proposition.** There exists a finite \(C\) such that \(\mathscr G_{\kappa,C}(X)\) is connected if and only if \(\Gamma_X\) is finitely generated.

**Proof.** If the graph is connected, its local finiteness and finite vertex-orbit set imply a finite edge-orbit set. Vertex stabilizers are finite. Choose a finite connected subgraph containing representatives of every edge orbit. Translates of this subgraph cover the graph. Only finitely many translates meet it, because it is finite and vertex stabilizers are finite. Following an edge path between it and any of its translates expresses the translating element as a product of those finitely many overlap elements. Thus \(\Gamma_X\) is finitely generated.

Conversely, choose a finite symmetric generating set \(S\) for \(\Gamma_X\), a vertex \(A\), and finitely many vertex-orbit representatives \(L_1,\ldots,L_t\), with \(L_1=A\). Choose \(C\) at least all the finitely many numbers

\[
(A+sA)^3\quad(s\in S),\qquad
(A+L_i)^3\quad(1\le i\le t).
\tag{9}
\]

Repeated vertices need no edge. Translates of the first collection connect the orbit \(\Gamma_XA\), and translates of the second connect every other vertex to that orbit. The graph is connected. \(\square\)

The threshold in (9) depends on the chosen generators and their mixed intersections. The finite orbit count provides neither those generators nor a uniform bound on their displacement. Even connectivity at one finite threshold is therefore an additional conclusion, not an automatic consequence of the preceding boundedness theorem.

## A sufficient dismantling condition

For a finite graph, a vertex \(v\) is dominated by a distinct vertex \(w\) if its closed neighborhood is contained in the closed neighborhood of \(w\). The graph is dismantlable if successive removal of dominated vertices reduces it to one vertex.

The fixed-clique input is [Hensel–Osajda–Przytycki, *Realisation and dismantlability*, Geometry & Topology 18 (2014), Theorem 2.4](https://msp.org/gt/2014/18-4/gt-v18-n4-p05-p.pdf), which states and proves the needed special case of Polat's theorem: a finite dismantlable graph contains a clique invariant under all its automorphisms.

**Conditional selector theorem.** Suppose a finite group \(G\le\operatorname{Aut}(X)\) preserves a nonempty finite induced subgraph of \(\mathscr G_{\kappa,C}(X)\) that is dismantlable. Then \(G\) fixes an integral ample numerical class of cube at most \(D(\kappa,C)\).

The proof applies the fixed-clique theorem to that invariant subgraph and then uses (8). The number of vertices in the dismantlable subgraph need not be bounded: the selected clique is bounded by the uniform local degree.

A structural way to meet the hypothesis would be an equivariant finite-hull rule. Such a rule would assign to every finite vertex set \(S\) a finite set \(\mathcal H(S)\) containing \(S\), with

\[
\mathcal H(\gamma S)=\gamma\mathcal H(S)
\quad(\gamma\in\Gamma_X),
\tag{10}
\]

and with the graph induced on \(\mathcal H(S)\) dismantlable. Taking \(S=G\cdot A\) would supply the theorem's invariant subgraph. Constructing this rule while retaining uniform vertex and edge thresholds is a concrete missing geometric step.

Another sufficient condition is weak systolicity of the locally finite flag complex. [Chepoi–Osajda, *Dismantlability of weakly systolic complexes and applications*, Theorem 6.3](https://pageperso.lis-lab.fr/~victor.chepoi/weakly_systolic_final_4.pdf) gives an invariant simplex for every finite group action on such a complex. The actual example below shows why this condition cannot simply be presumed for (1).

Connectedness alone is insufficient for a fixed clique: a nontrivial rotation of a finite cycle has no invariant clique. General contractibility is also insufficient for finite-group fixed points; Hensel–Osajda–Przytycki explicitly recall finite contractible, even collapsible, complexes with actions lacking a global fixed point. These are obstructions to that proof principle, not examples of CY polarization complexes with such actions.

## Two design obstructions

### One cutoff already fails in Picard rank one

Consider the raw complex whose vertices are all integral ample \(L\) with \(L^3\le C\) and whose simplices satisfy \((\sum_iL_i)^3\le C\). On a Picard-number-one member write the ample lattice as \(\mathbb Z_{>0}H\), with \(h=H^3\). If

\[
N=\left\lfloor(C/h)^{1/3}\right\rfloor\ge2,
\]

the vertex \(NH\) is isolated: adding any other vertex gives cube at least \((N+1)^3h>C\). There is also the distinct vertex \(H\). Hence this one-cutoff complex is disconnected. Separating the vertex threshold \(\kappa\) from the interaction threshold \(C\) avoids this immediate defect, although it does not establish connectivity.

### An actual induced four-cycle

Use the Enriques CY construction from [real nef boundary](real-nef-boundary.md#compact-example-with-minimum-cube-six). Let \(S\) be unnodal, \(f:X\to S\) its elliptic fibration, and \(T\) the nef section class. In \(\operatorname{Num}(S)=U\oplus E_8(-1)\), choose

\[
h^2=2,\quad v_1^2=v_2^2=-4,\quad
hv_1=hv_2=v_1v_2=0.
\tag{11}
\]

Two orthogonal norm-minus-four vectors exist in \(E_8(-1)\), for example using disjoint pairs of orthogonal roots. Choose \(h\) in the positive component and set

\[
A_1=3h+2v_1,\quad A_2=3h+2v_2,\quad
A_3=3h-2v_1,\quad A_4=3h-2v_2,
\qquad L_i=f^*A_i+T.
\tag{12}
\]

Each \(A_i\) is ample with square two, and each \(L_i\) is integral ample with cube six. Adjacent pairs in the displayed cyclic order satisfy \(A_iA_j=18\), whereas the two opposite pairs satisfy \(A_iA_j=34\). Since \(T^2\equiv0\) and \((f^*A)^2T=A^2\),

\[
(L_i+L_j)^3
=6(A_i+A_j)^2
=24+12A_iA_j.
\tag{13}
\]

Thus adjacent pair sums have cube \(240\), and opposite pair sums have cube \(432\). For every \(240\le C<432\), the four vertices form an induced four-cycle in \(\mathscr G_{6,C}(X)\).

Chepoi–Osajda Theorem 3.1(iv) includes absence of induced four-cycles among the equivalent characterizations of weak systolicity. Hence \(\mathscr F_{6,C}(X)\) is not weakly systolic in this range. The obstruction occurs among minimum-cube ample classes on an actual member of \(\mathcal C\).

The vertex \(f^*h+T\), itself of cube six, is adjacent to all four: its pair sum with each \(L_i\) has cube \(96\). Therefore the displayed four-cycle is filled by a cone in the flag complex. It does not disprove contractibility, a suitable dismantlable-hull construction, or the existence of an invariant selector. It specifically disproves automatic weak systolicity for the unmodified threshold graph.

## Remaining construction

The graph already has uniform local bounds, finite orbit sets, and a controlled conversion from an invariant clique to an invariant ample class. What remains is an equivariant hull or another fixed-clique mechanism that preserves bounded intersection thresholds. Proving connectedness alone would supply finite generation of the numerical automorphism group; it would not finish the fixed-point step.

The induced four-cycle suggests retaining the option of controlled auxiliary vertices and dismantlable hulls, instead of demanding weak systolicity of the entire original flag graph. No general construction of those hulls has been obtained here.
