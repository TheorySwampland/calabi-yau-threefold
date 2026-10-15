# Integral monodromy bound for a nodal transition

## Result and hypothesis

Let \(X\to Z\rightsquigarrow Y\) be an actual projective Calabi–Yau threefold transition, where \(X\to Z\) is a smooth small resolution of exactly \(N>0\) nodes. Write

\[
r=\dim_{\mathbf Q}\langle[C_1],\ldots,[C_N]\rangle,\qquad
g=N-r=h^{2,1}(Y)-h^{2,1}(X).
\]

Choose a one-parameter smoothing transverse to every local node parameter, so its total space is smooth near the central fiber. Such a choice is available from the full-support smoothing relation. Let \(\delta_i\in H:=H_3(Y,\mathbf Z)/\mathrm{tors}\) be the local vanishing spheres, with compatible orientations, and define

\[
L=\sum_i\mathbf Z\delta_i,\qquad
V=(L\otimes\mathbf Q)\cap H,\qquad s=[V:L].
\]

For its integral monodromy \(T\), put

\[
d=[V:(T-I)H],\qquad D=d/s^2.
\]

Then \(D\) is a positive integer and

\[
N\leq D,\qquad r\leq D-g.
\]

Moreover the saturation index has the exact topological description

\[
s=\left|\langle[C_i]\rangle_{\mathbf Z}\cap\operatorname{Tor}H_2(X,\mathbf Z)\right|.
\]

These deductions concern the actual transition and its local spheres, rather than an abstract proposed curve configuration. They are pending independent review. They provide a bound from an additional monodromy invariant; they do not give a universal bound for that invariant.

The primary geometric inputs are the local conifold surgery and Picard–Lefschetz formula. [Lee–Lin–Wang, Theorem 1.14](https://arxiv.org/pdf/1502.03277#page=13) proves the rational curve/sphere duality; their [equation (3.4)](https://arxiv.org/pdf/1502.03277#page=27) explicitly treats smooth total space, and [Corollary 3.19](https://arxiv.org/pdf/1502.03277#page=33) identifies the monodromy Gram matrix. The integral saturation and determinant arguments below retain the torsion that their rational exact sequence does not track.

## Integral surgery sequence

Let \(M\) be the common exterior of disjoint local neighborhoods of the exceptional curves and vanishing spheres. On \(X\) the neighborhoods are \(D^4\times S^2\); on \(Y\) they are \(S^3\times D^3\). Both boundaries are \(S^3\times S^2\).

The Thom sequence for \((X,M)\) gives \(H_2(M,\mathbf Z)\simeq H_2(X,\mathbf Z)\), since its relative groups in degrees two and three vanish. The Thom sequence for \((Y,M)\) therefore contains the integral exact sequence

\[
H_3(Y,\mathbf Z)\xrightarrow{j}\mathbf Z^N
\xrightarrow{c}H_2(X,\mathbf Z)
\longrightarrow H_2(Y,\mathbf Z)\longrightarrow0.
\]

Here \(c(e_i)=[C_i]\), and \(j(\gamma)\) is the vector of intersection numbers \((\gamma\cdot\delta_i)\). The identification fixes the corresponding sphere orientations; changing one sign changes the associated coordinate consistently.

The free group \(H\) has a unimodular alternating intersection pairing. Since \(V\) is primitive, restriction \(H\to V^*\) is onto: an integral functional on \(V\) extends to \(H\), and unimodularity represents it by intersection with an element of \(H\). In a basis of \(V\), let \(A\) be the \(g\times N\) integral matrix with columns \(\delta_i\). The exact sequence now says

\[
\ker c=A^{\mathsf t}\mathbf Z^g.
\]

The nonzero Smith invariants of \(A\) and \(A^{\mathsf t}\) agree. Hence the index of \(\ker c\) in its saturation in \(\mathbf Z^N\) is \(s=[V:L]\). On the other hand, applying \(c\) identifies this saturation quotient with

\[
\operatorname{im}c\cap\operatorname{Tor}H_2(X,\mathbf Z).
\]

This proves the asserted torsion formula. In particular, \(H_2(X,\mathbf Z)\) torsion-free implies \(L=V\); no such hypothesis is imposed in the result.

## Monodromy determinant

The local spheres are disjoint, so their mutual intersections vanish. Integral Picard–Lefschetz gives, up to the harmless common sign convention,

\[
(T-I)\gamma=\sum_i(\gamma\cdot\delta_i)\delta_i,\qquad (T-I)^2=0.
\]

Since \(H\to V^*\) is onto, the map induced from \(V^*\) to \(V\) has matrix \(AA^{\mathsf t}\), and

\[
d=\det(AA^{\mathsf t}).
\]

Choose an integral basis of \(L\), write its inclusion into \(V\) as a square matrix \(P\), and write \(A=PB\). Then \(|\det P|=s\), \(B\) is integral, and its columns generate \(\mathbf Z^g\). Consequently

\[
D=\det(BB^{\mathsf t})
=\sum_{\substack{I\subset\{1,\ldots,N\}\\|I|=g}}\det(B_I)^2.
\]

Thus \(D\) is an integer; the sum is over the actual vanishing-cycle generators.

Two geometric facts constrain this matrix. First, the necessary full-support relation among exceptional curves lies in \(\ker(c\otimes\mathbf C)=\operatorname{im}(A^{\mathsf t}\otimes\mathbf C)\). Thus no column of \(A\), and hence none of \(B\), is zero. Second, for an ample divisor \(H_X\) on \(X\), the vector

\[
b=(H_X\cdot C_i)_{i=1}^N
\]

has strictly positive integral entries and annihilates every curve relation. Therefore \(Ab=0\), hence \(Bb=0\). In particular, deleting any column of \(B\) leaves its rank unchanged.

## Counting nonzero minors

Here is an elementary proof that these geometric facts force at least \(N\) nonzero maximal minors. Choose any basis of \(g\) columns and normalize it over \(\mathbf Q\), obtaining \([I_g\mid Q]\). This does not change which maximal minors are nonzero.

Form the bipartite graph whose left vertices are the basis columns, right vertices are the other columns, and edges are the nonzero entries of \(Q\). Every right vertex has an edge because its column is nonzero. Every left vertex has an edge because otherwise its corresponding entry in a full-support kernel vector would vanish. Thus every connected component has at least two vertices.

In a component with \(n_j\) vertices, take the original basis columns. Each edge gives a distinct other basis by replacing its adjacent basis column with its adjacent nonbasis column. A connected graph has at least \(n_j-1\) edges, so this component has at least \(n_j\) bases. Choices in different components combine independently. Hence the full matrix has at least \(\prod_jn_j\geq\sum_jn_j=N\) bases; for one component this is the same inequality without the product step.

Each corresponding nonzero integral minor of \(B\) has squared absolute value at least one. Cauchy–Binet therefore gives \(D\geq N\), proving the result.

## Rank one and the actual 53-node circuit

If \(g=1\), choose a primitive generator \(v\) of \(V\) and write \(\delta_i=m_iv\). Then

\[
s=\gcd_i|m_i|,\qquad
d=\sum_i m_i^2,\qquad
D=\sum_i(m_i/s)^2.
\]

The [actual 53-node circuit](schoen-fifty-three-node-circuit.md) has its unique rational exceptional-curve relation with every coefficient equal to \(1\) or \(-1\). The surgery sequence identifies that relation line with the row space of \(A\). Therefore \(m_i=\pm s\) for all 53 nodes, and

\[
d=53s^2,\qquad D=53,\qquad (r,g)=(52,1).
\]

The bound is sharp on this compact projective example, independently of whether the sphere lattice is saturated. No torsion computation for that example is needed.

More generally, every projective rank-one vanishing transition has \(N\geq2\): an ample divisor excludes a one-curve full-support relation. Define the unit-parameter integral symplectic transvection \(U(\gamma)=\gamma+(\gamma\cdot v)v\) on the primitive vector \(v\), adjusting the common sign if necessary. This terminology does not assert that \(U\) has no roots in the whole symplectic group. Then

\[
T=U^d,\qquad d\geq N\geq2.
\]

Thus its monodromy is always a proper power in the integral symplectic group. This arithmetic root need not be realizable as a geometric degeneration. In particular, requiring primitive symplectic monodromy would exclude every such projective rank-one transition, including the 53-node circuit.

## Cumulative consequence

For a chain of \(m\) actual projective nodal transitions, choose transverse smoothings and write \(D_j,r_j,g_j\) for these invariants at each step. Put \(G=\sum_jg_j\). Summing the proved inequalities gives

\[
\sum_jr_j\leq\sum_jD_j-G.
\]

Suppose, as an additional hypothesis, that every \(D_j\leq D_*\), and the terminal threefold has \((\rho,h^{2,1})\leq(R,H)\). Each nonempty nodal transition has \(g_j\geq1\), so \(m\leq G\leq H\). Therefore

\[
\rho_{\mathrm{initial}}
\leq R+D_*m-G
\leq R+(D_*-1)H.
\]

This reduces the cumulative nodal-span problem to a uniform bound on the transverse normalized determinants. It supplies no such determinant bound.

## Base change and remaining gap

Transversality of the smoothing means that each local equation has parameter of order one; the total space is smooth at the node. Such a family cannot be obtained from another nodal smoothing by a ramified base change of order greater than one. Nevertheless its monodromy can be the proper power just computed. Geometric transversality and arithmetic primitivity of \(T\) are different conditions.

For an actual base change of degree \(k\),

\[
T_k-I=k(T-I),\qquad d_k=k^g d,\qquad D_k=k^gD,
\]

while \(N,g,L,V,s\) are unchanged. More general local smoothing orders \(a_i\geq1\) replace \(AA^{\mathsf t}\) by \(A\operatorname{diag}(a_i)A^{\mathsf t}\); the bound survives, but the order-one determinant is the relevant one for the fixed nodal surgery.

The polarized rational limiting mixed Hodge structure records the isotropic vanishing space and a positive monodromy form; its integral form has precisely the finite index retained above. Nothing in this argument bounds that index uniformly. The correct additional target is a bound on the order-one determinant \(D\), not a replacement of \(T\) by an arithmetic primitive root. No unbounded family of transverse compact Calabi–Yau transitions is asserted.
