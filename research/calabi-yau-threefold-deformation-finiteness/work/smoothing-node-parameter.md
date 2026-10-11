# Marked node parameter in an algebraic smoothing

## Result

This note supplies the marked coefficient identification left open in [smoothing-zero-affine.md](smoothing-zero-affine.md), for an algebraic smoothing of the given Stanley–Reisner threefold. The new ingredients are an intrinsic leading node parameter and a contact-equivalence calculation that controls changes made at lower orders in the smoothing parameter. Different positive smoothing orders on different double planes are allowed.

Fix a uniformizer \(t\) on the base. For every coordinate double plane \(D\simeq\mathbf P^2\), there is a nonzero rational section

\[
q_D\in H^0_{\mathrm{rat}}(D,\mathcal O_D(2))
\tag{1}
\]

that is regular away from the coordinate lines. At an edge with zero transverse charge, its three-dimensional transverse toric model identifies the valuation of this section with the wall coefficient of the associated smooth complete two-dimensional fan. The lowest transverse coefficients satisfy the multiplicative joint identity. Consequently, if the residual divisors on the incident double planes vanish, the full three-dimensional shear cancels.

The algebraic upgrade from toric transverse slices to actual generic marked toric charts is proved separately in [smoothing-log-section.md](smoothing-log-section.md). This note uses that upgrade. The conclusion concerns compatibility of the original marked component and coordinate data; it does not require toric charts at coordinate vertices.

## Intrinsic parameter

Let \(D^\circ\) be the complement of the three coordinate lines in \(D\). The central fiber has an ordinary double crossing at every point of \(D^\circ\). Locally it has equation

\[
uv=0
\]

with tangential coordinates \(z=(z_1,z_2)\). A flat deformation has a formal hypersurface presentation reducing to this equation. The parameterized formal Morse lemma puts it into the form

\[
uv=g(z,t),\qquad g(z,0)=0.
\tag{2}
\]

For completeness, one first solves the two transverse critical-point equations using the invertible central Hessian, translates this critical point to the origin, and then removes higher transverse terms with the formal Morse lemma. All these changes can reduce to the identity on the central fiber. This accounts for movement of the critical locus; it does not fix that locus by assumption.

At the generic point of \(D\), write

\[
g(z,t)=t^{m_D}q_D(z)+O(t^{m_D+1}),
\qquad m_D>0,\quad q_D\neq0.
\tag{3}
\]

The order is finite because the nearby fibers are smooth. Its coefficient is rational on \(D\): computing any fixed coefficient of the formal critical value requires only finitely many algebraic operations and inversions of the invertible central transverse Hessian. Locally at every point of \(D^\circ\), the same construction is regular. Coefficients of lower order vanish identically because they vanish at the generic point. The leading coefficient therefore extends regularly throughout \(D^\circ\), although it can vanish there.

The calculation below proves that \(m_D\) and the leading coefficient are unchanged by normal-form choices that induce the identity on the central local ring. For general changes of central normal frames, the coefficient transforms by their product. It is thus a section of

\[
N_{D/X_1}\otimes N_{D/X_2},
\]

where \(X_1,X_2\simeq\mathbf P^3\) are the two components containing \(D\). Both normal bundles are \(\mathcal O_D(1)\), giving (1). This construction is independent of a chosen extension of the moving double locus.

The projective transition can also be read directly. On the coordinate patch \(X_p\neq0\), use normal coordinates \(u=X_a/X_p\) and \(v=X_b/X_p\). On the patch \(X_q\neq0\), both are divided by \(w=X_q/X_p\), so the leading node parameter is divided by \(w^2\). This is exactly the transition rule for a section of \(\mathcal O_D(2)\).

## Contact-equivalence calculation

All isomorphisms in this section fix \(t\). This is important: independently rescaling the base parameter on different charts is not an allowed change of a marked deformation.

Consider two node normal forms

\[
F=YZ-f(S,t),\qquad G=xy-g(s,t),
\]

where

\[
f(S,t)=t^m f_m(S)+O(t^{m+1}),\qquad
g(s,t)=t^r g_r(s)+O(t^{r+1}).
\]

Here \(S,s\) can be several tangential coordinates. Work formally over their function field when necessary. A marked isomorphism lifts to an invertible ambient substitution

\[
x=X(S,Y,Z,t),\quad y=W(S,Y,Z,t),\quad s=P(S,Y,Z,t).
\]

The central Jacobian is invertible, so such a lift is an ambient formal automorphism. Equality of the principal hypersurface ideals gives

\[
XW-g(P,t)=U\bigl(YZ-f(S,t)\bigr)
\tag{4}
\]

for a unit \(U\). Let

\[
\psi(S)=P(S,0,0,0),\quad
A(S)=X_Y(S,0,0,0),\quad
B(S)=W_Z(S,0,0,0).
\]

After matching the two branches, the other two central transverse derivatives vanish and \(A,B\) are units.

Set \(d=\min(m,r)\). Differentiate (4) in \(Y,Z\) and then restrict to \(Y=Z=0\). The transverse coefficient matrix is invertible modulo \(t\). The terms involving derivatives of \(g\) have order at least \(r\), and those involving \(f\) have order at least \(m\). Hence

\[
X|_{Y=Z=0},\ W|_{Y=Z=0}\in(t^d).
\]

In particular their product has order at least \(2d>d\). Restricting (4) to this axis now forces

\[
m=r,
\qquad
g_m(\psi(S))=U(S,0,0,0)f_m(S).
\]

The central mixed derivative in \(Y,Z\) identifies the remaining unit as \(AB\). Thus

\[
\boxed{g_m(\psi(S))=A(S)B(S)f_m(S).}
\tag{5}
\]

This proves the claimed normal-bundle transformation law. It also shows explicitly why translations used to eliminate lower-order terms cannot contaminate the leading smoothing parameter: their product begins strictly later in \(t\). When the central marked map is the identity, \(\psi\) is the identity and \(A=B=1\), proving independence from those elimination choices.

## Toric edge coefficient

Let \(e\) be a coordinate edge whose general transverse \(E_n\) smoothing has charge zero. The algebraic generic-chart result in [smoothing-log-section.md](smoothing-log-section.md) supplies a marked toric model after a finite extension of \(K=\mathbf C(e)\), respecting \(t\). The finite extension is harmless in the identities below.

The model gives a smooth complete two-dimensional fan with primitive rays \(v_i\) and wall relations

\[
v_{i-1}+v_{i+1}=a_i v_i.
\tag{6}
\]

One way to see this fan is to intersect the three-dimensional toric cone with the height-one hyperplane defined by the reduced Cartier central divisor. The resulting lattice polygon has smooth vertex cones because the central normalization components are affine planes. Its normal fan is therefore smooth and complete.

Near its \(i\)-th double ray, after inverting the ray coordinate \(S\), the toric equation is

\[
YZ=t^{m_i}S^{a_i},\qquad m_i>0.
\tag{7}
\]

Negative \(a_i\) are allowed in this localized equation. Apply (5) to (7) and the intrinsic node parameter on the corresponding double plane. On the central marked \(E_n\) germ, preservation of the component cycle preserves the conductor axes on each normalization plane. The first normal jets consequently have the form

\[
\psi_i(S)=\lambda_i S+O(S^2),\quad
A_i(S)=\lambda_{i-1}+O(S),\quad
B_i(S)=\lambda_{i+1}+O(S).
\]

The constants \(\lambda_i\) are nonzero elements of the extension of \(K\). Compatibility on each shared axis gives the same \(\lambda_i\) in its two adjacent planes. Equation (5) yields

\[
q_{D_i}(s)
=\lambda_{i-1}\lambda_{i+1}\lambda_i^{-a_i}
s^{a_i}(1+O(s)).
\tag{8}
\]

In particular,

\[
\operatorname{ord}_e(q_{D_i})=a_i.
\tag{9}
\]

If \(c_i\) is its lowest transverse coefficient, then

\[
c_i=\lambda_{i-1}\lambda_{i+1}\lambda_i^{-a_i}.
\tag{10}
\]

This is the previously missing marked monomial rule. The argument is applied separately to each ray and never requires the orders \(m_i\) to agree.

For every integral linear form \(\ell\) on the fan lattice, (6) and (10) imply

\[
\boxed{\prod_i c_i^{\langle\ell,v_i\rangle}=1.}
\tag{11}
\]

The coefficients \(c_i\) are defined in \(K\), so the identity obtained after the finite extension is already an identity in \(K\). This directly supplies the joint product without assuming an independently constructed global log structure.

## Residual divisor and shear

For every double plane, define \(a_{D,e}=\operatorname{ord}_e(q_D)\) at each coordinate boundary line, including lines that are themselves charged. Because \(q_D\) is regular away from those lines, its divisor has the form

\[
\operatorname{div}(q_D)
=\sum_{e\subset D}a_{D,e}e+C_D,
\qquad C_D\geq0,
\tag{12}
\]

where \(C_D\) has no coordinate line component. Taking degrees gives

\[
\kappa_D:=2-\sum_{e\subset D}a_{D,e}
=\deg C_D\geq0.
\tag{13}
\]

These residual zeros are actual charge. At a general point of a component of \(C_D\) of multiplicity \(d\), a general transverse slice has equation

\[
uv=t^{m_D}h(z,t),\qquad
\operatorname{ord}_{z=0}h(z,0)=d.
\]

For small nonzero \(t\), projection of a sufficiently small Milnor representative to a \(z\)-disk has annular fibers except at the \(d\) simple zeros of \(h(z,t)\). Each zero has the nodal fiber of Euler characteristic one. Thus the local Milnor fiber has Euler characteristic \(d\). The zeros are simple because the chosen nearby surface is smooth. This also shows that vanishing residual charge on \(D^\circ\) implies \(C_D=0\).

If \(C_D=0\), the rational section is a homogeneous coordinate monomial of total degree two, up to a constant. Around \(e=\{p,q\}\), use \(w=X_q/X_p\). Its lowest transverse coefficient is then

\[
c_i(w)=\gamma_i w^{b_i},
\qquad b_i=a_{D_i,\{p,r_i\}},
\]

with the same coefficient convention as [smoothing-zero-affine.md](smoothing-zero-affine.md#multiplicative-condition). Taking the valuation at an endpoint of \(e\) in (11) gives

\[
\sum_i b_i v_i=0.
\tag{14}
\]

The cyclic-matrix calculation in that note now supplies integral lifts of the quotient rays and cancels the entire shear along \(e\).

## Consequence for a block

Suppose a block has no positive-charge curve supported in its topological interior. Every interior double plane has \(C_D=0\), and every interior coordinate edge has zero transverse charge. Equations (13) and (14) therefore give the face transitions and edge consistency required in [smoothing-zero-affine.md](smoothing-zero-affine.md#role-of-the-vertex). Its punctured open ball acquires an integral affine structure with unit tetrahedra and a coherent developing map. The existing primitive-edge parity argument applies.

Coordinate edges on the block boundary need not be toric: their exponents in (12) are still defined, and only interior edges require the fan and joint calculation. Likewise, isolated coordinate vertices require no additional toric chart for this developing-map argument.

This proves the previously conditional compatibility step within the stated algebraic smoothing setting. Combining it with the effective charge-cycle budget and the block combinatorics is a separate bookkeeping step; this note does not recompute either established ingredient.
