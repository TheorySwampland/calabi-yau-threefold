# Prepared polarization repair with two divisors and one Hodge gain

Research date: 2026-10-16. Status: new compact construction, pending independent mathematical review. The construction combines a known bicubic quotient family with an explicitly checked change of toric triangulation. It concerns the repair of a specified ample class; it does not assert anything about a class attaining the minimum movable volume.

Batch-thirty-three update: [the specified polarization refinement](prepared-hyperconifold-polarization-index.md) constructs an actual ample generic Cartier class in this compact family whose repaired class has exact numerical index three. A proper curve detects degree 1/3, and finite preparation does not remove it. The original Cartier choice below and the extraction-count counterexample remain unchanged; the new choice does not settle optimized movable volume.

## Result

There is an actual projective small transition

\[
X\longrightarrow Y\rightsquigarrow Z,
\qquad
(h^{1,1},h^{2,1})(X)=(20,20),
\qquad
(h^{1,1},h^{2,1})(Z)=(18,21),
\tag{1}
\]

in which \(Y\) has exactly three ordinary double points. There is an ample Cartier class on a smooth model birational to \(Z\) whose relative positivity repair has a central fibre \(Y^+\) with one cyclic hyperconifold of order three. Every smooth crepant resolution of \(Y^+\) extracts exactly two prime divisors. Thus this prepared repair has

\[
\delta=\rho(X)-\rho(Z)=2,
\qquad
\gamma=h^{2,1}(Z)-h^{2,1}(X)=1,
\qquad
r=2>\gamma.
\tag{2}
\]

The ample class can be chosen so that \(\mathcal Y^+\) is the **unique** relative nef model of its extension. Consequently, changing the choices in that divisor program cannot reduce \(r\) to one for this specified class.

This disproves the estimate \(r\le\gamma\) for arbitrary specified nef and big classes in the prepared-small setting of [transition-defect-repair-index.md](transition-defect-repair-index.md). It is consistent with the established bound \(r\le\delta\), with equality here.

In the polarization chosen below, the repaired class is already Cartier. Therefore (1)–(2) do not disprove a bound on the integral repair index in terms of \(\gamma\), a bound obtained by choosing a different movable class, or monotonicity of \(\mu_{\mathrm{mov}}\). Nor does one example disprove an estimate \(r\le C\gamma\) for a larger constant or an arbitrary function of \(\gamma\).

## Compact source

Let \(\zeta\) be a primitive cube root of unity. On \(\mathbf P^2\times\mathbf P^2\), with coordinates \(z_0,z_1,z_2\) and \(z_3,z_4,z_5\), take the diagonal action

\[
z_i\longmapsto\zeta^i z_i.
\tag{3}
\]

There are nine fixed points. A general invariant bicubic misses them and its quotient has Hodge numbers \((2,29)\). Setting the coefficient of \(z_i^3z_{3+j}^3\) to zero makes the corresponding fixed point lie on the hypersurface. Resolving such points gives the projective hyperconifold chain

\[
(2,29),\ (4,28),\ (6,27),\ldots,\ (18,21),\ (20,20).
\tag{4}
\]

These facts and the toric realization are given in [Davies, *Hyperconifold Transitions, Mirror Symmetry, and String Theory*, §3.1 and §3.1.2](https://arxiv.org/pdf/1102.1428). Only the first step changes the fundamental group; the two endpoint families used in (1) are simply connected. The construction below uses the last link of (4), but changes its fourfold model before taking the central fibre.

Set eight of the nine distinguished coefficients to zero. Keep the coefficient of \(z_0^3z_3^3\) equal to the curve parameter \(t\). Resolve the eight persistent fixed points in the ambient toric construction. This gives a projective family \(\mathcal Y^+\to\Delta\) whose general member has Hodge numbers \((18,21)\) and whose central member has exactly the remaining order-three hyperconifold. Its projective crepant resolution belongs to the last family \((20,20)\) in (4).

Here and below, coefficients other than these nine are chosen in a nonempty Zariski open set. The extra open conditions used to obtain the nodal model are displayed explicitly below.

## Global lattice and the relevant facet

Use the following six ray generators in \(N=\mathbf Z^4\):

\[
\begin{array}{c|rrrrrr}
 &V_0&V_1&V_2&V_3&V_4&V_5\\\hline
1&1&0&-1&0&1&-1\\
2&0&1&-1&0&-1&1\\
3&0&0&0&1&1&-2\\
4&0&0&0&0&3&-3
\end{array}
\tag{5}
\]

For \(i,j\in\{0,1,2\}\) and \(k\in\{1,2\}\), write \([u]_3\in\{0,1,2\}\) for the residue of \(u\) and put

\[
R_{ij}^{(k)}=
\frac13\left(
\sum_{a\ne i}[(a-i)k]_3V_a+
\sum_{b\ne j}[(b-j)k]_3V_{3+b}
\right).
\tag{6}
\]

These are integral vectors. The ambient reflexive polytope \(Q\) after the eight resolutions is the convex hull of the six vectors in (5) and the sixteen vectors (6) with \((i,j)\ne(0,0)\).

For a completely explicit check of this global description, the invariant bicubic monomials have exponent triples \(A=(A_0,A_1,A_2)\), \(B=(B_0,B_1,B_2)\) satisfying

\[
\sum A_i=\sum B_i=3,
\qquad A_1+2A_2+B_1+2B_2\equiv0\pmod3.
\tag{7}
\]

There are 34 such monomials. Removing the eight distinguished ones leaves 26 lattice points. Their dual coordinates are

\[
m_1=A_0-1,\quad m_2=A_1-1,\quad m_3=B_0-1,
\quad m_4=\frac{B_1-1-m_1+m_2-m_3}{3}.
\tag{8}
\]

The polar inequalities \(\langle m,v\rangle\ge-1\) have precisely the 22 vertices just listed. This also verifies that no additional facet vertex has been omitted when several fixed points are resolved at once.

The remaining fixed point corresponds to the facet

\[
F=Q\cap\{-2x_1+x_2-2x_3+2x_4=1\}.
\tag{9}
\]

Its eight vertices, in the order used throughout the local calculation, are

\[
\begin{array}{c|rrrrrrrr}
 &w_0&w_1&w_2&w_3&w_4&w_5&w_6&w_7\\\hline
1&0&-1&1&-1&-1&0&0&0\\
2&1&-1&-1&1&1&-1&-1&1\\
3&0&0&1&-2&-1&1&0&-1\\
4&0&0&3&-3&-2&2&1&-1
\end{array}
\tag{10}
\]

In particular \(w_0,w_1,w_2,w_3\) are \(V_1,V_2,V_4,V_5\). The remaining four are respectively \(R_{01}^{(2)},R_{02}^{(1)},R_{10}^{(2)},R_{20}^{(1)}\).

## Two projective triangulations

Write a string such as \(0123\) for the tetrahedron with the indicated vertices in (10). The triangulation used by the hyperconifold model is

\[
T^+=\{0123,0125,0134,0237,1236\}.
\tag{11}
\]

The absolute determinants are respectively \(3,1,1,1,1\). This triangulation is regular: the heights \((0,0,0,0,1,1,1,1)\) have precisely these lower tetrahedra. The determinant-three chart contains the quotient singularity.

Use instead

\[
T=\{0147,0156,0167,0256,0267,1347,1367\}.
\tag{12}
\]

Every determinant in (12) is \(1\) or \(-1\). The following integral heights certify regularity:

\[
(h_0,\ldots,h_7)=(100,201,302,603,304,205,106,207).
\tag{13}
\]

For each tetrahedron \(I\), let \(a_I\in M_{\mathbf Q}\) solve \(\langle a_I,w_i\rangle=h_i\) for \(i\in I\). The table gives its determinant and the minimum of the four remaining height gaps \(h_j-\langle a_I,w_j\rangle\):

| Tetrahedron | Determinant | Minimum remaining gap |
| --- | ---: | ---: |
| 0147 | -1 | 2 |
| 0156 | 1 | 192 |
| 0167 | 1 | 2 |
| 0256 | -1 | 192 |
| 0267 | -1 | 206 |
| 1347 | -1 | 2 |
| 1367 | 1 | 2 |

Thus all seven are strict lower facets. They exhaust the normalized volume seven of \(F\), also obtained from (11). In particular \(F\) has no further lattice points.

A regular triangulation of one facet extends to a projective subdivision of the complete fan over \(Q\). One can assign heights to the remaining boundary lattice points and refine projectively outside this facet to include every boundary lattice point. Equivalently, add a sufficiently small lifting perturbation to the convex support function of \(Q\). Since (12) already uses all lattice points of \(F\), these refinements do not change it. The boundary triangulations of (11) and (12) need not coincide; each is extended to a complete projective fan separately.

Take maximal projective crepant partial resolutions for these two complete fans. The toric fourfold associated to (12) is smooth on the whole chart over \(F\). On either model, the remaining possible ambient singularities are isolated, and a general anticanonical hypersurface avoids them. These standard properties follow from [Batyrev, *Dual Polyhedra and Mirror Symmetry for Calabi–Yau Hypersurfaces in Toric Varieties*, §4.2](https://arxiv.org/pdf/alg-geom/9310003).

Changing the triangulation gives birational projective hypersurface families with the same Laurent polynomial. Their smooth general fibres are birational smooth Calabi–Yau threefolds and hence are related by threefold flops. Thus the general fibre on the model (12) still has Hodge numbers \((18,21)\).

## Base surface and the three nodes

At \(t=0\), all nine distinguished monomials are absent, leaving 25. In a smooth chart indexed by \(I\in T\), the monomial indexed by \(m\) has exponent vector

\[
\bigl(1+\langle m,w_i\rangle\bigr)_{i\in I}.
\tag{14}
\]

On the chart \(0167\), write the four coordinates as \(a,b,c,d\), in that order. The monomial base ideal is

\[
(ab,bc,ad,cd)=(a,c)\cap(b,d).
\tag{15}
\]

On the other six charts it is generated by two coordinate variables. Globally the base locus is exactly two toric surfaces

\[
S_1=V(\langle w_0,w_6\rangle),
\qquad
S_2=V(\langle w_1,w_7\rangle),
\tag{16}
\]

meeting only at the origin of \(0167\). Each is \(\mathbb F_1\). For example, the star of the edge \(06\) has quotient rays

\[
(-1,0),\ (0,1),\ (1,1),\ (0,-1),
\tag{17}
\]

and maximal cones corresponding to \(0156,0256,0267,0167\). The edge \(17\) gives the other \(\mathbb F_1\) in the same way. Both edges are interior to \(F\), so these surfaces are compact and their full stars are contained in the displayed seven charts.

The terms relevant to the normal derivative along either surface are

\[
f=
\alpha ab+\beta ad+\gamma bc+\delta cd
+\eta b^2c+\theta bcd+\kappa a^2d+\lambda acd
+\text{terms of higher normal order}.
\tag{18}
\]

More precisely, every omitted monomial vanishes to order at least two along each of \(S_1\) and \(S_2\). The eight displayed coefficients are independent coefficients among the 25 monomials; (7), (8), and (14) give a direct way to verify this claim.

On \(S_1\), with coordinates \((b,d)\), the normal derivative is

\[
A=\alpha b+\beta d,
\qquad
C=\eta b^2+\theta bd+\gamma b+\delta d.
\tag{19}
\]

On \(S_2\), with coordinates \((a,c)\), it is

\[
B=\alpha a+\gamma c,
\qquad
D=\kappa a^2+\lambda ac+\beta a+\delta c.
\tag{20}
\]

Impose the nonempty open condition

\[
\alpha\beta\gamma\,
(\alpha\delta-\beta\gamma)\,
(\beta\eta-\alpha\theta)\,
(\gamma\kappa-\alpha\lambda)\ne0.
\tag{21}
\]

For example, \(\alpha=\beta=\gamma=\eta=\kappa=1\), \(\delta=2\), and \(\theta=\lambda=0\) satisfy (21). Equations (19) vanish at the origin and precisely one other point. Equations (20) likewise vanish at the origin and precisely one other point. The two additional points are distinct, because they lie on the two different surfaces away from their intersection.

There are no missing zeros at infinity. For \(S_1\), the normal derivative on the other three charts, with base coordinates \((u,v)\), is as follows:

| Chart | First normal derivative | Second normal derivative |
| --- | --- | --- |
| 0156 | \(\alpha uv+\beta\) | \(\delta+\eta u^2v+\gamma uv+\theta u\) |
| 0256 | \(\alpha v+\beta\) | \(\delta u+\eta v+\gamma uv+\theta\) |
| 0267 | \(\alpha+\beta v\) | \(\delta uv+\eta+\gamma u+\theta v\) |

The portions outside the chart \(0167\) have \(v=0\), \(uv=0\), and \(u=0\), respectively. Condition (21) excludes a common zero on each. The other surface has the identical calculation after exchanging \((\beta,\eta,\theta)\) with \((\gamma,\kappa,\lambda)\).

At the common point, the quadratic part of (18) is nondegenerate because \(\alpha\delta-\beta\gamma\ne0\). At either additional point the normal derivative has a transverse zero: after eliminating one variable in (19) or (20), the two roots are distinct by (21). The Hessian therefore has a nonsingular cross block between normal and tangent coordinates. All three singularities are ordinary double points.

Outside (16), the central linear system is basepoint free on the smooth ambient locus. The only anticanonical monomial removed when passing from the 26-point Newton polytope to the 25-point one is the vertex corresponding to \(F\). Every other facet still has its own vertex monomial. Consequently the central hypersurface avoids all remaining ambient singular points, and Bertini gives smoothness off (16) for general coefficients. This proves that the central fibre \(Y\) has exactly these three nodes.

The omitted parameter monomial has exponent zero on every ray of \(F\), so the family equation on these charts is \(t+f=0\). Its total space is smooth. The central fibre is smooth away from the three nodes, so after shrinking the base the whole total space \(\mathcal Y\) is smooth.

## Projective small resolution and Hodge number

The surfaces \(S_1,S_2\subset Y\) are Weil divisors and are Cartier away from the nodes. Blow up the ideal of \(S_1\). Near each of its two nodes, this is one of the usual small resolutions of an ordinary double point. It is an isomorphism where \(S_1\) is Cartier. Then blow up the ideal of the strict transform of \(S_2\). The only remaining non-Cartier point is its other node, so this resolves the third node and changes no smooth point.

This gives a projective smooth small resolution \(X\to Y\). It is crepant. The canonical bundle and the vanishing of \(H^1(\mathcal O)\), \(H^2(\mathcal O)\) follow either from the Calabi–Yau hypersurface family and rationality of the nodes, or from birationality to the smooth member \((20,20)\) at the end of (4).

Indeed, the central Laurent polynomial is exactly the one with all nine distinguished coefficients zero. Resolving all nine quotient points gives the smooth projective Calabi–Yau member \(W\) of (4). The varieties \(X\) and \(W\) are birational, so they have the same Hodge numbers. This proves (1). The conifold identity \(N=\delta+\gamma\) also checks the result: \(3=2+1\).

## The forced positivity model

For completeness, the central fibre on the triangulation (11) has only the intended hyperconifold. In its determinant-three chart, use covering coordinates \((x,y,u,v)\) of weights \((1,2,1,2)\) for \(\mu_3\). The quadratic part is

\[
\alpha xy+\beta xv+\gamma yu+\delta uv.
\tag{22}
\]

It is nondegenerate by (21). The invariant Morse lemma identifies the germ with a node modulo \(\mu_3\). On the other four charts the base locus is a coordinate line, and the three normal derivatives are respectively

\[
(\beta,\theta,\delta),\quad
(\lambda,\gamma,\delta),\quad
(\alpha,\gamma,\eta),\quad
(\alpha,\kappa,\beta).
\tag{23}
\]

Thus these charts are smooth under (21). The total space \(\mathcal Y^+\) has at the special point the quotient germ

\[
\mathbf A^4/\tfrac13(1,2,1,2).
\tag{24}
\]

It is Gorenstein, terminal, and \(\mathbf Q\)-factorial: both nonidentity group elements have age two, and the action is free away from the origin. Elsewhere the total space is smooth after shrinking the base. In particular this is an allowed terminal \(\mathbf Q\)-factorial relative model, not merely a formal canonical threefold germ.

The two total spaces \(\mathcal Y\) and \(\mathcal Y^+\) are small birational over the base. The generic restrictions are birational maps between smooth minimal Calabi–Yau threefolds, hence are isomorphisms in codimension one. No vertical divisor can be contracted either: each family has one irreducible central fibre, and the central fibres are birational through their common torus. This proves smallness of the total-space map without imposing agreement of the two complete toric triangulations away from \(F\).

Choose a relatively ample Cartier divisor \(\mathcal A\) on \(\mathcal Y^+\). Its strict transform \(\mathcal D\) on the smooth total space \(\mathcal Y\) is Cartier. On a smooth generic model \(Y_t^+\), the specified divisor is the ample Cartier divisor \(L=\mathcal A_t\). This is exactly the allowance to choose a smooth birational model of the smoothing in the rational transport theorem.

Run the relative \(\mathcal D\)-program. Its section ring is unchanged by the small birational map, and \(\mathcal A\) is relatively ample. Hence its ample model is \(\mathcal Y^+\). Any good nef model maps projectively and birationally to \(\mathcal Y^+\); that map is small because both models are isomorphic in codimension one. A nontrivial projective small birational morphism to a \(\mathbf Q\)-factorial target is impossible. Therefore the good nef model itself is \(\mathcal Y^+\).

The same argument survives a finite curve base change, but this requires checking \(\mathbf Q\)-factoriality again. Locally a ramification of order \(e\) replaces (24) by

\[
\{xy-uv=s^e\}\big/\mu_3,
\tag{25}
\]

where the weights on \((x,y,u,v,s)\) are \((1,2,1,2,0)\). For \(e=1\) the cover is smooth. For \(e\ge2\) it is a four-dimensional isolated hypersurface singularity, hence factorial by the local Lefschetz/parafactorial theorem; see [SGA 2, Exposé XI, Corollaire 3.13](https://arxiv.org/abs/math/0511279). The finite quotient is therefore \(\mathbf Q\)-factorial. Away from this point the family is smooth, which remains true after curve base change. The pullback of \(\mathcal A\) is still Cartier and relatively ample, so the unique-nef-model argument applies to the base-changed total space as well. Its central fibre is still \(Y^+\). Thus the finite generic-Picard preparation used in the defect bound does not evade (2).

Finally, an order-three hyperconifold has exactly two discrepancy-zero divisorial valuations. Its toric diagram has two interior lattice points, and a smooth crepant toric resolution extracts the corresponding two divisors. Any further exceptional divisor above that smooth resolution has positive discrepancy; thus there are no additional discrepancy-zero divisorial valuations. Every smooth crepant resolution must extract those same two. The toric description and projective resolutions are established in [Davies, *Classification and Properties of Hyperconifold Singularities and Transitions*, §3 and Theorem 4.3](https://arxiv.org/pdf/1309.6778).

Consequently the smooth crepant repair \(g:X'\to Y^+\), with \(X'\) birational to \(X\), has \(r=2\). In this example

\[
P=g^*(\mathcal A|_{Y^+})
\tag{26}
\]

is already nef, big, and Cartier. The failure of the divisor count therefore does not produce an integral-index loss.

## Consequence for an ancestor argument

The example shows that the exceptional divisors of a prepared repair cannot in general be charged separately to independent units of \(h^{2,1}\)-gain. Two rational crepant divisors can occur together while the original terminal-small transition gains only one unit. The original small presentation, a terminal \(\mathbf Q\)-factorial total space, projectivity, and preservation of the fundamental group all hold here.

The remaining plausible target is more selective: bound the denominator of the repaired class, or produce a different integral movable class, directly from the endpoint Hodge information. Counting every crepant exceptional prime divisor is too coarse for that purpose. No all-branch ancestor bound is obtained in this note.

## Verification

Exact rational calculations verified the 26 monomial lattice points, their 22 polar vertices, the eight vertices of (9), both regular triangulations, all determinant and height-gap entries, and the monomial ideals and normal derivatives on every displayed chart. The lifting and derivative calculations are given explicitly above so that they can be checked independently without numerical polytope software. This computation verifies the finite combinatorics; the compactification, small resolution, and forced-model arguments are mathematical deductions and remain subject to independent review.
