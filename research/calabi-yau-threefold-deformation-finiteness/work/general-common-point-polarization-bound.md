# A polarization bound at a nodal common point

Date: 2026-10-27. Status: a universal volume bound under a stated generation hypothesis, together with a bounded generation index and an exact description of the remaining basepoint obstruction in the expected-codimension common-point sector. The deductions await independent mathematical review. Neither unrestricted Fourier–Mukai partner finiteness nor bounded categorical seed coverage is proved.

## The numerical theorem

The following statement is independent of any Fourier–Mukai construction.

**Theorem.** Let \(Y\) be a smooth projective strict Calabi–Yau threefold, and let \(L\) be a nef and big line bundle. Suppose that, for an integer \(b\ge1\),

\[
L^3=2b,\qquad h^0(Y,L)=b+2.
\tag{1}
\]

If \(L\) is globally generated, then

\[
\boxed{\qquad b\le9,\qquad L^3\le18.\qquad}
\tag{2}
\]

If the morphism defined by the complete system \(|L|\) is birational onto its image, then the stronger bound \(b\le4\), hence \(L^3\le8\), holds. If \(b\ge5\), the morphism has generic degree two. The normalization \(T\) of its image has canonical Gorenstein singularities and an ample globally generated Cartier divisor \(A\) such that

\[
-K_T=2A,\qquad A^3=b,\qquad h^0(T,A)=b+2.
\tag{3}
\]

Thus the degree-two alternative is a canonical del Pezzo threefold of degree at most nine. The theorem does not assume that \(L\) is ample on the original smooth \(Y\).

## The birational case

Kawamata–Viehweg vanishing and Serre duality give

\[
H^i(Y,mL)=0\quad (i=1,2,\ m\in\mathbf Z).
\tag{4}
\]

For \(m=0\), this is strictness. For positive \(m\), use nefness and bigness; for negative \(m\), use duality and \(K_Y\simeq\mathcal O_Y\).

Assume that \(L\) is globally generated. A general complete intersection

\[
C=D_1\cap D_2,\qquad D_i\in|L|,
\tag{5}
\]

is a smooth connected curve. Bertini gives smoothness, and the Koszul sequence together with (4) gives connectedness. Adjunction and the same restriction sequences give

\[
g(C)=2b+1,\qquad
\deg(L|_C)=2b,\qquad
h^0(C,L|_C)=b.
\tag{6}
\]

If \(|L|\) is birational, then its restriction to the general \(C\) is birational onto a nondegenerate curve in \(\mathbf P^{b-1}\). The classical Castelnuovo bound for a birational linear series of degree \(d\) and dimension \(r\) is

\[
g(C)\le \binom{m}{2}(r-1)+m\epsilon,\qquad
d-1=m(r-1)+\epsilon,\quad 0\le\epsilon<r-1.
\tag{7}
\]

For a primary account of the bound and its hyperplane-section proof, see [Harris, *A bound on the geometric genus of projective varieties*, §1, pp. 36–40](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=3). The bound applies to the normalization of the image, so an embedding is not required here.

For \(b=5\), equation (7), with \(d=10,r=4\), gives \(g(C)\le9\), contrary to \(g(C)=11\). For \(b\ge6\), it gives

\[
g(C)\le b+4<2b+1.
\tag{8}
\]

Therefore the birational case has \(b\le4\). At \(b=4\), the numerical curve data are degree eight and genus nine in \(\mathbf P^3\), at Castelnuovo's bound; no existence assertion for the Fourier–Mukai construction is inferred from these data.

## The degree-two case

Let \(Z\subset\mathbf P^{b+1}\) be the image of \(|L|\), and let \(e\) be the generic degree. Since \(L\) is big and globally generated, \(\dim Z=3\). Nondegeneracy gives \(\deg Z\ge b-1\), and

\[
e\deg Z=L^3=2b.
\tag{9}
\]

For \(b\ge5\), equation (9) gives \(e\le2\), and the preceding argument excludes \(e=1\). Consequently

\[
e=2,\qquad \deg Z=b.
\tag{10}
\]

Write the Stein factorization as \(Y\xrightarrow{\varphi}W\to Z\), and let \(T\to Z\) be the normalization of \(Z\). The first morphism is birational. Its normal target \(W\) has canonical singularities, trivial dualizing sheaf, and \(R\varphi_*\mathcal O_Y=\mathcal O_W\). These are the usual crepant ample-model properties of a nef and big line bundle on a smooth Calabi–Yau threefold. Put

\[
A_W=(W\to Z)^*\mathcal O_Z(1),\qquad
A=(T\to Z)^*\mathcal O_Z(1).
\tag{11}
\]

Both are ample and globally generated, and \(\varphi^*A_W=L\). The induced map \(W\to T\) is finite of degree two, hence is the quotient by its function-field involution. In particular, \(T\) has rational singularities by [Boutot, *Singularités rationnelles et quotients par les groupes réductifs*](https://doi.org/10.1007/BF01405091). Only rationality and the resulting Cohen–Macaulay property are used at this stage; a quotient canonical divisor is not assumed to be Cartier before it is identified below.

Every section defining \(|L|\) comes from the projective image. Conversely, pullback of a section of \(A\) is a section of \(L\). Thus

\[
h^0(T,A)=b+2,\qquad A^3=b.
\tag{12}
\]

The trace map splits \(\mathcal O_T\) off the finite pushforward of \(\mathcal O_W\). Projection formula, rationality of \(\varphi\), and (4) imply

\[
H^i(T,mA)=0\quad(i=1,2,\ m\in\mathbf Z).
\tag{13}
\]

This all-integer vanishing is useful: it comes from the actual degree-two map from the canonical Calabi–Yau ample model, rather than from a classification of arbitrary varieties of almost minimal degree.

## Recovering the del Pezzo canonical class

Choose a general complete intersection \(D=A_1\cap A_2\) on \(T\), with \(A_i\in|A|\). It is smooth: a normal threefold has singular locus of dimension at most one, which a general intersection of two ample hyperplanes avoids. The same vanishing argument gives connectedness. Equation (13) gives

\[
\deg(A|_D)=b,\qquad h^0(D,A|_D)=b.
\tag{14}
\]

The morphism \(T\to Z\) is finite and birational, so its restriction to this general curve is birational. Therefore (7), now with \(d=b,r=b-1\), gives \(g(D)\le1\). Genus zero is incompatible with (14), since a degree-\(b\) line bundle on \(\mathbf P^1\) has \(b+1\) sections. Hence

\[
g(D)=1.
\tag{15}
\]

Let \(S=A_1\). The rational threefold \(T\) and its general Cartier surface section \(S\) are Cohen–Macaulay. Equation (13) gives \(H^1(S,\mathcal O_S)=0\). The two dualizing-sheaf restriction sequences are

\[
\begin{aligned}
0&\longrightarrow\omega_S
\longrightarrow\omega_S(A)
\longrightarrow\omega_D\longrightarrow0,\\
0&\longrightarrow\omega_T(A)
\longrightarrow\omega_T(2A)
\longrightarrow\omega_S(A)\longrightarrow0.
\end{aligned}
\tag{16}
\]

Serre duality and (13) give

\[
H^1(S,\omega_S)=0,\qquad
H^1(T,\omega_T(A))=0.
\tag{17}
\]

The nonzero canonical section of the genus-one curve \(D\) therefore extends first to \(S\), and then to a nonzero section of \(\omega_T(2A)\). Let \(F\) be its effective Weil zero divisor. Adjunction on the smooth curve \(D\) gives

\[
F\cdot A^2=(K_T+2A)\cdot A^2=2g(D)-2=0.
\tag{18}
\]

Since \(A\) is ample, an effective nonzero Weil divisor has positive intersection with \(A^2\). Thus \(F=0\). The rank-one reflexive sheaf \(\omega_T(2A)\) is trivial, proving

\[
K_T=-2A.
\tag{19}
\]

Now \(T\) is Gorenstein as well as rational, hence canonical; this is the characteristic-zero rational-Gorenstein criterion, for example [Kollár–Mori, *Birational Geometry of Algebraic Varieties*, Corollary 5.24](https://doi.org/10.1017/CBO9780511662560). A general member \(S\in|A|\) is a canonical Gorenstein del Pezzo surface with \(-K_S=A|_S\). Its minimal resolution is a smooth weak del Pezzo surface, so

\[
b=(-K_S)^2\le9.
\tag{20}
\]

For the minimal-resolution statement, see [Sawahara, *Cylinders in canonical del Pezzo fibrations*, §2.2](https://www.numdam.org/item/10.5802/aif.3573.pdf#page=8). The numerical bound also follows immediately by running the surface minimal model program: a smooth weak del Pezzo surface is rational, and its minimal rational model has canonical square at most nine. This proves (2) without requiring the terminal version of the del Pezzo threefold classification; canonical degree-nine cones are not silently excluded.

## Application to the actual common-point complex

Return to an actual ideal-kernel equivalence

\[
\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X)
\tag{21}
\]

between smooth projective strict Calabi–Yau threefolds, where \(\mathcal Z\to Y\) has connected reduced nodal curve fibers and smooth general fiber. Suppose every fiber contains \(x\in X\). Use the line bundle \(L=s^*\omega_f\) and rank-two bundle \(N=(s^*N_{\mathcal Z/(X\times Y)}^\vee)^\vee\) from the [common-point argument](general-curve-kernel-common-point.md).

The [source-constraint companion](general-common-point-source-constraint.md) assumes that the full maximal-minor scheme \(B\) of the gradient map has codimension two. It proves, including its scheme structure,

\[
\begin{gathered}
0\longrightarrow N^\vee\longrightarrow\mathcal O_Y^{\oplus3}
\longrightarrow I_B\otimes L\longrightarrow0,\qquad \det N=L,\\
H^i(Y,N)=(\mathbf C^3,\mathbf C,0,0),\qquad
H^1(B,\mathcal O_B)=0,\qquad L|_B\simeq\mathcal O_B,\\
b:=h^0(B,\mathcal O_B),\qquad
L^3=2b,\qquad c_2(Y)\cdot L=8b+24,\qquad h^0(Y,L)=b+2.
\end{gathered}
\tag{22}
\]

The companion also proves that \(N\) is spherical and that \(h^0(B,N_{B/Y})\le3\). Those assertions use the actual point object's deformation algebra; they do not follow for an arbitrary nodal family with a common point.

The equality \(L|_B\simeq\mathcal O_B\) is stronger than the tensor-square trivialization in the earlier broad common-point theorem. Its proof uses the new expected-codimension and cohomology hypotheses. No such trivialization of \(L\) is asserted here for a divisorial rank-drop locus.

## A uniform generation index

The full \(|L|\) need not yet be known to be free. Its square is free under (22).

Tensor the first sequence in (22) by \(L\). Rank-two duality gives \(N^\vee\otimes L\simeq N\), hence

\[
0\longrightarrow N\longrightarrow L^{\oplus3}
\longrightarrow I_B\otimes L^{\otimes2}\longrightarrow0.
\tag{23}
\]

The vanishings \(H^2(Y,N)=0\) and \(H^1(Y,L)=H^2(Y,L)=0\) give

\[
H^1(Y,I_B\otimes L^{\otimes2})=0.
\tag{24}
\]

Thus \(H^0(Y,L^{\otimes2})\to H^0(B,L^{\otimes2}|_B)\) is surjective. The actual Hessian trivializes \(L^{\otimes2}|_B\), so these sections generate along \(B\). Outside \(B\), the squares of the three minors already generate \(L^{\otimes2}\). Consequently

\[
\boxed{\quad L^{\otimes2}\text{ is globally generated.}\quad}
\tag{25}
\]

Riemann–Roch gives \(h^0(2L)=4b+4\). Since \((2L)^3=16b\), the image of \(|2L|\) is a nondegenerate threefold in \(\mathbf P^{4b+3}\), of degree at least \(4b+1\). Therefore its generic degree is at most three. This bounds the generation index and map degree, but not the volume.

## The exact remaining basepoint obstruction

Set \(A_B=H^0(B,\mathcal O_B)\), using a trivialization of \(L|_B\). From (22), the restriction map has image a hyperplane:

\[
\operatorname{im}\bigl(H^0(Y,L)\longrightarrow A_B\bigr)
=\ker\ell,\qquad 0\ne\ell\in A_B^*,
\tag{26}
\]

where \(\ell\) is determined up to a scalar. This is the actual functional supplied by the global complex.

Write \(B=\coprod B_i\) for its connected components. Each \(H^0(B_i,\mathcal O_{B_i})\) is a finite local \(\mathbf C\)-algebra, with residue functional

\[
\operatorname{ev}_i:A_B\longrightarrow\mathbf C.
\tag{27}
\]

Every closed point on \(B_i\) gives the same residue functional. Since both \(\ker\ell\) and \(\ker\operatorname{ev}_i\) are hyperplanes,

\[
\boxed{
|L|\text{ has a basepoint on }B_i
\ \Longleftrightarrow\
\ell\text{ is proportional to }\operatorname{ev}_i.
}
\tag{28}
\]

There is at most one such component. If it exists, the set-theoretic base locus is that entire component: the three minor sections generate outside \(B\), and (28) governs every point of \(B\). It is contained in one complete exceptional fiber of the semiample contraction.

Combining (2) and (28) gives a precise necessary condition for large common-point volume:

\[
\boxed{
b>9\ \Longrightarrow\
\ell\text{ is a scalar residue evaluation at one component of }B.
}
\tag{29}
\]

In particular, \(\ell\) must annihilate the nilradical and all the other local factors of \(A_B\). A general functional on \(A_B\) does not have this property, but genericity is not an available assumption on the actual Fourier–Mukai functional.

For \(b=1\), one has \(L^3=2\) directly; \(\ker\ell=0\), so \(|L|\) indeed has a base component. This small-volume case is not an exception to the conditional theorem: its \(L\) is not globally generated.

The companion describes the proposed Cayley–Bacharach strengthening exactly. The unique class in \(H^1(Y,N)\) restricts to the same \(\ell\in H^1(B,\omega_B)=A_B^*\). Its corresponding extension

\[
0\longrightarrow\omega_B\longrightarrow M_\ell
\longrightarrow\mathcal O_B\longrightarrow0
\tag{30}
\]

is acyclic precisely when multiplication

\[
A_B\longrightarrow A_B^*,\qquad a\longmapsto a\ell
\tag{31}
\]

is an isomorphism. Such a Frobenius functional cannot be a single residue evaluation when \(b>1\), and would therefore prove generation of \(L\) for all \(b>1\). Acyclicity of (30) has not been deduced from local freeness, sphericity, or the point-object deformation calculation. In particular, local freeness does not exclude a split restriction on one component. Equation (31) is an identified missing input, not an additional theorem.

## Bounded ample model in the free sector

When \(L\) is globally generated, it descends to an ample globally generated line bundle \(A_W\) on the canonical Calabi–Yau ample model \(W\). The volume bound gives \(A_W^3\le18\). The [Gallego–Purnaprajna theorem, Part 2, Theorem 1.4 and its canonical-singularity extension in the appendix](https://arxiv.org/pdf/alg-geom/9703036#page=43) makes \(3A_W\) very ample, except for \(h^0(A_W)=4\) and sectional genus three. That exception does not occur in (1): \(h^0=4\) would give \(b=2\), \(A_W^3=4\), and sectional genus five.

The embedding by \(3A_W\) has

\[
(3A_W)^3=54b\le486,\qquad
h^0(W,3A_W)=11b+6\le105,
\tag{32}
\]

and one of the finitely many Hilbert polynomials

\[
P_b(n)=9b\,n^3+(2b+6)n,\qquad 2\le b\le9.
\tag{33}
\]

Thus these canonical ample models form an algebraically bounded collection. This does not assert finiteness of their smooth crepant models.

More generally, for every bounded value of \(b\), equation (25) supplies an ample globally generated line bundle descending from \(2L\) on the ample model. Its third power, descending from \(6L\), gives the same bounded-model conclusion. In particular this covers the \(b=1\) case without assuming that \(L\) descends as a Cartier divisor.

The unresolved common-point alternatives are now narrower: a divisorial rank-drop locus, or in the codimension-two case the concentrated functional (29) with unbounded \(b\). Kernels without a common point, worse-than-nodal fibers, arbitrary complex kernels, and bounded categorical seed coverage remain separate. The fixed-source valuative problem is not reopened by this argument.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [canonical-vertex theorem](general-common-point-canonical-vertex.md) descends L to an ample Cartier class on the canonical model and places residual nongeneration at one isolated base point. The local three-minor complete intersection has a square-zero self-annihilating dual trace kernel, and the cDV structure bounds the trace-algebra embedding dimension by four. For reduced B with b≥2, the actual rational polarization map has degree two onto a threefold of minimal degree. [The trace and tangent graph](general-common-point-trace-selection.md) supplies the full Hodge splitting and the regular involution on the ample model. [Even polarization](general-common-point-even-polarization.md) shows that the surface numerics and Hilbert series admit unbounded noncanonical models, and obstructs a global smooth-conic hyperelliptic presentation in large degree. The quotient-polarization index and nonreduced B remain unresolved.
