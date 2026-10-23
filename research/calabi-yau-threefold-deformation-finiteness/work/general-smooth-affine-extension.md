# Affine rigidity and Picard selection for a smooth extension

Date: 2026-10-23. Status: derived general selection criteria for the smooth affine chart in the [finite-order extension theorem](general-birational-primitive-selection.md), and an actual unbounded polarized comparison showing why the filling's Picard rank cannot be omitted. Independent mathematical review remains pending. No primitive rank-one volume bound or infinite sequence of Calabi–Yau deformation classes is obtained.

Subsequent update: the [factorial affine calculation](general-factorial-affine-selection.md) disproves unconditional algebraic stable triviality of the affine tangent bundle even for an actual strict Calabi–Yau complement. An unbounded non-Calabi–Yau comparison passes the qualitative affine selectors but has positive volume-form order at infinity. The order-zero extension and its multiplication remain essential.

## Result

Let \(S\) be a smooth connected projective surface with \(q(S)=0\) and ample \(K_S\). Start with a homogeneous flat extension of its full canonical ring to length \(65\), or to length \(7\) when the canonical embedding is projectively normal. Retain the algebraization from the preceding theorem:

\[
B/(t)=R(S,K_S),\qquad
X=\operatorname{Proj}B,\qquad
A=B/(t-1),\qquad U=\operatorname{Spec}A=X\setminus S.
\tag{1}
\]

The earlier result already proves that \(X\) is a normal Gorenstein projective threefold, that \(L=\mathcal O_X(1)\) is ample Cartier, and that smoothness of \(U\) is equivalent to smoothness of \(X\). When smooth, \(X\) belongs to the exact strict Calabi–Yau class of the input.

The following additional conclusions retain information not supplied by formal compatibility alone.

* **Uniqueness and rigidity.** A smooth affine variety has at most one smooth strict Calabi–Yau compactification with irreducible ample boundary, up to the given identification of the affine open. In (1), every algebraic automorphism of \(U\) preserves the pole-order filtration and extends to \((X,S)\). Its algebraic automorphism group is finite.
* **A finite linear rejection test.** Every filtration-preserving derivation of \(A\) is zero. In the weighted presentation from the length-\(65\) theorem, this is the vanishing of an explicitly specified linear kernel involving functions of pole order at most \(32\). In the normally generated presentation, pole order at most five suffices. A nonzero kernel therefore certifies that the affine chart is singular.
* **Exact Picard selection.** For a smooth chart,

\[
\operatorname{Pic}(U)\simeq\operatorname{Pic}(X)/\mathbf Z[L].
\tag{2}
\]

In particular, \(A\) is factorial if and only if \(\operatorname{Pic}(X)=\mathbf Z[L]\). Smooth factorial affine solutions therefore automatically give Picard rank one, a primitive ample class and a torsion-free Picard group. More generally, finiteness of \(\operatorname{Pic}(U)\) is equivalent to \(\rho(X)=1\); primitivity remains separately encoded by the canonical class of \(S\).

None of these statements assumes a fixed construction format. The theorem on uniqueness and automorphisms applies in every Picard rank.

## The compactification is determined by the affine open

Let \((X,S)\) and \((X',S')\) be smooth strict projective Calabi–Yau threefolds with irreducible ample boundaries, and suppose

\[
\phi: X\setminus S\xrightarrow{\sim}X'\setminus S'
\tag{3}
\]

is an algebraic isomorphism. It induces a birational map \(X\dashrightarrow X'\). Smooth projective minimal models with trivial canonical bundle are isomorphic in codimension one; for example this follows from [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013#page=1). Every prime divisor therefore has a strict transform on the other side.

The strict transform of \(S\) is \(S'\). Indeed, the birational map and its inverse identify the specified affine opens, and each complement has exactly one divisorial component. Consequently, as subspaces of their identified rational function field,

\[
H^0(X,\mathcal O_X(mS))
=H^0(X',\mathcal O_{X'}(mS'))\quad(m\ge0).
\tag{4}
\]

Both spaces consist of the rational functions whose divisors are bounded below by the indicated boundary multiple. Corresponding divisorial valuations give precisely the same inequalities. Taking \(\operatorname{Proj}\) of the common section ring recovers both projective varieties because the boundaries are ample. Thus (3) extends uniquely to an isomorphism of pairs.

Applying this to an automorphism of \(U\) gives

\[
\operatorname{Aut}_{\mathrm{alg}}(U)=\operatorname{Aut}(X,S).
\tag{5}
\]

The group on the right is contained in the group preserving \(L=\mathcal O_X(S)\). A sufficiently high power of \(L\) embeds \(X\), so this polarized automorphism group is a closed algebraic subgroup of a projective linear group and has finite type. On the other hand, contraction with the Calabi–Yau volume form gives

\[
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0.
\tag{6}
\]

Its Lie algebra is therefore zero. In characteristic zero it is a finite group, proving the claim. The conclusion concerns algebraic automorphisms; no assertion about all holomorphic automorphisms of the Stein manifold is needed.

One consequence for a counterexample search is that changing the finite-jet solution or its filtration while leaving the abstract smooth affine algebra unchanged cannot produce different smooth Calabi–Yau compactifications or different primitive cubes. Such a construction must actually change the affine variety.

## A bounded-pole linear test

The boundary defines the finite-dimensional pole filtration

\[
F_nA=\{f\in A:\operatorname{ord}_S(f)\ge-n\}
\simeq H^0(X,nL),\qquad F_0A=\mathbf C.
\tag{7}
\]

The Rees algebra of this filtration is \(B\). This equality uses the actual section-ring algebraization, not an arbitrarily chosen filtration of an abstract affine algebra.

**Proposition.** If \(U\) is smooth, then

\[
\{\delta\in\operatorname{Der}_{\mathbf C}(A):
\delta(F_nA)\subseteq F_nA\text{ for all }n\}=0.
\tag{8}
\]

**Proof.** Such a derivation gives a homogeneous degree-zero derivation of \(B\) which kills \(t\). It sheafifies to a global vector field on \(X\), so (6) makes it zero on \(X\). Its restriction to \(D_+(t)=U\) is the original derivation. Hence the original derivation is zero. \(\square\)

This has a finite matrix formulation. Write a homogeneous presentation used in the preceding algebraization theorem as

\[
B=\mathbf C[x_1,\ldots,x_v,t]/(F_1,\ldots,F_r),
\qquad \deg x_i=w_i,\quad \deg F_j=d_j,
\]

and put \(f_j(x)=F_j(x,1)\). Define

\[
\mathcal J_F:
\bigoplus_{i=1}^v F_{w_i}A
\longrightarrow
\bigoplus_{j=1}^r F_{d_j}A,
\qquad
(v_i)_i\longmapsto
\left(\sum_i\frac{\partial f_j}{\partial x_i}v_i\right)_j.
\tag{9}
\]

The entries lie in the asserted target: differentiating a weighted equation in \(x_i\) lowers its pole bound by \(w_i\). A kernel vector defines a derivation of \(A\) by \(\delta(x_i)=v_i\). Because \(B\) is generated by the displayed homogeneous generators and \(t\), these bounds imply preservation of every \(F_nA\). Conversely, every derivation in (8) gives such a kernel vector. Therefore

\[
\boxed{U\text{ smooth}\quad\Longrightarrow\quad
\ker\mathcal J_F=0.}
\tag{10}
\]

All spaces and multiplication maps in (9) come from finitely many graded pieces of \(B\). For the full-ring presentation obtained from \(|5K_S|\), the established bounds are

\[
w_i\le16,\qquad d_j\le32.
\tag{11}
\]

For the standard presentation of a projectively normal canonical embedding, one has \(w_i=1\) and \(d_j\le5\). Thus this necessary condition is an ordinary finite linear calculation after the compatible coefficients have been chosen. It does not require checking all polynomial vector fields of unrestricted pole order.

For example, the constant lift \(B=R[t]\) fails the test. The affine chart is the canonical cone \(A=R\), and its nonzero grading derivation \(x_i\mapsto w_i x_i\) preserves the filtration. More generally, any surviving weighted Euler derivation after lower-pole corrections certifies failure of smoothness. Vanishing of the kernel is necessary, not sufficient: singular charts with no such derivation are not excluded by (10).

## Picard group of the affine chart

For smooth \(X\) and \(U=X\setminus S\), closure of divisors gives a surjection \(\operatorname{Pic}(X)\to\operatorname{Pic}(U)\). If a divisor class becomes principal on \(U\), subtract the divisor of its rational trivialization on \(X\); the remainder is supported on the sole boundary prime \(S\). This proves the exact sequence

\[
\mathbf Z[S]\longrightarrow\operatorname{Pic}(X)
\longrightarrow\operatorname{Pic}(U)\longrightarrow0.
\tag{12}
\]

The first arrow is injective: \(S\) is ample and has positive cube, so no nonzero multiple of its class is trivial. This proves (2) directly from divisors.

Strictness gives \(\operatorname{Pic}(X)\simeq H^2(X,\mathbf Z)\) by the exponential sequence. It is finitely generated, with free rank \(\rho(X)\). Consequently

\[
\operatorname{rank}\operatorname{Pic}(U)=\rho(X)-1.
\tag{13}
\]

Since \(U\) is smooth affine, its Picard group equals its divisor class group, and its coordinate ring is factorial exactly when this group vanishes. Hence

\[
\boxed{A\text{ factorial}
\quad\Longleftrightarrow\quad
\operatorname{Pic}(X)=\mathbf Z[L].}
\tag{14}
\]

In rank one, write \(L=mH+\tau\), where \(H\) generates the free Picard group, \(m>0\), and \(\tau\) is torsion. If \(T=\operatorname{Pic}(X)_{\mathrm{tors}}\), then (12) gives

\[
0\longrightarrow T\longrightarrow\operatorname{Pic}(U)
\longrightarrow\mathbf Z/m\mathbf Z\longrightarrow0,
\qquad
|\operatorname{Pic}(U)|=m|T|.
\tag{15}
\]

The [integral extension lemma](canonical-extension.md#integral-condition) identifies \(m\) with the maximal divisibility of \(K_S\) in free integral cohomology. In particular, for primitive \(K_S\), finiteness of \(\operatorname{Pic}(U)\) selects precisely rank-one extensions and (15) reduces to \(\operatorname{Pic}(U)\simeq T\).

There is a useful sufficient construction criterion with no separate projective Picard calculation. Suppose one produces surfaces \(S_j\) and their finite homogeneous lifts as in (1), with smooth factorial affine charts, such that \(K_{S_j}^2\to\infty\). Then (14) gives smooth strict \(X_j\) with primitive ample generators \(L_j\), and

\[
L_j^3=K_{S_j}^2\longrightarrow\infty.
\tag{16}
\]

The primitive cube is invariant under the exact smooth projective deformation relation in rank one, as recorded in the [rank-one reduction](numerical-route.md#rank-one-reduction). Thus such a sequence would be an actual counterexample to the input proposition. No sequence satisfying these hypotheses is constructed here.

## Cohomology and the volume class

The rank condition in (13) is also visible in the filling itself. The divisor sequence and Kodaira vanishing give \(q(S)=0\). The rational Gysin sequence then yields

\[
H^1(U,\mathbf Q)=0,\qquad
H^2(U,\mathbf Q)\simeq H^2(X,\mathbf Q)/\mathbf Q[S],
\tag{17}
\]

and the exact sequence

\[
0\longrightarrow H^3(X,\mathbf Q)
\longrightarrow H^3(U,\mathbf Q)
\longrightarrow
\ker\bigl(i_*:H^2(S,\mathbf Q)(-1)\to H^4(X,\mathbf Q)\bigr)
\longrightarrow0.
\tag{18}
\]

The last Gysin map is surjective: it is dual to the injective weak-Lefschetz restriction \(H^2(X)\to H^2(S)\). Equations (17)–(18) are compatible with mixed Hodge structures by the logarithmic residue construction in [Deligne, *Théorie de Hodge II*, §§3.1–3.2](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=27). Their weight-three subspace is \(H^3(X)\), and the quotient in (18) has weight four.

Writing

\[
d=L^3=K_S^2,\qquad c=c_2(X)L=c_2(S)-K_S^2,
\]

one obtains

\[
b_2(U)=\rho(X)-1,\qquad
b_3(U)=b_3(X)+d+c-2-\rho(X).
\tag{19}
\]

Thus the rank-one condition is exactly \(b_2(U)=0\), not a condition on the link alone.

There is also a global residue condition on a smooth affine solution. Let \(\Omega\) be the nowhere-vanishing three-form induced from \(X\). Its compact cohomology class is nonzero, and the injection in (18) gives

\[
[\Omega|_U]\ne0\quad\text{in }H^3_{\mathrm{dR}}(U).
\tag{20}
\]

In the algebraic de Rham complex of \(A\), this says that \(\Omega|_U\) is not the differential of an algebraic two-form. Equivalently, there is no algebraic vector field \(v\) on \(U\) satisfying \(\operatorname{div}_{\Omega}(v)=1\): contraction with \(\Omega\) identifies vector fields with two-forms, and Cartan's formula gives \(d(\iota_v\Omega)=\operatorname{div}_{\Omega}(v)\Omega\). This retains the compact Calabi–Yau volume class; a smooth affine Gorenstein algebra with trivial canonical module need not have this property.

## A primitive smooth comparison with unbounded ratio limit

The following actual family shows that primitivity, simple connectivity of the canonical-cone link, normal generation, complete multiplication compatibility, and smoothness of the affine chart still do not provide a uniform gap in the natural ratio \(b_3(U)/(p_g(S)+1)\). Its filling has \(b_2(U)=1\), so it does not satisfy the rank-one selector.

Fix one smooth bicubic

\[
X_0\in|\mathcal O_{\mathbf P^2\times\mathbf P^2}(3,3)|.
\]

Write \(A_0,B_0\) for the restricted hyperplane classes. Adjunction, the hypersurface sequence and integral Lefschetz give

\[
K_{X_0}\simeq\mathcal O_{X_0},\qquad
H^1(\mathcal O_{X_0})=H^2(\mathcal O_{X_0})=0,
\qquad \pi_1(X_0)=1,
\qquad \operatorname{Pic}(X_0)=\mathbf ZA_0\oplus\mathbf ZB_0.
\tag{21}
\]

The intersections and Chern classes are

\[
A_0^3=B_0^3=0,\qquad A_0^2B_0=A_0B_0^2=3,
\]

\[
c_2(X_0)=3A_0^2+9A_0B_0+3B_0^2,
\qquad
c_3(T_{X_0})=-27(A_0^2B_0+A_0B_0^2),
\qquad \int_{X_0}c_3(T_{X_0})=-162.
\tag{22}
\]

These follow by expanding \(c(T_{X_0})=c(T_{\mathbf P^2\times\mathbf P^2})/(1+3A_0+3B_0)\). Hence \(b_3(X_0)=168\).

For \(n\ge1\), put

\[
H_n=nA_0+B_0,\qquad S_n\in|H_n|\text{ general smooth},
\qquad U_n=X_0\setminus S_n.
\tag{23}
\]

The class \(H_n\) is primitive and very ample. It is normally generated: the Segre–Veronese bundle \(\mathcal O(n,1)\) on the product is normally generated, and every restriction map in degree \(k\) is onto because

\[
H^1(\mathbf P^2\times\mathbf P^2,
\mathcal O(kn-3,k-3))=0.
\tag{24}
\]

The equality holds for all integers involved by Künneth and \(H^1(\mathbf P^2,\mathcal O(a))=0\). Restricting from \(X_0\) to \(S_n\), with \(H^1(X_0,(k-1)H_n)=0\), proves normal generation of its canonical ring too.

The surface \(S_n\) is simply connected by Lefschetz, and \(K_{S_n}=H_n|_{S_n}\) is primitive by the integral saturation statement in the [extension lemma](canonical-extension.md#integral-condition). Its circle link, the unit-circle bundle of \(K_{S_n}^{-1}\), is simply connected: the homotopy sequence and Hurewicz identify the map to the fiber group \(\mathbf Z\) with evaluation of the primitive class \(-K_{S_n}\), which is surjective.

Every \(U_n\) is an actual smooth affine chart of the homogeneous canonical-ring extension supplied by \((X_0,S_n)\). In particular, all orders of the multiplication compatibility hold. Directly from (22),

\[
d_n=H_n^3=9n(n+1),\qquad
c_n=c_2(X_0)H_n=36(n+1).
\tag{25}
\]

Equations (19) and Riemann–Roch give

\[
b_2(U_n)=1,\qquad
b_3(U_n)=9n^2+45n+200,
\]

\[
p_g(S_n)+1=h^0(X_0,H_n)
=\frac{d_n}{6}+\frac{c_n}{12}
=\frac32(n+1)(n+2).
\tag{26}
\]

Consequently

\[
b_3(U_n)-6\bigl(p_g(S_n)+1\bigr)=18n+182,
\qquad
\frac{b_3(U_n)}{p_g(S_n)+1}\longrightarrow6.
\tag{27}
\]

There can therefore be no uniform \(\epsilon>0\) giving a lower bound \(b_3(U)\ge(6+\epsilon)(p_g(S)+1)\) from just the primitive canonical class, simply connected link and smooth homogeneous extension. The exact missing feature in this comparison is

\[
\operatorname{Pic}(U_n)\simeq\mathbf Z,
\tag{28}
\]

as follows from (12). These affine algebras are not factorial and fail the rank-one condition. All the compactifications in this comparison are the same threefold \(X_0\); it gives no new unpolarized deformation class and no counterexample to the input proposition.

## Remaining requirement

The finite-jet construction can now be supplemented by exact tests retaining the compactification and its rank: smoothness of the affine chart, finiteness of its Picard group with primitive canonical boundary, or the stronger factoriality certificate (14); the bounded-pole kernel (10); and the nonexact volume class (20). Reusing an affine variety through a new marking or filtration cannot evade these conditions because the smooth compactification is unique.

No argument here forces a nonzero kernel in (10), a positive Picard rank in (13), or an exact volume form in (20) when \(K_S^2\) is large. The bicubic comparison shows specifically why the primitive-link and canonical-numerical data cannot replace the filling-rank condition. A volume proof along this route must exploit the actual smooth affine multiplication together with \(b_2(U)=0\), or its Picard-group equivalent. A counterexample construction can instead aim directly for smooth factorial affine solutions of unbounded canonical degree, which would satisfy the original rank-one and primitivity requirements by (14)–(16).
