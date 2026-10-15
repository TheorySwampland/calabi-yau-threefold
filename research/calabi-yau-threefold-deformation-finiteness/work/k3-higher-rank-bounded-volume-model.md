# A bounded-volume model in restriction rank four

Date: 2026-10-16. Status: an explicit formal intersection-tensor counterexample. A fixed integral cubic and an even Lorentzian restriction lattice admit a common open convex cone, an integral escaping sequence of constant volume, and an irrational boundary with positive proportionality coefficient. No threefold realizing this model is constructed.

## Scope

The [rank-free nef-boundary lemma](k3-rank-free-nef-boundary.md) gives the full identity

\[
D_0^2=\lambda D_0S,\qquad \lambda>0,
\tag{1}
\]

whenever the limiting nef divisor has numerical dimension two and its nonzero restriction satisfies \(f^2=nf=0\). In restriction rank three, the earlier negative-normal argument obtains divergent lifted volumes from an additional binary cubic factorization.

The example below shows that (1), fixed integral intersection data, a common convex cone, and the Hodge signature throughout that cone do not themselves imply volume divergence in larger rank. It includes fixed positive restriction square and fixed negative pairing with the normal. The distinction is numerical: an actual anticanonical threefold has further geometric conditions.

## Integral tensor

On \(V=\mathbf R^4\), with lattice \(\mathbf Z^4\) and coordinates \((z,x,y,v)\), define

\[
\begin{aligned}
\mathcal C(z,x,y,v)
&=-z^3+3z(x^2-3y^2-v^2)
+x(x^2-3y^2-6v^2),\\
\mathcal F&=2\mathcal C.
\end{aligned}
\tag{2}
\]

Write \(ABC\) for the symmetric trilinear polarization of \(\mathcal F\), so \(A^3=\mathcal F(A)\). Every coefficient of this trilinear tensor is integral. Set

\[
S=(1,0,0,0),\qquad J=(0,1,0,0).
\]

The restriction form is

\[
G(A,B)=SAB,\qquad
G(A,A)=2(-z^2+x^2-3y^2-v^2).
\tag{3}
\]

It is even and has signature \((1,3)\). In particular,

\[
S^3=-2,\qquad J^3=G(J,J)=2.
\tag{4}
\]

The model therefore has a nondegenerate full restriction form and a negative normal square.

## Integral escape with constant volume

For \(i\ge0\), define positive integers \(x_i,y_i\) by

\[
x_i+y_i\sqrt3=(3+\sqrt3)(2+\sqrt3)^i.
\tag{5}
\]

Then \(x_i^2-3y_i^2=6\) and \(x_i\to\infty\). Put

\[
T_i=(1,x_i,y_i,1).
\]

Direct substitution gives

\[
\boxed{
T_i^2S=8,\qquad T_iS^2=-2,\qquad T_i^3=28,
\qquad ST_iJ=2x_i\longrightarrow\infty.
}
\tag{6}
\]

There is no denominator growth: all \(T_i\) are integral in the fixed lattice. Their normalized limit is

\[
\frac{T_i}{x_i}\longrightarrow
D_0=\left(0,1,\frac1{\sqrt3},0\right).
\tag{7}
\]

The ray of \(D_0\) is irrational. Its restriction square and normal pairing vanish:

\[
G(D_0,D_0)=G(S,D_0)=D_0^3=0.
\tag{8}
\]

The full tensor satisfies

\[
\boxed{D_0^2=\frac23D_0S.}
\tag{9}
\]

For example, for the unscaled cubic \(\mathcal C\), the matrix of its polarized form at \(D_0\) is

\[
Q_{D_0}=
\begin{pmatrix}
0&1&-\sqrt3&0\\
1&1&-1/\sqrt3&0\\
-\sqrt3&-1/\sqrt3&-1&0\\
0&0&0&-2
\end{pmatrix}.
\tag{10}
\]

Its radical contains \(D_0-\frac23S\), proving (9); its rank is three. Moreover

\[
D_0^2A=\frac43(x-\sqrt3\,y)>0
\tag{11}
\]

whenever \(x>\sqrt3|y|\). Thus \(D_0^2\ne0\), as required for the numerical-dimension-two analogue.

The formal opposite-center numbers are also consistent with the smooth-center adjunction lower bound: if \(H_i\) denotes \(T_i\) in the restriction lattice and \(n=S\), then

\[
H_i^2=8,\qquad
H_i(H_i+n)=6,\qquad
(H_i+n)^2=2.
\tag{12}
\]

These are only numerical equalities; no center curve or Fano threefold is supplied.

## Common Hodge cone

The same cone works for the entire sequence:

\[
\mathcal K=
\left\{
z>0,\quad
\frac z2<v<\frac{5z}{4},\quad
x>\sqrt3|y|,\quad
\mathcal C(z,x,y,v)>0
\right\}.
\tag{13}
\]

It is open, full dimensional, and invariant under positive scaling. Every \(T_i\) is an interior point, and \(D_0\in\overline{\mathcal K}\) by (7).

First verify the Hodge signature on this whole region. For the unscaled cubic, the polarized matrix is

\[
Q_A=\frac16\operatorname{Hess}(\mathcal C)_A
=
\begin{pmatrix}
-z&x&-3y&-v\\
x&x+z&-y&-2v\\
-3y&-y&-x-3z&0\\
-v&-2v&0&-2x-z
\end{pmatrix}.
\tag{14}
\]

Put \(u=x^2-3y^2>0\). Its leading principal minors are

\[
\begin{aligned}
\Delta_1&=-z,\\
\Delta_2&=-(x^2+xz+z^2),\\
\Delta_3&=\frac13
\left(3ux+8uz+4x^2z+12xz^2+9z^3\right),\\
\Delta_4&=-\frac13P,
\end{aligned}
\tag{15}
\]

where

\[
\begin{aligned}
P={}&8zx^3+(6u-16v^2+28z^2)x^2\\
&+(19zu+36v^2z+30z^3)x\\
&+25uv^2+8uz^2+27v^2z^2+9z^4.
\end{aligned}
\tag{16}
\]

All displayed coefficients in \(P\) are positive: \(v<5z/4\) gives

\[
6u-16v^2+28z^2>6u+3z^2>0.
\]

Thus the minor signs are \((-,-,+,-)\). The successive diagonal signs in an \(LDL^{\mathsf T}\) decomposition are \((-,+,-,-)\), proving signature \((1,3)\). Scaling the tensor by two preserves the signature.

## Convexity

Consider the convex base

\[
\mathcal B=
\left\{(z,y,v):z>0,\quad z/2<v<5z/4\right\}.
\]

For each base point, view \(\mathcal C\) as a function of \(x\). At

\[
x_0=\sqrt3|y|,\qquad
x_1=\sqrt{3y^2+6v^2},
\]

its values satisfy

\[
\mathcal C(x_0)=-z^3-3zv^2-6x_0v^2<0,
\qquad
\mathcal C(x_1)=z(15v^2-z^2)>0.
\tag{17}
\]

Also \(\mathcal C_{xx}=6(x+z)>0\) for \(x\ge x_0\). There is consequently a unique root

\[
r(z,y,v)\in(x_0,x_1),
\qquad \mathcal C_x(r)>0.
\tag{18}
\]

It is smooth, and \(\mathcal K\) is its strict epigraph \(x>r(z,y,v)\).

To prove that \(r\) is convex, let \(A=(z,r,y,v)\) and take a tangent vector \(\tau\) to the root graph. Since \(\mathcal C(A)=0\),

\[
Q_A(A,A)=0,\qquad Q_A(A,\tau)=0.
\]

The form \(Q_A\) has signature \((1,3)\), by (15)–(16), so it is negative semidefinite on \(A^\perp\). Implicit differentiation in a base direction \(\eta\) gives

\[
\operatorname{Hess}(r)(\eta,\eta)
=-\frac{6Q_A(\tau,\tau)}{\mathcal C_x(A)}
\ge0.
\tag{19}
\]

Hence \(r\) is convex on \(\mathcal B\), and \(\mathcal K\) is a convex cone.

This supplies more than isolated signature checks. The usual Lorentz-form calculation makes \(\mathcal F^{1/3}\) concave on \(\mathcal K\). Homogeneity then gives positive intersections \(A^2B\) for \(A,B\in\mathcal K\). For a fixed \(A\), both \(B\) and \(C\) lie in the positive component of the form \(Q_A\); therefore \(ABC>0\) for \(A,B,C\in\mathcal K\). Taking limits gives the corresponding nonnegative intersections on the cone closure.

## Consequence for the extension

The model simultaneously has an even fixed restriction lattice, integral ample-cone candidates, a common convex cone with Hodge signature and positive mixed intersections, bounded positive restriction square, fixed negative normal pairing, and an irrational limit satisfying (9) with positive coefficient. Nevertheless its volumes remain \(28\).

It follows that the rank-three binary factorization cannot be replaced merely by the full proportionality identity and these numerical cone conditions. A higher-rank finiteness argument must establish volume divergence by an additional geometric input, or obtain the required pseudoeffectivity and contraction contradiction by another route.

This is a formal obstruction to that proof strategy. It neither realizes the cubic by a smooth projective threefold nor supplies effective sequential centers or a Calabi–Yau gluing. The applicable larger-format hypotheses are separated in [the sequential entry note](k3-higher-rank-gluing-entry.md).
