# Schur defect and local connection

Date: 2026-10-25. Status: a uniform extension of the reflexive-duality argument to all Schur tensors, a sparse-subsequence improvement of its growth criterion, and a local connection consequence. The new deductions await independent review. The connection is not shown to be flat, and unrestricted deformation finiteness remains unresolved.

Follow-up: [frame algebra and defect growth](general-frame-algebra-defect-gap.md#orbifold-puncture) extends the construction to arbitrary Gorenstein canonical threefold germs through the canonical stack of the quotient puncture. Finite generation, vanishing normalized defect growth and \(d_{2,1}=0\) imply quotient uniformization; finite generation together with the stated \(S_3\) condition forces positive normalized growth whenever any Schur defect is nonzero. Finite generation of the actual frame algebra and the additional depth condition remain unproved.

## Result

Use the [reflexive-duality setup](general-reflexive-duality-selection.md): \(Y\) is a normal projective Gorenstein canonical threefold with \(\omega_Y\simeq\mathcal O_Y\), a smooth strict projective crepant Calabi–Yau resolution, and a real nef class \(\beta\) satisfying
\[
\nu(\beta)=2,
\qquad c_Y(\beta)=0,
\qquad \beta|_S\text{ ample}
\tag{SC1}
\]
for a general sufficiently ample Cartier surface \(S\). Equivalently, by the established incidence theorem, there is no fully \(\beta\)-null prime. Let \(W\) be the minimal rational envelope of \(\beta\), and let \(U=Y_{\mathrm{reg}}\).

For \(a,b\ge0\), let \(\mathcal E_{a,b}\) be the reflexive extension of the irreducible \(\mathrm{SL}_3\)-tensor of \(\Omega_U^1\) with highest weight \((a,b)\). Thus
\[
\mathcal E_{a,b}|_U\simeq
\mathbb S_{(a+b,b,0)}\Omega_U^1,
\qquad
\mathcal E_{a,b}^*\simeq\mathcal E_{b,a},
\]
\[
r_{a,b}=\frac{(a+1)(b+1)(a+b+2)}2,
\qquad
d_{a,b}=\operatorname{length}_Y
\mathcal Ext_Y^1(\mathcal E_{a,b},\mathcal O_Y).
\tag{SC2}
\]
The volume form identifies determinant twists in the first formula with the trivial bundle. The defect has finite support, including when \(Y\) has singular curves.

The conclusions are as follows.

* For \(L_j=t_j\beta+O(1)\) Cartier, \(t_j\to\infty\), and \(a_j+b_j=o(t_j)\),
    \[
    H^q(Y,\mathcal E_{a_j,b_j}\otimes L_j)
    =H^q(Y,\mathcal E_{b_j,a_j}\otimes L_j)=0
    \qquad(q\ge2,\ j\gg0).
    \tag{SC3}
    \]
* For every Cartier \(L\in W\),
    \[
    \boxed{
    \chi(\mathcal E_{a,b}\otimes L)
    +\chi(\mathcal E_{b,a}\otimes L)
    =\frac{r_{a,b}L^3}{3}+d_{a,b}.
    }
    \tag{SC4}
    \]
* A rational nef Chern-zero span of \(W\) follows if \(W^3\equiv0\) and any fixed \(d_{a,b}>0\), or if
    \[
    \limsup_{a+b\to\infty}
    \frac{d_{a,b}}{r_{a,b}(a+b)}>0.
    \tag{SC5}
    \]
    No arithmetic progression or bounded-gap condition on the weights in (SC5) is required.

The [equidimensional Chern-cover theorem](general-equidimensional-chern-cover.md) then turns these selection criteria into exclusions in the setup (SC1). In particular,
\[
\boxed{
\lim_{h\to\infty}\max_{a+b=h}
\frac{d_{a,b}}{r_{a,b}h}=0.
}
\tag{SC6}
\]
If \(W^3\equiv0\), the stronger conclusion is
\[
\boxed{d_{a,b}=0\quad\text{for every }a,b\ge0.}
\tag{SC7}
\]
Every reflexive tensor associated to a finite-dimensional \(\mathrm{SL}_3\)-representation is then maximal Cohen–Macaulay. At each isolated singular point, (SC7) produces a torsion-free algebraic connection on the tangent bundle of the punctured germ that preserves the chosen volume form. No global connection on \(Y_{\mathrm{reg}}\) or local flatness is asserted.

The fixed conclusion (SC7), and hence the local connection, also holds for a fully reduced irrational numerical-dimension-one Chern-zero nef class when \(W^3\equiv0\), as proved below. No growing-weight conclusion for numerical dimension one is claimed.

## One fixed auxiliary sheaf

Set
\[
\mathcal F=\Omega_Y^{[1]}\oplus T_Y.
\tag{SC8}
\]
It is a fixed reflexive sheaf of rank six, locally free on \(U\), with trivial determinant. The adjoint-module construction and growing-degree vanishing in the [general part of the reflexive-duality proof](general-reflexive-duality-selection.md#an-adjoint-module-on-the-main-projective-component) apply to \(\mathcal F\). Hence
\[
H^q\bigl(Y,(\operatorname{Sym}^{n_j}\mathcal F)^{**}\otimes L_j\bigr)=0
\qquad(q\ge2)
\tag{SC9}
\]
whenever \(n_j=o(t_j)\). Only this one rank-six projectivization is needed.

Here is the representation-theoretic passage from (SC9) to (SC3). For a three-dimensional vector space \(V\), put
\[
B_{a,b}=\operatorname{Sym}^aV\otimes\operatorname{Sym}^bV^*.
\]
Contraction \(\Delta\) and insertion of the identity tensor \(c\in V\otimes V^*\) give the natural characteristic-zero decomposition
\[
B_{a,b}=\ker\Delta\ \oplus\ cB_{a-1,b-1},
\tag{SC10}
\]
with the second term omitted if \(ab=0\). This follows from the elementary commutation relation between multiplication by \(\sum x_i y_i\) and \(\sum\partial_{x_i}\partial_{y_i}\); repeated contraction gives a projection onto the harmonic part. The kernel is the irreducible highest-weight \((a,b)\) representation. Its highest vector can be taken to be \(x_1^a y_3^b\), and subtraction of the dimensions in (SC10) gives the rank in (SC2).

The projections are universal rational combinations of tensor contraction and insertion. They therefore apply naturally to vector bundles. The bidegree decomposition also makes \(B_{a,b}\) a direct summand of
\[
\operatorname{Sym}^{a+b}(V\oplus V^*).
\tag{SC11}
\]
On \(U\), this exhibits \(\mathcal E_{a,b}|_U\) as a direct summand of \(\operatorname{Sym}^{a+b}\mathcal F|_U\). The inclusion, projection, and their composition identities extend uniquely across codimension two to reflexive sheaves. Thus \(\mathcal E_{a,b}\) is a direct summand of \((\operatorname{Sym}^{a+b}\mathcal F)^{**}\). The same applies to its dual by exchanging \(a,b\). Equation (SC9) proves (SC3), uniformly in both highest-weight parameters.

## Paired Euler characteristic

Every \(\mathrm{SL}_3\)-representation has trivial determinant, and its degree-two Chern character is a scalar multiple of the unique invariant quadratic polynomial on the trace-zero Cartan subalgebra. Consequently, on \(U\),
\[
\operatorname{ch}_1(\mathcal E_{a,b}|_U)=0,
\qquad
\operatorname{ch}_2(\mathcal E_{a,b}|_U)
=\kappa_{a,b}\operatorname{ch}_2(\Omega_U^1)
\tag{SC12}
\]
for a rational scalar \(\kappa_{a,b}\); the dual has the same scalar. No bound on this scalar is needed below.

The singular Riemann–Roch localization argument in the [reflexive-duality theorem](general-reflexive-duality-selection.md#twisting-without-a-local-complete-intersection-hypothesis) now applies unchanged. Its degree-one cycle is a multiple of the intrinsic crepant second Chern cycle, plus a cycle supported on singular curves. Both pair to zero with \(W\). Therefore
\[
\chi(\mathcal E_{a,b}\otimes L)
=\frac{r_{a,b}L^3}{6}+\chi(\mathcal E_{a,b})
\qquad(L\in W).
\tag{SC13}
\]
The finite-defect duality identity applies to every reflexive sheaf on a Gorenstein threefold:
\[
\chi(\mathcal E_{a,b})+\chi(\mathcal E_{a,b}^*)=d_{a,b}.
\tag{SC14}
\]
Adding (SC13) for the two dual representations proves (SC4).

For the connection representation used below, \((a,b)=(2,1)\), the rank is fifteen and \(\kappa_{2,1}=20\). Indeed,
\[
\operatorname{Sym}^2\Omega_U^1\otimes T_U
\simeq\mathcal E_{2,1}|_U\oplus\Omega_U^1.
\tag{SC15}
\]
The symmetric-square formula gives \(\operatorname{ch}_2(\operatorname{Sym}^2\Omega_U^1)=5\operatorname{ch}_2(\Omega_U^1)\). Since all first Chern classes vanish, the tensor-product formula makes the character on the left side of (SC15) equal to \((3\cdot5+6)\operatorname{ch}_2(\Omega_U^1)\); subtracting the last summand gives twenty.

## Sparse weight and recurrence

Let \(\Lambda\subset W\) be a full Cartier lattice. Minimality of the rational envelope means that the continuous flow
\[
\mathbf R\longrightarrow W/\Lambda,
\qquad t\longmapsto t\beta
\tag{SC16}
\]
is dense. For each \(\varepsilon>0\), its returns to the \(\varepsilon\)-ball around zero have bounded gaps. To prove the latter assertion, the translates of that ball by negative positive-time orbit points cover the compact torus. A finite subcover has times in some interval \([0,M(\varepsilon)]\). Starting from any time \(T\), one of those times gives a return in \([T,T+M(\varepsilon)]\).

Suppose (SC5) holds. Fix \(c>0\) and an unbounded collection of weights with
\[
d_{a,b}/r_{a,b}\ge c(a+b).
\tag{SC17}
\]
Choose \(\varepsilon_j\downarrow0\), put \(M_j=M(\varepsilon_j)\), and select weights from this collection with heights
\[
n_j=a_j+b_j\ge\max\{j,M_j\}.
\]
Apply the return property with starting time \(n_j/\varepsilon_j\). It yields Cartier approximants
\[
L_j=t_j\beta+\delta_j\in\Lambda,
\quad \|\delta_j\|\le\varepsilon_j,
\quad
\frac{n_j}{\varepsilon_j}\le t_j
\le\frac{n_j}{\varepsilon_j}+M_j.
\tag{SC18}
\]
In particular \(n_j=o(t_j)\), so (SC3) applies. There is no requirement that the heights \(n_j\) occur with bounded gaps.

The transverse case \(\beta^2W\ne0\) already has the rational nef span by the established big-direction argument. Thus assume the tangent case
\[
\beta^2W=0.
\tag{SC19}
\]
Then
\[
|L_j^3|
\le C\bigl(t_j\varepsilon_j^2+\varepsilon_j^3\bigr)
\le C\bigl(n_j\varepsilon_j+M_j\varepsilon_j^2+\varepsilon_j^3\bigr)
=o(n_j).
\tag{SC20}
\]

If rational pseudoeffective classes did not span \(W\), let \(W_0\) be their proper rational span. Minimality gives \(\beta\notin W_0\), so \(L_j\notin W_0\) eventually and \(L_j\) is not pseudoeffective. Both Schur representations in (SC4) are direct summands of cotangent tensor powers after using the volume form to replace tangent factors by second exterior powers. The established tensor-section obstruction therefore makes their \(L_j\)-twisted \(H^0\) vanish. Together with (SC3), this makes each Euler characteristic nonpositive. On the other hand, dividing (SC4) by \(r_{a_j,b_j}\) and using (SC17)–(SC20) gives a strictly positive sum. This contradiction proves the rational pseudoeffective span; the existing small-fixed-part theorem supplies the rational nef span in the same envelope.

When \(W^3\equiv0\) and a fixed \(d_{a,b}>0\), the same argument needs only fixed weights and ordinary bounded-error lattice approximants. Equation (SC4) is then positive without any growth estimate.

## Global exclusion

Under (SC1), either selection conclusion just proved satisfies the spanning hypothesis of the [equidimensional Chern-cover theorem](general-equidimensional-chern-cover.md#from-a-rational-span-to-one-contraction). It forces positive augmented irregularity and quotient singularities. Every reflexive tensor sheaf on that quotient target is maximal Cohen–Macaulay, so every \(d_{a,b}\) is zero. This contradicts the positive defect used for selection.

Thus (SC5) is impossible. Nonnegativity of the defects gives exactly (SC6), with a maximum over the finitely many weights of each height. In particular, even the pure symmetric defects satisfy
\[
\frac{d_{m,0}}{r_{m,0}}=o(m)
\tag{SC21}
\]
on every such reduced target. This strengthens the preceding exclusion, which required growth along a prescribed arithmetic progression.

If \(W^3\equiv0\), no fixed positive \(d_{a,b}\) is possible, proving (SC7). Reflexivity already gives depth at least two, and local duality turns the vanishing of \(\mathcal Ext^1\) into depth three at closed points. Complete reducibility of finite-dimensional \(\mathrm{SL}_3\)-representations extends this maximal Cohen–Macaulay statement from irreducible Schur sheaves to every associated reflexive tensor sheaf.

These conclusions do not supply a new positive defect at an arbitrary nonquotient germ. They constrain the possible local behavior on a global target in (SC1). The independent [Schur–Casimir obstruction](general-schur-casimir-obstruction.md) explains why varying the representation alone does not circumvent the common Riemann–Roch threshold when the defects vanish.

## Irrational square-zero class

Keep the canonical target and crepant source hypotheses, and now assume that \(\beta\) is nef, intrinsically Chern-zero, has numerical dimension one and irrational ray, and has no fully \(\beta\)-null prime. Suppose \(W^3\equiv0\). The [square-zero fixed-index argument](general-square-zero-null-contraction.md#the-fixed-index-argument) supplies a nonempty relatively open cone of classes in \(W\) whose restriction to an auxiliary normal Cartier surface is ample. Its fixed-sheaf vanishing applies to any torsion-free coherent sheaf, so it applies simultaneously to any fixed pair \(\mathcal E_{a,b},\mathcal E_{b,a}\).

The derivation of (SC4) uses neither numerical dimension two nor the ample-section condition on \(\beta\), and still applies. If \(d_{a,b}>0\), at least one of the two constant Euler indices is positive. For every rational class \(u\) in the auxiliary open cone, sufficiently divisible large multiples \(L=nu\) have vanishing cohomology in degrees at least two. The positive index forces a tensor section, hence pseudoeffectivity of \(u\). Such rational classes span \(W\), and the existing small-fixed-part theorem gives a rational nef span. The [Chern-cover implication for irrational square-zero classes](general-equidimensional-chern-cover.md#from-a-rational-span-to-one-contraction) then makes \(Y\) a quotient target, contradicting \(d_{a,b}>0\). Therefore (SC7) and the maximal Cohen–Macaulay conclusion hold in this numerical-dimension-one setting as well.

## Local connection

Let \(p\in Y\) be an isolated singular point, let \(R=\mathcal O_{Y,p}\), and let \(U_p=\operatorname{Spec}R\setminus\{p\}\). Fix the nonvanishing volume form \(\omega\) induced by \(\omega_Y\simeq\mathcal O_Y\). On \(U_p\), put
\[
\mathcal K=\ker\!\left[
\operatorname{Sym}^2\Omega_{U_p}^1\otimes T_{U_p}
\xrightarrow{\operatorname{tr}}\Omega_{U_p}^1
\right].
\tag{SC22}
\]
The trace map has the natural splitting
\[
\theta\longmapsto A_\theta,
\qquad
A_\theta(v,w)=\frac{\theta(v)w+\theta(w)v}{4}.
\tag{SC23}
\]
Indeed, for fixed \(v\), the trace of \(w\mapsto A_\theta(v,w)\) is \(\theta(v)\). The rank-fifteen kernel is \(\mathcal E_{2,1}|_{U_p}\), with determinant twists trivialized by \(\omega\).

If \(d_{2,1}=0\), local duality and the affine puncture sequence give
\[
H^1(U_p,\mathcal K)
\simeq H^2_{\mathfrak m}(\mathcal E_{2,1,p})=0.
\tag{SC24}
\]
In particular this holds under (SC1) and \(W^3\equiv0\), or under the preceding irrational square-zero hypotheses, by (SC7).

Choose an affine cover of \(U_p\) carrying étale coordinates. On each member there is a coordinate torsion-free connection \(\nabla_i^0\). Write \(\nabla_i^0\omega=\theta_i\otimes\omega\), and set
\[
\nabla_i=\nabla_i^0+A_{\theta_i}.
\tag{SC25}
\]
The correction is symmetric, so torsion remains zero. On the top exterior cotangent power it changes the induced connection by minus its trace; hence \(\nabla_i\omega=0\). Differences \(\nabla_i-\nabla_j\) are sections of \(\mathcal K\) and form a Čech cocycle. Equation (SC24) makes this cocycle a coboundary. Correcting each local connection by the resulting \(\mathcal K\)-valued zero-cochain gives a global algebraic torsion-free, volume-preserving connection on \(T_{U_p}\).

This is a local conclusion at isolated singularities. Vanishing of the local Ext defects does not identify \(H^1(Y_{\mathrm{reg}},\mathcal K)\) with zero, and no global gluing on the whole smooth locus has been proved.

## Flatness boundary

A connection with these properties need not itself be flat, even on a simply connected punctured smooth germ. On \(\mathbf C^3\), let \(e_1,e_2,e_3\) be the coordinate fields and set
\[
\nabla_{e_1}e_1=e_2,
\qquad
\nabla_{e_2}e_2=e_1,
\qquad
\nabla_{e_i}e_j=0\text{ otherwise}.
\tag{SC26}
\]
This connection is torsion free and has zero trace, hence preserves the coordinate volume. Its curvature is
\[
R(e_1,e_2)=[E_{21},E_{12}]=E_{22}-E_{11}\ne0.
\tag{SC27}
\]
The same holds on \(\mathbf C^3\setminus\{0\}\), whose fundamental group is trivial. This example only prevents declaring the constructed connection flat; it does not rule out the existence of a different flat connection.

The available uniformization theorem has a stronger hypothesis: [Greb–Kebekus–Peternell, Definition 1.15 and Corollary 1.16](https://arxiv.org/pdf/1307.5718#page=4) require the tangent bundle on the smooth locus of a klt space to be flat, meaning defined by a fundamental-group representation. They then conclude quotient singularities. A proof of flatness or a separate quotient criterion from the local connection constructed above is still missing.
