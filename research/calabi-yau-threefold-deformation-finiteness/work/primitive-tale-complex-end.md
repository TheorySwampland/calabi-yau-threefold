# The complex structure of a quartic TALE end

Date: 2026-10-16. Batch 32 exploration. This is a new author argument awaiting independent review. It identifies the limiting complex end, without asserting that the actual torus fibration is holomorphic. The batch 31 fundamental-group note is unchanged.

## Statement

Let \((M^6,g,J,\Omega)\) be complete Ricci-flat Kähler with a global parallel holomorphic volume form and a full TALE end of tangent-cone dimension four. Use the end coordinates and decay estimates retained in [the parallel-form note](primitive-additive-suspension-parallel-form.md) and [the period-rigidity note](primitive-tale-period-rigidity.md). The end has a finite cover with product topology

\[
(\mathbb R^4\setminus B)\times T^2.
\]

Suppose the finite ALE base group \(G\subset O(4)\) is nontrivial. Then the limiting vertical real two-plane is complex. In limiting flat coordinates, the end group acts holomorphically on

\[
\mathbb C^2\times E,
\]

where \(E\) is a flat elliptic curve, and the linear character on \(E\) is the inverse determinant character on \(\mathbb C^2\).

In particular, the finite monodromy obstructing the virtually \(\mathbb Z^2\) conclusion in [batch 31](primitive-tale-fundamental-group.md) is precisely the canonical-index character of the limiting surface quotient. Its possible orders are \(2,3,4\), and \(6\).

This is an asymptotic statement. It does not replace the smooth TALE fibration by a holomorphic fibration, and does not construct a proper holomorphic map across the compact core.

## Constant limits of the parallel tensors

The retained Chen–Li coordinate construction gives a flat-connection gauge on the finite end cover. On the unwrapped torus cover the reference metric is a fixed flat product

\[
g_0=g_{\mathbb R^4}+H_\infty,
\]

and, for the estimates needed here,

\[
|g-g_0|_{g_0}=O(r^{-1}),
\qquad |\partial g|_{g_0}=O(r^{-2}).
\tag{1}
\]

The stronger fiber and mixed estimates in the retained argument imply these weaker bounds. In particular, derivatives in the unwrapped fiber coordinates obey the same bound; no growth of the fiber periods is introduced. The higher curvature derivatives used for those coordinates follow from the full TALE Ricci-flat estimates. The source is [Chen–Li, Theorem 5.17](https://arxiv.org/pdf/1908.07248), in the precise coordinate form recorded in the linked notes.

The connection coefficients in these coordinates are \(O(r^{-2})\). Since \(J\) and \(\Omega\) are parallel and their norms are fixed,

\[
\partial J=O(r^{-2}),\qquad \partial\Omega=O(r^{-2}).
\tag{2}
\]

Integrating along each radial ray gives limits. Moving between two directions on a sphere of radius \(r\) changes these tensors by \(O(r^{-1})\), because the connecting spherical path has length \(O(r)\). Moving within a fixed fiber fundamental domain changes them by \(O(r^{-2})\). Thus the limits do not depend on the base direction or fiber point:

\[
J=J_\infty+O(r^{-1}),
\qquad \Omega=\Omega_\infty+O(r^{-1}).
\tag{3}
\]

They define a constant flat \(SU(3)\)-structure. The affine deck transformations of the finite end cover preserve both limiting tensors. Their linear parts preserve the orthogonal decomposition

\[
\mathbb R^6=H\oplus V,
\qquad \dim_{\mathbb R}H=4,\quad\dim_{\mathbb R}V=2,
\tag{4}
\]

where \(H\) is the horizontal space and \(V\) the vertical space. Write these parts as \((B_g,A_g)\). The \(B_g\) form the ALE base group and act freely on \(S(H)\); the \(A_g\) preserve the fiber lattice and its limiting metric.

## A linear-algebra obstruction to a noncomplex vertical plane

The base group is oriented: an orientation-reversing orthogonal map in dimension four has eigenvalue \(+1\), inconsistent with a free sphere action. The total complex orientation then gives \(\det_{\mathbb R}A_g=1\). Thus the finite vertical action is by rotations.

Assume for contradiction that \(V\) is not \(J_\infty\)-invariant. The intersection \(V\cap J_\infty V\) is complex, so it must be zero. Hence

\[
D=V+J_\infty V
\]

is a complex two-plane. It is invariant under the group. Its complex representation is the complexification of the real two-dimensional representation on \(V\), so

\[
\det_{\mathbb C}(g|_D)=\det_{\mathbb R}A_g=1.
\tag{5}
\]

The orthogonal complement \(L=D^\perp\) is a complex line. Preservation of \(\Omega_\infty\) makes the determinant of the whole complex representation one, so (5) forces every group element to act trivially on \(L\).

But \(L\subset V^\perp=H\). Every nonidentity element of the nontrivial base group would therefore fix a nonzero horizontal vector, contradicting its free action on \(S^3\). Thus

\[
J_\infty V=V,
\qquad J_\infty H=H.
\tag{6}
\]

The horizontal representation is now unitary on \(\mathbb C^2\), and the vertical representation is a complex character \(\chi\). Preservation of the volume form gives

\[
\chi(g)\,\det_{\mathbb C}(B_g)=1.
\tag{7}
\]

Since the vertical action preserves a lattice, its nontrivial finite orders are \(2,3,4\), and \(6\). Equation (7) identifies its order with the index of the canonical character of \(\mathbb C^2/G\).

When \(G=1\), a constant complex structure can mix horizontal and vertical directions, so the argument does not assert (6). This case already has trivial finite linear end monodromy and is covered by the sufficient criterion in the batch 31 note. Every unresolved finite-fundamental-group candidate has nontrivial monodromy, and therefore nontrivial \(G\), so (6) applies to it.

## Symplectic fibers, but no holomorphic fibration yet

By (3) and (6), the actual TALE fibers far enough out are symplectic tori: the restriction of \(\omega\) to their tangent planes is positive. The finite monodromy preserves their orientation. Their homology class is constant along the connected end, so closedness of \(\omega\) gives a single positive number

\[
h=\int_{F_x}\omega>0.
\tag{8}
\]

The limiting vertical plane is complex, and the fiber metrics converge to the fixed flat torus metric. Therefore

\[
\operatorname{Area}_g(F_x)\longrightarrow h
\quad\text{as }x\to\infty.
\tag{9}
\]

Thus the fibers form a sequence whose calibration defect tends to zero. Equality need not be attained by an individual fiber: (9) does not establish that any actual \(F_x\) is a complex curve.

The geometry supplies an elliptic flat model and its precise canonical character. A further analytic theorem is still needed to remove the decaying mixed complex deformations and extend an actual elliptic fibration over the core. Transverse ALE complex deformations must be allowed: even ordinary ALE surface smoothings need not admit a proper holomorphic map to their exact asymptotic quotient cone. The proper-map criterion developed separately in this batch therefore allows a general normal complex surface as base.
