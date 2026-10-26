# A fixed-generator test for whole-family mass

Date: 2026-10-25. Status: a new comparison with the derived fiber complexity of one inverse-image generator, together with an explicit mass bound along ordinary flop paths. These deductions await independent review. Neither a uniform selector nor an unbounded optimized example is obtained.

Continuation: [generator amplitude finiteness](general-generator-amplitude-finiteness.md) proves finite sublevels of the integer height below without any stability hypothesis. A finite diagonal construction bounds the number of nonzero cohomology sheaves, and indecomposability bounds their gaps. The [locally free selector obstruction](general-locally-free-selector-obstruction.md) also supplies an enlarged fixed generator whose zero odd cost forces a birational presentation to come from the original model. A uniform positive cost bound remains open.

Fix a smooth connected projective threefold \(X\) with \(\omega_X\simeq\mathcal O_X\), and a numerical stability condition \(\sigma\) satisfying the mass–Hom bound used in the [whole-family theorem](general-whole-family-mass-bound.md). Full numerical support and the other external inputs are needed when applying that theorem's finite-sublevel conclusion. The comparison below itself uses only mass–Hom and ordinary properties of a stability condition.

## A single generator controls mass

Fix a vector bundle \(G\) that classically generates \(D^b(X)\), and write

\[
q_G(E)=\sum_{j\in\mathbf Z}\dim\operatorname{Ext}^j(G,E).
\tag{1}
\]

Such a bundle exists: after a projective embedding, the restriction of the finite direct sum of the standard ample twists generating the ambient projective space is a compact generator. Adjunction detects a nonzero object after pushforward to the ambient space.

**Proposition.** There are constants \(A,B>0\), depending only on \(X,G,\sigma\), such that every \(E\in D^b(X)\) satisfies

\[
\frac{1}{B}q_G(E)\le m_\sigma(E)\le A q_G(E).
\tag{2}
\]

For the right inequality, \(G^\vee\boxtimes G\) is a compact generator on \(X\times X\). Hence the diagonal kernel \(\mathcal O_\Delta\) belongs to its thick closure, by [Bondal–Van den Bergh, Lemma 3.4.1 and Theorem 2.1.2](https://arxiv.org/pdf/math/0204218#page=15). Choose one finite construction of the diagonal by shifts, sums, cones and direct summands, and let \(N\) bound the number of generator occurrences in this construction.

Applying the corresponding kernels to \(E\) constructs \(E\) from

\[
G\otimes\operatorname{RHom}(G,E).
\tag{3}
\]

Over the ground field the second factor splits into its cohomology. Thus (3) has mass \(m_\sigma(G)q_G(E)\). The mass triangle inequality, direct-sum additivity and shift invariance give the right side of (2), with \(A=N m_\sigma(G)\). Taking a direct summand cannot increase mass.

For the left inequality, let \(Q\) be semistable of phase \(\phi\). Phase orthogonality and Serre duality show that \(\operatorname{Ext}^j(G,Q)\ne0\) only if

\[
\phi_\sigma^-(G)-\phi
\le j\le
\phi_\sigma^+(G)+3-\phi.
\tag{4}
\]

The number of integers in this interval is at most

\[
L=\left\lceil\phi_\sigma^+(G)-\phi_\sigma^-(G)+3\right\rceil+1,
\tag{5}
\]

independently of \(\phi\). The mass–Hom bound \(\dim\operatorname{Hom}(G,F)\le C_Gm_\sigma(F)\), applied to \(F=Q[j]\), gives \(q_G(Q)\le LC_Gm_\sigma(Q)\). Total Ext dimension is subadditive on triangles, so summing this inequality along the HN filtration proves the left side of (2), with \(B=LC_G\).

In particular, a separate amplitude bound is unnecessary for this comparison. HN factors can occupy widely separated phases; their total Ext contribution is bounded additively.

## A discrete height from an inverse-image bundle

For an equivalence \(\Phi:D^b(Y)\xrightarrow{\sim}D^b(X)\), set \(F_\Phi=\Phi^{-1}G\). Then

\[
q_G\bigl(\Phi(\mathcal O_y)\bigr)
=\sum_j\dim H^j\bigl(Li_y^*F_\Phi^\vee\bigr).
\tag{6}
\]

Thus the complexity of the entire point family can be measured on the derived fibers of one perfect complex on \(Y\). Define

\[
B_G(Y)=
\min_{\Phi:D^b(Y)\simeq D^b(X)}
\max_{y\in Y}
\sum_j\dim H^j\bigl(Li_y^*F_\Phi^\vee\bigr).
\tag{7}
\]

Both extrema exist without a stability-theoretic discreteness argument. For a fixed \(\Phi\), perfection and quasicompactness bound the total fiber dimension, so its positive integral values have a maximum. The nonempty set of these maxima has a least integer.

The model height \(H_\sigma\) from the whole-family theorem satisfies

\[
\boxed{
\frac{1}{B}B_G(Y)\le H_\sigma(Y)\le A B_G(Y).
}
\tag{8}
\]

This follows by applying (2) to every point image and then taking the extrema over the same set of equivalences. In particular, a uniform bound on the derived fiber dimension of a single inverse-image generator is a sufficient geometric selection condition. No numerical class or HN factor of the point images needs to be specified.

The choice of generator changes (7) only up to fixed multiplicative constants. If \(G'\) is another generator, a finite construction of \(G'\) from \(G\) gives \(q_{G'}(E)\le n q_G(E)\), and the reverse construction gives the reverse bound. Consequently \(B_{G'}\) and \(B_G\) are comparable uniformly in \(Y\).

Every sublevel of \(B_G\) contains only finitely many actual partner isomorphism classes, now by the [generator amplitude theorem](general-generator-amplitude-finiteness.md) without the external stability inputs. The comparison (8) retains the mass–Hom assumption stated above.

## An integral cost on a birational presentation

Suppose \(Y\) is birational to \(X\), and restrict to equivalences \(\Phi\) that send points on a dense open subset of \(Y\) to unshifted point sheaves on \(X\). Compositions of threefold flop equivalences provide such presentations. Set \(r=\operatorname{rank}G\).

For these presentations, the derived fibers in (6) have generic cohomology \(\mathbf C^r\) in degree zero. Their Euler characteristic is constantly \(r\). Therefore, for every \(y\),

\[
q_G\bigl(\Phi(\mathcal O_y)\bigr)
=r+2\sum_{j\text{ odd}}
\dim\operatorname{Ext}^j\bigl(G,\Phi(\mathcal O_y)\bigr).
\tag{9}
\]

Writing

\[
\delta_G(\Phi)=
\max_{y\in Y}
\sum_{j\text{ odd}}
\dim\operatorname{Ext}^j\bigl(G,\Phi(\mathcal O_y)\bigr)
\in\mathbf Z_{\ge0},
\tag{10}
\]

we obtain the actual whole-family estimate

\[
\max_y m_\sigma\bigl(\Phi(\mathcal O_y)\bigr)
\le A\bigl(r+2\delta_G(\Phi)\bigr).
\tag{11}
\]

Moreover, \(\delta_G(\Phi)=0\) if and only if \(\Phi^{-1}G\) is a vector bundle in degree zero. To see the nontrivial implication, upper semicontinuity of derived-fiber cohomology gives \(\dim H^0(Li_y^*F_\Phi^\vee)\ge r\) at every point, since its generic value is \(r\). If (10) vanishes, (9) makes the total dimension exactly \(r\); hence every other fiber cohomology group vanishes. The perfect complex has fiberwise Tor-amplitude zero, so it is a vector bundle.

Thus a locally free inverse-image selector would have rank automatically equal to the fixed \(r\). The [evaluation-sequence obstruction](general-locally-free-selector-obstruction.md) shows that this zero-cost selector fails on every distinct model for an explicitly enlarged generator. More generally, a uniform bound on the least possible integer (10) over the birational presentations would bound \(H_\sigma\) throughout the birational class, and would give actual model finiteness without a stability assumption by the later generator theorem. Such a uniform positive bound remains open.

## Cost of an ordinary flop

For an ordinary flop \(X_0\dashrightarrow X_1\) with exceptional \((-1,-1)\)-curve \(C\subset X_0\), take Bridgeland's equivalence \(\Psi:D^b(X_1)\to D^b(X_0)\), and put \(S=\mathcal O_C(-1)\). Its exceptional point images fit

\[
S[1]\longrightarrow\Psi(\mathcal O_y)
\longrightarrow\mathcal O_C\longrightarrow S[2].
\tag{12}
\]

Off the exceptional curve, the point images are ordinary point sheaves. The exceptional description is [Bridgeland, introduction equations (1)–(3) and Example 3.5](https://arxiv.org/pdf/math/0009053).

Let \(F:D^b(X_0)\to D^b(X)\) be an equivalence, and write \(\mu_\sigma(F)=\max_xm_\sigma(F\mathcal O_x)\). For every \(x\in C\), the sequence \(0\to S\to\mathcal O_C\to\mathcal O_x\to0\), together with (12), gives

\[
m_\sigma\bigl(F\Psi(\mathcal O_y)\bigr)
\le m_\sigma(F\mathcal O_x)+2m_\sigma(FS).
\tag{13}
\]

Consequently

\[
\boxed{\mu_\sigma(F\Psi)\le\mu_\sigma(F)+2m_\sigma(FS).}
\tag{14}
\]

For a simultaneous flop of pairwise disjoint ordinary curves, the added term is twice the maximum of their transported \(S\)-masses, since each exceptional point belongs to one curve.

For a path of ordinary flops, let \(\Psi_i:D^b(X_i)\to D^b(X_{i-1})\), \(F_i=F_0\Psi_1\cdots\Psi_i\), and \(S_i=\mathcal O_{C_i}(-1)\) on \(X_{i-1}\). Iteration proves

\[
\mu_\sigma(F_s)
\le\mu_\sigma(F_0)+2\sum_{i=1}^{s}m_\sigma(F_{i-1}S_i).
\tag{15}
\]

The cost uses transported curve objects. Generic point mass does not replace \(\mu_\sigma(F_0)\) unless all the relevant source point masses are controlled. The argument provides neither a bound on path length nor a bound on the transported curve masses, and it covers ordinary flop paths only.

## Exact generator cost of one ordinary flop

There is also a direct calculation of the odd-Ext cost in (10). Apply the preceding ordinary-flop equivalence with target \(X_0=X\), and write the splitting of the fixed vector-bundle generator on its exceptional curve as

\[
G|_C\simeq\bigoplus_{\ell=1}^{r}\mathcal O_C(a_\ell).
\tag{16}
\]

For every exceptional point \(y\in X_1\), applying \(\operatorname{RHom}(G,-)\) to (12) gives

\[
R\Gamma(C,G^*|_C(-1))[1]\longrightarrow
\operatorname{RHom}(G,\Psi\mathcal O_y)
\longrightarrow R\Gamma(C,G^*|_C).
\]

The connecting morphism to \(R\Gamma(C,G^*|_C(-1))[2]\) vanishes: the two unshifted complexes have cohomology only in degrees zero and one, and vector-space complexes split into their cohomology. Consequently their total dimensions add. Since
\(h^0(\mathcal O_{\mathbf P^1}(n))+h^1(\mathcal O_{\mathbf P^1}(n))=|n+1|\), one obtains

\[
\boxed{
q_G(\Psi\mathcal O_y)
=\sum_{\ell=1}^{r}\bigl(|1-a_\ell|+|a_\ell|\bigr)
=r+2\sum_{\ell=1}^{r}
\max\{a_\ell-1,-a_\ell,0\}.
}
\tag{17}
\]

All points off the exceptional curve have total Ext dimension \(r\). Thus the sum on the right of (17) is exactly \(\delta_G(\Psi)\), not merely an upper bound for it. In particular,

\[
\boxed{
\Psi^{-1}G\text{ is a vector bundle}
\iff a_\ell\in\{0,1\}\text{ for every }\ell.
}
\tag{18}
\]

For simultaneous disjoint ordinary curves, take the maximum of these sums over the curves. This gives a concrete test for the proposed locally free selector along a chosen first flop. It also shows why fixed rank is insufficient: even a single summand whose degree leaves \(\{0,1\}\) contributes a positive odd cost. The calculation concerns the specified standard equivalence; it is not a lower bound after optimizing over all equivalences.

## Remaining selection problem

There are now two concrete sufficient bounds: the inverse-image generator's maximum derived fiber dimension in (7), and, for ordinary paths, the transported curve cost in (15). The first is comparable in both directions to optimized whole-family mass; the second is an explicit bound for a chosen geometric presentation.

Neither fixed numerical point class nor fixed generator rank bounds the odd-degree cancellation term in (9). No step here bounds that term after optimizing the equivalence, and an increasingly expensive chosen flop path would not prove that the optimized height is unbounded. Establishing a uniform selector, or a lower bound valid for every presentation of infinitely many models, remains open.
