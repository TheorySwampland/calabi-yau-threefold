# Transverse support and the limit of the weight barrier

Date: 2026-10-14. Status: exact characteristic-zero tangent-support calculation and an exact three-direction global family at the integrated fiber \(Z_1\). No single compatible weight gives a barrier for the full global tangent space. However, the three directions witnessing this failure satisfy a genuine product obstruction, and their exact two-branch family is nonsmoothing at every order. No unrestricted nonsmoothing theorem is obtained.

## Negative support

Use the character lattice \((u,E,z_0,z_{18},p)\) of [the integrated family](flag-coupled-rational-integration.md). Its long-path coordinates have degrees

\[
\deg z_0=(0,0,1,0,0),\qquad \deg z_{18}=(0,0,0,1,0),
\]
\[
\deg z_j=(-(18-j),0,18-j,1,0),\qquad 1\le j\le17.
\]

Let \(W=A-x+y/2\). The entire negative-\(E\)-coordinate part of

\[
T^1_0(R)=\operatorname{Hom}_S(I,R)_0/\operatorname{Der}(S,R)_0
\]

has dimension \(57\), with three classes for each \(z_j\), \(0\le j\le18\):

| Class | Nonzero equation corrections | Character |
| :--- | :--- | :--- |
| \(r_j\) | \(yB\mapsto Wz_j\) | \(\deg z_j+(2,-1,0,0,-2)\) |
| \(s_j\) | \(aE\mapsto uz_j,\ uE\mapsto cz_j\) | \(\deg z_j+(1,-1,0,0,-1)\) |
| \(t_j\) | \(BE\mapsto Cz_j\) | \(\deg z_j+(1,-1,0,0,-1)\) |

The displayed corrections are reduced to the central monic normal form. In particular, for \(j\ge1\), the term \(xz_j\) reduces to zero. The pairs \(s_j,t_j\) have the same character; the other characters are distinct. Thus the support has \(38\) characters, all with \(E\)-coordinate \(-1\).

The [standalone certificate](flag-coupled-transverse-support-calculation.py) enumerates every quadratic correction character with negative \(E\)-coordinate: \(369\) characters and \(4230\) scalar unknowns. Of these, \(99\) characters have \(E\)-coordinate \(-2\); their tangent quotient vanishes. For each character it solves the full linear syzygy system over \(\mathbf Q\), verifies the displayed representatives, and checks that they and the coordinate derivatives span the full Hom space. It does not reuse or repeat the earlier local-image calculation.

Every representative contains a long-path coordinate in its output. Those coordinates vanish at the central \(b=1\) germ, so negative global weight alone does not give a local smoothing term. Their higher-order interaction with other global characters remains relevant.

## Cocharacter obstruction

The [all-order local weight barrier](flag-coupled-mixed-weight-barrier.md) uses local coordinates

\[
R^{\wedge}=\mathbf Q[[c,W,E,v,x]]/(cW,E(W+vx))
\]

and requires that \(c,W,v,x\) have weight zero and \(E\) have positive weight. Every residual cocharacter with that property can, after subtracting the ordinary projective scaling and rescaling positively, be written

\[
\lambda=(0,1,a,b,0).
\]

To apply the barrier to a hull for all global deformations, every global tangent character would need nonnegative \(\lambda\)-weight. Three actual nonzero characters already make this impossible:

| Character | Representative | Required inequality |
| :--- | :--- | :--- |
| \((1,-1,1,0,-1)\) | \(s_0\) | \(a\ge1\) |
| \((1,-1,0,1,-1)\) | \(s_{18}\) | \(b\ge1\) |
| \((17,1,-16,-1,-1)\) | \(xz_1\mapsto Ez_0\) | \(16a+b\le1\) |

The last character has Hom dimension one and derivation rank zero, as verified separately by the same certificate. The first two inequalities give \(16a+b\ge17\), contradicting the third.

This excludes the whole family of compatible single-weight extensions, without computing the full global tangent space. It does not affect the all-order obstruction on the zero-plus-alpha slice or on other sectors whose parameter weights satisfy that obstruction's hypothesis.

## Exact branch family

The cone contradiction does not imply that its three directions coexist freely. Give \(s_0,s_{18}\) and \(xz_1\mapsto Ez_0\) the parameters \(\rho,\sigma,\tau\), respectively. There is an exact monic global family over

\[
A=\mathbf Q[\rho,\sigma,\tau]/(\rho\tau)
\tag{1}
\]

whose only changes to the central quadratic tails are

\[
\begin{aligned}
\Delta(aE)&=\rho uz_0+\sigma uz_{18},\\
\Delta(uE)&=\rho cz_0+\sigma cz_{18},\\
\Delta(xz_1)&=\tau Ez_0-\sigma\tau cz_{17}.
\end{aligned}
\tag{2}
\]

The companion in the last row is essential. The same certificate checks all \(6821\) shared-factor S-pairs over the actual coefficient ring (1), with no parameter truncation. The existing monomial weights plus thirty times the \(E\)-cocharacter make every tail in (2) strictly smaller than its head, so reduction terminates. Every S-pair vanishes; the maximum parameter degree encountered is two. Coprime pairs satisfy the monic product criterion. Thus all standard monomials remain an \(A\)-basis, and the family is flat.

The relation \(\rho\tau=0\) is necessary in the equivariant three-parameter sector, not merely a convenient restriction chosen for (2). The corresponding quadratic residual has \(34\) nonzero terms. Appending it to the complete homogeneous companion system at character

\[
(1,-1,1,0,-1)+(17,1,-16,-1,-1)
=(18,0,-15,-1,-2)
\]

gives an inconsistent affine linear system. Hence no quadratic correction cancels this mixed obstruction. The three characters are linearly independent: the determinant of their \((E,z_0,z_{18})\)-coordinate matrix is \(-16\). Therefore distinct parameter monomials have distinct characters. No higher monomial can have the character of \(\rho\tau\), and the obstruction in that character requires the exact relation \(\rho\tau=0\) on any equivariant base topologically generated by these three parameters with these prescribed tangent vectors.

Each branch has its own all-order weight barrier:

* On \(\tau=0\), use \(\lambda=(0,1,1,1,0)\). Both remaining tangent characters have weight zero.
* On \(\rho=0\), use \(\lambda=(0,1,0,1,0)\). Both remaining tangent characters again have weight zero.

In each case the five local coordinates have weights \((0,0,1,0,0)\), so [the mixed weight theorem](flag-coupled-mixed-weight-barrier.md) forces a surviving singular surface. Every map from an integral formal branch into (1) factors through one of its two planes. Consequently the exact family (2), and the corresponding restricted equivariant sector, cannot smooth the selected germ at any order, including after nonequivariant base change to an integral arc.

## Relation to component merger

The character \((-1,1,-1,0,1)\), opposite to the character of \(s_0,t_0\), is an actual component-lifting obstruction. Its global integration is treated in [the component merger](flag-coupled-component-merger.md). This is a concrete reason to retain transverse directions rather than infer component persistence from the previously studied local chart.

The results here do not decide whether a sufficiently large mixed global family smooths \(Z_1\). They isolate both the full negative support and a finite obstruction to promoting the local factor argument to an unrestricted global theorem.
