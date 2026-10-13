# Graded differential cohomology

Research date: 2026-10-14. Status: new deductions and a precise formal obstruction, pending independent review. The graded one-form theorem in [Graded one-form connection](graded-one-form-connection.md) is an accepted input here and is not reproved.

## Result

Let \(X\) be a smooth simply connected projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(L\) be a nef line bundle with \(\nu(L)=1\) that is not semiample. Write

\[
G^p=\bigoplus_{m>0}H^0(X,\Omega_X^p\otimes L^m),
\qquad e=e(X).
\]

The accepted bound \(\dim G^1\leq1\) has the further consequence

\[
\boxed{\dim G^2\leq2.}
\tag{1}
\]

If equality holds in (1), two independent homogeneous two-forms of degrees \(a,b>0\) produce the unique one-form in degree \(a+b\). Its foliation tangent sheaf splits as

\[
\boxed{\mathcal F\simeq L^{-a}\oplus L^{-b}.}
\tag{2}
\]

Consequently its point defect is zero. Combining this with the existing persistent-curve estimate gives, for every integral ample divisor \(H\),

\[
\boxed{h^{2,1}(X)-h^{1,1}(X)\leq c_2(X)H-1.}
\tag{3}
\]

Under the additional condition that every generic point of the pure singular curve is Kupka, (2) gives \(e\geq0\). Without that additional condition, no Euler-sign conclusion is obtained here.

For the remaining case, the natural Atiyah and de Rham constructions do not turn higher twisted cohomology into sections. In fact, for every \(m\ne0\),

\[
c_1(L)\cup:
H^q(X,\Omega_X^p\otimes L^m)
\longrightarrow
H^{q+1}(X,\Omega_X^{p+1}\otimes L^m)
\quad\text{is zero}.
\tag{4}
\]

The corresponding nonzero-weight de Rham complex cancels each cohomology group against another copy of itself. Riemann–Roch, Serre duality, scalar acyclicity, and these exact sequences therefore permit \(e<0\) with no differential sections. A more detailed formal assignment below also permits one surviving one-form and its full Koszul cohomology. These assignments are not geometric examples.

## Accepted input

The numerical-dimension-one reduction in [Nef dimension one](nef-dimension-one.md) gives

\[
c_2(X)c_1(L)=0,
\qquad
H^0(X,L^m)=0\quad(m>0).
\]

[Negative twist and Bott obstruction](nef-extension-bott.md) strengthens the line-bundle vanishing to

\[
H^q(X,L^m)=0\qquad(m\ne0,\ 0\leq q\leq3).
\tag{5}
\]

The simply connected hypothesis is used in that input. [Tensor section trigger](tensor-section-trigger.md) gives absence of divisorial zeros for every nonzero positive twisted differential. [Graded one-form connection](graded-one-form-connection.md) gives \(\dim G^1\leq1\). These two section statements only need \(H^1(X,\mathcal O_X)=0\), rather than simple connectedness.

Since \(c_1(L)^2\equiv0\) and \(c_2(X)c_1(L)=0\), Riemann–Roch reads

\[
\chi(X,\Omega_X^1\otimes L^m)=-\frac e2,
\qquad
\chi(X,\Omega_X^2\otimes L^m)=\frac e2
\tag{6}
\]

for every integer \(m\). Serre duality gives

\[
H^q(X,\Omega_X^2\otimes L^m)
\simeq
H^{3-q}(X,\Omega_X^1\otimes L^{-m})^*.
\tag{7}
\]

## Two-form bound

Fix a nowhere-zero holomorphic volume form \(\Omega\). Identify \(\Omega_X^2\) with \(T_X\) by \(v\mapsto\iota_v\Omega\). For homogeneous sections \(\beta_a,\beta_b\) of degrees \(a,b\), let \(v_a,v_b\) be their corresponding twisted vector fields and define

\[
\beta_a\star\beta_b
=\iota_{v_b}\iota_{v_a}\Omega
\in H^0(X,\Omega_X^1\otimes L^{a+b}).
\tag{8}
\]

This is exterior multiplication in the vector bundle \(\bigwedge^2(\Omega_X^2)\simeq\Omega_X^1\otimes K_X\), followed by the fixed trivialization of \(K_X\). It is not ordinary exterior multiplication of differential two-forms, which would land in \(\Omega_X^4=0\). The product in (8) is nonzero precisely when the two sections are generically independent.

If every pair of nonzero homogeneous two-forms is generically collinear, the no-divisorial-zero argument identifies their saturated image lines. It forces equal degrees, and then a constant ratio, exactly as for the collinear pair in the graded one-form theorem. In this case \(\dim G^2\leq1\).

Otherwise fix an independent pair \(\beta_a,\beta_b\), and put \(\alpha=\beta_a\star\beta_b\ne0\). The unique occupied degree of \(G^1\) is then \(a+b\). For any additional homogeneous \(\gamma\) of degree \(c\), (8) and the graded one-form bound imply

\[
\beta_a\star\gamma=0\quad\text{unless }c=b,
\qquad
\beta_b\star\gamma=0\quad\text{unless }c=a.
\tag{9}
\]

If \(a\ne b\), a nonzero \(\gamma\) must have degree \(a\) or \(b\), since otherwise it would be collinear with both members of an independent pair. When \(c=a\), the first equality in (9) makes \(\gamma\) collinear with \(\beta_a\), hence a constant multiple; the case \(c=b\) is identical.

If \(a=b\), the same argument excludes every \(c\ne a\). For \(c=a\), both products in (9) are constant multiples of \(\alpha\). Subtracting the corresponding constant linear combination of \(\beta_a,\beta_b\) makes both products zero, so the remainder vanishes. Thus the entire degree-\(a\) space is their two-dimensional span. This proves (1), including both possible degree patterns.

## Split tangent sheaf

Continue with the independent pair in (8). The unique one-form \(\alpha\) defines a saturated integrable rank-two sheaf \(\mathcal F\subset T_X\), with

\[
\det\mathcal F=L^{-(a+b)}.
\]

Integrability and this determinant formula are established in [Tensor section trigger](tensor-section-trigger.md). The two vector fields give a map

\[
L^{-a}\oplus L^{-b}\longrightarrow\mathcal F.
\tag{10}
\]

On the open subset where \(\alpha\ne0\), (10) is an isomorphism. The complement has codimension at least two because \(\alpha\) has no divisorial zero. Both its source and target are reflexive: the source is locally free, and the saturated kernel \(\mathcal F\) of a map from \(T_X\) to a torsion-free rank-one sheaf is reflexive. Reflexive extension across codimension two therefore makes (10) an isomorphism on \(X\), proving (2).

Write the quotient as \(I_Z\otimes L^{a+b}\), and write \(C\) for the pure one-dimensional part of \(Z\), with punctual defect \(\lambda\). The identities in [Foliation Chern defect](foliation-chern-defect.md) give

\[
c_2(X)=c_2(\mathcal F)+[C],
\qquad
\lambda=c_3(\mathcal F),
\qquad
e=-2\chi(\mathcal O_C)-\lambda.
\]

The splitting implies \(c_2(\mathcal F)=ab\,c_1(L)^2\equiv0\) and \(c_3(\mathcal F)=0\). Consequently

\[
[C]=c_2(X),
\qquad
\lambda=0,
\qquad
e=-2\chi(\mathcal O_C).
\tag{11}
\]

The foliation is canonical by the same tensor-section input. [Persistent curve decomposition](persistent-curve-decomposition.md) then gives \(\chi(\mathcal O_C)\leq c_2(X)H-1\), proving (3). If every generic curve point is Kupka, [Persistent Kupka curve](persistent-kupka-curve.md) gives \(-2\chi(\mathcal O_C)=\operatorname{length}Q\geq0\), proving the stated conditional sign.

There is also an exact description of the untwisted Hodge groups in this split case. Put \(M=L^{a+b}\). Both \(\mathcal F\) and \(M\) are acyclic by (5). The two quotient sequences give

\[
H^0(C,M|_C)\simeq H^1(X,T_X),
\qquad
H^1(C,M|_C)\simeq H^2(X,T_X).
\tag{12}
\]

Their dimensions are respectively \(h^{2,1}(X)\) and \(h^{1,1}(X)\). Thus the split case moves the remaining Hodge contribution onto the possibly singular or nonreduced curve; it does not make that contribution vanish.

## Chern-class cup product

Statement (4) holds for any holomorphic line bundle on a complex manifold, without the nef or Calabi–Yau assumptions. Choose a smooth Hermitian metric on \(L\), with Chern curvature \(\Theta_L\). For the induced connection on \(L^m\), acting on smooth differential forms with coefficients in \(L^m\),

\[
\bar\partial D'+D'\bar\partial=m\Theta_L\wedge.
\tag{13}
\]

The connection identities are [Demailly, *Analytic Methods in Algebraic Geometry*, §3, equations (3.6)–(3.7), pp. 24–25](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/analmeth_book.pdf#page=25). If \(\bar\partial u=0\) and \(m\ne0\), then

\[
\Theta_L\wedge u=m^{-1}\bar\partial(D'u).
\]

Dolbeault theory and the curvature representative of \(c_1(L)\) prove (4). Thus the proposed cup map out of the persistent \(H^2(X,\Omega_X^1\otimes L^m)\) is already zero; it cannot eliminate that group. The case \(m=0\) is different, since division by \(m\) is unavailable and \(c_1(L)\in H^1(X,\Omega_X^1)\) is nonzero.

## Exterior Atiyah complex

The full exterior sequence makes this cancellation explicit. Let

\[
\pi:P=(L^{-1})^{\times}\longrightarrow X
\]

be the complement of the zero section, and let \(E\) be its Euler vector field. Define

\[
A_m^p=\Omega_X^p\otimes L^m,
\qquad
B_m^p=(\pi_*\Omega_P^p)_m,
\]

where the subscript denotes weight \(m\) for fiberwise scaling. For frames \(e_i=g_{ij}e_j\) of \(L\), write a point of \(P\) as \(t_i e_i^{-1}\); then \(t_i=g_{ij}t_j\). A weight-\(m\) form is locally

\[
t_i^m\left(\alpha_i+\frac{dt_i}{t_i}\wedge\beta_i\right).
\]

Its transitions are

\[
\beta_j=g_{ij}^m\beta_i,
\qquad
\alpha_j=g_{ij}^m\bigl(\alpha_i+d\log g_{ij}\wedge\beta_i\bigr).
\]

Contraction with \(E\) therefore gives the exterior Atiyah sequence

\[
0\longrightarrow A_m^p\longrightarrow B_m^p
\xrightarrow{\iota_E}A_m^{p-1}\longrightarrow0.
\tag{14}
\]

Regard a section \(\beta\) of \(A_m^{p-1}\) as a horizontal weight-\(m\) form on \(P\). For \(m\ne0\), Cartan's identity gives

\[
\iota_Ed\beta=m\beta.
\]

Consequently \(s_m(\beta)=m^{-1}d\beta\) is a canonical splitting of (14) as sheaves of \(\mathbf C\)-vector spaces. Locally it is \(\beta_i\mapsto(m^{-1}d\beta_i,\beta_i)\), and the displayed transition formulas verify that it glues. It is not \(\mathcal O_X\)-linear:

\[
s_m(f\beta)-f s_m(\beta)=m^{-1}df\wedge\beta.
\tag{15}
\]

In particular this splitting is not a holomorphic connection and does not force \(c_1(L)=0\). It does split the Čech complexes and hence the cohomology sequences. One may compute on an affine trivializing cover: all finite intersections are affine, the sheaves in (14) are locally free, and the first-order differential operator commutes with restrictions.

Under the resulting identification

\[
B_m^p\simeq A_m^p\oplus A_m^{p-1},
\qquad
(\alpha,\beta)\longmapsto\alpha+m^{-1}d\beta,
\]

the exterior derivative is simply

\[
d(\alpha,\beta)=(0,m\alpha).
\tag{16}
\]

This is also the explicit contraction of the nonzero-weight de Rham complex. Under (5), \(A_m^0=L^m\) and \(A_m^3=K_X\otimes L^m\) are acyclic. Thus every row of its cohomology spectral sequence is

\[
0\longrightarrow V_q
\xrightarrow{v\mapsto(0,mv)}W_q\oplus V_q
\xrightarrow{(w,v)\mapsto mw}W_q
\longrightarrow0,
\tag{17}
\]

where \(V_q=H^q(X,\Omega_X^1\otimes L^m)\) and \(W_q=H^q(X,\Omega_X^2\otimes L^m)\). Sequence (17) is exact for arbitrary vector spaces \(V_q,W_q\). It gives no comparison between different values of \(q\), or between their dimensions. In particular \(V_2\ne0\) forces no \(V_0\).

## Formal Euler compatibility

For any positive integer \(r\), set \(e=-2r\). At every nonzero integer \(m\), assign abstract cohomology spaces by

\[
H^2(\Omega_X^1\otimes L^m)=\mathbf C^r,
\qquad
H^1(\Omega_X^2\otimes L^m)=\mathbf C^r,
\]

and set every other twisted differential cohomology group to zero. Together with (5), these dimensions satisfy (6), (7), (17), and both graded section bounds. Hence those identities permit negative Euler characteristic with complete differential-section vanishing. They cannot by themselves prove semiampleness or an Euler sign.

One can also retain a unique positive one-form without violating the Koszul dimension constraints. This stronger compatibility calculation uses the established Koszul homology in [Persistent Kupka curve](persistent-kupka-curve.md). Put \(M=L^k\), where the unique form has degree one relative to \(M\), and consider

\[
K_m=\left[
M^m\longrightarrow\Omega_X^1\otimes M^{m+1}
\longrightarrow\Omega_X^2\otimes M^{m+2}
\longrightarrow M^{m+3}
\right]
\tag{18}
\]

in degrees zero through three. Its only cohomology sheaves are

\[
\mathcal H^2(K_m)=\omega_C\otimes M^m,
\qquad
\mathcal H^3(K_m)=\mathcal O_Z\otimes M^{m+3}.
\tag{19}
\]

For formal numerical data, choose an elliptic \(C\), trivial \(M|_C\), punctual length \(\lambda=2r\), and \((h^{1,1},h^{2,1})=(2,r+2)\). Then the accepted defect identity gives \(e=-2r\). Assign

\[
\bigl(h^q(\Omega_X^1\otimes M^j)\bigr)_{q=0}^3
=
\begin{cases}
(0,2,r+2,0),&j=0,\\
(1,1,r,0),&j=1,\\
(0,1,r+1,0),&j\ne0,1,
\end{cases}
\tag{20}
\]

and define all two-form dimensions by (7). Every twisted two-form has zero \(H^0\), and (20) has exactly one positive one-form. Every Euler characteristic is correct.

The sheaf-cohomology spectral sequence of (19) requires

\[
\bigl(\dim\mathbb H^2(K_m),\dim\mathbb H^3(K_m),
\dim\mathbb H^4(K_m)\bigr)
=(1,2r+2,1).
\tag{21}
\]

For \(m\ne0,-3\), the scalar ends in (18) are acyclic. Denote its two middle bundles by \(A_m,B_m\). The hypercohomology sequence is

\[
\begin{aligned}
0&\longrightarrow H^0(A_m)\longrightarrow H^0(B_m)
\longrightarrow\mathbb H^2(K_m)
\longrightarrow H^1(A_m)\longrightarrow H^1(B_m)\\
&\longrightarrow\mathbb H^3(K_m)
\longrightarrow H^2(A_m)\longrightarrow H^2(B_m)
\longrightarrow\mathbb H^4(K_m)
\longrightarrow H^3(A_m)\longrightarrow H^3(B_m)
\longrightarrow0.
\end{aligned}
\tag{22}
\]

The dimensions (20)–(21) satisfy (22) when the ranks of the two middle wedge maps, on \(H^1\) and \(H^2\), are respectively

\[
(0,0)\text{ ordinarily},\qquad
(1,0)\text{ at }m=-1,\qquad
(0,1)\text{ at }m=-2.
\]

At \(m=0\), the map \(H^0(\mathcal O_X)\to H^0(\Omega_X^1\otimes M)\) is an isomorphism. The possible higher differential \(H^3(\mathcal O_X)\to H^2(\Omega_X^2\otimes M^2)\) can have rank zero; the remaining terms then give (21). The case \(m=-3\) is its Serre-dual counterpart. These choices respect the self-duality \((R\Gamma K_m)^\vee\simeq R\Gamma K_{-m-3}[6]\).

This is a compatibility calculation for the displayed vector spaces, maps, dualities, and Euler identities. It does not construct a threefold, a foliation, or all of their geometric multiplication maps. It shows precisely that the graded section bound, scalar acyclicity, and Koszul dimension equations do not themselves remove the surviving one-form or the punctual defect.

## Remaining implication

The new positive conclusion is (1) and its split-sheaf consequence (2)–(3). In particular, an unbounded punctual defect can only remain in the branch \(\dim G^2\leq1\).

The Atiyah and nonzero-weight de Rham constructions supply no missing map from persistent higher cohomology to differential sections. An unconditional Euler sign or semiampleness theorem still requires geometric control of the singular curve and point defect, a new analytic estimate on higher twisted cohomology, or another source of global sections.
