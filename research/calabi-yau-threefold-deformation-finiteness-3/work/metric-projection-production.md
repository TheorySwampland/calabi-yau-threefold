# Production of a boundary projection from the limit

Date: 2026-11-01. Status: new conditional production theorem, a closed-surface criterion, and explicit extension obstructions, awaiting independent review. General regular boundary bundles around the singular set remain unproduced.

## Result

A continuous extension of the marked boundary projection on one compact limit neighborhood already produces the uniformly Lipschitz extensions needed by [the projection carrier theorem](metric-projection-four-cycle.md). The extension need only agree with the boundary projection up to homotopy. A fixed regular collar makes that agreement exact on the smooth approximants.

All constants may depend on this single limit neighborhood, the continuous map, and its collar. No uniform modulus over all possible limits is required. The construction uses finite distance partitions and permits arbitrary critical fibers; it does not need a harmonic-map estimate or a nonpositively curved target.

An embedded closed topological surface in a compact metric limit always has a continuous neighborhood retraction. If sufficiently small regular boundary bundles are labelled by nearby points of that surface, the retraction is compatible with their projections. Thus, in this sector, the interior projection requirement of the carrier theorem follows from the marked boundary geometry alone. The nonzero boundary Kähler period remains a separate condition.

## A continuous limit map transfers to the filling

Fix a closed Riemannian surface \(\Sigma\), a closed smooth five-manifold \(V\), and a smooth map \(p:V\to\Sigma\). Let \(Q\) be a compact metric space containing a collar

\[
c:V\times[0,a_0]\longrightarrow Q.
\tag{1}
\]

The collar is part of the regular metric region. Let \((W_i,g_i)\) be compact smooth Riemannian six-manifolds with boundary marked by \(c_i(v,0)\), with smooth collars

\[
c_i:V\times[0,a_0]\longrightarrow W_i.
\]

Assume that \(Q\) and \(W_i\) are isometrically embedded in metric spaces \(A_i\) such that

\[
d_H^{A_i}(W_i,Q)\longrightarrow0,
\qquad
\sup_{(v,t)}d_{A_i}\bigl(c_i(v,t),c(v,t)\bigr)
\longrightarrow0.
\tag{2}
\]

On the collars suppose, for one fixed smooth metric \(h_C\) and finite \(C_C\), that

\[
C_C^{-1}h_C\le c_i^*g_i\le C_Ch_C.
\tag{3}
\]

These are explicit domain and collar assumptions. In a regular-core truncation they are supplied by compatible smooth convergence on a neighborhood of the marked boundary and convergence of the complementary domains. No continuous Gromov–Hausdorff approximation map is assumed in what follows.

**Theorem 1.** Suppose a continuous map \(r:Q\to\Sigma\) satisfies

\[
r\circ c(\,·\,,0)\simeq p.
\tag{4}
\]

Then, for all sufficiently large \(i\), there is a map \(\pi_i:W_i\to\Sigma\) extending the exact marked boundary map \(p\) and satisfying

\[
\operatorname{Lip}(\pi_i)\le B<\infty
\tag{5}
\]

for one constant independent of \(i\). Lipschitz constants may be measured using intrinsic distances on the fillings. The maps may also be made smooth with a uniform differential bound by the relative smoothing lemma in [the carrier note](metric-projection-four-cycle.md#a-lipschitz-extension-supplies-a-controlled-cap).

**Proof.** Use the collar and the homotopy in (4) to replace \(r\) by a continuous map \(r'\) with

\[
r'(c(v,0))=p(v).
\tag{6}
\]

For example, on the first part of a shorter collar run a fixed homotopy from \(p(v)\) to \(r(c(v,0))\); on its next part run through the original values \(r(c(v,t))\) with a reparametrized collar coordinate; outside that collar keep \(r\). The pieces agree at their endpoints. Neither the original map nor this homotopy needs to be differentiable.

Choose a smooth embedding \(e:\Sigma\hookrightarrow\mathbf R^N\) and a fixed smooth tubular retraction \(R\) onto \(\Sigma\). Fix a small approximation tolerance \(\varepsilon>0\). Uniform continuity of \(er'\) gives \(\delta>0\) such that

\[
d_Q(q,q')<4\delta
\quad\Longrightarrow\quad
|er'(q)-er'(q')|<\varepsilon.
\tag{7}
\]

Choose a finite \(\delta\)-net \(q_1,\ldots,q_M\) of \(Q\). For \(x\in W_i\), define

\[
\phi_{j,i}(x)=\bigl(2\delta-d_{A_i}(x,q_j)\bigr)_+,
\qquad
G_i(x)=
\frac{\sum_j\phi_{j,i}(x)\,er'(q_j)}
{\sum_j\phi_{j,i}(x)}.
\tag{8}
\]

Once the Hausdorff error in (2) is less than \(\delta/4\), the denominator is at least \(3\delta/4\). Indeed, choose \(q\in Q\) within \(\delta/4\) of \(x\), and then a net point within \(\delta\) of \(q\). Every net point with \(\phi_{j,i}(x)>0\) is within \(9\delta/4\) of this \(q\). Thus (7) makes \(G_i(x)\) lie within \(\varepsilon\) of \(er'(q)\).

Choose \(\varepsilon\) smaller than the fixed tubular-neighborhood tolerance. Then

\[
F_i=R\circ G_i:W_i\longrightarrow\Sigma
\tag{9}
\]

is defined everywhere. Each \(\phi_{j,i}\) is one-Lipschitz, the number of terms is fixed, their values and coefficients are bounded, and their sum is bounded below. The quotient rule for Lipschitz functions therefore gives

\[
\operatorname{Lip}(F_i)\le B_0
\tag{10}
\]

with \(B_0\) independent of \(i\). Constants may depend on the fixed net and \(\delta\). This is exactly where dependence on the single limit is used. The ambient distances are no larger than intrinsic filling distances, so (10) also holds intrinsically.

On the marked boundary, every active net point is within \(4\delta\) of \(c(v,0)\) for all sufficiently large \(i\), uniformly in \(v\). Equations (6)–(8) make \(F_i(c_i(v,0))\) uniformly close to \(p(v)\). The tolerance can be chosen smaller than a fixed fraction of the convexity radius of \(\Sigma\).

Choose one fixed collar width \(a>0\), sufficiently small after \(B_0\) has been fixed. By (3) and (10), for \(0\le t\le a\), the points \(F_i(c_i(v,t))\) remain in the same convex target neighborhood of \(p(v)\). On that collar define

\[
\pi_i(c_i(v,t))
=\exp_{p(v)}\!\left(
\chi(t)\log_{p(v)}F_i(c_i(v,t))
\right),
\tag{11}
\]

where \(\chi\) is a fixed smooth cutoff, zero near \(0\) and one near \(a\). Outside the collar retain \(F_i\).

All derivatives of the indicated target exponential and logarithm are bounded on this fixed compact region of short pairs. The collar comparison, the fixed smooth map \(p\), the bound (10), and the fixed number \(\|\chi'\|_\infty\) therefore give a uniform Lipschitz bound for (11). The pieces agree near the outer collar edge, and the result is exactly \(p\) at the boundary. This proves (5). ∎

The finite net need not be quantitatively uniform over a class of limit spaces, and its size does not need to be estimated by a curvature theorem. It is chosen once on \(Q\), before \(i\) tends to infinity. This is sufficient to contradict primitive-degree divergence along the one converging sequence.

If the fillings have uniformly bounded volume, the smooth versions of these extensions also have uniformly bounded Dirichlet energy. Thus Theorem 1 supplies either quantitative interface in the carrier note.

## A closed surface supplies a neighborhood retraction

Let \(Z\) be a compact metric space and let

\[
\iota:\Sigma\hookrightarrow Z
\tag{12}
\]

be an embedding of a closed oriented topological surface, with a fixed smooth structure and Riemannian metric on \(\Sigma\). Put \(S=\iota(\Sigma)\).

**Lemma 2.** There are an open neighborhood \(\mathcal N\) of \(S\) in \(Z\) and a continuous map

\[
r:\mathcal N\longrightarrow\Sigma,
\qquad r\circ\iota=\operatorname{id}_\Sigma.
\tag{13}
\]

**Proof.** Fix a smooth embedding \(e:\Sigma\hookrightarrow\mathbf R^N\). Since \(S\) is closed, the continuous map \(e\iota^{-1}:S\to\mathbf R^N\) extends to a continuous map \(E:Z\to\mathbf R^N\), by extending its coordinates. This is the Euclidean case of the Tietze extension theorem; see [Dugundji, *An extension of Tietze's theorem*, Theorem 4.1, printed p. 357](https://msp.org/pjm/1951/1-3/pjm-v1-n3-p04-s.pdf#page=6). The inverse image of a tubular neighborhood of \(e(\Sigma)\) is an open neighborhood \(\mathcal N\) of \(S\). Compose \(E\) there with the tubular retraction to \(\Sigma\). ∎

This is the absolute-neighborhood-retract property in an explicit form. It requires neither a smooth ambient space nor a locally trivial normal bundle in \(Z\).

There is a useful quantitative compatibility consequence, although the retraction itself need not be Lipschitz. Choose a compact neighborhood of \(S\) inside \(\mathcal N\). Uniform continuity of \(r\) and the identity in (13) give a number \(\varepsilon_0>0\) such that

\[
d_Z(x,\iota(s))<\varepsilon_0
\quad\Longrightarrow\quad
d_\Sigma(r(x),s)
<\tfrac14\operatorname{conv}(\Sigma),
\tag{14}
\]

for \(x\) in that neighborhood and \(s\in\Sigma\). Here \(\operatorname{conv}(\Sigma)>0\) is any fixed lower bound for a convexity radius.

Suppose a regular boundary \(V\) in this neighborhood is equipped with a smooth projection \(p:V\to\Sigma\) satisfying the labelled closeness condition

\[
\sup_{v\in V}d_Z\bigl(v,\iota(p(v))\bigr)<\varepsilon_0.
\tag{15}
\]

Then \(r|_V\) and \(p\) are uniformly close by (14), and shortest target geodesics give a continuous homotopy between them. Theorem 1 applies to every compact filling \(Q\subset\mathcal N\) bounded by this regular boundary, with the stated domain convergence and collar control.

## A closed-edge production criterion

**Corollary 3.** Consider a normalized rank-one Ricci-flat sequence converging to a compact limit \(Z\). Suppose the following data can be chosen for each of finitely many complementary limit regions.

* Its singular component is an embedded closed oriented topological surface \(S_a=\iota_a(\Sigma_a)\).
* There are arbitrarily small compact neighborhoods \(Q_{a,r}\) of \(S_a\), with boundary \(V_{a,r}\) contained in the smooth convergence region and with a regular collar there. Their boundary projections are smooth oriented bundles

    \[
    L_{a,r}^3\longrightarrow V_{a,r}\xrightarrow{p_{a,r}}\Sigma_a,
    \qquad H_*(L_{a,r},\mathbf Q)\simeq H_*(S^3,\mathbf Q).
    \]

* As \(r\to0\), the neighborhoods lie in shrinking metric neighborhoods of \(S_a\), and

    \[
    \sup_{v\in V_{a,r}}
    d_Z\bigl(v,\iota_a(p_{a,r}(v))\bigr)\longrightarrow0.
    \tag{16}
    \]

* The complementary core is compact and regular. For each fixed chosen \(r\), its smooth embeddings give the compatible complementary-domain convergence (2) and regular collars (3).
* The limiting Kähler class restricts nontrivially to each chosen boundary, \([\omega_\infty]|_{V_{a,r}}\ne0\), for arbitrarily small admissible choices.

Then the primitive degrees of the sequence are bounded.

**Proof.** Lemma 2 supplies a neighborhood retraction around each \(S_a\). Choose one sufficiently small neighborhood for each of the finitely many components. Its closure lies in the retraction domain, and (16) makes the retraction compatible with its marked boundary projection. The choices are fixed from this point onward.

Theorem 1 produces uniformly Lipschitz projection extensions on all sufficiently late smooth fillings. Smooth convergence on the fixed boundary carries a nonzero limiting Kähler period to a nonzero period on those fillings. The fixed regular core has the metric bound required by [the projection carrier theorem](metric-projection-four-cycle.md#projection-carrier-theorem). That theorem gives a nonzero integral four-cycle of uniformly bounded mass, and therefore a primitive-degree bound. ∎

No interior fibration on the smooth approximants is part of this criterion. The produced maps are ordinary maps to a real surface; they need not be holomorphic, and their smooth versions may have critical points and topology changes in their fibers. No rate for the retraction or the Lipschitz approximation as \(r\to0\) is needed, because one sufficiently small \(r\) is fixed before taking the sequence limit.

## The obstruction for an unrelated filling

The compatible limit retraction in Theorem 1 supplies topology as well as a quantitative map. Without it, merely being given a boundary bundle does not imply that its projection extends.

For a closed surface \(\Sigma\) of genus at least one, let \(i:V\hookrightarrow W\) be the boundary inclusion, with \(V,W\) connected. Since \(\Sigma\) is a \(K(\pi_1(\Sigma),1)\), the exact continuous-extension criterion is the existence of a homomorphism

\[
\Phi:\pi_1(W)\longrightarrow\pi_1(\Sigma),
\qquad
\Phi\circ i_*=p_*,
\tag{17}
\]

with compatible basepoints, or up to the corresponding conjugacy. The classification of maps to a \(K(G,1)\), [Hatcher, *Algebraic Topology*, Proposition 1B.9](https://pi.math.cornell.edu/~hatcher/AT/ATch1.pdf#page=70), realizes \(\Phi\) and identifies its boundary restriction up to homotopy; the collar then makes the restriction exact.

If \(i_*\) is surjective, (17) is equivalent to

\[
\ker i_*\subset\ker p_*.
\tag{18}
\]

Under this surjectivity assumption, a finite \(\ker i_*\) is sufficient, since surface groups are torsion-free. By contrast, finite transverse \(\ker p_*\), as supplied by a spherical-space-form fiber, does not prove (18). Finite \(\pi_1(W)\) would actually preclude extension because \(p_*\) surjects onto the infinite surface group. No Ricci or ADE theorem establishing the needed kernel condition for arbitrary fillings is supplied here.

For a sphere target, even a square-zero extension of the degree-two class is insufficient. Take

\[
W=D^4\times S^2,
\qquad V=S^3\times S^2,
\qquad p(q,z)=qzq^{-1},
\tag{19}
\]

where \(q\) is a unit quaternion and \(z\) a unit imaginary quaternion. The diffeomorphism

\[
T(q,z)=(q,qzq^{-1})
\]

identifies \(p\) with the product projection to \(S^2\). It preserves orientation because the action on \(S^2\) is a rotation. Thus (19) is a smooth oriented \(S^3\)-bundle projection.

If \(u\) generates \(H^2(S^2,\mathbf Z)\), then

\[
p^*u=\operatorname{pr}_2^*u\in H^2(V,\mathbf Z),
\tag{20}
\]

since both classes restrict with degree one to every \(\{q\}\times S^2\). This class extends to \(W\), and its square is zero. Nevertheless, on \(S^3\times\{\mathbf i\}\), the map \(p\) is the Hopf map. It cannot extend over \(D^4\times\{\mathbf i\}\), since the Hopf map generates \(\pi_3(S^2)\); see [Hatcher, Example 4.51](https://pi.math.cornell.edu/~hatcher/AT/ATch4.pdf#page=44). Hence \(p\) has no extension over \(W\).

The same example has an ordinary retraction \(W\to S^2\), namely the second projection. What fails is compatibility of that retraction with the marked boundary map. Thus neither the existence of an unrelated retraction, simple connectedness of the filling, nor (20) can replace (4) or (15). This is a topological example, not a Ricci-flat or Calabi–Yau counterexample.

## Scope of the production step

An approach through maps to nonpositively curved surfaces still has to supply an admissible extension and quantitative control. Energy minimization can use a bounded-energy competitor; it does not by itself manufacture one from the finite transverse kernel. Theorem 1 provides an explicit competitor from continuous data on a single limit, without any genus restriction.

The remaining geometric questions are the actual closed-surface structure of the relevant singular component, the regular boundary bundle with compatible labels, the domain and collar convergence, and the nonzero boundary Kähler period. Rectifiability of the singular set and uniqueness of individual edge tangents are not promoted to those topological data. In particular, the criterion does not cover an arbitrary singular curve with exceptional endpoints merely by calling it a surface.

The new advance is production of the interior quantitative projection from a compatible continuous limit retraction. The general noncollapsed Ricci-flat case and unrestricted deformation finiteness remain unresolved.
