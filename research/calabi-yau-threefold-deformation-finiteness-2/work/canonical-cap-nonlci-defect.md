# Non-lci cap and the degree-one Du Bois defect

Author: Lacia. Date: 2026-10-28. Status: a local and global defect formula, an actual canonical Fano cap with a 17-dimensional relative obstruction space, and a first-order boundary-surjectivity statement; new deductions await independent review.

## Result

The isolated-lci vanishing in the frozen [local-deformation theorem](canonical-cap-local-deformation.md) does not extend automatically to canonical Gorenstein fourfold singularities.

There is an actual projective canonical Gorenstein Fano fourfold \(W\), with one isolated non-lci singularity and a smooth anticanonical Calabi–Yau boundary \(X\), for which

\[
b_3(W)=0,\qquad
\dim_{\mathbf C}\mathcal H^1(\underline\Omega_W^1)_v=17,
\qquad
\dim_{\mathbf C}\operatorname{Ext}^2_W(L_W,\omega_W)=17.
\tag{1}
\]

The local defect has dimension 12 in cone weight one and dimension 5 in cone weight two. Its full finite-length module is retained; it is not replaced by the dimension of its reduced fiber.

Nevertheless, this \(W\) has a smooth projective crepant resolution \(Y\) with \(b_3(Y)=0\). The frozen resolution-production theorem therefore gives an **open boundary image** for this same cap. Thus (1) is a counterexample to automatic obstruction-space vanishing, not an actual obstruction to boundary production and not a counterexample to openness.

There are two general statements behind the example. For any canonical Gorenstein Fano fourfold \(W\) smooth near a smooth ample anticanonical boundary, put

\[
F=\Omega_W^{[1]},\qquad
\mathcal V=\mathcal H^1(\underline\Omega_W^1),\qquad
V=H^0(W,\mathcal V).
\tag{2}
\]

The singularities are isolated, and there is an exact sequence

\[
\boxed{
0\longrightarrow V\xrightarrow{d_2}H^2(W,F)
\longrightarrow\operatorname{Gr}_F^1H^3(W,\mathbf C).
}
\tag{3}
\]

In particular, if \(b_3(W)=0\), then

\[
\boxed{
\operatorname{Ext}^2_W(L_W,\omega_W)\simeq V^\vee.
}
\tag{4}
\]

On the other hand, under that same \(b_3(W)=0\) hypothesis, the boundary map is always surjective on first-order tangent spaces, including in the non-lci case. This follows from a separate duality argument below. It does not supply formal smoothness or an open image in general.

## The degree-zero comparison and the depth condition

For a klt variety, there is a natural identification

\[
\mathcal H^0(\underline\Omega_W^1)\simeq\Omega_W^{[1]}.
\tag{5}
\]

The exact primary chain is [Huber–Jörder, *Differential forms in the h-topology*, Theorem 5.4, printed p. 461, and Theorem 7.12, printed p. 471](https://algebraicgeometry.nl/2014-4/2014-4-020.pdf#page=13). The first identifies h-differentials with reflexive forms on klt spaces; the second identifies their derived Zariski pushforward with the Du Bois complex. In particular (5) is not inferred by replacing Kähler differentials with reflexive forms inside an unproved Hodge decomposition.

Let \(\pi:\widetilde W\to W\) be a good resolution and \(E\) its reduced exceptional divisor. Since the singular locus is finite,

\[
\underline\Omega_W^1
\simeq R\pi_*\Omega^1_{\widetilde W}(\log E)(-E),
\qquad
\mathcal V=R^1\pi_*\Omega^1_{\widetilde W}(\log E)(-E).
\tag{6}
\]

A useful general vanishing criterion is

\[
\operatorname{depth}_{p}\Omega_W^{[1]}\ge3
\quad\text{at every singular point }p
\quad\Longrightarrow\quad\mathcal V=0.
\tag{7}
\]

Indeed, canonical singularities are rational and hence Du Bois. Apply [Popa–Shen–Vo, *Injectivity and vanishing for the Du Bois complexes of isolated singularities*, Theorem A, p. 2](https://arxiv.org/pdf/2409.18019v2#page=2), with \(k=1\): its vanishing range is \(0<i<\operatorname{depth}\mathcal H^0(\underline\Omega^1)-1\). Their Remark 7.3, p. 15, supplies the resolution formulation (6).

Reflexivity alone supplies depth at least two, which is insufficient for (7). The example below has depth exactly two. Thus rationality and the degree-zero comparison do not furnish the stronger depth hypothesis.

## The global transgression

The quotient complex of the natural inclusion

\[
F=\mathcal H^0(\underline\Omega_W^1)
\longrightarrow\underline\Omega_W^1
\]

has cohomology only in positive degrees, supported at the finite singular locus. Its hypercohomology sequence begins, in the relevant range, as

\[
\begin{aligned}
H^1(W,F)&\longrightarrow
\mathbb H^1(W,\underline\Omega_W^1)
\longrightarrow V\xrightarrow{d_2}H^2(W,F)\\
&\longrightarrow
\mathbb H^2(W,\underline\Omega_W^1).
\end{aligned}
\tag{8}
\]

Proper Du Bois Hodge–de Rham degeneration identifies the two hypercohomology groups with \(\operatorname{Gr}_F^1H^2(W,\mathbf C)\) and \(\operatorname{Gr}_F^1H^3(W,\mathbf C)\). Functoriality and degeneration are recorded in [Popa–Shen, *Du Bois complexes of cones over singular varieties, local cohomological dimension, and K-groups*, Lemma 2.1, printed pp. 136–137](https://imar.ro/journals/Revue_Mathematique/pdfs/2025/1-2/9.pdf#page=4).

For this Fano ambient, the first map in (8) is surjective. Kawamata–Viehweg vanishing gives \(H^1(W,\mathcal O_W)=H^2(W,\mathcal O_W)=0\). The analytic exponential sequence and GAGA therefore identify

\[
\operatorname{Pic}(W)\xrightarrow{c_1}H^2(W,\mathbf Z).
\tag{9}
\]

Consequently the complex vector space \(H^2(W,\mathbf C)\), and hence its Hodge graded piece in (8), is spanned by first Chern classes of line bundles. For a line bundle with transition functions \(g_{ij}\), its Čech class \(d\log g_{ij}\) lies in \(H^1(W,\Omega_W^1)\), maps into \(H^1(W,F)\), and gives precisely that first Chern class in the degree-one Du Bois Hodge piece. Thus all those generators already lift through the first map of (8).

It follows that the edge map from \(\operatorname{Gr}_F^1H^2(W,\mathbf C)\) to \(V\) is zero, and the local transgression \(d_2\) is injective. This proves (3). Notice that the transgression has not been discarded: it is exactly how the local defect enters the global sheaf cohomology.

The frozen duality argument applies without an lci assumption and identifies

\[
\operatorname{Ext}^2_W(L_W,\omega_W)
\simeq H^2(W,\Omega_W^{[1]})^\vee.
\tag{10}
\]

Equation (4) follows when \(b_3(W)=0\). More generally (3) retains a possible contribution from \(\operatorname{Gr}_F^1H^3(W)\); no surjectivity onto that last term is asserted.

The conclusion (4) concerns an obstruction **space**. It does not say that the relative deformation obstruction map takes a nonzero value in it.

## The actual canonical cone

Let \(S\subset\mathbf P^3\) be a smooth cubic surface, and put

\[
Z=\mathbf P^1\times S,\qquad
L=\mathcal O_{\mathbf P^1}(2)\boxtimes\mathcal O_S(1)=-K_Z.
\tag{11}
\]

Use the full anticanonical ring \(R=R(Z,L)\). The line bundle is very ample and its ring is generated in degree one: it is the appropriate Segre product of the cubic surface coordinate ring and the second Veronese ring of \(\mathbf P^1\). Its full section-ring construction makes it normal.

The affine cone

\[
C=\operatorname{Spec}R
\]

is smooth away from its vertex, and the zero-section contraction

\[
\operatorname{Tot}(L^{-1})\longrightarrow C
\tag{12}
\]

is a smooth resolution. Kodaira vanishing gives the cone rationality criterion \(H^i(Z,L^m)=0\) for \(i>0\), \(m\ge0\). Alternatively, the [full-section-ring criterion](canonical-cap-index-topology.md#strictness-and-the-full-quotient-ring) directly gives Cohen–Macaulayness, and its canonical module is \(R(-1)\), since \(K_Z=-L\).

The total space in (12) has canonical bundle

\[
p^*(K_Z\otimes L)\simeq\mathcal O.
\]

The cone is Gorenstein with trivial canonical sheaf. The discrepancy divisor of (12) is supported on its single zero section, whose normal bundle is \(L^{-1}\). Restricting the difference of the two trivial canonical classes to that section forces its coefficient to be zero, since \(L\) is ample. Thus (12) is crepant and the vertex is canonical. These assertions concern an actual isolated fourfold singularity.

It is non-lci for a concrete algebraic reason. There are

\[
h^0(Z,L)=3\cdot4=12,\qquad
h^0(Z,L^2)=5\cdot10=50.
\]

The minimal embedding dimension of the cone vertex is therefore 12, while its dimension is four. Its space of independent quadratic defining equations has dimension

\[
\binom{13}{2}-50=28>8=12-4.
\tag{13}
\]

Since there are no linear equations, these quadrics are minimal generators of the local ideal in its minimal regular ambient. A complete intersection of codimension eight cannot require 28 such generators.

## The exact local weight calculation

For an affine full section cone over a smooth polarized variety, the degree-one Du Bois cohomology has the positive-weight decomposition

\[
H^0\!\left(C,\mathcal H^1(\underline\Omega_C^1)\right)
\simeq
\bigoplus_{m\ge1}
\left[
H^1(Z,\Omega_Z^1\otimes L^m)
\oplus H^1(Z,L^m)
\right].
\tag{14}
\]

This is [Popa–Shen, Theorem 2.6(1), printed p. 140](https://imar.ro/journals/Revue_Mathematique/pdfs/2025/1-2/9.pdf#page=8). The second summands vanish here by Kodaira vanishing. Formula (14) includes the positive-weight splitting; no unproved cancellation of an Atiyah-extension connecting map is imposed.

For \(m\ge1\), the restricted Euler sequence and the cubic conormal sequence are

\[
\begin{gathered}
0\longrightarrow\Omega^1_{\mathbf P^3}(m)|_S
\longrightarrow\mathcal O_S(m-1)^{\oplus4}
\longrightarrow\mathcal O_S(m)\longrightarrow0,\\
0\longrightarrow\mathcal O_S(m-3)
\longrightarrow\Omega^1_{\mathbf P^3}(m)|_S
\longrightarrow\Omega_S^1(m)\longrightarrow0.
\end{gathered}
\tag{15}
\]

Multiplication of sections is surjective in the first sequence, and the intermediate cohomology of line bundles on the cubic surface vanishes. Consequently \(H^1(S,\Omega^1_{\mathbf P^3}(m)|_S)=H^2(S,\Omega^1_{\mathbf P^3}(m)|_S)=0\). The second sequence and \(K_S=\mathcal O_S(-1)\) give

\[
H^1(S,\Omega_S^1(m))
\simeq H^2(S,\mathcal O_S(m-3))
\simeq H^0(S,\mathcal O_S(2-m))^\vee.
\tag{16}
\]

Their dimensions are 4 for \(m=1\), 1 for \(m=2\), and zero for \(m\ge3\).

The \(\mathbf P^1\) summand of \(\Omega_Z^1\otimes L^m\) has zero \(H^1\): its \(\mathbf P^1\) twist is \(\mathcal O(2m-2)\), and the surface factor has positive twist. Künneth applied to the other summand gives

\[
\dim H^1(Z,\Omega_Z^1\otimes L^m)
=
\begin{cases}
3\cdot4=12,&m=1,\\
5\cdot1=5,&m=2,\\
0,&m\ge3.
\end{cases}
\tag{17}
\]

Thus the complete local defect has dimension

\[
\boxed{\dim_{\mathbf C}\mathcal H^1(\underline\Omega_C^1)_v=17.}
\tag{18}
\]

By (5), its degree-zero Du Bois sheaf is reflexive. Reflexivity gives depth at least two, while (7) and (18) exclude depth at least three. Hence \(\operatorname{depth}_v\Omega_C^{[1]}=2\). This is an actual canonical Gorenstein failure of the extra depth hypothesis.

## A global Fano cap retaining the defect

Compactify by the projective cone

\[
W=\operatorname{Proj}R[t],\qquad\deg t=1,
\qquad A=\mathcal O_W(1).
\tag{19}
\]

Its vertex neighborhood \(t\ne0\) is exactly the affine cone above; all other points are smooth. The canonical-module computation gives

\[
\omega_W\simeq\mathcal O_W(-2A).
\tag{20}
\]

Thus \(W\) is canonical Gorenstein Fano. Here the **canonical Cartier index is one**, while the **Fano index is two**. To check the latter precisely, use its projective resolution

\[
f:Y=\mathbf P_Z(\mathcal O_Z\oplus L^{-1})\longrightarrow W,
\tag{21}
\]

with the quotient convention for projective bundles. If \(\xi=\mathcal O_Y(1)\), the contracted section \(E\simeq Z\) has \(\xi|_E=L^{-1}\), and

\[
f^*A=\xi+p^*L,\qquad K_Y=-2f^*A.
\tag{22}
\]

A line bundle pulled back from \(W\) restricts trivially to \(E\). In \(\operatorname{Pic}(Y)=p^*\operatorname{Pic}(Z)\oplus\mathbf Z\xi\), this forces it to be a power of \(\xi+p^*L\). Since pullback along \(f\) is injective and \(A\) exists, \(\operatorname{Pic}(W)=\mathbf Z[A]\). This proves that the Fano index in (20) is exactly two. Equation (22) also proves that \(f\) is crepant.

Choose a section \(s\in H^0(Z,L^2)\) with smooth zero divisor, and take the member

\[
X=\{t^2-s=0\}\in|2A|.
\tag{23}
\]

Its coefficient of \(t^2\) is nonzero, so it avoids the vertex. Projection identifies it with the smooth double cover of \(Z\) branched along \((s=0)\). Adjunction gives \(K_X=0\); the double-cover identity \(\pi_*\mathcal O_X=\mathcal O_Z\oplus L^{-1}\), with \(L^{-1}=K_Z\), gives \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). This is an actual smooth strict ample anticanonical boundary, with \(W\) smooth near it.

Topologically, \(W\) is obtained from \(Y\) by collapsing the section \(E\) to the vertex. In the relative cohomology sequence, restriction \(H^k(Y)\to H^k(E)\) is surjective because the projection \(p:Y\to Z\) supplies a section on cohomology. The projective-bundle formula therefore gives

\[
H^2(W,\mathbf C)=\mathbf C\,c_1(A),\qquad
H^3(W,\mathbf C)=H^1(Z,\mathbf C)(-1)=0.
\tag{24}
\]

The local defect in (18) is the entire \(V\) of this cap. Equations (3)–(4), or directly the lifted generator \(d\log A\) in (8), yield

\[
H^2(W,\Omega_W^{[1]})\simeq V\simeq\mathbf C^{17},
\qquad
\operatorname{Ext}^2_W(L_W,\omega_W)\simeq V^\vee.
\tag{25}
\]

This establishes the global, rather than merely local, assertion in (1).

Both \(S\) and \(\mathbf P^1\) have zero odd cohomology, so the same projective-bundle formula gives \(b_3(Y)=0\). The frozen [crepant-resolution production theorem](canonical-cap-local-deformation.md#production-through-a-crepant-resolution) therefore applies to (21)–(23) and proves that the boundary image contains a full local neighborhood. Nonvanishing in (25) is compatible with this actual openness.

Finally the finite double cover pulls \(N^1(Z)\) injectively into \(N^1(X)\), so \(\rho(X)\ge\rho(Z)=8\). This example supplies no Picard-one cap and no Tonoli representative.

## First-order lifting beyond lci

There is a further general constraint on how the defect can enter the boundary problem. Let \((W,X)\) be any cap as in (2), and let

\[
\partial:H^1(X,T_X)
\longrightarrow\operatorname{Ext}^2_W(L_W,\omega_W)
\tag{26}
\]

be the relative tangent connecting map. Under compatible Serre-duality and adjunction identifications, its dual is, up to sign,

\[
\partial^\vee:
\mathbb H^2(W,L_W)
\longrightarrow H^2(X,\Omega_X^1),
\tag{27}
\]

the natural cotangent restriction.

To see the map, factor (26) at the derived level through \(R\operatorname{Hom}_X(Li^*L_W,\mathcal O_X)\) and the boundary of the coefficient sequence \(\omega_W\to\mathcal O_W\to i_*\mathcal O_X\). Duality turns this coefficient boundary into ordinary restriction \(R\Gamma(W,L_W)\to R\Gamma(X,Li^*L_W)\), shifted by three. The remaining dual map is the cotangent morphism \(Li^*L_W\to L_X\). Taking degree two gives (27). No smoothness of \(W\) away from its given neighborhood of \(X\) is used.

Du Bois naturality factors (27) as

\[
\mathbb H^2(W,L_W)
\longrightarrow\mathbb H^2(W,\underline\Omega_W^1)
=\operatorname{Gr}_F^1H^3(W,\mathbf C)
\longrightarrow H^2(X,\Omega_X^1).
\tag{28}
\]

Indeed \(L_W\to\Omega_W^1\to\underline\Omega_W^1\) and restriction to the smooth \(X\) agree with the cotangent restriction. The requisite naturality and proper degeneration are the same primary interfaces used in (8).

It follows that

\[
\dim\operatorname{coker}
\left[T^1_{(W,X)}\to H^1(X,T_X)\right]
\le\dim\operatorname{Gr}_F^1H^3(W,\mathbf C).
\tag{29}
\]

In particular \(b_3(W)=0\) implies first-order boundary surjectivity, including when (4) is nonzero. This reinforces the distinction between the available relative obstruction space and obstruction values. Higher relative lifting remains an additional question; tangent surjectivity by itself proves neither formal smoothness nor an open boundary image.

## Remaining scope

The new general implication is (7), with its exact depth hypothesis, and the actual failure outside that hypothesis is (18)–(25). The local defect can survive as the whole global relative obstruction space even when \(b_3(W)=0\). The example simultaneously shows why that fact alone does not defeat cap production: its supplied crepant resolution gives open boundary image.

For a general non-lci cap with \(b_3(W)=0\), the first-order map is now controlled by (28), but higher relative obstructions or a general openness theorem remain unresolved. Any later openness extension would still be separate from the topology and torsion issue in the frozen [index-and-topology note](canonical-cap-index-topology.md). No whole-class Tonoli exclusion beyond the established sectors is inferred here, and the original deformation-finiteness problem remains open.
