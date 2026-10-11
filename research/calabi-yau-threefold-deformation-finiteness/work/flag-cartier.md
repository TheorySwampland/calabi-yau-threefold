# Cartier cancellation on the repeated flag tube

Date: 2026-10-12. Scope: the repeated edge-subdivision tube in [low-chern-ring.md](low-chern-ring.md). The explicit toric degeneration used below is the one constructed in [flag-affine.md](flag-affine.md). This note computes its actual vertical local-class sheaf and its restriction maps. It does not construct a smoothing of the complete flag sphere.

## Result

The repeated subdivision replaces an edge by a path while keeping its six-cycle link fixed. Let \(T_L=P_L^{\mathrm{path}}*C_6\), where the path has \(L\ge1\) edges. There is an actual normal projective toric degeneration \(\mathcal Y_L\) whose central fiber is \(\operatorname{Proj}\mathbf C[T_L]\), a union of \(6L\) projective three-spaces. Its vertical relation sheaf satisfies

\[
\boxed{H^1(\mathcal Y_L,\mathscr P_{\mathrm{vert}})=0}
\qquad\text{for every }L.
\tag{1}
\]

More precisely, every global section of the vertical local-class sheaf is the localization of a global vertical divisor, and

\[
\Gamma(\mathcal Y_L,\mathscr C_{\mathrm{vert}})
\cong\mathbf Q^{6L}/\mathbf Q(1,\ldots,1).
\tag{2}
\]

The open tube obtained by removing the horizontal toric boundary also has \(H^1(\mathscr P_{\mathrm{vert}})=0\). Its transverse polygon-cone germs have zero charge, and its generic fiber is a three-dimensional torus.

This is an exact cancellation example for an arbitrarily long tube. The full generic projective toric fiber is normal and singular, and is not a Calabi–Yau threefold. Thus (1) excludes an obstruction based solely on the length and local zero charge of this tube. It does not exclude an obstruction involving its attachment to the rest of the flag sphere.

## Toric model

Use the smooth reflexive hexagon with cyclic vertices

\[
v_0=(1,0),\quad v_1=(1,1),\quad v_2=(0,1),\quad
v_3=(-1,0),\quad v_4=(-1,-1),\quad v_5=(0,-1).
\]

Let \(u_i\in\mathbf Z^2\) be the primitive outward normal to the edge \(v_iv_{i+1}\), normalized by

\[
\langle u_i,v_i\rangle=\langle u_i,v_{i+1}\rangle=1.
\]

Indices \(i\) are read modulo six. Put

\[
q_i=(v_i,0),\qquad p_j=(0,0,j),\qquad0\le j\le L,
\]

and let \(Q_L=\operatorname{conv}(q_0,\ldots,q_5,p_L)\). Its triangulation has maximal cells

\[
\sigma_{j,i}=\operatorname{conv}(p_j,p_{j+1},q_i,q_{i+1}),
\qquad0\le j<L.
\tag{3}
\]

The integral heights \(h(p_j)=j^2\), \(h(q_i)=1\) give a regular unimodular triangulation; the strict bend calculations and resulting toric family are recorded in [flag-affine.md](flag-affine.md). Write

\[
s_j=j(j+1)+1.
\]

On \(\sigma_{j,i}\), the affine height function is

\[
h_{j,i}(x,z)=s_j\langle u_i,x\rangle+(2j+1)z-j(j+1).
\tag{4}
\]

In the lattice of one-parameter subgroups of the four-dimensional total space, the vertical ray corresponding to the component \(D_{j,i}\) is consequently

\[
n_{j,i}=(-s_ju_i,-(2j+1),1).
\tag{5}
\]

Its last coordinate is one, so the central fiber is reduced. The horizontal rays are

\[
b=(0,0,1,0),\qquad h_i=(-Lu_i,-1,0).
\tag{6}
\]

They correspond to the bottom facet and the six lateral facets of \(Q_L\). The parameter is the toric character with valuation one on (5) and zero on (6).

The proper family may be restricted to a neighborhood of its central fiber or completed over \(\mathbf C[[t]]\); the following toric restriction maps are the same. In the formulas below the coefficient of \(D_{j,i}\) is denoted \(a_{j,i}\), and \(a_j=(a_{j,i})_{i=0}^5\).

## Local restriction map

For a toric chart with cone \(\sigma\), a rational invariant divisor is Cartier precisely when its ray coefficients are the values of one rational linear functional on \(\sigma\). For a vertical divisor, that functional must vanish on every horizontal ray in the chart. The local vertical class is the coefficient vector modulo this space of Cartier relations. Passing to an incident stratum deletes the coefficients of the components not meeting that stratum. Thus these are actual local divisor-class maps of \(\mathcal Y_L\).

Set

\[
\mathcal A=
\{(\langle A,u_i\rangle+c)_{i=0}^5:
A\in\mathbf Q^2,\ c\in\mathbf Q\}
\subset\mathbf Q^6,
\qquad
\Delta_i a=a_i-a_{i-1}.
\tag{7}
\]

The nonzero vertical class groups along the coordinate lines have the following descriptions.

| Coordinate line | Vertical local class |
| --- | --- |
| Core \(p_jp_{j+1}\), \(0\le j<L\) | \(c_j=[a_j]\in\mathbf Q^6/\mathcal A\) |
| Interior spoke \(p_jq_i\), \(1\le j<L\) | \(\beta_{j,i}=s_j\Delta_i a_{j-1}-s_{j-1}\Delta_i a_j\in\mathbf Q\) |
| Top spoke \(p_Lq_i\) | \(\delta_i=\Delta_i a_{L-1}\in\mathbf Q\) |
| Ring \(q_iq_{i+1}\) | \(r_i=[(a_{j,i})_{j=0}^{L-1}]\in\mathbf Q^L/\mathbf Q(1,\ldots,1)\) |

The bottom spokes \(p_0q_i\) have zero rational vertical class group. Along a generic double plane the two vertical rays are independent, so its rational vertical class group also vanishes.

For example, the interior-spoke formula follows directly from the unique relation between its four vertical rays:

\[
s_j(n_{j-1,i}-n_{j-1,i-1})
-s_{j-1}(n_{j,i}-n_{j,i-1})=0.
\tag{8}
\]

Along a ring line, the cone contains \(b,h_i\) and every \(n_{j,i}\). A functional vanishing on \(b,h_i\) has equal value on all those vertical rays, giving the stated quotient by constants. Along a top spoke it must vanish on \(h_{i-1},h_i\); its values on the two vertical rays are equal. Along a bottom spoke, vanishing on \(b\) still permits arbitrary values on its two vertical rays.

The junction maps are equally explicit.

* At an interior core vertex \(p_j\), \(1\le j<L\), the incident coefficient space is \(\mathbf Q^6\oplus\mathbf Q^6\). Its Cartier subspace is

    \[
    \mathcal A_j=
    \left\{
    \bigl((s_{j-1}\langle A,u_i\rangle+c_-)_{i},
    (s_j\langle A,u_i\rangle+c_+)_{i}\bigr):
    A\in\mathbf Q^2,\ c_-,c_+\in\mathbf Q
    \right\}.
    \tag{9}
    \]

    The restrictions to its two core lines are the row quotients in (7); those to its six spokes are the six expressions in (8).

* At \(p_0\), the class group is \(\mathbf Q^6/\mathcal A\), and restriction to the first core line is an isomorphism.

* At \(p_L\), the horizontal rays \(h_i\) span all three spatial directions. The Cartier vertical coefficients are therefore constant, giving \(\mathbf Q^6/\mathbf Q\mathbf1\). Restriction to the last core line takes the quotient modulo \(\mathcal A\); restriction to a top spoke takes a consecutive difference.

* At \(q_i\), the incident vertical components form the two columns \((a_{j,i-1})_j\), \((a_{j,i})_j\). The three horizontal rays \(b,h_{i-1},h_i\) span the spatial directions, so the local vertical class group is \(\mathbf Q^{2L}/\mathbf Q\mathbf1\). Its restrictions to the two ring lines are the two column classes modulo constants. Its restriction to the top spoke is the difference of the two last entries.

These descriptions include the junction constraints; no addition of stalk dimensions is used below.

## Global lifting

Let \(\gamma\) be a global section of \(\mathscr C_{\mathrm{vert}}\). Its restriction to the top vertex is a class

\[
d\in\mathbf Q^6/\mathbf Q\mathbf1,
\]

and its restriction to each ring line is a class \(r_i\in\mathbf Q^L/\mathbf Q\mathbf1\). Choose a representative \((d_i)\) of \(d\). For each \(i\), choose the unique representative of \(r_i\) whose last entry is \(d_i\). These six column vectors form a single global array \((a_{j,i})\). Let \(\gamma_a\) be the local class section of the resulting vertical divisor.

By construction \(\gamma_a\) and \(\gamma\) agree at the top vertex and on all ring lines. At a ring vertex \(q_i\), the map

\[
\mathbf Q^{2L}/\mathbf Q\mathbf1
\longrightarrow
(\mathbf Q^L/\mathbf Q\mathbf1)^2\oplus\mathbf Q
\tag{10}
\]

given by the two ring restrictions and the top-spoke restriction is injective. In fact, if both columns are constant and their last entries have equal value, the whole vector is constant. The two sections therefore agree at every \(q_i\), and hence on every interior spoke.

They agree on the last core line because they agree at \(p_L\). Now descend inductively through \(p_{L-1},\ldots,p_1\). The class at \(p_j\) is detected by its restriction to the upper core line and its six spoke restrictions. To prove this, suppose a representative \((a_-,a_+)\) has zero upper-core class and zero spoke classes. Write

\[
a_{+,i}=s_j\langle A,u_i\rangle+c_+.
\]

The spoke equations then give

\[
\Delta_i a_-=s_{j-1}\langle A,u_i-u_{i-1}\rangle,
\]

so \(a_{-,i}=s_{j-1}\langle A,u_i\rangle+c_-\). The pair belongs to (9), proving the claimed detection. Consequently agreement on the upper core and the spokes forces agreement at \(p_j\), and then on the next lower core. Finally, agreement at \(p_0\) follows from the isomorphism with the first core class group.

These line and vertex strata detect the entire vertical class sheaf: elsewhere its rational stalk vanishes, or it is the same toric local class group along an irreducible orbit. There is no extra section supported only at a vertex, by the detection statements just proved. Thus

\[
\gamma=\gamma_a.
\]

Every global local-class section has been lifted to a global vertical coefficient array. The array has zero local class everywhere precisely when it is constant: its ring restrictions first make each column constant, and its top-vertex restriction then identifies all six constants. Therefore

\[
0\longrightarrow\mathbf Q\mathbf1
\longrightarrow\mathbf Q^{6L}
\longrightarrow\Gamma(\mathcal Y_L,\mathscr C_{\mathrm{vert}})
\longrightarrow0.
\tag{11}
\]

The vertical Weil coefficient sheaf is a finite direct sum of constant sheaves on irreducible component closures, pushed forward to the total space. It is flasque on the Zariski site. The defining exact sequence

\[
0\to\mathscr P_{\mathrm{vert}}
\to\mathscr W_{\mathrm{vert}}
\to\mathscr C_{\mathrm{vert}}\to0
\]

together with the surjectivity in (11) proves (1).

## Interior cancellation

Remove the horizontal toric divisors and call the resulting open total space \(\mathcal U_L\). The central coordinate vertices \(p_0,p_L,q_i\) and the boundary lines disappear. The remaining nonzero class data are the core classes \(c_j\), the interior-spoke classes \(\beta_{j,i}\), and their junctions at \(p_j\).

They can be lifted by induction along the path. Start with any coefficient vector representing \(c_0\). At \(p_j\), choose a representative of its given junction class. Its lower row differs from the already chosen \(a_{j-1}\) by an element of \(\mathcal A\). A Cartier vector in (9) can remove that difference, because its lower row ranges over all of \(\mathcal A\). Its adjusted upper row defines \(a_j\). This continues through the whole tube and realizes all prescribed local classes.

The kernel consists exactly of arrays

\[
a_{j,i}=s_j\langle A,u_i\rangle+c_j,
\qquad A\in\mathbf Q^2,\quad c_j\in\mathbf Q.
\tag{12}
\]

It has dimension \(L+2\), but the same induction proves surjectivity. Hence

\[
H^1(\mathcal U_L,\mathscr P_{\mathrm{vert}})=0,
\qquad
\dim\Gamma(\mathcal U_L,\mathscr C_{\mathrm{vert}})=5L-2.
\tag{13}
\]

The dimension statement is a consequence of the explicit lifting, not an independent rank estimate. The increasing number of local parameters is completely accounted for by vertical divisor coefficients and the junction relations.

## Application limit

The full flag sphere has a complement attached to the tube, while the example above closes it with the horizontal boundary of a projective toric pyramid. These are different global geometries. The singular generic toric fiber in this example supplies no projective Calabi–Yau smoothing and no answer to whether the flag sphere can smooth with Picard number one.

The [Cartier vanishing theorem](smoothing-cartier.md) remains applicable to a hypothetical smoothing of the full sphere: a nonzero \(H^1(\mathscr P_{\mathrm{vert}})\) would force extra Picard rank. The computation here shows that neither arbitrarily many zero-charge six-cycle core lines nor the repeated interior junction pattern forces that nonzero group. Any successful obstruction along this route must use constraints on the actual attachment maps at the tube boundary, or other data specific to a global Calabi–Yau smoothing.
