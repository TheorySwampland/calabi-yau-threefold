# Nef width at a minimum-volume polarization

Date: 2026-10-28. Status: arithmetic descent criterion and geometric obstruction, awaiting independent review. No unconditional bound on the minimum nef-big cube is obtained.

## Result

Let \(X\) be a member of the [problem class](../input/56-calabi-yau-threefold-deformation-finiteness.md), let \(\Lambda=N^1(X)_{\mathbf Z}\), and let \(r=\rho(X)\ge2\). This note turns a minimum-volume ample class into a lattice-free convex body in its actual ample cone. It gives an explicit sufficient bound in Picard rank at least three if two additional estimates are supplied: a lower bound on normalized nef width and an upper bound on a divisibility-adjusted Hessian determinant.

The width estimate cannot be imported from primitivity alone. An explicit smooth strict CY3 below has primitive ample classes with normalized width tending to zero next to a big nef wall. Their cubes are not minimal; the example identifies why a useful estimate must exploit the minimum-volume condition itself.

The argument concerns actual ample and nef cones. It does not replace the cone by a component of the cubic-positive locus, nor use the earlier high-rank rational-null approximation theorem.

## Tangent lattice and descent

For an integral ample class \(L\), put

\[
d=L^3,\qquad
B_L(u,v)=Luv,\qquad
K_L=\{u\in\Lambda:L^2u=0\}.
\tag{1}
\]

The lattice \(K_L\) has rank \(n=r-1\). The Hodge index theorem makes

\[
Q_L(u,v)=-Luv
\tag{2}
\]

positive definite on \(K_L\otimes\mathbf R\).

**Lemma 1.** Suppose \(0\ne u\in K_L\) and \(L+u,L-u\) are nef. Then either \(X\) has a nonzero rational nef cube-zero class, or one of \(L+u,L-u\) is integral nef-big with cube strictly smaller than \(d\).

**Proof.** Both classes are nonzero, since \(L^2(L\pm u)=d>0\). Their cubes satisfy

\[
(L+u)^3+(L-u)^3=2d-6Q_L(u,u)<2d.
\tag{3}
\]

Nef cubes are nonnegative. If either cube is zero, it supplies the first alternative. Otherwise both classes are big and at least one cube is smaller than \(d\). ∎

Under the accepted rational numerical-semiampleness input, the cube-zero alternative gives a fibration with base dimension one or two. If both classes are ample, the lemma simply lowers the ample cube and needs no semiampleness input.

Define

\[
\mu(X)=\min\{A^3:A\text{ integral ample on }X\}.
\tag{4}
\]

This minimum exists. A minimizer \(L\) is primitive, since a proper integral division of its numerical class would remain ample and lower its cube. One has \(\eta(X)\le\mu(X)\), where \(\eta\) is the minimum integral nef-big cube. If a minimizer for \(\eta\) is ample, the two numbers agree. Otherwise the following argument uses \(\mu\); it does not identify a nef-big wall class with an ample one.

## The symmetric cone slice

Inside \(K_L\otimes\mathbf R\), set

\[
\mathcal B_L=\{u:L+u\text{ and }L-u\text{ are nef}\}.
\tag{5}
\]

This is a symmetric closed convex body with nonempty interior, because \(L\) is ample. It is bounded: equation (3) and nefness imply

\[
Q_L(u,u)\le d/3\qquad(u\in\mathcal B_L).
\tag{6}
\]

Its interior consists of the classes for which both \(L+u\) and \(L-u\) are ample. In particular, if \(L^3=\mu(X)\), Lemma 1 implies

\[
\operatorname{int}(\mathcal B_L)\cap K_L=\{0\}.
\tag{7}
\]

There may be nonzero lattice points on the boundary. These can be nef-big contraction classes of smaller cube, or cube-zero fibration classes; equation (7) does not exclude them.

Let \(R(L)\) be the inradius of \(\mathcal B_L\) for the norm \(\sqrt{Q_L}\). Thus the open ball \(Q_L(u,u)<R(L)^2\) lies in the interior. Define its scale-free version

\[
\theta(L)=\frac{R(L)}{\sqrt d}.
\tag{8}
\]

For every ample \(L\), \(0<\theta(L)\le1/\sqrt3\) by (6).

## Exact discriminant and width bound

Write

\[
a(L)=\gcd\{L^2v:v\in\Lambda\}>0,
\qquad
\Delta_L=\det(Q_L|_{K_L}).
\tag{9}
\]

Determinants are taken in integral lattice bases. Then

\[
\boxed{\Delta_L=\frac{d\,|\det B_L|}{a(L)^2}.}
\tag{10}
\]

To prove (10), choose \(w\in\Lambda\) with \(L^2w=a(L)\). A basis of \(K_L\), together with \(w\), is a basis of \(\Lambda\). The orthogonal sublattice \(\mathbf ZL\oplus K_L\) has index \(d/a(L)\). Computing its determinant first from orthogonality and then from this index gives

\[
d\,\Delta_L=\left(\frac d{a(L)}\right)^2|\det B_L|.
\]

Let \(\kappa_n\) be the Euclidean volume of the unit ball in dimension \(n\).

**Theorem 2.** If \(L^3=\mu(X)\), then

\[
\boxed{\kappa_nR(L)^n\le2^n\sqrt{\Delta_L}.}
\tag{11}
\]

Equivalently,

\[
\boxed{
d^{r-2}\le
\frac{4^{r-1}}{\kappa_{r-1}^2\theta(L)^{2r-2}}
\frac{|\det B_L|}{a(L)^2}.
}
\tag{12}
\]

**Proof.** Use Euclidean measure defined by \(Q_L\). The covolume of \(K_L\) is \(\sqrt{\Delta_L}\). If a symmetric convex body's volume is greater than \(2^n\) times the covolume, its half has volume greater than one lattice fundamental domain. The elementary fundamental-domain pigeonhole argument gives two distinct points of that half whose difference is a nonzero lattice vector. By symmetry and convexity, their difference lies in the original body. Applying this argument to a slightly smaller open body would contradict (7). Therefore \(\operatorname{vol}(\mathcal B_L)\le2^n\sqrt{\Delta_L}\). Its inscribed ball proves (11). Substitute (8) and (10), square, and cancel one factor of \(d\) to obtain (12). ∎

This also provides a descent test for a supplied ample \(L\) which is not known to be minimal. If its symmetric ample slice has volume greater than the right-hand threshold, the argument produces an integral ample class of smaller cube. Repeating such steps terminates because positive integral cubes strictly decrease. It does not prove that the terminal cube is uniformly small.

For example, in rank three equation (12) is

\[
d\le\frac{16}{\pi^2\theta(L)^4}\frac{|\det B_L|}{a(L)^2}.
\tag{13}
\]

Consequently, in a collection of fixed Picard rank \(r\ge3\), bounds

\[
\theta(L)\ge\theta_0>0,
\qquad
\frac{|\det B_L|}{a(L)^2}\le D
\tag{14}
\]

at some minimum-ample-cube class on each member imply an explicit uniform bound on \(\mu\), hence on \(\eta\). These are sufficient geometric and arithmetic estimates, not conclusions of the present note. The rank-two inequality has exponent zero on \(d\), and rank one has no tangent lattice. This mechanism therefore cannot settle the unrestricted problem by itself.

## What a nearby wall supplies

Suppose an integral tangent direction \(u\) leaves the nef cone, and let

\[
\tau=\sup\{t\ge0:L+tu\text{ is nef}\}.
\]

If \(D=L+\tau u\) has positive cube, it is nef and big. [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006v1) makes the nef cone locally rational polyhedral at \(D\). Hence \(\tau\) is rational, and the supporting face gives a birational contraction. This establishes a rational wall, but no uniform bound on its denominator or on the degree of a contraction curve.

If \(D^3=0\), the threshold instead satisfies

\[
d-3Q_L(u,u)\tau^2+u^3\tau^3=0.
\tag{15}
\]

The root need not be rational. A rational root would give a fibration by the accepted input; an irrational root does not. Thus neither detecting a close wall nor bounding the degree of its defining polynomial supplies an integral selector.

The usual length bound for a negative log extremal ray requires an actual effective boundary with a controlled klt coefficient. No such uniformly controlled boundary with negative degree on the selected ray has been constructed from (11). Numerical smallness in the tangent Hodge norm is not a substitute for this hypothesis.

## Actual thin primitive polarizations

Let \(X\subset\mathbf P^1\times\mathbf P^3\) be a general smooth hypersurface of bidegree \((2,4)\), and let \(A,B\) be the restricted hyperplane classes. Adjunction gives \(K_X=0\); the divisor sequence and Künneth formula give \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\). Integral Lefschetz gives \(\operatorname{Pic}(X)=\mathbf ZA\oplus\mathbf ZB\). The intersection form is

\[
A^2B=0,\qquad AB^2=4,\qquad B^3=2,
\qquad F(aA+bB)=12ab^2+2b^3.
\tag{16}
\]

The nef cone is exactly \(a,b\ge0\). Both generators are restrictions of globally generated bundles. Conversely, write the equation as \(a_4(x)y_0^2+b_4(x)y_0y_1+c_4(x)y_1^2=0\). The three general quartics have \(64\) transverse common zeros in \(\mathbf P^3\); each supplies a curve \(\mathbf P^1\times\{x\}\subset X\), forcing \(a\ge0\) for a nef class. Curves in a smooth quartic fiber of \(X\to\mathbf P^1\) force \(b\ge0\). The positive quadrant is ample by restriction of the ambient ample bundles.

For every integer \(b\ge1\), the class

\[
L_b=A+bB
\]

is integral, primitive, and ample, with

\[
d_b=2b^2(b+6),\qquad
B_{L_b}=\begin{pmatrix}0&4b\\4b&4+2b\end{pmatrix}.
\tag{17}
\]

Its tangent line consists of \(u=xA+yB\) with \(2bx+(b+4)y=0\). The symmetric nef slice has endpoints

\[
u=\pm\left(A-\frac{2b}{b+4}B\right).
\]

Direct substitution into \(-L_bu^2\) gives

\[
R(L_b)^2=\frac{8b^2(b+6)}{(b+4)^2},
\qquad
\boxed{\theta(L_b)=\frac2{b+4}\longrightarrow0.}
\tag{18}
\]

This is geometric thinness next to a big nef boundary: \(L_b/b\to B\) and \(B^3=2>0\). The boundary contracts the displayed rational curves. It is not an irrational null-ray approximation.

The minimum ample cube on this fixed \(X\) is \(\mu(X)=14\), attained at \(A+B\), while \(\eta(X)=2\), attained at \(B\). Therefore the sequence does not disprove a thickness estimate specifically for minimum-volume polarizations. It proves that primitivity, smoothness, the Hodge signature, and the strict CY hypotheses alone do not supply such an estimate for arbitrary ample classes.

## Remaining estimate

The arithmetic descent criterion retains two independent quantities: the actual symmetric width of the ample cone and the adjusted Hessian determinant. Neither is controlled by integrality of the cubic alone. Scaling a formal cubic by an integer scales both sides of (12) compatibly, so the inequality does not exclude the old formally unbounded cubic data.

A useful continuation must prove (14), or a replacement directly making the tangent slice large relative to its lattice covolume, at a minimum-volume class. A first-wall contraction obtained along the way may be useful input, but rationality without uniform denominator or boundary control is insufficient. No such uniform estimate, and no general treatment of rank one or rank two through this tangent argument, has been established here.
