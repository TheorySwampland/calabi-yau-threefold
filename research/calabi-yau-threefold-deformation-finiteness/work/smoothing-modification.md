# A smoothing need not retain a toric model at a coordinate vertex

Date: 2026-10-12. Status: explicit geometric counterexamples to automatic Gross–Siebert toricity, together with the precise missing step in a modification argument. This does not prove nonsmoothability of \(Z_r\).

## Result

The obstruction in [smoothing-affine.md](smoothing-affine.md) cannot presently be transferred to arbitrary projective smoothings by asserting that a toric central fiber automatically has a toric total-space model near its zero-dimensional strata. That assertion is false even for a smoothing of five coordinate \(\mathbf P^3\)'s to quintic Calabi–Yau threefolds. It remains false after every finite ramified base change that leaves the central scheme in place.

The failure is intrinsic to the family, rather than to an inconvenient choice of torus coordinates: the conductor on each normalized component is its four coordinate hyperplanes, so its toric boundary strata are forced. A coordinate vertex is a zero-dimensional toric stratum and cannot be placed in the exceptional bad set permitted in the Gross–Siebert definition.

The explicit examples below also distinguish two failures. One has unequal smoothing orders on the double strata meeting a vertex. A second has equal generic orders, is toroidal at the generic point of every positive-dimensional coordinate stratum, but still fails at one coordinate vertex.

## Local toric constraint

Consider a zero-dimensional stratum whose central germ is

\[
\operatorname{Spec}\mathbf C[[x,y,z,w]]/(xyzw).
\tag{1}
\]

Suppose it occurs in a Gross–Siebert toric degeneration with the coordinate stratum structure and the inherited unit-simplex polarization. Then its completed local family has, up to units and formal toric coordinates, the form

\[
xyzw=t^m,\qquad m\ge1.
\tag{2}
\]

In particular, all six generic double-stratum smoothing orders meeting this point are equal to \(m\).

Here is the local fan calculation proving the constraint. The link of this moment-complex vertex is the boundary of a tetrahedron. Its tangent cones are unimodular, so its complete fan is the fan of \(\mathbf P^3\), with primitive rays

\[
v_1=e_1,\quad v_2=e_2,\quad v_3=e_3,\quad
v_4=-e_1-e_2-e_3.
\]

The toric monomial model is encoded by an integral strictly convex support function \(h\) on this fan. Put \(h_i=h(v_i)\). Adding a linear function does not change \(m=\sum_i h_i\). In the corresponding monomial algebra, with \(X_i=t^{h_i}\chi^{v_i}\), the relation \(\sum_i v_i=0\) gives

\[
X_1X_2X_3X_4=t^{h_1+h_2+h_3+h_4}.
\]

These elements and \(t\) generate: every lattice point lies in a unimodular maximal cone and is a nonnegative integral combination of its ray generators, on which \(h\) is linear. Their only lattice relation is the displayed one. Strict convexity gives \(m>0\). This proves (2); completion and the étale chart do not change the generic node orders. Equivalently, all wall bendings of a support function on the \(\mathbf P^3\) fan are the same, because its invariant curve classes coincide.

This calculation concerns the full toric boundary condition in [Gross–Siebert, Definition 4.1](https://arxiv.org/pdf/math/0309070), where the base monomial vanishes on every toric divisor. A toric model with additional horizontal boundary is not a substitute for that condition.

## A mixed-order quintic

In \(\mathbf P^4\), put

\[
M=x_0x_1x_2x_3x_4,\qquad S=\sum_{i=0}^4x_i^5,
\]

and consider the projective hypersurface family

\[
F_t=(1-t^2)M+(t-t^2)x_0x_4^4+t^2S=0.
\tag{3}
\]

It is flat: no fiber equation is the zero polynomial, and it is a relative effective Cartier hypersurface. At \(t=0\), its fiber is exactly the union of the five coordinate hyperplanes, the Stanley–Reisner scheme for the boundary of a four-simplex. At \(t=1\), its fiber is the smooth Fermat quintic. Hence its generic fiber is smooth; shrinking about \(0\) leaves a projective smoothing over a punctured neighborhood. Its smooth fibers are strict Calabi–Yau threefolds with the inherited very ample \(H=\mathcal O(1)\).

At

\[
p=[0:0:0:0:1],
\]

use \(x=x_0/x_4,y=x_1/x_4,z=x_2/x_4,w=x_3/x_4\). The equation is

\[
(1-t^2)xyzw+(t-t^2)x+t^2(1+x^5+y^5+z^5+w^5)=0.
\tag{4}
\]

At the generic point of \(y=z=0\), both \(x\) and \(w\) are units. The first-order constant term of the transverse node is \(tx\), a unit times \(t\). Its smoothing order is one. The same holds for the other two pairs among \(y,z,w\).

At the generic point of \(x=y=0\), both \(z,w\) are units. Modulo terms of order at least \(t^3\), shift \(y\) to remove the term \(tx\). The constant transverse smoothing term is then

\[
t^2(1+z^5+w^5),
\]

which is nonzero in the function field of that double plane. Thus its order is two; the pairs \(x=z=0\) and \(x=w=0\) likewise have order two. The six intrinsic generic node orders incident to \(p\) are therefore

\[
(2,2,2,1,1,1).
\tag{5}
\]

They contradict the local toric constraint. A finite ramified base change \(t=s^e\) multiplies all orders by \(e\), so the contradiction persists. The base-changed total space is already normal: it is Cohen–Macaulay as a hypersurface, regular at the generic points of its reduced central components, and regular in codimension one on the smooth generic fiber. Thus normalization does not supply an unnoticed remedy.

The mixed-order failure also occurs along some triple curves; (3) is not an example whose entire failure is supported only at \(p\).

## A vertex failure with equal generic order

For a more localized failure, replace \(x_0x_4^4\) in (3) by

\[
Q=(x_0+x_1+x_2+x_3)x_4^4+\sum_{i=0}^3x_i^5
\]

and set

\[
F'_t=(1-t^2)M+(t-t^2)Q+t^2S.
\tag{6}
\]

The same flatness and Fermat-fiber argument gives a smoothing of the same central scheme. The polynomial \(Q\) is nonzero at each of the other four coordinate vertices. It is also nonzero at the generic point of every positive-dimensional coordinate stratum: any such stratum permits a coordinate \(x_i\), \(i<4\), whose fifth-power term survives. Wherever \(Q\ne0\), the total space is smooth and the central divisor has normal crossings, giving the required local toric model. In particular, every generic double-stratum order is one.

At \(p\), however, \(Q=0\), and all first derivatives of \(F'_t\) in the five local variables \(x,y,z,w,t\) vanish at the origin. The total space is singular there. If it had a Gross–Siebert toric chart, the common generic order would force \(m=1\) in (2), whose total space is smooth. This is impossible.

The same argument has a formal version that survives every base change. After \(t=s^e\), the family is trivial modulo \(s^e\), and its leading cotangent class at order \(e\) is represented by

\[
q=x+y+z+w+x^5+y^5+z^5+w^5
\]

in the local hypersurface deformation module

\[
T^1=\mathbf C[[x,y,z,w]]/(yzw,xzw,xyw,xyz).
\]

This is a nonzero element of \(\mathfrak m T^1\). Any toric chart would have \(m=e\), by the generic orders, and hence leading class represented by a unit in the same module. Belonging to \(\mathfrak m T^1\) is invariant under a local isomorphism fixing the central point and under changing the base uniformizer by a unit. Thus no finite base change makes (6) toric at \(p\).

This example has exactly one zero-dimensional coordinate stratum that necessarily lies in the non-toric locus. Additional non-toric curves inside double strata are permitted and are not asserted to disappear. The conclusion is therefore not that the entire bad locus is point-supported, but that the special obstruction at the coordinate vertex is not controlled by generic stratum orders.

Every smooth quintic in both families has

\[
H^3=5,\qquad c_2\cdot H=50,
\]

since \(c(TX)=(1+H)^5/(1+5H)\), giving \(c_2=10H^2\). Thus these numerical data do not distinguish the permitted and forbidden vertex behavior. A general hyperplane section avoids \(p\), so a calculation made solely on that section cannot directly inspect the local germ at \(p\).

## What a modification changes

Let \(\mu:\mathcal Y\to\mathcal X\) be a projective modification supported over the central fiber, and write \(L=\mu^*H\). An exceptional three-dimensional component \(E\) mapping to a coordinate point satisfies \(L|_E\simeq\mathcal O_E\). If its image has dimension one or two, only \(L^3\cdot E=0\) follows in general; the restriction need not be trivial. These statements follow directly from pullback and the projection formula.

Consequently, even if \(E\) were toric, the polytope defined by \(L|_E\) would have dimension less than three, and would be a point when \(E\) maps to a point. It cannot be one of the full-dimensional unit tetrahedra required by the proof in [smoothing-affine.md](smoothing-affine.md). Replacing \(L\) by an ample perturbation changes that polyhedral data; clearing denominators also scales the original unit tetrahedra and loses the primitive-edge parity argument. Contracting the degenerate cells instead requires a separate theorem ensuring regular affine structure at the original vertices. The examples above show why such regularity cannot follow merely from the toricity of the original components.

The existing dlt theorem supplies different data. [Nicaise–Xu–Yu, Theorem 6.1](https://arxiv.org/html/1802.00287#S6) gives an affinoid torus fibration off the codimension-two faces of the dual complex of a good minimal dlt model with reduced special fiber. Section 2.6 notes model dependence of the decomposition and retraction. This does not identify its cells with the original polarized \(\mathbf P^3\) moment tetrahedra.

[Mazzon–Pille-Schneider, Theorem A](https://arxiv.org/html/2110.04223#S2) extends toricity along a stratum under additional hypotheses: Cartier central components, a proper toric stratum with the specified boundary, nef conormal bundle, and connected boundary intersections. Nefness of \(L\) supplies none of the required conormal positivity. Their §3.7(6) also exhibits the geometric issue explicitly: resolving the coordinate-quartic K3 nodes introduces components mapping to points, while the contracted affine picture retains nontrivial unipotent monodromy. Trivial pullback polarization therefore does not imply a trivial affine correction.

The remaining transfer problem is to construct, from an arbitrary smoothing of \(Z_r\), a positive affine structure on the original moment complex that is regular at its original vertices and retains primitive original edges. Neither semistable reduction, the quoted dlt result, nor the fact that new components have zero \(H\)-volume presently proves that statement. The counterexamples rule out automatic local toricity as a substitute; they do not rule out every more indirect reconstruction specialized to \(K_r\).
