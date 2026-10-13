# An elliptic realization of the residual four-conifold branch

Date: 2026-10-14. The residual rank-two tuple

\[
\boxed{(\tau_d,\tau_s,\tau_{s-3d},\tau_{s-6d},\tau_d^8),
\qquad \omega(d,s)=-1}
\tag{1}
\]

does admit a polarized elliptic VHS on a five-punctured projective line. It is realized, after a geometric marking, by the rational elliptic surface

\[
\boxed{y^2+txy+y=x^3+x^2.}
\tag{2}
\]

The fiber configuration is \(I_8+4I_1\), and the monodromy image is the full \(\operatorname{SL}_2(\mathbf Z)\). In particular this is the component without torsion sections; a family with a global point of order two would not realize (1).

This proves componentwise realizability of the semisimple middle factor. It does not realize a nonsplit rank-four branch or provide compatible Hodge gluing to its adjacent component.

## Exact tuple

On the ordered basis \((d,s)\), put

\[
J_2=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad \tau_v=I+vv^tJ_2.
\]

Abbreviate the first four matrices in (1) by \(D,S,U,V\). They are

\[
D=\begin{pmatrix}1&-1\\0&1\end{pmatrix},\quad
S=\begin{pmatrix}1&0\\1&1\end{pmatrix},\quad
U=\begin{pmatrix}-2&-9\\1&4\end{pmatrix},\quad
V=\begin{pmatrix}-5&-36\\1&7\end{pmatrix}.
\tag{3}
\]

Direct multiplication gives

\[
SUV=D^{-9},\qquad DSUV=D^{-8}.
\tag{4}
\]

Thus (1) is the result of splitting the last puncture of the four-puncture tuple \((S,U,V,D^9)\) into an \(I_1\) and an \(I_8\) puncture. The proof below realizes this splitting algebraically and checks the individual new monodromies.

## The four-puncture starting surface

The [Hesse-pencil realization](period-constant-zero-outer.md#triple-leaf) already gives a polarized elliptic variation with peripheral tuple \((S_0,U_0,V_0,R_0)\) on the lattice with basis \((r,s)\), where

\[
R_0=\begin{pmatrix}1&3\\0&1\end{pmatrix},\quad
S_0=\begin{pmatrix}1&0\\-3&1\end{pmatrix},\quad
U_0=\begin{pmatrix}-2&3\\-3&4\end{pmatrix},\quad
V_0=\begin{pmatrix}-5&12\\-3&7\end{pmatrix}.
\tag{5}
\]

Enlarge this lattice by setting \(r=-3d\). The change of coordinates from \((r,s)\) to \((d,s)\) is \(C=\operatorname{diag}(-3,1)\). All four conjugates \(CTC^{-1}\) are integral, and (5) becomes exactly

\[
(S,U,V,D^9).
\tag{6}
\]

Geometrically this enlargement is the quotient of the Hesse family by a cyclic subgroup of order three. The Hesse family has its full three-torsion marked, so that subgroup is defined globally. The quotient is an algebraic elliptic family and has the induced principal polarization. The pullback of this polarization is three times the original one, agreeing with the polarization scaling used in the Hesse realization.

The primitive local widths in the enlarged lattice are \(1,1,1,9\). Its relatively minimal elliptic surface is therefore a rational elliptic surface with fibers \(I_9+3I_1\). It is extremal: the \(I_9\) root lattice has rank eight, and the Shioda–Tate formula gives Mordell–Weil rank zero.

[Miranda–Persson, Theorem 5.4, p. 550](https://www.math.colostate.edu/~miranda/preprints/Miranda-Persson1986_Article_OnExtremalRationalEllipticSurf.pdf) proves uniqueness of this extremal surface for its fiber configuration. In particular (6) is an actual geometric marking of the surface

\[
\mathcal E_0:\qquad y^2+txy+y=x^3,
\tag{7}
\]

whose discriminant \(t^3-27\) gives the three finite \(I_1\) fibers and whose fiber at infinity has type \(I_9\). This use of uniqueness concerns actual algebraic elliptic surfaces; no conjectural classification of abstract monodromy factorizations is needed.

## An algebraic splitting

Consider the one-parameter family of Weierstrass equations

\[
\mathcal E_c:\qquad y^2+txy+y=x^3+c x^2.
\tag{8}
\]

Its standard invariants are

\[
\begin{aligned}
b_2&=t^2+4c,& b_4&=t,& b_6&=1,& b_8&=c,\\
c_4&=(t^2+4c)^2-24t,\\
\Delta_c&=-ct^4+t^3-8c^2t^2+36ct-16c^3-27.
\end{aligned}
\tag{9}
\]

The polynomial discriminant and resultant are

\[
\operatorname{disc}_t(\Delta_c)=(256c^3-27)^3,
\qquad
\operatorname{Res}_t(c_4,\Delta_c)=(256c^3-27)^2.
\tag{10}
\]

For \(c\ne0\) and \(256c^3\ne27\), the discriminant has four distinct finite roots and \(c_4\) is nonzero at each, giving four \(I_1\) fibers.

At infinity put \(z=1/t\), \(X=z^2x\), and \(Y=z^3y\). Equation (8) becomes

\[
Y^2+XY+z^3Y=X^3+c z^2X^2.
\tag{11}
\]

Its local \(c_4\) is a unit. Its local discriminant is

\[
z^{12}\Delta_c(1/z)
=-cz^8+z^9-8c^2z^{10}+36cz^{11}-(16c^3+27)z^{12}.
\tag{12}
\]

Thus the fiber at infinity is \(I_8\) for \(c\ne0\), and \(I_9\) for \(c=0\). These equations use the line bundle \(\mathcal O_{\mathbf P^1}(1)\), so the relatively minimal surfaces are rational elliptic surfaces. In particular \(c=1\) gives (2), with

\[
\Delta_1=-t^4+t^3-8t^2+36t-43.
\tag{13}
\]

## Identification of both new monodromies

Take \(c\ne0\) sufficiently small. Three finite discriminant roots remain near the roots of \(t^3-27\), while the fourth approaches infinity. Choose disjoint disks around the three original finite roots and one disk around infinity. The elliptic family over the complement of those disks varies smoothly with \(c\), so its marked local system is unchanged. In particular the monodromy enclosing the last disk is still exactly \(D^9\), and the other three peripheral matrices remain \(S,U,V\).

Inside the last disk the new fibers are \(I_8\) and \(I_1\). Their monodromies have the form \(\tau_a^8\) and \(\tau_b\), for primitive integral vectors \(a,b\), and their product, in one of the two orders, is \(D^9\). The transvection trace identity gives

\[
2=\operatorname{tr}(D^9)
=\operatorname{tr}(\tau_a^8\tau_b)
=2-8\omega(a,b)^2.
\tag{14}
\]

Hence \(\omega(a,b)=0\). In a rank-two unimodular lattice, two primitive parallel vectors differ only by sign, so \(b=\pm a\). Their product is consequently \(\tau_a^9=D^9\), which forces \(a=\pm d\). Therefore the individual new monodromies are exactly

\[
\boxed{D^8\quad\text{and}\quad D.}
\tag{15}
\]

Choose the peripheral paths so that the split four-puncture tuple is \((S,U,V,D^8,D)\), then cyclically change the starting path. This gives exactly \((D,S,U,V,D^8)\), as required by (1). The two factors in (15) commute, so their local ordering causes no ambiguity.

The parameter domain

\[
\{c\in\mathbf C:c\ne0,\ 256c^3\ne27\}
\]

is connected. Along any path in it the singular fibers retain their types, and their moving peripheral loops identify the monodromy up to geometric marking. The realization for small nonzero \(c\) therefore extends to \(c=1\), proving the assertion for (2).

## Torsion and Higgs degree

The matrices \(D,S\) generate \(\operatorname{SL}_2(\mathbf Z)\), so the entire tuple has this monodromy image. More directly, a torsion class \((a,b)\in(\mathbf Q/\mathbf Z)^2\) fixed by both satisfies \(b=0\) from \(D\) and \(a=0\) from \(S\). Hence there is no nonzero torsion section. This distinguishes the realization from \(y^2=x(x^2+(t^2-a)x+1)\), which has the global point \((0,0)\) of order two.

The elliptic Hodge line has degree one. On the five-punctured base the logarithmic cotangent has degree three, so the middle Higgs map has total zero degree

\[
\deg(M^{-2}K_{\log})=3-2=1.
\tag{16}
\]

Its residues at all five multiplicative fibers are nonzero. It therefore has exactly one interior zero, counted with multiplicity. The ordinary parabolic Euler formula gives \(\dim H^1_{\mathrm{par}}=5-4=1\), consistently. Adding a constant outer Hodge pair and Tate twisting the elliptic factor gives a real CY-type component with zero outer energy and middle energy one.

Thus a monodromy kernel or failure of an everywhere invertible middle Higgs arrow cannot exclude this residual rank-two tuple: an actual polarized elliptic realization exists.

The matrix products, formulas (9)–(10), and the product-one identity in (1) were checked by one fresh exact SymPy calculation. No previous certificate was rerun.
