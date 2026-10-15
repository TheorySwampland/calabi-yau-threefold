# Rank persistence and complete unwrapped extraction

Date: 2026-10-16. Batch 35 exploration. This note gives a sufficient extraction criterion, assembled from a published normal-cover theorem and ordinary smooth compactness. It does not establish that criterion for the actual primitive sequence. The argument is an author derivation, not an independent review of the preceding batch.

## Conclusion

Let \((X_i^n,g_i,p_i)\) be complete Ricci-flat manifolds with

\[
|\mathrm{Rm}_{g_i}|\leq 1,
\qquad |\mathrm{Rm}_{g_i}|(p_i)=1.
\tag{1}
\]

For some radii \(R_i\to\infty\), let

\[
\pi_i:(\widehat X_i,\hat p_i)
\longrightarrow (B_{R_i}(p_i),p_i)
\tag{2}
\]

be the connected universal covering, with its pulled-back metric. Suppose there are fixed \(\rho,v>0\) such that

\[
\operatorname{Vol}_{\widehat X_i}B_\rho(\hat p_i)\geq v.
\tag{3}
\]

Then a subsequence has a complete smooth nonflat pointed limit \((Z,g_Z,p)\). There are connected exhausting domains \(U_i\subset Z\) and local diffeomorphisms

\[
f_i:U_i\longrightarrow X_i,
\qquad f_i^*g_i\longrightarrow g_Z
\tag{4}
\]

smoothly on every compact subset. If the metrics are Kähler, a subsequence of the pulled-back parallel complex structures converges as well. The same holds for normalized parallel holomorphic volume forms when they are supplied on \(X_i\).

The covers in (2) need not be nested, and no identifications between the covers for different \(i\) are required in advance. The missing geometric input is (3), namely noncollapse in covers of domains whose radii tend to infinity. Noncollapse of the universal cover of one fixed small ball does not by itself imply (3).

This is precisely the type of exhaustion map required by [the unwrapped period-transport theorem](primitive-unwrapped-period-transport.md). Neither a total curvature-energy bound nor asymptotic end geometry follows from (1)–(3).

## Normal-cover source

[Naber–Zhang, *Topology and epsilon-regularity theorems on collapsed manifolds with Ricci curvature bounds*, Geometry & Topology 20 (2016), Proposition 5.4, pp. 2626–2627](https://msp.org/gt/2016/20-5/gt-v20-n5-p02-p.pdf#page=52), applies to a normal cover \((\widehat B_2(p),\hat p)\to B_2(p)\), with deck group \(G\), when \(\operatorname{Ric}\geq-(n-1)\) and \(\overline{B_2(p)}\subset B_4(p)\) is compact. Given \(\epsilon>0\), it supplies \(\delta(\epsilon,n)>0\): if

\[
d_{GH}(B_2(p),B_2(0^k))<\delta,
\qquad
\operatorname{rank}\widehat G_\delta(p)\geq m,
\tag{5}
\]

where

\[
\widehat G_\delta(p)
=\left\langle\gamma\in G:
d_{\widehat B_2(p)}(\gamma\hat p,\hat p)<2\delta\right\rangle,
\tag{6}
\]

then some \(\delta<r<1\) and integer \(d\geq m\) satisfy

\[
d_{GH}(B_r(\hat p),B_r(0^{k+d}))<\epsilon r.
\tag{7}
\]

The rank is the nilpotency rank of the virtually nilpotent short-deck group. With \(m=n-k\), sufficiently small dimensional \(\epsilon\) gives full-dimensional noncollapse by volume convergence; see the proof of Proposition 5.9, p. 2643. Lemma 5.3, p. 2624, propagates rank between nearby centers with a fixed ambient ball. It does not assert persistence under enlargement of that ambient ball.

## Applying the theorem to an expanding cover

Assume, in addition to (1), that for one fixed sufficiently small \(\delta>0\) and one integer \(k\), the balls \(B_2(p_i)\) satisfy the first condition of (5). This is an additional hypothesis; it is not asserted at an arbitrary basepoint of the primitive sequence.

Let \(C_i\) be the component of \(\pi_i^{-1}(B_2(p_i))\) containing \(\hat p_i\), with its intrinsic pulled-back metric. The covering

\[
C_i\longrightarrow B_2(p_i)
\tag{8}
\]

is normal: its subgroup is the kernel of the inclusion homomorphism

\[
\pi_1(B_2(p_i),p_i)
\longrightarrow\pi_1(B_{R_i}(p_i),p_i).
\tag{9}
\]

Its deck group is therefore the image in (9). Define \(\widehat G_{i,\delta}\) using the displacement rule (6) for this particular normal cover. The required persistence condition is

\[
\operatorname{rank}\widehat G_{i,\delta}=n-k
\quad\text{for all sufficiently large }i.
\tag{10}
\]

The ambient group in (10) is essential. Maximal short-loop rank in \(\pi_1(B_2(p_i))\) alone is insufficient if those loops become trivial, torsion, or rank-deficient after mapping to \(\pi_1(B_{R_i}(p_i))\).

Applying (7) to (8), with fixed sufficiently small \(\epsilon\), gives a radius \(r_i\in(\delta,1)\) and

\[
\operatorname{Vol}_{C_i}B_{r_i}(\hat p_i)
\geq c_n r_i^n
\geq c_n\delta^n.
\tag{11}
\]

Here the full Euclidean dimension is \(n\): the rank lower bound supplies at least \(n\) Euclidean directions, while the dimension bound for Ricci limits excludes more. The fixed dimensional choice of \(\epsilon\) and volume convergence yield the positive constant in (11).

For radii less than one these balls agree with the corresponding balls in \(\widehat X_i\). Indeed, a path of length less than one from \(\hat p_i\) projects entirely into \(B_1(p_i)\), hence remains in the component \(C_i\). Thus (11) gives (3), for example with \(\rho=1\) and \(v=c_n\delta^n\).

This argument deliberately uses short deck displacement in the induced normal cover. Replacing that group by an abstract fundamental group of a small ball, or merely counting generators before applying (9), would omit the persistence condition.

## A stronger topological condition

There is also a direct sufficient condition that does not require the nearly Euclidean base hypothesis in (5). Fix a small radius \(a>0\), and suppose that the local universal covers of \(B_a(p_i)\) have a uniform positive volume lower bound on their lifted \(a/2\)-balls. If

\[
\pi_1(B_a(p_i),p_i)
\longrightarrow \pi_1(B_{R_i}(p_i),p_i)
\quad\text{is injective},
\tag{12}
\]

then the component over \(B_a(p_i)\) in (2) is its universal cover. The lifted \(a/2\)-ball is the same metric ball in either space, so its volume lower bound gives (3).

Condition (12) is stronger than necessary. Only enough of the local covering geometry must survive to give (3), and maximal short-deck rank is one way to achieve that. The point of (12) is to exhibit exactly how local-to-large-domain fundamental-group control would transport a known fixed-radius volume estimate.

## Smooth compactness and completeness

Any path from \(\hat p_i\) escaping the covering domain in (2) projects to a path escaping \(B_{R_i}(p_i)\). Its length is at least \(R_i\). Consequently the metric-completion boundary of \(\widehat X_i\), when nonempty, has distance at least \(R_i\) from \(\hat p_i\).

Fix \(L<\infty\). For large \(i\), the balls needed below lie well inside that boundary. If \(x\in B_L(\hat p_i)\), then

\[
B_\rho(\hat p_i)\subset B_{L+\rho}(x).
\]

Local Bishop–Gromov comparison on the cover gives, for fixed \(0<a\leq\min\{1,L+\rho\}\),

\[
\operatorname{Vol}B_a(x)
\geq v\left(\frac{a}{L+\rho}\right)^n.
\tag{13}
\]

Together with the sectional-curvature bound in (1), this gives a positive injectivity-radius lower bound throughout each fixed smaller ball. The local injectivity estimate is the one in [Cheeger–Gromov–Taylor, Theorem 4.7](https://doi.org/10.4310/jdg/1214436699); the balls on which it is applied remain away from the incomplete boundary. Ricci-flat elliptic regularity then bounds all curvature derivatives on each such ball.

These estimates give pointed smooth compactness on successively larger balls. The usual diagonal construction chooses a single subsequence and embeddings

\[
\psi_i:U_i\longrightarrow\widehat X_i
\]

from exhausting domains of one connected limit manifold \(Z\). This is the static version of [Hamilton's pointed smooth compactness construction](https://doi.org/10.2307/2375080), applied on interior balls with boundary distance tending to infinity. The local atlas and diagonal argument, rather than a claim that the incomplete covers themselves are complete, is what is used here.

The construction captures every fixed-radius ball around the limit basepoint. A bounded-length geodesic cannot meet an omitted boundary: its approximating geodesics lie in a fixed-radius ball of \(\widehat X_i\), while the actual boundaries recede to infinity. Equivalently, a closed bounded limit ball is covered by the compactness construction on a larger ball and is compact. Thus \(Z\) is complete.

The embeddings can be chosen to take the limit basepoint to \(\hat p_i\). Equation (1) and smooth convergence imply

\[
|\mathrm{Rm}_{g_Z}|(p)=1,
\]

so the limit is nonflat. Setting

\[
f_i=\iota_i\circ\pi_i\circ\psi_i,
\qquad \iota_i:B_{R_i}(p_i)\hookrightarrow X_i,
\tag{14}
\]

gives (4). These are actual maps on entire exhausting domains, not an unrelated collection of local charts. Their images may overlap; that does not affect their being local diffeomorphisms.

Parallel tensors pass through the same construction. For example, the pulled-back complex structures have fixed pointwise norm and zero covariant derivative. Smooth metric convergence supplies tensor compactness, and their limiting algebraic identities, integrability, and parallelness give a Kähler structure on \(Z\).

## Why a four-dimensional argument does not fill the gap

[Weber, *Harnack inequalities for critical 4-manifolds with a Ricci curvature bound*, NYJM 23 (2017), Section 3.1 and Lemmas 3.2–3.3, pp. 1407–1412](https://nyjm.albany.edu/j/2017/23-64p.pdf#page=13), explicitly treats failure of unwrapping caused by Hopf-type fibers that contract in a larger domain. In his four-dimensional low-energy setting, a splitting argument gives one-endedness, and the topology of a simply connected domain with connected boundary gives Euler characteristic \(1+b_2>0\). This excludes the relevant compact collapsing orbits and permits unwrapping.

That proof uses four-dimensional information. In six dimensions, a Kähler splitting can leave a nonflat Ricci-flat four-dimensional factor, and the Euler characteristic of a simply connected domain can contain a negative middle-Betti-number contribution. The cited argument therefore supplies neither (3) nor (10) in the present problem.

## Remaining input

For the actual compact primitive sequence, finite global fundamental group does not establish (10): once an ambient ball is the entire compact manifold, every image subgroup is finite and has nilpotency rank zero. It remains possible that the radii at which the short-loop rank disappears tend to infinity, but that assertion needs proof. The condition \(b_2=1\) has likewise not been shown to control those disappearance radii.

The extraction target can therefore be stated without an advance choice of compatible covers: find \(R_i\to\infty\) for which (3) holds, or prove a sufficient persistence condition such as (10) or (12). Once this is done, the maps needed for period transport follow from smooth compactness. The current assumptions do not yet supply that step.
