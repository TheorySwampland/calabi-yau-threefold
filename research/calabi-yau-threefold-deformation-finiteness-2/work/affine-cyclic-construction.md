# A cyclic affine Hopf construction and its polarization obstruction

Date: 2026-10-28. Status: an actual scalable integral-affine construction, a proved obstruction to every strictly convex multivalued piecewise-linear polarization on it, and a semistable compactification criterion. No compact algebraic counterexample sequence is obtained.

## Result and boundary

The proposed Hopf gluing can be carried out as actual global integral-affine geometry. For every positive integer \(m\), two solid tori assembled from Gross's focus-focus disk give an integral-affine three-sphere \(B_m\) with a free integral-affine \(C_m\)-action. Its quotient is a lens space \(L(m,1)\), up to orientation. The affine seam and the complete translation holonomy agree, and the construction retains standard primitive transverse focus-focus local models.

However, none of these spaces admits a strictly convex multivalued piecewise-linear polarization on any compatible finite toric polyhedral decomposition. The obstruction comes from a global parallel circle direction whose closed orbits are zero in real first homology. This proves failure of the entire scalable Hopf mechanism at the polarization step. It does not merely fail a particular subdivision or a chosen list of toric components.

More generally, the boundary-period calculation below excludes a polarized affine lens space of order greater than one from every gluing of two such product solid tori with flat cylindrical collars. Its positive diagonal period matrices force the seam to be a signed diagonal or a signed interchange, giving only \(S^2\times S^1\) or \(S^3\).

The explicit construction and local arithmetic are in [affine-solid-torus-holonomy.md](affine-solid-torus-holonomy.md). The proof of the polarization obstruction is given below. The complementary [Hodge-line calculation](affine-hodge-cap.md) treats proper log Calabi–Yau compactifications of actual semistable projective families.

The previous three-note [affine-cover packet](affine-cover-realization.md) is retained unchanged. That packet supplies the reconstruction criterion and the smooth-fiber torsion invariant. The new result explains why a concrete unbounded family of locally valid affine lens spaces does not satisfy the missing projective hypothesis.

## The scalable integral-affine seam

Let \(D\) be the affine disk used in [Gross, Toric Degenerations and Batyrev–Borisov Duality, arXiv math/0406171, §4](https://arxiv.org/abs/math/0406171). It has twelve primitive focus-focus points and a flat cylindrical boundary collar. Fix its positive integral circumference \(n\). On that collar use affine coordinates

\[
(x,y)\in(\mathbb R/n\mathbb Z)\times[0,\epsilon).
\]

The meridian has trivial linear holonomy and translation \(n e_x\). This translation datum matters: linear monodromy alone would not check the proposed seam.

For each \(m\ge1\), take two affine solid tori

\[
V_i=D\times(\mathbb R/mn\mathbb Z),\qquad i=1,2.
\]

Write \(z_i\) for the longitudinal coordinate. Glue their boundary collars by

\[
F_m(x,y,z)=(x,-y,mx-z),\qquad
S_m=
\begin{pmatrix}
1&0&0\\
0&-1&0\\
m&0&-1
\end{pmatrix}
\in\mathrm {SL}_3(\mathbb Z).
\tag{1}
\]

The negative normal coordinate is the coordinate on the opposite side of the glued collar. The formula is well-defined on the circle quotients:

\[
S_m(n e_x)=n e_x+mn e_z,\qquad
S_m(mn e_z)=-mn e_z.
\tag{2}
\]

Thus it identifies the complete affine deck groups of the collars, not just their linear parts.

Let \(\mu_i\) be the boundary meridian, of period \(n\), and \(\lambda_i\) the longitude, of period \(mn\). In these topological bases, the seam has matrix

\[
A_{\mathrm{up}}=
\begin{pmatrix}
1&0\\
1&-1
\end{pmatrix}.
\tag{3}
\]

The meridian of the first solid torus therefore kills a primitive longitude in the second. Equivalently, this is the circle bundle over \(S^2\) with Euler number of absolute value one. The glued space \(B_m\) is \(S^3\).

Define the deck transformation by

\[
g:(x,y,z_1)\longmapsto(x,y,z_1+n)
\quad\text{on }V_1,
\qquad
g:(x,y,z_2)\longmapsto(x,y,z_2-n)
\quad\text{on }V_2.
\tag{4}
\]

Equation (1) intertwines these translations. They are integral-affine, have order \(m\), and are free on both solid tori, including their focus-focus circles. The quotient has longitudinal period \(n\), so its seam matrix becomes

\[
A_{\mathrm{down}}=
\begin{pmatrix}
1&0\\
m&-1
\end{pmatrix}.
\tag{5}
\]

Its first homology is \(\mathbb Z/m\), and the circle-bundle description identifies it with \(L(m,1)\), up to orientation. All twenty-four transverse focus-focus circles persist. There are no trivalent discriminant vertices whose orbit count could bound \(m\).

The vector fields

\[
v_1=\partial_{z_1},\qquad v_2=-\partial_{z_2}
\tag{6}
\]

glue to one nonzero parallel vector field \(v\), because \(S_m e_z=-e_z\). Its orbits are circles of period \(mn\) upstairs and period \(n\) downstairs. The full flow is real affine and preserves the tangent lattice; the particular finite subgroup (4) also has integral translations in the Gross–Siebert convention.

These statements construct affine manifolds with singularities. They do not claim an admissible global toric decomposition or a polarization. The following argument rules out a strictly convex polarization on every such decomposition.

## A null-homologous parallel-circle obstruction

Use a finite toric polyhedral decomposition \(\mathcal P\) whose abstract cells are compact convex lattice polytopes. Self-identifying cells are allowed, as in Gross–Siebert's definition. Let \(B^\circ=B\setminus\Delta\) be the affine locus.

**Proposition.** Suppose \(v\) is a global parallel real tangent vector on \(B^\circ\), and differentiation by \(v\) takes every locally defined affine function on \(B\) to a locally constant real function on \(B\). Suppose its flow has a nonconstant closed orbit \(\gamma\) in \(B^\circ\), transverse to every facet it meets and avoiding cells of codimension at least two. If

\[
[\gamma]=0\quad\text{in }H_1(B,\mathbb R),
\tag{7}
\]

then \((B,\mathcal P)\) has no strictly convex multivalued piecewise-linear function.

The extension hypothesis on affine functions holds for the product focus-focus models and the parallel longitudinal field (6). A generic circle in that construction has the stated transversality, and all its circles satisfy (7), both on \(S^3\) and on a lens space.

**Proof.** Suppose \(\varphi\) is such a function. Choose local single-valued piecewise-linear representatives \(\varphi_i\). On an overlap, their difference is an affine function:

\[
\varphi_j-\varphi_i=a_{ij}.
\]

Since \(v\) is parallel,

\[
c_{ij}=D_v a_{ij}
\tag{8}
\]

is locally constant. The \(c_{ij}\) form a Čech cocycle for the constant sheaf \(\mathbb R_B\), defining a class

\[
\alpha_v(\varphi)\in H^1(B,\mathbb R).
\tag{9}
\]

By (7), its pullback to \(\gamma\simeq S^1\) vanishes. Hence constants on a suitable cover of the circle adjust the functions \(D_v\varphi_i\) to one globally defined piecewise-constant function \(u\) along \(\gamma\), away from its finitely many wall crossings. Adjusting by constants does not change a wall jump.

Consider a crossing of a codimension-one wall in the affine locus. In a chart meeting only the two adjacent maximal cells, convexity means that, up to adding an affine function and choosing the normal coordinate \(\ell\), the representative has the form

\[
\varphi=\varphi_{\mathrm{lin}}+\kappa\max(0,\ell),
\qquad \kappa>0.
\tag{10}
\]

For the oriented flow of \(v\), crossing from \(\ell<0\) to \(\ell>0\) changes \(D_v\varphi\) by \(\kappa D_v\ell>0\). Crossing in the other direction changes it by \(-\kappa D_v\ell>0\). Thus every transverse wall crossing strictly increases \(u\).

There is at least one such crossing. Otherwise the lifted orbit would stay in the interior of one abstract compact convex cell as a nonconstant affine straight line. It cannot be periodic there. Self-identification of boundary faces does not evade this argument: passing through an identified face is a wall crossing, counted before taking the cell quotient.

After traversing the entire circle, the total change of \(u\) is therefore positive. But \(u\) is globally single-valued on that circle, so its final value equals its initial value. This contradiction proves the proposition. \(\square\)

When \(H^1(B,\mathbb R)=0\), the cocycle (8) is globally a coboundary, so the adjusted directional derivatives glue on all of the affine locus away from the walls. The proof then says directly that a globally single-valued slope cannot increase around a periodic orbit.

The proposition needs neither integrality of \(\varphi\) nor a smoothing theorem. It excludes real strictly convex multivalued piecewise-linear polarizations as well. Refining the decomposition, changing the integral scale, or increasing \(m\) cannot remove the null-homologous parallel circle that causes the obstruction.

**Corollary.** No member \(B_m\), and no quotient \(B_m/C_m\), constructed in (1)–(6) admits a strictly convex multivalued piecewise-linear polarization on a compatible finite toric polyhedral decomposition.

This is the required failure point of the scalable construction. Local integral monodromy, affine seam compatibility, and free action all work, but their global translation direction prevents the projective reconstruction package.

## Boundary-period rigidity for the product block

The same directional-derivative cocycle gives a stronger obstruction to changing the seam within this construction. It does not require the longitudinal directions to glue to one global vector field.

**Theorem.** Let \(V_1,V_2\) be integral-affine solid tori of the form \(D_i\times S^1\). Assume each disk has a flat cylindrical boundary collar and that the parallel longitudinal vector differentiates locally affine functions on all of \(V_i\) to locally constant functions. Glue their collars by an integral-affine map inducing

\[
A=\begin{pmatrix}u&v\\ w&z\end{pmatrix}\in\mathrm {GL}_2(\mathbb Z),
\qquad \det A=-1,
\tag{11}
\]

in meridian–longitude bases; columns are images of the first basis in the second. If the resulting compact affine manifold admits a strictly convex multivalued piecewise-linear function on a compatible finite toric decomposition, then \(A\) is a signed diagonal matrix or a signed interchange matrix.

Consequently, among these two-product-block gluings, the underlying oriented three-manifold can only be \(S^2\times S^1\) or \(S^3\). In particular, this entire mechanism cannot yield a polarized affine lens space of order greater than one.

**Proof.** On a boundary collar, write \(e_\mu,e_\lambda\) for the two translation period vectors, including their actual affine lengths. Pull the multivalued piecewise-linear function to the universal cover of the collar. It has a single-valued representative \(\Phi\): the affine-function sheaf is constant on this contractible cover, so its first cohomology vanishes. The representative is locally convex. For a period \(e_b\), the difference

\[
\ell_b(x)=\Phi(x+e_b)-\Phi(x)
\]

is affine. Define the boundary period matrix by

\[
Q_{ab}=D_{e_a}\ell_b,\qquad a,b\in\{\mu,\lambda\}.
\tag{12}
\]

The equality of the two orders of translation gives

\[
\ell_a(x+e_b)-\ell_a(x)
=\ell_b(x+e_a)-\ell_b(x),
\]

so \(Q\) is symmetric. A generic closed affine orbit in either period direction has at least one transverse wall crossing. The positive-jump argument from (10), applied to the change in its directional derivative over one period, gives

\[
Q_{\mu\mu}>0,\qquad Q_{\lambda\lambda}>0.
\tag{13}
\]

The vector \(e_\lambda\) extends as a parallel vector on the entire solid torus. Its contraction cocycle (8) therefore defines a class in \(H^1(V_i,\mathbb R)\). The meridian bounds a disk in \(V_i\), even though that disk can cross the affine discriminant. Hence evaluation of this class on the meridian vanishes:

\[
Q_{\lambda\mu}=0.
\]

Symmetry gives the other off-diagonal entry. Thus the two boundary matrices have the form

\[
Q_i=\operatorname {diag}(a_i,b_i),
\qquad a_i,b_i>0.
\tag{14}
\]

The seam is part of one multivalued function, so its representatives differ by an affine function. It follows that

\[
Q_1=A^{\mathsf T}Q_2A.
\tag{15}
\]

The off-diagonal entry is therefore

\[
uv\,a_2+wz\,b_2=0.
\tag{16}
\]

The determinant condition in (11) says \(vw=uz+1\). Put \(k=uz\in\mathbb Z\). The product of the two coefficients in (16) is

\[
(uv)(wz)=k(k+1)\ge0.
\tag{17}
\]

Since \(a_2,b_2\) are positive, the coefficients in (16) must both vanish. If \(w=0\), the determinant forces \(u,z=\pm1\), and \(uv=0\) forces \(v=0\); this is a signed diagonal matrix. If \(w\ne0\), then \(z=0\), \(vw=1\), and \(u=0\); this is a signed interchange matrix.

For a gluing of two solid tori, the first homology is \(\mathbb Z/w\), with \(\mathbb Z/0=\mathbb Z\). The diagonal case gives \(S^2\times S^1\), and the interchange gives \(S^3\). This proves the theorem. \(\square\)

The theorem allows arbitrary affine circumference and arbitrary integral seam matrix. It closes the two-product-solid-torus mechanism even when a proposed seam breaks the common global parallel vector. For the upstairs \(S^3\) case it forces the standard interchange. Under the product cyclic-action hypotheses proved in the child note, freeness then forces faithful finite rotations of both affine disks, giving \(m\in\{1,2,3,4,6\}\).

This last order bound is restricted to those product actions. The stronger exclusion of a directly glued polarized lens space uses the product-block and flat-collar assumptions themselves. A construction with nontrivial longitudinal linear holonomy, non-product blocks, or different collar geometry must be analyzed separately; it is not excluded by assuming it has the matrices (14).

## The Hodge-theoretic meaning

There is an algebraic interpretation under the exact reconstruction and base-change hypotheses. [Gross–Siebert II, arXiv 0709.2290v2, Theorems 3.21 and 4.2](https://arxiv.org/pdf/0709.2290v2) identify the Dolbeault groups of a divisorial smoothing with

\[
H^q(B,i_*\textstyle\bigwedge^p\check\Lambda\otimes\mathbb C),
\tag{18}
\]

assuming positivity, simplicity, and the standard-simplex condition of Theorem 3.21. Here \(\Lambda\) is the tangent lattice, \(\check\Lambda\) its dual, and \(i:B^\circ\hookrightarrow B\). The standard transverse primitive models in this construction are compatible with this local smoothness condition.

Orientation identifies \(\Lambda_\mathbb C\) with \(\bigwedge^2\check\Lambda_\mathbb C\). The nonzero global parallel vector (6) would give

\[
h^{2,0}(X)\ge1,
\]

while \(H^2(B,\mathbb C)=0\) gives \(h^{0,2}(X)=0\). These cannot hold for a smooth projective fiber. This interpretation keeps all the additional Hodge and smoothing hypotheses explicit; the elementary proposition above already excludes the polarization before invoking them.

## Scope of the obstruction

The obstruction is not a claim that every free finite affine action extends to a circle action. The actual order-five quintic example in the previous packet is not excluded by it. Nor does the proposition bound arbitrary finite-order integral-affine automorphisms.

The child note separately treats the standard meridian–longitude interchange and the local primitive focus-focus rotation. For the interchange, product-preserving free cyclic actions have projected disk order in \(\{1,2,3,4,6\}\). At a preserved primitive focus-focus circle, full three-dimensional lattice mixing permits a square root of the transvection, but no arbitrarily high coprime root. Neither observation alone excludes the Hopf seam (1); its affine holonomy is valid. The polarization proposition supplies the missing global obstruction.

A new construction must therefore break the globally parallel periodic direction while preserving the free cyclic action, compatible lattices, and a positive polarization. Merely changing the circumference or winding number of the Hopf gluing does not do this. No such replacement construction is supplied here.

## The compatible compactification criterion

The companion [Hodge-line note](affine-hodge-cap.md) gives a second exact obstruction for an actual smooth-total semistable projective family \(f:V\to C\) of Calabi–Yau threefolds over a smooth projective curve. Let

\[
\lambda=f_*\omega_{V/C},
\]

and let \(F_p\) be one reduced fiber. The evaluation map produces

\[
K_{V/C}\sim f^*\lambda+E
\]

with \(E\ge0\) vertical and with no whole fiber contained coefficientwise. It follows that

\[
f_*\mathcal O_V(rE)=\mathcal O_C
\quad(r\ge0),
\]

and hence

\[
R(V,K_V+F_p)
\simeq R(C,K_C+\lambda+p).
\tag{19}
\]

In particular, positive degree of \(K_C+\lambda+p\) gives log Kodaira dimension one and excludes a compatible log-crepant one-fiber log Calabi–Yau compactification. For a nonisotrivial semistable family, the exact cap criterion is \(C\simeq\mathbb P^1\) and \(\deg\lambda=1\); the companion note supplies the relative minimal-model argument using Hacon–Xu, Theorem 2.12. Its selected minimal-model dual complex is the essential skeleton. The contractions removing the vertical correction need not preserve the original nonminimal normal-crossing dual complex.

This criterion belongs to the chosen global family. A finite base change can increase its log-canonical degree while preserving the local skeleton's PL type and the smooth-fiber deformation geometry. Therefore absence of a compatible cap of that family does not prove that its skeleton cannot occur as the dual complex of some unrelated proper log Calabi–Yau pair. The broader bounded-order theorem from the frozen packet must retain that distinction.

## Remaining question

One scalable non-toric affine mechanism is now closed by a uniform obstruction, with explicit data explaining exactly where it fails. The missing input to the global counterexample route remains a positive polarized affine construction with unbounded free cyclic symmetry and without the parallel-circle obstruction. The present construction and the compactification criterion do not settle finiteness of the smooth projective Calabi–Yau deformation classes.
