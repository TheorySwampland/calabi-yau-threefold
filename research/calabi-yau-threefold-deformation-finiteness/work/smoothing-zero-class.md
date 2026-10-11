# Global gluing of local divisor relations

Date: 2026-10-12. Scope: the divisor-class consequences of zero local Euler charge in a hypothetical projective smoothing of \(Z_r\). The local nonnegativity and zero-charge classification are in [smoothing-chern.md](smoothing-chern.md) and [smoothing-zero-local.md](smoothing-zero-local.md). This note constructs no smoothing of \(Z_r\).

## Result

The relevant global invariant is a sheaf cohomology group of local Cartier relations, not the sum of their dimensions. There is an exact sequence

\[
0\longrightarrow
\operatorname{Pic}(X_\eta)_{\mathbf Q}/\mathbf QH_\eta
\longrightarrow
\Gamma(\mathcal X,\mathscr C_{\mathbf Q})/\operatorname{loc}(V)
\longrightarrow
H^2_{\mathrm{Zar}}(\mathcal X,\mathcal O_{\mathcal X}^{*})\otimes\mathbf Q
\longrightarrow0,
\tag{1}
\]

where \(\mathscr C\) is the local divisor-class sheaf and \(V\) is the forced space of vertical classes. The subsequent [Cartier gluing calculation](smoothing-cartier.md) proves that the last term vanishes for the projective Stanley–Reisner sphere degeneration considered here, without assuming a regular total space. Thus global local-class sections modulo \(\operatorname{loc}(V)\) identify with the extra generic Picard space. Local ranks alone still do not determine those global sections.

An actual primitive Picard-one quintic smoothing demonstrates the issue. Its general central hyperplane section has ten \(E_3\) points, all with zero charge. On the total fourfold, ten singular curves carry local divisor classes, but their triple junctions force all global sections of the vertical local-class sheaf into the four-dimensional vertical space. The precise relation-sheaf group in this example vanishes. The example has \(c_2H=50\), so it does not answer the fixed-value-12 question for \(K_r\).

## Local class sheaf

Work in the normal projective total space \(\mathcal X\) over a complete discrete valuation ring, after the base change in [smoothing-picard.md](smoothing-picard.md#exact-divisor-class-criterion). Let \(K(\mathcal X)\) be its rational function field. On its Zariski site define

\[
\mathscr W=\bigoplus_{\xi\in\mathcal X^{(1)}}i_{\xi*}\mathbf Z,
\qquad
\mathscr P=K(\mathcal X)^*/\mathcal O_{\mathcal X}^*,
\qquad
\mathscr C=\mathscr W/\mathscr P.
\]

These are respectively the sheaf of Weil divisors, the sheaf of Cartier divisors, and the local class sheaf. Normality makes \(\mathscr P\to\mathscr W\) injective. Its quotient has stalk

\[
\mathscr C_x=\operatorname{Cl}(\mathcal O_{\mathcal X,x}).
\]

The rational-function sheaf and the Weil-divisor sheaf are flasque: a Weil divisor on an open set extends by taking its closure. The two short exact sequences

\[
0\to\mathcal O_{\mathcal X}^*\to K(\mathcal X)^*\to\mathscr P\to0,
\qquad
0\to\mathscr P\to\mathscr W\to\mathscr C\to0
\]

therefore give

\[
0\longrightarrow\operatorname{Pic}(\mathcal X)
\longrightarrow\operatorname{Cl}(\mathcal X)
\xrightarrow{\operatorname{loc}}\Gamma(\mathcal X,\mathscr C)
\longrightarrow H^2_{\mathrm{Zar}}(\mathcal X,\mathcal O_{\mathcal X}^*)
\longrightarrow0.
\tag{2}
\]

The last group here is Zariski cohomology; it is not being identified with the torsion étale Brauer group.

Write the reduced central fiber as \(\sum_{i=1}^dD_i\). The earlier divisor-localization calculation gives

\[
V=\left(\bigoplus_i\mathbf Q[D_i]\right)/\mathbf Q\sum_i[D_i]
\cong\mathbf Q^d/\mathbf Q(1,\ldots,1)
\subset\operatorname{Cl}(\mathcal X)_{\mathbf Q},
\]

with \(\operatorname{Cl}(\mathcal X)_{\mathbf Q}/V=\operatorname{Pic}(X_\eta)_{\mathbf Q}\). Also \(\operatorname{Pic}(\mathcal X)_{\mathbf Q}=\mathbf QH\) and \(V\cap\mathbf QH=0\). In particular

\[
\operatorname{loc}|_V\text{ is injective}.
\tag{3}
\]

This fact does not require \(\rho(X_\eta)=1\). Taking the rational version of (2) and quotienting by \(\operatorname{loc}(V)\) proves (1).

## Vertical relation sheaf

The fixed central components define a smaller flasque sheaf

\[
\mathscr W_{\mathrm{vert}}=
\bigoplus_{i=1}^d(i_{D_i})_*\mathbf Q.
\]

Let

\[
\mathscr P_{\mathrm{vert}}
=\ker(\mathscr W_{\mathrm{vert}}\to\mathscr C_{\mathbf Q}),
\qquad
\mathscr C_{\mathrm{vert}}
=\operatorname{im}(\mathscr W_{\mathrm{vert}}\to\mathscr C_{\mathbf Q}).
\]

At a point incident with \(n\) central components, \(\mathscr P_{\mathrm{vert}}\) records the coefficient vectors defining a local \(\mathbf Q\)-Cartier combination. Van Straten's formula identifies its dimension with \(b_1(M)+1\) in the transverse surface smoothing. At a zero-charge point with toric local pair this dimension is three.

Nevertheless its global sections have dimension only one:

\[
\Gamma(\mathcal X,\mathscr P_{\mathrm{vert}})
=\mathbf Q(1,\ldots,1).
\tag{4}
\]

Indeed a global section would make the corresponding vertical divisor globally \(\mathbf Q\)-Cartier. Its class belongs to both \(V\) and \(\operatorname{Pic}(\mathcal X)_{\mathbf Q}\), so vanishes by (3). The unique principal vertical relation is the full central fiber. Quasi-compactness permits clearing all local Cartier denominators by one integer.

Flasqueness of \(\mathscr W_{\mathrm{vert}}\) now gives

\[
\boxed{
\Gamma(\mathcal X,\mathscr C_{\mathrm{vert}})/\operatorname{loc}(V)
\cong H^1(\mathcal X,\mathscr P_{\mathrm{vert}}).
}
\tag{5}
\]

If every rational local class is generated by central components, so that \(\mathscr C_{\mathbf Q}=\mathscr C_{\mathrm{vert}}\), equations (1) and (5) identify the extra generic Picard space with

\[
\ker\!\left[
H^1(\mathcal X,\mathscr P_{\mathrm{vert}})
\longrightarrow
H^2_{\mathrm{Zar}}(\mathcal X,\mathcal O_{\mathcal X}^*)\otimes\mathbf Q
\right].
\tag{6}
\]

By the subsequent [vanishing theorem](smoothing-cartier.md), the target in (6) is zero in this setting. More generally, without assuming \(\mathscr C_{\mathbf Q}=\mathscr C_{\mathrm{vert}}\), equation (5) injects into \(\operatorname{Pic}(X_\eta)_{\mathbf Q}/\mathbf QH_\eta\). A Picard-one smoothing must therefore have \(H^1(\mathscr P_{\mathrm{vert}})=0\).

This is a concrete global compatibility criterion. To use it for \(K_r\), one needs the restriction maps of the actual relation sheaf, including compatibility along curves and at coordinate vertices. Knowing only that many stalks have dimension three does not compute (5) or (6).

## A projective quintic calculation

Consider

\[
\mathcal X:\quad x_0x_1x_2x_3x_4+tF_5=0
\subset\mathbf P^4\times\Delta,
\tag{7}
\]

where \(F_5\) is general. The smooth fiber is a quintic threefold, so integral Lefschetz gives primitive \(H\) and \(\rho=1\). The central fiber has five components \(D_i\), with \(V=\mathbf Q^5/\mathbf Q(1,\ldots,1)\).

The singular locus of the total space consists of ten smooth plane quintic curves

\[
C_{ij}=\{t=x_i=x_j=F_5=0\}.
\]

At a general point of \(C_{ij}\), the analytic equation is \(uv=tw\), with one additional smooth coordinate along the curve. The vertical local-class image has rank one, and a coefficient vector \((a_i)\) maps to \(a_i-a_j\). The local relation is \(D_i+D_j=\operatorname{div}(t)\), while either individual component is non-\(\mathbf Q\)-Cartier at the ordinary node.

For every triple \(i,j,k\), the three curves \(C_{ij},C_{jk},C_{ki}\) meet at five points. The local equation at each such junction is

\[
xyz=tw.
\tag{8}
\]

The three vertical coefficients map to their pairwise differences on the incident curves. The kernel is precisely the diagonal: local Cartierness implies equality of each pair by restriction to the corresponding ordinary-node curve, and the diagonal is principal. Thus the vertical local-class image has rank two, and its three curve values satisfy

\[
b_{ij}+b_{jk}+b_{ki}=0.
\tag{9}
\]

The general polynomial avoids every coordinate fourfold-intersection point, so there are no further singular-curve junctions.

A global section of \(\mathscr C_{\mathrm{vert}}\) consequently assigns one constant \(b_{ij}\) to each of the ten curves. There is no additional section supported only at a junction, since its three generic restrictions detect the local vertical class. Equation (9) holds for every triangle of the complete graph on five labels. Its solutions are exactly

\[
b_{ij}=a_i-a_j,
\qquad (a_i)\in\mathbf Q^5/\mathbf Q(1,\ldots,1).
\]

Conversely these solutions are realized by global vertical divisors. Hence

\[
\Gamma(\mathcal X,\mathscr C_{\mathrm{vert}})=\operatorname{loc}(V),
\qquad
H^1(\mathcal X,\mathscr P_{\mathrm{vert}})=0.
\tag{10}
\]

This computation concerns the vertical image sheaf, and does not require assuming that arbitrary local divisor classes are vertically generated.

For comparison with the Euler budget, choose a general relative hyperplane. Its central section is five planes with ten triple points of type \(E_3\). All ten avoid \(F_5=0\), so their local smoothing is \(xyz=t\cdot\mathrm{unit}\) and has Euler characteristic zero. The hyperplane also cuts each \(C_{ij}\) in five distinct ordinary-node points, away from the junctions (8). At each such point the local surface smoothing is \(uv=tw\), whose nearby fiber is contractible and has Euler characteristic one. There are fifty such points, giving \(c_2H=50\).

Thus even a primitive Picard-one smoothing can have zero charge at every combinatorial \(E_n\) point, while its global divisor relations are controlled by compatibility elsewhere on the double locus. The generic local class ranks cannot be added independently: the ten curve values in (7) reduce to four global parameters through their junction relations.

## A block divisor at a toric point

There is also a useful local check on the proposed connected-sum block classes. In a toric three-dimensional smoothing germ with reduced full boundary, write its primitive boundary rays as

\[
(p_1,1),\ldots,(p_n,1),
\]

where the \(p_i\) are the vertices of a convex polygon. A rational boundary coefficient vector is locally \(\mathbf Q\)-Cartier precisely when its values are the restriction of an affine function on this polygon.

If \(n\ge5\), no nonconstant coefficient vector with only the values zero and one can be such an affine function. Otherwise all vertices would lie on two parallel level lines, each containing at most two vertices of a convex polygon. This permits at most four vertices.

Consequently, a divisor that is the sum of the components on one side of a connected-sum neck remains non-\(\mathbf Q\)-Cartier at every zero-charge \(E_n\) point, \(n\ge5\), incident with both sides. Local zero charge therefore does not make this block divisor a global line bundle. This observation is compatible with the large forced vertical class space, rather than producing extra generic Picard classes.

## Remaining constraint

Equations (5)–(6) locate the missing global information. One must construct the actual local relation sheaf for a hypothetical \(K_r\) smoothing and show that its restriction maps cannot simultaneously realize the zero-charge toric models outside the fixed budget. The quintic calculation rules out inferring such an obstruction merely by adding local class ranks or counting local principal functions. It neither supplies compatible data for \(K_r\) nor excludes a further constraint specific to its cyclic summands and \(c_2H=12\).
