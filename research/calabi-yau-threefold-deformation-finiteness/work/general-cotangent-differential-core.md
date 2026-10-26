# Cotangent differential core and residual group

Date: 2026-10-27. Status: new restrictions on an actual all-Schur-MCM cotangent tower, together with a geometric quotient sector beyond cones. The deductions await independent mathematical review. The remaining positive-dimensional residual groups are not excluded, and the general finite Jacobian detector remains unproved.

This continues the [Jacobian differential detector](general-cotangent-tower-stabilization.md). The two companion results developed in this continuation are [cotangent depth and local Q-factoriality](general-cotangent-picard.md) and [logarithmic extension on an actual crepant resolution](general-crepant-logarithmic-connection.md). The reduction below uses their proved conclusions while retaining the cotangent origin of every module and cover.

## Result

Let \((X,p)\) be a locally algebraic complex Gorenstein canonical threefold germ, and work over its analytic local ring \(R\). Put

\[
E=\Omega_X^{[1]},\qquad
E_{a,b}=\mathbb S_{(a+b,b,0)}^{[\ ]}E.
\tag{DC1}
\]

Assume every \(E_{a,b}\) is MCM. Let

\[
H\subseteq\mathrm{SL}(V),\qquad \dim V=3,
\tag{DC2}
\]

be the reductive group of the semisimple trace quotient of the actual cotangent tensor category.

Then either the germ is a finite quotient of a smooth germ, or the connected group \(H^0\) acts irreducibly on \(V\), and

\[
\boxed{H^0=\mathrm{SL}_3\quad\text{or}\quad H^0\simeq\mathrm{SO}_3}
\tag{DC3}
\]

in the indicated faithful three-dimensional representations. In the first case \(H=\mathrm{SL}_3\). In the second case the component group has order at most three, because

\[
N_{\mathrm{SL}_3}(\mathrm{SO}_3)=\mu_3\,\mathrm{SO}_3.
\tag{DC4}
\]

No isolatedness assumption is needed for this group reduction. Its main geometric ingredients are:

* \(E\) MCM already forces local analytic Q-factoriality.
* A free direct summand of the reflexive cotangent module of a klt threefold forces quotient uniformization.
* Consequently, a rank-one cotangent summand together with \(E\) MCM also forces quotient uniformization.
* The all-Schur-MCM property ascends along the finite component-group cover constructed from the actual tensor category.

These statements remove toric, block-reducible, and disconnected imprimitive residual representations from a hypothetical counterexample. They do not prove that the two groups in (DC3) cannot occur.

## Cotangent depth and divisor class

The [Picard theorem](general-cotangent-picard.md#nonisolated-threefold) gives

\[
\boxed{E\text{ MCM at }p\Longrightarrow (X,p)\text{ analytically Q-factorial}.}
\tag{DC5}
\]

Its additional input is intrinsic to the cotangent sheaf. The \(d\log\) cocycle of a punctured line bundle lies in the first cohomology of \(E\), which vanishes by depth three. The resulting line connection has a closed reflexive two-form as curvature. Degree-two reflexive Poincaré exactness removes that curvature; finite regional monodromy then makes the line bundle torsion. In the nonisolated case, one first takes a reflexive power invertible on the quotient puncture. The companion note proves these steps and their analytic and algebraic scope.

Thus the rank-one conclusion does not require a general finiteness theorem for rank-one MCM modules. It comes from the actual differential and its scalar curvature.

## Free cotangent summand

We use the following local statement, which does not require MCM.

**Lemma.** Let \((Z,z)\) be a locally algebraic klt germ. If there are sections

\[
\alpha\in\Omega_Z^{[1]},\qquad v\in T_Z,
\qquad \alpha(v)=1,
\tag{DC6}
\]

then the vector field \(v\) does not vanish at \(z\). Hence the germ splits analytically as a smooth curve times a normal germ. In dimension three, the latter germ is a klt surface, so \((Z,z)\) is a quotient singularity.

**Proof.** Suppose instead that \(v(\mathfrak m_z)\subseteq\mathfrak m_z\). The local flow of \(v\) fixes \(z\), so it lifts to the blowup of \(\mathfrak m_z\). Resolve that blowup functorially. This gives a smooth space \(\widetilde Z\) with a nonempty divisor over \(z\), and a lifted regular vector field \(\widetilde v\) tangent to each such divisor. The use of functorial resolution to lift vector fields is the same one appearing in the proof of [Greb–Kebekus–Kovács–Peternell, Theorem 6.1](https://www.numdam.org/item/10.1007/s10240-011-0036-0.pdf#page=17).

The reflexive one-form \(\alpha\) pulls back to a regular one-form \(\widetilde\alpha\). For any smooth exceptional component \(D\) mapping to \(z\), functorial pullback through the constant map \(D\to\{z\}\to Z\) gives

\[
\widetilde\alpha|_{T_D}=0.
\tag{DC7}
\]

Here one uses pullback even when the image lies in the singular locus, and its composition law: [Kebekus, Theorem 1.3 and Remark 1.4](https://arxiv.org/pdf/1210.3255#page=3). Since \(\widetilde v\) is tangent to \(D\), the contraction \(\widetilde\alpha(\widetilde v)\) vanishes there. It equals the constant one on the dense open set where the resolution is an isomorphism, hence everywhere. This is a contradiction.

Thus \(v(z)\ne0\). Embed the germ in a smooth ambient space and lift the coefficients of the derivation to a holomorphic ambient vector field preserving the defining ideal. Its nonvanishing local flow straightens to translation in one coordinate, and invariance of the germ under that flow yields the product decomposition. Normality and the klt property descend to the transverse factor. A klt surface germ is a finite quotient of a smooth surface; taking its product with the smooth curve gives the threefold quotient. \(\square\)

A free cotangent summand supplies exactly (DC6): its inclusion is \(\alpha\), and its projection belongs to \(\operatorname{Hom}(\Omega_Z^{[1]},\mathcal O_Z)=T_Z\).

For an isolated singular germ of dimension at least two, the same lemma shows that no free cotangent summand is possible at all. A nonzero vector field at the marked point would move that isolated singular point under its flow.

## Rank-one cotangent summand

Suppose \(E\) is MCM and

\[
E\simeq L\oplus F,\qquad \operatorname{rank}L=1.
\tag{DC8}
\]

By (DC5), some reflexive power satisfies \(L^{[m]}\simeq R\). Form the associated cyclic cover algebra

\[
S=\bigoplus_{i=0}^{m-1}L^{[i]},
\tag{DC9}
\]

with multiplication induced by the chosen trivialization. On the smooth locus it is a finite étale cyclic torsor trivializing \(L\). Reflexive extension gives its finite normal quasi-étale cover of the germ. Normality follows from the height-one intersection argument, as in the [finite tensor-cover construction](general-reflexive-connection-extension.md#finite-tensor-type-and-finite-cover).

On a connected component upstairs, reflexive pullback identifies the cotangent module with the reflexive pullback of \(E\). It therefore has a free rank-one summand. The cover is klt, so the lemma makes it a quotient germ. Composing its finite smooth quasi-étale cover with the cyclic map gives a finite smooth quasi-étale cover of \(X\); equivalently, \(X\) is a quotient germ. One may pass to the Galois closure and use purity over the smooth intermediate cover to obtain an ordinary finite-group quotient presentation.

Consequently

\[
\boxed{
E\text{ MCM and decomposable in rank three}
\Longrightarrow X\text{ is a quotient germ}.
}
\tag{DC10}
\]

This uses the cotangent summand itself. It is not a statement about arbitrary decomposable rank-three modifying modules.

## Component cover

The positive henselian tensor category admits a tensor section from \(\operatorname{Rep}(H)\), by the construction already used in [reflexive tensor finiteness](general-reflexive-connection-extension.md#finite-tensor-type-and-finite-cover). Restricted to \(X_{\mathrm{reg}}\), that section defines a principal \(H\)-bundle whose associated bundle for \(V\) is the actual cotangent bundle.

Set \(G=H/H^0\). Applying the tensor section to the finite regular algebra \(\mathbf C[G]\) gives a finite reflexive algebra \(S\) and a finite quasi-étale cover \(q:Y\to X\). On the smooth locus its pullback reduces the principal bundle to \(H^0\). The algebra \(S\), as an \(R\)-module, lies in the actual cotangent tensor category.

Every cotangent Schur module upstairs remains MCM. Indeed, descent on the étale locus and reflexive extension give

\[
q_*\mathbb S_{(a+b,b,0)}^{[\ ]}\Omega_Y^{[1]}
\simeq
\bigl(S\otimes_R E_{a,b}\bigr)^{**}.
\tag{DC11}
\]

The right side is a tensor object and hence MCM by hypothesis. For a finite local extension of equal-dimensional local rings, the MCM property of a finite module is the same over the two rings: a parameter ideal downstairs remains an ideal of definition upstairs, so the relevant local-cohomology groups agree. Henselian decomposition handles any separate connected components.

If \(V|_{H^0}\) were reducible, complete reducibility in dimension three would give a one-dimensional summand. The associated bundle upstairs, and then its reflexive extension, would be a rank-one direct summand of \(\Omega_Y^{[1]}\). Equation (DC11) supplies the MCM hypothesis for that cotangent module, so (DC10) makes \(Y\), and then \(X\), a quotient germ.

Thus \(H^0\) acts irreducibly whenever \(X\) is not a quotient. This argument does not identify the entire residual tensor category after arbitrary finite base change. It only uses an actual associated-bundle decomposition and MCM ascent for this particular tensor-generated cover. No ascent of a smooth projective crepant resolution is asserted.

## Remaining connected group

For an irreducible faithful three-dimensional representation, the connected center of \(H^0\) acts by scalars. The determinant-one condition makes this connected scalar subgroup trivial. Hence \(H^0\) is semisimple. A faithful irreducible representation of dimension three of a connected semisimple complex group is either the standard representation of \(\mathrm{SL}_3\), or the symmetric-square representation of \(\mathrm{SL}_2\), whose image is \(\mathrm{SO}_3\). This proves (DC3).

If \(H^0=\mathrm{SL}_3\), inclusion in \(\mathrm{SL}_3\) gives \(H=\mathrm{SL}_3\). If \(H^0=\mathrm{SO}_3\), any normalizing matrix preserves its unique invariant quadratic form up to scalar. Writing it as a scalar times an orthogonal matrix and imposing determinant one gives (DC4). Thus \(H\) is either \(\mathrm{SO}_3\) or \(\mu_3\mathrm{SO}_3\).

The surviving infinite towers have specific consequences. In the \(\mathrm{SL}_3\) case, each \(E_{a,b}\) is indecomposable, and the height-\(d\) tower has \((d+1)(d+2)/2\) indecomposable types. In the connected \(\mathrm{SO}_3\) case, its types are \(M_0,M_1,\ldots\), with

\[
\operatorname{rank}M_j=2j+1,\qquad
E\simeq M_1,\qquad
M_1\mathbin{\widehat\otimes}M_j
\simeq M_{j-1}\oplus M_j\oplus M_{j+1}
\quad(j\geq1).
\tag{DC12}
\]

The height-\(d\) category then contains exactly \(M_0,\ldots,M_d\). These are conditional descriptions of the actual tensor category of a hypothetical nonquotient all-Schur-MCM germ. They do not construct such a germ or show that these fusion rules are geometrically realizable.

## Actual crepant geometry

The [crepant logarithmic-connection theorem](general-crepant-logarithmic-connection.md#result) gives a separate direct quotient mechanism. If a projective smooth crepant resolution of an isolated germ has one smooth reduced exceptional divisor, a punctured tangent connection forces that divisor to be \(\mathbf P^2\) with normal bundle \(\mathcal O(-3)\), and the germ is the scalar \(\mu_3\) quotient. If the smooth resolution is nontrivial and small, a punctured tangent connection is impossible.

The new geometric step is on the actual resolution. A suitable polarization makes the canonical Atiyah extension of a smooth rational exceptional surface generically ample. Its negative-normal twists then have no polar connection coefficients. This forces logarithmic extension, and the restricted Atiyah class yields Chern identities strong enough to force \(\mathbf P^2\). The argument does not specialize an arbitrary polar connection to a normal cone.

In particular these geometric sectors cannot realize either residual group in (DC3). For a reducible or singular exceptional divisor, the polar filtration involves logarithmic tangent sheaves along intersection curves or orbifold Chern corrections. The companion proof does not control those terms.

## Differential core boundary

The [Jacobian detector](general-cotangent-tower-stabilization.md#equivalent-detection-condition) still gives, under the punctured connection,

\[
X\text{ quotient}
\Longleftrightarrow
J_\omega\not\subseteq I_D,
\qquad
I_D=\{f:P(f)\in\mathfrak m\text{ for all }P\in D_R\}.
\tag{DC13}
\]

At an isolated hypothetical nonquotient point, \(I_D=\mathfrak m\), and all positive-order residual covariant jets of every function vanish. Q-factoriality and the group reduction above do not yet contradict that possibility for \(\mathrm{SL}_3\) or \(\mathrm{SO}_3\).

The MCM property of the filtered operator modules controls dual principal parts and certain derived operator functors with coefficient \(R\). It should not be promoted to exactness with every coefficient module. In particular the coefficient \(\mathfrak m\), or a finite-length quotient supported at the singular point, retains information discarded by reflexive tensor products. No such exactness or differential-simplicity conclusion is assumed here.

The remaining problem is therefore narrower but still general: exclude these two connected cotangent tensor groups using the actual singular or reducible crepant fiber, or force a scalar differential operator to detect one Jacobian coefficient. The present results supply neither implication in full generality.

Continuation on 2026-10-27: [the irreducible residual theorem](general-cotangent-irreducible-residual.md) extends I_D=𝔪 to nonisolated germs and classifies the transferred formal connection: SL₃ gives a flat model and SO₃ a space form. This is residual tensor data and does not identify the actual germ's formal coordinates. The [orthogonal geometric restriction](general-cotangent-orthogonal-residual.md) treats actual isotropic lines and parallel Ricci tensors. The [one-prime theorem](general-crepant-exceptional-boundary.md) uses cotangent MCM alone to force a scalar quotient for any integral isolated exceptional prime on a smooth projective crepant resolution, without assuming the prime smooth or normal.
