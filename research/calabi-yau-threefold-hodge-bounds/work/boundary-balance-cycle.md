# Boundary balance forces a cycle

Research date: 2026-10-12. This note gives a new restriction on the original component class of [toric-curve-charge.md](toric-curve-charge.md). Boundary balancing forces every non-toric component to have at least two incident bad double surfaces. Thus the positive-forest hypothesis in [forest-degeneration-bound.md](forest-degeneration-bound.md) has no nonempty realization in that component class. With the finite-fundamental-group and projectivity assumptions of that note, its empty-positive case is also impossible: the entire conjunction of those hypotheses is empty. The component class without the forest condition is not ruled out.

The balancing, cycle, and Euler statements below are deductions here. They do not identify the resulting bad graph with an integral-affine discriminant, and they do not prove a Hodge bound for the remaining configurations with cycles.

## Component class

Let \(\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space and reduced simple normal crossing central fibre \(X=\bigcup_iV_i\). Every pair \((V_i,B_i)\), with its full double-surface boundary, is either a smooth complete toric threefold with its full toric boundary or is obtained from one such pair \((\overline V_i,\overline B_i)\) by blowing up pairwise disjoint smooth connected curves. Each centre:

* is contained in exactly one irreducible toric boundary divisor;
* is transverse to the other boundary divisors;
* avoids all intersections of two boundary divisors inside its containing boundary surface.

The new boundary consists of the strict transforms of the original toric boundary; exceptional divisors are excluded. These are exactly the original curve-centre hypotheses, before the controlled semistable modification.

For a connected double surface \(S\), let \(C_S\) be its triple boundary and put

\[
\kappa(S)=e(S\setminus C_S).
\]

The calculation in [subdivided-interface-bound.md](subdivided-interface-bound.md#double-surface) identifies \(\kappa(S)\) with the number of internal boundary-point blowups visible from either adjacent component. A surface is **bad** if \(\kappa(S)>0\), and good otherwise. In particular, a bad surface cannot be a boundary surface of a toric component.

Let \(G_{\mathrm{bad}}\) have one vertex for every non-toric component and one edge for every connected bad double surface. Different surfaces are different edge cells, even if they connect the same pair of global components. The graph can therefore have parallel edges. It has no loop edges because the central fibre is simple normal crossing with smooth irreducible components.

## Curve balance

Let \(S\) be a smooth complete toric surface with lattice \(N\), primitive boundary ray vectors \(u_\rho\), and boundary curves \(D_\rho\). Let \(\Gamma\subset S\) be a smooth connected complete curve not contained in the boundary, meeting it transversally away from its nodes. Write

\[
d_\rho=\Gamma\cdot D_\rho\in\mathbb Z_{\ge0}.
\]

For every character \(m\in M=\operatorname{Hom}(N,\mathbb Z)\), its rational function on \(S\) has divisor

\[
\operatorname{div}(\chi^m)=
\sum_\rho\langle m,u_\rho\rangle D_\rho.
\tag{1}
\]

This formula follows in the affine chart of a boundary ray by taking the order of the monomial along its coordinate divisor; see also [Cox–Little–Schenck, *Toric Varieties*, Proposition 4.1.2](https://www.math.ucdavis.edu/~babson/Toric-CLS.pdf). Restricting the rational function to \(\Gamma\) and taking the degree of its divisor gives

\[
\boxed{\sum_\rho d_\rho u_\rho=0.}
\tag{2}
\]

At least one \(d_\rho\) is positive. Otherwise the complete positive-dimensional curve \(\Gamma\) would lie in the affine torus \((\mathbb C^*)^2\), which is impossible. Equation (2) then shows that at least two distinct \(d_\rho\)'s are positive: a positive multiple of a single nonzero primitive ray cannot be zero.

Suppose exactly two are positive, indexed by \(+\) and \(-\). The two primitive rays must satisfy

\[
u_-=-u_+,
\qquad d_+=d_-.
\tag{3}
\]

Choose a primitive character \(m\) perpendicular to these rays. Formula (1) has no zero or pole on \(\Gamma\), because \(\Gamma\) meets no other boundary component. Therefore \(\chi^m|_\Gamma\) is a nonzero constant \(a\). The open curve \(\Gamma^\circ\) in the torus is contained in

\[
\{\chi^m=a\}\simeq\mathbb C^*.
\]

The character is primitive, so this fibre is connected. Since \(\Gamma\) is irreducible, its open part is a closed irreducible one-dimensional subvariety of that fibre and hence equals the fibre. Its smooth completion is \(\mathbb P^1\), with precisely two missing points. Thus

\[
\boxed{
\text{exactly two boundary divisors met}
\quad\Longrightarrow\quad
\Gamma^\circ\simeq\mathbb C^*,\quad
g(\Gamma)=0,\quad d_+=d_-=1.
}
\tag{4}
\]

In particular every allowed centre has at least two punctures, and a centre whose punctures lie on only two boundary divisors has exactly two punctures.

## Bad-edge degree

Take a centre \(\Gamma\subset\overline D_0\subset\overline V_i\). The surface \(\overline D_0\) is a smooth complete toric surface. Its toric boundary curves are the nonempty intersections \(\overline D_0\cap\overline D_j\) with the other toric boundary divisors of \(\overline V_i\). Distinct boundary curves here come from distinct divisors \(\overline D_j\), by toric orbit incidence.

By (2), the centre meets at least two such distinct curves, say those indexed by \(j\) and \(k\). Blowing up \(\overline V_i\) along \(\Gamma\) blows up each of \(\overline D_j\) and \(\overline D_k\) at the corresponding punctures. Those points lie on the smooth part of their toric boundary. These are internal point blowups, with the exceptional curves excluded from the boundary; each contributes one to \(\kappa\).

Other allowed centres cannot undo these contributions. The centres are disjoint, and a centre contained in a boundary surface is Cartier on that surface, so blowing it up leaves the surface unchanged. Therefore the two resulting double surfaces are distinct bad surfaces.

Their other adjacent components must also be non-toric. Indeed, the inherited logarithmic bundle on a double surface has second Chern number \(\kappa(S)\), independent of which side is used. A toric neighbouring component would restrict a trivial logarithmic cotangent bundle to \(S\), forcing \(\kappa(S)=0\). Equivalently, a full toric boundary surface has zero logarithmic surface charge and cannot be this internal-point-blowup pair.

We obtain the actual incidence constraint

\[
\boxed{\deg_{G_{\mathrm{bad}}}(v)\ge2
\quad\text{for every non-toric vertex }v.}
\tag{5}
\]

Degree counts connected double-surface cells. If both bad surfaces meet the same global neighbouring component, they are parallel edges and still give degree two. Passing to a graph that identifies parallel edges would lose the relevant information and invalidate the conclusion.

If a vertex has bad degree exactly two, every centre on that component has all its punctures on those two boundary divisors. Applied on the containing toric surface of each centre, (4) gives

\[
\boxed{\deg_{G_{\mathrm{bad}}}(v)=2
\quad\Longrightarrow\quad
g_{ij}=0,\qquad r_{ij}=2
\quad\text{for every centre on }V_i.}
\tag{6}
\]

This does not yet classify \(V_i\) as a projective-line bundle. Different centres can lie on different boundary divisors, and the existence of their individual torus fibrations does not by itself supply a common global ruling.

[Degree-two-centre-normal.md](degree-two-centre-normal.md) derives further restrictions without a global scroll hypothesis. If \(v_+,v_-\) are the endpoint rays and \(v_D\) is a host ray, then \(v_++v_-=k_Dv_D\) and every centre in that host has normal bundle \(\mathcal O\oplus\mathcal O(-k_D)\). Opposite endpoints force \(k_D=0\), so all centres have trivial normal bundle. Otherwise there are at most two opposite host rays; an integral character annihilating them splits the logarithmic normal-residue extension on each bad endpoint surface, whose boundary monodromy is a transvection with exponent equal to the number of centres. That number is constant around a degree-two bad cycle. These restrictions leave unresolved the matching of the two sides' toric blowdown structures under the semistable normal equation and a global polarization; they do not exclude all such cycles.

## Forest consequence

A nonempty finite graph all of whose vertices have degree at least two contains a cycle. More precisely, each connected component of \(G_{\mathrm{bad}}\) has first Betti number at least one.

Every bad edge has non-toric endpoints, so \(G_{\mathrm{bad}}\) is a subgraph of the full positive subcomplex \(K_P\). If \(K_P\) is a forest, (5) forces \(P=\varnothing\). Thus the forest hypothesis has no nonempty-positive realization under the original curve-centre assumptions.

For the full hypotheses of [forest-degeneration-bound.md](forest-degeneration-bound.md), the remaining all-toric case is also impossible. The finite fundamental group of a nearby fibre surjects onto the fundamental group of the full dual complex; the specialization argument is recorded in [Kollár–Xu, *The dual complex of Calabi–Yau pairs*, §34](https://arxiv.org/pdf/1503.08320#page=12). Hence \(\pi_1(K)\) is finite. With every component toric, logarithmic normalization gives

\[
H^1(X,E)=H^1(K,L).
\]

Degree-one local-system cohomology is group cohomology. Averaging over the finite group in characteristic zero gives \(H^1(K,L)=0\). Logarithmic Hodge comparison would then give \(h^{1,1}(X_t)=0\), contrary to the ample class on the projective nearby fibre.

Consequently

\[
\boxed{
\begin{gathered}
\text{original toric/curve-blowup component class,}\\
\text{positive forest, projective strict CY nearby fibre,}\\
\text{and finite nearby fundamental group}
\end{gathered}
\quad\text{cannot occur together.}
}
\tag{7}
\]

The earlier numerical forest implication remains a conditional calculation, but it supplies no realized examples in this precise class. The toric localization theorem, controlled-subdivision bound, and complement reduction do not assume a forest and are unaffected. This argument does not rule out the original component class when its positive subcomplex has cycles.

## Euler consequence

There is a further numerical consequence of the same curve geometry. For one blown-up component, remove its strict-transform boundary. The original open torus has Euler characteristic zero. Over each centre away from its punctures, the exceptional fibre contributes \(\mathbb P^1\) with one point removed, hence \(\mathbb A^1\). Over a puncture the exceptional fibre lies in another strict boundary divisor and contributes nothing to the complement. Disjointness of the centres therefore gives

\[
e(V_i\setminus B_i)=
\sum_j e(\Gamma_{ij}^\circ)=
\sum_j(2-2g_{ij}-r_{ij}).
\tag{8}
\]

The local nearby fibre over a stratum contained in \(k\) central components has the homotopy type of \((\mathbb C^*)^{k-1}\). Its Euler characteristic is zero for \(k>1\) and one for \(k=1\). Constructible Euler integration consequently yields

\[
e(X_t)=\sum_i e(V_i\setminus B_i)
=\sum_{i,j}(2-2g_{ij}-r_{ij})\le0.
\tag{9}
\]

The inequality uses \(r_{ij}\ge2\), proved above. For a strict Calabi–Yau threefold this becomes

\[
\boxed{
h^{2,1}(X_t)-h^{1,1}(X_t)
=\sum_{i,j}g_{ij}
+\frac12\sum_{i,j}(r_{ij}-2)\ge0.
}
\tag{10}
\]

Equality holds precisely when every centre is rational with two punctures. In particular, if every vertex of the bad graph has degree two, then that graph is a union of cycles and \(e(X_t)=0\), so \(h^{1,1}=h^{2,1}\). The converse graph statement is not asserted: several two-puncture centres on one component can involve different pairs of bad surfaces and create a vertex of larger degree.

The degree-two case supplies actual local restrictions for the remaining cycle problem. It still leaves the global gluing, the embedding of the bad graph, and the toric-complement representation to be controlled.
