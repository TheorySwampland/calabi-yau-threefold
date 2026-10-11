# Toric correction over a positive-component forest

**Application scope correction (2026-10-12).** [Boundary balance forces a cycle](boundary-balance-cycle.md) shows that every non-toric component in the original toric/disjoint boundary-curve blowup class has at least two incident bad double-surface cells. A nonempty positive forest therefore cannot occur in that class. Its all-toric case is also impossible with a projective strict Calabi–Yau nearby fiber and finite nearby fundamental group. Thus the full conjunction used in [forest-degeneration-bound.md](forest-degeneration-bound.md) is empty and supplies no realized bounded subclass. **The general forest topology and local-system lemma proved below remains valid; it does not assume that particular positive-component class.**

Research date: 2026-10-12. This note computes the local-system term isolated in [toric-log-hodge-localization.md](toric-log-hodge-localization.md), conditional on the non-toric component subcomplex being a forest and the stated three-manifold hypotheses. The finite-fundamental-group calculation has no dependence on the order of that group. Realizability of these hypotheses in another component class is a separate question. The distinct cancellation theorem for graph-shaped toric clusters in the localization note is unaffected.

## Result

Use the notation of the localization note. Thus \(X=\bigcup_iV_i\) is the reduced central fiber of a projective semistable degeneration with smooth total space,

\[
E=\Omega^1_{\mathcal X/\Delta}(\log X)|_X,
\qquad F_p=\bigwedge^pE,
\]

\(Z\) is a union of components that are smooth toric threefolds with their full toric boundary, and \(P\) is the union of all remaining components. Write \(K\), \(K_Z\), and \(K_P\) for their dual complexes, with separate cells for separate connected strata. Let \(L\) be the rank-three local system on \(K_Z\) constructed by logarithmic normalization.

Assume that:

* \(K\) is a connected closed orientable PL three-manifold with finite fundamental group;
* \(K_P\) is a nonempty forest, with \(r\) connected components;
* the nearby fiber satisfies \(h^{1,0}=h^{2,0}=0\).

Then \(L\) extends uniquely, up to isomorphism, to a local system \(\overline L\) on \(K\). For \(p=1,2\), put

\[
a_p=\dim H^0(K,\bigwedge^{3-p}\overline L).
\]

The exact toric correction is

\[
\boxed{
\begin{aligned}
H^1(K_Z,\bigwedge^{3-p}L)&=0,\\
\dim H^2(K_Z,\bigwedge^{3-p}L)&=3r-a_p\le3r,\\
h^{p,1}(X_t)&=h^1(P,F_p|_P)-h^0(P,F_p|_P)+3r-a_p.
\end{aligned}}
\tag{1}
\]

If \(K\) is a three-sphere, then \(a_1=a_2=3\), so

\[
\boxed{
h^{p,1}(X_t)
=h^1(P,F_p|_P)-h^0(P,F_p|_P)+3(r-1).
}
\tag{2}
\]

In particular, when \(K_P\) is a connected tree, \(K_Z\) is contractible and

\[
H^0(P,F_p|_P)=0,\qquad
H^1(X,F_p)\simeq H^1(P,F_p|_P)
\quad(p=1,2).
\tag{3}
\]

The expressions on \(P\) always use the inherited ambient logarithmic bundle. The statement does not replace it by ordinary differentials on \(P\).

## Calabi–Yau sphere hypothesis

The sphere case has a precise published source. [Kollár–Xu, *The dual complex of Calabi–Yau pairs*, Proposition 8 and §6, PDF p. 3](https://arxiv.org/pdf/1503.08320#page=3), applies to a proper degeneration with \(K_{\mathcal X}\sim_{\mathbb Q}0\), dlt central fiber, a simply connected nearby fiber satisfying the intermediate structure-sheaf vanishings, and \(\dim K=3\). It gives a three-sphere. In dimension three the relevant PL structure is unique; see [Moise, *Affine structures in 3-manifolds V*](https://doi.org/10.2307/1969769).

Simple connectedness is an additional hypothesis here. The unit's original Calabi–Yau class assumes only \(K_{X_t}\simeq\mathcal O\) and \(H^1(\mathcal O)=H^2(\mathcal O)=0\); those conditions do not silently imply simple connectedness or even finiteness of the fundamental group.

The componentwise log Calabi–Yau assumption used in the Chern-budget note supplies the relative canonical hypothesis near the central fiber. Indeed, if

\[
K_{V_i}+B_i\sim0\quad\text{for every }i,
\tag{4}
\]

then \(\omega_X|_{V_i}\simeq\mathcal O_{V_i}\). Upper semicontinuity supplies a nonzero section of \(\omega_X\), since the nearby canonical bundle is trivial. In chosen trivializations its restriction to each connected projective component is constant. If it is nonzero on one component, compatibility along double strata forces it to be nonzero on every adjacent component, hence on every component. Thus it trivializes \(\omega_X\).

The same argument gives \(h^0(X,\omega_X)=1\). Cohomology and base change for the relative dualizing line bundle now lift that generator, and its evaluation is nowhere zero near the proper central fiber after shrinking the disc. Hence \(\omega_{\mathcal X/\Delta}\simeq\mathcal O\) there. This argument uses an actual proper smoothing; it is not a claim about arbitrary abstract gluings of log Calabi–Yau components.

## Zero-charge component

Assume additionally that all restrictions \(H_i\) of the polarization are ample, and use the charge

\[
q_i=c_2(T_{V_i}(-\log B_i))H_i,
\qquad \sum_iq_i=c.
\]

When \(K\) is a closed PL three-manifold, the link of every component vertex is a two-sphere. In particular every \(V_i\) contains a quadruple point of \(X\); equivalently three local branches of \(B_i\) meet somewhere.

If \(q_i=0\), the equality theorem used in [log-chern-degeneration.md](log-chern-degeneration.md) makes \((V_i,B_i)\) a toric fiber bundle over a finite étale abelian quotient. If its toric fiber has dimension \(f\), at most \(f\) branches of its full toric boundary meet at a point. Thus \(f\ge3\), so \(f=3\) and the base is a point. The component itself is toric.

Consequently, in this setting the union \(P\) of non-toric components is exactly the union of positive-charge components. If it has \(s\) components, then

\[
s\le c,\qquad r\le s.
\tag{5}
\]

Thus the two local-system corrections in (1) are at most \(3c\), or at most \(3(c-1)\) in the sphere case. This conclusion does not require a separate irregularity-vanishing assumption on each component. It does require ample restrictions: equality for a merely nef restriction does not invoke the equality classification.

## Complement of the forest

The two component subcomplexes are full with respect to their vertex sets, in the sense appropriate to a regular dual \(\Delta\)-complex: every cell all of whose vertices belong to \(P\), respectively \(Z\), belongs to that subcomplex. This remains true when several cells have the same vertex set.

There is a strong deformation retraction

\[
|K|\setminus|K_P|\simeq |K_Z|.
\tag{6}
\]

On each cell, a point outside \(K_P\) has positive total barycentric weight on the \(Z\)-vertices. Continuously decrease all \(P\)-weights to zero and renormalize the \(Z\)-weights. The formula respects the attaching maps and fixes \(K_Z\), proving (6).

A closed regular neighborhood \(N\) of the embedded forest \(K_P\) is a disjoint union of \(r\) three-balls. One can see this without an unknotting assumption: start with disjoint small balls around the vertices and attach the edge tubes. Each tree edge joins two previously separate pieces, so each final component is a ball. The complementary manifold

\[
M=|K|\setminus\operatorname{int}N
\]

is homotopy equivalent to \(|K|\setminus|K_P|\), hence to \(K_Z\). Capping its \(r\) spherical boundary components changes no fundamental group, so

\[
\pi_1(K_Z)\simeq\pi_1(M)\simeq\pi_1(K).
\tag{7}
\]

This proves the unique extension of \(L\). If \(K=S^3\), it also proves that \(L\) is trivial. For a connected tree, \(M\) is a three-ball; equivalently one may combine simple connectedness and the homology calculation below to conclude that \(K_Z\) is contractible.

Multiple connected double strata count as multiple edges. Two parallel edges already form a cycle and are excluded by the forest assumption. Merely having few component vertices does not establish this assumption.

## Finite-cover calculation

Let \(G=\pi_1(K)\), assumed finite. The universal cover of the closed orientable three-manifold \(K\) is a three-sphere, by the three-dimensional Poincaré theorem; the finite-fundamental-group consequence is also stated in [Perelman, *Finite extinction time for the solutions to the Ricci flow on certain three-manifolds*, introduction](https://arxiv.org/pdf/math/0307245#page=1).

For any finite-rank complex local system \(A\) on \(K\), averaging over \(G\) is exact. Computing on the universal cover therefore gives

\[
H^1(K,A)=H^2(K,A)=0,
\qquad \dim H^3(K,A)=\dim H^0(K,A).
\tag{8}
\]

The equality in degree three uses orientability, so the deck group acts trivially on \(H^3(S^3,\mathbb C)\).

Since \(N\) is a union of \(r\) balls, excision gives

\[
H^k(K,M;A)=
\begin{cases}
\displaystyle\bigoplus_{\nu=1}^r A_{x_\nu},&k=3,\\
0,&k\ne3.
\end{cases}
\tag{9}
\]

Furthermore \(H^3(M,A)=0\), since \(M\) is connected with nonempty boundary. The pair sequence and (8)–(9) yield

\[
H^1(M,A)=0,
\qquad
0\longrightarrow H^2(M,A)
\longrightarrow\bigoplus_{\nu=1}^r A_{x_\nu}
\longrightarrow H^3(K,A)\longrightarrow0.
\tag{10}
\]

For \(A=\bigwedge^{3-p}\overline L\), its rank is three. Equations (6) and (10) prove the first two lines of (1). This calculation uses no bound on \(|G|\).

Finally, the localization sequence is

\[
\begin{aligned}
H^0(X,F_p)\longrightarrow H^0(P,F_p|_P)
&\xrightarrow{\delta_0} H^2(K_Z,\bigwedge^{3-p}L)^\vee\\
&\longrightarrow H^1(X,F_p)
\longrightarrow H^1(P,F_p|_P)
\longrightarrow H^1(K_Z,\bigwedge^{3-p}L)^\vee.
\end{aligned}
\tag{11}
\]

Logarithmic Hodge base change and the nearby vanishings give \(H^0(X,F_p)=0\) for \(p=1,2\). Thus \(\delta_0\) is injective. The last term vanishes by (10). Taking dimensions proves the third line of (1), including the subtraction of \(h^0(P,F_p|_P)\).

## Checking the manifold condition

There is a useful route that does not assume simple connectedness. Suppose every boundary dual complex \(\mathcal D(B_i)\) is a PL two-sphere. It is the link of the vertex corresponding to \(V_i\), so \(K\) is a closed PL three-manifold.

If every connected stratum has vanishing higher structure-sheaf cohomology, normalization gives

\[
H^q(X,\mathcal O_X)=H^q(K,\mathbb C).
\]

For a nearby fiber in the unit's Calabi–Yau class, logarithmic base change at \(p=0\) makes \(K\) a rational homology three-sphere. In particular it is orientable.

If \(\pi_1(X_t)\) is finite, so is \(\pi_1(K)\). The relevant specialization-surjection argument is recorded in [Kollár–Xu, §34, PDF p. 12](https://arxiv.org/pdf/1503.08320#page=12). In the semistable setting it can be read directly: the punctured total space maps surjectively on the fundamental group of the total space, the total space retracts onto \(X\), and \(\pi_1(X)\) surjects onto \(\pi_1(K)\). A local section through a smooth point of the reduced central fiber kills the loop from the punctured base. The fibration sequence over the punctured disc therefore leaves a surjection from \(\pi_1(X_t)\).

For the toric boundary-curve blowup class, these manifold and stratum-cohomology conditions can be checked directly. Blowing up a smooth curve contained in one boundary divisor and transverse to the other boundary does not change its boundary dual complex. The threefold remains structure-sheaf acyclic; double surfaces are toric surfaces or point blowups of them; the triple curves and quadruple points remain rational curves and points. This verifies only those conditions, not the forest hypothesis: [boundary balance](boundary-balance-cycle.md#forest-consequence) excludes a nonempty positive forest in this class. It also gives no general classification of positive-charge components.

## Scope

The forest condition yields actual control of the holonomy: its complement has the same fundamental group as the ambient three-manifold. For a general graph with cycles, removing a regular neighborhood can introduce new fundamental-group generators, and \(L\) need not extend across that neighborhood. Ordinary Alexander duality only controls constant coefficients; it does not by itself bound the twisted groups in the localization formula.

Similarly, a cellular subdivision preserves the full PL space, but it need not turn the actual non-toric component subcomplex into a forest. New components can be toric bundles over non-toric double surfaces. In addition, a pulled-back polarization can lose ampleness on inserted components. Neither operation can be used here without checking these geometric hypotheses.

For the original toric boundary-curve blowup class, the positive cycles are unavoidable, so the remaining problem is to control their actual holonomy and degree-two cohomology, together with the interface map in (11). The forest calculation does not settle any realized degeneration subclass there. In another geometric setting where a positive forest can occur, (1) still computes the toric contribution exactly; an additional bound on the logarithmic cohomology of \(P\) would then be required for an absolute Hodge bound.
