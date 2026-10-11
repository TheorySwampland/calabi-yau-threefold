# Integral vanishing cycle of a hypothetical smoothing

Date: 2026-10-12. Scope: a projective smoothing of the Stanley–Reisner threefold \(Z_r=\operatorname{Proj}\mathbf C[K_r]\) to a smooth strict Calabi–Yau threefold \(X\). Put \(v=36+7r\), \(d=210+42r\), and let \(H\) denote the extended hyperplane class. Its existence and the identities \(H^3=d\), \(c_2(X)H=12\) are established in [smoothing-picard.md](smoothing-picard.md). No smoothing is constructed in this note.

## Result

Write

\[
V^k_{\mathbf Z}=\mathbb H^k(Z_r,R\phi_f\mathbf Z)
\]

for the unshifted integral vanishing-cycle group. If \(\rho(X)=1\), the image of \(c_2(X)\) in \(V^4_{\mathbf Z}\) is a torsion class whose order is divisible by

\[
\boxed{\frac{d}{\gcd(d,12)}
=\frac{7(r+5)}{\gcd(r+5,2)}.}
\tag{1}
\]

This conclusion does not require the generic \(H\) to be primitive. If \(H^4(X,\mathbf Z)\) is torsion-free, the order in (1) is exact. More generally, writing \(H=jh\) in \(H^2(X,\mathbf Z)/\mathrm{tors}\), with \(h\) primitive and positive, gives

\[
\operatorname{tors}V^4_{\mathbf Z}
\cong\mathbf Z/(d/j)
\qquad\text{when }\rho(X)=1
\text{ and }H^4(X,\mathbf Z)\text{ is torsion-free}.
\tag{2}
\]

Thus a sequence of Picard-one smoothings would require torsion of unbounded order in global integral vanishing cycles. This is a necessary condition, not a nonsmoothability proof. No bound on that torsion is presently established for \(K_r\). In fact, the elementary degeneration of a quintic to five coordinate hyperplanes has \(\operatorname{tors}V^4_{\mathbf Z}=\mathbf Z/5\); even a simple normal crossing Stanley–Reisner central fiber does not make these global groups torsion-free. Edgewise subdivision and Veronese embedding strengthen this to a sequence of smoothable Stanley–Reisner 3-spheres with unbounded torsion and unbounded Chern-class order. In that comparison sequence \(c_2H=50k\), so it does not remove the possible importance of the fixed value 12 for \(K_r\).

## Integral central cohomology

The following calculation applies to any triangulated 3-sphere \(K\), with \(v\) vertices and \(d\) tetrahedra. Cover \(Z=\operatorname{Proj}\mathbf C[K]\) by its coordinate \(\mathbf P^3\) components. Their intersection complex gives the integral spectral sequence

\[
E_1^{p,q}=\bigoplus_{F_0<\cdots<F_p}
H^q\bigl(\mathbf P^{|F_0\cap\cdots\cap F_p|-1},\mathbf Z\bigr)
\Longrightarrow H^{p+q}(Z,\mathbf Z),
\]

with empty intersections omitted. The row identifications in [smoothing-topology.md](smoothing-topology.md#central-cohomology) hold integrally: the four even rows are the cochain complexes of \(S^3\), \(S^3\) minus its vertices, \(S^3\) minus its 1-skeleton, and the discrete set of tetrahedra. Alexander duality shows that every \(E_2\) group is free abelian. After tensoring with \(\mathbf Q\), all later differentials vanish by their distinct source and target weights. Inductively, their integral versions are homomorphisms between free abelian groups and therefore vanish as well.

In degree four this gives a split exact sequence of abelian groups

\[
0\longrightarrow A\longrightarrow H^4(Z,\mathbf Z)
\xrightarrow{\epsilon}\mathbf Z\longrightarrow0,
\qquad A\cong\mathbf Z^{v-1}.
\tag{3}
\]

The edge map \(\epsilon\) is restriction to the components, whose image is the diagonal copy of \(\mathbf Z\) in \(\bigoplus_FH^4(\mathbf P^3_F,\mathbf Z)\). Since \(H^2=c_1(\mathcal O_Z(1))^2\) restricts to the degree-four generator on every component, \(\epsilon(H^2)=1\). In particular

\[
H^4(Z,\mathbf Z)=\mathbf Z H^2\oplus A,
\qquad A\otimes\mathbf Q=W_2H^4(Z,\mathbf Q).
\tag{4}
\]

The lattice \(A\) is saturated. Equation (4) is an integral group splitting with the stated weight-two kernel; it does not require a splitting of arbitrary mixed Hodge structures. The same spectral sequence gives

\[
H^5(Z,\mathbf Z)\cong\mathbf Z^{d+1}.
\tag{5}
\]

## Specialization image

Let \(\operatorname{sp}_4:H^4(Z_r,\mathbf Z)\to H^4(X,\mathbf Z)\) be integral specialization. On the free target put

\[
L_4=H^4(X,\mathbf Z)/\mathrm{tors},
\qquad \overline{H^2}=H^2\bmod\mathrm{tors}.
\]

The limit structure on rational \(H^4(X)\) is pure of weight four, as proved in [smoothing-topology.md](smoothing-topology.md#vanishing-cycle). Specialization is a morphism of mixed Hodge structures, so it kills \(A\otimes\mathbf Q\). Its integral image on \(A\) can be torsion; no assertion that it vanishes in a torsion target is needed. Naturality of the extended hyperplane class and (4) give the exact free-lattice image

\[
\boxed{\operatorname{im}\bigl(H^4(Z_r,\mathbf Z)
\xrightarrow{\operatorname{sp}_4}L_4\bigr)
=\mathbf Z\overline{H^2}.}
\tag{6}
\]

Write \(C=\operatorname{coker}(\operatorname{sp}_4)\). Projection to the free lattice induces

\[
0\longrightarrow
\frac{\operatorname{tors}H^4(X,\mathbf Z)}
{\operatorname{tors}H^4(X,\mathbf Z)\cap\operatorname{im}\operatorname{sp}_4}
\longrightarrow C
\longrightarrow L_4/\mathbf Z\overline{H^2}
\longrightarrow0.
\tag{7}
\]

This separates torsion already present on the smooth fiber from the new finite quotient caused by the nonsaturated specialization image.

## Vanishing-cycle quotient

The nearby/vanishing-cycle triangle gives

\[
0\longrightarrow C\longrightarrow V^4_{\mathbf Z}
\longrightarrow
\ker\bigl(H^5(Z_r,\mathbf Z)\to H^5(X,\mathbf Z)\bigr)
\longrightarrow0.
\tag{8}
\]

The last group is a subgroup of the free group (5), hence is free. Therefore

\[
\boxed{\operatorname{tors}V^4_{\mathbf Z}
\cong\operatorname{tors}C.}
\tag{9}
\]

For a strict Calabi–Yau threefold, \(H^5(X,\mathbf Q)=0\), so \(H^5(X,\mathbf Z)\) is finite and the kernel in (8) has rank \(d+1\). The argument requires neither integral vanishing of \(H^5(X)\) nor torsion-freeness of \(H^4(X)\).

## Picard-one consequence

Suppose \(\rho(X)=1\). Let \(h\) generate \(H^2(X,\mathbf Z)/\mathrm{tors}\), positively oriented by \(H=jh\), \(j\geq1\). Integral Poincaré duality gives a generator \(g\) of \(L_4\) with \(\int_Xh g=1\). Then

\[
\overline{H^2}=\frac d j\,g,
\qquad
\overline{c_2(X)}=\frac{12}{j}\,g.
\tag{10}
\]

In particular \(j\mid12\); also \(j^3\mid d\) because \(h^3\) is integral. No primitivity of the generic \(H\) is inferred from the central Picard group.

Equations (7) and (10) make \(C\) a finite group with a surjection

\[
C\twoheadrightarrow\mathbf Z/(d/j),
\]

under which the class of \(c_2(X)\) maps to \(12/j\). Its image has order

\[
\frac{d/j}{\gcd(d/j,12/j)}
=\frac{d}{\gcd(d,12)}.
\tag{11}
\]

Since \(C\) injects into \(V^4_{\mathbf Z}\), this proves (1), including the assertion of divisibility of the actual order. If \(H^4(X,\mathbf Z)\) is torsion-free, the first term in (7) vanishes and \(C=\mathbf Z/(d/j)\). Equations (9)–(11) then prove (2) and the exact order of the Chern-class image.

For every \(r\geq0\), (1) is greater than one. In particular \(c_2(X)\) cannot lie in the image of central integral specialization in any Picard-one smoothing of \(Z_r\). Its rational preimage exists, since \(c_2(X)=(12/d)H^2\) modulo torsion; the obstruction is specifically integral.

## General Picard number

For arbitrary \(\rho\), let \(\delta\) be the divisibility of \(\overline{H^2}\) in the free lattice \(L_4\). Equivalently,

\[
\delta=\gcd\left\{\int_XH^2D:
D\in H^2(X,\mathbf Z)/\mathrm{tors}\right\}>0.
\]

Then

\[
L_4/\mathbf Z\overline{H^2}
\cong\mathbf Z^{\rho-1}\oplus\mathbf Z/\delta.
\]

The finite kernel in (7) implies that \(\operatorname{tors}C\), and hence \(\operatorname{tors}V^4_{\mathbf Z}\), surjects onto \(\mathbf Z/\delta\). If \(H^4(X,\mathbf Z)\) is torsion-free, that torsion group is exactly \(\mathbf Z/\delta\). However, \(c_2(X)\) need not be rationally proportional to \(H^2\) when \(\rho>1\). Its image in \(V^4_{\mathbf Z}\) can have infinite order, and (1) is not asserted in this generality.

## A smoothable example with torsion

Let \(Z\subset\mathbf P^4\) be the simple normal crossing hypersurface

\[
x_0x_1x_2x_3x_4=0.
\]

It is the Stanley–Reisner scheme of the boundary of a 4-simplex. A general pencil \(x_0x_1x_2x_3x_4+tF_5=0\), restricted to a sufficiently small disk, smooths it to a quintic threefold \(X\). Its primitive hyperplane class satisfies \(H^3=5\), and integral Lefschetz and Poincaré duality give \(H^4(X,\mathbf Z)=\mathbf Zg\), \(H^2=5g\). The calculation above therefore gives

\[
\operatorname{coker}(\operatorname{sp}_4)=\mathbf Z/5,
\qquad
\operatorname{tors}V^4_{\mathbf Z}=\mathbf Z/5.
\]

Here \(c_2H=50\), so the Chern-class image itself is zero; the nonzero global torsion still rules out a general torsion-freeness claim for Stanley–Reisner or simple normal crossing central fibers. The same example also shows why free cohomology of all central strata and all terms of their incidence complex is insufficient to make the specialization image saturated.

## Unbounded torsion under edgewise subdivision

The comparison can be strengthened from nonzero torsion to unbounded torsion within actual smoothable Stanley–Reisner schemes. Let \(\Delta=\partial\sigma^4\) be the boundary of a 4-simplex and let \(k\geq1\). Its \(k\)-fold edgewise subdivision \(K^{(k)}=\operatorname{esd}_k(\Delta)\) is again a triangulated 3-sphere, obtained by compatible regular unimodular subdivisions of the dilated tetrahedral facets.

[Brun–Römer, *Subdivisions of toric complexes*, Theorems 4.11 and 6.7](https://arxiv.org/pdf/math/0401292), identify the appropriate toric face ring with the \(k\)-th Veronese ring \(\mathbf C[\Delta]^{(k)}\), and give a weight initial ideal whose quotient is exactly \(\mathbf C[K^{(k)}]\). Thus there is a flat Gröbner degeneration

\[
\operatorname{Proj}\mathbf C[\Delta]^{(k)}
\rightsquigarrow
C_k:=\operatorname{Proj}\mathbf C[K^{(k)}].
\tag{12}
\]

The first scheme in (12) is the union of five coordinate hyperplanes embedded by \(\mathcal O(k)\). Taking the \(k\)-th Veronese of the preceding quintic family gives a flat degeneration to it from smooth quintics embedded by \(k\) times their primitive hyperplane class. Taking a Veronese preserves flatness here because each new graded component is one of the original flat graded components.

For completeness, the two steps really do produce a smoothing of \(C_k\); arbitrary chains of flat degenerations are not being assumed to compose. In their common Hilbert scheme, let \(S\) be the constructible, projective-linear-group-stable locus of smooth quintics embedded by \(\mathcal O(k)\), and let \(B\) be the first scheme in (12). The quintic family gives \(B\in\overline S\). Every nonzero member of the Gröbner family is a diagonal projective-linear translate of \(B\). Since \(\overline S\) is closed and group-stable, \(C_k\in\overline S\). Algebraic curve selection through \(C_k\), with general point in \(S\), followed by normalization and restriction to a disk, gives the asserted projective smoothing. If redundant degree-one coordinates are used to present the Veronese ring, the Hilbert scheme can be taken in that fixed larger projective space; these linear redundancies do not change either polarized scheme or the conclusion.

Write \(h\) for the primitive hyperplane class on a smooth quintic. The general fiber of this smoothing has

\[
H=kh,\qquad H^3=5k^3,\qquad c_2H=50k,
\qquad H^4(X,\mathbf Z)=\mathbf Zg,
\qquad h^2=5g,\quad c_2=50g.
\]

The central sphere has

\[
f_3(K^{(k)})=5k^3,\qquad
f_0(K^{(k)})=\frac{5k^3+25k}{6}.
\]

The first equality counts the \(k^3\) unit tetrahedra in each original facet; the second counts degree-\(k\) monomials not divisible by all five variables, or equivalently uses the quintic Hilbert polynomial. Applying (6)–(9) now gives

\[
\boxed{\operatorname{tors}V^4_{\mathbf Z}=\mathbf Z/(5k^2),
\qquad
\operatorname{ord}([c_2]\in V^4_{\mathbf Z})
=\frac{k^2}{\gcd(k^2,10)}.}
\tag{13}
\]

Both orders are unbounded, while the unpolarized smooth fibers remain in the quintic deformation class. This rules out a uniform torsion bound based only on the Stanley–Reisner sphere condition, the regular unimodularity of these facet subdivisions, or fixed smooth-fiber Hodge numbers. It also illustrates again that a primitive central hyperplane bundle can specialize to a divisible class on the smooth fiber: \(\operatorname{Pic}(C_k)=\mathbf Z[\mathcal O_{C_k}(1)]\), whereas \(H=kh\). The comparison has growing \(c_2H\), and therefore supplies no counterexample to a possible bound using \(c_2H=12\) or the particular links of \(K_r\).

## Monodromy separation

Ramified base change preserves the central scheme, the smooth fibers, and their specialization homomorphisms under the natural identification of a chosen nearby fiber. Thus it preserves the quotient (7) and the torsion in (9). In contrast, on free middle cohomology \(N\) is replaced by \(eN\) under \(t=s^e\), and the integral index of \(N^3=(T-I)^3\) is multiplied by \(e^3\). These are different integral invariants; ramification cannot create unbounded torsion in (9) for a fixed smoothing. The independent freedom of local integral polarized variations is already documented in [period-boundary.md](period-boundary.md).

To turn (1) into a nonsmoothability argument, one needs an additional upper bound on this global torsion, a restriction on the image of the Chern class, or a calculation of the integral vanishing-cycle complex for the particular smoothing component. Local torsion-free Milnor-fiber cohomology alone would not justify such a global assertion. No such extra bound is proved here.

The later [primitive Pfaffian example](smoothing-cotangent.md) rules out automatic integral extension even with primitive Picard-one polarization: the free Chern-class obstruction has order 13, so neither \(c_2\) nor \(12c_2\) extends. An lci or perfect tangent extension would imply \(H^3\mid c_2H\), but Gorenstein and Cohen–Macaulay central fibers do not supply that extension. The [local Euler identity](smoothing-chern.md) is a different unconditional consequence and still requires a global compatibility argument to bound the candidate family.
