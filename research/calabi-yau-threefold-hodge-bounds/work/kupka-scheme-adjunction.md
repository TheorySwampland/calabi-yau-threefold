# Kupka scheme adjunction

## Result

Let \(X\) be a smooth complex threefold, let \(\mathcal F\) be a codimension-one holomorphic foliation, and write \(N=N_{\mathcal F}\) for its normal line bundle. Let \(Z\) be the full singular scheme in a neighborhood of a compact union of Kupka components. Assume every point of \(Z_{\mathrm{red}}\) is Kupka: a local defining form \(\omega\) satisfies \(\omega=0\) and \(d\omega\ne0\) there. The scheme \(Z\) need not be reduced.

Then \(Z\) is a local complete intersection and

\[
\det(I_Z/I_Z^2)\simeq N^*|_Z,
\qquad
\boxed{\omega_Z\simeq(K_X\otimes N)|_Z.}
\tag{1}
\]

Consequently, if \(K_X\simeq\mathcal O_X\) and \(c_1(N)[Z]=0\), then

\[
\boxed{\chi(\mathcal O_Z)=0.}
\tag{2}
\]

This is a statement about the full nonreduced singular scheme. It does not require canonical singularities, a saddle-node classification, or a global choice of weak separatrix. It addresses compact components consisting entirely of Kupka points; it makes no assertion about closures meeting non-Kupka points.

## Local product and determinant

The Kupka product theorem gives analytic coordinates \((x_i,y_i,z_i)\) and local defining forms

\[
\omega_i=A_i(x_i,y_i)\,dx_i+B_i(x_i,y_i)\,dy_i,
\qquad
f_i=\frac{\partial B_i}{\partial x_i}-\frac{\partial A_i}{\partial y_i},
\]

where \(f_i\) is a unit near the component and \((A_i,B_i)\) has an isolated zero in the transverse plane. Thus

\[
I_Z=(A_i,B_i),\qquad d\omega_i=f_i\,dx_i\wedge dy_i,
\]

and \(A_i,B_i\) form a regular sequence. A primary reference for the local product statement is [Calvo-Andrade–Soares, Theorem 3.3(1), p. 1226](https://www.numdam.org/item/10.5802/aif.1431.pdf); see also [Calvo-Andrade, Theorem 3.2 and Theorem 3.3, pp. 825–826](https://afst.centre-mersenne.org/item/10.5802/afst.1225.pdf).

On an overlap write

\[
\omega_i=g_{ij}\omega_j,
\qquad
J_{ij}=\frac{\partial(x_i,y_i)}{\partial(x_j,y_j)}.
\]

Here \(g_{ij}\) are the transition functions of the conormal bundle \(N^*\). Coordinates \(x_i,y_i\) may depend on \(z_j\); the coefficient of \(dx_j\wedge dy_j\) is all that is needed below.

Differentiation and restriction to the *scheme* \(Z\) give

\[
d\omega_i|_Z=g_{ij}\,d\omega_j|_Z,
\]

because \(dg_{ij}\wedge\omega_j\) has coefficients in \(I_Z\). Comparing the \(dx_j\wedge dy_j\) coefficients yields

\[
f_i\det J_{ij}=g_{ij}f_j\quad\text{in }\mathcal O_Z.
\tag{3}
\]

In particular, \(J_{ij}\) is invertible near \(Z\), after shrinking the overlap. The \(dx_j,dy_j\) coefficients of the defining-form identity give

\[
\begin{pmatrix}A_i\\B_i\end{pmatrix}
=g_{ij}J_{ij}^{-T}
\begin{pmatrix}A_j\\B_j\end{pmatrix}.
\]

Therefore the change-of-generator matrix \(M_{ij}\) of \(I_Z/I_Z^2\) has determinant

\[
\det M_{ij}
=\frac{g_{ij}^2}{\det J_{ij}}
=g_{ij}\frac{f_i}{f_j}
\quad\text{in }\mathcal O_Z.
\tag{4}
\]

Let \(\overline A_i,\overline B_i\) denote the conormal generators. Equation (4) says that the frame

\[
\frac{\overline A_i\wedge\overline B_i}{f_i}
\]

transforms by \(g_{ij}\). This proves the determinant isomorphism in (1). Adjunction for the local complete intersection \(Z\subset X\) then proves the dualizing-sheaf identity. The calculation uses equality in \(\mathcal O_Z\), so nilpotents have not been discarded.

## Euler characteristic

For a proper Gorenstein curve, including a nonreduced curve, Serre duality and Riemann–Roch give

\[
\chi(\omega_Z)=-\chi(\mathcal O_Z),
\qquad
\chi(\omega_Z)=\chi(\mathcal O_Z)+\deg\omega_Z.
\]

Hence

\[
-2\chi(\mathcal O_Z)
=\deg\omega_Z
=(K_X+c_1(N))[Z].
\tag{5}
\]

The degree uses the fundamental cycle with its generic scheme multiplicities. Equation (2) follows.

In the residual situation of [Foliation Chern defect](foliation-chern-defect.md), nefness and \(c_1(N)[C]=0\) give degree zero on every supported component. Any connected part of \(C\) consisting entirely of Kupka points therefore contributes exactly zero to \(\chi(\mathcal O_C)\), regardless of its transverse multiplicity. Its local tangent sheaf is free by the same product description, so it contributes no embedded point defect either.

## Boundary of the argument

The hypothesis \(d\omega\ne0\) along the entire reduced support is essential to this proof: the units \(f_i\) are used in (3) and (4). If a saddle-node component meets a non-Kupka point, the extension of this determinant comparison acquires a divisor or a more complicated local correction. Controlling that correction, rather than the nilpotent thickness of a compact Kupka component, is the remaining issue for canonical foliations that are not everywhere simple.
