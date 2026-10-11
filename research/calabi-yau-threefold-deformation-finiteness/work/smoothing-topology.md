# Topology of a hypothetical Stanley–Reisner smoothing

Date: 2026-10-12. Scope: the schemes \(Z_r=\operatorname{Proj}\mathbf C[K_r]\) with the lexicographic connected-sum labeling of [section-ring-calculation.py](section-ring-calculation.py). This note constructs no smoothing of \(Z_r\). Put

\[
v=f_0(K_r)=36+7r,\qquad d=f_3(K_r)=210+42r.
\]

## Result

Any projective smoothing to a smooth strict Calabi–Yau threefold \(X\) has the following necessary properties.

* Its degeneration on \(H^3\) has maximal unipotent monodromy: after a finite base change, \(N=\log T\) satisfies \(\operatorname{rank}N^3=1\) and \(\operatorname{rank}N^2=2\). In particular \(h^{2,1}(X)\geq1\), so no rigid Calabi–Yau threefold smooths \(Z_r\).
* The vanishing-cycle group in degree two has dimension exactly \(\rho(X)-1\). Thus \(\rho=1\) is equivalent to its vanishing. This strengthens the boundary-map formulation in [smoothing-picard.md](smoothing-picard.md#topological-form-of-the-gap), but does not prove that vanishing.
* Every first-order global deformation has zero smoothing parameter at the generic point of the double surface \(\mathbf P^2_{012}\). Every actual one-parameter smoothing therefore has transversal total-space equation \(uv=t^m\), with \(m\geq2\), at that generic point. Its total space is nonterminal and has a singular locus of dimension at least two.
* An unweighted Zappatic line inequality cannot promote this last fact to nonsmoothability. An explicit regular unimodular cube triangulation has a triangle with edge valences \((6,5,7)\), and nevertheless its Stanley–Reisner threefold smooths projectively to a tetraquadric. The exact certificate is recorded in [smoothing-zappatic.md](smoothing-zappatic.md).

Together with the previously established very-ampleness and \(c_2(X)\cdot H=12\), the Hodge bound is

\[
1\leq h^{2,1}(X)\leq\rho(X)+35.
\]

For \(\rho=1\), this leaves \(1\leq h^{2,1}\leq36\). None of these conditions currently bounds \(r\) or establishes smoothability.

## Central cohomology

The calculation applies first to any triangulated 3-sphere \(K\), with \(v\) vertices and \(d\) tetrahedra. The incidence identity and Euler relation give

\[
f_2=2d,\qquad f_1=v+d.
\]

Cover \(Z=\operatorname{Proj}\mathbf C[K]\) by its coordinate \(\mathbf P^3\) components. The exact augmented complex of constant sheaves of their intersections gives

\[
E_1^{p,q}=\bigoplus_{F_0<\cdots<F_p}
H^q\bigl(\mathbf P^{|F_0\cap\cdots\cap F_p|-1},\mathbf Q\bigr)
\Longrightarrow H^{p+q}(Z,\mathbf Q),
\]

omitting empty intersections. The \(q=2j\) row is the nerve cochain complex of collections of facets whose common face has dimension at least \(j\), tensored with \(\mathbf Q(-j)\). A second nerve argument identifies it with the order complex of the face poset \(K_{\geq j}\). This order complex deformation retracts \(|K|\setminus|K^{(j-1)}|\), with the empty skeleton understood when \(j=0\).

For \(j=0\) the space is \(S^3\). For \(j=1\), it is \(S^3\) minus \(v\) points, with reduced cohomology \(\mathbf Q^{v-1}\) in degree two. For \(j=2\), Alexander duality for the connected graph \(K^{(1)}\subset S^3\) gives reduced cohomology \(\mathbf Q^{f_1-v+1}=\mathbf Q^{d+1}\) in degree one. For \(j=3\), the nerve is the discrete set of \(d\) facets. Each \(E_2^{p,2j}\) is pure of weight \(2j\), and every later differential has source and target of different weights. Hence the spectral sequence degenerates at \(E_2\).

The resulting table specifies the weight-graded pieces; it does not assert a canonical splitting of mixed Hodge structures.

| Degree \(k\) | \(b_k(Z)\) | Nonzero \(\operatorname{Gr}^W H^k(Z,\mathbf Q)\) |
| --- | ---: | --- |
| 0 | 1 | \(\operatorname{Gr}^W_0=\mathbf Q\) |
| 1 | 0 | None |
| 2 | 1 | \(\operatorname{Gr}^W_2=\mathbf Q(-1)\) |
| 3 | 1 | \(\operatorname{Gr}^W_0=\mathbf Q\) |
| 4 | \(v\) | \(\operatorname{Gr}^W_2=\mathbf Q(-1)^{v-1}\), \(\operatorname{Gr}^W_4=\mathbf Q(-2)\) |
| 5 | \(d+1\) | \(\operatorname{Gr}^W_4=\mathbf Q(-2)^{d+1}\) |
| 6 | \(d\) | \(\operatorname{Gr}^W_6=\mathbf Q(-3)^d\) |

In particular \(e(Z)=v\). The integral statements \(H^2(Z,\mathbf Z)=\operatorname{Pic}(Z)=\mathbf Z[H]\) and \(H^3(Z,\mathbf Z)=\mathbf Z\) are proved in [smoothing-picard.md](smoothing-picard.md#central-topology).

## Specialization and monodromy

Let \(f:\mathcal X\to\Delta\) be a projective smoothing with central fiber \(Z_r\). Smoothness of its total space is not assumed. The central scheme is Cohen–Macaulay, seminormal, and nodal in codimension one. Its normalization is a disjoint union of \(\mathbf P^3\)'s; the conductor on each component is the union of its four coordinate planes. Those normalization pairs are log canonical, and \(\omega_{Z_r}\cong\mathcal O_{Z_r}\). Thus \(Z_r\) is semi-log-canonical. The Cohen–Macaulay semi-log-canonical case is Du Bois by [Kovács–Schwede–Smith, Theorem 4.16](https://sites.math.washington.edu/~kovacs/current/papers/Kovacs_Schwede_Smith__The_canonical_sheaf_of_Du_Bois_singularities.pdf).

[Steenbrink, *Cohomologically insignificant degenerations*, Theorem 2, printed p. 317](https://www.numdam.org/item/CM_1980__42_3_315_0.pdf), consequently gives an isomorphism

\[
\operatorname{Gr}_F^0\operatorname{sp}:
\operatorname{Gr}_F^0H^k(Z_r,\mathbf C)
\xrightarrow{\sim}
\operatorname{Gr}_F^0H^k_{\mathrm{lim}}(X,\mathbf C).
\tag{1}
\]

The cited theorem explicitly permits a singular total space. After a finite base change killing the semisimple part of monodromy, the central fiber remains \(Z_r\), so (1) still applies. Write \(N=\log T\) on the resulting unipotent limit cohomology.

Since \(H^3(Z_r,\mathbf Q)=\mathbf Q(0)\), strictness for both filtrations in (1) gives

\[
W_0H^3_{\mathrm{lim}}\cong\mathbf Q(0),
\qquad
h^{0,q}_{\mathrm{lim}}=0\quad(q>0),
\tag{2}
\]

and specialization embeds \(H^3(Z_r,\mathbf Q)\) as that weight-zero subspace. The polarized monodromy-weight identities

\[
N^j:\operatorname{Gr}_{3+j}^W H^3_{\mathrm{lim}}
\xrightarrow{\sim}
\operatorname{Gr}_{3-j}^W H^3_{\mathrm{lim}}(-j)
\]

then force \(N^3\neq0\). More precisely, (2), complex conjugation, and these identities leave only the following nonzero limit Hodge numbers, for integers \(m\geq1\), \(b\geq0\):

\[
h^{0,0}_{\mathrm{lim}}=h^{3,3}_{\mathrm{lim}}=1,
\qquad
h^{1,1}_{\mathrm{lim}}=h^{2,2}_{\mathrm{lim}}=m,
\qquad
h^{1,2}_{\mathrm{lim}}=h^{2,1}_{\mathrm{lim}}=b.
\tag{3}
\]

Here \(h^{p,q}_{\mathrm{lim}}\) means the Hodge number of \(\operatorname{Gr}_{p+q}^W\), so it need not equal the smooth-fiber Hodge number. Preservation of the Hodge-filtration dimensions gives

\[
h^{2,1}(X)=m+b\geq1.
\]

The nilpotent Jordan form is

\[
N\sim J_4\oplus J_2^{\oplus(m-1)}\oplus J_1^{\oplus2b},
\tag{4}
\]

where \(J_s\) denotes a nilpotent block of size \(s\). Thus \(\operatorname{rank}N^3=1\), \(\operatorname{rank}N^2=2\), and \(\operatorname{rank}N=m+2\). These conclusions use only the triangulated-sphere central fiber and strict Calabi–Yau general fiber; the low Chern degree is not needed.

## Vanishing cycle

Write \(V^k=\mathbb H^k(Z_r,R\phi_f\mathbf Q)\), using the unshifted vanishing-cycle convention. Let \(h=h^{2,1}(X)\) and \(\rho=h^{1,1}(X)\). Monodromy on \(H^2(X,\mathbf Q)\) is finite: it fixes the ample class and preserves the negative definite integral lattice orthogonal to it for the form \((a,b)\mapsto\int_XabH\). After a further finite base change it is trivial. The limit structures on \(H^2\) and \(H^4\) are consequently pure of weights two and four.

Specialization has rank one in degrees two, three, four, and six. Degree two follows from the ample class. Degree three was proved in (2). For degree four, the weight-two part of central cohomology maps to zero, whereas \(c_1(H)^2\) specializes nontrivially; this accounts for its unique weight-four class. Degree six follows from the nonzero specialization of \(c_1(H)^3\). Thus the nearby/vanishing-cycle exact sequence gives

| \(k\) | \(\dim V^k\) |
| --- | ---: |
| 0, 1 | 0 |
| 2 | \(\rho-1\) |
| 3 | \(2h+v\) |
| 4 | \(d+\rho\) |
| 5 | \(d-1\) |
| 6 | 0 |

In degree two the stronger exact sequence is

\[
0\longrightarrow\mathbf Q\,c_1(H)
\longrightarrow H^2_{\mathrm{lim}}(X,\mathbf Q)
\longrightarrow V^2\longrightarrow0.
\tag{5}
\]

The boundary \(V^2\to H^3(Z_r,\mathbf Q)\) vanishes because the next specialization map is injective. Hence \(\rho(X)=1\) if and only if \(V^2=0\). This does not identify the group from central combinatorics alone.

For clarity about the growing central topology, (3) also gives

\[
\dim\operatorname{Gr}_2^W V^3=m+v-1,
\quad
h^{1,2}(\operatorname{Gr}_3^W V^3)
=h^{2,1}(\operatorname{Gr}_3^W V^3)=b,
\quad
\dim\operatorname{Gr}_4^W V^3=m,
\quad
\dim\operatorname{Gr}_6^W V^3=1.
\]

The \(v-1\) new weight-two dimensions come from the kernel in central \(H^4\). Their growth therefore need not force growth of \(h^{2,1}(X)\). Euler characteristics give the consistency identity

\[
\sum_k(-1)^k\dim V^k
=2\rho-2h-v=e(X)-e(Z_r).
\]

The already recorded [Kanazawa very-ample inequality](section-ring.md), \(e(X)+6c_2(X)\cdot H>0\) when \(c_2(X)\cdot H>0\), yields \(h\leq\rho+35\) here. The independent [finite-fundamental-group result](quotient-polarization.md) still applies. No further Hodge or degree bound follows from the present calculation.

## Forced thickness on one double surface

The triangle \(\tau=\{0,1,2\}\) survives every lexicographic connected sum. Its three edges have valences

\[
\operatorname{val}(01)=34+7r,
\qquad\operatorname{val}(02)=6+r,
\qquad\operatorname{val}(12)=34+7r.
\tag{6}
\]

Indeed the initial \(C_{12}\) has valences \((10,3,10)\) on these edges. Gluing a \(C_{12}\) along the lexicographically first facet adds \((8,1,8)\), since each input loses the one glued facet. A \(C_{11}\) adds \((7,1,7)\). The three initial gluings and then the \(r\) additional gluings give (6). At each step the first facet contains \(012\), and its replacement keeps that triangle.

Write \(D=\mathbf P^2_\tau\) for the double surface. At a general point of any of its three coordinate lines, the transverse surface singularity is the cone over a polygon \(E_n\), with \(n\) equal to the corresponding edge valence in (6). Equivalently, a general hyperplane section cuts \(D\) to a double line \(\gamma\) with those three polygon-cone points.

For a polygon \(E_n\) with \(n\geq5\), its affine cone has no cotangent class of degree \(-2\) or smaller. This is the empty-\(\mathcal B(E_n)\) case of [Altmann–Christophersen, Definition 4.4, Theorem 4.6, and Proposition 4.7](https://arxiv.org/html/0901.2502), as used in [section-ring-local.md](section-ring-local.md#cotangent-criterion). On a chosen double ray with coordinate \(z\), the localized node equation has a first-order smoothing coefficient divisible by \(z\). To see the degree relation, the node relation has degree two; a coefficient \(z^k\) has cotangent degree \(k-2\), so the excluded degrees are exactly \(k\leq0\). Terms on the other rays do not change this localized conclusion.

Away from the three coordinate lines, the first-order node coefficient on \(D\) is a section of

\[
N_{D/\mathbf P^3}\otimes N_{D/\mathbf P^3}
\cong\mathcal O_D(2).
\]

The preceding local calculation forces it to extend with a zero along each of the three coordinate lines. Since \(D\) is smooth, extension across the remaining codimension-two subset then makes it a global section of \(\mathcal O_D(2)(-3)=\mathcal O_D(-1)\). This space of sections is zero. Consequently every global first-order deformation of \(Z_r\) has zero generic smoothing coefficient on \(D\). On a general hyperplane section this is the equivalent calculation \(H^0(\gamma,\mathcal O_\gamma(2)(-3\text{ points}))=0\).

Now suppose an actual one-parameter smoothing exists, and put \(F=\mathbf C(\mathbf P^2_\tau)\). The completed transversal central local ring is \(F[[u,v]]/(uv)\). A flat one-parameter deformation of a node has the formal form

\[
F[[u,v,t]]/(uv-a(t)).
\]

The first-order result gives \(a(t)\in t^2F[[t]]\); smoothness of the generic fiber gives \(a(t)\neq0\). Absorbing its unit into one coordinate gives \(uv=t^m\), \(m\geq2\). Hence the four-dimensional total space has transversal \(A_{m-1}\) singularities along the generic point of this double surface. Their crepant exceptional divisors have discrepancy zero. The total space is therefore nonterminal, and its singular locus contains a dense open subset of \(\mathbf P^2_\tau\).

This is an obstruction to a smooth or terminal total space with this unchanged central fiber. It is not an obstruction to a projective smoothing with a singular total space.

## Scope of the Zappatic inequality

For a good planar Zappatic degeneration, Calabri–Ciliberto–Flamini–Miranda derive a triple-point formula and a line inequality. Their definition of a good degeneration imposes conditions on the total space and its resolution, beyond flatness and the list of central singularities. The [2017 corrigendum](https://annals.math.princeton.edu/wp-content/uploads/annals-v186-n1-p08-p.pdf) also adds a correction for certain \(E_4\) points. With all three points on \(\gamma\) of type \(E_n\), \(n\geq5\), those formulas would force \(2-3\geq0\), a contradiction, **provided the good-degeneration hypotheses hold**.

Arbitrary projective smoothings do not satisfy those hypotheses automatically. Resolving singular double curves changes the central configuration, and higher-order node coefficients need not inherit the first-order endpoint vanishing used above. The [explicit cube counterexample](smoothing-zappatic.md) makes this failure concrete within Stanley–Reisner Calabi–Yau degenerations: its smoothable central scheme contains a double plane whose general hyperplane double line has singularities \(E_6,E_5,E_7\). The certified toric smoothing has transverse equation \(xy=t^{19965}\) there. Thus no version of that same unweighted inequality valid for every projective smoothing can exclude \(Z_r\).

The remaining issue is the nonlinear global deformation problem. The generic thickness constraint and the monodromy calculation survive; neither provides the missing all-order obstruction or a smoothing construction.
