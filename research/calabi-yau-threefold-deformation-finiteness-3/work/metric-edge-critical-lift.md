# A critical point in every holomorphic edge lift

Date: 2026-11-01. Status: a new obstruction in an actual complete Ricci-flat example, with a direct proof. It is not a compact Calabi–Yau counterexample or an obstruction to local analytic realization.

## Result

The [product-edge solver](metric-edge-product.md) applies to actual biholomorphic products with uniformly comparable metrics. A generic singular tangent cone of the form \(\mathbf C\times(\mathbf C^2/\Gamma)\) does not by itself produce a holomorphic axial submersion on the smooth approximating balls. The failure occurs for a known complete Ricci-flat Kähler metric, not only for an abstract varying complex structure.

Let \(g\) be Yang Li's complete Calabi–Yau metric on \(\mathbf C^3\), and put

\[
q(x)=x_1^2+x_2^2+x_3^2,
\qquad g_R=R^{-2}g.
\tag{1}
\]

The pointed spaces \((\mathbf C^3,g_R,0)\) converge as \(R\to\infty\) to \(\mathbf C\times(\mathbf C^2/\mathbf Z_2)\). In the convergence used in Li's construction, the first coordinate is the limit of \(q/R\). The metric is complete and Ricci-flat, and the rescaled balls are uniformly noncollapsed.

**Theorem 1.** Suppose \(R_i\to\infty\) and \(F_i\) is holomorphic on \(B_g(0,R_i)\), with

\[
\delta_i:=
\sup_{B_g(0,R_i)}\left|F_i-\frac{q}{R_i}\right|
\longrightarrow0.
\tag{2}
\]

Then \(F_i\) has a critical point \(x_i\) for every sufficiently large \(i\), and these points can be chosen so that

\[
\frac{d_g(0,x_i)}{R_i}\longrightarrow0.
\tag{3}
\]

Consequently a uniform approximation to the axial cone coordinate cannot be a holomorphic submersion on the whole approximating unit ball. In particular, it cannot be the axial projection of a compatible biholomorphic product there. Here “compatible” includes the uniform convergence in (2); the theorem makes no claim about arbitrary product coordinates unrelated to the cone splitting.

Uniform comparison to a product metric removes that last qualification: Theorem 2 below excludes such products even without specifying their axial marking.

## The complete metric input

The source is [Yang Li, *A new complete Calabi–Yau metric on* \(\mathbf C^3\), Inventiones mathematicae 217 (2019), 1–34](https://doi.org/10.1007/s00222-019-00861-w). The published numbering is used throughout. Theorem 1.1 supplies the actual complete metric. With

\[
H=\sum_j|x_j|^2,
\qquad \eta=|q|^2,
\]

Lemma 5.1 gives, for the approximate metric outside a fixed compact set,

\[
d(0,x)\asymp \eta^{1/2}+H^{1/4}
=|q(x)|+|x|^{1/2}.
\tag{4}
\]

Theorem 6.6 and Proposition 6.8 transfer this large-scale comparison to the actual Calabi–Yau metric. Enlarging the constant across the fixed compact set, the only distance estimate needed below is

\[
d_g(0,x)\le C\bigl(1+|q(x)|+|x|^{1/2}\bigr).
\tag{5}
\]

Proposition 5.6 identifies the product cone for the approximate metric, and Corollary 6.9 transfers its asymptotics to the actual metric. The comparison map in §5.1 preserves the \(q\) coordinate, so after distance rescaling it becomes \(q/R\). These are inputs from the published source. The persistence statement in Theorem 1 is the elementary argument given below, not a theorem attributed to Li.

Li also gives the associated algebraic degeneration immediately after Proposition 5.6. In the notation here, set

\[
z=\frac{q(x)}{R},\qquad v=\frac{x}{R^2}.
\]

Its image satisfies

\[
q(v)=R^{-3}z.
\tag{6}
\]

Thus \(\{q(v)=t z\}\subset\mathbf C_z\times\mathbf C_v^3\), for \(t\ne0\), is smooth and isomorphic to \(\mathbf C^3\), whereas its central fiber is the product \(\mathbf C_z\times\{q(v)=0\}\). The first projection of a nonzero fiber has a critical point at the origin. Formula (6) is a concrete example of why smoothness of the approximating total space and product structure of the limit do not force the projection to remain a submersion.

## Persistence of the critical point

**Proof of Theorem 1.** Choose \(r>0\) sufficiently small that \(4Cr^2<1/2\), where \(C\) is from (5). For \(|y|<2r\), put \(x=\sqrt{R_i}\,y\). Since \(|q(y)|\le |y|^2\),

\[
\begin{split}
\frac{d_g(0,\sqrt{R_i}\,y)}{R_i}
&\le C\left(R_i^{-1}+|q(y)|
+R_i^{-3/4}|y|^{1/2}\right)\\
&<1
\end{split}
\tag{7}
\]

for all sufficiently large \(i\). The holomorphic functions

\[
G_i(y)=F_i(\sqrt{R_i}\,y)
\tag{8}
\]

are therefore defined on the fixed Euclidean ball \(B(0,2r)\), and (2) gives

\[
\|G_i-q\|_{L^\infty(B(0,2r))}\le\delta_i\longrightarrow0.
\tag{9}
\]

Write \(E_i=G_i-q\). Interior Cauchy estimates imply, on \(\overline{B(0,r)}\),

\[
\sup|\partial E_i|+\sup|\partial^2E_i|
\le C_r\delta_i.
\tag{10}
\]

For large \(i\), the map

\[
T_i(y)=-\tfrac12\partial E_i(y)
\tag{11}
\]

sends \(\overline{B(0,r)}\) into itself and has Lipschitz constant less than \(1/2\). Identify the complex coordinate gradient in (11) with a vector in \(\mathbf C^3\). The contraction theorem produces \(y_i=T_i(y_i)\), with \(|y_i|\le C_r\delta_i\). Hence

\[
\partial G_i(y_i)=2y_i+\partial E_i(y_i)=0.
\tag{12}
\]

Since the change of coordinates in (8) is invertible, \(x_i=\sqrt{R_i}\,y_i\) is a critical point of \(F_i\). Moreover (7) yields

\[
\frac{d_g(0,x_i)}{R_i}
\le C'\left(R_i^{-1}+\delta_i^2
+R_i^{-3/4}\delta_i^{1/2}\right)\longrightarrow0.
\tag{13}
\]

This proves (3). The Hessian in (10) also shows that the critical point is nondegenerate for large \(i\). ∎

The hypothesis can be imposed on any fixed positive-radius ball in the rescaled metrics: shrinking \(r\) in (7) gives the same conclusion. No rate in (2), no derivative estimate for the GH convergence, and no prescribed polynomial growth of \(F_i\) are required. The fixed Euclidean ball after the \(\sqrt{R_i}\) substitution detects a vanishing-cycle region that disappears in the macroscopic metric limit.

## Obstruction without a marked coordinate

The same example excludes a uniformly nondegenerate holomorphic coordinate, whether or not it was initially identified with the cone axis.

**Theorem 2.** Fix \(r_0>0\). There do not exist holomorphic functions \(F_i\) on \(B_{g_{R_i}}(0,r_0)\), for \(R_i\to\infty\), with fixed constants \(c,C>0\) such that

\[
c\le |dF_i|_{g_{R_i}}\le C
\tag{14}
\]

everywhere on these balls. Consequently there are no domains \(D_i\supset B_{g_{R_i}}(0,r_0)\) admitting biholomorphisms to products \(\Delta\times V_i\) for which

\[
A^{-1}\bigl(|dz|^2+k_i\bigr)
\le g_{R_i}\le
A\bigl(|dz|^2+k_i\bigr)
\tag{15}
\]

under the identification, with \(A\) independent of \(i\). Here \(k_i\) is any Hermitian metric on the complex surface \(V_i\), and the disc factor carries its fixed Euclidean metric.

**Proof.** Subtract \(F_i(0)\). The upper bound in (14) makes the functions uniformly bounded and Lipschitz on a fixed smaller ball. Their Lipschitz constants on that smaller ball follow by integrating along minimizing geodesics, which remain in the original ball. Pointed GH compactness gives, after passage to a subsequence, a locally Lipschitz limit \(F_\infty\) on a neighborhood of the vertex in

\[
Z=\mathbf C\times(\mathbf C^2/\{\pm1\}).
\]

Li's asymptotic comparison and metric decay give smooth Kähler convergence on compact subsets of the regular locus. Concretely, the embedded hypersurfaces in (6) converge smoothly wherever \(v\ne0\), and the rescaled ansatz potentials converge there to \(|z|^2/2+|v|\); the correction terms converge smoothly to zero by the estimates in §6.2 and Proposition 6.8. A direct statement of this smooth convergence for the scaled model metrics is also given in [Székelyhidi, *Uniqueness of some Calabi–Yau metrics on* \(\mathbf C^n\), arXiv:1906.11107v1, §4.2, Step 1, p. 18](https://arxiv.org/pdf/1906.11107v1#page=18). In particular \(F_\infty\) is holomorphic on the regular locus; local elliptic estimates for the holomorphic, hence harmonic, functions give smooth convergence and pass the lower differential bound in (14) there.

Lift \(F_\infty\) to the local flat cover \(\mathbf C_z\times\mathbf C_u^2\). The lift \(\widetilde F\), initially defined off \(\{u=0\}\), extends holomorphically over that codimension-two set by Hartogs extension. It agrees with the continuous metric limit and is invariant under

\[
(z,u)\longmapsto(z,-u).
\]

Thus its transverse derivative vanishes along \(u=0\). The limiting lower bound for its differential extends to the origin by continuity in the flat cover, so

\[
\partial_z\widetilde F(0,0)\ne0.
\tag{16}
\]

It remains to identify the limit seen under the substitution in (8). Li's comparison map has the form

\[
\Psi_R(x)=\left(\frac{q(x)}R,\frac{w(x)}{R^2}\right),
\qquad
|w(x)|^2=\sqrt{|x|^4-|q(x)|^2},
\qquad w(sx)=s\,w(x)
\tag{17}
\]

for real \(s>0\), with the transverse map continued by zero across the vanishing cycles. The norm and homogeneity identities follow directly from the map of Lemma 5.4; the transverse target is the quadric model of \(\mathbf C^2/\{\pm1\}\). Lemma 5.3 moves points out of the shrinking region within the same \(q\)-fiber, at a rescaled distance tending uniformly to zero on bounded balls. Together with Proposition 5.6, this makes (17) a GH comparison through that region as well as on regular compact subsets. Therefore, uniformly on a fixed small Euclidean \(y\)-ball,

\[
\Psi_{R_i}(\sqrt{R_i}\,y)
=\bigl(q(y),R_i^{-3/2}w(y)\bigr)
\longrightarrow(q(y),0).
\tag{18}
\]

The uniform Lipschitz convergence gives

\[
F_i(\sqrt{R_i}\,y)\longrightarrow h(q(y)),
\qquad h(z)=\widetilde F(z,0).
\tag{19}
\]

The function on the right has a critical point at zero with complex Hessian \(2h'(0)I\), which is nonsingular by (16). Interior Cauchy estimates and the same contraction argument as before, with the invertible Hessian in place of \(2I\), force a nearby critical point of \(F_i(\sqrt{R_i}\,\cdot)\). This contradicts (14).

Finally, the axial projection of any product in (15) is holomorphic and its differential has a uniform upper and lower norm bound in \(g_{R_i}\). This would supply the forbidden functions. ∎

Theorem 2 uses smooth regular-locus convergence in addition to the distance estimate needed for Theorem 1. It excludes a uniform product comparison through the discriminant point; it does not exclude products near a nonzero axial value or a generic-edge statement allowing exceptional axial points. Since \(\mathbf C^3\) itself is a holomorphic product, the uniform metric comparison and fixed rescaled ball in (15) are essential to the assertion.

## A relative operator alternative

Away from critical fibers, a genuine holomorphic submersion need not be a holomorphic product. There is an elementary operator replacement for the product hypothesis, but it requires control of variation in the base direction.

Suppose \(f:D\to\Delta\) is a holomorphic submersion with a smooth horizontal splitting and uniformly equivalent total and split \(L^2\) norms. Write its Dolbeault operator as

\[
\bar\partial_{\rm tot}=D_v+d\bar z\wedge H.
\tag{20}
\]

Here \(D_v\) is the vertical Dolbeault operator and \(H_q\) acts on vertical degree \(q\), including the bracket terms of the horizontal lift. Integrability says \(D_vH_q=H_{q+1}D_v\); replacing \(H_q\) by ordinary coefficient differentiation would generally lose this identity.

Assume the following data, with uniform bounds and compatible graph domains:

* Fiberwise scalar solution operators \(S\) and Bergman projections \(P\), satisfying
    \[
    D_vSa=a\quad(D_va=0),\qquad
    SD_vb=(I-P)b,\qquad \|S\|\le C_S.
    \]
* A bounded commutator on closed vertical one-forms,
    \[
    B=H_0S-SH_1,\qquad \|B\|\le C_B.
    \]
* A right inverse \(R\), with \(\|R\|\le C_R\), for the induced base operator \(H_0\) on the field \(E_z=\ker D_v\) of fiberwise holomorphic functions.

For closed total data \(a+d\bar z\,b\), closedness gives \(D_va=0\) and \(H_1a=D_vb\). Hence

\[
r=b-H_0Sa=Pb-Ba\in E,
\qquad u=Sa+Rr
\tag{21}
\]

satisfy

\[
\bar\partial_{\rm tot}u=a+d\bar z\,b,
\qquad
\|u\|\le C_S\|a\|
+C_R\bigl(\|b\|+C_B\|a\|\bigr).
\tag{22}
\]

For smooth data this follows directly from (20)–(21). The full maximal-domain assertion follows when smooth closed data form a compatible graph core and the stated identities extend there. This density condition is part of the package, not an automatic consequence of smooth fibers.

There is no axial derivative of the data in (22). Nevertheless a transverse degree-one gap alone supplies neither the commutator bound nor the base solver, and the shrinking critical region in Theorems 1–2 lies outside the submersion hypothesis. This reduction identifies a possible variation estimate; it does not produce that estimate from GH splitting or solve the critical-fiber problem.

## Consequence for the realization route

The limit in this example is already an affine analytic space. The obstruction therefore concerns a proposed intermediate product construction, not analytic realization itself. It also leaves open products away from a shrinking neighborhood of the critical point, fibrations allowing controlled critical fibers, and direct transverse estimates that do not require an everywhere nonvanishing axial differential.

In particular, the Ricci-flat equation and noncollapse cannot alone justify the following chain:

\[
\text{a product edge cone}
\ \Longrightarrow\ 
\text{a holomorphic axial submersion on its approximating ball}
\ \Longrightarrow\ 
\text{a compatible biholomorphic product}.
\tag{23}
\]

The first implication already fails in Theorem 1, and Theorem 2 excludes uniform metric comparison to an unmarked product through this critical region. The sufficient product theorem remains valid whenever its actual product hypothesis is independently supplied. For the general realization program, a more appropriate replacement must tolerate critical fibers or estimate the Dolbeault complex directly through the shrinking region.

The example is noncompact, and no assertion is made here that it occurs as a bubble in the specified compact projective Calabi–Yau class. It does not disprove an argument using additional compact-global information, the existence of local \(\bar\partial\) estimates, or the deformation-finiteness proposition.
