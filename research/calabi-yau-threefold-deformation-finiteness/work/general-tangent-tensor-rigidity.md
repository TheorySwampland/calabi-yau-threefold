# Tangent tensor rigidity and a rational inertia counterexample

Date: 2026-10-25. This note studies actual cotangent bundles in the finite-birational-group residual. It proves a uniform twist gap in smooth families, identifies the tangent Atiyah obstruction to symmetric differentiation, and records the deformation invariance that prevents locally trivial canonical deformations from creating a tensor detector. An explicit compact quotient also shows that a rational \(A_1/V_4\) inertia graph and vanishing tangent-representation indices do not imply a tensor. Its failure of the required ordinary Chern-null hypothesis is proved explicitly. Independent mathematical review remains pending. No tensor is manufactured from the full nef Chern-zero residual.

## Result

Let \(X\) be a smooth projective threefold with \(\omega_X\simeq\mathcal O_X\) and full \(\mathrm{SU}(3)\) holonomy. Write \(E_a=\operatorname{Sym}^a\Omega_X^1\), including \(E_0=\mathcal O_X\).

* In any smooth projective family through \(X\), sufficiently nearby fibers have a uniform positive lower bound on the ratio of the numerical size of a tensor's line-bundle twist to its symmetric degree. The bound applies simultaneously to every positive degree and every line bundle.
* For every line bundle \(L\), the space of global holomorphic differential operators is
    \[
    \operatorname{Diff}_{\mathrm{hol}}(E_a\otimes L,E_b\otimes L)
    =
    \begin{cases}
    \mathbb C\,\mathrm{id},&a=b,\\
    \mathbb C\,\nabla_L,&(a,b)=(0,1)\text{ and }\operatorname{at}(L)=0,\\
    0,&\text{otherwise}.
    \end{cases}
    \tag{TR1}
    \]
    Here \(\nabla_L\) is the unique holomorphic connection when one exists; for \(L=\mathcal O_X\), it is \(d\).
* In a locally trivial family of projective canonical threefolds with trivial canonical bundle, the presence or absence of the [degree-36 symmetric tensor detector](general-fixed-degree-tensor-selection.md#result) is constant.
* There is a projective Gorenstein canonical quotient \(Y=Z/V_4\) with twelve rational transverse-\(A_1\) curves, sixteen \(V_4\) enhancement points, and four enhancement incidences on every curve, such that every tangent-representation Euler index vanishes but \(\widetilde q(Y)=0\) and every positive-degree reflexive symmetric differential vanishes. For a projective crepant resolution \(q:X\to Y\), every nonzero nef \(\beta\in N^1(Y)_{\mathbb R}\) satisfies \(c_2(X)q^*\beta>0\). Thus this example is outside the attained Chern-null residual.

The first statement is stronger than checking upper semicontinuity in any finite list of symmetric degrees. The second concerns holomorphic differential operators, including common line twists; it does not estimate the poles of meromorphic operators. The third requires local triviality of the singular family. The fourth isolates a missing hypothesis in selection from the inertia graph alone; finiteness of the example's birational automorphism group is not asserted.

## Uniform twist gap

Let \(\pi:\mathcal X\to\Delta\) be a smooth projective family over a small disk, with \(X_0=X\). Use the Gauss–Manin identification to put a fixed norm \(\|\cdot\|\) on the real cohomology groups \(H^2(X_t,\mathbb R)\). Using all of \(H^2\), rather than a presumed constant Néron–Severi group, allows the algebraic classes to vary.

There are \(\epsilon>0\) and a neighborhood \(U\) of \(0\) such that

\[
H^0\!\left(X_t,\operatorname{Sym}^m\Omega_{X_t}^1\otimes L\right)\ne0
\quad\Longrightarrow\quad
\|c_1(L)\|\ge\epsilon m
\tag{TR2}
\]

for every \(t\in U\), every integer \(m>0\), and every line bundle \(L\) on \(X_t\). The constant depends on the family and the chosen norm; no moduli-wide constant is asserted.

To prove this, form the relative projective bundle

\[
p:\mathcal P=\mathbb P(\Omega^1_{\mathcal X/\Delta})\longrightarrow\mathcal X,
\qquad
\zeta=c_1(\mathcal O_{\mathcal P}(1)),
\tag{TR3}
\]

with the convention \(p_*\mathcal O_{\mathcal P}(m)=\operatorname{Sym}^m\Omega^1_{\mathcal X/\Delta}\). Suppose (TR2) fails. There are \(t_j\to0\), positive integers \(m_j\), and line bundles \(L_j\) with a nonzero section and

\[
\frac{\|c_1(L_j)\|}{m_j}\longrightarrow0.
\tag{TR4}
\]

The corresponding effective divisors \(D_j\) on \(P_{t_j}\) define closed positive currents

\[
T_j=\frac{[D_j]}{m_j},
\qquad
[T_j]=\zeta_{t_j}+p_{t_j}^*\frac{c_1(L_j)}{m_j}.
\tag{TR5}
\]

Choose a relatively ample line bundle on \(\mathcal P\), with smoothly varying fiberwise Kähler forms \(\eta_t\). The masses \(\int_{P_{t_j}}T_j\wedge\eta_{t_j}^4\) are bounded, since they are the intersection numbers of the convergent classes in (TR5) with a fixed relative ample class. After a differentiable trivialization, the complex structures and metrics vary smoothly. Positivity and the mass bound therefore give uniform bounds on the coefficient measures of these currents with respect to a fixed background metric.

Weak compactness of bounded measures gives a subsequential limit \(T_0\) on \(P_0\). Closedness passes to the limit. Type \((1,1)\) and positivity also pass to the limit because the complex structures converge smoothly. Pairing with closed test forms shows that \([T_0]=\zeta_0\). Thus \(\mathcal O_{P_0}(1)\) is pseudoeffective.

This contradicts [Gachet, Theorem 1.2](https://arxiv.org/pdf/2009.10044v2#page=2): pseudoeffectivity of the cotangent sheaf on a projective klt variety with numerically trivial canonical class forces positive augmented irregularity. A smooth threefold with full \(\mathrm{SU}(3)\) holonomy has augmented irregularity zero. This proves (TR2). Notice that the compactness proof does not require \(m_j\to\infty\).

In particular, if a meromorphic symmetric tensor of degree \(m\) on a nearby fiber has poles bounded by an effective Cartier divisor \(D\), then

\[
\|[D]\|\ge\epsilon m.
\tag{TR6}
\]

Consequently, moving within a smooth family cannot circumvent the [sublinear-twist obstruction](general-sublinear-tensor-selection.md) by allowing the symmetric degree to grow while approaching a full-holonomy fiber. This is a bound for actual meromorphic tensors, not for arbitrary differential operators with meromorphic coefficients.

## Principal symbol

Suppose \(D:E_a\otimes L\to E_b\otimes L\) is a holomorphic differential operator of positive order \(k\). Its nonzero principal symbol is a section of

\[
\operatorname{Sym}^k T_X\otimes\operatorname{Hom}(E_a,E_b).
\tag{TR7}
\]

The common line twist cancels. By the [Bochner principle](https://arxiv.org/pdf/1704.01408#page=30), every holomorphic tensor on the Ricci-flat manifold \(X\) is parallel. Hence (TR7) is a holonomy-invariant homomorphism

\[
\operatorname{Sym}^k V\otimes\operatorname{Sym}^a V
\longrightarrow\operatorname{Sym}^b V,
\qquad V=\Omega^1_{X,x}.
\tag{TR8}
\]

The tensor product on the left has irreducible highest weights \((a+k-2i,i)\), for \(0\le i\le\min(a,k)\). Thus (TR8) is nonzero precisely when \(b=a+k\), and then its space is one-dimensional. The principal symbol is a nonzero scalar multiple of complete symmetrization. Rescale \(D\) so that this scalar is one.

For order zero the same argument gives only scalar identities when \(a=b\). It remains to decide whether the positive-order symmetrization symbol lifts.

## Subprincipal obstruction

Represent a symmetric tensor in local coordinates by a polynomial \(u(x,v)\), homogeneous of degree \(a\) in the tangent variable \(v\), and put

\[
A=v\cdot\partial_x.
\]

The coordinate expression \(A^k\) has the required principal symbol. Coordinate-flat torsion-free connections on overlapping charts differ by a tensor in

\[
\mathcal A=\operatorname{Sym}^2\Omega_X^1\otimes T_X.
\]

Their differences represent the tangent Atiyah class \(\operatorname{at}(T_X)\in H^1(X,\mathcal A)\). For \(C\in\mathcal A\), write

\[
Q_C=C(v,v)\cdot\partial_v,
\qquad
R_C=C(v,v)\cdot\partial_x.
\]

Modulo operators of order at most \(k-2\), the change of \(A^k\) under a connection difference is, up to one uniform sign convention,

\[
K_{a,k}(C)
=kQ_CA^{k-1}-\frac{k(k-1)}2R_CA^{k-2}
\in\mathcal S_{a,k},
\tag{TR9}
\]

where the second term is absent for \(k=1\), and

\[
\mathcal S_{a,k}
=\operatorname{Sym}^{k-1}T_X\otimes
\operatorname{Hom}(E_a,E_{a+k}).
\]

For example, the coefficient in (TR9) follows by expanding \((A+Q_C)^k\) to first order in \(C\), retaining only differential order \(k-1\), and using \([A,Q_C]=-R_C\) at the level of that symbol. Derivatives of \(C\) contribute only lower differential order.

Evaluate (TR9) on a pure input tensor and a pure derivative jet defined by the same covector \(\xi\). The result is

\[
k\left(a+\frac{k-1}{2}\right)
\xi\bigl(C(v,v)\bigr)\,\xi(v)^{a+k-2}.
\tag{TR10}
\]

For \(a+k\ge2\), this shows that \(K_{a,k}\) is injective. The exceptional case \((a,k)=(0,1)\) is precisely ordinary differentiation of functions.

A line-bundle frame change with logarithmic derivative \(\ell\) contributes the subprincipal symbol

\[
J_k(\ell)=k\ell(v)A^{k-1}.
\tag{TR11}
\]

For a pure-trace connection difference

\[
C_\tau(u,v)=\tau(u)v+\tau(v)u,
\]

one computes

\[
K_{a,k}(C_\tau)=(2a+k-1)J_k(\tau).
\tag{TR12}
\]

Conversely, (TR10) shows that \(K_{a,k}(C)+J_k(\ell)=0\) forces \(C(v,v)\) to be a scalar multiple of \(\ell(v)v\) for every \(v\), and hence forces \(C\) to be pure trace. Therefore the induced map

\[
\mathcal A_0
:=\ker\!\left(\operatorname{tr}:\mathcal A\to\Omega_X^1\right)
\longrightarrow
\mathcal S_{a,k}/\operatorname{im}J_k
\tag{TR13}
\]

is injective. It is a map of bundles associated to representations of \(\mathrm{GL}_3\). Reductivity supplies an equivariant left inverse, so it is a split injection of holomorphic vector bundles and remains injective on \(H^1\).

If the required global differential operator existed, its local subprincipal terms would trivialize the Čech cocycle

\[
K_{a,k}\bigl(\operatorname{at}(T_X)\bigr)
+J_k\bigl(\operatorname{at}(L)\bigr)
\quad\text{in }H^1(X,\mathcal S_{a,k}).
\tag{TR14}
\]

The trace of \(\operatorname{at}(T_X)\) is \(c_1(T_X)=0\). The trace decomposition of \(\mathcal A\), together with (TR13), then forces \(\operatorname{at}(T_X)=0\). The [Atiyah connection criterion](https://doi.org/10.1090/S0002-9947-1957-0086359-5) would give a holomorphic connection on \(T_X\), and its rational Chern classes would vanish on the compact Kähler manifold. In particular \(c_2(X)\) would vanish. This contradicts the positive Chern–Weil pairing \(c_2(X)\cdot H>0\) of a nonflat Ricci-flat metric with any ample class \(H\).

This rules out every case \(a+k\ge2\). When \((a,k)=(0,1)\), the only obstruction is \(\operatorname{at}(L)\), and the operator is a holomorphic connection on \(L\). Any two such connections differ by a holomorphic one-form; that space vanishes under full \(\mathrm{SU}(3)\) holonomy. Together with the order-zero calculation, this proves (TR1).

The coefficients growing with \(a\) and \(k\) in (TR9) do not by themselves imply a lower bound on the pole divisor of a meromorphic lift. Multiplying a nonzero cohomology class by a nonzero scalar does not measure how much twisting kills that class. Thus this obstruction closes the holomorphic differentiation construction, while leaving its meromorphic version dependent on additional global estimates.

## Spectral consequence

If \(F=\mathbb S_\lambda\Omega_X^1\) is a homogeneous Schur bundle, then

\[
H^0(X,\operatorname{End}(F)\otimes\Omega_X^1)=0.
\tag{TR15}
\]

Indeed, the central \(\mu_3\subset\mathrm{SU}(3)\) acts trivially on \(\operatorname{End}(F)\) and nontrivially on \(\Omega_X^1\), so the Bochner invariant space is zero. Common line twists do not change this argument. Direct sums of distinct Schur bundles can carry Higgs fields; for instance, the symmetric-power comultiplication supplies degree-lowering arrows. However, all positive-degree characteristic coefficients lie in \(H^0(X,\operatorname{Sym}^m\Omega_X^1)=0\). Such Higgs fields have spectral support in the zero section and do not produce a nonzero symmetric differential through their characteristic polynomial.

## Locally trivial canonical deformation

Let \(\mathcal Y\to\Delta\) be a locally trivial family of projective canonical threefolds with trivial canonical bundle. By [Bakker–Guenancia–Lehn, Corollary 3.10](https://benjamin-bakker.github.io/kahlerdecomp.pdf#page=22),

\[
\widetilde q(Y_t)=\widetilde q(Y_0)
\quad\text{for all }t.
\tag{TR16}
\]

Combining this with the fixed-degree detector gives

\[
H^0(Y_t,\operatorname{Sym}^{[36]}\Omega_{Y_t}^1)\ne0
\quad\Longleftrightarrow\quad
\widetilde q(Y_0)>0.
\tag{TR17}
\]

In particular, any quotient deformation that satisfies the local-triviality conclusion of the [rational inertia graph reduction](general-rational-inertia-graph.md#setup-and-result) stays in the tensor-free branch when its initial augmented irregularity is zero. This statement uses that reduction as an input; it does not extend local triviality to arbitrary deformations or smoothings of the canonical target.

The uniform current argument above applies directly to smooth relative cotangent bundles. No uniform singular-family pole bound is claimed here, since a simultaneous adapted projectivization with controlled exceptional correction would require further work.

## Compact rational inertia counterexample

Use coordinates \((t,x,y,z,w)\) on \((\mathbb P^1)^5\). Choose general forms

\[
f_i(x,y)=\sum_{\epsilon,\eta\in\{0,1\}}
a^{(i)}_{\epsilon\eta}
x_0^{2\epsilon}x_1^{2-2\epsilon}
y_0^{2\eta}y_1^{2-2\eta},
\qquad
h_i(z,w)=z_0^2A_i(w)+z_1^2B_i(w),
\tag{TR18}
\]

for \(i=0,1\), with \(A_i,B_i\) binary quadratics. Define

\[
Z=\{t_0f_0+t_1f_1=0,\quad t_0h_0+t_1h_1=0\}
\subset(\mathbb P^1)^5.
\tag{TR19}
\]

Here is a nonempty open choice giving a smooth example. The first pencil is the pullback of a general \((1,1)\)-pencil under squaring both coordinates. Its two downstairs basepoints avoid the branch divisors and lift to eight transverse basepoints. The second pencil is the pullback of a general \((1,2)\)-pencil under squaring the \(z\)-coordinate; its four downstairs basepoints similarly lift to eight transverse points. The incidence surfaces \(S_1,S_2\) are the blow-ups of \(\mathbb P^1\times\mathbb P^1\) at these basepoints. They are smooth rational elliptic surfaces, and their exceptional curves provide sections.

Each elliptic surface has finitely many singular values. Reparameterizing one base by a general element of \(\mathrm{PGL}_2\) makes the two singular-value sets disjoint, preserving all the stated sign symmetries. Thus \(Z=S_1\times_{\mathbb P^1}S_2\) is smooth: at every point at least one of the two differentials to the base is surjective. The two defining multidegrees in (TR19) add to \((2,2,2,2,2)\), so adjunction gives \(\omega_Z\simeq\mathcal O_Z\).

The Koszul resolution also gives \(H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0\): its two intermediate negative line bundles have an \(\mathcal O_{\mathbb P^1}(-1)\) factor and hence no cohomology, while the last term is the ambient canonical bundle. Every fiber over the base is a product with at least one smooth elliptic factor, so its Euler characteristic is zero. Additivity over the finitely many singular values yields \(e(Z)=0\).

For completeness, \(Z\) is simply connected. Over the complement of the singular values it is a smooth fibration with fiber \(E_1\times E_2\) and a section. Its fundamental group is generated by the fiber group and the section's base loops. Inclusion of this open subset surjects onto \(\pi_1(Z)\), while the base loops die because the section extends over \(\mathbb P^1\). Each elliptic-factor loop dies as well: using a section of the other elliptic surface embeds the corresponding rational surface \(S_i\) into \(Z\), and \(S_i\) is simply connected. This is the standard Schoen argument; compare [Gachet–Lin–Wang, Lemma 4.8](https://arxiv.org/pdf/2210.02779#page=18). Consequently \(Z\) has full \(\mathrm{SU}(3)\) holonomy.

Let \(\iota_x,\iota_y,\iota_z\) negate the second homogeneous coordinate in the indicated factor, and put

\[
a=\iota_x\iota_z,
\qquad b=\iota_y\iota_z,
\qquad c=ab=\iota_x\iota_y.
\tag{TR20}
\]

These generate \(G\simeq V_4\). The equations are invariant. Each nonidentity element changes two ambient signs and hence preserves the residue volume form. The quotient \(Y=Z/G\) is therefore projective Gorenstein canonical with \(\omega_Y\simeq\mathcal O_Y\).

The fixed locus of \(c\) consists of four smooth elliptic curves: the four coordinate vertices of \(S_1\) occur at four distinct base values, and the corresponding \(S_2\)-fibers are smooth by disjointness of the singular-value sets. For \(a\), choose a coordinate pole of \(x\) and a coordinate pole of \(z\). The corresponding fixed curve is the fiber product of two rational double covers of the base, one from each elliptic surface. Their branch values lie in the respective singular-value sets, so their two-element branch sets are disjoint. The fiber product is connected and smooth; Riemann–Hurwitz gives genus one. There are four such curves. The same argument applies to \(b\).

On each fixed elliptic curve the remaining involution has four fixed points and rational quotient. On an \(a\)- or \(b\)-curve the quotient is explicitly one of the rational double covers just described. On a \(c\)-curve it is the coordinate involution of a smooth elliptic fiber, again with four fixed points. The common fixed points are obtained by choosing poles of \(x,y,z\), followed by either of the two solutions for \(w\). There are \(2^3\cdot2=16\) points. Their faithful tangent representation has the three distinct nontrivial characters of \(V_4\), hence is the standard diagonal subgroup of \(\mathrm{SL}_3\).

It follows that the singular locus of \(Y\) has

\[
r=12,\qquad v=16,\qquad d_j=4\quad(1\le j\le12).
\tag{TR21}
\]

Here \(r\) counts normalized rational \(A_1\) curves, \(v\) counts enhancement points, and \(d_j\) counts incidences. The generic transverse singularity is \(A_1\), whose Dynkin diagram has a single vertex, so no additional component-label cover occurs. Eight singular curves are horizontal of degree two over the original base; the four \(c\)-curves are vertical.

## Vanishing index and tensor

Write \(p:Z\to Y\). For any finite-dimensional algebraic representation \(R\) of \(\mathrm{SL}_3\), use the volume form to define \(R(T_Z)\), and let \(\mathcal E_R\) be its associated reflexive sheaf on \(Y\). Then

\[
\mathcal E_R=(p_*R(T_Z))^G,
\qquad
\chi(Y,\mathcal E_R)=\frac14\sum_{g\in G}\chi_g(Z,R(T_Z)).
\tag{TR22}
\]

The sheaf identity holds on the free locus and extends reflexively. Taking invariants is exact in characteristic zero, which gives the Euler formula.

The identity contribution is zero. With \(c_1(Z)=0\), every degree-three characteristic polynomial occurring in Riemann–Roch for an \(\mathrm{SL}_3\)-representation is a multiple of \(c_3(Z)\), and \(\int_Zc_3(Z)=e(Z)=0\).

For \(g\ne1\), every fixed component \(E\) is elliptic. The tangent eigenvalue is \(1\), and \(g\) acts by \(-I\) on its rank-two normal bundle \(N\). Adjunction gives \(\det N\simeq K_E\simeq\mathcal O_E\). Because the two normal eigenvalues are equal, the degree-one term of the equivariant Chern character of \(R(T_Z)|_E\) is a linear combination of \(c_1(T_E)\) and \(c_1(N)\); both vanish. If \(n_1,n_2\) are the normal Chern roots, the Lefschetz denominator is

\[
\operatorname{ch}_g(\lambda_{-1}N^*)
=(1+e^{-n_1})(1+e^{-n_2})
=4-2c_1(N)=4
\tag{TR23}
\]

through degree one, and \(\operatorname{Td}(E)=1\). Thus every fixed-curve Lefschetz contribution vanishes. No splitting of \(N\), or degree-zero claim for its individual line summands, is needed. Equation (TR22) proves

\[
\chi(Y,\mathcal E_R)=0
\quad\text{for every algebraic }R.
\tag{TR24}
\]

Nevertheless, Bochner gives \(H^0(Z,\operatorname{Sym}^m\Omega_Z^1)=0\) for every \(m>0\). A reflexive symmetric differential on \(Y\) pulls back over the free locus and extends across the codimension-two complement in the smooth variety \(Z\). Therefore

\[
H^0(Y,\operatorname{Sym}^{[m]}\Omega_Y^1)=0
\quad(m>0).
\tag{TR25}
\]

Likewise, the normalized pullback of a finite quasi-étale cover of \(Y\) to \(Z\) is étale by purity and hence trivial on each connected component. Every connected cover of \(Y\) is consequently a quotient of \(Z\) by a subgroup of \(G\), and has irregularity zero. Thus \(\widetilde q(Y)=0\). Removing the fixed curves from the simply connected smooth threefold \(Z\) does not change its fundamental group, so also \(\pi_1(Y_{\mathrm{reg}})=V_4\).

This is a globally developable compact example. In particular, the maps from the Euclidean orbifold curve groups of its four-marked rational inertia curves to the finite ambient group have infinite kernel. Developability alone does not supply the finite-kernel hypothesis in a global inertia selection argument.

## Ordinary Chern pairing

A projective crepant resolution \(q:X\to Y\) is provided by [Bridgeland–King–Reid, Theorem 1.2](https://arxiv.org/pdf/math/9908027#page=4). Rational singularities and the invariant cohomology of \(Z\) give \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), while crepancy gives \(\omega_X\simeq\mathcal O_X\).

For every real divisor class \(\beta\) on \(Y\), transverse surface slicing gives

\[
c_2(X)q^*\beta
=\frac14c_2(Z)p^*\beta
+\frac32\sum_{j=1}^{12}\beta C_j.
\tag{TR26}
\]

Indeed, first take a general ample section avoiding the enhancement points and meeting each \(C_j\) transversely. Each resulting \(A_1\) point has orbifold Euler weight \(1/2\), while its exceptional \(\mathbb P^1\) has Euler characteristic \(2\), giving the correction \(3/2\). Adjunction cancels the equal cubic terms between the three surface Euler numbers. Linearity extends the identity to every real divisor class. The isolated \(V_4\) points contribute nothing to this codimension-two formula.

Let \(F\) be a fiber divisor of \(Z\to\mathbb P^1\), and let \(E_1,E_2\) denote the elliptic-factor curve classes of a smooth product fiber. Since the critical-value sets of \(S_1,S_2\) are disjoint, there is an exact tangent sequence

\[
0\longrightarrow T_Z\longrightarrow
p_1^*T_{S_1}\oplus p_2^*T_{S_2}
\longrightarrow f^*T_{\mathbb P^1}\longrightarrow0.
\]

Using \(c_1(S_i)\) equal to the elliptic fiber class and \(c_2(S_i)=12[\mathrm{pt}]\), its Chern character gives

\[
c_2(Z)=12([E_1]+[E_2]).
\tag{TR27}
\]

If \(\delta\) is nef and \(c_2(Z)\delta=0\), then its restriction to a smooth product fiber is nef and orthogonal to the ample product polarization \(E_1+E_2\). That restriction is numerically zero. Consequently, for an ample \(H\) on \(Z\),

\[
\delta FH=F^2H=0,
\qquad \delta^2H\ge0.
\]

The Hodge-index signature of \((D_1,D_2)\mapsto D_1D_2H\) forces \(\delta\in\mathbb R_{\ge0}F\). This argument needs neither a nef-cone decomposition nor a nonisogeny assumption on the elliptic factors.

Let \(B\) be the descended base class on \(Y\), so \(p^*B=F\). The eight horizontal singular curves have base degree two and the four vertical curves have degree zero. Therefore

\[
\sum_j BC_j=16,
\qquad
c_2(X)q^*B=24.
\tag{TR28}
\]

If \(\beta\) is nef, both terms on the right of (TR26) are nonnegative. Equality would first force \(p^*\beta\) to lie on the fiber ray, hence \(\beta=aB\) for \(a\ge0\), and then (TR28) would force \(a=0\). Thus

\[
\beta\ne0,\quad\beta\text{ nef}
\quad\Longrightarrow\quad
c_2(X)q^*\beta>0.
\tag{TR29}
\]

The rational graph and all vanishing representation indices therefore leave genuine full-holonomy compact examples. The ordinary Chern-null condition excludes this particular example completely. A solution of the remaining selection problem must use that condition, or a consequence of it, beyond the graph, developability, and index data established here.
