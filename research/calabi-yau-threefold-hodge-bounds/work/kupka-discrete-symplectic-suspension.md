# Discrete symplectic suspension at zero residue

## Result

An analytic area-preserving orbital symmetry of a saddle-node need not belong to an analytic flow of such symmetries. An explicit example already occurs for the analytically normalized zero-residue saddle-node

\[
v=x\partial_x+y^{k+1}\partial_y,
\qquad k\ge1,
\qquad \sigma=dx\wedge dy.
\tag{1}
\]

For this simultaneous choice of vector field and area form, every analytic infinitesimal area-preserving orbital symmetry is zero. Nevertheless, there is a nontrivial analytic \(\mathbf Z\)-action \(\psi_n\), tangent to the identity and fixing the strong axis pointwise, preserving both the area and the foliation. Every nonidentity \(\psi_n\) has divergent formal logarithm. Its induced action on a strong transversal is exactly the \(n\)-th power of the strong holonomy of (1).

Suspending this action over an elliptic curve produces a complex threefold neighborhood with holomorphic Calabi–Yau volume, a compact everywhere-Kupka curve, and cyclic fiber holonomy given by integer powers of its strong meridian. Nearby elliptic curves in the strong surface have obstructed transverse deformation. This strengthens the local limitation in [A Kupka suspension with obstructed elliptic deformation](kupka-symplectic-suspension.md) by making the strong holonomy residue zero.

The construction and obstruction calculation below are explicit and remain pending independent review. The strong holonomy itself is analytically flow-embeddable; it is the two-dimensional symmetry logarithm that diverges. Thus this example does not realize the divergent strong-holonomy alternative in [Riccati reduction at order-two elliptic monodromy](order-two-riccati-holonomy.md). The ambient space is an analytic neighborhood germ, with no compact projective realization asserted.

## Analytic discrete action

For an integer \(n\), put \(a_n=2\pi i n\). Define

\[
J(t,z)=\int_0^z
\exp\!\left(\frac{1-(1+tw)^{-k}}{kt}\right)\,dw.
\tag{2}
\]

The apparent singularity at \(t=0\) is removable. The integrand there is \(e^w\), so

\[
J(0,z)=e^z-1,
\qquad
\partial_zJ(0,a_n)=1.
\]

For small \(t\), the integral is holomorphic in \((t,z)\) near \((0,a_n)\): choose a fixed bounded neighborhood of a path from \(0\) to \(a_n\), on which \(1+tw\ne0\). The holomorphic implicit-function theorem gives a unique germ \(z_n(t)\) with

\[
z_n(0)=a_n,
\qquad J(t,z_n(t))=0.
\]

Set

\[
F_n(y)=y+y^{k+1}z_n(y^k).
\tag{3}
\]

This is an analytic invertible germ with

\[
F_n(y)=y+a_ny^{k+1}+O(y^{2k+1}).
\tag{4}
\]

On the punctured disc write \(E(y)=\exp(-1/(ky^k))\). Substitution \(s=y+y^{k+1}w\) in (2) gives

\[
\int_y^{F_n(y)} E(s)\,ds
=E(y)y^{k+1}J(y^k,z_n(y^k))=0.
\tag{5}
\]

These integrals are taken in a small disc about \(y\) avoiding the origin, so no primitive across the essential singularity is being used. Differentiating (5) yields

\[
E(F_n(y))F_n'(y)=E(y),
\tag{6}
\]

and hence

\[
\frac{F_n''}{F_n'}+
\frac{F_n'}{F_n^{k+1}}
=\frac1{y^{k+1}}.
\tag{7}
\]

Integral additivity gives the group law

\[
F_n\circ F_m=F_{n+m}.
\tag{8}
\]

Indeed, the left side satisfies (5) by concatenating the two short paths and has expansion \(y+(a_n+a_m)y^{k+1}+O(y^{2k+1})\). The uniqueness in the implicit-function theorem at \(z=a_{n+m}\) identifies it with \(F_{n+m}\). All paths involved lie within distance \(O(|y|^{k+1})\) of \(y\), so they avoid zero for sufficiently small \(y\). In particular, \(F_0=\mathrm{id}\) and \(F_{-n}=F_n^{-1}\).

Now take the cotangent lift

\[
\psi_n(x,y)=
\left(\frac{x}{F_n'(y)},F_n(y)\right).
\tag{9}
\]

Its Jacobian is one, and (8) gives \(\psi_n\psi_m=\psi_{n+m}\). It fixes \(y=0\) pointwise and is tangent to the identity at the origin.

The foliation in (1) is defined by

\[
\omega=x\,dy-y^{k+1}\,dx.
\tag{10}
\]

Using (7), direct pullback gives

\[
\psi_n^*\omega=u_n(y)\omega,
\qquad
u_n(y)=\frac{F_n(y)^{k+1}}{y^{k+1}F_n'(y)}.
\tag{11}
\]

The apparent quotient in (11) extends as a holomorphic unit with \(u_n(0)=1\). Thus \(\psi_n\) preserves the foliation orbitally and preserves \(\sigma\) exactly. Preserving the foliation is weaker than preserving the particular vector field \(v\) or the particular form \(\omega\); the unit in (11) is retained.

## Absence of an analytic infinitesimal symmetry

Let \(W\) be a holomorphic vector field satisfying

\[
\mathcal L_W\sigma=0,
\qquad [W,v]=b v
\tag{12}
\]

for a holomorphic function \(b\). There is a holomorphic Hamiltonian \(H\) with

\[
\iota_W\sigma=dH,
\qquad
W=H_y\partial_x-H_x\partial_y.
\]

Put \(P=vH\) and \(D=\operatorname{div}_{\sigma}v=1+(k+1)y^k\). Since \(\omega=\iota_v\sigma\), Cartan's formula gives

\[
\mathcal L_W\omega=D\,dH-dP.
\]

The orbital condition in (12) makes this a multiple of \(\omega\). Evaluating it on \(v\) therefore gives

\[
vP=DP.
\tag{13}
\]

Write \(P=\sum_{j\ge0}x^jp_j(y)\). Equation (13) becomes

\[
y^{k+1}p_j'
=\bigl(1-j+(k+1)y^k\bigr)p_j.
\]

For \(j\ne1\), comparison of the lowest nonzero power of \(y\) forces \(p_j=0\). For \(j=1\), the equation gives \(p_1=Cy^{k+1}\). Hence

\[
vH=Cxy^{k+1}.
\tag{14}
\]

Comparing powers of \(x\) again shows that \(H\) is a constant plus \(xh(y)\), where

\[
h+y^{k+1}h'=Cy^{k+1}.
\tag{15}
\]

Its unique formal solution is

\[
h(y)=C\sum_{j\ge0}(-1)^j
\left(\prod_{\ell=1}^{j}(\ell k+1)\right)
y^{(j+1)k+1}.
\tag{16}
\]

When \(C\ne0\), these coefficients grow factorially and the series has zero radius of convergence. Thus analyticity forces \(C=0\), \(H\) constant, and

\[
\boxed{W=0.}
\tag{17}
\]

This also proves that every nonidentity \(\psi_n\) has divergent formal logarithm. If its logarithm were an analytic vector field, it would satisfy (12). To justify preservation under its formal time maps, work at any finite jet order: the coefficients of \(\exp(t\log\psi_n)^*\sigma-\sigma\) and of \(\exp(t\log\psi_n)^*\omega\wedge\omega\) are polynomials in \(t\). They vanish at every integer, because integer times are iterates of \(\psi_n\). They therefore vanish identically. Differentiation at \(t=0\) gives (12), contradicting (17).

Consequently an analytic discrete symplectic orbital symmetry cannot be replaced by an analytic infinitesimal one without additional justification. The formal correction equation (15) is indeed divergent, but this does not prevent the analytic integer-time symmetries (9).

The infinitesimal vanishing also depends on the simultaneous area normalization. For example, with \(u=1+(k+1)y^k\), the holomorphic field

\[
\widetilde W=
\frac{(k+1)xy^k\partial_x-y^{k+1}\partial_y}{u}
\]

preserves \(u\,dx\wedge dy\) and the foliation of \(v\): it has Hamiltonian \(xy^{k+1}\) for that area form and satisfies \([\widetilde W,v]=-k(k+1)y^{2k}u^{-2}v\). Hence normalizing a foliation analytically does not justify replacing an independently given volume density by one in those same coordinates.

## Strong transverse action

Choose the regular transversal \(x=x_0\ne0\). After applying (9), return from \(x=x_0/F_n'(y)\) to \(x=x_0\) along the foliation by the small flow time \(\log F_n'(y)\) of \(v\).

Equation (6), together with (4), gives the exact identity

\[
\log F_n'(y)
=\frac1{kF_n(y)^k}-\frac1{ky^k}+a_n.
\tag{18}
\]

The constant is fixed by taking \(y\to0\). Under the flow of \(v\), the quantity \(y^{-k}\) decreases by \(k\) times the flow time. Thus the induced transverse germ is

\[
\rho_n(y)
=\frac{y}{(1-ka_ny^k)^{1/k}}.
\tag{19}
\]

A positive loop around the strong axis in (1) is the time-\(2\pi i\) map of \(y^{k+1}\partial_y\). Therefore

\[
\rho_n=f^n,
\qquad
f(y)=\frac{y}{(1-2\pi i k y^k)^{1/k}}.
\tag{20}
\]

The strong holonomy generator is convergent and has dual time form proportional to \(dy/y^{k+1}\), of residue zero. This must be distinguished from the divergent two-dimensional logarithm of \(\psi_n\).

## Calabi–Yau suspension

Let \(E=\mathbf C/(\mathbf Z+\tau\mathbf Z)\), with \(\operatorname{Im}\tau>0\), and choose the integral character

\[
n_1=0,
\qquad n_\tau=1.
\]

Use the transition germs

\[
(z,x,y)\longmapsto
\bigl(z+\lambda,\psi_{n_\lambda}(x,y)\bigr).
\tag{21}
\]

The group law proves the cocycle condition. As in the earlier suspension note, (21) defines a complex manifold germ on a finite cover of \(E\), with \(x,y\) sufficiently small in each chart; no common invariant polydisc for the whole lattice is asserted.

Since \(\psi_n\) is symplectic,

\[
\Omega=dz\wedge dx\wedge dy
\tag{22}
\]

descends as a nowhere vanishing holomorphic three-form. Equation (11) makes the local forms (10) define a global codimension-one foliation. Its singular set is

\[
C=\{x=y=0\}\simeq E.
\]

Moreover, \(d\omega=(1+(k+1)y^k)dx\wedge dy\) is nonzero along \(C\), so every point of \(C\) is Kupka. The strong surface is

\[
A=\{y=0\}\simeq E\times\Delta_x,
\]

and its fibers \(F_a=E\times\{a\}\), \(a\ne0\), lie in the regular foliation locus. Their full holonomy is the cyclic representation \(\lambda\mapsto f^{n_\lambda}\) from (20). The restricted foliation normal line is trivial on \(A\), since the units in (11) restrict to one.

## Transverse deformation obstruction

The leading terms of (9) are

\[
\begin{aligned}
x'&=x-(k+1)a_nxy^k+O(xy^{2k}),\\
y'&=y+a_ny^{k+1}+O(y^{2k+1}).
\end{aligned}
\tag{23}
\]

The integral cocycle \([n]\) is nonzero in \(H^1(E,\mathcal O_E)\). Otherwise an entire function \(q\) on the universal cover would satisfy \(q(z+1)-q(z)=0\) and \(q(z+\tau)-q(z)=1\). Its derivative would be doubly periodic and therefore constant; the first equality would make that constant zero, contradicting the second.

For \(k=1\), differentiating (23) along \(F_a\) gives the normal extension class

\[
-4\pi i a[n]\in H^1(E,\mathcal O_E),
\tag{24}
\]

which is nonzero for \(a\ne0\). Thus \(h^0(F_a,N_{F_a/X})=1\), with the existing pencil supplying the sole first-order direction.

For \(k\ge2\), the normal bundle of \(F_a\) splits as \(\mathcal O_E^{\oplus2}\), but there is a higher obstruction. The suspension has a projection to \(E\); any sufficiently small deformation of \(F_a\) still projects isomorphically to \(E\), and can be written as local graphs. Suppose its first nonzero transverse term is \(y=b\varepsilon^j+\cdots\), with \(b\ne0\). The coefficient \(b\) is a global holomorphic function on \(E\), hence constant. At order \(kj\), the first equation of (23) forces the \(x\)-graph coefficients to have Čech coboundary

\[
-(k+1)2\pi i\,a b^k n_{ij}.
\tag{25}
\]

This represents a nonzero class. Terms of lower order cannot change it: below this order the transition corrections vanish, and the lower graph coefficients glue to constants. Equation (25) has no solution. Hence no formal or analytic arc of compact curves transverse to \(A\) passes through \(F_a\), \(a\ne0\). For an ordinary first-order transverse displacement \(j=1\), the first obstruction occurs at order \(k\).

## Scope

The construction retains a compact elliptic everywhere-Kupka curve, a holomorphic Calabi–Yau volume, zero-residue strong holonomy, and fiber holonomy consisting of integer powers of that strong meridian. These local features do not force transverse elliptic deformation, nor do analytic symplectic transition germs force convergent ambient infinitesimal generators.

It does not construct the nonembeddable strong holonomy required by the divergent order-two branch. It also supplies neither a compact rational normalization of the strong surface nor a projective ambient threefold with nef nonabundant normal bundle. General Calabi–Yau Kupka gluing need not preserve a chosen transverse area form separately, so even a stronger theorem about such transverse symmetries would require a geometric comparison before application to the global problem. No global exclusion or Hodge bound follows from this local model.
