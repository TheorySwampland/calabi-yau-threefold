# Degree-six type-II miniversal deformation

Research date: 2026-10-16. Status: new proof and exact characteristic-zero computation, pending independent mathematical review. This note treats all five singular normal degree-six exceptional surfaces in [singular-normal-type-ii-zero-gain.md](singular-normal-type-ii-zero-gain.md). Its calculation concerns the full ordinary deformation space of the contracted germ. The nonnormal degree-seven case is outside its scope.

## Result

Let \(X\to Y\rightsquigarrow X_t\) be an actual primitive projective type-II transition between smooth strict Calabi–Yau threefolds, with singular normal exceptional divisor \(E\) of degree \(K_E^2=6\). Let \(n\) be the total rank of the rational double points of \(E\). Then the contracted analytic germ has miniversal base

\[
B_n=\operatorname{Specan}
\frac{\mathbf C\{x,y,z,w_1,\ldots,w_n\}}{(xy,xz)}.
\tag{1}
\]

Both components are smoothing components. Their dimensions and local Hodge gains are

\[
\begin{array}{c|c|c}
\text{component}&\text{dimension}&g=h^{2,1}(X_t)-h^{2,1}(X)\\ \hline
\{x=0\}&n+2&2\\
\{y=z=0\}&n+1&1.
\end{array}
\tag{2}
\]

Here the assignment of a gain to a local component means the value whenever that component occurs in an actual projective transition. No claim that every local component globalizes is required. In particular, every projective smoothing satisfies

\[
g\in\{1,2\},\qquad b_3(F)\geq1,
\tag{3}
\]

where \(F\) is its Milnor fiber. Thus none of the singular normal degree-six cases can be a zero-gain step.

The five possibilities, distinguished when necessary by their number of anticanonical lines, are

| Surface singularity | \(n\) | Component dimension | Milnor Euler characteristic |
| --- | --- | --- | --- |
| \(A_1\), three lines | \(1\) | \(3,2\) | \(-1,1\) |
| \(A_1\), four lines | \(1\) | \(3,2\) | \(-1,1\) |
| \(2A_1\) | \(2\) | \(4,3\) | \(-2,0\) |
| \(A_2\) | \(2\) | \(4,3\) | \(-2,0\) |
| \(A_2+A_1\) | \(3\) | \(5,4\) | \(-3,-1\) |

The entries within a row follow the component order in (2). Indeed \(b_2(E)=4-n\), \(b_3(E)=0\), and hence \(\chi(E)=6-n\). The type-II surgery identity is

\[
\chi(E)-\chi(F)=2(1+g).
\tag{4}
\]

The classification of these five surfaces and the boundary estimate \(g\leq b_3(F)\leq2g\) are the inputs recorded in [the residual classification](singular-normal-type-ii-zero-gain.md#exact-residual-list) and [the type-II boundary calculation](type-ii-smoothing-depth.md#boundary-calculation). The new work below constructs one contraction model for each surface, computes its complete miniversal base, and controls both smoothing components.

## Analytic comparison

Each model below is an isolated normal Gorenstein threefold germ whose ordinary vertex blowup is smooth and crepant, with exceptional surface the indicated \(E\) and normal bundle \(\omega_E\). This suffices to compare it with any actual contraction having the same surface.

[Tamás, Corollary 5.3, Theorem 5.4, and Corollary 5.8](https://arxiv.org/pdf/math/0204015#page=13), compare embeddings of a fixed normal rational del Pezzo surface into smooth threefolds with normal bundle \(\omega_E\). Section 6 supplies the needed \(H^1(E,T_E)=0\) for degree at least five. Formal equivalence of the neighborhoods becomes analytic equivalence by the formal principle used in Corollary 5.8; uniqueness of the normal analytic contraction then identifies the contracted germs. Both the actual source and the constructed local source satisfy these embedding hypotheses. The comparison does not require a separate compact projective realization of each model.

For degree six the root lattice is \(A_2\oplus A_1\). The two single-root cases account for the two \(A_1\) surfaces; the remaining nonempty root configurations are \(2A_1,A_2,A_2+A_1\). These are precisely the five isomorphism types in the [weak del Pezzo classification, Table 5](https://www.math.univ-toulouse.fr/~hallouin/Documents/ClassificationSingulardelPezzo.pdf#page=45). Thus it is enough to construct and calculate the following five germs.

## Smooth ambient construction

Two cases come from a smooth Fano threefold \(V\) with \(-K_V=2L\). If \(E=(\ell=0)\in|L|\) and \(q\in H^0(V,2L)\) is nonzero at every singular point of \(E\), take the hypersurface

\[
Y=(\ell+q=0)\subset\operatorname{Cone}(V,L).
\tag{5}
\]

In the vertex blowup \(\operatorname{Tot}(L^{-1})\), its strict transform is \(\ell+s q=0\), where \(s\) is the fiber coordinate. It is smooth along \(E\): at a singular point the derivative in \(s\) is nonzero, and elsewhere the differential of \(\ell\) is nonzero. Adjunction gives trivial canonical bundle and \(N_{E/X}=L^{-1}|_E=\omega_E\). After shrinking, the contraction is an isomorphism away from the vertex and has smooth source.

For the three-line \(A_1\) case, set

\[
V=(\mathbf P^1)^3,\qquad L=\mathcal O(1,1,1),
\qquad T_{ijk}=x_i y_j z_k,
\]

\[
\ell=T_{100}+T_{010}+T_{001},\qquad q=T_{111}^2.
\tag{6}
\]

The cone ideal is the kernel of the displayed eight-monomial map. The surface \(E\) has its only singular point at \(([0:1],[0:1],[0:1])\). In that chart its equation is \(xy+xz+yz=0\), so this point is \(A_1\); \(q\) is nonzero there. This is the three-line surface, equivalently the anticanonical model of the blowup of three collinear points of \(\mathbf P^2\). Eliminate

\[
T_{100}=-T_{001}-T_{010}-T_{111}^2
\]

from the cone ideal to obtain the seven-variable model used in the certificate.

For the \(A_2\) case, use the incidence flag threefold

\[
V=\{\operatorname{tr}M=0\}\subset\mathbf P^2\times\mathbf P^2,
\qquad M=(m_{ij})=u v^{\mathsf t},\qquad L=\mathcal O(1,1)|_V,
\]

\[
\ell=m_{01}+m_{12},\qquad q=m_{20}^2.
\tag{7}
\]

The two incidence conditions have only one singular point, \((u,v)=(e_2,e_0)\): the second bilinear form is a single nilpotent Jordan block, so its right and left eigenlines are unique. In coordinates \(u=(\alpha,\beta,1)\), \(v=(1,\gamma,\delta)\), eliminating \(\alpha\) gives

\[
(\beta-\gamma)(\delta-\gamma^2)-\gamma^3=0.
\]

Thus the point is \(A_2\), and \(q\ne0\) there. Eliminating \(m_{22}\) and \(m_{12}\), the threefold model is the ideal of two-by-two minors of

\[
\begin{pmatrix}
a&b&c\\
d&e&-b-f^2\\
f&g&-a-e
\end{pmatrix}.
\tag{8}
\]

## Toric construction

The other three surfaces have the following anticanonical cone rings, with the seven listed monomials corresponding in order to \(a,b,c,d,e,f,g\).

| Surface | Anticanonical monomial |
| --- | --- |
| Four-line \(A_1\) | \(y^2z,y^3z,xz,xyz,xy^2z,x^2z,x^2yz\) |
| \(2A_1\) | \(y^2z,xz,xyz,xy^2z,x^2z,x^2yz,x^3z\) |
| \(A_2+A_1\) | \(x^6,x^4y,x^2y^2,y^3,x^3z,xyz,z^2\) |

In the first two rows these monomials are ordinary degree-one generators of the semigroup ring, regardless of their polynomial degrees in \(x,y,z\). Their polygons, up to translation, are respectively

\[
\{(-1,1),(-1,2),(0,-1),(0,0),(0,1),(1,-1),(1,0)\},
\]

\[
\{(-1,1),(0,-1),(0,0),(0,1),(1,-1),(1,0),(2,-1)\}.
\]

The corresponding surface fans have rays

\[
(1,0),(2,1),(0,1),(-1,0),(-1,-1)
\]

and

\[
(2,1),(0,1),(-1,-1),(0,-1).
\]

Their nonregular cones give respectively one and two \(A_1\) points. The minimal resolution of the first has four \((-1)\)-curves and one \((-2)\)-curve, identifying the four-line case. The last row is \(E=\mathbf P(1,2,3)\) in its \(\mathcal O(6)\)-embedding; its singularities are \(A_2+A_1\), and \((-K_E)^2=6\).

For each cone the script computes a basis of the weight \(+1\) part of \(T^1\), constructs a polynomial flat family lifting these directions, and verifies the full relation identity with zero obstruction. These are construction families for nonisolated cones; they are not asserted to be their complete deformations. Their respective numbers of parameters are \(1,2,3\). Specializing those parameters to \(1\), \((1,1)\), and \((1,1,0)\) gives the following isolated threefold ideals.

For the four-line \(A_1\) surface, the nine generators are

\[
\begin{gathered}
ef-dg,\quad df-cg,\quad bf-ag,\quad
-c^4+acf+e^2-bg,\\
c^2d+de-ag,\quad c^3+ce-af,\quad c^3+d^2-af,\quad
bd-ae,\quad bc-ad.
\end{gathered}
\tag{9}
\]

For \(2A_1\), they are

\[
\begin{gathered}
a^4b-a^2be+b^2g+f^2-dg,\quad ef-cg,\quad
-a^2b^2+b^2e+cf-ag,\\
-a^2e+e^2-bg,\quad de-ag,\quad -a^2c+ce-bf,\quad
cd-af,\quad a^3+bd-ae,\quad b^3+c^2-ae.
\end{gathered}
\tag{10}
\]

For \(A_2+A_1\), they are

\[
\begin{gathered}
f^2-cg+d^3,\quad ef-bg+cd^2,\quad e^2-ag+bd^2,\\
de-cf-g^3,\quad ce-bf-d^2g^2,\quad be-af-d^4g,\\
c^2-bd+fg^2,\quad bc-ad+d^2fg+eg^2,\quad
b^2-ac+d^2eg.
\end{gathered}
\tag{11}
\]

The construction also identifies their tangent cones. Every central cone generator is quadratic, and a term of parameter degree \(k\) in its weight \(+1\) deformation has ordinary variable degree \(2+k\). Restrict the construction parameters to \(\tau\) times the chosen specialization. Scaling all seven variables identifies its nonzero fibers with (9), (10), or (11); the flat relation-lifting certificate shows that this homogenized family has no \(\tau\)-torsion near zero. It is therefore the Rees degeneration, and the associated graded ring of each model is the specified anticanonical cone ring. In particular the exceptional divisor of the ordinary vertex blowup is exactly \(E\), with normal bundle \(\mathcal O_E(-1)=\omega_E\).

The following saturated blowup charts check smoothness at every singular point of these exceptional surfaces. A lower-case pivot variable is replaced by \(s\), every other variable by \(s\) times its upper-case chart coordinate, and the exceptional divisor is \(s=0\). The entries give the one remaining equation after eliminating the other chart coordinates.

| Surface | Pivot | Remaining chart equation |
| --- | --- | --- |
| Four-line \(A_1\) | \(c\) | \(D^2-AF+s=0\) |
| \(2A_1\) | \(a\) | \(C^2-BD+s(B^3-1)=0\) |
| \(2A_1\) | \(b\) | \(C^2-AE+s=0\) |
| \(A_2+A_1\) | \(d\) | \(F^2-CG+s=0\) |
| \(A_2+A_1\) | \(g\) | \(DE-F^3-s(D^3F+1)=0\) |

The derivative in \(s\) is nonzero at the relevant surface singular point in every row. The script verifies equality of each saturated chart ideal with its stated elimination presentation. At every other point of \(E\), smoothness of the Cartier surface \(E\) implies smoothness of the blowup. Thus the blowup is smooth in a neighborhood of its exceptional divisor.

For all five models, the certificate verifies dimension three and a length-four free resolution over the seven-variable polynomial ring, with last module of rank one. Consequently the local ring is Cohen–Macaulay and Gorenstein. Its tangent cone is a domain, so the germ is irreducible; smoothness of the punctured germ then gives normality. If the discrepancy of its sole exceptional divisor is \(a_E\), adjunction and \(N_{E/X}=\omega_E\) give

\[
K_E=(a_E+1)E|_E=(a_E+1)K_E.
\]

Since \(K_E^2=6\), this forces \(a_E=0\). The five constructions therefore meet all the hypotheses of the analytic comparison.

## Exact certificate

The complete calculation is preserved in:

* [degree-six-miniversal.m2](degree-six-miniversal.m2), the executable script with all assertions.
* [degree-six-miniversal-certificate.txt](degree-six-miniversal-certificate.txt), the full equation, relation, tangent, obstruction, and deformation matrices and successful assertion output.

It uses Macaulay2 1.26.06 and VersalDeformations 4.0 over \(\mathbf Q\). No finite weight cutoff is used in the \(T^1,T^2\) calculation of an isolated model. The complete finite-dimensional spaces are as follows. The parameter names \(t_i\) in the last column are one-based, as in the printed certificate.

| Model | Variable weight | \(T^1\) weight | \(T^2\) weight | Obstruction ideal |
| --- | --- | --- | --- | --- |
| Three-line \(A_1\) | \((5,4,4,3,3,3,2)\) | \((-4,-3,-3,-2)\) | \((-7,-7)\) | \(t_1(t_2,t_3)\) |
| Four-line \(A_1\) | \((3,4,2,3,4,3,4)\) | \((-4,-3,-3,-2)\) | \((-7,-6)\) | \(t_2(t_1,t_3)\) |
| \(2A_1\) | \((2,2,3,4,4,5,6)\) | \((-4,-4,-3,-2,-2)\) | \((-8,-7)\) | \(t_2(t_1,t_3)\) |
| \(A_2\) | \((5,6,7,4,5,3,4)\) | \((-6,-5,-2,-4,-3)\) | \((-10,-9)\) | \(t_4(t_1,t_2)\) |
| \(A_2+A_1\) | \((29,22,15,8,19,12,9)\) | \((-18,-16,-15,-6,-9,-8)\) | \((-34,-31)\) | \(t_2(t_1,t_3)\) |

The variable order in the first row is \(T_{000},T_{001},T_{010},T_{011},T_{101},T_{110},T_{111}\); the other rows use \(a,b,c,d,e,f,g\). In particular \(\dim T^1=n+3\) and \(\dim T^2=2\) in every case. These are vector-space bases of the finite-length modules at the isolated singularity, so scalar extension to \(\mathbf C\) and passage to the analytic local ring preserve the calculation.

Write \(F_0\) for the row of nine defining equations. Its full relation module has sixteen generators. The certificate supplies polynomial matrices

\[
F:1\times9,\qquad R:9\times16,\qquad C:16\times2,
\]

with an obstruction column \(G\), satisfying exactly

\[
(FR)^{\mathsf t}+CG=0,\qquad
F|_{t=0}=F_0,\qquad
\operatorname{im}(R|_{t=0})=\ker F_0.
\tag{12}
\]

The ideal generated by \(G\) is the corresponding ideal in the last column of the table. In the three-line case, for example,

\[
G=(2t_1(t_2-t_3),-2t_1t_2)^{\mathsf t},
\]

which generates \(t_1(t_2,t_3)\). There are no higher-order terms in \(G\). The script checks that the constant part \(C_0\), modulo relation coboundaries and the central ideal, is exactly the computed basis of \(T^2\): every printed two-by-two obstruction basis-change matrix is the identity. Independently it verifies the primary obstruction identity

\[
\bigl(F_0R_2+F_1R_1+F_2R_0\bigr)^{\mathsf t}+C_0G=0,
\tag{13}
\]

where subscripts denote parameter degree. Thus both independent quadratic equations represent nonzero primary obstruction classes in the full tangent space.

The algorithm terminates polynomially at order five for the first four models and order six for \(A_2+A_1\). More substantially, (12), the equality of the entire central relation modules, and (13) are verified as exact polynomial identities. The output preserves every matrix entry; the result is not inferred from the absence of an obstruction through some chosen order. The [package documentation](https://macaulay2.com/doc/Macaulay2-1.26.06/share/doc/Macaulay2/VersalDeformations/html/_versal__Deformation_lp__Matrix_rp.html) describes its polynomial termination check, and [Ilten, p. 13](https://msp.org/jsag/2012/4-1/jsag-v4-n1-p03-s.pdf#page=2), explains the deformation equation. The following argument establishes analytic completeness from the certificate itself.

## Analytic completeness

Rename the three parameters appearing in the obstruction ideal as \(x,y,z\), and call the other \(n\) parameters \(w_1,\ldots,w_n\). Put

\[
P=\mathbf C\{x,y,z,w_1,\ldots,w_n\},\qquad
\mathfrak m=(x,y,z,w_1,\ldots,w_n),\qquad I=(xy,xz).
\]

The complete relation lift (12) proves flatness over \(P/I\). Its Kodaira–Spencer map is an isomorphism by the unrestricted \(T^1\) computation. The relation-lifting flatness criterion and the primary obstruction interpretation are [Stevens, §2 and Proposition 2.3, printed pp. 132–135](https://emis.de/ft/51992#page=4).

Choose an analytic miniversal deformation of the isolated germ and embed its base in \((\mathbf C^{n+3},0)\). Its existence and the tangent-space description give a holomorphic classifying map from our polynomial family whose derivative is invertible. Lift its coordinate functions to \(P\) and apply the analytic inverse function theorem. After an analytic coordinate change its ring map is

\[
P/J\longrightarrow P/I,\qquad J\subseteq I.
\tag{14}
\]

The two independent primary obstruction classes in (13) identify the quadratic ideal:

\[
J+\mathfrak m^3=I+\mathfrak m^3.
\tag{15}
\]

Because \(I\) is generated by homogeneous quadrics, \(I\cap\mathfrak m^3=\mathfrak m I\). Equations (14) and (15) imply \(I=J+\mathfrak m I\); Nakayama's lemma applied to the finite \(P\)-module \(I/J\) gives \(J=I\). This proves the full convergent analytic statement (1). No convergence of a merely formal coordinate change is assumed.

Finally,

\[
(xy,xz)=(x)\cap(y,z).
\tag{16}
\]

This equality is also asserted in the script. Thus the base is reduced and has exactly two smooth irreducible components, of dimensions \(n+2\) and \(n+1\), meeting in the smooth \(n\)-dimensional locus \(x=y=z=0\). There is no additional component supported over a special exceptional surface.

## Both smoothing components

The remaining issue is to show that both computed components have positive gain, rather than only the component selected by one compatible smoothing construction.

Let \(\widetilde U\to U\) denote the local resolved model. In [Gross, Lemma 5.6 and the proof of Theorem 5.8, Claims 1 and 2](https://arxiv.org/pdf/alg-geom/9506022#page=43), the deformation space of \((\widetilde U,E\hookrightarrow\widetilde U)\) is smooth, and its map to \(\operatorname{Def}(E)\) has surjective differential. The exceptional surface can therefore deform to a smooth degree-six del Pezzo surface while the resolved neighborhood remains smooth. Blowing down gives nearby parameters of \(B_n\) whose fibers have exactly one singularity, the cone over that smooth surface. This is a deformation of the local resolved germ; it need not arise from a deformation of the compact projective source.

Fix one such nearby parameter \(q\). After shrinking the miniversal representative, its relative singular locus is finite over the base. Openness of versality implies that the family over \((B_n,q)\) is versal for its fiber singularity. The original openness theorem is [Flenner, *Ein Kriterium für die Offenheit der Versalität*](https://doi.org/10.1007/BF01174768); the precise finite-singular-locus statement is [Greuel, Theorem 1.21, p. 15](https://arxiv.org/pdf/1903.03661#page=15). A versal base is a miniversal base times a smooth factor, as stated in [Greuel, Proposition 1.17, p. 14](https://arxiv.org/pdf/1903.03661#page=14).

For the cone over a smooth degree-six del Pezzo surface, the miniversal base is a reduced line and plane meeting at the origin. This is the hexagon calculation in [Altmann, §2.5, p. 449](https://www.math.fu-berlin.de/altmann/PAPER/versal.pdf#page=7). Its two components are smoothing components; their total spaces are the cones over \((\mathbf P^1)^3\) and \(\mathbf P^2\times\mathbf P^2\), respectively, as identified in §8 of the same paper, p. 474. Thus \((B_n,q)\) has exactly two local irreducible components.

Each of the two components in (16) is smooth. At a point on just one of them the base has only one local component. It follows that

\[
q\in\{x=y=z=0\}.
\tag{17}
\]

Both global components of \(B_n\) consequently contain \(q\), and their germs there correspond to the two smoothing components of the smooth-surface cone. Comparing dimensions shows that the extra smooth factor has dimension \(n\): the component of dimension \(n+1\) corresponds to the line, and the component of dimension \(n+2\) corresponds to the plane. In particular each of the two components contains smooth fibers arbitrarily close to \(q\), hence is a smoothing component of the original germ. This argument prevents an additional component from escaping the compatible deformation argument by being confined to the special singular surface.

The two smooth-surface gains are one and two, respectively. They are recorded in [Kapustka–Kapustka, Theorem 3.3 and Remark 3.6](https://arxiv.org/pdf/math/0703810#page=6). The assignment can also be read directly from the ambient construction: the line component has Milnor fiber Euler characteristic \(\chi((\mathbf P^1)^3)-\chi(E_{\mathrm{sm}})=8-6=2\). On the plane component choose a smooth flag hyperplane section of \(\mathbf P^2\times\mathbf P^2\); the corresponding Milnor fiber has Euler characteristic \(6-6=0\). Substitution into (4), with \(\chi(E_{\mathrm{sm}})=6\), gives gains one and two.

To transfer these values, choose a fixed outer Milnor neighborhood and pull it back along the local resolution deformation from the original surface \(E\) to \(E_q\). Its resolved fibers \(W_s\) form a proper smooth family with boundary. Therefore

\[
\chi(W_q)=\chi(W_0)=\chi(E).
\]

Remove a smaller resolved neighborhood of \(E_q\), and call the remaining region \(R_q\). Its gluing boundary is a closed five-manifold, of Euler characteristic zero. If \(F_q^{(i)}\) is a Milnor fiber of either cone smoothing, smoothing the inner germ gives a Milnor fiber \(F_0^{(i)}\) on the corresponding component of the original germ. Additivity yields

\[
\begin{aligned}
\chi(W_q)&=\chi(R_q)+\chi(E_q),\\
\chi(F_0^{(i)})&=\chi(R_q)+\chi(F_q^{(i)}),
\end{aligned}
\]

and hence

\[
\chi(E)-\chi(F_0^{(i)})
=\chi(E_q)-\chi(F_q^{(i)}).
\tag{18}
\]

This is the relative surgery calculation in [primitive-transition.md](primitive-transition.md#compatible-smoothing-of-a-singular-high-degree-divisor), applied separately to both components now known to contain \(q\). The fixed outer neighborhood is needed because \(\chi(E)\) changes when the surface singularities smooth.

On each smooth irreducible component in (16), the smooth-fiber locus is the complement of a proper analytic discriminant. It is nonempty and connected after shrinking. A common Milnor representative is a proper submersion with boundary over that locus, so Ehresmann's theorem makes the Milnor Euler characteristic constant there. Equation (18) therefore determines the value on every smoothing disc in the component, regardless of its order of contact with the discriminant. Combining (18) with (4) proves (2), the Euler table, and (3).

## Computational provenance

The certificate was generated with

```sh
M2 --read-only-files --stop -q --silent --no-readline /Users/Reiko/Project/Research/Topic/calabi-yau-threefold/research/calabi-yau-threefold-hodge-bounds/work/degree-six-miniversal.m2 > /Users/Reiko/Project/Research/Topic/calabi-yau-threefold/research/calabi-yau-threefold-hodge-bounds/work/degree-six-miniversal-certificate.txt 2>&1
```

Every Macaulay2 run for this degree-six batch used both `-q` and `--read-only-files`. The script itself writes no file; the requested output and temporary construction files are inside this research unit. The final run completed all five full miniversal calculations and all five exceptional blowup chart checks, ending with `ALL FIVE MODEL AND BLOWUP CHART ASSERTIONS PASSED`. The full exact matrices, rather than a shortened terminal transcript or a numerical sample, are retained in the certificate.

## Remaining scope

Together with [the singular degree-seven calculation](degree-seven-type-ii-miniversal.md) and the earlier positive cases in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md), this closes the zero-gain question for every normal exceptional divisor of a primitive projective type-II transition. The unresolved type-II case is nonnormal degree seven. This note supplies no universal reachability theorem and no bound for contraction chains containing that remaining case or uncontrolled divisorial contractions of other types.
