# Nodal index and the fixed middle-cohomology period

Date: 2026-10-28. Status: integral topological and categorical deductions, awaiting independent review. No bound on nodal indices on an arbitrary fixed CY3 is obtained.

## Result

Fix a smooth projective strict CY3 \(Y\), and consider an actual projective nodal small contraction

\[
f:Y\longrightarrow Z
\]

with exceptional curves \(C_1,\ldots,C_k\). Assume in the statements involving exact torsion identifications that \(H_2(Y,\mathbf Z)\) is torsion-free. Put

\[
\Lambda=H_2(Y,\mathbf Z),\qquad
\gamma:\mathbf Z^k\longrightarrow\Lambda,\quad e_i\longmapsto[C_i],
\]

\[
I=\operatorname{im}\gamma,\quad
R=\ker\gamma,\quad
T=I^{\rm sat}/I,
\quad
d=\gamma^\vee:\Lambda^*\longrightarrow(\mathbf Z^k)^*.
\tag{1}
\]

The saturation group occurs in the integral middle cohomology of the singular target through

\[
0\longrightarrow\operatorname{coker}d
\longrightarrow H^3(Z,\mathbf Z)
\longrightarrow H^3(Y,\mathbf Z)
\longrightarrow0,
\tag{2}
\]

and

\[
0\longrightarrow T^\vee
\longrightarrow\operatorname{coker}d
\longrightarrow R^*
\longrightarrow0,
\qquad T^\vee=\operatorname{Hom}(T,\mathbf Q/\mathbf Z).
\tag{3}
\]

In particular,

\[
\operatorname{Tor}H^3(Z,\mathbf Z)\simeq T^\vee,
\qquad
\operatorname{Gr}^W_3H^3(Z,\mathbf Q)\simeq H^3(Y,\mathbf Q).
\tag{4}
\]

Thus the fixed pure period of \(Y\) is the weight-three quotient; the exceptional saturation index lies in torsion that the usual rational period and connected intermediate Jacobian omit.

A more precise distinction persists even after adding free integral nodal monodromy. For an actual transverse one-parameter smoothing of \(Z\), its free vanishing lattice is primitive and canonically identified with \(R^*\). In an integral basis of \(R\), the nonzero monodromy block is the ordinary Gram matrix of the inclusion \(R\subset\mathbf Z^k\). It does not contain the Smith torsion \(T\).

Finally, \(T\) can be recovered from the ambient numerical Euler pairing of the actual orthogonal spherical objects \(\mathcal O_{C_i}(-1)\). Unbounded nodal indices on one \(Y\) would therefore force infinitely many derived-autoequivalence orbits of these spherical configurations, even if their lengths and all their pairwise Ext algebras were fixed.

These statements identify missing data in proposed period arguments. They do not assert a geometric sequence realizing unbounded \(T\) on a fixed projective CY3. The one-node version of (2)–(4) is retained from the predecessor's [integral endpoint note, equations (5)–(7)](../../calabi-yau-threefold-deformation-finiteness/work/general-integral-endpoint-selection.md), at input commit `8fd695b`. The additions here are the multi-node relation lattice, the free integral monodromy comparison, and the ambient Euler-pairing interpretation.

## The contraction sequence

Let \(E=\coprod_i C_i\) and \(P=f(E)\). Topologically \(Z\) is obtained by collapsing each connected component of \(E\) to the corresponding point of \(P\). The relative pairs \((Y,E)\) and \((Z,P)\) have the same quotient. Since \(H^j(P,\mathbf Z)=0\) for \(j>0\), the long exact sequence of the pair gives

\[
H^2(Y,\mathbf Z)\longrightarrow
H^2(E,\mathbf Z)\longrightarrow H^3(Z,\mathbf Z)
\longrightarrow H^3(Y,\mathbf Z)
\longrightarrow H^3(E,\mathbf Z)=0.
\tag{5}
\]

The first map is \(D\mapsto(DC_i)_i\). Torsion in \(H^2(Y,\mathbf Z)\) maps to zero. Integral universal coefficients identify its free quotient with \(\Lambda^*\), so the image is exactly \(\operatorname{im}d\). This proves (2).

The subgroup \(R\) is primitive in \(\mathbf Z^k\), because \(\mathbf Z^k/R\simeq I\) is free. Restriction of coordinate functionals gives a surjection

\[
(\mathbf Z^k)^*\longrightarrow R^*.
\]

Its kernel is the saturation of \(\operatorname{im}d\). The torsion of \(\operatorname{coker}d\) has the same nonzero Smith invariant factors as the torsion of \(\operatorname{coker}\gamma=\Lambda/I\), with the natural dual identification. This proves (3).

Because \(H_2(Y,\mathbf Z)\) is free, universal coefficients imply that \(H^3(Y,\mathbf Z)\) is free. Hence the torsion in (2) is exactly the torsion in its kernel, proving the first part of (4). If the source has existing homological torsion, (5) still holds but the final identification of all target torsion must retain the resulting extensions; it is not asserted in that generality.

After tensoring with \(\mathbf Q\), (5) is an exact sequence of mixed Hodge structures. Its kernel is a quotient of \(H^2(E,\mathbf Q)\), hence pure of type \((1,1)\), while the quotient \(H^3(Y,\mathbf Q)\) is pure of weight three. Therefore

\[
W_2H^3(Z,\mathbf Q)=R^*\otimes\mathbf Q(-1),
\qquad
\operatorname{Gr}^W_3H^3(Z,\mathbf Q)=H^3(Y,\mathbf Q).
\tag{6}
\]

The rational conifold exact sequences and their weight interpretation are given in [Lee–Lin–Wang, *Towards A+B theory in conifold transitions for Calabi–Yau threefolds*, arXiv:1502.03277v3, §1.3 and Theorem 1.14](https://arxiv.org/html/1502.03277v3). The torsion statement here follows from the integral sequence (5), rather than from a rational mixed-Hodge sequence.

## What the connected Jacobian retains

The connected generalized intermediate Jacobian of the mixed group in (6) is formed from

\[
H^3(Z,\mathbf C)/
\bigl(F^2H^3(Z,\mathbf C)+H^3(Z,\mathbf Z)_{\rm free}\bigr).
\tag{7}
\]

Its weight-two torus has character lattice \(R\), and its pure quotient is the intermediate Jacobian of \(Y\). Extension data can record positions of homologically trivial combinations of exceptional curves. Nevertheless, (7) discards \(T^\vee\) before forming that quotient. A bound on the torsion points or component data of some larger integral invariant would be additional information; it does not follow from fixing the connected Jacobian of \(Y\).

In particular, the equality of the pure weight-three quotient in (6) is not a statement that the entire mixed Hodge structure of every contracted target is fixed. Nor is the missing torsion a new Hodge subspace that could be bounded by the dimension of that quotient.

## The free vanishing lattice

Suppose \(Z\) has a smoothing \(X\). Let \(W\) be the complement in \(Y\) of open tubular neighborhoods of the exceptional curves. Its boundary is \(\coprod_i S^2\times S^3\). Resolution and smoothing fill these boundaries by \(S^2\times D^4\) and \(D^3\times S^3\), respectively.

The integral Mayer–Vietoris sequences give

\[
0\longrightarrow\operatorname{coker}d
\longrightarrow H_3(W,\mathbf Z)
\longrightarrow H_3(Y,\mathbf Z)
\longrightarrow0,
\tag{8}
\]

and

\[
0\longrightarrow H_3(W,\mathbf Z)
\longrightarrow H_3(X,\mathbf Z)
\longrightarrow R
\longrightarrow0.
\tag{9}
\]

In (8), the boundary \(S^3\) classes are the images of the coordinate basis in \(\operatorname{coker}d\). The preceding map \(H_4(Y,\mathbf Z)\to\mathbf Z^k\) is the degree pairing \(d\), by Poincaré duality. In (9), the last map is the boundary map to the \(S^2\) factors, whose image is the kernel of their map to \(H_2(Y,\mathbf Z)\). The map preceding \(H_3(W)\) is injective on the cap summands, giving the displayed injection.

Under the standing torsion-free \(H_2(Y)\) hypothesis, Poincaré duality and universal coefficients also make \(H_3(Y)\) free. Thus (8) has free quotient and its kernel contains all torsion of \(H_3(W)\); (9) also has free quotient. In particular,

\[
\operatorname{Tor}H_3(X,\mathbf Z)
=\operatorname{Tor}H_3(W,\mathbf Z)
\simeq T^\vee.
\tag{9a}
\]

Let \(\mathbb L=H_3(X,\mathbf Z)/\operatorname{torsion}\), and let \(V\) be the image in \(\mathbb L\) of the full map \(\mathbf Z^k\to H_3(X,\mathbf Z)\) given by the vanishing spheres. Its image before discarding torsion is \(\operatorname{coker}d\), not a silently saturated free group. Equation (3) therefore identifies \(V\) with \(R^*\). Moreover (8)–(9) give

\[
0\longrightarrow H_3(Y,\mathbf Z)
\longrightarrow\mathbb L/V
\longrightarrow R
\longrightarrow0.
\tag{9b}
\]

Both end groups are free, so \(\mathbb L/V\) is free. This proves that the free images of the vanishing cycles generate a primitive sublattice

\[
V\simeq R^*\subset H_3(X,\mathbf Z)/\operatorname{torsion}.
\tag{10}
\]

The lattice \(V\) is isotropic, since the local vanishing spheres are disjoint. The free middle intersection pairing is unimodular, so

\[
\bigl(H_3(X,\mathbf Z)/\operatorname{torsion}\bigr)/V^\perp
\simeq V^*\simeq R.
\tag{11}
\]

Choose a basis of \(R\), and let \(A\) be the \(k\times q\) matrix whose columns are its vectors in \(\mathbf Z^k\), where \(q=\operatorname{rank}R\). The free vanishing class \(\delta_i\in V\simeq R^*\) is restriction of the \(i\)-th coordinate functional; its coordinates are the \(i\)-th row of \(A\).

For a one-parameter smoothing meeting each local node discriminant transversely, Picard–Lefschetz gives, up to the common sign convention,

\[
N(u)=\sum_i\langle u,\delta_i\rangle\delta_i,
\qquad N^2=0.
\]

Consequently the induced block from (11) to (10) is

\[
\boxed{N:R\longrightarrow R^*,\qquad [N]=A^tA.}
\tag{12}
\]

If the local smoothing parameter has order \(e_i\) at the \(i\)-th node, replace (12) by \(A^t\operatorname{diag}(e_i)A\). This retains the difference between a transverse smoothing and a ramified or tangent base change. The corresponding rational monodromy calculation appears in Lee–Lin–Wang, §3.3.3, Corollary 3.19; the primitivity and integral identifications used here are proved by (8)–(11).

## Fixed relation and varying Smith torsion

The relation lattice and its Gram form do not determine the saturation group in (1). For every odd \(m>0\), consider

\[
\gamma_m=
\begin{pmatrix}
1&1&2\\
0&m&m
\end{pmatrix}:\mathbf Z^3\longrightarrow\mathbf Z^2.
\tag{13}
\]

Every column is primitive, the relation has full support, and

\[
R=\mathbf Z(1,1,-1),\qquad
T=\mathbf Z/m\mathbf Z,
\qquad A^tA=(3).
\tag{14}
\]

Thus the rank-one free vanishing block is fixed even while the exceptional Smith torsion varies. This is a calculation of the exact data appearing in (2) and (12), not a construction of projective CY contractions with those matrices. A purported upper bound for the exceptional index from the determinant of the free monodromy block alone would require an additional geometric theorem excluding such integral configurations; it is not an identity of the conifold exact sequences.

Even the free vanishing cycles in this example are primitive: their coordinates in \(V\simeq\mathbf Z\) are \(1,1,-1\). Primitivity of free vanishing cycles therefore does not algebraically force saturation of the exceptional-curve image. The finite torsion lies in the full integral groups and their maps, before taking the free period lattice.

## The ambient spherical configuration detects the index

For an actual exceptional curve let

\[
E_C=\mathcal O_C(-1)\in D^b(Y).
\]

The normal bundle \(\mathcal O(-1)^{\oplus2}\) gives

\[
\operatorname{Ext}^j(E_C,E_C)=
\begin{cases}
\mathbf C,&j=0,3,\\
0,&j\ne0,3.
\end{cases}
\tag{15}
\]

Thus \(E_C\) is three-spherical. The associated twist is an autoequivalence by [Seidel–Thomas, *Braid group actions on derived categories of coherent sheaves*, arXiv:math/0001043v2, Theorem 1.2](https://arxiv.org/pdf/math/0001043v2). Their equation (1.2) gives its numerical action below. Disjoint curves give mutually orthogonal spherical objects.

Grothendieck–Riemann–Roch gives

\[
\operatorname{ch}(E_C)=(0,0,[C],0).
\tag{16}
\]

Indeed, on \(C\simeq\mathbf P^1\), \(\operatorname{ch}\mathcal O_C(-1)\operatorname{td}(C)=1\). Hence for any \(F\in K_0(Y)\),

\[
\chi(E_C,F)=c_1(F)C.
\tag{17}
\]

Since line bundles realize every integral first Chern class in the divisor lattice, the map

\[
K_{m num}(Y)\longrightarrow\mathbf Z^k,
\qquad F\longmapsto\bigl(\chi(E_{C_i},F)\bigr)_i
\tag{18}
\]

has exactly the same image as \(d\). It follows that

\[
\boxed{
\operatorname{Tor}\operatorname{coker}(18)\simeq T^\vee,
\qquad
\gcd_{F\in K_{m num}(Y)}\chi(E_C,F)=\mu_C.
}
\tag{19}
\]

Here \(\mu_C\) is the local Cartier-degree index, equal to free homology divisibility by [the local-to-global degree argument](conifold-polarization-index.md#local-algebraic-degree-index). The second equality does not require torsion-free source \(H_2\).

An autoequivalence preserves the Euler form and acts invertibly on \(K_{m num}\). Therefore the finite group in (19), including its order, is invariant under every derived autoequivalence carrying one ordered configuration to another. Permuting the objects makes no difference to its isomorphism class.

Consequently, unbounded local indices or saturation orders on one fixed \(Y\) would produce infinitely many orbits of actual nodal spherical configurations under the full derived-autoequivalence group, not merely under \(\operatorname{Aut}(Y)\). Their local Ext algebra (15), and all off-diagonal Ext groups, can remain identical. That local algebra does not determine the numerical embedding measured by (18).

## Why the spherical twist also misses the middle period

On rational even cohomology, the twist acts by

\[
T_{E_C}(v)=v-\chi(E_C,v)\operatorname{ch}(E_C).
\tag{20}
\]

If \([C]=m\gamma_0\) in free integral homology, with \(\gamma_0\) primitive, its only nontrivial term has coefficient \(m^2\):

\[
D\longmapsto D-m^2(D\gamma_0)\operatorname{PD}(\gamma_0)
\tag{21}
\]

where the displayed correction lands in degree four. On the rational third cohomology, the twist acts as the identity. Its correction kernel is supported on \(C\times C\), and has no codimension-three component that could alter \(H^3\); equivalently the Euler contraction in (20) vanishes on odd cohomology.

The degree-two-to-degree-four block in (21) has integral matrix content exactly \(m^2\): the primitive \(\gamma_0\) and its dual degree functional each have coordinate gcd one. On the other hand, \((T_{E_C}-I)^2=0\), so every eigenvalue is one, regardless of \(m\). Its numerical spectral radius alone therefore supplies no index estimate.

Thus an actual spherical functor can record the index in its even integral action while leaving the source's middle period unchanged. This is not an assertion about a family of geometric curves realizing arbitrarily large \(m\), and it does not identify a flop with a smoothing. The nodal smoothing calculation is (8)–(12); the twist here is an autoequivalence of the unchanged source.

## Remaining geometric input

The fixed pure middle period controls the weight-three quotient in (6). The free nodal monodromy controls the metric Gram form on the relation lattice in (12). The required saturation group is instead the finite cokernel in (3), or equivalently the ambient Euler-pairing cokernel in (19).

A successful fixed-source index bound must therefore constrain the actual embeddings of exceptional configurations into the integral divisor or numerical K-theory lattice. For example, finiteness of derived-autoequivalence orbits of the relevant nodal spherical configurations would bound their indices, even if contraction targets themselves were not counted. No such general finiteness theorem is proved here. Likewise, the known bounded-target-polarization argument provides the needed integral control through bounded curve degrees, while the fixed source period alone does not provide that estimate.

The formulas leave open the possibility that compact algebraic geometry imposes an additional relation tying these integral cokernels to period data. They rule out obtaining the bound by forgetting the torsion and then reading only the displayed pure-period or free Picard–Lefschetz invariants.
