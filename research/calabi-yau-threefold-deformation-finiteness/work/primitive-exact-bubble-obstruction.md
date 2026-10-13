# The remaining exact Kähler bubble

Date: 2026-10-14. Status: derived restrictions on the remaining bubble, an explicit explanation of the limitations of cohomological and finite-jet arguments, and a conditional contact-filling obstruction. No degree bound or exclusion of Stenzel bubbles is proved.

## Setup

Use the primitive Picard-rank-one setting of [the four-period obstruction](primitive-energy-escape.md):

\[
\operatorname{Pic}(X_i)/\operatorname{tors}=\mathbf Z[H_i],\qquad
d_i=H_i^3,\qquad
[\omega_i]=\frac{c_1(H_i)}{d_i^{1/3}},\qquad
\int_{X_i}\omega_i^3=1.
\]

The compact threefolds are smooth strict Calabi–Yau threefolds, and the metrics are Ricci-flat Kähler. Consider smooth pointed Kähler convergence on an exhaustion,

\[
\phi_i^*(r_i^{-2}g_i,J_i, r_i^{-2}\omega_i)
\longrightarrow(g_\infty,J_\infty,\omega_\infty),\qquad r_i\longrightarrow0,
\]

to a complete smooth bubble \(M\), and write

\[
\lambda_i=r_i^2d_i^{1/3}.
\tag{1}
\]

The separate [two-period and energy argument](primitive-two-period-bubble.md) shows that, under bounded \(c_2(X_i)H_i\), a nonflat AC bubble with nonflat smooth tangent cone must have \([\omega_\infty]=0\) and \(\lambda_i\to0\). It gives the same conclusion for a nonflat curvature-maximum bubble with Euclidean volume growth, using the earlier ALE exclusion. This note starts from those conclusions and does not repeat their proof.

## Exact AC geometry is Stein

Suppose \(M\) is asymptotically conical Kähler, with the usual positive decay rate and derivative control, and

\[
[\omega_\infty]=0\quad\text{in }H^2(M,\mathbf R).
\tag{2}
\]

Then \(M\) is Stein. This is stated in [Conlon–Hein, Corollary 3.14(i)](https://arxiv.org/pdf/1205.6347#page=12); their Appendix A gives the underlying argument. An AC Kähler manifold is 1-convex and has a Remmert reduction to a normal Stein space. Its exceptional locus is the maximal positive-dimensional compact analytic subset. If \(Z\subset M\) were such a subset of complex dimension \(k>0\), exactness and Kähler positivity would give the contradiction

\[
0=\int_Z\omega_\infty^k>0.
\]

Thus the exceptional locus is empty and the Remmert reduction is an isomorphism. This excludes nontrivial resolution geometry while leaving Stein smoothings possible. It does not by itself assert that every remaining bubble is an affine algebraic variety.

For an AC Calabi–Yau manifold, exactness also gives a global Kähler potential:

\[
\omega_\infty=\sqrt{-1}\,\partial\bar\partial u,
\]

by [Conlon–Hein, Corollary A.3(i)](https://arxiv.org/pdf/1205.6347#page=25). This supplies no uniform control of the potential or its derivatives in the compact sequence.

## Topological information transported from the compact manifold

There is a further consequence of the four-period calculation that does not require an AC hypothesis or bounded \(c_2H\). Let \(Z\) be any fixed integral four-cycle in \(M\). On its compact support, smooth convergence gives

\[
\int_{\phi_i(Z)}\omega_i^2=r_i^4O(1).
\]

The primitive rank-one integral pairing gives

\[
[\phi_i(Z)]
=m_i\operatorname{PD}(c_1(H_i))+\operatorname{tors},\qquad
\int_{\phi_i(Z)}\omega_i^2=m_i d_i^{1/3},\qquad m_i\in\mathbf Z.
\tag{3}
\]

Since \(d_i^{1/3}\ge1\), equation (3) forces \(m_i=0\) for all sufficiently large \(i\). Thus each fixed four-cycle has eventually torsion image in \(H_4(X_i,\mathbf Z)\).

On a compact neighborhood of \(Z\), the pulled-back complex tangent bundles and \(T_M\) have the same Chern classes for large \(i\): the converging complex structures are homotopic. Therefore

\[
\int_Zc_2(M)
=\int_{\phi_i(Z)}c_2(X_i)
=0.
\]

All real four-periods vanish, so

\[
\boxed{c_2(M)=0\quad\text{in }H^4(M,\mathbf R).}
\tag{4}
\]

This is a statement about the ordinary real Chern class; it does not assert vanishing of the curvature tensor or of a relative characteristic class at infinity.

There is an integral restriction in degree two when \(\lambda_i\to0\). For any fixed integral two-cycle \(C\subset M\),

\[
\left\langle c_1(H_i),(\phi_i)_*[C]\right\rangle
=\lambda_i\int_C\phi_i^*(r_i^{-2}\omega_i)
=\lambda_iO(1)\in\mathbf Z.
\tag{5}
\]

The integer in (5) is eventually zero. If a fixed compact domain \(K\subset M\) has finite CW type, choose finitely many generators for the free part of \(H_2(K,\mathbf Z)\). Equation (5), simultaneously for these generators, implies

\[
\boxed{c_1(\phi_i^*H_i|_K)\text{ is torsion in }H^2(K,\mathbf Z)
\quad\text{for all sufficiently large }i.}
\tag{6}
\]

The threshold may depend on \(K\). This is not a simultaneous assertion over an increasing exhaustion, and torsion does not mean the holomorphic line bundle is trivial on the transported domain.

## Finite jets on the Stein bubble

For a holomorphic vector bundle \(E\) on a Stein manifold \(M\), any finite collection of finite jets is realized by a global holomorphic section. Let \(Z\) be the finite analytic subscheme encoding those jets, with coherent ideal sheaf \(\mathcal I_Z\). The exact sequence

\[
0\longrightarrow\mathcal I_ZE
\longrightarrow E
\longrightarrow E|_Z
\longrightarrow0
\]

and Cartan's theorem B give

\[
\boxed{H^0(M,E)\longrightarrow H^0(Z,E|_Z)\text{ is surjective}.}
\tag{7}
\]

For the cohomological theorem and the quotient-section argument, see [Serre, *Cohomologie et fonctions de variables complexes*, Theorem B and §2](https://www.numdam.org/item/SB_1951-1954__2__213_0.pdf#page=3).

At a fixed point and order, one can choose preimages of a jet-space basis. Their finite-dimensional span already has surjective evaluation there, and hence on a neighborhood where the corresponding determinant remains nonzero. Thus finite-order generic jet surjectivity is compatible with the local Stein geometry of a nonflat exact bubble.

Equation (7) imposes no uniform norm, growth, or extension bound. It does not identify these sections with limits of the particular spaces \(H^0(X_i,H_i)\). Likewise, generic surjectivity of a compact jet-evaluation map gives no lower bound for its smallest singular value in the rescaled metrics. The maps may become arbitrarily ill-conditioned, and right inverses or realizing sections may have diverging norms.

Accordingly, the Stein comparison does not construct a compact counterexample to a global jet theorem. It identifies the missing input in a proposed transfer to a bubble: quantitative estimates on the actual compact sections or differential operators are needed in addition to their generic ranks.

## First jet defect and the Seshadri constant

In the compact primitive very ample branch, let \(k_0\) be the first order at which the complete section space of \(H\) fails to generate jets at a very general point \(x\). This integer is finite because \(H^0(X,H)\) is finite-dimensional. The standard jet and adjoint-generation inequalities give

\[
\boxed{k_0-1\le\varepsilon(H;x)\le k_0+3.}
\tag{7a}
\]

For the lower bound, generation of \((k_0-1)\)-jets implies that their order is at most the Seshadri constant. For the upper bound, \(\varepsilon(H;x)>k+3\) implies generation of \(k\)-jets by \(K_X+H\); here \(K_X\simeq\mathcal O_X\). Apply the contrapositive at \(k=k_0\). The source is [Demailly, *Singular Hermitian metrics on positive line bundles*, Theorem 6.4 and Proposition 6.8](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/bayreuth.pdf#page=13).

Thus a uniform first-defect bound is equivalent up to an additive constant to a uniform upper bound on the very-general Seshadri constant. The usual inequality \(\varepsilon(H;x)\le(H^3)^{1/3}\) does not provide the needed independent bound. No such upper bound using \(c_2(X)H=12\) is established here. This reformulation also supplies no quantitative lower bound on rescaled jet-evaluation singular values.

## The Atiyah class on a Stein manifold

The Atiyah class of a holomorphic vector bundle \(E\) is the extension class of

\[
0\longrightarrow\Omega_M^1\otimes E
\longrightarrow J^1E
\longrightarrow E
\longrightarrow0,
\]

and lies in

\[
\operatorname{At}(E)\in
H^1(M,\Omega_M^1\otimes\operatorname{End}E).
\]

This is the obstruction to a holomorphic connection; see [Atiyah, *Complex analytic connections in fibre bundles*](https://doi.org/10.1090/S0002-9947-1957-0086359-5). Cartan's theorem B makes the displayed cohomology group zero when \(M\) is Stein. In particular,

\[
\boxed{\operatorname{At}(T_M)=0.}
\tag{8}
\]

The same coherent-cohomology argument splits each finite jet-bundle extension as an extension of holomorphic vector bundles. It does not select compatible splittings, give a flat connection, or make the Ricci-flat metric's Chern connection flat. Thus passing only a cohomological Atiyah-class condition to the Stein bubble supplies no additional curvature obstruction.

## The Stenzel comparison

Consider the affine quadric

\[
Q=\left\{z\in\mathbf C^4:\ f(z):=\sum_{a=1}^4z_a^2=1\right\}.
\]

Its Stenzel metric is complete Ricci-flat Kähler and AC to the ordinary double-point cone, with rate \(-3\). The metric has a global Kähler potential. See [Conlon–Hein, Proposition 5.11 and Lemma 5.14](https://arxiv.org/pdf/1205.6347#page=22).

The manifold \(Q\) is diffeomorphic to \(T^*S^3\), so it retracts onto \(S^3\) and has

\[
H^2(Q,\mathbf Z)=H^4(Q,\mathbf Z)=0.
\]

Its stable tangent trivialization is explicit. The hypersurface tangent sequence is

\[
0\longrightarrow T_Q
\longrightarrow\mathcal O_Q^{\oplus4}
\xrightarrow{\ df\ }\mathcal O_Q
\longrightarrow0,
\qquad df_z(v)=2\sum_a z_av_a.
\]

The holomorphic map

\[
\sigma(1)=\frac12(z_1,z_2,z_3,z_4)
\]

satisfies \(df\circ\sigma=1\). Consequently

\[
\boxed{T_Q\oplus\mathcal O_Q\simeq\mathcal O_Q^{\oplus4}.}
\tag{9}
\]

All positive-degree Chern classes of \(T_Q\) vanish. The Kähler form is exact, its Atiyah class vanishes, and every finite jet of a holomorphic function is realizable, while the Stenzel Ricci-flat metric is nonflat. This model is consistent with (2), (4), (7) and (8). It demonstrates the limitation of those local conditions; it is not a construction of the proposed compact unbounded-degree sequence.

## A conditional quotient-collar obstruction

There is a route from a sufficiently controlled small quotient collar to an obstruction that avoids an analytic deformation family and does not use the Chern-energy bound. Let \(G\subset U(3)\) be nontrivial and finite, acting freely on \(S^5\). The standard contact link

\[
(S^5/G,\xi_{\mathrm{std}})
\]

has no Weinstein filling. This is [Zhou, *On fillings of contact links of quotient singularities*, Proposition 2.5](https://arxiv.org/html/2208.06086v3#S2.SS1); it applies in complex dimension at least three and does not require terminality.

Here is a sufficient geometric configuration that the rank-one topology excludes. Suppose \(s_i\to0\) and \(U_i\Subset X_i\) are smooth domains with the following properties, for uniform constants:

* \(\overline U_i\subset B_{g_i}(x_i,Cs_i)\).
* The boundary is strictly pseudoconvex and its induced contact structure is contactomorphic to \((S^5/G,\xi_{\mathrm{std}})\).
* On a collar of the boundary, \(\omega_i=d\beta_i\), with \(|\beta_i|_{g_i}\le Cs_i\) and \(\operatorname{Area}_{g_i}(\partial U_i)\le Cs_i^5\).

A collar converging smoothly after rescaling by \(s_i^{-2}\) to a fixed flat quotient annulus, with its standard complex structure and outward spherical boundary, provides the last two properties. Strict pseudoconvexity is open under this convergence, and Gray stability identifies the nearby contact distribution with the standard one. The annulus has vanishing real second cohomology, so a primitive exists; a fixed bounded right inverse for \(d\) gives the indicated scale bound. The actual smooth collar and the containment \(U_i\subset B(x_i,Cs_i)\) remain hypotheses. Stating that a macroscopic regular locus is flat does not establish them.

To rule out the displayed configuration, suppress the index. Choose a cutoff \(\chi\), supported in the collar and equal to one near \(\partial U\), and define

\[
\alpha=\omega-d(\chi\beta)\quad\text{on }U.
\]

It vanishes near the boundary and extends by zero to a smooth closed two-form on \(X\). The product \(\alpha\wedge\chi\beta\) has compact support in the interior of the collar: \(\alpha=0\) near the boundary, while \(\chi=0\) at the other end. Hence

\[
\alpha^2-\alpha\wedge\omega
=-d(\alpha\wedge\chi\beta),
\qquad [\alpha]^2=[\alpha][\omega].
\tag{10}
\]

Since \(H^2(X,\mathbf R)=\mathbf R[\omega]\), write \([\alpha]=t[\omega]\). Pairing (10) with \([\omega]\), using \(\int_X\omega^3=1\), yields

\[
t^2=t,\qquad t\in\{0,1\}.
\tag{11}
\]

On the other hand, Stokes' theorem gives

\[
t=\int_X\alpha\wedge\omega^2
=\int_U\omega^3-\int_{\partial U}\beta\wedge\omega^2.
\tag{12}
\]

Ricci-flat Bishop–Gromov volume comparison and \(U\subset B(x,Cs)\) imply \(\int_U\omega^3=O(s^6)\). The collar estimates give the same bound for the absolute value of the boundary term. Thus \(|t|=O(s^6)<1\) for sufficiently small \(s\), and (11) forces \(t=0\).

The restrictions of \(\alpha\) and \(\omega\) to \(U\) differ by an exact form, so \([\alpha]=0\) on \(X\) implies

\[
\boxed{[\omega|_U]=0\quad\text{in }H^2(U,\mathbf R).}
\tag{13}
\]

The interior of a relatively compact strictly pseudoconvex domain is 1-convex: a strictly plurisubharmonic defining function near the boundary gives a proper exhaustion strictly plurisubharmonic outside a compact subset. Exact Kähler positivity then excludes every positive-dimensional compact analytic subset. The Remmert argument above makes \(U\) Stein. Its smooth strictly pseudoconvex boundary therefore has a Weinstein filling, contradicting Zhou's result.

Consequently no sequence of domains satisfying these controlled small-quotient-collar hypotheses exists. The argument uses rank-one real second cohomology, normalized total volume, Ricci-flat volume comparison and the specified collar geometry. It does not assume \(c_2H\) is bounded.

The unresolved step is producing such a domain and collar from the actual compact degeneration. The exact Stein structure of a deepest AC bubble does not identify the boundary of a larger domain enclosing every intermediate scale. Nor does flatness of the macroscopic regular locus supply the required standard quotient boundary or the control in (12). The contact theorem alone cannot be applied to an arbitrary exact symplectic filling; this argument supplies the stronger Stein conclusion only after all the stated collar hypotheses are available.

## Quotient collar without a size bound

The [later quotient-collar lemma](primitive-diameter-escape.md#a-quotient-collar-obstruction) removes the enclosed-size hypothesis: the exterior Stokes sign and \(b_2=1\) force the pseudoconvex side to be exact. Unpolarized flat-limit compactness supplies such a collar in a bounded-diameter, degree-growing sequence. The resulting degree theorem uses no critical \(L^3\) bound.
