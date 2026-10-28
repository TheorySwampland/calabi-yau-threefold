# Canonical extension and syzygy condition

This route studies actual smooth regular canonically embedded surfaces \(S\) with

\[
\rho(S)=1,\qquad K_S=121A,\qquad
K_S^2=121^3d,\qquad c_2(S)-K_S^2=121c,\qquad
h^1(T_S(-K_S))=1,
\]

where \(A\) is primitive. The fixed-index construction and its finite extension equations in [Fixed index and extension compatibility](fixed-index-extension.md) are inputs here, not subjects of a new audit.

The concrete additions are a finite necessary test on the actual root section ring, an exact failure of a broad Gaussian nonextension criterion at the canonical polarization, and an actual surface satisfying all the listed conditions whose unique canonical extension is singular. No primitive-degree bound or unbounded family of smooth Calabi–Yau extensions is obtained.

## Exact failure of a general Gaussian criterion

Knutsen–Lopez–Muñoz, [*On the extendability of projective surfaces and a genus bound for Enriques–Fano threefolds*, arXiv:math/0605750v2](https://arxiv.org/pdf/math/0605750v2), Corollary 3.3, is a global nonextension theorem for a surface embedded by a subsystem of \(|qB+\Delta|\), where \(B\) is base-point free, big and nonhyperelliptic, and \(\Delta\) is effective. Besides its other assumptions, it requires

\[
q>
\left\lceil\frac{B\cdot K_S+2-B\cdot\Delta}{B^2}\right\rceil+1.
\tag{1}
\]

For the canonical embedding, \(qB+\Delta=K_S\). Substitution into (1) gives

\[
q>\left\lceil q+\frac{2}{B^2}\right\rceil+1,
\]

which is impossible for every \(B\), independently of \(d\). Thus increasing primitive degree does not bring these surfaces into this theorem's numerical range. In particular, \(K_S=121A\) is not an embedding by \(121K_S\); the paper's nonextension theorem for sufficiently high pluricanonical embeddings does not apply to it.

The underlying Gaussian criterion, Corollary 2.4 of the same source, requires surjectivity of a mixed Gaussian map and two specified multiplication maps on a general auxiliary curve. It remains meaningful, but those surjectivities are extra geometric input. Equation (1) cannot supply them at the canonical polarization.

There is a related failure for the direct Veronese estimate in that paper's Remark 3.1. Even suppose the primitive root \(A\) is very ample, giving \(S\subset\mathbb P^r\). Its nonextension threshold for the \(q\)-th Veronese embedding specializes, when \(K_S=qA\), to

\[
q>4+q+\frac{6-2r}{A^2},
\quad\text{or equivalently}\quad
2r>4A^2+6.
\]

But the elementary degree bound for a nondegenerate surface gives \(A^2\geq r-1\), which contradicts this inequality. Hence that estimate also supplies no canonical nonextension conclusion, even after adding very ampleness of the root.

## What the extension dimension proves

For the canonical \(N_2\) embedding, the inherited normal/Euler calculation identifies

\[
\alpha(S):=h^0(N_{S/\mathbb P^{p_g-1}}(-1))-p_g
=h^1(T_S(-K_S))=1.
\]

The Zak–L'vovsky criterion excludes one-step extensions when \(\alpha\leq0\), and, under its negative-normal-section hypothesis, excludes two-step extensions when \(\alpha\leq1\). The relevant hypotheses are stated explicitly in Bangere–Mukherjee, [*Extendability of projective varieties via degeneration to ribbons with applications to Calabi–Yau threefolds*, arXiv:2409.03960](https://arxiv.org/pdf/2409.03960), Theorem 1.4. Here the \(N_2\) negative-normal-section vanishing is available from the inherited work. Consequently this criterion allows exactly the one extension sought; it does not require that extension to be singular.

Wahl's [*Hyperplane sections of Calabi–Yau varieties*, arXiv:math/0104172v1](https://arxiv.org/pdf/math/0104172v1), Theorem 2.8, proves universality from a supplied extension whose normal connecting map is an isomorphism. Its hypothesis includes an extension; it is not an existence or smoothness theorem for every one-dimensional infinitesimal extension space.

The distinction is also visible in Wahl's Corollary 3.12: if \(S\) is already supplied as a sufficiently positive divisor of another normal Gorenstein ambient variety \(W\), with the stated normal-map hypotheses, all canonical extensions are described by an anticanonical divisor of \(W\). When \(K_W\not\simeq\mathcal O_W\), the resulting extensions have a nonrational singularity. Applying that conclusion requires this additional ambient realization of \(S\). None of the root, Picard-rank, Chern-number or \(\beta=1\) assumptions constructs \(W\).

## A finite test on the primitive root

There is a necessary geometric condition stronger than regularity of \(S\) and Gorensteinness of its canonical section ring.

**Proposition.** Suppose the canonical embedding of \(S\) admits a smooth strict projective Calabi–Yau hyperplane extension \(X\). Then \(A\) extends to a primitive ample line bundle \(H\) on \(X\), with

\[
\mathcal O_X(S)=H^{\otimes121},\qquad H|_S=A,
\qquad H^3=d,\qquad c_2(X)H=c.
\tag{2}
\]

Moreover

\[
H^1(S,jA)=0\quad\text{for every }j\in\mathbb Z,
\tag{3}
\]

and

\[
h^0(S,jA)=\frac{j^3d}{6}+\frac{jc}{12}
\quad(1\leq j\leq120).
\tag{4}
\]

**Proof.** Integral weak Lefschetz makes the image of \(H^2(X,\mathbb Z)\to H^2(S,\mathbb Z)\) saturated: its cokernel embeds in the torsion-free group \(H^3(X,S;\mathbb Z)\). Since \(121c_1(A)\) is the restriction of \(c_1(\mathcal O_X(S))\), the class \(c_1(A)\) lifts integrally. On a strict Calabi–Yau, \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\), so the exponential sequence turns that lift into a unique line bundle \(H\). On \(S\), \(H^1(\mathcal O_S)=0\) identifies line bundles with their Chern classes injectively, giving \(H|_S=A\). Injectivity of restriction then gives \(\mathcal O_X(S)=H^{121}\). Ampleness and primitivity follow respectively from ampleness of this power and primitivity of its restriction. Adjunction and the surface normal sequence give the last two equalities in (2).

Kodaira vanishing, Serre duality and the strict Calabi–Yau vanishings imply \(H^1(X,jH)=H^2(X,jH)=0\) for every integer \(j\). Apply these to

\[
0\longrightarrow\mathcal O_X((j-121)H)
\longrightarrow\mathcal O_X(jH)
\longrightarrow\mathcal O_S(jA)\longrightarrow0.
\]

This proves (3). For \(1\leq j\leq120\), the negative first term has no global section, so restriction identifies \(H^0(X,jH)\) with \(H^0(S,jA)\). Threefold Riemann–Roch proves (4). ∎

For an intrinsic candidate \((S,A)\), condition (3) is a test involving only sixty cohomology groups:

\[
H^1(S,jA)=0,\qquad 1\leq j\leq60.
\tag{5}
\]

Indeed duality pairs \(j\) with \(121-j\), regularity handles \(j=0,121\), and Kodaira vanishing handles \(j>121\) and, by duality, \(j<0\). Equivalently the full section ring \(R(S,A)\) must be Cohen–Macaulay. No standard-generation assertion for that root ring is being added.

Regularity and canonical divisibility alone do not imply this root-ring property. Catanese, [*Subcanonical graded rings which are not Cohen–Macaulay*, arXiv:1402.3815v1](https://arxiv.org/pdf/1402.3815v1), Theorem 2, constructs actual smooth regular surfaces with \(K=rL\) and nonzero intermediate \(H^1(S,jL)\), although their canonical rings are Gorenstein. Those examples are cited only to separate the hypotheses; they are not asserted to have Picard rank one, index \(121\), the target Chern ratio, or \(\beta=1\).

The conditions (4)–(5) can exclude actual proposed surfaces. They give no inequality bounding \(d\): their dimensions are allowed to grow, and every genuine fixed-index section from the inherited construction satisfies them.

## A surface with a unique singular extension at index 121

A single geometric example shows that even the root test, \(N_2\), and \(\beta=1\) together do not force smoothness of the extension. This is a calibration of the missing hypothesis, not a classification of a construction format.

Let \(X_0\subset\mathbb P^4\) be a general quintic with exactly one ordinary double point. It is factorial by Cheltsov, [*Factorial threefold hypersurfaces*, arXiv:0803.3301v2](https://arxiv.org/pdf/0803.3301v2), Theorem 1.4, and \(\operatorname{Cl}(X_0)=\mathbb ZH\). Choose

\[
S=X_0\cap V(G_{121})
\]

very generally, so \(S\) is smooth and avoids the node. The class-group Noether–Lefschetz theorem of Ravindra–Srinivas, [*The Noether–Lefschetz theorem for the divisor class group*, Theorem 1](https://www.math.umsl.edu/~girivaru/dcg.pdf), gives

\[
\operatorname{Pic}(S)=\mathbb ZA,\qquad A=H|_S.
\tag{6}
\]

The theorem applies to the embedding of \(X_0\) by \(121H\): the nodes are rational singularities, the Grauert–Riemenschneider canonical sheaf is \(\omega_{X_0}\simeq\mathcal O_{X_0}\), and its twist by \(121H\) is globally generated.

As a smooth complete intersection of degrees \(5,121\) in \(\mathbb P^4\), the surface has

\[
K_S=121A,\quad A^2=605,\quad
K_S^2=121^3\cdot5,\quad
c_2(S)-K_S^2=121\cdot50.
\tag{7}
\]

It is regular; its root section ring is the complete-intersection ring

\[
R(S,A)=
\mathbb C[x_0,\ldots,x_4]/(F_5,G_{121}),
\]

so it satisfies (3)–(4), with \(d=5,c=50\).

Here \(\beta=1\) can be checked on the actual surface. Its normal sequence in \(\mathbb P^4\), twisted by \(-121A\), is

\[
0\longrightarrow T_S(-121A)
\longrightarrow T_{\mathbb P^4}|_S(-121A)
\longrightarrow
\mathcal O_S(-116A)\oplus\mathcal O_S
\longrightarrow0.
\]

The first two cohomology groups of the middle term vanish. The \(H^0\) vanishing follows from the Euler sequence and \(H^1(S,jA)=0\); for \(H^1\), dualizing the relevant Euler cohomology map reduces to the surjective multiplication

\[
H^0(S,241A)^{\oplus5}\longrightarrow H^0(S,242A).
\]

Surjectivity follows because \(R(S,A)\) is generated in degree one. Therefore \(H^1(T_S(-K_S))=\mathbb C\). The constant section of the \(\mathcal O_S\) summand is precisely the normal direction of \(S\subset X_0\), so this actual extension has nonzero connecting class.

The canonical embedding has \(N_2\). Indeed \(X_0\) has canonical singularities, and Gallego–Purnaprajna, [arXiv:alg-geom/9703036v3, Appendix, Corollary A.4](https://arxiv.org/pdf/alg-geom/9703036v3), gives \(N_2\) for \(nH\) when \(n\geq28\). Apply it with \(n=121\). The regular degree-one quotient defining its hyperplane section \(S\) preserves \(N_2\).

Wahl's Theorem 2.8 now applies with a one-dimensional target and nonzero connecting map. It makes \(X_0\), embedded by \(121H\), the universal one-step extension of the canonical surface. Hence every nonconical projective one-step extension is projectively equivalent to this nodal threefold. The conical extension is singular as well. In particular this \(S\) has no smooth projective canonical extension, despite satisfying all the displayed surface assumptions and root-ring tests.

Replacing \(X_0\) by a smooth quintic gives surfaces with the same displayed invariants, root Hilbert function and \(\beta=1\), and with a smooth unique extension. No equality of their full canonical Betti tables is asserted. This comparison shows that these numerical conditions and coarse syzygy properties do not decide smoothness even at one fixed primitive degree.

## Remaining global theorem

The sources found do not force the unique extension to be singular as primitive \(d\) grows. Their strongest relevant conclusions are uniqueness or extension-length bounds, nonextension under extra Gaussian-map surjectivity, or construction of singular extensions from an additional ambient variety.

The newer ribbon result of Bangere–Mukherjee is also consistent with the inherited deformation-germ picture: its sufficiently positive canonical surface sections fill entire Hilbert components of one-extendable surfaces. Its applications start with specified Calabi–Yau double-cover components; they do not cover every intrinsic surface in the present rank-one fixed-index class.

The usable next input would be a theorem controlling the actual smooth locus of the unique extension using geometric information not already encoded by (2)–(5), \(N_2\), and \(\beta=1\). No such uniform theorem, and no actual large-primitive-degree smooth extension, is established here.
