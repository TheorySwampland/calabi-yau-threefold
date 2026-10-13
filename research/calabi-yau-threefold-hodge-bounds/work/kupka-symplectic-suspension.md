# A Kupka suspension with obstructed elliptic deformation

## Result

An actual codimension-one foliation, a nowhere vanishing Calabi–Yau volume form, and a compact elliptic everywhere-Kupka saddle-node curve do not suffice to split the normal sequence of nearby elliptic curves in the strong separatrix. There is a smooth quasi-projective example in which that sequence is nonsplit at every nearby regular elliptic curve. More generally, an explicit family of analytic neighborhood germs has split normal sequence and a transverse deformation obstruction at any prescribed order at least two.

These are direct constructions. They explain a genuine limitation of the proposed deformation step in [the genus-one pencil note](kupka-genus-one-pencil.md). The strong surface in the example is \(E\times\mathbf A^1\), rather than a compact surface with rational normalization. Consequently this does not settle the rational-normalization branch. An argument resolving that branch must use additional global information, such as the rational compactification and its boundary, rather than the local Kupka, Bott, and volume data alone.

The calculation below is complete as a neighborhood counterexample and remains pending independent review.

## Symplectic saddle-node symmetry

Fix \(k\ge1\). On a two-dimensional transverse chart use coordinates \(x,y\) and set

\[
\begin{aligned}
v_k&=x\bigl(1-(k+1)y^k\bigr)\frac{\partial}{\partial x}
       +y^{k+1}\frac{\partial}{\partial y},\\
W_k&=-(k+1)xy^k\frac{\partial}{\partial x}
       +y^{k+1}\frac{\partial}{\partial y}.
\end{aligned}
\tag{1}
\]

The foliation defined by \(v_k\) is a saddle-node of multiplicity \(k+1\), with strong separatrix \(y=0\). Its defining one-form is

\[
\omega_k
=x\bigl(1-(k+1)y^k\bigr)\,dy-y^{k+1}\,dx,
\qquad
d\omega_k=dx\wedge dy.
\tag{2}
\]

The identities

\[
v_k=x\frac{\partial}{\partial x}+W_k,
\qquad
[W_k,v_k]=0,
\qquad
\operatorname{div}_{dx\wedge dy}W_k=0
\tag{3}
\]

are immediate from (1). The time-\(t\) flow of \(W_k\), interpreted as a holomorphic germ along \(y=0\), is

\[
\phi_t(x,y)=
\left(
x(1-kty^k)^{(k+1)/k},\;
y(1-kty^k)^{-1/k}
\right).
\tag{4}
\]

The branches in (4) are those equal to one at \(y=0\). The flow preserves \(dx\wedge dy\), \(v_k\), and hence \(\omega_k=\iota_{v_k}(dx\wedge dy)\). It fixes \(y=0\) pointwise. Its expansions are

\[
\begin{aligned}
x'&=x-(k+1)txy^k+O(y^{2k}),\\
y'&=y+ty^{k+1}+O(y^{2k+1}).
\end{aligned}
\tag{5}
\]

The particular residue \( -(k+1)\) in (1) is essential to this simple exact symmetry. Thus the construction does not assert that every saddle-node germ has such a symmetry.

## Suspension over an elliptic curve

Let

\[
E=\mathbf C/(\mathbf Z+\tau\mathbf Z),
\qquad \operatorname{Im}\tau>0,
\]

and let \(t:\mathbf Z+\tau\mathbf Z\to\mathbf C\) be the additive character

\[
t_1=0,\qquad t_\tau=1.
\tag{6}
\]

Suspend (4) over \(E\): the transition for a lattice element \(\lambda\) is

\[
(z,x,y)\longmapsto
\bigl(z+\lambda,\phi_{t_\lambda}(x,y)\bigr).
\tag{7}
\]

For general \(k\), (7) specifies a complex manifold germ along \(E\times\{y=0\}\), with \(x\) in a small disc: it can be constructed on a finite coordinate cover of \(E\) by gluing the biholomorphism germs (4). No common invariant polydisc for the infinite lattice action is asserted. The next section gives a global algebraic realization when \(k=1\).

Both tensors

\[
\Omega=dz\wedge dx\wedge dy,
\qquad \omega_k
\tag{8}
\]

descend. In particular the canonical bundle of the neighborhood is holomorphically trivial, and \(\omega_k\) defines an integrable codimension-one foliation with trivial normal line bundle. The zero locus of \(\omega_k\) is exactly

\[
C=\{x=y=0\}\simeq E.
\]

Since \(d\omega_k=dx\wedge dy\) is nonzero there, every point of \(C\) is Kupka. The local singular ideal is \((x,y^{k+1})\), and the singular set has codimension two; thus the one-form has no divisorial factor to remove in defining the saturated foliation.

The strong surface is

\[
A=\{y=0\}\simeq E\times\Delta_x.
\]

It contains the embedded compact elliptic curves

\[
F_a=\{x=a,y=0\}\simeq E.
\tag{9}
\]

For \(a\ne0\), these curves lie in the regular locus of the foliation. The two end terms of their normal sequence are trivial:

\[
0\longrightarrow\mathcal O_{F_a}
\longrightarrow N_{F_a/X}
\longrightarrow\mathcal O_{F_a}
\longrightarrow0.
\tag{10}
\]

The Bott connection on the hypersurface normal line is trivial along \(A\setminus C\). Indeed, dividing (2) by \(x(1-(k+1)y^k)\) gives a normal equation whose first-order part along \(y=0\), for \(x\ne0\), is \(dy=0\). Its extension across \(C\) is also trivial. Thus nontrivial linear Bott holonomy is not the source of the obstruction below.

## Quasi-projective realization for multiplicity two

For \(k=1\), construct a ruled surface

\[
p:P\longrightarrow E
\]

from the suspension of \(\mathbf P^1_w\) by the translations

\[
(z,w)\longmapsto(z+\lambda,w-t_\lambda).
\tag{11}
\]

Equivalently, \(P\) is the projectivization of the rank-two extension of \(\mathcal O_E\) by itself determined by the nonzero class of \(t\). It is a smooth projective surface. Let

\[
X=\operatorname{Tot}(\Omega^1_{P/E}).
\tag{12}
\]

Since \(K_E\simeq\mathcal O_E\), the line bundle \(\Omega^1_{P/E}\) is isomorphic to \(K_P\). Therefore \(X\) is a smooth quasi-projective threefold with

\[
K_X\simeq
\pi^*(K_P\otimes(\Omega^1_{P/E})^{-1})
\simeq\mathcal O_X.
\tag{13}
\]

On the finite \(w\)-chart write the relative cotangent covector as \(\eta\,dw\). Formula (11) leaves \(\eta\) unchanged. The global local expressions

\[
\Omega=dz\wedge d\eta\wedge dw,
\qquad
\omega=d\eta+\eta\,dw
\tag{14}
\]

extend across the infinity section. To see this directly, put

\[
y=w^{-1},\qquad \eta=-xy^2.
\tag{15}
\]

Then \(\eta\,dw=x\,dy\), and (14) becomes

\[
\Omega=dz\wedge dx\wedge dy,
\qquad
\omega=x(1-2y)\,dy-y^2\,dx.
\tag{16}
\]

The transition (11) is exactly

\[
y'=\frac{y}{1-t_\lambda y},
\qquad
x'=x(1-t_\lambda y)^2,
\tag{17}
\]

as required by (4). These formulas define the saturated foliation globally; its singular set is precisely \(C\), because the coefficient of \(d\eta\) in the finite chart (14) is one. The tensors are algebraic. Indeed, the horizontal field \(\partial_z\) and the vertical translation field \(\partial_w\) descend to holomorphic vector fields on the projective ruled surface \(P\), hence are algebraic. Their canonical lifts to \(\operatorname{Tot}(K_P)\), together with the fiber Euler field, give \(v=\eta\partial_\eta-\partial_w\) and the contractions defining (14). In particular this example does not require a merely formal ambient space.

The inverse image of the infinity section is

\[
A\simeq E\times\mathbf A^1_x.
\tag{18}
\]

It is the global strong surface. The compact zero section \(P\subset X\) is the weak separatrix; it is distinct from \(A\). This compact weak surface does not provide a rational compactification of the strong one.

## Nonsplit normal sequence

For \(k=1\), differentiate (17) along \(F_a\). In the normal coordinates \((\delta x,\delta y)\), the transition matrix is

\[
\begin{pmatrix}
1&-2a\,t_\lambda\\
0&1
\end{pmatrix}.
\tag{19}
\]

Consequently the extension class of (10) is \(-2a[t]\in H^1(E,\mathcal O_E)\). The class \([t]\) is nonzero. Otherwise there would be an entire holomorphic function \(f\) on \(\mathbf C\) satisfying

\[
f(z+1)-f(z)=0,
\qquad
f(z+\tau)-f(z)=1.
\]

Its derivative would be doubly periodic, hence constant. The first equation would force that constant to be zero, contradicting the second equation.

Thus for every \(a\ne0\), sequence (10) is nonsplit and

\[
h^0(F_a,N_{F_a/X})=1.
\tag{20}
\]

Indeed, the connecting map from \(H^0(E,\mathcal O_E)\) to \(H^1(E,\mathcal O_E)\) in (10) is multiplication by its nonzero extension class and is an isomorphism. The existing pencil (9) supplies the one tangent direction. Its parameter has nonzero derivative in the local Hilbert scheme, whose tangent dimension is one by (20); hence the local Hilbert scheme is a smooth curve there, and all sufficiently small embedded deformations remain in \(A\).

At \(a=0\), the off-diagonal term vanishes. The normal bundle of the compact Kupka curve is \(\mathcal O_E\oplus\mathcal O_E\), consistently with its strong and weak eigenline splitting. This splitting at the special curve does not propagate to the neighboring regular fibers.

## Arbitrarily high transverse obstruction

For \(k\ge2\), the differential of (4) along \(F_a\) is the identity, so

\[
N_{F_a/X}\simeq\mathcal O_E\oplus\mathcal O_E.
\tag{21}
\]

Nevertheless a first-order embedded deformation with nonzero transverse derivative cannot be extended through order \(k\) when \(a\ne0\).

Here is the explicit obstruction. The suspension has a projection to \(E\). A sufficiently small embedded deformation of \(F_a\), or a formal deformation over an Artinian local base, still projects isomorphically to \(E\): its reduction does so, and the local inverse lifts. It can therefore be written in each trivializing chart as a graph

\[
x_i(z,\varepsilon)=a+\sum_{j\ge1}u_{i,j}(z)\varepsilon^j,
\qquad
y_i(z,\varepsilon)=b\varepsilon+O(\varepsilon^2).
\tag{22}
\]

The coefficient \(b\) is a global holomorphic function on \(E\), hence a constant. A transverse first derivative means \(b\ne0\).

For every order below \(k\), the transition (5) is the identity on the graph, so all corresponding coefficients of \(x_i\) glue to constants. At order \(k\), the first equation of (5) requires

\[
u_{i,k}-u_{j,k}
=-(k+1)a b^k\,t_{ij},
\tag{23}
\]

up to the harmless sign convention for the Čech cocycle. Its right side represents a nonzero class in \(H^1(E,\mathcal O_E)\) whenever \(a,b\ne0\). Equation (23) has no solution. No choice of lower coefficients changes this order-\(k\) term.

The constant graph \(x=a,y=b\varepsilon\) does exist modulo \(\varepsilon^k\), because the first discrepancy in \(x\) has degree \(k\). Thus (23) identifies the first obstruction, rather than merely an upper bound for its order. In particular:

* \(k=1\) gives the nonsplit normal extension and the first-order obstruction in (19).
* \(k=2\) gives a split normal extension with a second-order transverse obstruction.
* Every \(k>2\) gives a split normal extension with unobstructed constant transverse jets through order \(k-1\), followed by the nonzero obstruction (23).

The same argument handles a purported transverse formal arc whose first nonzero \(y\)-term is \(b\varepsilon^j\), for arbitrary \(j\ge1\): its first obstruction is \(-(k+1)ab^k[t]\) at order \(kj\). Hence no transverse formal or analytic arc of compact curves through \(F_a\), \(a\ne0\), exists. The extra first-order directions in (21) are obstructed directions of a nonreduced deformation space.

These higher-multiplicity examples are asserted as analytic neighborhood germs, in contrast to the explicit global quasi-projective model (12) for \(k=1\).

## Consequence for the remaining route

The examples retain the compact everywhere-Kupka hypothesis, torsion strong normal eigenline, a holomorphic Calabi–Yau volume, the actual foliation and its flat Bott normal connection, and a pencil of compact elliptic curves inside the strong surface. They show that none of those local features separately or together forces transverse elliptic curves to exist.

They do not retain projectivity of \(X\), rational compact normalization of \(A\), or the residual global condition that the nef foliation normal bundle has numerical dimension one and maximal nef dimension. Here the normal bundle is trivial. No counterexample to the Hodge bound, the rational-normalization result, or the proposed global residual exclusion follows.

The remaining rational case must therefore extract information from the compact rational genus-one surface and its vertical boundary, or from the global nef normal bundle. The normal-extension step cannot be filled by local Calabi–Yau and Kupka compatibility alone.
