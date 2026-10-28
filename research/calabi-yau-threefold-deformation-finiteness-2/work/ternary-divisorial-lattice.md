# Ternary divisorial support lattice

Date: 2026-10-28. Status: arithmetic deductions for actual type-III contraction data, and explicit formal tests of the singular-cubic boundary; awaiting independent review.

## Result

Fix a rank-three integral divisor lattice \(\Lambda\), its intersection cubic \(F\), and, when needed, its second-Chern functional \(\kappa\). For actual primitive divisor-to-curve contractions from smooth strict CY threefolds with these marked data, write \(E\) for the exceptional prime and \(W\) for the target Cartier pullback plane.

There are finitely many literal marked pairs \((E,W)\), hence finitely many restricted cubic and Chern pairs, in either of the following cases:

* The ternary cubic has nonzero discriminant: the plane cubic \(\{F=0\}\) is smooth.
* The cubic is a product of three independent rational linear factors.

The first case follows from the reduced-triple theorem of Cascini–Tasin, after retaining the index at most two supplied by the actual ruling curve. The second has a direct factorization argument. Neither conclusion requires a universal lower bound for \(c_2E\).

In the nonzero-discriminant case, the binary target cubic \(G=F|_{W\cap\Lambda}\) moreover satisfies

\[
\boxed{\Delta_G\ne0,\qquad
\Delta_G\mid\delta^{12}\Delta_F,
\qquad \delta\in\{1,2\}.}
\tag{1}
\]

The actual geometric consequences include finite values of \(E^3\), \(c_2E\) and the arithmetic genus of the image curve. They do not by themselves select a bounded integral nef-big class on the singular rank-two target. That distinction is handled in [divisorial face sampling](ternary-divisorial-geometry.md#face-sampling).

The singular-cubic boundary is substantive. A formal cuspidal cubic example below has fixed \((F,\kappa)\), fixed \(E^3\) and \(\kappa(E)\), and infinitely many ruling-compatible support planes and restricted Chern types. Every one of those planes nevertheless contains an integral vector of cube six with positive Chern degree. No actual CY realization of these formal data is asserted.

## Actual lattice input

Let \(B\) be the symmetric trilinear form with \(F(v)=B(v,v,v)\). The [divisorial lattice calculation](contraction-divisorial-lattice.md) supplies, for an actual primitive type-III contraction,

\[
W=\ker\ell,
\qquad
B(E,W,W)=0,
\qquad
\operatorname{rank}B_E=2,
\tag{2}
\]

where \(\ell\in\Lambda^*\) is primitive and is positive on the contracted curve ray. The actual generic ruling degree gives

\[
\ell(E)=-\delta,
\qquad \delta\in\{1,2\}.
\tag{3}
\]

Exact Cartier descent identifies the target lattice with \(W\cap\Lambda\). Thus

\[
\Lambda_0=\mathbf ZE\oplus(W\cap\Lambda)
\subset\Lambda,
\qquad [\Lambda:\Lambda_0]=\delta\le2.
\tag{4}
\]

In particular there is no further target Cartier index to choose. The exceptional class need not be primitive in \(\Lambda\); it is primitive in the displayed direct-sum lattice, which is all the argument requires.

Choose a basis \(w_1,w_2\) of \(W\cap\Lambda\). In the basis \((E,w_1,w_2)\) of \(\Lambda_0\), the cubic has the form

\[
F(tE+p)=a t^3+t^2L(p)+G(p),
\qquad
a=E^3,
\quad L(p)=3B(E,E,p),
\quad G=F|_W.
\tag{5}
\]

The missing term linear in \(t\) is precisely the vanishing in (2). This is the arithmetic reduced form; it follows from the actual contraction, regardless of smoothness of the image curve or normality of the exceptional surface.

## Nonzero discriminant

The primary arithmetic input is [Cascini–Tasin, *On the Chern numbers of a smooth threefold*, arXiv:1412.1686v2, Definition 2.9 and Proposition 3.16](https://arxiv.org/pdf/1412.1686v2). For a fixed integral ternary cubic with nonzero discriminant, its reduced triples \((a,L,G)\) form a finite set up to integral changes of the last two coordinates, retaining \(a\) and transforming \(L,G\) together. Theorem 3.1 is the higher-dimensional version. Only this arithmetic theorem is used, not the separate geometric theorem about blow-downs to smooth centers.

**Theorem.** If \(\Delta_F\ne0\), there are finitely many pairs \((E,W)\) satisfying (2)–(3). This finiteness holds in the fixed marking, before quotienting by any lattice symmetry.

**Proof.** A rank-three lattice has only finitely many sublattices of index at most two: the original lattice and the seven kernels of nonzero maps to \(\mathbf Z/2\). Thus (4) ranges over finitely many fixed lattices. Fix one of them and a basis, and let \(F_0\) be the integral cubic in that basis. Its discriminant is nonzero because the change from \(\Lambda\) is invertible over \(\mathbf Q\).

Every pair under consideration supplies a basis \((E,w_1,w_2)\) of this fixed \(\Lambda_0\). Choose the orientation of \((w_1,w_2)\) so that its matrix \(M\) has determinant one. Equation (5) is then a reduced triple associated to \(F_0\).

There is no degeneracy issue for \(G\). If the binary cubic \(G\) had a repeated projective root \([p]\), then the point \([t:p]=[0:p]\) would be singular for (5): both derivatives of \(G\) vanish there, and the \(t\)-derivative vanishes because every term involving \(t\) is divisible by \(t^2\). This would contradict \(\Delta_{F_0}\ne0\).

Choose one representative basis matrix \(M_i\) for each of the finitely many reduced-triple classes that actually occurs. For any \(M\), reduced-triple equivalence supplies \(U\in\operatorname{SL}_2(\mathbf Z)\) such that

\[
F_0\circ M\circ\operatorname{diag}(1,U)
=F_0\circ M_i.
\]

Consequently

\[
g=M\operatorname{diag}(1,U)M_i^{-1}
\in\Gamma_{F_0}
:=\{g\in\operatorname{GL}(\Lambda_0):F_0\circ g=F_0\}.
\tag{6}
\]

It carries the representative pair \((M_i\mathbf e_0,M_i\langle\mathbf e_1,\mathbf e_2\rangle)\) to \((E,W)\).

The group \(\Gamma_{F_0}\) is finite. Its projective image preserves the smooth plane cubic and its degree-three line bundle. On a smooth elliptic curve, translations preserving a degree-three line bundle form a finite subgroup contained in the three-torsion, and the origin-preserving automorphism group is finite. The kernel from linear to projective transformations consists only of scalars whose cube is one. Thus the full linear stabilizer is finite.

Equation (6) leaves finitely many literal pairs for the chosen \(\Lambda_0\). Taking the finite union over (4) proves the theorem. \(\square\)

This argument does not require a smooth Hessian curve. The discriminant condition concerns \(F=0\), not the determinant of its polar matrix. In particular the arithmetic theorem already includes smooth ternary cubics with reducible Hessian.

For finitely many integral cubic types, choose one marking for each type and apply the theorem to each. A finite collection of cubic/Chern types then gives a finite collection of the restricted pairs

\[
\left(W\cap\Lambda,\ F|_W,\ \kappa|_W\right),
\tag{7}
\]

together with their actual embedding planes, the exceptional classes and the values \(F(E),\kappa(E)\). A Chern form was not needed to obtain finiteness of \((E,W)\).

## Discriminant transfer and image genus

Let \(M\) be the matrix whose columns are \((E,w_1,w_2)\) in an original integral basis of \(\Lambda\). Then \(|\det M|=\delta\), and the transformation law for ternary cubic discriminants gives

\[
\Delta_{F\circ M}=\delta^{12}\Delta_F.
\tag{8}
\]

[Cascini–Tasin, Lemma 2.6](https://arxiv.org/pdf/1412.1686v2) says that the discriminant of the residual cubic in a reduced form divides that of the full cubic. Applied to (5), it proves (1). In particular

\[
0<|\Delta_G|\le2^{12}|\Delta_F|.
\tag{9}
\]

This provides a direct finite list of possible nonzero binary discriminants. The full reduced-triple argument is stronger: it retains the embedding plane and exceptional class, rather than only the binary cubic up to change of basis.

There is also an actual geometric consequence. The [corrected type-III Euler identity](../../calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md#the-general-identity) gives, for the reduced integral image curve \(C=f(E)\),

\[
p_a(C)=1-\frac{2F(E)+\kappa(E)}{12}.
\tag{10}
\]

Hence the theorem gives finitely many arithmetic genera in the fixed-data sector. If \(\widetilde C\to C\) is the normalization, then

\[
p_a(C)=g(\widetilde C)+\delta(C),
\]

so the normalization genus and total normalization-defect length are bounded too. This uses the actual arithmetic genus, not a replacement by the genus of a smooth conic-bundle base. The resulting bounds depend on the supplied cubic/Chern types; no universal inequality such as \(c_2E\ge-6\) is used or inferred.

## A split singular-cubic sector

Some zero-discriminant cubics also give finite literal candidates by a different argument.

**Proposition.** Suppose \(F\) is a nonzero product of three independent rational linear forms. Then the pairs satisfying (2)–(3) are finite.

**Proof.** Scale the factors to integral covectors and use them as rational coordinates \((x,y,z)\). The image lattice is a fixed finite-index sublattice

\[
L\subset\mathbf Z^3,
\qquad M\mathbf Z^3\subset L,
\qquad M=[\mathbf Z^3:L].
\]

The cubic is a nonzero scalar multiple of \(xyz\). Its rank-two polar directions have at least one zero coordinate. If two coordinates vanish, both component planes of the polar contain \(E\), contrary to (3). After a permutation, we may therefore write \(E=(a,b,0)\), where \(a,b\ne0\). Its polar quadratic is a nonzero scalar multiple of

\[
z(bx+ay).
\]

The component plane \(z=0\) contains \(E\) and cannot satisfy (3). Thus the supporting plane is \(bx+ay=0\). Let

\[
d=\gcd\{bx+ay:(x,y,z)\in L\}.
\]

Up to sign, the primitive wall functional on \(L\) is \((bx+ay)/d\). If \(g=\gcd(a,b)\), then \(g\mid d\) and \(d\mid Mg\). Equation (3) yields

\[
\frac{2|ab|}{d}\le2,
\qquad |ab|\le d\le Mg.
\]

Write \(a=gp,b=gq\), with \(p,q\) coprime and nonzero. Then

\[
g|pq|\le M,
\qquad |a|\le M,
\qquad |b|\le M.
\tag{11}
\]

There are finitely many possibilities in each of the three coordinate planes. This proves the proposition. \(\square\)

For \(F=6xyz\) in the standard lattice, (11) gives \(|a|=|b|=1\), and the support planes are among

\[
x\pm y=0,\qquad x\pm z=0,\qquad y\pm z=0.
\tag{12}
\]

Only the planes that also satisfy the geometric effectivity and nef conditions can occur as actual walls. The proposition proves finiteness of a larger arithmetic candidate set, so it applies to every actual subset. In this sector \(E^3=0\), but the conclusion is literal finiteness, not merely finiteness modulo the cubic stabilizer. The rational splitting hypothesis is essential to this particular argument.

## A cuspidal arithmetic escape

The following is a formal lattice construction, not a family of CY threefolds. It shows that the preceding conclusions cannot be extended to every singular cubic using only (2)–(3), a fixed Chern form and Riemann–Roch congruences.

Fix

\[
\Lambda=\mathbf Z^3,
\qquad
F(x,y,z)=6(y^2z-x^3),
\qquad \kappa(x,y,z)=12x.
\tag{13}
\]

The plane cubic is cuspidal, so \(\Delta_F=0\), but its polar determinant is not identically zero:

\[
B_h=
\begin{pmatrix}
-6x&0&0\\
0&2z&2y\\
0&2y&0
\end{pmatrix},
\qquad \det B_h=24xy^2.
\tag{14}
\]

Riemann–Roch integrality holds on every integral class, since

\[
\frac{F(x,y,z)}6+\frac{\kappa(x,y,z)}{12}
=y^2z-x^3+x\in\mathbf Z.
\]

For every integer \(n\ge1\), set

\[
E_n=(1,0,3n^2),
\qquad
\ell_n=-x-ny,
\qquad W_n=\ker\ell_n.
\tag{15}
\]

These satisfy

\[
\ell_n(E_n)=-1,
\qquad
B_{E_n}=\operatorname{diag}(-6,6n^2,0),
\qquad B(E_n,W_n,W_n)=0,
\tag{16}
\]

and

\[
F(E_n)=-6,
\qquad \kappa(E_n)=12,
\qquad 2F(E_n)+\kappa(E_n)=0.
\tag{17}
\]

Thus the ruling index, exceptional cube and exceptional Chern degree are fixed. Equation (17) also matches the numerical Euler identity for arithmetic genus one, although no contraction or image curve is being asserted.

These planes meet the correct positive-signature region. The integral vector

\[
v_n=(n,-1,n^3+1)\in W_n
\]

satisfies

\[
F(v_n)=6,
\quad \kappa(v_n)=12n>0,
\quad B(E_n,E_n,v_n)=-6n<0,
\quad \det B_{v_n}=24n>0.
\tag{18}
\]

The first coordinate of \(B_{v_n}\) is negative, and its lower two-by-two block has negative determinant, so its signature is \((1,2)\). Small perturbations \(v_n-\epsilon E_n\) lie on the side \(\ell_n>0\), retain positive cubic and Lorentz signature, and have positive intersection square against \(E_n\). Thus the usual local numerical sign tests do not remove these formal candidates.

Their inequivalence is visible even with \(\kappa\) retained. A lattice automorphism preserving \(\kappa\) fixes the coordinate \(x\). Preserving \(F\) then requires

\[
L_y^2L_z=y^2z.
\]

Unique factorization and unimodularity give \(L_y=\pm y\), \(L_z=z\). Therefore

\[
\Gamma_{F,\kappa}
=\{\operatorname{diag}(1,1,1),\operatorname{diag}(1,-1,1)\}.
\tag{19}
\]

Different positive integers \(n\) give inequivalent planes under this finite group.

In the integral basis \((-n,1,0),(0,0,1)\) of \(W_n\cap\Lambda\), the restrictions are

\[
G_n(u,v)=6u^2(v+n^3u),
\qquad \kappa_n(u,v)=-12nu.
\tag{20}
\]

The integral shear \(v'=v+n^3u\) makes every \(G_n\) equal to \(6u^2v'\). Thus the restricted cubics alone have one integral type. However, the content of the restricted linear form is \(12n\), invariant under every integral change of basis. The restricted cubic/Chern pairs have infinitely many types.

Equation (18) is equally important: the example does not obstruct finding a small positive integral cube on the abstract support plane, even with nonnegative Chern degree. It obstructs finite marked planes and finite restricted Chern data. It says nothing about whether \(v_n\) is nef on an actual threefold, whether \(E_n\) is effective, or whether any of these formal candidates is geometrically realizable.

## Remaining arithmetic and geometric distinction

The failure at zero discriminant is also present in the primary arithmetic literature: [Cascini–Tasin, Example 3.17](https://arxiv.org/pdf/1412.1686v2) gives a nodal ternary cubic with infinitely many reduced presentations using a Pell equation. Its subsequent realization on a smooth threefold is not a strict CY realization and is not imported into this problem. The cusp calculation above retains additional ruling and Chern data to isolate the present interface.

Nonzero determinant of the polar matrix at an ample point is therefore weaker than nonzero discriminant of \(F\). Actual CY cubics always have the first property by Hodge index; the second remains an additional hypothesis. The split-product proposition covers a specific singular sector, not every cubic whose factors become linear after a field extension.

Finally, a finite list of embedded target planes and restricted binary cubics is not yet a bound for the minimum nef-big cube on the actual target. The ample cone on that singular rank-two target is a particular sector in its plane. Further small walls on the smooth source can cut the divisorial face into a narrower sector; a low-cube vector chosen only from \(G>0\) need not belong to it. The rank-two theorem for smooth sources cannot simply be applied to this singular target.

The companion [geometric argument](ternary-divisorial-geometry.md#a-rank-three-boundary-dichotomy) uses the finite candidate planes together with additional information about the actual boundaries of divisorial faces. The present arithmetic result supplies those finite planes in the two stated sectors, and the corrected image-genus bounds, while leaving the required nef placement explicit. No unrestricted deformation-finiteness conclusion or actual zero-discriminant counterexample is claimed.

The formal cusp substitutions and polar matrices were checked by exact symbolic arithmetic using `uv` and SymPy. The Cascini–Tasin theorem is used as a primary arithmetic input at its stated scope; its proof was not independently audited.
