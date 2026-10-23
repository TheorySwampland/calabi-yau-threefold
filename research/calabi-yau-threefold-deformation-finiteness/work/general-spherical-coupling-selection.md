# Spherical coupling and actual twist comparison

Date: 2026-10-23. Status: an exact adjoint-convolution formula for the head functor, concrete spherical-twist mass comparisons, and a local dg obstruction to deducing excess normality from sphericality and point formality. The new deductions await independent review. No uniform optimized-mass bound or smooth-projective global HN counterexample is obtained.

The full Fourier kernel contains more structure than an arbitrary symmetric matrix. Its adjoint composite splits into the identity and a divisor-supported correction. This makes the head functor faithful and generating, although it is not fully faithful when the transverse bundle is nonzero. Actual equivalence descent can instead be tested using inverse spherical twists. The remaining mass inequality is explicit; neither the convolution formula nor local spherical dg relations force it.

Subsequent update: the [global mass continuation](general-global-mass-selection.md) proves strict inverse-twist descent when the transverse bundle image is semistable and its mass is no larger than the tail's, including equality. It also obtains global phase restrictions, rigidity of the realized kernel, and a direct obstruction to a multiplicative Hom retraction. Semistability of that bundle and a uniform mass bound remain unproved.

## Setup and notation

Retain the actual global HN setup of [the fixed-tail reduction](general-global-factor-determinant.md), including the same-heart condition, stable head at every parameter, spherical fixed tail, and generic minimum self-Ext for the head. Transport by the original equivalence and normalize its parameter line bundle. Thus
\[
A_y\longrightarrow k(y)\longrightarrow R[3],
\qquad
\mathcal O_Y\xrightarrow{\eta}R\longrightarrow V[-1]
\xrightarrow{\alpha}\mathcal O_Y[1],
\tag{1}
\]
where \(R\) is three-spherical and \(V\) is a vector bundle. All masses below are for the transported stability condition \(\tau=\Phi_P^{-1}(\sigma)\), so \(m_\tau(E)=m_\sigma(\Phi_P E)\). In particular,
\[
m_\tau(k(y))=m_\tau(A_y)+m_\tau(R).
\tag{2}
\]
These masses are independent of \(y\) in this global HN family.

Write \(H=R\Gamma(Y,-)\). The head functor is
\[
F=\operatorname{Cone}\bigl(\mathrm{Id}
\longrightarrow R[3]\otimes H\bigr)[-1].
\tag{3}
\]
The map is coevaluation through \(\eta\). The [symmetric section theorem](general-inverse-tail-bundle-selection.md) supplies
\[
t:p_2^*V^\vee\longrightarrow p_1^*V,
\qquad
t(y,z)=\operatorname{ev}_y\kappa\operatorname{ev}_z^\vee.
\tag{4}
\]
In kernel notation, the first factor is the target and the second is the source. We retain the established vanishings \(H^2(V)=H^3(V)=0\), \(H^0(V^\vee)=H^1(V^\vee)=0\), and \(H^3(R)=0\).

## The exact adjoint composite

**Theorem.** The two adjoints of \(F\) agree and are
\[
F^\dagger=
\operatorname{Cone}\bigl(
\mathcal O_Y\otimes R\operatorname{Hom}(R,-)
\longrightarrow\mathrm{Id}\bigr),
\tag{5}
\]
where the map uses \(\eta\) and evaluation. There is an isomorphism of Fourier kernels
\[
\boxed{
\operatorname{Ker}(F^\dagger F)
\simeq\mathcal O_\Delta\oplus
\operatorname{Cone}(p_2^*V^\vee\xrightarrow{t}p_1^*V)[1].
}
\tag{6}
\]
The adjunction unit is the identity summand, after rescaling this identification. In particular, \(F\) is faithful.

The adjoint formula follows from Serre duality in dimension three; left and right adjoints agree because both source and target have Serre functor \([3]\). Here is a kernel proof of (6) which retains the possible global extension data.

Put \(J=\mathcal O_Y\otimes R\operatorname{Hom}(R,-)\) and \(S=R[3]\otimes H\). Applying \(R\operatorname{Hom}(R,-)\) to the triangle defining \(F\), sphericality identifies the target as \(H\oplus H[3]\). The map to its first summand is restriction along \(\eta\). Its second component vanishes: by Yoneda, such a natural transformation is an element of \(H^3(R)=0\). The triangle in (1) therefore gives
\[
JF\simeq B\oplus C,
\quad
B=\mathcal O_Y\otimes R\operatorname{Hom}(V,-)[1],
\quad C=\mathcal O_Y[2]\otimes H.
\tag{7}
\]
The map \(C\to F\) is the composite \(C\xrightarrow{\eta[2]}S[-1]\to F\). Let \(D_0=\operatorname{Cone}(C\to F)\). Octahedrality gives
\[
V[1]\otimes H\longrightarrow D_0
\longrightarrow\mathrm{Id}\longrightarrow V[2]\otimes H.
\tag{8}
\]
The last map is zero, and its splitting is unique: the diagonal has codimension three, so
\[
\operatorname{Ext}^i_{Y\times Y}
(\mathcal O_\Delta,p_1^*V)=0,
\qquad i=1,2.
\tag{9}
\]
Thus \(D_0\simeq\mathrm{Id}\oplus(V[1]\otimes H)\). The remaining map \(B\to\mathrm{Id}\) is zero by negative Ext between its shifted vector-bundle kernel and \(\mathcal O_\Delta\). Its component \(B\to V[1]\otimes H\) is precisely (4), by the connecting-map identification used to define \(\kappa\). Taking its cone proves (6).

There is no component of the adjunction unit from \(\mathcal O_\Delta\) to the correction in (6), again by the vanishings in (9) for both bundles in its two-term presentation. The remaining component is a scalar multiple of the identity. It is nonzero by the adjunction triangular identity, since \(F\ne0\). This proves the asserted splitting of the unit and faithfulness.

Generic minimum makes \(t(y,y)\) generically invertible, hence \(t\) generically invertible on \(Y\times Y\). Consequently
\[
\operatorname{Ker}(F^\dagger F)
\simeq\mathcal O_\Delta\oplus\mathcal T[1],
\qquad \mathcal T=\operatorname{coker}t,
\tag{10}
\]
where \(\mathcal T\) is a Cohen–Macaulay torsion sheaf of pure codimension one, or zero. Its determinant divisor has class \(p_1^*c_1(V)+p_2^*c_1(V)\). This is a statement about the full convolution kernel; it does not assume a global splitting of an intermediate adjoint kernel.

## Faithful and generating, but not fully faithful

Let \(T_{\mathcal O_Y}\) be the spherical twist by \(\mathcal O_Y\). A second octahedral calculation gives
\[
F\circ T_{\mathcal O_Y}
\simeq\operatorname{Cone}\bigl(
V[-2]\otimes H\xrightarrow{\alpha[-1]\,\mathrm{and\ evaluation}}
\mathrm{Id}\bigr).
\tag{11}
\]
One uses \(H(T_{\mathcal O_Y}E)\simeq H(E)[-2]\) and the triangle in (1). At a skyscraper, \(\operatorname{Ext}^2(V,k(y))=0\), since \(V\) is locally free. Hence
\[
\boxed{
F(I_y[1])=F(T_{\mathcal O_Y}k(y))
\simeq k(y)\oplus V[-1].
}
\tag{12}
\]
For \(V\ne0\), the right side has at least two independent idempotents, whereas \(I_y[1]\) is simple. Therefore \(F\) is not fully faithful.

Nevertheless its image generates \(D^b(Y)\) after cones, shifts, and direct summands. Equation (12) puts \(V\) in the thick closure of its image. For arbitrary \(E\), (11) then expresses \(E\) as an extension of an object in that image by copies and shifts of \(V\). In particular, the adjoint \(F^\dagger\) is conservative. The functor \(F\) is itself conservative, either by faithfulness or directly from (11): if its right side is zero, applying \(H\) would give
\[
H(E)\simeq H(V)[-2]\otimes H(E),
\tag{13}
\]
which contradicts the smallest nonzero cohomological degree of the bounded complex \(H(E)\), unless \(H(E)=0\), and then \(E=0\).

The identity summand in (10) is not automatically a monad augmentation. In particular, one cannot infer that the divisor correspondence is closed under composition. The correction functor is self-adjoint; its square admits a map to the identity corresponding under adjunction to its own identity endomorphism. Thus multiplication is allowed to return from two correction factors to the diagonal. A support-composition contradiction would require an additional vanishing or augmentation statement not supplied here.

## Actual equivalence descent

There is an alternative to treating \(F\) as an equivalence. Let \(S_0\) be any three-spherical object which is a line bundle in degree zero on a dense open subset, and let
\[
f:S_0\longrightarrow R
\tag{14}
\]
be nonzero on generic degree-zero cohomology. Put \(C_f=\operatorname{Cone}(f)\). For points in a suitable dense open subset, inverse-twist coevaluation and (14) factor the unique nonzero tail morphism in (1). Octahedrality gives
\[
T_{S_0}^{-1}k(y)\longrightarrow A_y
\longrightarrow C_f[2]\otimes(S_0)_y^\vee.
\tag{15}
\]
The last tensor factor is a one-dimensional vector space and does not change mass. The spherical twist is an actual autoequivalence; see [Seidel–Thomas, §2](https://arxiv.org/abs/math/0001043).

It follows that
\[
m_\tau(T_{S_0}^{-1}k(y))
\le m_\tau(A_y)+m_\tau(C_f).
\tag{16}
\]
Thus
\[
\boxed{
m_\tau(C_f)<m_\tau(R)
\quad\Longrightarrow\quad
\text{strict equivalence-producing mass descent}.
}
\tag{17}
\]
If the original global presentation attains optimized mass, all its points have that same mass by (2). Choosing \(y\) in the open subset of (15) is therefore legitimate, and optimized minimality forces
\[
m_\tau(C_f)\ge m_\tau(R)
\quad\text{for every such }(S_0,f).
\tag{18}
\]
This is a necessary comparison at a minimum, not a claim that a descending pair always exists.

## Divisorial coupling in the comparison

Take \(S_0=\mathcal O_Y(-G)\) for an effective divisor \(G\), and use \(\mathcal O_Y(-G)\to\mathcal O_Y\xrightarrow{\eta}R\). Write its cone as \(C_G\). There is a triangle
\[
\mathcal O_G\longrightarrow C_G\longrightarrow V[-1]
\xrightarrow{\alpha|_G}\mathcal O_G[1],
\tag{19}
\]
whose extension class is the actual restriction
\[
\alpha|_G\in\operatorname{Ext}^2(V,\mathcal O_G)
=H^2(G,V^\vee|_G).
\tag{20}
\]
For \(G=0\), (18) reads
\[
m_\tau(V)\ge m_\tau(R).
\tag{21}
\]
If \(\alpha|_G=0\), (19) splits, so its mass is \(m_\tau(\mathcal O_G)+m_\tau(V)\). Such a divisor cannot improve on the basic test. Likewise, even when an ideal sheaf \(I_Z\) of a subscheme of dimension at most one is spherical, the natural map \(I_Z\to\mathcal O_Y\to R\) gives a split cone \(\mathcal O_Z\oplus V[-1]\): its connecting class lies in \(H^2(Z,V^\vee|_Z)=0\).

Divisors are the first support dimension at which these natural comparisons retain genuine coupling with \(\alpha\). Sufficiently ample divisors detect it: for \(G\) sufficiently positive, Serre vanishing gives
\[
H^2(V^\vee(-G))\simeq H^1(V(G))^\vee=0,
\tag{22}
\]
so restriction on \(H^2(V^\vee)\) is injective. This proves detection, not the mass inequality in (17).

For a fixed presentation of Picard rank one, only finitely many divisor degrees can pass a necessary numerical test. Write \(G\equiv mH\), where \(H\) is the primitive ample numerical line class, and put
\[
p(m)=Z_\tau(\mathcal O_Y(-mH)).
\]
Since \(R\) is stable up to shift, (17) requires
\[
|Z_\tau(R)-p(m)|<|Z_\tau(R)|,
\quad\text{hence}\quad |p(m)|<2|Z_\tau(R)|.
\tag{23}
\]
The polynomial \(p\) is cubic with leading coefficient
\[
-\frac{H^3}{6}Z_\tau(k(y))\ne0.
\tag{24}
\]
Here \(Z_\tau(k(y))\ne0\) follows from the common-heart condition: a nonzero object of that heart cannot have zero central charge. Thus (23) bounds \(m\) in terms of the fixed presentation. For example, if \(p(m)=a_3m^3+a_2m^2+a_1m+a_0\), then for \(m\ge\max(1,2\sum_{i<3}|a_i|/|a_3|)\), one has \(|p(m)|\ge |a_3|m^3/2\). This makes the finite screening explicit. It does not uniformly bound the screening range across partners, nor guarantee a successful move within it.

## A dg obstruction to local excess normality

Sphericality of the tail and formality of the point object's Ext algebra do not force the head's transverse potential to be even, quadratic, or to have reduced discriminant. The following model retains the actual higher-product coupling.

Take a quiver with vertices \(1,2\), loops \(x,y,t,z_1,\ldots,z_u\) at vertex \(1\), an arrow \(a:2\to1\), and arrows \(b_i:1\to2\). For any \(u\ge2\), use the cyclic potential
\[
\mathcal W=x[y,t]
+\sum_{i=1}^u\bigl(t^2z_i^2+z_i^3+z_i b_i a\bigr),
\tag{25}
\]
with paths written from left to right. Use the noncompleted polynomial Ginzburg algebra and its finite-dimensional-module heart, so arbitrary scalar loop values are allowed. Formal completions are taken at individual modules only when identifying their deformation dg algebras.

Let \(B\) be the vertex-two simple. It is three-spherical because there are no degree-one loops there. For \(p=(x,y,t)\in\mathbf A^3\), let \(A_p\) be the one-dimensional vertex-one module with those scalar loop values and \(z_i=0\). Let \(E_p\) have dimension vector \((1,1)\), \(a=1\), \(b_i=z_i=0\), and the same scalar loops. There is an exact sequence
\[
0\longrightarrow A_p\longrightarrow E_p\longrightarrow B
\longrightarrow0.
\tag{26}
\]
The stability function \(Z(d_1,d_2)=(-d_1+d_2)+i(d_1+d_2)\) makes \(A_p\) and \(B\) stable of phases \(3/4\) and \(1/4\). Thus (26) is their two-factor HN sequence in one fixed heart.

On the extension chart \(a\ne0\), identify the vertices using \(a\), set \(a=1\), and make the explicit cyclic coordinate change
\[
b_i'=b_i+t^2z_i+z_i^2.
\tag{27}
\]
The potential becomes \(x[y,t]+\sum_i z_i b_i'\). Eliminating the trivial quadratic pairs leaves the standard three-variable point potential \(x[y,t]\). Hence the \(E_p\) have the formal exterior self-Ext algebra of smooth three-dimensional point objects. In the formal neighborhood at each \(E_p\), right equivalence and deletion of the quadratic summand preserve the Ginzburg dg algebra up to isomorphism and quasi-isomorphism respectively; the precise statements are [Keller–Yang, Lemmas 2.9–2.10](https://webusers.imj-prg.fr/~bernhard.keller/publ/KellerYangDerEqQuivMut.pdf).

The head retains the transverse potential \(\sum_i(t^2z_i^2+z_i^3)\). Its Hessian along \(z_i=0\) is \(2t^2I_u\), so
\[
\operatorname{ext}^1(A_p,A_p)=
\begin{cases}
3,&t\ne0,\\
3+u,&t=0,
\end{cases}
\qquad
\operatorname{div}(\det\operatorname{Hess}_\perp)
=2u\{t=0\}.
\tag{28}
\]
Nonetheless its scalar critical locus has reduced support exactly \(z_1=\cdots=z_u=0\). Indeed,
\[
t\sum_i z_i^2=0,
\qquad z_i(2t^2+3z_i)=0.
\tag{29}
\]
If \(t\ne0\), every nonzero \(z_i\) equals \(-2t^2/3\), and the first equation would give a nonzero positive integer times \(4t^5/9=0\), impossible in characteristic zero. If \(t=0\), the second equations give \(z_i=0\) on the reduced support. Thus legitimate cubic operations prevent an additional reduced branch even though the excess divisor has multiple structure.

This is an affine dg model with an explicit local HN coupling. It is not a realization in \(D^b(Y)\) for a strict smooth projective Calabi–Yau threefold, and it does not satisfy the projective inverse-tail geometry established in the preceding notes. Its role is precise: local sphericality, point formality, and HN compatibility alone do not imply the normality needed by [the previous rank selection](general-symmetric-tail-geometry.md).

## Remaining selection step

The convolution formula removes a possible shortcut: the head functor has no kernel to quotient out, and its image already generates, but the divisor correction prevents full faithfulness. The local dg model also rules out deriving excess normality from an even-potential assumption without new global input.

The inverse-twist comparison gives actual equivalence moves and a finite numerical screening for each fixed Picard-rank-one presentation. Improvement requires a cone whose mass is smaller than the spherical tail's mass. For natural line inclusions, that cone must retain nonzero divisorial coupling with \(\alpha\). No argument here forces one of the screened divisors to satisfy this inequality, bounds the screening uniformly, or produces the missing global projective HN example. Those remain the substantive gaps.
