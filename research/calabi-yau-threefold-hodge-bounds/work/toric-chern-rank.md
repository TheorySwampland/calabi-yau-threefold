# Toric Chern rank bound

## Result

Let \(\Delta\) be a four-dimensional reflexive lattice polytope, let \(V_\Delta\) be its projective Gorenstein toric Fano fourfold, and choose a toric maximal projective crepant partial desingularization
\[
\pi:\widehat V\longrightarrow V_\Delta.
\]
Let \(X\subset\widehat V\) be the smooth proper transform of a sufficiently general \(\Delta\)-regular anticanonical hypersurface. For every ample Cartier divisor \(H\) on \(X\),
\[
\boxed{\rho(X)\le c_2(X)\cdot H.}
\tag{1}
\]
In particular, fixing the very ample Chern degree bounds the Picard number uniformly within this class. The constant in (1) is independent of the polytope, its projective MPCP subdivision, and the polarization.

This is a numerical consequence derived here from the toric Chern-cycle and boundary-generation argument in Farajzadeh Tehrani's proof of Theorem 1.2. The inequality itself is not being attributed to the paper as a stated theorem. The proof below keeps the individual components of a split toric boundary divisor, which is essential when the ambient Picard group does not surject onto \(\operatorname{Pic}(X)\).

The scope is the generic toric hypersurface construction just specified. No assertion about arbitrary Calabi–Yau threefolds, arbitrary toric complete intersections, or arbitrary birational models is made.

## Effective spanning criterion

Suppose a smooth projective threefold has an equality in numerical curve classes
\[
c_2(X)=\sum_{a=1}^{s}m_a[C_a],
\qquad m_a\in\mathbf Z_{>0},
\tag{2}
\]
where the \(C_a\) are distinct irreducible curves whose classes span \(N_1(X)_{\mathbf Q}\). Then
\[
\rho(X)=\dim N_1(X)_{\mathbf Q}\le s
\le\sum_{a=1}^{s}m_a(H\cdot C_a)
=c_2(X)\cdot H,
\tag{3}
\]
because an ample Cartier divisor has positive integral degree on each irreducible curve. Very ampleness is unnecessary.

The same hypothesis implies that \(c_2(X)\) is strictly positive on the closed real nef cone away from the origin. Indeed, if \(D\) is nef and \(c_2(X)\cdot D=0\), every nonnegative summand \(m_a(D\cdot C_a)\) vanishes; the spanning condition then forces \(D\equiv0\).

The converse is not used. Strict positivity of a functional alone does not supply an integral effective representative with spanning support, so it does not establish (3).

## Smooth ambient reduction

An MPCP toric fourfold \(\widehat V\) has only isolated quotient singularities, and the generic hypersurface \(X\) avoids them. Choose a projective toric resolution
\[
q:W\longrightarrow\widehat V
\]
which is an isomorphism over the smooth locus. Its new exceptional divisors are disjoint from the inverse image of \(X\). Identify this inverse image with \(X\), now a smooth divisor in the smooth projective toric fourfold \(W\).

Write \(D_1,\ldots,D_r\) for all torus-invariant prime divisors of \(W\), including the new exceptional divisors. The toric Euler sequence gives the integral Chow identity
\[
c(T_W)=\prod_{i=1}^{r}(1+[D_i]),
\qquad
c_2(T_W)=\sum_{i<j}[D_i][D_j].
\tag{4}
\]
For the normal sequence of \(X\subset W\), put \(n=c_1(N_{X/W})\). Adjunction and \(K_X\simeq\mathcal O_X\) imply \(n=c_1(T_W)|_X\). Consequently,
\[
\begin{aligned}
c_2(T_X)
&=c_2(T_W)|_X-c_1(T_W)|_X\,n+n^2\\
&=c_2(T_W)|_X
=\sum_{i<j}[D_i|_X][D_j|_X]
\quad\text{in }\operatorname{CH}^2(X).
\end{aligned}
\tag{5}
\]
This calculation does not require \(X\) to be globally anticanonical in the further resolution \(W\). The extra exceptional divisors restrict to zero, so the resolution introduces no coefficient or denominator in (5).

The ambient smoothness and avoidance assertions follow from Batyrev's MPCP construction and regularity results; Farajzadeh Tehrani also uses precisely this further-resolution argument in the proof of Theorem 1.2, equations (3.1)–(3.2).

## Boundary component

Let
\[
B_i=D_i|_X=\sum_{\alpha\in I_i}S_\alpha
\tag{6}
\]
for each nonempty restriction, where the \(S_\alpha\) are its irreducible components. Empty restrictions are omitted. Genericity ensures transversality to the toric strata: the reduced union \(B=\bigcup_\alpha S_\alpha\) is a simple normal crossing divisor on \(X\).

In particular, each \(B_i\) is a smooth, possibly disconnected surface. Distinct components belonging to the same \(I_i\) are therefore disjoint, and
\[
S_\alpha S_\beta=0
\qquad
(\alpha,\beta\in I_i,\ \alpha\ne\beta).
\tag{7}
\]
For the familiar split divisors, there is also a direct geometric explanation. A ray through the interior of a two-dimensional face of \(\Delta^*\) maps to a one-dimensional toric stratum downstairs. The generic hypersurface meets that stratum in finitely many distinct points; the resulting surface components lie over different points and are disjoint. Batyrev gives this description in the proof of Theorem 4.4.2.

For components from distinct \(B_i\), a nonempty intersection is a proper effective curve intersection. Let \(C_1,\ldots,C_s\) be all distinct irreducible curve components occurring in these intersections. Expanding (5) using (6) produces
\[
c_2(X)=\sum_{a=1}^{s}m_a[C_a],
\qquad m_a\in\mathbf Z_{>0}.
\tag{8}
\]
Thus the remaining issue is that the support in (8) spans the curve space. The aggregated classes \([X\cap D_i\cap D_j]\) need not be used as the spanning set; the proof uses their individual irreducible components.

## Boundary generation

The classes of the individual surfaces \(S_\alpha\) span
\[
H^2(X,\mathbf Q)=N^1(X)_{\mathbf Q}.
\tag{9}
\]
This is the boundary-generation statement in the proof of Batyrev's Theorem 4.4.2, and it is recorded explicitly in Farajzadeh Tehrani's §2, after equation (2.2). One way to see the generation from Batyrev's argument is to set \(U=X\cap T\), where \(T\) is the ambient dense torus. For \(B=X\setminus U\), his compact-support calculation yields an injection
\[
H^4(X,\mathbf Q)\longrightarrow H^4(B,\mathbf Q).
\]
The dual map is the surjection from the fundamental classes of the irreducible boundary surfaces onto \(H_4(X,\mathbf Q)\); Poincaré duality gives (9).

This includes the extra classes from split restrictions in (6). Merely taking the unsplit sums \(B_i\) would discard those classes.

Choose an ample divisor \(A\) on \(X\). Hard Lefschetz gives
\[
\smile[A]:H^2(X,\mathbf Q)\xrightarrow{\sim}H^4(X,\mathbf Q).
\tag{10}
\]
By (9), both \([A]\) and an arbitrary class in \(H^2(X,\mathbf Q)\) are rational linear combinations of the \([S_\alpha]\). Therefore the products
\[
[S_\alpha][S_\beta],
\quad\text{including the squares }[S_\alpha]^2,
\tag{11}
\]
span \(H^4(X,\mathbf Q)\), hence their numerical curve classes span \(N_1(X)_{\mathbf Q}\).

## Elimination of the square

Fix a component \(S_\alpha\subset B_i\). Let \(v_i\) be the primitive ray vector corresponding to \(D_i\). Choose a character \(u\) of the ambient torus with
\[
a_i:=\langle u,v_i\rangle\ne0.
\]
The principal divisor of this character gives
\[
\sum_{j=1}^{r}a_jD_j\sim0,
\qquad a_j=\langle u,v_j\rangle.
\tag{12}
\]
Restrict to \(X\) and intersect with \(S_\alpha\). The divisors disjoint from \(X\) contribute zero. By (7), the terms from other components of \(B_i\) vanish. Hence
\[
a_i[S_\alpha]^2+
\sum_{j\ne i}a_j\sum_{\beta\in I_j}[S_\alpha][S_\beta]=0,
\]
and therefore
\[
[S_\alpha]^2=
-\frac1{a_i}\sum_{j\ne i}a_j
\sum_{\beta\in I_j}[S_\alpha][S_\beta].
\tag{13}
\]
Every term on the right is an intersection between distinct boundary components, and so is an effective sum of some of the curves \(C_a\), or zero. The coefficients in (13) are used only for a rational spanning argument; they do not alter the positive integral multiplicities in the Chern cycle (8).

Equations (10)–(13) show that the \([C_a]\) span \(N_1(X)_{\mathbf Q}\). Applying (3) to (8) proves (1).

## Limitation

The proof identifies a concrete sufficient mechanism for the fixed-Chern-degree problem: an integral effective Chern cycle with spanning support. It verifies that mechanism for generic Batyrev hypersurfaces without a cone conjecture or a bound on the polarization volume.

For a general Calabi–Yau threefold, neither numerical nonnegativity of \(c_2\) nor strict positivity on the nef cone supplies the spanning representation (2). The toric principal-divisor relation and boundary-generation theorem are the additional inputs here. No general extension of those inputs is established in this note.

## Source

* M. Farajzadeh Tehrani, *Automorphism group of Batyrev Calabi–Yau threefolds*, Manuscripta Mathematica **146** (2015), 299–306, [publisher record](https://doi.org/10.1007/s00229-014-0688-4), [author preprint](https://arxiv.org/pdf/1109.3238). Relevant locations in the ten-page preprint: Theorem 1.2 on p. 2; the MPCP setup in Proposition 2.5 on p. 4; boundary-divisor generation at the end of §2 on pp. 5–6; and the proof of Theorem 1.2, equations (3.1)–(3.2), on pp. 8–9. Its stated conclusion is positivity of \(c_2\), leading to finiteness of the automorphism group. The rank estimate (1) is the consequence proved above.
* V. V. Batyrev, *Dual polyhedra and mirror symmetry for Calabi–Yau hypersurfaces in toric varieties*, Journal of Algebraic Geometry **3** (1994), 493–535, [author preprint](https://arxiv.org/pdf/alg-geom/9310003). Relevant locations in the 44-page preprint: Theorem 2.2.9(iii) and the MPCP definition in §2.2; regularity and its behavior under toric subdivision in §3.1–§3.2; Theorem 4.2.2 and Corollary 4.2.3 on p. 21; and Theorem 4.4.2 with its boundary-component proof on pp. 26–27. The latter proof supplies both boundary generation and the description of split components over distinct points.

Status: complete derivation within the stated generic MPCP hypersurface scope; no independent review has been requested or performed for this note.
