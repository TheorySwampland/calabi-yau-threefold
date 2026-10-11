# A smoothable counterexample to the unrestricted multiple-point inequality

Date: 2026-10-12. The corrected Calabri–Ciliberto–Flamini–Miranda inequality for a good Zappatic degeneration does **not** extend to an arbitrary projective smoothing of the same kind of central surface. The counterexample below is a hyperplane section of a smoothable Stanley–Reisner Calabi–Yau threefold. It also disproves the claim that Hilbert smoothability permits choosing a smoothing arc whose total space is generically smooth along every double curve.

This result does not construct a smoothing of the candidate family \(K_r\) in [section-ring.md](section-ring.md). It eliminates a proposed obstruction to such a smoothing.

## Statement

There is a regular unimodular star triangulation of \([-1,1]^4\), with boundary complex \(K\), such that:

* \(Z=\operatorname{Proj}\mathbf C[K]\) admits a projective smoothing to a smooth anticanonical hypersurface of \((\mathbf P^1)^4\).
* A general hyperplane section \(S_0\) of \(Z\) is a planar Zappatic surface and admits a projective smoothing.
* One double line \(\gamma\subset S_0\) contains exactly three multiple points, of types \(E_6,E_5,E_7\). Consequently its numerical expression in the corrected multiple-point inequality is \(2-3=-1\).
* Every one-parameter smoothing of this \(S_0\) has total space singular at the generic point of \(\gamma\). Its transverse smoothing parameter has order at least two.

Thus the failure is not an artifact of applying a ramified base change to an otherwise good smoothing.

## Exact triangulation

Let \(A=\{-1,0,1\}^4\), with origin \(o\), and order the 80 nonzero points lexicographically. The full list of boundary tetrahedra and integer perturbations \(\eta_p\) is retained in [the exact data](smoothing-zappatic-data.json). Use the integral lifting

\[
w(o)=-10^6,\qquad
w(p)=10^4\lVert p\rVert^2+\eta_p\quad(p\ne o).
\]

For a listed tetrahedron \(\sigma=\{v_1,v_2,v_3,v_4\}\), let \(V_\sigma\) have rows \(v_i\). The support of the corresponding star simplex is

\[
\ell_\sigma(x)=-10^6+\langle a_\sigma,x\rangle,
\qquad
V_\sigma a_\sigma=
\bigl(w(v_i)+10^6\bigr)_{i=1}^4.
\]

The [integer certificate](smoothing-zappatic-certificate.py) verifies \(\det V_\sigma\in\{-1,1\}\), equality at \(o,v_1,\ldots,v_4\), and

\[
w(p)-\ell_\sigma(p)>0
\quad\text{for every other }p\in A.
\]

There are 384 distinct star simplices and 29,184 strict inequalities, whose minimum gap is one. The simplices have disjoint interiors because they are distinct lower facets. Their total normalized volume is \(384=4!\operatorname{vol}([-1,1]^4)\), so they fill the cube. Each boundary tetrahedron lies on a boundary facet of the cube. Consequently their radial boundary complex \(K\) is a triangulated 3-sphere, and the star triangulation is regular and unimodular. The floating-point convex-hull search only located the data; none of these assertions depends on its numerical output being trusted.

The face vector is

\[
f(K)=(80,464,768,384).
\]

The exact data contain 177 triangles all three of whose edges have valence at least five. One witness is

\[
u=(-1,-1,0,-1),\qquad
v=(-1,0,0,-1),\qquad
z=(-1,0,0,0),
\]

with

\[
\nu(uv)=6,\qquad \nu(uz)=5,\qquad \nu(vz)=7.
\]

Here \(\nu(e)\) is the number of tetrahedra containing \(e\); equivalently, it is the length of its polygonal link.

## Projective smoothing

The polytope \([-1,1]^4\) defines \(V=(\mathbf P^1)^4\) in its anticanonical embedding by \(\mathcal O_V(2,2,2,2)\). A regular unimodular triangulation gives a squarefree initial toric ideal whose Stanley–Reisner complex is that triangulation; see [Sturmfels, *Gröbner Bases and Convex Polytopes*, Theorem 8.3 and Corollary 8.9, printed pp. 65 and 69](https://math.berkeley.edu/~bernd/GBCP.pdf).

Weight homogenization gives a flat projective family with general fiber \(V\) and central homogeneous ring

\[
\mathbf C[o*K]=\mathbf C[K][x_o].
\]

Cut by \(x_o+t\ell\), where \(\ell\) is a general linear form. The quotient is flat near \(t=0\), since \(x_o\) is a nonzerodivisor in the central ring. The central fiber is exactly \(Z\). At \(t=1\), a general \(\ell\) gives a smooth hyperplane section of \(V\) by Bertini; smoothness is open, so the geometric generic fiber and all sufficiently nearby nonzero fibers are smooth. They are anticanonical \((2,2,2,2)\) hypersurfaces. This is the same construction as the [Picard counterexample](smoothing-picard.md), using a different certified boundary triangulation.

A second general relative hyperplane gives a flat surface family \(S\to\Delta\) with smooth general fiber. Choose it to avoid every coordinate vertex of \(Z\). The central fiber \(S_0\) is a union of planes, one for each tetrahedron. Each triangular face \(\tau\) gives a double line

\[
\gamma_\tau=H\cap\mathbf P^2_\tau.
\]

The three edges of \(\tau\) give three distinct points on this line. At the point corresponding to \(e\subset\tau\), the surface is analytically the cone over \(E_{\nu(e)}\): the threefold has transverse polygon link along the coordinate line \(\mathbf P^1_e\), and the chosen hyperplane is transverse to that line. No other multiple point lies on \(\gamma_\tau\).

For \(\tau=\{u,v,z\}\), the three types are therefore \(E_6,E_5,E_7\). Both components meeting along \(\gamma_\tau\) are planes, so each normal bundle is \(\mathcal O_{\mathbf P^1}(1)\).

## Scope of the published inequality

In [Calabri–Ciliberto–Flamini–Miranda, *On the \(K^2\) of degenerations of surfaces and the multiple point formula*, Definition 4.2 and Theorem 7.2](https://annals.math.princeton.edu/wp-content/uploads/annals-v165-n2-p01.pdf), a good Zappatic degeneration has special hypotheses on its total space. These include smoothness at \(E_3\) points, only ordinary double points away from the multiple points, and a resolution by blowing up points. Arbitrary smoothability of a planar Zappatic central fiber does not assert these hypotheses.

Their [2017 corrigendum, formula (1), printed p. 315](https://annals.math.princeton.edu/wp-content/uploads/annals-v186-n1-p08-p.pdf) replaces the original formula by

\[
\deg N_{\gamma/X_1}+\deg N_{\gamma/X_2}
+f_3(\gamma)-r_3(\gamma)
-\sum_{n\ge4}\bigl(\rho_n(\gamma)+f_n(\gamma)\bigr)
+\epsilon(\gamma)\ge d_\gamma\ge0.
\]

Here \(\epsilon(\gamma)\) counts \(E_4\) points that are double points of the total space. The witness line has no \(E_4\) point and no \(R_n\) or \(S_n\) point. Its left side is \(-1\), independent of this correction. Its actual projective smoothing therefore proves that the inequality cannot be asserted without the total-space hypothesis.

For arbitrary Zappatic degenerations, the same authors' [*On the genus of reducible surfaces and degenerations of surfaces*, Algorithm 4.8 and Proposition 4.9, printed pp. 502–505](https://www.numdam.org/item/10.5802/aif.2266.pdf), resolve double curves of the total space by introducing ruled or conic-bundle components. This changes the central configuration. The algorithm does not produce a good degeneration with the original central surface.

## Forced higher order

The stronger statement about every smoothing arc follows from first-order deformation theory. At a cone over \(E_n\), \(n\ge5\), [Altmann–Christophersen, *Deforming Stanley–Reisner schemes*, §6, immediately before Proposition 6.6](https://arxiv.org/html/0901.2502), give the basis

\[
y_{i-1}y_{i+1}\longmapsto y_i^k,\qquad k\ge1.
\]

Along the branch \(y_i\), every first-order transverse smoothing coefficient thus vanishes at the polygon-cone vertex. On the witness double line, the global first-order coefficient consequently belongs to

\[
H^0\!\left(\gamma,
N_{\gamma/X_1}\otimes N_{\gamma/X_2}
(-p_1-p_2-p_3)\right)
=H^0(\mathbf P^1,\mathcal O(-1))=0.
\]

Every smoothing arc therefore has vanishing first-order transverse parameter there. Over the function field of \(\gamma\), its completed equation has the form

\[
xy=t^m u(t),\qquad u(0)\ne0,\qquad m\ge2.
\]

In particular the total space is singular generically along \(\gamma\). Changing the smoothing arc cannot remove this consequence of the central surface's first-order deformation sheaf.

For the displayed toric family, the exponent is explicit. In the data's zero-based indexing, the witness is \((3,12,13)\), contained in the two tetrahedra \((3,6,12,13)\) and \((3,9,12,13)\). Their lattice circuit is

\[
p_6+p_9=p_3+p_{12},\qquad
w(p_6)+w(p_9)-w(p_3)-w(p_{12})=19965.
\]

Thus the family has the binomial relation

\[
x_6x_9=t^{19965}x_3x_{12}.
\]

At the generic point of the witness stratum, \(x_3,x_{12},x_{13}\) are units. The anticanonical cut eliminates \(x_o\), and the second hyperplane cuts the remaining tangential direction. The transverse completed equation is therefore \(xy=t^{19965}\), after absorbing a unit. This exhibits the nonisolated singularity of the total space directly.

The same source supplies a local explanation for why higher orders can escape: in its \(E_5\) family with constant parameters \(a_i\), the equations are

\[
y_{i-1}y_{i+1}+a_i y_i-a_{i-2}a_{i+2}=0.
\]

After inverting \(y_i=z\), the other variables eliminate and the transverse parameter is

\[
q_i(z)=a_{i-2}a_{i+2}-a_i z.
\]

Even if \(a_i=0\), the neighboring parameters can smooth that branch at second or higher order with a coefficient that does not vanish at \(z=0\). This local calculation and the projective counterexample explain why a leading-coefficient argument at a delayed double line cannot simply reuse the first-order endpoint vanishing.

## Reproduction

The exact certificate has no nonstandard dependency:

```sh
uv run research/calabi-yau-threefold-deformation-finiteness/work/smoothing-zappatic-certificate.py
```

The certificate and the search reproducer were executed successfully with the saved data. They gave 384 unimodular simplices, 29,184 strict inequalities, minimum gap one, and 177 triangles with all three edge valences at least five.

The separate [search script](smoothing-zappatic-search.py) records how the example was found. It is not needed to verify the data. No conclusion about smoothability of the separate family \(K_r\) follows from this certificate.
