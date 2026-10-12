# Finite affine holonomy

Research date: 2026-10-12. This note separates finite boundary transport from finite global affine holonomy. In the standard toric Gross–Siebert construction, finite global linear holonomy makes the discriminant removable; a compact base then has a finite affine torus cover. The order-six pentagon boundary transport is compatible with a local cluster of two unipotent singularities, whose full holonomy is infinite. Neither statement identifies an arbitrary toric-complement local system with an affine tangent system.

The stronger algebraic polarization obstruction for the proposed mapping-torus exterior is in [pentagon-polarization-obstruction.md](pentagon-polarization-obstruction.md), and its rational-surface generalization is in [peripheral-residue-polarization.md](peripheral-residue-polarization.md). Neither requires the global affine hypotheses used here.

## Toric local condition

Work in Gross–Siebert's standard Construction 1.26, with its compatible local fan charts, toric polyhedral decomposition, and discriminant obtained from the barycentric construction. These local charts and their manifold gluing are part of the hypothesis; the following matrix identities alone do not replace them. For a cell \(\tau\), let \(\Lambda_{\tau,\mathbb R}\) be its tangent subspace. Their local holonomy criteria give, for a loop in a sufficiently small neighborhood of \(\operatorname{Int}(\tau)\),

\[
(T-I)\Lambda_{\mathbb R}
\subseteq\Lambda_{\tau,\mathbb R},
\qquad
(T-I)|_{\Lambda_{\tau,\mathbb R}}=0.
\tag{1}
\]

The local radiance obstruction also vanishes. These are [Gross–Siebert, *Mirror symmetry via logarithmic degeneration data I*, Propositions 1.29 and 1.32, printed pp. 24–26](https://arxiv.org/pdf/math/0309070#page=24). In particular,

\[
\boxed{(T-I)^2=0.}
\tag{2}
\]

If \(T\) has finite order \(r\), then writing \(N=T-I\) gives

\[
I=T^r=(I+N)^r=I+rN,
\]

so \(T=I\). Vanishing local radiance means that the affine holonomy has a fixed point; with trivial linear part its translation is therefore zero too. Gross–Siebert's Proposition 1.27 removes every barycentric discriminant simplex with trivial affine holonomy and extends the atlas across the resulting lower-dimensional remainder. Thus finite global linear image makes the entire standard discriminant removable.

This implication uses the toric local criterion and the standard extension construction. It is not asserted for a weak affine-singular space with an arbitrary declared discriminant. No positivity or simplicity assumption is needed in addition to this toric setting.

## Compact consequence

Suppose the base \(B\) is connected, closed, and has positive dimension \(d\). Under finite global linear holonomy, the preceding argument extends its affine structure over all of \(B\). Pass to the finite connected cover \(B'\) associated with the kernel of linear holonomy.

The affine charts on \(B'\) have translation transition maps. A basis of parallel vector fields is therefore globally defined. The fields commute, span every tangent space, and are complete because \(B'\) is compact. Their flows define a transitive action of \(\mathbb R^d\). Its stabilizer is discrete, and compactness makes it a full lattice. Hence

\[
\boxed{B'\simeq\mathbb R^d/\Lambda.}
\tag{3}
\]

Consequently a standard toric Gross–Siebert affine base with finite linear holonomy is virtually a torus. It cannot be \(S^3\), or any positive-dimensional compact base with finite fundamental group. This argument does not infer a contradiction from \(b_1(B)=0\) alone.

In particular, removing global invariant covectors does not evade (3): the finite cover trivializes the whole linear system. Conversely, finite holonomy of only one boundary loop does not imply the hypothesis of this section.

## Pentagon as a cluster

The surface in [cremona-pentagon-interface.md](cremona-pentagon-interface.md) is treated explicitly in [Gross–Hacking–Keel, *Mirror symmetry for log Calabi–Yau surfaces I*, Example 1.9, printed pp. 18–19](https://arxiv.org/pdf/1106.4977#page=18). Its five \((-1)\)-boundary curves produce order-six monodromy around the single origin in the coarse tropicalization.

Their §3.2, Step IV, printed pp. 46–47, distinguishes this coarse singularity from the unipotent singularities of the original Gross–Siebert construction. A toric model separates the origin into an \(I_{k_i}\) singularity on each receiving ray, where \(k_i\) counts internal blowups there. For the present toric model, there are two different receiving rays and one internal blowup on each. Thus the refinement has two \(I_1\) nodes. [Primary construction](https://arxiv.org/pdf/1106.4977#page=46).

The resulting full local holonomy is infinite, since either individual node has nonidentity unipotent holonomy. Its outer boundary holonomy can still have order six. The elementary matrix identity

\[
U=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
V=\begin{pmatrix}1&0\\-1&1\end{pmatrix},
\qquad
UV=\begin{pmatrix}0&1\\-1&1\end{pmatrix},
\tag{4}
\]

illustrates the distinction: both factors have infinite order, whereas \((UV)^3=-I\) and \((UV)^6=I\). Both factors are conjugate positive shears; loop orientation and basis conventions can invert or conjugate the total matrix.

There is also a geometric realization of the two nodes by internal almost-toric blowups. Starting from the toric model, one blowup on each of the two zero-self-intersection boundary components changes them to \((-1)\)-curves and introduces one node each; see [Engel, *A proof of Looijenga's conjecture via integral-affine geometry*, §4, Definition 4.3 and Proposition 4.5](https://arxiv.org/pdf/1409.7676). Taking the affine product with an interval gives two local discriminant edges and total boundary transport of type \(T\oplus1\).

This is local affine geometry. It is not a controlled projective semistable modification of the threefold interface, and it does not preserve the assertion that the full exterior coefficient system has finite image. Such a preservation statement would contradict the individual node holonomies.

## Added centre and exterior loop

For the section-killing modification in [cremona-section-killing.md](cremona-section-killing.md), a newly bad vertical surface starts as a toric ruled surface. All of its induced internal point blowups lie on its boundary component from the unused opposite section. If there are \(r>0\) such points, the rank-two surface boundary transport is conjugate, up to orientation, to

\[
\begin{pmatrix}1&r\\0&1\end{pmatrix}.
\tag{5}
\]

Indeed every internal point blowup contributes the same shear in that primitive ray direction, so the factors commute and their exponents add. The rank-three normal-residue system contains this rank-two system; its monodromy therefore also has infinite order, regardless of whether the extension splits. This is a statement about its full boundary-circle transport.

For such a surface, the full toric-link condition is not automatic. It still intersects the unchanged shared section, whose neighboring component is positive. That positive component is a vertex of its link, so this entire boundary circle is not contained in the strict toric subcomplex. In the explicit modification, the newly non-toric vertical surfaces likewise force positive neighbors in the link of the original pentagon.

Therefore (5) alone does not prove that the actual representation on the remaining toric complement has infinite image. One must exhibit a loop in that complement and prove that its inherited transport is (5), or establish a full affine realization whose regular locus contains the node loops. This is the same comparison issue isolated in the scope of the algebraic polarization obstruction.

## Remaining geometric condition

Finite order-six boundary transport, an actual local projective gluing, a global toric exterior with finite image, and a standard polarized affine base are four different assertions. The first two are realized by the Cremona interface. A standard affine refinement explains the first by a cluster with infinite full holonomy. The polarization theorem separately excludes the prescribed mapping-torus exterior whenever its meridian is naturally the pentagon's toric link.

No rank bound for arbitrary infinite exterior holonomy follows from the affine statements here, and no affine realization is inferred from a boundary recurrence alone.
