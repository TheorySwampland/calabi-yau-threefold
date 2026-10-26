# Exceptional topology after cotangent rigidity

Date: 2026-10-27. Status: deductions from the new projective crepant-model rigidity theorem, with an integral incidence calculation, a restriction on exceptional trees, and an actual relative contraction of a plane leaf. Independent mathematical review remains pending. These results do not prove that every cotangent-MCM germ is a quotient.

The [crepant-model theorem](general-crepant-partial-extraction.md#result) proves that a smooth projective crepant resolution of an isolated Gorenstein canonical threefold germ with MCM reflexive cotangent module is infinitesimally rigid. Its proof uses an actual polarization and a constant valuation section algebra over a fixed target. The result is valid for an arbitrary exceptional fiber. This note studies the additional consequences when the exceptional fiber is already a simple normal crossing divisor; blowing up to obtain such a boundary need not preserve crepancy.

## Result

Let

\[
f:Y\longrightarrow(X,x),\qquad
E=f^{-1}(x)_{\mathrm{red}}=\bigcup_{i=1}^r E_i,
\qquad U=X\setminus\{x\},
\tag{ER1}
\]

where \(X\) is an isolated complex Gorenstein canonical threefold germ, \(Y\) is smooth, \(f\) is projective and crepant, and \(E\) is a simple normal crossing divisor. Assume only

\[
\Omega_X^{[1]}\text{ is MCM}.
\tag{ER2}
\]

The preceding theorem and its good-boundary consequence give

\[
H^1(Y,T_Y)=0,
\qquad E_i\text{ is rational},
\qquad C\simeq\mathbf P^1
\tag{ER3}
\]

for every connected double curve \(C\). The cotangent Picard theorem gives \(H^2(U,\mathbf Q)=0\), and the link sequence consequently gives

\[
b_2(E)=r.
\tag{ER4}
\]

Here are the further conclusions.

* Orient each double curve from one of its two incident surfaces to the other. The integral incidence map
  \[
  A:\bigoplus_C\mathbf Z[C]\longrightarrow
  \bigoplus_iH_2(E_i,\mathbf Z),
  \qquad
  [C]\longmapsto([C],-[C]),
  \tag{ER5}
  \]
  is injective. Moreover,
  \[
  H_2(E,\mathbf Z)\simeq\operatorname{coker}A,
  \qquad H_3(E,\mathbf Z)=0.
  \tag{ER6}
  \]
* Put \(T=\operatorname{tors}(\operatorname{coker}A)\), and let \(L\) be the link. There is an exact sequence
  \[
  \boxed{
  0\longrightarrow T^\vee
  \longrightarrow H_2(L,\mathbf Z)
  \longrightarrow T\longrightarrow0,
  \qquad T^\vee=\operatorname{Hom}(T,\mathbf Q/\mathbf Z).
  }
  \tag{ER7}
  \]
  In particular \(|H_2(L,\mathbf Z)|=|T|^2\). Rational vanishing does not by itself make these groups zero.
* If \(E\) has no triple points, its dual graph is a tree. Each edge has positive self-intersection on exactly one incident surface and self-intersection at most \(-3\) on the other. Orient every edge from the positive side to the negative side. This orientation has a unique root, with every edge pointing toward that root.
* Every nonroot leaf is a plane. In the locally algebraic setting it contracts projectively over \(X\) to a scalar \(\mu_3\) quotient point. The neighboring boundary is smooth on the quotient cover when the attaching curve is a line, and is a quadric cone when that curve is a conic.
* In this tree case, \(T\) is an elementary abelian \(2\)-group. If \(e=r-1\) is the number of edges and \(T\simeq(\mathbf Z/2)^k\), then
  \[
  2k\leq e,
  \qquad |H_2(L,\mathbf Z)|=2^{2k}\leq2^{r-1}.
  \tag{ER8}
  \]

Thus all possible integral middle-link torsion in the tree case comes from a failure of primitivity in a concrete incidence lattice. No example realizing nonzero \(T\) under all the hypotheses is constructed here.

## Rational boundary and Picard rank

For clarity, the geometric input behind (ER3) is stronger than the mere rigidity of \(X\). Cotangent depth gives both \(T^1_X=0\) and torsion in the holomorphic Picard group of the puncture. The [constant section-algebra argument](general-crepant-partial-extraction.md#product-section-algebra), followed by local unobstructedness of the smooth crepant resolution, gives \(H^1(Y,T_Y)=0\).

The good-boundary argument then gives \(q(E_i)=0\). A relatively ample line bundle is, after a positive power, the line bundle of an exceptional divisor. Negativity supplies

\[
Z=\sum_i z_iE_i,\qquad z_i>0,
\qquad -Z\text{ is }f\text{-ample}.
\tag{ER9}
\]

Adjunction gives the antiample divisor

\[
Z|_{E_i}=z_iK_{E_i}+\sum_{j\ne i}z_j(E_j|_{E_i}).
\tag{ER10}
\]

Therefore \(K_{E_i}\) is not pseudoeffective. Each \(E_i\) is a ruled surface, and \(q(E_i)=0\) makes it rational. The restriction theorem for a good resolution of a rational singularity then makes every connected double curve rational.

The precise cohomology inputs are [Friedman–Laza, Theorem 2.6 and Proposition 3.1](https://arxiv.org/pdf/2203.11738#page=7). We use their link sequence and the surjectivity

\[
\bigoplus_iH^2(E_i,\mathbf Q)
\longrightarrow\bigoplus_C H^2(C,\mathbf Q).
\tag{ER11}
\]

The [cotangent Picard theorem](general-cotangent-picard.md#result), together with the exponential sequence on the resolution, kills the rational Chern class of every punctured line bundle. The link sequence then gives (ER4), as in the [one-prime argument](general-crepant-exceptional-boundary.md#picard-rank). In particular, writing \(\rho_i=b_2(E_i)\) and \(e\) for the number of connected double curves, we have

\[
\boxed{\sum_i(\rho_i-1)=e.}
\tag{ER12}
\]

The dual complex of a resolution over a klt point is contractible. We use this integral statement, rather than only its rational cohomology vanishing; see [de Fernex–Kollár–Xu, Theorem 2](https://arxiv.org/pdf/1212.1675#page=2).

## Integral incidence calculation

Apply the homology Mayer–Vietoris spectral sequence to the SNC union \(E\). Its first page has the homology of the surfaces, double curves, and triple points. A rational surface has integral homology only in degrees \(0,2,4\), and a double curve has homology only in degrees \(0,2\).

The degree-zero row computes the homology of the dual complex and hence contributes only \(\mathbf Z\) in total degree zero. The degree-two row is exactly the map (ER5). The degree-four row contributes \(\mathbf Z^r\). All possible higher differentials in these degrees vanish for degree reasons. Consequently

\[
\begin{aligned}
H_1(E,\mathbf Z)&=0,\\
H_2(E,\mathbf Z)&\simeq\operatorname{coker}A,\\
H_3(E,\mathbf Z)&\simeq\ker A,\\
H_4(E,\mathbf Z)&\simeq\mathbf Z^r.
\end{aligned}
\tag{ER13}
\]

The transpose of \(A\otimes\mathbf Q\) is the restriction map (ER11), so \(A\otimes\mathbf Q\) is injective. Since the domain of \(A\) is free abelian, \(A\) itself is injective. This proves (ER6). In particular, the vanishing of integral homology \(H_3(E,\mathbf Z)\) is compatible with possible torsion in integral cohomology:

\[
H^3(E,\mathbf Z)\simeq T^\vee.
\tag{ER14}
\]

This distinction matters for the metric Brauer obstruction.

Choose a sufficiently small compact neighborhood \(M\) of the exceptional fiber in \(Y\), with boundary the link \(L\), and use the usual deformation retraction onto \(E\). Poincaré–Lefschetz duality gives

\[
H_3(M,L;\mathbf Z)\simeq H^3(M,\mathbf Z)\simeq T^\vee,
\qquad
H_2(M,L;\mathbf Z)\simeq H^4(M,\mathbf Z)\simeq\mathbf Z^r.
\tag{ER15}
\]

The long exact sequence of the pair begins in the relevant range as

\[
0\longrightarrow T^\vee
\longrightarrow H_2(L,\mathbf Z)
\longrightarrow H_2(M,\mathbf Z)
\longrightarrow\mathbf Z^r.
\tag{ER16}
\]

The link has \(H_2(L,\mathbf Q)=0\). Since \(H_2(M,\mathbf Z)\) has rank \(r\), the kernel of the final arrow in (ER16) is precisely its torsion subgroup \(T\): the target is free, and the arrow is injective after tensoring with \(\mathbf Q\). This proves (ER7).

## Exceptional tree

Assume now that there are no triple points. The dual complex is a connected contractible graph, hence a tree. Distinct double curves on a fixed surface are disjoint.

For an edge \(C=E_i\cap E_j\), adjunction in the crepant smooth threefold gives

\[
N_{C/E_i}\otimes N_{C/E_j}\simeq\omega_C,
\qquad
(C^2)_{E_i}+(C^2)_{E_j}=-2.
\tag{ER17}
\]

Let \(n_i^-\) be the number of incident curves with negative self-intersection on \(E_i\). Their disjoint negative classes are linearly independent and span a negative-definite subspace. The Hodge index theorem gives

\[
n_i^-\leq\rho_i-1.
\tag{ER18}
\]

Every edge has at least one negative side by (ER17). Combining this with (ER12),

\[
e\leq\sum_i n_i^-\leq\sum_i(\rho_i-1)=e.
\tag{ER19}
\]

Equality holds throughout. Thus each edge has exactly one negative side, and \(n_i^-=\rho_i-1\) for every surface. On a fixed surface the negative incident classes already span its full negative subspace. Every other incident class is nonzero and orthogonal to that subspace. Its square is therefore strictly positive. Two such positive classes cannot be disjoint, again by the Hodge index theorem.

Hence every surface has at most one positive incident edge. Orient each edge from its positive side to its negative side. The sum of the outgoing degrees is \(e=r-1\), so exactly one vertex has outgoing degree zero and every other vertex has outgoing degree one. A tree has no directed cycle, so every directed path reaches the same root.

Writing \(d_i\) for the graph degree gives the useful local rank identity

\[
\rho_i=
\begin{cases}
d_i,& E_i\text{ is not the root},\\
d_i+1,& E_i\text{ is the root}.
\end{cases}
\tag{ER20}
\]

In particular, every nonroot leaf has Picard rank one and is \(\mathbf P^2\). Its unique double curve is a smooth rational plane curve, hence a line or a conic. The neighbor sees that same curve with self-intersection \(-3\) or \(-6\), respectively. A root that is a leaf has Picard rank two and is a Hirzebruch surface whose unique double curve is its negative section.

These assertions describe any exceptional tree satisfying the hypotheses. They do not assert uniqueness of an analytic neighborhood or imply a toric contraction.

## Relative leaf contraction

In the locally algebraic setting of the research problem, a nonroot plane leaf can be contracted over \(X\). Let \(D\simeq\mathbf P^2\) be such a leaf, let \(\ell\subset D\) be a line, and choose an \(f\)-ample Cartier divisor \(P\). Put \(a=P\cdot\ell>0\). Since \(D|_D=K_D=\mathcal O_{\mathbf P^2}(-3)\), the rational divisor

\[
L=P+\frac a3D
\tag{ER21}
\]

has degree zero on every curve in \(D\). For every contracted irreducible curve \(C\not\subset D\), effectiveness of \(D\) gives

\[
L\cdot C=P\cdot C+\frac a3D\cdot C>0.
\tag{ER22}
\]

Thus \(L\) is \(f\)-nef and its zero curves are exactly the curves in \(D\). It is \(f\)-big because \(f\) is birational. After clearing denominators, the relative base-point-free theorem applies to \(L\) and the smooth pair \((Y,0)\), since \(K_Y\sim_X0\); see [Fujino, Theorem 2.1](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re07.pdf#page=5). Its contraction factors \(f\) as

\[
Y\xrightarrow{h}Z\xrightarrow{g}X,
\tag{ER23}
\]

where \(h\) contracts exactly \(D\) to a point and is an isomorphism elsewhere. The plane and its normal bundle have the unique analytic contraction already established in the [plane-neighborhood argument](general-crepant-logarithmic-connection.md#quotient-germ). Hence the new point of \(Z\) is the scalar \(\mu_3\) quotient. In particular the intermediate source has only quotient singularities.

The boundary after this contraction has two different local forms. Let \(D'\) be the unique neighbor of \(D\), and put \(d=\deg(D\cap D')\), so \(d=1\) or \(2\). On the smooth cover \(\mathbf C^3\to Z\) of the new point, the reduced inverse image of \(h(D')\) has a semi-invariant local equation whose leading homogeneous form has degree \(d\). Its projectivized tangent cone is exactly \(D\cap D'\).

For \(d=1\), equivariant holomorphic straightening makes this equation a linear coordinate. For \(d=2\), the smooth projective conic makes its quadratic term nondegenerate; the equivariant holomorphic Morse lemma makes it a nondegenerate quadratic form. Thus the boundary on the canonical smooth stack has local form

\[
\begin{cases}
z_1=0,&d=1,\\
z_1^2+z_2^2+z_3^2=0,&d=2.
\end{cases}
\tag{ER24}
\]

The line case preserves a smooth stack boundary at the new point. The conic case produces a singular stack boundary there. This is an obstruction to repeating an ordinary SNC argument without a new boundary theorem.

All reflexive cotangent Schur modules on the intermediate quotient source \(Z\) are locally MCM. This assertion follows from its quotient charts; it is not a birational ascent statement from \(X\). In particular it does not identify the cotangent tensor category on \(X\) with a category on \(Z\), nor control poles along the remaining exceptional divisors of \(g\). The contraction supplies a concrete partial model, but no coefficient-sign or finite-detector conclusion is inferred from it.

## Torsion in the tree case

Put

\[
B=\bigoplus_iH_2(E_i,\mathbf Z)
\tag{ER25}
\]

with the orthogonal sum of the surface intersection forms. Each summand is an integral unimodular lattice. Let \(a_C=A([C])\). Formula (ER17) gives \(a_C^2=-2\), and the absence of triple points makes distinct \(a_C\) orthogonal. Therefore

\[
\langle a_C,a_{C'}\rangle=-2\delta_{CC'}.
\tag{ER26}
\]

Let \(A_{\mathrm{sat}}\) denote the saturation of \(A(\mathbf Z^e)\) in \(B\). Then

\[
T=A_{\mathrm{sat}}/A(\mathbf Z^e).
\tag{ER27}
\]

If \(v=\sum_C q_Ca_C\in A_{\mathrm{sat}}\), integrality of \(\langle v,a_C\rangle\) gives \(2q_C\in\mathbf Z\). Thus \(2v\in A(\mathbf Z^e)\), and \(T\) is elementary abelian of exponent two. If its dimension is \(k\), the determinant of the saturated integral lattice is

\[
\bigl|\det A_{\mathrm{sat}}\bigr|
=\frac{2^e}{2^{2k}}.
\tag{ER28}
\]

This is a positive integer, proving (ER8). For example, with exactly two exceptional primes the unique edge has \(e=1\), so \(T=0\) and \(H_2(L,\mathbf Z)=0\). No assertion about analytic uniformization follows from this special torsion vanishing alone.

## Consequence and limit

If the general hyperplane section of \(X\) is simple elliptic, the [good-crepant classification of Friedman–Laza, Theorem 4.1](https://arxiv.org/pdf/2203.11738#page=18) makes its exceptional fiber a chain with all but one component elliptic ruled. Equation (ER3) therefore forces a single component. The [one-prime theorem](general-crepant-exceptional-boundary.md#result) then gives

\[
(X,x)\simeq(\mathbf C^3/\mu_3,0),
\qquad \zeta(u,v,w)=(\zeta u,\zeta v,\zeta w).
\tag{ER29}
\]

This corollary uses the explicit simple-elliptic hypothesis. General minimally elliptic hyperplane sections need not be simple elliptic or cusps, and the cited paper corrects that stronger dichotomy in Remark 3.5(ii).

There is also a precise remaining deformation group. From \(H^1(Y,T_Y)=0\), the good-boundary exact sequence gives \(H^1(Y,T_Y(-\log E))=0\) and \(H^0(E,\mathcal T^1_E)=0\). The vanishing \(H^2(Y,T_Y(-\log E))=0\) then yields

\[
T^1_E
\simeq H^1(E,T_E)
\simeq H^2(Y,T_Y(-E)).
\tag{ER30}
\]

Thus an abstract deformation of the exceptional divisor need not contradict rigidity of the germ: it can fail to extend to its ambient neighborhood, with the exact obstruction measured by (ER30).

Finally, in the orthogonal residual case the null-conic Brauer obstruction has order two. The topology above reduces its possible integral obstruction to the two-primary part of \(T\). When \(A\) is primitive at two, \(H^3(U,\mathbf Z)[2]=0\); the exponential sequence and punctured Picard torsion then kill the holomorphic Brauer class. This still supplies only a rank-two projectivization, not a section of that projectivization. The [analytic residual analysis](general-cotangent-analytic-rigidity.md) records this remaining distinction.

The main unresolved step is still actual cotangent geometry on a rigid configuration of rational exceptional components. The results above neither transport MCM across a singular partial crepant extraction nor establish a logarithmic connection with scalar residues. They also do not replace the missing finite Jacobian detector by rational or integral link topology.
