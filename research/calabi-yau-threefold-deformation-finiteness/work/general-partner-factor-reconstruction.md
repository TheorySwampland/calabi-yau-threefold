# Reconstruction from a volume carrying stable factor

Date: 2026-10-23. Status: a new sufficient reconstruction theorem for global stable factor families, with an equivalence-producing mass reduction. Its hypotheses do not follow for every Harder–Narasimhan factor, and no global optimized-mass bound or infinite partner collection is obtained. The new deductions await independent review.

Subsequent update: [the factor-deformation determinant theorem](general-factor-deformation-selection.md) represents generically vanishing excess by a self-dual torsion sheaf of pure codimension one. Its effective determinant has nonpositive ample degree only when the excess vanishes, giving a numerical criterion for the reconstruction below. A local three-Calabi–Yau model retains divisorial excess despite unique HN gluing and an orthogonal point-like middle family; the necessary global determinant control remains open.

The [three-form obstruction](general-partner-mass-selection.md#a-factor-must-retain-three-dimensional-variation) forces at least one sufficiently well-defined factor family to retain three-dimensional variation. The theorem below reconstructs an actual equivalence when that variation has the minimum possible deformation dimension away from a subset of codimension at least two. Pairwise Ext orthogonality is a conclusion. A factor that fails reconstruction must therefore have excess deformation along a divisor, have excess deformation generically, or fail the stated global or injectivity hypothesis.

## Reconstruction theorem

Let \(X,Y\) be smooth connected complex projective threefolds with
\[
K_X\simeq\mathcal O_X,\qquad K_Y\simeq\mathcal O_Y,
\qquad H^1(Y,\mathcal O_Y)=0.
\tag{1}
\]
Let \(A\in\operatorname{Perf}(X\times Y)\), put \(A_y=A|_{X\times\{y\}}\), and write
\[
F=\Phi_A:D^b(Y)\longrightarrow D^b(X).
\]
Fix a Bridgeland stability condition \(\sigma\) on \(D^b(X)\). Assume:

* Every \(A_y\) is \(\sigma\)-stable, and all these objects have the same phase.
* \(A_y\not\simeq A_z\) for distinct points \(y,z\).
* The relative Atiyah-class three-form \(\theta_A(\omega_X)\in H^0(Y,\Omega_Y^3)\) is nonzero, for a nonzero \(\omega_X\in H^0(X,\Omega_X^3)\).
* The closed excess-deformation locus
    \[
    B=\{y\in Y:\dim\operatorname{Ext}^1_X(A_y,A_y)>3\}
    \tag{2}
    \]
    has codimension at least two; the empty locus is allowed.

**Theorem.** Under these hypotheses, \(F\) is an equivalence. In particular, all fibers have self-Ext dimensions \((1,3,3,1)\), and
\[
R\operatorname{Hom}_X(A_y,A_z)=0\qquad(y\ne z).
\tag{3}
\]

No sheaf hypothesis or a priori identification with an entire stable-object moduli component is imposed. No full numerical support property or mass–Hom bound is used in this theorem.

### Diagonal Ext algebra

The three-form is a nonzero scalar multiple of a nowhere vanishing volume form on \(Y\). Its value at \(y\), up to a fixed nonzero normalization, is the alternating trace of the triple Yoneda product of the Kodaira–Spencer map
\[
\kappa_y:T_yY\longrightarrow\operatorname{Ext}^1_X(A_y,A_y).
\tag{4}
\]
Thus \(\kappa_y\) is injective everywhere. In particular, the self-Ext dimension in (2) is always at least three.

The functor map
\[
\operatorname{Ext}^{\bullet}_Y(k(y),k(y))
=\bigwedge\nolimits^{\bullet}T_yY
\longrightarrow\operatorname{Ext}^{\bullet}_X(A_y,A_y)
\tag{5}
\]
is multiplicative, and its degree-one component is (4). This identification follows by applying the relative Fourier–Mukai functor to first-order point deformations; the sheaf statement and its base-change proof appear in [Bridgeland, *Equivalences of triangulated categories and Fourier–Mukai transforms*, arXiv:math/9809114v2, Lemma 4.4](https://arxiv.org/pdf/math/9809114v2#page=7). The same argument applies to perfect families.

For \(y\notin B\), (4) is an isomorphism. The degree-three component of (5) is nonzero by the three-form assumption, hence is an isomorphism between one-dimensional spaces. If a degree-two class mapped to zero, its product with every degree-one class would map to zero in degree three, contradicting the perfect exterior pairing. The degree-two map is therefore injective and, by Serre duality, is an isomorphism between three-dimensional spaces. The degree-zero map is an isomorphism by stability. Stability and Calabi–Yau duality make all remaining degrees vanish. Thus (5) is an isomorphism in every degree at every point outside \(B\).

### A divisor cannot avoid the diagonal

**Lemma.** If \(Y\) is smooth connected projective with \(H^1(Y,\mathcal O_Y)=0\), every nonzero effective divisor on \(Y\times Y\) meets the diagonal.

Every line bundle on \(Y\times Y\) splits as \(L_1\boxtimes L_2\). One way to see this, including torsion, is that \(H^1(Y,\mathbf Z)=0\), the integral Künneth formula splits \(H^2(Y\times Y,\mathbf Z)\) into its two factor summands, and the exponential sequence makes the first Chern class injective on the Picard group. The factor line bundles are the restrictions to the two factor slices.

If an effective divisor \(D\) misses the diagonal, its defining section restricts to a nowhere zero section of \(L_1\otimes L_2\), so \(L_1\otimes L_2\simeq\mathcal O_Y\). Restriction to general factor slices supplies nonzero sections of both \(L_i\). Their product is a nonzero global function on the connected projective variety \(Y\), hence constant; neither section can vanish. Both line bundles are trivial, and then the section defining \(D\) is itself a nonzero constant. Therefore \(D=0\), proving the lemma.

### The off-diagonal determinant

Let \(L\) be the left adjoint of \(F\), and let \(S\in\operatorname{Perf}(Y\times Y)\) be the convolution kernel of \(LF\). The adjunction counit has a kernel morphism
\[
S\longrightarrow\mathcal O_\Delta,
\qquad C=\operatorname{Cone}(S\longrightarrow\mathcal O_\Delta).
\tag{6}
\]
For every pair \((y,z)\), adjunction and base change identify
\[
\left(Li_{(y,z)}^*S\right)^\vee
\simeq R\operatorname{Hom}_X(A_y,A_z).
\tag{7}
\]
Under this identification, the dual of the counit's derived fiber is the map induced by \(F\) on point Ext groups. Therefore the diagonal calculation shows
\[
\operatorname{Supp}(C)\cap\Delta\subset\Delta_B.
\tag{8}
\]

For distinct \(y,z\), stability of the same phase and nonisomorphism give vanishing in degrees zero and below. Serre duality also gives vanishing in degrees three and above. Consequently, on
\[
W=(Y\times Y)\setminus\Delta,
\]
the perfect complex \(S\) has Tor amplitude \([-2,-1]\). It is generically zero, because (8) supplies a nonempty open subset of \(W\) on which it vanishes. Locally it is therefore a two-term complex of vector bundles of equal rank. Every nonempty component of its support is cut out by the determinant of the differential and is a divisor on \(W\).

Take the closure \(D\) of such a divisor in the smooth variety \(Y\times Y\). It is an effective Cartier divisor contained in \(\operatorname{Supp}(C)\). It does not contain the diagonal, since (8) excludes its general point. Its restriction to the diagonal would be an effective Cartier divisor on \(Y\) supported in \(B\), which has codimension at least two. That restriction is therefore empty. The preceding lemma rules out \(D\). It follows that \(S|_W=0\), proving (3).

### Removal of the remaining support

There is a direct kernel conclusion that also removes the possible locus \(B\). For all pairs, stability and duality put the right side of (7) in degrees \([0,3]\); hence \(S\) has Tor amplitude \([-3,0]\). The diagonal is a regular embedding of codimension three, so \(\mathcal O_\Delta\) has the same amplitude bound. Thus \(C\) has Tor amplitude contained in \([-4,0]\).

After the off-diagonal argument, (8) puts \(\operatorname{Supp}(C)\) inside \(\Delta_B\), whose codimension in the sixfold \(Y\times Y\) is at least five. A nonzero perfect complex of Tor-amplitude length at most four cannot have its entire support in codimension at least five. This is the regular-local support inequality; [Bridgeland–Maciocia, *Fourier–Mukai transforms for K3 and elliptic fibrations*, arXiv:math/9908022v4, Proposition 5.4 and Corollary 5.5](https://arxiv.org/pdf/math/9908022v4#page=10) give the needed formulation. Hence \(C=0\), and the counit \(LF\to\mathrm{id}\) is an isomorphism. Thus \(F\) is fully faithful.

Its image is an admissible nonzero subcategory. Since the Serre functor of \(D^b(X)\) is \([3]\), the two orthogonals coincide. This would give an orthogonal decomposition if the image were proper. Connectedness of \(X\) excludes a nontrivial such decomposition, so \(F\) is an equivalence. The categorical statement is [Bridgeland, Theorem 3.3 and Example 3.2](https://arxiv.org/pdf/math/9809114v2#page=4).

This proof is related to the off-diagonal support method of Bridgeland–Maciocia, Theorem 6.1, but does not assume their global bound \(\dim\Gamma\le4\). The diagonal volume form, minimum self-Ext dimension, and absence of irregularity supply the missing control.

## Generic injectivity variant

The pairwise nonisomorphism assumption can be weakened when a separated classifying space is available.

**Corollary.** Retain the theorem's other hypotheses. Suppose the stable family defines a morphism \(f:Y\to M\) to a separated moduli algebraic space with tangent space \(\operatorname{Ext}^1_X(A_y,A_y)\) at \([A_y]\), and suppose \(f\) is generically injective. Then \(F\) is again an equivalence.

Here the existence and separatedness of \(M\) are additional hypotheses; they hold for the usual stable-sheaf moduli but are not inferred for an arbitrary chosen stability condition.

The map \(f\) is proper because \(Y\) is proper and \(M\) is separated. Its differential is injective everywhere by (4), so it is quasi-finite and therefore finite onto its image. If \(y\notin B\), the target tangent dimension is three. The image has local dimension three, so \(M\) is smooth of dimension three at \(f(y)\), and \(f\) is étale there. All preimages of that object have the same self-Ext dimension, hence are also good points. Generic injectivity makes the finite étale degree one near this value. Thus no distinct points representing the same object can lie outside \(B\).

The off-diagonal coincidence locus \(Z\) is consequently contained in \(B\times B\), which has dimension at most two. On \(W\setminus Z\) the determinant argument is unchanged, and gives \(S=0\). The remaining support of \(S|_W\) has codimension at least four, while its Tor-amplitude length is at most three. The support inequality removes it. Finally the same argument for \(C\) as above completes the proof.

## Actual descent at a mass minimum

Let \(P\) be the kernel of an equivalence \(\Phi_P:D^b(Y)\simeq D^b(X)\). Suppose a point image \(E_y=\Phi_P(k(y))\) attains the optimized height of its birational partner class in [the bounded-mass theorem](general-partner-conjugacy-bound.md#a-height-on-actual-partner-geometry). If one proper stable HN factor of \(E_y\) is the fiber \(A_y\) of a global family satisfying the reconstruction theorem or its corollary, then
\[
m_\sigma(\Phi_A(k(y)))
=m_\sigma(A_y)
<m_\sigma(E_y).
\tag{9}
\]
The functor \(\Phi_A\) is an actual equivalence from the same partner \(Y\), contradicting minimality. This produces a different equivalence directly; it does not identify an HN inclusion with a spherical counit and does not require a bound on the earlier counit error.

In particular, suppose a global relative filtration of \(P\) has stable factors \(A_i\). Additivity gives
\[
\theta_P(\omega_X)=\sum_i\theta_{A_i}(\omega_X)\ne0.
\tag{10}
\]
At least one factor has nonzero three-form. If such a proper factor also satisfies the injectivity and codimension-two deformation hypotheses, (9) gives strict descent. For a common-heart two-factor cut with the other factor constant, the [generic gluing-rigidity theorem](general-family-mass-descent.md#generic-extension-rigidity) supplies generic injectivity of the varying-factor map, provided its relative classifying morphism exists. This is an available application of the corollary.

The full-support and mass–Hom hypotheses are needed here only to invoke the previously established attained optimized minimum and finite sublevels. Their 2026 preprint dependencies remain exactly those in that earlier note, separate from the unit's three accepted inputs.

## Necessity of global and injective variation

Nonzero three-form and minimum self-Ext dimension do not exclude repeated objects. An explicit example is the Fermat quintic
\[
Y=\{x_0^5+\cdots+x_4^5=0\}\subset\mathbf P^4
\]
with the free order-five action
\[
[x_0:x_1:x_2:x_3:x_4]
\longmapsto[x_0:\zeta x_1:\zeta^2x_2:\zeta^3x_3:\zeta^4x_4].
\]
Every nontrivial group element has only the coordinate vertices as projective fixed points, and none lies on \(Y\). Its determinant character is \(\zeta^{10}=1\), so the quotient \(Z\) is again a strict smooth projective Calabi–Yau threefold. For the étale quotient \(f:Y\to Z\), the graph family has fibers \(k(f(y))\), minimum self-Ext dimensions, and induced form \(f^*\omega_Z\ne0\). Nevertheless \(f_*\) is not fully faithful: distinct points in one orbit have identical images. This is a repeated-family obstruction, not a new partner.

The previous curve-factor example has a different failure: for a smooth genus-\(g\) curve factor, the self-Ext dimension is \(g+3\), so every positive-genus member lies in the excess-deformation locus. A three-dimensional locus inside a larger stable-object moduli space is therefore still allowed. The reconstruction theorem precisely separates that case from a volume-carrying family that has only isolated or curve-supported deformation jumps.

For a global pairwise distinct stable family with nonzero three-form and generic self-Ext dimension three, failure to define an equivalence forces \(B\) to contain a divisor. More generally, the same conclusion holds under the separated generic-injectivity hypothesis. This divisorial obstruction is the remaining local-to-global target; no argument here bounds it, extends arbitrary HN factors across a boundary, or eliminates generically excess deformation. The unrestricted deformation-finiteness proposition remains unresolved.
