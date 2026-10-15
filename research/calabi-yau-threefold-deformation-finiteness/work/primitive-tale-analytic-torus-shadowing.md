# Analytic correction of approximate tori and a Douady fibration

Date: 2026-10-16. Batch 33 author argument, awaiting independent review. This note supplies the analytic bridge from approximate elliptic curves with error vanishing to every order to an actual holomorphic elliptic fibration. The production of those approximate curves is a separate input. The compactification used here is described in [the end compactification note](primitive-tale-end-compactification.md).

## Statement with explicit inputs

Let \(X\) be a complex threefold containing a smooth compact divisor

\[
D=\mathbb P^1\times E,
\qquad
N_{D/X}=\operatorname{pr}_1^*\mathcal O_{\mathbb P^1}(1),
\qquad
E_p=\{p\}\times E,
\tag{1}
\]

where \(E\) is an elliptic curve. Fix an auxiliary smooth metric near \(D\). Suppose that, for every \(p\), there are embedded smooth tori \(T_{p,s}\), for sufficiently small nonzero \(s\), with the following properties in a fixed \(C^{k,\alpha}\) norm, where \(k\geq2\) and \(0<\alpha<1\):

* The tori are normal graphs over \(E_p\), and their graph sections tend to zero in \(C^{k,\alpha}\) as \(s\to0\).
* Every point \(x\in T_{p,s}\) satisfies \(c_p|s|\leq\operatorname{dist}(x,D)\leq C_p|s|\).
* Their normal Cauchy–Riemann error, defined precisely below, is \(O(|s|^N)\) in \(C^{k-1,\alpha}\) for every positive integer \(N\).

Constants may depend on \(p\), its chosen neighborhood, and \(N\). No uniform Łojasiewicz exponent over all of \(\mathbb P^1\) is required.

**Proposition.** Under these assumptions, there are a neighborhood \(V\) of \(D\), a smooth complex surface \(S\), a smooth rational curve \(C\subset S\), and a proper holomorphic submersion

\[
f:V\longrightarrow S
\tag{2}
\]

with connected elliptic fibers, such that \(f^{-1}(C)=D\), \(f|_D\) is the given projection to \(\mathbb P^1\cong C\), and \(N_{C/S}\cong\mathcal O_{\mathbb P^1}(1)\).

The proof does not require the compactification coordinate change to preserve two or more transverse Taylor coefficients. It uses a finite-dimensional real-analytic obstruction map and the ordinary finite-dimensional Łojasiewicz distance inequality.

## A real-analytic normal graph equation

Fix one fiber \(Y=E_p\). Choose an auxiliary real-analytic Riemannian metric near \(Y\). Such a choice follows, for example, by pulling back the Euclidean metric under the real-analytic embedding in [Grauert, Theorem 3, p. 470](https://www.math.ens.psl.eu/~benoist/refs/Grauert.pdf). Its normal exponential map gives a real-analytic tubular parametrization

\[
\tau:W\subset N_{\mathbb R}\longrightarrow X,
\qquad
\pi:\tau(W)\longrightarrow Y,
\tag{3}
\]

where \(N_{\mathbb R}\) is identified with the underlying real bundle of the holomorphic normal bundle \(N=N_{Y/X}\). An analytic bundle identification along the tubular fibers identifies \(\ker d\pi\) with the pullback of this fixed bundle.

For a small section \(u\in\mathcal X=C^{k,\alpha}(Y,N_{\mathbb R})\), write \(G_u(y)=\tau(u(y))\). Thus \(\pi G_u=\operatorname{id}_Y\). Choose a nowhere-zero real-analytic real vector field \(e\) on the elliptic curve \(Y\). Put

\[
P_u=\operatorname{id}-dG_u\,d\pi,
\qquad
\mathcal F(u)=P_uJ\,dG_u(e),
\tag{4}
\]

with the value of \(P_uJdG_u(e)\) transported to the fixed bundle \(N_{\mathbb R}\). This defines a real-analytic map

\[
\mathcal F:\mathcal X\supset\mathcal U
\longrightarrow
\mathcal Y=C^{k-1,\alpha}(Y,N_{\mathbb R}).
\tag{5}
\]

The coefficients are analytic on a neighborhood of a compact set, so their composition with \(u\), together with the polynomial dependence on \(du\), is analytic between these Hölder spaces. A merely smooth tubular map would not justify this assertion; the analytic choice in (3) is used here.

The equation \(\mathcal F(u)=0\) says that \(JdG_u(e)\) lies in the graph tangent plane. Since \(dG_u(e)\) and its \(J\)-image are real-linearly independent, this is equivalent to invariance of the whole tangent plane under \(J\). Consequently its zeroes are precisely the nearby embedded complex curves. Their induced complex structures are allowed to vary; no choice of a fixed complex structure on the graph domain is imposed.

The linearization \(L=d\mathcal F_0\) is the normal Dolbeault operator evaluated on \(e\), followed by an invertible real bundle map. This follows either by differentiating (4) or by using holomorphic coordinates adapted to \(Y\). In particular \(L\) is elliptic and Fredholm, with

\[
\ker L\cong H^0(Y,N)_{\mathbb R},
\qquad
\operatorname{coker}L\cong H^1(Y,N)_{\mathbb R}.
\tag{6}
\]

The normal error in the proposition means the norm of (4). Any other smooth measurement of the normal failure of the graph tangent planes to be \(J\)-invariant is locally equivalent to this one. Thus changing to the analytic tubular map changes the estimates only by bounded constants when the graph sections are small in the stated norm.

## Quantitative reduction and exact nearby curves

Choose bounded splittings

\[
\mathcal X=K\oplus\mathcal X_1,
\qquad
\mathcal Y=\operatorname{im}L\oplus H,
\tag{7}
\]

where \(K=\ker L\), and let \(P\) and \(Q\) project onto \(K\) and \(\operatorname{im}L\), respectively. The map

\[
u\longmapsto\bigl(Pu,Q\mathcal F(u)\bigr)
\tag{8}
\]

has invertible derivative at zero. The analytic Banach inverse function theorem gives its local inverse \(A(a,r)\). Set

\[
\Psi(a)=A(a,0),
\qquad
\kappa(a)=(1-Q)\mathcal F(\Psi(a)).
\tag{9}
\]

Then \(\kappa\) is a finite-dimensional real-analytic map, and \(\Psi(a)\) is an exact complex curve if and only if \(\kappa(a)=0\). For every sufficiently small graph \(u\), the bounded derivative of \(A\) gives

\[
\|u-\Psi(Pu)\|_{k,\alpha}
\leq C\|\mathcal F(u)\|_{k-1,\alpha},
\qquad
|\kappa(Pu)|
\leq C\|\mathcal F(u)\|_{k-1,\alpha}.
\tag{10}
\]

For the second estimate, use the first estimate and local Lipschitz continuity of \(\mathcal F\). This is a quantitative range correction; it does not identify the real-analytic map \(\kappa\) with a holomorphic presentation of the Douady space.

Let \(Z=\kappa^{-1}(0)\). The finite-dimensional Łojasiewicz distance inequality gives, after shrinking neighborhoods,

\[
\operatorname{dist}(a,Z)\leq C|\kappa(a)|^\theta
\quad\text{for some }0<\theta\leq1.
\tag{11}
\]

Apply the scalar inequality to \(|\kappa|^2\). A primary reference is [Bierstone–Milman, Theorem 6.4 and Remark 6.5, p. 34](https://www.numdam.org/article/PMIHES_1988__67__5_0.pdf). An accessible equivalent formulation is [Feehan, Corollary 4 and Remark 1.4](https://arxiv.org/pdf/1708.09775). All zero sets in (11) can be restricted to a fixed slightly larger parameter ball; the smaller ball on which the estimate is used has compact closure inside it.

Choosing \(a_*\in Z\) within twice this distance and using the Lipschitz bound for \(\Psi\), equations (10)–(11) show that every sufficiently small graph has an exact nearby complex graph \(u_*\) satisfying

\[
\|u-u_*\|_{k,\alpha}
\leq C\|\mathcal F(u)\|_{k-1,\alpha}^{\theta}.
\tag{12}
\]

If the error is already zero, choose \(u_*=u\). Small exact graphs are embedded smooth complex curves; their topological genus remains one.

For the graphs \(T_{p,s}\), the right side of (12) is \(O(|s|^M)\) for every fixed \(M\): apply the input error estimate with \(N>M/\theta\). In particular it is \(o(|s|)\). The resulting exact elliptic curves \(Y_{p,s}\) are therefore disjoint from \(D\), because the original tori have pointwise distance at least \(c_p|s|\) from \(D\). They converge to \(E_p\) in the graph topology as \(s\to0\). This has been proved for every \(p\).

## The Douady space must be a smooth surface

Let \(\mathcal D(X)\) be the Douady space of compact complex subspaces of a neighborhood of \(D\). The family \(p\mapsto E_p\) defines a compact embedded smooth curve

\[
C\cong\mathbb P^1\subset\mathcal D(X).
\tag{13}
\]

Injectivity is immediate; its differential is the nonzero normal section obtained by moving \(p\) inside \(D\). The universal proper flat family and the identification of the tangent space with \(H^0(Y,N_{Y/X})\) are the standard embedded deformation facts. See [Douady's original construction](https://numdam.org/articles/10.5802/aif.226/) and the explicit infinitesimal description in [Axelsson–Schumacher, Section 2](https://onlinelibrary.wiley.com/doi/full/10.1002/mana.201900126). Here \(\mathcal D(X)\) denotes the full analytic space, including its possible nonreduced structure.

The normal sequence of each fiber is

\[
0\longrightarrow\mathcal O_E
\longrightarrow N_{E_p/X}
\longrightarrow\mathcal O_E
\longrightarrow0.
\tag{14}
\]

Indeed the first term is \(N_{E_p/D}\), and the last term is \(N_{D/X}|_{E_p}\). Therefore

\[
\dim_{\mathbb C}T_{[E_p]}\mathcal D(X)
=h^0(E_p,N_{E_p/X})\leq2.
\tag{15}
\]

We next show that the local complex dimension is at least two at every point of \(C\). Suppose instead that some neighborhood of \([E_p]\) has dimension one. The known smooth curve \(C\) is then a component of its reduced analytic support. By local finiteness of analytic branches, a nearby point \([E_q]\in C\) can be chosen where the support contains no other branch. On a neighborhood of this point every represented compact curve is one of the \(E_{q'}\). But the exact curves \(Y_{q,s}\), disjoint from \(D\), converge to \(E_q\), a contradiction. This convergence holds in the local embedded deformation topology: the curves are normal graphs converging in \(C^{k,\alpha}\), so their local holomorphic graph descriptions converge and define points converging in the Douady space.

Hence the local dimension is at least two. Together with (15), it equals its embedding dimension and equals two. The corresponding analytic local ring is regular. Thus a neighborhood \(S\) of \(C\) in the full Douady space is a smooth complex surface; in particular there is no residual nonreduced thickening.

Equation (15) also now implies \(h^0(N_{E_p/X})=2\). In (14), the connecting map from \(H^0(\mathcal O_E)\) to \(H^1(\mathcal O_E)\) must vanish, so the extension splits:

\[
N_{E_p/X}\cong\mathcal O_E^{\oplus2}
\quad\text{for every }p.
\tag{16}
\]

This conclusion does not assume the vanishing of the extension class before constructing the exact curves.

## Evaluation yields the fibration

Restrict the universal family to a sufficiently small neighborhood \(S\) of \(C\):

\[
\pi:\mathcal U\longrightarrow S,
\qquad
\operatorname{ev}:\mathcal U\longrightarrow X.
\tag{17}
\]

After shrinking \(S\), the family is a proper holomorphic submersion with connected genus-one fibers. Along \(\pi^{-1}(C)\cong D\), its evaluation map is the identity on the original divisor. Its differential in the normal directions is the evaluation map

\[
H^0(E_p,N_{E_p/X})\longrightarrow N_{E_p/X}|_y.
\tag{18}
\]

By (16), this is an isomorphism at every \(y\in E_p\). The differential on the fiber tangent direction is also an isomorphism. Thus \(\operatorname{ev}\) is a local biholomorphism along the whole compact set \(D\).

It is injective on some neighborhood of this compact set. Otherwise distinct points with equal evaluations could be chosen arbitrarily close to \(D\); properness of \(\pi\) and compactness of \(C\) give limit points on \(D\). They have the same evaluation, hence are the same point, contradicting local injectivity there. By properness of \(\pi\), shrink \(S\) so that its entire inverse image lies inside this injective neighborhood. Evaluation then identifies \(\mathcal U\) biholomorphically with an open neighborhood \(V\) of \(D\). Define \(f=\pi\circ\operatorname{ev}^{-1}\). This proves (2), including properness.

Finally, \(D=f^{-1}(C)\) implies

\[
N_{D/V}\cong(f|_D)^*N_{C/S}.
\tag{19}
\]

Restricting to \(\mathbb P^1\times\{w\}\subset D\) and using (1) proves \(N_{C/S}\cong\mathcal O_{\mathbb P^1}(1)\).

## Interface with the TALE construction

The hypotheses above need only a finite number of graph derivatives, all measured along compact elliptic curves. The Li compactification charts have polynomially bounded derivative losses as \(|s|\to0\). Consequently a normal error vanishing faster than every power on the uncompactified end remains so after applying these charts. The bounds \(s_{\mathrm{new}}=s+O(|s|^{1+\nu})\) and tangential displacement \(O(|s|^\nu)\), with \(\nu>0\), are sufficient to give the required graph convergence and distance comparison. The slow tangential displacement does not enter a Taylor coefficient comparison anywhere in this proof.

This note proves the bridge conditional on the displayed approximate-torus hypotheses. Their derivation from the Ricci-flat TALE equations, the exact graph construction, and decay estimates must remain explicit in the preceding analytic argument. It makes no claim that an arbitrary decaying integrable complex structure automatically supplies those hypotheses, nor does it identify the surface \(S\) with a fixed standard neighborhood of a line in \(\mathbb P^2\).
