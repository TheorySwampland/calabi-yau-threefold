# A period gap for an actual crossing smoothing

Batch-thirty-nine construction: [an elliptic-tail crossing](elliptic-tail-crossing-complete-intersection.md) actually realizes (4,54)→(3,55), with p_a=q=1. The new trace-splitting tangent ceiling is attained at fifty-five, so every smoothing of this particular target has gain one. It does not exclude neutrality for every elliptic-normalization tree.

## Result and scope

Let

\[
f:X\longrightarrow Y\rightsquigarrow Z
\]

be an actual projective Calabi–Yau threefold transition. Assume that \(X\) and \(Z\) are smooth, \(K=0\), and \(H^1(\mathcal O)=H^2(\mathcal O)=0\); that \(f\) is crepant; and that the whole singular locus of \(Y\) is a connected reduced nodal curve \(C\). The transverse singularity on \(C_{\mathrm{reg}}\) is \(A_1\), and the analytic equation at each node is precisely

\[
xy=z^2w^2.
\tag{1}
\]

There are no additional isolated singularities or exceptional divisors over points. The neighborhoods may be twisted and need not come from a global conic bundle or double cover. Set

\[
q=\sum_i g(\widetilde C_i),\qquad
p=p_a(C),\qquad
\delta=\#\operatorname{Sing}C,
\]

\[
\ell=h^{1,1}(X)-h^{1,1}(Z),\qquad
G=h^{2,1}(Z)-h^{2,1}(X).
\]

**Theorem.** Every actual smoothing in this scope satisfies

\[
\boxed{G\geq1-q.}
\tag{2}
\]

In particular, all rational-normalization smoothings have \(G\geq1\), and all smoothings with \(q=1\) have \(G\geq0\). The bound applies to an arbitrary analytic smoothing arc, including an arc whose first-order free smoothing parameter vanishes.

Combined with the established bound \(G\geq2p-3\), this gives

\[
\boxed{G\geq\max\{1-q,\,2p-3\}.}
\tag{3}
\]

Since \(0\leq q\leq p\), every actual transition in this scope is nonnegative. Equality can occur only when \(p=q=1\): the dual graph is a tree and the normalization has exactly one elliptic component, with any other components rational. This is a necessary condition, not an existence claim for a crossed neutral example.

The new input is that an actual smoothing always has a nonzero holomorphic-volume period represented in an arbitrarily small neighborhood of \(C\). It is obtained at the first nonzero transverse order, using closed loops that avoid all crossings. The argument does not cap a transverse sphere at a node.

The resolution geometry and numerical inputs are taken from [the intrinsic crossing calculation](nodal-a1-curve-intrinsic-cost.md). The earlier [rational-normalization support argument](rational-normalization-smoothing-sign.md) is strengthened below by identifying the supported symplectic summand for general \(q\). The deductions in this note are pending separate independent review.

## The first nonzero transverse order

Restrict an actual smoothing component to an analytic disk with parameter \(t\), smooth away from \(t=0\). Choose a relative volume form \(\Omega_t\) whose specialization is a nowhere-zero generator of \(\omega_Y\). Such a choice exists after shrinking the disk: the relative dualizing sheaf is invertible near the central fiber, and its fiberwise one-dimensional space of sections has a generator nonzero on the central fiber.

At a smooth point of \(C\), the parametric holomorphic Morse lemma in the three normal variables puts the family into the form

\[
xy-u^2=a(s,t),\qquad a(s,0)=0,
\tag{4}
\]

where \(s\) is a coordinate on \(C\). The critical value \(a\) cannot vanish identically on every such chart: that would leave a curve of singular points in every nearby fiber. Let \(n\geq1\) be the minimum of its generic \(t\)-orders over all normalized components. On a component where the order is larger, put its order-\(n\) coefficient equal to zero.

The order and the leading coefficient, with its canonical-line transformation, are intrinsic. One way to see the latter is to write the central volume form in (4) as

\[
\Omega_0=h(s,x,y,u)\frac{dx}{x}\wedge du\wedge ds.
\]

Up to a fixed nonzero scalar depending only on the normalization of the transverse vanishing sphere, the leading squared transverse period is

\[
Q_i=h(s,0,0,0)^2 a_n(s)\,(ds)^2.
\tag{5}
\]

The central linear change of normal variables transforms the critical-value line and the residue coefficient inversely, so (5) transforms as a quadratic differential. A change of the base coordinate contributes the usual square of its derivative. Changes that move the critical curve by positive \(t\)-order do not change the leading coefficient. Equivalently, at the first nonzero transverse order the coefficient lies in the ordinary transverse \(A_1\) deformation line, and the volume form identifies that line with \(K_C^{\otimes2}\) on the smooth stratum. This uses the first nonzero transverse order, rather than the first nonzero coefficient of an arbitrary hypersurface equation.

Thus each \(Q_i\) is a well-defined holomorphic quadratic differential on the complement of the node preimages in \(\widetilde C_i\), and at least one is nonzero. The essential issue is its pole order at a node.

## The crossing does not create a pole of order above two

Near a crossing, the parametric Morse lemma in the \(x,y\) variables writes the actual family as

\[
xy=F(z,w,t),\qquad F(z,w,0)=(zw)^2.
\tag{6}
\]

We claim that, through order \(n\),

\[
F=G^2+t^nR+O(t^{n+1}),\qquad G(z,w,0)=zw,
\tag{7}
\]

with \(G\) and \(R\) holomorphic. Here \(G\) need only be a finite polynomial in \(t\); convergence of an infinite normal-form procedure is unnecessary.

Indeed, suppose inductively that

\[
F=G^2+t^mR_m+O(t^{m+1})
\]

for \(m<n\). On the punctured \(z\)-axis, use \(u=G\) as transverse coordinate. The order-\(m\) transverse critical value is \(R_m(z,0,0)\), up to sign and a nonzero unit. By the definition of \(n\), it vanishes. The same argument on the punctured \(w\)-axis gives \(R_m(0,w,0)=0\). Holomorphic continuation to the origin and

\[
(z)\cap(w)=(zw)\quad\text{in }\mathbf C\{z,w\}
\]

give \(R_m(z,w,0)=zwH_m(z,w)\). Replacing

\[
G\longmapsto G+\tfrac12t^mH_m
\]

absorbs this term and advances the induction. Terms containing a further factor of \(t\) belong to the next remainder. Starting with \(G=zw\) proves (7).

In a residue trivialization,

\[
\Omega_0=h(z,w,x,y)\frac{dx}{x}\wedge dz\wedge dw,
\qquad h(0,0,0,0)\ne0.
\]

On the punctured \(z\)-axis, \(u=G\) has \(\partial G/\partial w=z+O(t)\). Hence the order-\(n\) differential has the form

\[
Q_i=c\,h(z,0,0,0)^2R(z,0,0)\frac{(dz)^2}{z^2},
\qquad c\ne0,
\tag{8}
\]

with the analogous expression on the other branch. Consequently, if \(D_i\) is the reduced divisor of node preimages on \(\widetilde C_i\),

\[
\boxed{Q_i\in H^0\!\left(\widetilde C_i,
K_{\widetilde C_i}^{\otimes2}(2D_i)\right).}
\tag{9}
\]

The signs and units in the chosen equation affect neither the pole bound nor nonvanishing. Formula (5) supplies the intrinsic gluing on each normalized component, so no global choice of \(x,y,z,w,G\), or of a conic-bundle projection, is being assumed. Matching the two values at a node is unnecessary for the following argument.

The use of the minimum order across all components is essential. Later nonzero coefficients on another component may have higher-order poles. For example, \(F=z^2w^2+taz\) has an order-one coefficient on one branch; completing the square on the other branch produces an order-two term proportional to \(t^2a^2/w^4\). The latter is not the differential selected in (9).

## A nonzero period without a crossing cap

Choose \(i\) with \(Q_i\ne0\). Let \(\Sigma_i\) be the normalization of the compact spectral double cover of \(\widetilde C_i\) defined by

\[
\lambda^2=Q_i.
\tag{10}
\]

The cover may be disconnected. On it, \(\lambda\) is a nonzero meromorphic one-form, anti-invariant under the deck involution, with only simple poles. This follows directly from (9): a double pole of \(Q_i\) gives simple poles of \(\lambda\); a simple pole of \(Q_i\) is a branch point where \(\lambda\) is regular; and zeros of \(Q_i\) give no poles after normalization. Repeated zeros cause no difficulty.

There is a closed one-cycle \(\gamma\), avoiding all points above nodes and zeros of \(Q_i\), such that

\[
\int_\gamma\lambda\ne0.
\tag{11}
\]

If \(\lambda\) has a pole, a small circle around that simple pole already has a nonzero residue period. If it has no pole, it is a nonzero holomorphic form on a compact curve. Vanishing of all its periods would give a globally defined holomorphic primitive, which must be constant. Moving a one-cycle off a finite set preserves its period. Taking \(\gamma-\iota_*\gamma\), when needed, gives an anti-invariant cycle with twice the period.

Represent \(\gamma\) by finitely many loops on the punctured spectral cover. Over their projections to \(\widetilde C_i\), transverse \(A_1\) Milnor fibers have vanishing two-spheres. Their orientation local system is exactly the local system of choices of the square root in (10): the leading transverse period changes sign when the sphere orientation changes. Therefore each lifted closed loop carries a closed oriented sphere bundle, giving a three-cycle \(\Gamma_t\) in the smoothing. Linear combinations treat a general \(\gamma\).

This construction only uses the normal Milnor fibration over a finite one-dimensional locus disjoint from the crossings. Local fibrations and their vanishing spheres are identified on overlaps by isotopy; no global holomorphic fibration is needed. The spheres have radius tending to zero, uniformly along these compact loops. Hence \(\Gamma_t\) lies in an arbitrarily small neighborhood of \(C\) for sufficiently small \(t\).

After the harmless base change \(t=s^2\), the transverse residue calculation and integration over the loops give

\[
\int_{\Gamma_t}\Omega_t
=\kappa\,t^{n/2}\int_\gamma\lambda
+o(t^{n/2}),\qquad \kappa\ne0.
\tag{12}
\]

The error is uniform because the loops avoid the zeros and poles of the leading differential. This is the usual \(A_1\) square-root period calculation applied on compact sets, with the central volume coefficient already incorporated in (5). By (11), the left side is nonzero for all sufficiently small nonzero \(t\).

We have proved the local statement needed below:

**Period lemma.** Every actual smoothing in the stated crossing scope has a three-cycle supported arbitrarily close to the singular curve whose period against the global holomorphic volume form is nonzero.

In particular, the cycle is nonzero in the homology of the compact smooth fiber. At no stage was a sphere required to collapse at a node; even when a useful spectral period surrounds branch points above nodes, its representing loop stays a fixed positive distance from them before \(t\) tends to zero.

## The supported symplectic summand

Use the adapted crepant resolution from the intrinsic calculation; passage to it changes neither Hodge number. Put \(E=f^{-1}(C)\) and \(U=X\setminus E\). The normalized surface components of \(E\) are ruled over the \(\widetilde C_i\), up to point blowups. Their intersections and conductor curves over the crossings are rational.

A proper hyperresolution and the weight filtration give

\[
\dim\operatorname{Gr}^W_3H^3(E,\mathbf Q)=2q.
\tag{13}
\]

Only the degree-three cohomology of the normalized surface components contributes weight three in total degree three; the curve and point terms contribute lower weights. Alexander duality and strictness of mixed Hodge structures therefore imply

\[
\dim K\leq2q,\qquad
K=\ker\bigl(H^3(X,\mathbf Q)\longrightarrow H^3(U,\mathbf Q)\bigr).
\tag{14}
\]

These are the same support and weight mechanisms as in the earlier rational-normalization argument. The underlying formalism is [Deligne, *Théorie de Hodge III*, §8](https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf), together with [the strictness theorem in *Théorie de Hodge II*, §2.3](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf).

There is also a concrete \(2q\)-dimensional nondegenerate subspace of \(K\). Take a one-cycle in each \(\widetilde C_i\), avoiding the finitely many node preimages, and sweep the exceptional \(\mathbf P^1\) over it. Equivalently, apply the divisor Gysin map to a base class in \(H^1(\widetilde C_i)\), represented away from these preimages. The self-pairing of two such classes is

\[
\langle j_{i*}\alpha,j_{i*}\beta\rangle_X
=-2\langle\alpha,\beta\rangle_{\widetilde C_i}.
\tag{15}
\]

Indeed, the divisor normal bundle has degree \(-2\) on a general exceptional fiber, by adjunction and \(K_X=0\). Representatives on different normalized components are disjoint, so their mutual pairing is zero. This argument takes place off the conductor and applies also to a nonnormal exceptional surface.

The direct sum of the pairings (15) is nondegenerate. Thus its Gysin image is injective, lies in \(K\), and has dimension \(2q\). Together with (14), this proves

\[
\boxed{\dim K=2q\quad\text{and }K\text{ is symplectic}.}
\tag{16}
\]

Consequently the image of exterior homology

\[
V=\operatorname{im}\bigl(H_3(U,\mathbf Q)\longrightarrow H_3(X,\mathbf Q)\bigr)
\]

is the annihilator of \(K\), and is a nondegenerate symplectic space of dimension

\[
\dim V=b_3(X)-2q.
\tag{17}
\]

Here Poincaré duality identifies the annihilator statement with the restriction kernel in (14). This identifies the nondegenerate part of the exterior image; a dimension bound on an arbitrary possibly degenerate image would not suffice.

## Transport and the Hodge inequality

Represent a symplectic basis of \(V\) by compact cycles in \(U\). Choose a sufficiently small neighborhood of \(E\) disjoint from all these representatives. The smoothing is a smooth proper family on the resulting compact exterior, so the cycles transport to \(Z\), retaining their intersection matrix. Their span \(V_t\subset H_3(Z,\mathbf Q)\) is symplectic of dimension \(b_3(X)-2q\).

By the period lemma, for sufficiently small \(t\) there is a nonzero class \([\Gamma_t]\) supported in the complementary singularity neighborhood. It has zero intersection with every transported exterior cycle. Thus the symplectic orthogonal complement \(V_t^\perp\) is nonzero. A nonzero symplectic vector space has dimension at least two, so

\[
b_3(Z)\geq b_3(X)-2q+2.
\tag{18}
\]

Using \(b_3=2h^{2,1}+2\) proves (2).

Finally the intrinsic identity

\[
\ell+G=2(p+\delta-1)
\]

gives the sharper loss bound

\[
\boxed{\ell\leq2(p+\delta-1)+q-1.}
\tag{19}
\]

For rational normalization this is \(\ell\leq2(p+\delta-1)-1\), and for a rational tree it becomes

\[
\boxed{\ell\leq2\delta-3.}
\tag{20}
\]

## Remaining boundary

The low-genus sign issue is resolved within the exact analytic scope (1), subject to independent review of the new proof. The argument neither constructs a smoothing from a quadratic differential nor asserts that a first-order section integrates. It starts with an actual smoothing and extracts its first nonzero transverse order.

Neutrality remains possible only in the elliptic-normalization tree case. The result does not decide whether an example with genuine crossings and \(G=0\) exists. More general ADE enhancements, additional point singularities, exceptional divisors over points, and other analytic crossing equations require separate local pole and support analyses. No assertion here extends the pole bound (9) to such singularities.
