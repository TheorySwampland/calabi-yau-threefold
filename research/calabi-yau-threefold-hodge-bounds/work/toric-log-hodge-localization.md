# Toric logarithmic Hodge localization

Research date: 2026-10-12. This note gives an exact cancellation theorem for a union of toric components in a projective semistable threefold degeneration. It resolves the dependence on the individual toric fans in the cohomological step of [log-chern-degeneration.md](log-chern-degeneration.md). It does not bound the topology of the toric dual complex or the logarithmic cohomology of the remaining components. The localization theorem and its corollary below are deductions here; the logarithmic Hodge comparison is a published input.

## Result

Let \(\pi:\mathcal X\to\Delta\) be a projective semistable degeneration of threefolds with smooth total space and reduced simple normal crossing central fiber \(X=\bigcup_{i\in I}V_i\). Put

\[
E=\left.
\left(\Omega^1_{\mathcal X}(\log X)/
\pi^*\Omega^1_\Delta(\log0)\right)\right|_X,
\qquad F_p=\bigwedge^pE.
\tag{1}
\]

Thus \(E\) is locally free of rank three and

\[
E|_{V_i}=\Omega^1_{V_i}(\log B_i),
\qquad B_i=\left(\bigcup_{j\ne i}V_j\right)|_{V_i}.
\tag{2}
\]

Choose a subset \(T\subseteq I\) such that every \((V_i,B_i)\), \(i\in T\), is a smooth complete toric threefold with its full toric boundary. Write

\[
Z=\bigcup_{i\in T}V_i,\qquad
P=\bigcup_{i\notin T}V_i,\qquad D=Z\cap P.
\]

Use a separate cell for every connected intersection stratum. Let \(K_Z\) be the dual complex of \(Z\), including only intersections whose component indices all belong to \(T\). There is a naturally defined rank-three complex local system \(L\) on \(K_Z\) for which

\[
\boxed{H^q(Z,F_p|_Z)\simeq H^q(K_Z,\bigwedge^pL).}
\tag{3}
\]

The toric contribution to restriction onto \(P\) is exactly

\[
\boxed{
H^q(X,F_p\otimes\mathcal I_P)^\vee
\simeq
H^{3-q}(K_Z,\bigwedge^{3-p}L).
}
\tag{4}
\]

Consequently the restriction sequence contains

\[
\begin{aligned}
H^0(P,F_p|_P)&\xrightarrow{\delta_0}
H^2(K_Z,\bigwedge^{3-p}L)^\vee
\longrightarrow H^1(X,F_p)\\
&\longrightarrow H^1(P,F_p|_P)
\xrightarrow{\delta_1}
H^1(K_Z,\bigwedge^{3-p}L)^\vee.
\end{aligned}
\tag{5}
\]

The logarithmic Hodge comparison identifies

\[
\dim H^1(X,F_1)=h^{1,1}(X_t),\qquad
\dim H^1(X,F_2)=h^{2,1}(X_t).
\tag{6}
\]

In particular,

\[
\boxed{
\begin{aligned}
h^{1,1}(X_t)&\le
h^1(P,E|_P)+\dim H^2(K_Z,\bigwedge^2L),\\
h^{2,1}(X_t)&\le
h^1(P,\bigwedge^2E|_P)+\dim H^2(K_Z,L).
\end{aligned}}
\tag{7}
\]

Here \(F_p|_P\) is the restriction of the ambient relative logarithmic bundle. It is not being replaced by ordinary differentials on \(P\), or by a log bundle obtained by discarding its interface with \(Z\).

## Cancellation criterion

If \(K_Z\) is a graph, including a disconnected graph or one with cycles, its cohomology with any local system vanishes in degree two. Restriction therefore gives injections

\[
H^1(X,E)\hookrightarrow H^1(P,E|_P),\qquad
H^1(X,\bigwedge^2E)\hookrightarrow
H^1(P,\bigwedge^2E|_P).
\tag{8}
\]

Thus an arbitrary number of toric components with no triple intersection among themselves cannot increase either Hodge number beyond the corresponding cohomology on \(P\). The individual Picard numbers and numbers of toric boundary divisors do not occur in this statement.

If every connected component of \(K_Z\) is contractible, then the two restriction maps in (8) are isomorphisms. More generally, the same conclusion holds whenever the degree-one and degree-two cohomology groups of both \(L\) and \(\bigwedge^2L\) on \(K_Z\) vanish. A forest is the simplest example.

The isomorphism is a statement about cohomology of the inherited bundles. It does not assert that \(P\) itself has a smoothing with the same Hodge numbers, or that a toric cluster can be algebraically contracted.

## Logarithmic comparison

For the standard log structures on a semistable degeneration and its base, the morphism is proper, saturated, and log smooth. Theorem 7.1 and Corollary 7.2 of [Illusie–Kato–Nakayama, *Quasi-unipotent logarithmic Riemann–Hilbert correspondences*, pp. 36–39](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms120101.pdf#page=36), with their [2007 erratum, Lemma 7.1′](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms140105.pdf#page=2), give locally free logarithmic Hodge cohomology and base change. The disc case is also the classical semistable theorem of Steenbrink, as recorded in their Remark 7.3(a).

Since \(F_p\) restricts to \(\Omega^p_{X_t}\) on a smooth fiber, this gives

\[
h^q(X,F_p)=h^{p,q}(X_t).
\tag{9}
\]

This is the only deformation-theoretic input used in the localization statement.

## Toric normalization

On a smooth toric variety \(V\) with full toric boundary \(B\), logarithmic differentials of characters give

\[
\Omega^1_V(\log B)=\mathcal O_V\otimes_{\mathbb Z}M_V,
\]

where \(M_V\) is its character lattice. Consequently \(E|_{V_i}\) is trivial of rank three for every \(i\in T\).

Every connected stratum of \(Z\) is a smooth complete toric orbit closure in any component containing it. The restricted bundle \(E|_S\) is trivial, and

\[
H^a(S,F_p|_S)=0\quad(a>0),\qquad
\dim H^0(S,F_p|_S)=\binom3p.
\tag{10}
\]

For an inclusion \(S'\subset S\) of such connected strata, restriction

\[
H^0(S,E|_S)\longrightarrow H^0(S',E|_{S'})
\]

is an isomorphism: both spaces consist of the constant sections of a trivial rank-three bundle. These maps compose compatibly. They define the local coefficient system \(L\), equivalently on the barycentric subdivision of \(K_Z\). After choosing bases the transition maps are constant matrices in \(\operatorname{GL}_3(\mathbb C)\). No integral-affine identification is needed for the argument.

The exact normalization resolution of \(\mathcal O_Z\), tensored by the locally free bundle \(F_p|_Z\), is

\[
0\longrightarrow F_p|_Z
\longrightarrow\bigoplus_{i\in T}F_p|_{V_i}
\longrightarrow\bigoplus_{i<j\in T}F_p|_{V_i\cap V_j}
\longrightarrow\cdots.
\tag{11}
\]

Disconnected intersections are split into their connected components. Every nonzero summand in (11) is acyclic for global sections by (10). Therefore global sections of (11) compute \(R\Gamma(Z,F_p|_Z)\), and their alternating restrictions are exactly the cellular cochain differential for \(\bigwedge^pL\). This proves (3).

In particular, the large ordinary Picard group of a toric threefold never enters this complex: the relevant bundle is its logarithmic cotangent bundle, whose space of sections has dimension three.

## Relative duality

The divisors \(Z\) and \(P\) in the smooth fourfold \(\mathcal X\) satisfy \(X=Z+P\). Neither contains an irreducible component of the other. Hence \(D=P|_Z\) is an effective Cartier divisor on \(Z\), including when the interface is disconnected. The elementary component restriction sequence gives

\[
\mathcal I_{P/X}\simeq i_{Z*}\mathcal O_Z(-D),
\tag{12}
\]

where \(i_Z:Z\hookrightarrow X\). In local semistable coordinates this is the fact that the ideal of the product of the coordinates defining \(P\) is a copy of the structure sheaf of \(Z\), with its indicated Cartier twist.

Both \(X\) and \(Z\) are projective Gorenstein schemes of pure dimension three. Logarithmic adjunction gives

\[
\det E=\omega_X,\qquad
\omega_Z=\omega_X|_Z(-D)=\det(E)|_Z(-D).
\tag{13}
\]

Serre duality on \(Z\) therefore gives

\[
\begin{aligned}
H^q(X,F_p\otimes\mathcal I_P)^\vee
&=H^q(Z,F_p|_Z(-D))^\vee\\
&=H^{3-q}\left(Z,(F_p|_Z)^\vee(D)\otimes\omega_Z\right)\\
&=H^{3-q}(Z,\bigwedge^{3-p}E|_Z).
\end{aligned}
\tag{14}
\]

Combining (14) with (3) proves (4). Apply the cohomology sequence of

\[
0\longrightarrow F_p\otimes\mathcal I_P
\longrightarrow F_p
\longrightarrow F_p|_P\longrightarrow0
\tag{15}
\]

to obtain (5)–(8). No assumption that \(\omega_X\) is globally trivial was needed: the determinant factor cancels in (14). No rationality, connectedness, or separate log-smoothness assumption on \(P\) is needed.

One can retain the exact size of the correction:

\[
h^{p,1}(X_t)=h^1(P,F_p|_P)
+\dim H^2(K_Z,\bigwedge^{3-p}L)
-\operatorname{rank}\delta_0-\operatorname{rank}\delta_1.
\tag{16}
\]

Thus the dual-complex term is an upper bound for added classes; interface maps may kill some or all of it.

## Cellular interpretation

There is another description of the kernel in (15). Let \(K\) be the dual complex of all of \(X\), and let \(K_P\) be the subcomplex with all vertices outside \(T\). In the normalization resolution of \(X\), retain precisely the strata with at least one vertex in \(T\). They form a subcomplex because taking a further intersection retains that vertex. Its quotient is the normalization resolution of \(P\).

Every retained stratum is toric, since it lies in a toric component. Its contribution is a vector space of dimension \(\binom3p\). The resulting finite relative cellular complex computes \(H^q(X,F_p\otimes\mathcal I_P)\). Formula (4) identifies its cohomology with the dual of the ordinary local-system cohomology of \(K_Z\), with complementary degree and exterior power.

An elementary cellular collapse cancels an incident pair of cells when the relevant incidence map is an isomorphism. Here it is a signed local-system isomorphism. Thus a collapse of \(K_Z\), or a subdivision preserving its local coefficient system, changes the size of the cellular presentation but not the groups in (4). This is a cohomological invariance statement. Whether a proposed cellular move comes from a projective semistable modification is a separate geometric issue.

## Nonvanishing and limitation

Connectedness alone does not annihilate the correction. Even simple connectedness only trivializes \(L\); it does not force \(H^2(K_Z,\mathbb C)=0\). If a connected \(K_Z\) is simply connected, then

\[
\dim H^2(K_Z,L)=
\dim H^2(K_Z,\bigwedge^2L)=3b_2(K_Z).
\tag{17}
\]

This does not assert that every abstract complex of this sort is realizable in a Calabi–Yau degeneration.

Actual all-toric examples also have nonzero logarithmic Hodge groups. A smooth semistable Mumford degeneration of an abelian threefold can have dual complex the real three-torus and trivial \(L\). Smooth total spaces arise from unimodular periodic triangulations, and polarized versions are projective; see [Engel–de Gaay Fortman–Schreieder, *Combinatorics and Hodge theory of degenerations of abelian varieties*, Remark 3.5 and the polarized construction in §3.3](https://philip-engel.github.io/SurveyMumford.pdf#page=22). Equation (3) then gives

\[
h^{p,q}(X_t)=\binom3p\binom3q,
\]

including \(h^{1,1}=h^{2,1}=9\), although every toric component has zero logarithmic second Chern class. This example illustrates the local-system term, not an unbounded Hodge sequence; abelian threefolds are outside the strict Calabi–Yau problem.

For the Chern-budget route, one should choose \(Z\) to be the union of equality components known to be toric. All other components, including non-toric toric bundles over positive-dimensional abelian quotients, remain in \(P\). The integer charge budget by itself does not bound their logarithmic cohomology, and it does not presently bound \(H^2(K_Z,L)\) or \(H^2(K_Z,\bigwedge^2L)\).

The precise remaining toric problem is therefore to control these degree-two local-system groups or show that the interface map \(\delta_0\) kills them. Arbitrary fan size is no longer an independent cohomological obstruction. Graph-shaped toric clusters and contractible toric clusters are already eliminated by (8) and its isomorphism variant.
