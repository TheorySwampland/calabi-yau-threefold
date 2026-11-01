# Holomorphic function production from a regular CR collar

Date: 2026-11-01. Status: a new transfer theorem assembled from classical CR estimates, a Cohen–Macaulay boundary-cohomology theorem, and harmonic extension in Kähler geometry. The conclusion is actual bounded holomorphic functions; interior point separation and analytic realization are separate steps.

## Result

An actual smooth strictly pseudoconvex outer collar can transfer holomorphic functions through an interior whose geometry is not controlled. The construction first corrects the tangential Cauchy–Riemann equation on the boundary. The harmonic Dirichlet extension of the corrected boundary data is then holomorphic on the entire Kähler filling.

This avoids an interior \(\bar\partial\)-Neumann estimate and does not require smooth convergence inside the collar. Compact exceptional curves are allowed in the fillings. The reference boundary must have vanishing first Kohn–Rossi cohomology; a smooth strictly pseudoconvex boundary of a Cohen–Macaulay Stein threefold supplies this condition.

**Theorem 1.** Let \(D_i\Subset X_i\) be connected domains with smooth boundary \(M_i\) in Kähler threefolds. Suppose their inward collars, with their Kähler metrics and complex structures, converge smoothly after identification to a collar of a compact strictly pseudoconvex CR manifold \(M\) of real dimension five. Assume

\[
H_b^{0,1}(M)=0.
\tag{1}
\]

For every smooth CR function \(h\) on \(M\), there are functions

\[
F_i\in\mathcal O(D_i)\cap C^\infty(\overline D_i)
\tag{2}
\]

whose boundary values converge to \(h\) in \(C^\infty\), and

\[
\sup_{D_i}|F_i|
\le \sup_M|h|+o(1).
\tag{3}
\]

If \(h\) is the boundary restriction of a holomorphic function \(H\) on the limiting inward collar, then \(F_i\to H\) smoothly on every fixed smaller inward collar. For finitely many functions \(h_1,\ldots,h_N\) embedding \(M\) into \(\mathbf C^N\), the corrected boundary maps also embed \(M_i\) for all sufficiently large \(i\).

No claim that the joint maps in (2) embed or separate every point of \(D_i\) is included. The theorem imposes no bound on the curvature, topology, or \(\bar\partial\)-Neumann inverse of the interior.

## Boundary correction

Pull the boundary data to the fixed manifold \(M\). The CR structures, their natural Hermitian bundles, and the induced densities converge smoothly. Use smooth bundle identifications to regard the varying \((0,q)\)-form spaces as bundles over \(M\). Write

\[
Q_{b,i}(v)=\|\bar\partial_{b,i}v\|_2^2
+\|\bar\partial_{b,i}^*v\|_2^2,
\qquad
\Box_{b,i,1}
=\bar\partial_{b,i}\bar\partial_{b,i}^*
+\bar\partial_{b,i}^*\bar\partial_{b,i}.
\tag{4}
\]

Strict pseudoconvexity in CR dimension two supplies the classical subelliptic estimate in the middle degree \(q=1\). Its constants are uniform under the stated smooth convergence:

\[
\|v\|_{H^{1/2}(M)}^2
\le C\bigl(Q_{b,i}(v)+\|v\|_2^2\bigr).
\tag{5}
\]

Only this middle-degree estimate is used; no subelliptic estimate on scalar CR functions orthogonal to an unspecified kernel is assumed. The primary analytic source is [Tanaka, *A Differential Geometric Study on Strongly Pseudo-Convex Manifolds* (1975), Theorems 6.3–6.5, pp. 54–55, and §9, pp. 76–78](https://repository.kulib.kyoto-u.ac.jp/server/api/core/bitstreams/1176f5ec-560f-499a-a260-819adc987afe/content). Theorem 9.4 gives embedding stability for smooth parameter families with constant first cohomology, while Lemmas 9.5–9.6 provide the uniform estimates and Green-operator dependence. The argument below treats an arbitrary convergent sequence directly and does not assume that it lies in a smooth family of integrable CR structures.

**Lemma 2.** For all sufficiently large \(i\),

\[
Q_{b,i}(v)\ge\lambda\|v\|_2^2
\tag{6}
\]

with one \(\lambda>0\).

**Proof.** Otherwise choose \(\|v_i\|_2=1\) and \(Q_{b,i}(v_i)\to0\). Estimate (5) and Rellich compactness give a strongly convergent \(L^2\) subsequence with a norm-one limit \(v\). Smooth convergence of the first-order operators passes the weak equations to the limit:

\[
\bar\partial_bv=0,
\qquad \bar\partial_b^*v=0.
\]

Subelliptic regularity makes \(v\) smooth. CR Hodge theory identifies this kernel with \(H_b^{0,1}(M)\), contradicting (1). ∎

Let \(N_i=\Box_{b,i,1}^{-1}\). The higher-order subelliptic estimates, with coefficients varying smoothly on the fixed compact boundary, give uniform regularity for \(N_i\) on Sobolev scales. In particular, smooth data tending to zero in every Sobolev norm give solutions tending to zero in \(C^\infty\).

The transported function \(h\) has error

\[
\alpha_i=\bar\partial_{b,i}h\longrightarrow0
\quad\text{in }C^\infty(M),
\qquad \bar\partial_{b,i}\alpha_i=0.
\tag{7}
\]

Set

\[
u_i=\bar\partial_{b,i}^*N_i\alpha_i,
\qquad h_i=h-u_i.
\tag{8}
\]

The Hodge decomposition and closedness in (7) imply \(\bar\partial_{b,i}u_i=\alpha_i\). One can see this without an estimate in top degree: the two terms

\[
\alpha_i=
\bar\partial_{b,i}\bar\partial_{b,i}^*N_i\alpha_i
+\bar\partial_{b,i}^*\bar\partial_{b,i}N_i\alpha_i
\]

are orthogonal, while closedness makes \(\alpha_i\) orthogonal to the second summand. Thus the second summand vanishes. It follows that

\[
\bar\partial_{b,i}h_i=0,
\qquad h_i\longrightarrow h\quad\text{in }C^\infty(M).
\tag{9}
\]

Applying this construction to finitely many coordinates preserves a boundary embedding, because embeddings of a fixed compact manifold are open in the \(C^1\) topology.

## Holomorphic extension through the filling

For a Kähler domain with outward normal \(\nu\), let

\[
T=J\nu,
\qquad H_b=H_{\partial D}-\mathrm{II}(T,T).
\tag{10}
\]

Here \(H_b\) is the trace of the boundary Levi form in the induced Hermitian metric. Strict pseudoconvexity implies \(H_b>0\). This condition holds on \(M_i\) for all sufficiently large \(i\).

Let \(F_i\) be the ordinary harmonic Dirichlet extension of \(h_i\) to \(D_i\). It exists smoothly up to the boundary for each \(i\). [Xiaodong Wang, *An integral formula in Kähler geometry with applications*, arXiv:1408.2624v2, Theorem A and §3](https://arxiv.org/pdf/1408.2624v2#page=2) proves that this harmonic extension is holomorphic whenever \(H_b>0\) and the boundary data are CR. This ordinary primary source does not require Ricci flatness or an interior cohomology hypothesis.

The mechanism is useful here: Wang's Kähler integral identity, applied to harmonic \(F_i\) with CR boundary values, forces the mixed complex Hessian and the antiholomorphic normal derivative to vanish. Integration by parts then gives \(\bar\partial F_i=0\) on \(D_i\). Its sign comes from (10), with no uncontrolled curvature term from the interior.

The maximum principle gives

\[
\sup_{D_i}|F_i|\le\sup_{M_i}|h_i|,
\tag{11}
\]

which proves (3). Uniform boundary Schauder estimates are now available on a smaller part of the converging collar: they use the bound (11), the smooth boundary data, and the local collar coefficients. They do not require a bound for an inverse operator on the whole filling.

If \(h\) is the restriction of \(H\) on the limiting collar, every collar limit of \(F_i\) is holomorphic and has the same boundary trace as \(H\). Holomorphic boundary uniqueness identifies the two. Equivalently, their difference has zero boundary value and, by the Cauchy–Riemann equation, zero normal derivative; local elliptic uniqueness then applies. The uniform estimates give smooth convergence on each smaller collar. This completes the proof of Theorem 1. ∎

If in addition \(g_i\) are Ricci-flat and a fixed metric ball lies a definite distance inside \(D_i\), the uniform bound (11) yields an interior gradient bound by the scalar harmonic gradient estimate. Thus the produced functions have locally uniformly convergent subsequences on noncollapsed GH limits and are holomorphic on the smooth Kähler convergence region. This observation does not identify all fibers of their joint limiting map.

## Supply from an affine contraction

Suppose a smooth complete bubble \(B\) has an actual proper contraction

\[
\pi:B\longrightarrow A,
\]

where \(A\) is a normal affine canonical threefold. Choose a relatively compact Stein domain \(\Omega\Subset A\) with smooth strongly pseudoconvex boundary lying in \(A_{\rm reg}\), and assume \(\pi\) is biholomorphic near that boundary. Then

\[
D=\pi^{-1}(\Omega),
\qquad M=\partial D\simeq\partial\Omega
\tag{12}
\]

give the reference collar. The Stein domain \(\Omega\) is Cohen–Macaulay because \(A\) is canonical. [Meng–Yau, *Kohn–Rossi cohomology and complex Plateau problem*, Pure and Applied Mathematics Quarterly 18 (2022), Corollary 1.2, p. 684](https://jag.math.tsinghua.edu.cn/Publications/PureMath/403.pdf#page=2) gives

\[
H_b^{0,q}(\partial\Omega)=0
\quad(1\le q\le n-2)
\]

for such a Cohen–Macaulay Stein filling. In complex dimension three this is exactly (1). Restricting any finite collection of affine coordinates of \(A\) supplies the boundary data in Theorem 1. An affine embedding of \(A\) restricts to an embedding of \(M\).

Consequently, if this one actual reference collar is smoothly realized as the outer collar of domains in the approximating Kähler manifolds, its contraction coordinates produce actual holomorphic functions throughout those domains. The interiors need not converge smoothly to \(D\). This is the point at which the collar theorem improves on transferring an interior Neumann solver from a smooth bubble.

The source of \(\pi\), when applicable, is the ordinary complete-metric theorem recorded in [the bubble algebraization note](metric-bubble-algebraization.md). That theorem does not itself produce the collars in (12) at any specified macroscopic scale.

## Limit of the mechanism

A regular strictly pseudoconvex collar is a real restriction in the edge sector. A relatively compact domain in an affine variety whose boundary lies entirely in the regular locus cannot enclose a point on a positive-dimensional component of the singular locus: otherwise the enclosed part of that component would be a compact positive-dimensional analytic subset of a Stein space. Thus the affine supply in (12) naturally treats isolated contraction centers.

There is a corresponding obstruction upstairs. In \(T^*\mathbf P^1\times\mathbf C\), no relatively compact strongly pseudoconvex domain can contain a whole fiber \(\mathbf P^1\times\{z\}\) of the exceptional family. To see this, let \(S\subset\mathbf C\) be the set of parameters whose entire fiber lies in the domain. It is open. At a finite boundary point of \(S\), the limiting compact fiber lies in the closure and touches the boundary. A strictly plurisubharmonic boundary defining function would then have a local maximum on that complex curve, which is impossible. Thus \(S\) is also closed. A nonempty \(S\) would equal \(\mathbf C\), contradicting relative compactness. The argument does not prohibit compact exceptional curves that are isolated from the boundary by a regular neck.

There is a separate scale issue. Smooth pointed convergence to a complete bubble transfers each fixed collar in that bubble. A diagonal sequence may let the bubble radius \(R_i\) tend to infinity, but if the original shrinking scale is \(r_i\to0\), it does not ensure that \(r_iR_i\) stays bounded below. Thus this coordinate production alone need not cover a fixed neighborhood in the original GH limit.

Finally, an embedded boundary does not imply that the extended coordinate map separates the interior: holomorphic functions may contract compact curves. The theorem supplies actual bounded functions and control on their neck values. It does not assert a general local normal analytic realization, nor the deformation-finiteness proposition.
