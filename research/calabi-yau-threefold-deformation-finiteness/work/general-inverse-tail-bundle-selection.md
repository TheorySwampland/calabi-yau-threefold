# Rigidity selection for an inverse-tail bundle

Date: 2026-10-23. Status: a new exact constraint imposed by sphericality on the higher-rank inverse-tail bundle, together with an exclusion for extensions inherited from an ambient fourfold. The deductions are pending independent review. They do not give a rank bound, establish existence of the residual global HN family, or settle deformation finiteness.

The [symmetric-tail continuation](general-symmetric-tail-geometry.md) makes the excess determinant vanish quadratically along the evaluation defect, describes the rank-\(u+1\) case by a Cohen–Macaulay curve, and excludes proper partial spherical twists. Normality of the excess divisor would improve the rank inequality, but remains an additional hypothesis.

The [global fixed-tail reduction](general-global-factor-determinant.md) leaves a spherical object with two cohomology sheaves. Its transverse bundle cannot be selected using global generation and its ordinary cohomology alone. Sphericality imposes an additional bilinear map on its space of global sections, whose kernel and cokernel are precisely the bundle's deformation and obstruction spaces.

## Setup

Let \(Y\) be a strict smooth projective Calabi–Yau threefold. Suppose
\[
\mathcal O_Y\xrightarrow{\eta}R\longrightarrow V[-1]
\xrightarrow{\alpha}\mathcal O_Y[1]
\tag{1}
\]
is a triangle with \(R\) three-spherical, \(V\) a vector bundle of rank \(u>0\), and
\[
H^0(V^\vee)=H^1(V^\vee)=0,
\qquad
\operatorname{End}(V)\xrightarrow{\sim}H^2(V^\vee),
\quad f\longmapsto\alpha f.
\tag{2}
\]
These properties hold for the inverse tail of the actual global two-factor HN family considered in the preceding note. They are hypotheses here, rather than assertions about an arbitrary generic HN filtration.

Write
\[
W=H^0(Y,V),\qquad w=\dim W,\qquad
b=h^0(Y,\mathcal End(V)),\qquad
e=\operatorname{ext}^1(V,V).
\tag{3}
\]
By Serre duality and (2),
\[
H^2(V)=H^3(V)=0,\qquad h^1(V)=b.
\tag{4}
\]
The connecting map \(H^1(V)\to H^3(\mathcal O_Y)\) is nonzero: it is dual to the nonzero class \(\alpha\). Hence the hypercohomology of (1) is
\[
h^\bullet(Y,R)=(1,w,b-1,0).
\tag{5}
\]

## The section and deformation sequence

**Theorem.** There is a canonical map, after fixing the Calabi–Yau trace,
\[
\kappa:W^\vee\longrightarrow W
\tag{6}
\]
with an exact sequence
\[
\boxed{
0\longrightarrow\operatorname{Ext}^1(V,V)
\longrightarrow W^\vee
\xrightarrow{\kappa}W
\longrightarrow\operatorname{Ext}^2(V,V)
\longrightarrow0.
}
\tag{7}
\]
In particular,
\[
\operatorname{rank}\kappa=w-e.
\tag{8}
\]
The map is symmetric under the Serre-dual identification of the two outside terms. In particular, its rank is not forced to be even.

Apply \(R\operatorname{Hom}(R,-)\) to (1). Since \(R\) is spherical, the connecting map gives an isomorphism
\[
\operatorname{Hom}(R,V)
\xrightarrow{\alpha\circ-}
\operatorname{Ext}^2(R,\mathcal O_Y)
\simeq H^1(Y,R)^\vee\simeq W^\vee.
\tag{9}
\]
Moreover,
\[
\operatorname{Ext}^1(R,V)=\operatorname{Ext}^2(R,V)=0.
\tag{10}
\]
For (10), the relevant end of the sequence is
\[
0\longrightarrow\operatorname{Ext}^1(R,V)
\longrightarrow\operatorname{Ext}^3(R,\mathcal O_Y)
\longrightarrow\operatorname{Ext}^3(R,R)
\longrightarrow\operatorname{Ext}^2(R,V)
\longrightarrow0.
\]
The middle map is an isomorphism: its Serre dual is the map \(\operatorname{End}(R)\to\operatorname{Hom}(\mathcal O_Y,R)\) sending the identity to the nonzero section \(\eta\), between one-dimensional spaces.

Define \(\kappa\) using (9), followed by restriction along \(\eta\):
\[
W^\vee\simeq\operatorname{Hom}(R,V)
\xrightarrow{g\mapsto g\eta}
\operatorname{Hom}(\mathcal O_Y,V)=W.
\tag{11}
\]
Applying \(R\operatorname{Hom}(-,V)\) to (1), and using the vanishing of negative Ext between vector bundles together with (10), gives (7). This argument retains the connecting map. Replacing (7) by an injection \(W\hookrightarrow\operatorname{Ext}^2(V,V)\) would incorrectly set \(\kappa\) equal to zero.

Here is a sign check for symmetry. In a cyclic dg model, write \(V=\operatorname{Cone}(\eta)[1]\). A closed map \(g:R\to V\) is represented by \((a,b)\), with degrees one and two, satisfying \(da=-\eta b\) and \(db=0\). Choose \(c\in\operatorname{End}^1(\mathcal O_Y)\) with \(dc=b\eta\), possible because \(\operatorname{Ext}^2(\mathcal O_Y,\mathcal O_Y)=0\). The class \(g\eta\), viewed in \(H^1(Y,R)\), is represented by \(a\eta+\eta c\). For another map \(h=(a',b')\), with corresponding \(c'\), the pairing induced by (9) is
\[
\beta(g,h)=\operatorname{tr}_R\bigl((a'\eta+\eta c')b\bigr).
\tag{12}
\]
The identities \(\operatorname{tr}d(a'a)=0\) and \(\operatorname{tr}d(c'c)=0\), followed by graded cyclicity, interchange the primed and unprimed terms in (12). Thus \(\beta(g,h)=\beta(h,g)\), which proves symmetry of \(\kappa\). A simultaneous reversal of the cone convention can change its overall sign and leaves the assertion unchanged.

## Consequence for a minimally deforming head

Retain the full global HN setup of the preceding note, normalize its parameter line bundle away, and transport by its equivalence to \(D^b(Y)\). Its head is
\[
A_y\longrightarrow k(y)\longrightarrow R[3].
\tag{13}
\]
The transverse map on \(Y\times Y\) appearing in that note is the evaluation of (6):
\[
t(y,z)=\operatorname{ev}_y\circ\kappa\circ
\operatorname{ev}_z^\vee:
V_z^\vee\longrightarrow V_y.
\tag{14}
\]
Here is an explicit identification. Choose the Calabi–Yau fundamental class \(e_z:k(z)\to\mathcal O_Y[3]\), so the point-tail map is \(q_z=\eta[3]e_z\), and write \(\pi:R\to V[-1]\) for (1). For \(\lambda\in V_z^\vee=\operatorname{Hom}(V,k(z))\), set
\[
b_\lambda=e_z[-1]\lambda[-1]\pi:
R\longrightarrow\mathcal O_Y[2].
\tag{14a}
\]
Trace naturality identifies its class with \(\operatorname{ev}_z^\vee\lambda\): its pairing with \(s\in H^1(Y,R)=W\) is \(\lambda(\operatorname{ev}_z s)\). Let \(g_\lambda:R\to V\) be its unique lift under (9). For \(y\ne z\), \(\lambda\) lifts uniquely to \(a_\lambda:A_y\to k(z)[1]\), whose restriction to \(R[2]\) is \(\lambda[1]\pi[2]\). A chase of the two cone triangles identifies \(q_z[1]a_\lambda\) with the restriction of \(u_\lambda[3]e_y:k(y)\to R[4]\). Here \(u_\lambda:\mathcal O_Y\to R[1]\) is the unique lift of \(g_\lambda\eta\) under \(\pi[1]\); uniqueness uses \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\). The identity used in the chase is \(\eta[2]b_\lambda=q_z[-1]\lambda[-1]\pi\), together with \(\alpha g_\lambda=b_\lambda\). Evaluating at \(y\) gives (14). Equality away from the diagonal extends to equality of the global bundle maps. Thus (14) identifies the coefficient tensor of the relative map, rather than merely identifying its diagonal rank.

For a generic-minimum head, the previous formula
\[
\operatorname{ext}^1(A_y,A_y)=3+\dim\ker t(y,y)
\tag{15}
\]
makes \(t(y,y)\) generically invertible. Therefore
\[
\boxed{\quad
e\le h^0(Y,V)-\operatorname{rank}V.
\quad}
\tag{16}
\]
More precisely, the subspace
\[
W_0=\operatorname{im}\kappa\subset H^0(Y,V),
\qquad \dim W_0=w-e,
\tag{17}
\]
already generates \(V\) generically. The symmetric form descends to a nondegenerate form on this quotient of \(W^\vee\). Thus the residual bundle requires enough global sections after removing the directions dual to its own deformations.

If \(h^0(V)=u\), (16) forces \(\operatorname{Ext}^1(V,V)=0\), and \(\kappa\) is invertible. This does not by itself make \(R\) spherical or produce a global HN family: the theorem is a necessary condition extracted from those hypotheses. Nor does symmetry supply an odd-rank exclusion.

There is also a multiplicity restriction at the smallest possible rank of \(\kappa\). If \(\operatorname{rank}\kappa=u\), evaluation is a generically invertible map \(W_0\otimes\mathcal O_Y\to V\). Let \(d\) be its determinant, a section of \(\det V\) up to a fixed one-dimensional vector space. In bases of \(W_0\), the induced symmetric form is a constant invertible matrix \(J\), and (14) gives
\[
\det t(y,y)=\det(J)\,d(y)^2.
\tag{17a}
\]
Thus the divisor of excess self-Ext is twice the evaluation divisor, with its scheme multiplicity. If \(\rho(Y)=1\), this divisor is nonzero in the present residual: a generically generated \(V\) with numerically trivial determinant would have \(u\) global sections with nowhere vanishing determinant, hence \(V\simeq\mathcal O_Y^u\), contrary to \(h^1(V)=b\ge1\). Consequently a nonempty reduced transverse degeneracy divisor would force the strict refinement \(e\le w-u-1\). No reducedness assumption is available in the general global HN setup.

## An ambient exclusion

There is a useful class of extensions for which the missing sphericality can be computed exactly.

**Proposition.** Let \(Z\) be a smooth projective fourfold, let \(Y\in|-K_Z|\) be smooth, and let \(F\) be a vector bundle such that \(\mathcal O_Z,F\) are exceptional and
\[
R\operatorname{Hom}_Z(F,\mathcal O_Z)=\mathbf C[-2],
\qquad
R\operatorname{Hom}_Z(\mathcal O_Z,F)=W
\tag{18}
\]
with \(W\) in degree zero. Let \(R_0\) be the cone of a nonzero map \(F[-2]\to\mathcal O_Z\), and put \(R=Li^*R_0\). Then
\[
\operatorname{ext}^\bullet_Y(R,R)=(1,w,w,1).
\tag{19}
\]
Consequently \(w>0\) excludes this object from the spherical inverse-tail residual.

The defining triangle is
\[
\mathcal O_Z\longrightarrow R_0\longrightarrow F[-1]
\longrightarrow\mathcal O_Z[1].
\tag{20}
\]
Applying \(R\operatorname{Hom}(F,-)\), the only nonzero map is the isomorphism supplied by the chosen generator of \(\operatorname{Ext}^2(F,\mathcal O_Z)\). Hence \(R\operatorname{Hom}(F,R_0)=0\). Applying \(R\operatorname{Hom}(-,R_0)\) to (20) therefore gives
\[
R\operatorname{Hom}_Z(R_0,R_0)
\simeq R\operatorname{Hom}_Z(\mathcal O_Z,R_0)
\simeq\mathbf C\oplus W[-1].
\tag{21}
\]
The last splitting is a splitting of complexes of vector spaces.

The anticanonical restriction triangle and Serre duality on \(Z\) give
\[
R\operatorname{Hom}_Z(R_0,R_0)^\vee[-4]
\longrightarrow R\operatorname{Hom}_Z(R_0,R_0)
\longrightarrow R\operatorname{Hom}_Y(R,R).
\tag{22}
\]
The first term has cohomology only in degrees three and four, and the second only in degrees zero and one. Their map is zero in the derived category of vector spaces. Taking the cone proves (19). In particular, a spherical bundle restricted from an exceptional ambient bundle need not yield a spherical two-cohomology-sheaf extension.

## A Picard-rank-one cohomology example

Let \(Y\subset\mathbf P^4\) be any smooth quintic, and set
\[
F=\Omega^2_{\mathbf P^4}(5)=\bigwedge^2T_{\mathbf P^4},
\qquad V=F|_Y.
\tag{23}
\]
Then \(\rho(Y)=1\), \(u=6\), and \(\det V=\mathcal O_Y(15)\). The bundle \(F\), hence \(V\), is globally generated, since the Euler sequence globally generates \(T_{\mathbf P^4}\).

The exterior Euler sequence gives
\[
0\longrightarrow F\longrightarrow
\mathcal O(3)^{10}\longrightarrow
\mathcal O(4)^5\longrightarrow\mathcal O(5)
\longrightarrow0.
\tag{24}
\]
Its standard cohomology calculation gives \(h^0(F)=126\), no higher cohomology, and \(H^2(\Omega^2_{\mathbf P^4})=\mathbf C\), with the other cohomology groups of \(\Omega^2\) zero. Restricting via
\[
0\longrightarrow\Omega^2_{\mathbf P^4}
\longrightarrow\Omega^2_{\mathbf P^4}(5)
\longrightarrow i_*V\longrightarrow0
\tag{25}
\]
therefore gives
\[
h^\bullet(Y,V)=(126,1,0,0).
\tag{26}
\]
The exceptional-bundle calculation for \(F\) follows from the differential-form version of [Beilinson's projective-space collection](https://www.mathnet.ru/php/archive.phtml?jrnid=faa&option_lang=eng&paperid=2009&wshow=paper). Anticanonical restriction then gives
\[
\operatorname{ext}^\bullet_Y(V,V)=(1,0,0,1).
\tag{27}
\]
Thus \(V\) satisfies generic global generation, \(H^2(V)=H^3(V)=0\), and \(h^1(V)=h^0(\mathcal End(V))=1\). Every nonzero \(\alpha\in H^2(V^\vee)\) also makes the map in (2) an isomorphism, since both its sides are one-dimensional.

There is nevertheless no spherical \(R\) with these cohomology sheaves and a nonzero extension class. Indeed, \(F^\vee=\Omega^2_{\mathbf P^4}\), so (18) holds. The restriction map
\[
\operatorname{Ext}^2_{\mathbf P^4}(F,\mathcal O)
\longrightarrow\operatorname{Ext}^2_Y(V,\mathcal O_Y)
\tag{28}
\]
is an isomorphism: both are the one-dimensional cohomology group above, and the adjacent groups in the restriction sequence vanish. Hence the nonzero extension on \(Y\) is the restriction of (20), up to scalar. The proposition gives
\[
\operatorname{ext}^\bullet_Y(R,R)=(1,126,126,1).
\tag{29}
\]
The split extension is not simple either. This is an actual Picard-rank-one geometric example showing that the earlier bundle cohomology conditions, even with the isomorphism in (2), do not imply sphericality. It is not a counterexample satisfying the global HN or spherical-tail hypotheses.

## Remaining selection problem

For the optimized partner argument, the rank-zero case still gives inverse-spherical-twist mass descent, and the rank-one case is still excluded under Picard rank one and numerical stability. A surviving higher-rank, generically minimally deforming head now requires all of the following simultaneously:

* A nonzero extension (1) whose middle object is actually spherical.
* The cohomology condition (2), and the exact symmetric section map (7).
* Generic generation by \(W_0\), and therefore the numerical inequality (16).
* Realization of (13) as stable head and spherical tail in the same fixed heart for every parameter point.

The ambient proposition eliminates a concrete source of false positive bundles, but neither (7) nor (16) bounds \(u\), \(c_1(V)\), or the optimized mass. Conversely, no example here realizes all four conditions. The unresolved step is a geometric restriction on this actual spherical extension and its stable head, or a new equivalence-producing mass descent. Ordinary cohomology vanishing, Picard rank one, and symmetry alone do not supply that step.
