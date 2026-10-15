# A degree-two movable class on the compact repair model

Batch-thirty-five extension: [the target-volume and reflexive-selection note](target-movable-volume-and-reflexive-selection.md) supplies a compatible degree-two projection on the smoothing endpoint as well. Both endpoint spectra contain two; an integral nef cube-seventeen class rules out a blanket parity argument in the displayed target model. The cube-one minimum and unrestricted monotonicity remain unresolved.

Research date: 2026-10-16. Status: new explicit construction with an exact fan certificate, pending independent mathematical review. The compact family is the one in [prepared-repair-hodge-counterexample.md](prepared-repair-hodge-counterexample.md); its specified index-three polarization is accepted from [prepared-hyperconifold-polarization-index.md](prepared-hyperconifold-polarization-index.md).

## Result

For the actual compact transition

\[
X\longrightarrow Y\rightsquigarrow Z,
\qquad
(h^{1,1},h^{2,1})(X)=(20,20),
\qquad
(h^{1,1},h^{2,1})(Z)=(18,21),
\tag{1}
\]

there is a smooth projective Calabi–Yau threefold \(W\), birational to \(X\), and a morphism

\[
\phi:W\longrightarrow\mathbf P^3
\quad\text{of generic degree }2.
\tag{2}
\]

Consequently \(H=\phi^*\mathcal O_{\mathbf P^3}(1)\) is an integral, generated, nef and big divisor with

\[
H^3=2,
\qquad
2\in\Sigma_{\mathrm{mov}}(X),
\qquad
\boxed{\mu_{\mathrm{mov}}(X)\le2.}
\tag{3}
\]

The spectrum and minimum have the meanings in [movable-volume-saturation.md](movable-volume-saturation.md). In particular this is a bound for an optimized integral movable class, independent of the specified rational pullback whose exact integralization index is three. It also gives the unconditional estimate

\[
\mu_{\mathrm{mov}}(X)\le2\mu_{\mathrm{mov}}(Z)
\tag{4}
\]

for this compact family, since the minimum on \(Z\) is a positive integer. If \(\mu_{\mathrm{mov}}(Z)\ge2\), the stronger comparison \(\mu_{\mathrm{mov}}(X)\le\mu_{\mathrm{mov}}(Z)\) follows. This note does not exclude \(\mu_{\mathrm{mov}}(Z)=1\), determine either minimum exactly, or prove an estimate for all transitions with Hodge gain one.

## The fixed compact polynomial

Use the invariant bicubic quotient coordinates and lattice from the compact construction. Removing all nine distinguished monomials \(z_i^3z_{3+j}^3\) leaves the central Laurent polynomial with 25 allowed lattice points. Let \(\Delta\subset M_{\mathbf R}\), \(M=\mathbf Z^4\), be their convex hull, and put \(Q=\Delta^*\subset N_{\mathbf R}\), with polar convention \(\langle m,v\rangle\ge-1\).

Write an allowed point as \(m=(a,b,c,d)\). Its first three coordinates, grouped by its fourth coordinate, are exactly:

| \(d\) | \((a,b,c)\) |
| ---: | --- |
| \(-1\) | \((0,-1,1),(0,0,2),(1,-1,0),(1,-1,1),(1,0,1),(2,-1,0)\) |
| \(0\) | \((-1,-1,0),(-1,0,0),(-1,0,1),(-1,1,1),(0,-1,-1),(0,-1,0),(0,0,-1),(0,0,0),(0,1,0),(0,1,1),(1,-1,-1),(1,0,-1),(1,0,0)\) |
| \(1\) | \((-1,0,-1),(-1,1,-1),(-1,1,0),(-1,2,0),(0,0,-1),(0,1,-1)\) |

The 24 nonzero points are the vertices of \(\Delta\); the origin is its remaining lattice point. The polar \(Q\) has the following 24 vertices, which are also all its boundary lattice points:

| \(j\) | \(v_j\) | \(j\) | \(v_j\) |
| ---: | --- | ---: | --- |
| 0 | \((1,0,0,0)\) | 12 | \((0,0,-1,-1)\) |
| 1 | \((0,1,0,0)\) | 13 | \((0,-1,0,1)\) |
| 2 | \((-1,-1,0,0)\) | 14 | \((0,0,0,-1)\) |
| 3 | \((0,0,1,0)\) | 15 | \((-1,0,-1,-2)\) |
| 4 | \((1,-1,1,3)\) | 16 | \((1,-1,1,2)\) |
| 5 | \((-1,1,-2,-3)\) | 17 | \((0,-1,1,1)\) |
| 6 | \((-1,0,-1,-1)\) | 18 | \((0,1,-1,-1)\) |
| 7 | \((0,0,0,1)\) | 19 | \((1,0,0,1)\) |
| 8 | \((-1,0,0,-1)\) | 20 | \((0,1,0,-1)\) |
| 9 | \((-1,1,-1,-2)\) | 21 | \((0,1,-1,-2)\) |
| 10 | \((0,-1,1,2)\) | 22 | \((1,0,1,2)\) |
| 11 | \((0,0,1,1)\) | 23 | \((1,0,1,1)\) |

Here \(v_0,\ldots,v_5\) are the six original rays. The following 18 are \(R_{ij}^{(k)}\) in the order \((i,j,k)=(0,0,1),(0,0,2),(0,1,1),\ldots,(2,2,2)\) of the preceding construction. Thus this is the full nine-point resolution polytope, and the same central Laurent polynomial gives a model birational to \(X\). Its compact origin is [Davies, *Hyperconifold Transitions, Mirror Symmetry, and String Theory*, §3.1.2](https://arxiv.org/pdf/1102.1428).

The coefficient assumptions are those already permitted in (1): choose the 25 remaining coefficients in a nonempty Zariski open set. Require in addition \(\Delta\)-regularity. This is another nonempty open condition on that same 25-dimensional coefficient space, so it intersects the open conditions for the three-node presentation and the index-three calculation. No different Laurent support or unrelated Calabi–Yau family is introduced. Equivalently, fix the coefficients once in this common open set and use that same polynomial throughout the construction below.

## The compatible projection

Consider the primitive lattice projection

\[
\pi:N\longrightarrow\mathbf Z^3,
\qquad
\pi(n_1,n_2,n_3,n_4)=(n_2,n_2+n_3,n_1).
\tag{5}
\]

Its kernel is \(\mathbf Z e_4\), and it is surjective. The corresponding characters are the vertices of the unimodular three-dimensional simplex

\[
S=\operatorname{conv}(s_0,s_1,s_2,s_3),
\quad
(s_0,s_1,s_2,s_3)=(0,e_2,e_2+e_3,e_1).
\tag{6}
\]

The determinant of the last three characters in the first three coordinates is one. Thus the toric target of the simplex is \(\mathbf P^3\), with no finite lattice quotient.

Let \(K_i\) be the cone on which \(s_i\) minimizes the four pairings \(\langle s_j,n\rangle\). These are the inverse images under (5) of the four maximal cones of the fan of \(\mathbf P^3\). Explicitly,

\[
\begin{aligned}
K_0&=\{n_2\ge0,\ n_2+n_3\ge0,\ n_1\ge0\},\\
K_1&=\{n_2\le0,\ n_3\ge0,\ n_1-n_2\ge0\},\\
K_2&=\{n_2+n_3\le0,\ n_3\le0,\ n_1-n_2-n_3\ge0\},\\
K_3&=\{n_1\le0,\ n_2-n_1\ge0,\ n_2+n_3-n_1\ge0\}.
\end{aligned}
\tag{7}
\]

The crucial global compatibility assertion is the following exact equality, for each row of the table:

\[
Q\cap K_i=\operatorname{conv}\{v_j:j\in I_i\}.
\tag{8}
\]

| \(i\) | \(I_i\) | Vertex count |
| ---: | --- | ---: |
| 0 | \(0,1,3,7,11,14,18,19,20,21,22,23\) | 12 |
| 1 | \(0,2,3,4,7,10,11,13,14,16,17,19,22,23\) | 14 |
| 2 | \(0,2,5,6,7,12,13,14,15,18,19,21\) | 12 |
| 3 | \(1,2,3,5,6,7,8,9,11,14,15,18,20,21\) | 14 |

In particular cutting the entire polytope by the target fan creates no new vertex. This is stronger than observing that the Laurent polynomial is quadratic in one variable: it supplies the compatible projective crepant compactification needed to obtain a nef divisor.

Here is an exact finite certificate for (8). For each \(i\), form the 27 inequalities consisting of \(\langle m,n\rangle+1\ge0\) for the 24 nonzero points in the first table, and \(\langle s_j-s_i,n\rangle\ge0\) for \(j\ne i\). Enumerate the \(\binom{27}{4}=17550\) choices of four equalities. Discard singular coefficient matrices. Solve the others by integer Cramer determinants and retain exactly the solutions satisfying all 27 inequalities. The results are:

| \(i\) | Nonsingular systems | Feasible systems before deduplication | Distinct solutions |
| ---: | ---: | ---: | ---: |
| 0 | 8601 | 762 | precisely \(\{v_j:j\in I_0\}\) |
| 1 | 9250 | 888 | precisely \(\{v_j:j\in I_1\}\) |
| 2 | 8829 | 767 | precisely \(\{v_j:j\in I_2\}\) |
| 3 | 9037 | 871 | precisely \(\{v_j:j\in I_3\}\) |

This enumeration is exhaustive because a vertex of a full-dimensional polytope has four linearly independent active inequalities. All determinant arithmetic and feasibility comparisons were integral, with rational coordinates formed only after the comparisons. Thus (8) does not depend on a floating-point hull tolerance.

## A projective crepant morphism

Let \(\Sigma_Q\) be the fan of cones over the proper faces of \(Q\). Intersect it with the four cones \(K_i\) and their faces. Every face of \(Q\) is an exposed face; hence its intersection with \(Q\cap K_i\) is a face of that polytope. Equation (8) therefore shows that this common refinement has only the original 24 rays \(\mathbf R_{\ge0}v_j\).

The refinement is projective. One can add the pullback of a strictly convex support function for \(\mathbf P^3\) to a strictly convex support function for \(\Sigma_Q\); its domains of linearity are exactly the common refinement. A sufficiently small generic rational perturbation of the heights at its existing rays gives a projective simplicial refinement, still using only those rays. All of them lie on the boundary of the reflexive polytope, and the table contains every boundary lattice point. This is a maximal projective crepant partial resolution.

Call the resulting projective toric fourfold \(V\). Its fan is compatible with (5), so there is a genuine toric morphism

\[
\Phi:V\longrightarrow\mathbf P^3.
\tag{9}
\]

For the fixed \(\Delta\)-regular polynomial, its anticanonical hypersurface \(W\subset V\) is smooth and projective. This is [Batyrev, *Dual Polyhedra and Mirror Symmetry for Calabi–Yau Hypersurfaces in Toric Varieties*, Corollary 4.2.3](https://arxiv.org/pdf/alg-geom/9310003#page=21), following Theorem 4.2.2; the projective crepant triangulation construction is Theorem 2.2.24. Different maximal projective crepant partial resolutions contain the same dense Laurent hypersurface. Thus \(W\) is birational to the full hyperconifold resolution and to the small resolution \(X\) in (1).

The refinement construction supplies the needed compact morphism. It does not resolve a rational map on \(X\) by arbitrary blowups: those would not justify transporting a nef cube back to a Calabi–Yau flop model.

## Degree and movable volume

On the torus write the characters as \((x,y,z,w)\). The map (5) has target characters \((y,yz,x)\); these generate the same rational function field as \((x,y,z)\). The first table writes the fixed equation in the form

\[
F(x,y,z,w)=A(x,y,z)w^{-1}+B(x,y,z)+C(x,y,z)w,
\tag{10}
\]

where both \(A\) and \(C\) are nonzero for the general coefficients already chosen. The two kernel rays are \(v_7=e_4\) and \(v_{14}=-e_4\). Accordingly the ambient morphism over the target torus has fibre \(\mathbf P^1\), and the restriction of (10) cuts a degree-two divisor in that fibre. Multiplying by \(w\) gives a quadratic with nonzero leading and constant coefficients. The integral Laurent hypersurface is irreducible, so this is a field extension of degree two over the target function field. In characteristic zero it is generically reduced. Hence \(\phi=\Phi|_W\) is surjective and generically finite of degree two.

Projection formula now gives

\[
\bigl(\phi^*\mathcal O_{\mathbf P^3}(1)\bigr)^3
=2\,\mathcal O_{\mathbf P^3}(1)^3
=2.
\tag{11}
\]

The pullback is generated and nef; its positive cube makes it big. Since \(W\) and \(X\) are smooth projective Calabi–Yau threefolds, their birational map is a composition of flops. Strict transform preserves integral divisor classes, all their spaces of sections, and big movability. Thus the strict transform of \(H\) has volume two on \(X\), proving (3).

## Consequence and scope

The exact index-three obstruction and the cube-two movable class coexist in the same compact example with \(\delta=2\) and \(\gamma=1\). Multiplying the specified rational repaired class by three is therefore not an optimized estimate for the size of an available integral movable class. The new class arises from a different global toric projection.

The argument does not compute the full movable cone, show that a generic minimum belongs to the previously examined ample chamber, or prove monotonicity across (1). Its precise optimized conclusion is \(2\in\Sigma_{\mathrm{mov}}(X)\), and hence (3)–(4). By the spectrum invariance already proved in [movable-volume-saturation.md](movable-volume-saturation.md), the same available volume persists throughout the smooth deformation and flop class of this \(X\). No assertion about arbitrary-order compact hyperconifolds, or a universal Hodge-gain bound, is needed.

The verification used the displayed finite lattice data, exact vertex enumeration for all four cuts, determinant one for the target character basis, and the layer counts \(6,13,6\) in (10). The fan refinement, generic degree, and movable-volume transport are the geometric deductions from that certificate.
