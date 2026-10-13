# Exponential outer-arrow decay on a rank-one unipotent collar

Date: 2026-10-14. Status: a finite-annulus estimate for actual polarized horizontal period maps of weight three and Hodge numbers \((1,1,1,1)\). The constants are uniform over the map, annulus modulus, real symplectic normalization, and size of the rank-one monodromy. Unlike a map-by-map nilpotent-orbit estimate, this applies directly to a sequence of finite plumbing collars. Its key extra input is the contact equation for the top Hodge line.

## Statement

Let

\[
S_L=\{z=x+iy:0<y<L\},\qquad
A_L=S_L/(z\sim z+1),
\]

and let \(\Phi:S_L\to D\), where \(D=\operatorname{Sp}_4(\mathbf R)/(\mathrm U(1)\times\mathrm U(1))\), be a polarized horizontal holomorphic period map satisfying

\[
\Phi(z+1)=T\Phi(z),\qquad
T=\exp N=I+N,\qquad
N=\sigma v v^tJ,\quad v\in\mathbf R^4,\quad\sigma\in\{1,-1\}.
\tag{1}
\]

Here \(J\) is the standard symplectic matrix, and \(Q(u,w)=u^tJw\). The case \(v=0\) is allowed. Write \(\alpha\) for the outer Higgs arrow, measured in the Hodge metric and evaluated on the Euclidean coordinate vector \(\partial/\partial z\). There are constants \(C,c,R_0>0\), depending only on the fixed Hodge type and metric normalization, such that

\[
\boxed{\ |\alpha(z)|\le C e^{-cR(z)},\qquad
R(z)=\min\{\operatorname{Im}z,L-\operatorname{Im}z\}\ge R_0.\ }
\tag{2}
\]

In particular, for the central part of the cylinder,

\[
\int_{\{R(z)\ge R\}/\mathbf Z}|\alpha|^2\,dx\,dy
\le C e^{-cR},\qquad R\ge R_0.
\tag{3}
\]

The conclusion is stronger than merely saying that the outer energy tends to zero on a shrinking neck. It controls the outer derivative exponentially in conformal distance from either boundary. The middle Higgs arrow can still be of order \(1/R\).

## Small displacement controls the whole logarithm

Fix \(z_0\) with \(R=R(z_0)\), and make a real symplectic change of frame taking \(\Phi(z_0)\) to a fixed reference flag \(F_*\). Choose a real Darboux basis in which the reference Hodge metric is Euclidean. The conjugated logarithm still has the form (1), with a new real vector \(v\). In this frame,

\[
\|N\|_{\mathrm F}=\|v\|^2.
\tag{4}
\]

The complete curvature-minus-one metric on \(S_L\) is

\[
\lambda_L(y)^2|dz|^2,
\qquad
\lambda_L(y)=\frac{\pi}{L}\csc\!\left(\frac{\pi y}{L}\right),
\]

and \(\lambda_L(y_0)\le\pi/(2R)\). The horizontal Schwarz lemma therefore gives

\[
d_D(F_*,TF_*)\le \frac{C}{R}.
\tag{5}
\]

The input is [Griffiths, *Periods of integrals on algebraic manifolds, III*, Theorem 10.1, printed p. 158](https://www.numdam.org/item/PMIHES_1970__38__125_0.pdf), also used in [the collar-energy estimate](period-no-neck-energy.md). A fixed comparison of invariant metrics only changes \(C\).

For completeness, small displacement in (5) controls the entire matrix \(N\), not only its noncompact projection. Put \(n=\|v\|^2\). The map \(T\) is the identity on the Euclidean orthogonal complement of \(\langle v,Jv\rangle\), and in an orthonormal basis of that plane it is a shear of size \(n\), up to sign. Its singular values are

\[
e^u,e^{-u},1,1,\qquad u=\operatorname{arsinh}(n/2).
\tag{6}
\]

Consequently the displacement of the reference point in the symmetric space \(X=\operatorname{Sp}_4(\mathbf R)/\mathrm U(2)\) is a fixed positive multiple of \(u\). The projection \(D\to X\) is Lipschitz for fixed invariant metrics. Equations (5) and (6) prove

\[
\boxed{\ \|N\|_{\mathrm F}=\|v\|^2\le C/R\ }.
\tag{7}
\]

This argument works for both signs in (1), and involves no bound on an integral marking.

## Uniform affine chart after untwisting

Translate the source so that \(u=z-z_0\). Choose one sufficiently small positive constant \(a\). For

\[
0\le\operatorname{Re}u\le1,
\qquad |\operatorname{Im}u|\le aR,
\tag{8}
\]

the source hyperbolic distance from \(z_0\) is at most \(C(a+R^{-1})\): the vertical path stays at distance at least \((1-a)R\) from the nearest boundary, and the horizontal segment has length at most one. The Schwarz lemma puts the entire image of (8) in a small fixed neighborhood of \(F_*\), after first choosing \(a\) small and then \(R_0\) large.

Set

\[
\Psi(u)=e^{-uN}\Phi(z_0+u).
\tag{9}
\]

This is a holomorphic map to the compact dual, and it is exactly periodic:

\[
\Psi(u+1)=\Psi(u).
\tag{10}
\]

It need not take values in the period domain; that is unnecessary. By (7), \(\|uN\|\le C(a+R^{-1})\) throughout (8). The complex symplectic action in (9) therefore keeps its image in another small fixed neighborhood of \(F_*\). In particular, its top line stays in one fixed affine chart of \(\mathbf P(V_{\mathbf C})\).

Choose a linear functional \(\ell\) and a reference top vector \(\Omega_*\) with \(\ell(\Omega_*)=1\). The top line of \(\Psi\) has a unique representative \(b(u)\) satisfying \(\ell(b(u))=1\). This vector is holomorphic, exactly periodic, uniformly bounded by a fixed constant, and satisfies \(b(0)=\Omega_*\). Periodicity extends the same bound from (8) to the whole horizontal strip \(|\operatorname{Im}u|\le aR\).

For any bounded, one-periodic holomorphic scalar function \(f\) on \(|\operatorname{Im}u|<H\), its Fourier expansion gives

\[
|f'(0)|
\le 4\pi M\frac{e^{-2\pi H}}{(1-e^{-2\pi H})^2},
\qquad M=\sup|f|.
\tag{11}
\]

Indeed the coefficients of \(e^{2\pi iku}\) are bounded by \(M e^{-2\pi |k|H}\), and the constant coefficient disappears on differentiation. Applying this to the four coordinates of \(b\), with an arbitrarily slightly smaller strip if necessary, proves uniform constants \(C,c>0\) such that

\[
\boxed{\ \|b'(0)\|\le Ce^{-cR}.\ }
\tag{12}
\]

No extension of the VHS over either missing end is used.

## The contact equation eliminates the outer nilpotent motion

A holomorphic representative for the actual top line near \(z_0\) is

\[
\Omega(u)=e^{uN}b(u).
\tag{13}
\]

The weight-three filtration has an isotropic two-plane \(F^2\). Horizontality says \(\Omega'\in F^2\), while \(\Omega\in F^3\subset F^2\), and therefore

\[
Q(\Omega,\Omega')=0.
\tag{14}
\]

At \(u=0\), equations (1) and (13) yield

\[
0=Q(\Omega_*,N\Omega_*)+Q(\Omega_*,b'(0)),
\qquad
Q(\Omega_*,N\Omega_*)=-\sigma Q(v,\Omega_*)^2.
\]

Since \(\Omega_*\) is fixed, (12) gives

\[
\boxed{\ |Q(v,\Omega_*)|^2\le Ce^{-cR}.\ }
\tag{15}
\]

Consequently

\[
\begin{aligned}
\|\Omega'(0)\|
&\le\|v\|\,|Q(v,\Omega_*)|+\|b'(0)\|\\
&\le C R^{-1/2}e^{-cR/2}+Ce^{-cR}.
\end{aligned}
\tag{16}
\]

At the fixed reference flag, the norm of the outer arrow is a fixed multiple of the norm of the projective derivative of the top line, so (16), after changing constants, proves (2). All normalizations were real symplectic, and hence preserve the Hodge norm of the Higgs arrow. Integrating the square of (2) over the two halves of the cylinder proves (3).

For an exact horizontal nilpotent orbit \(e^{uN}F\), the error \(b'\) is zero. The same calculation gives \(N F^3=0\) exactly: a rank-one horizontal nilpotent orbit moves only the middle Hodge data. Equation (15) is the uniform finite-annulus version of that observation.

## Polynomial transport and a surviving direction

Two useful consequences specify how the estimate can enter a gluing argument. They do not assume that small energy alone identifies compact-dual flags.

First, along the segment from \(y=1\) to \(y=t\le L/2\), the Schwarz estimate bounds the period-domain distance by \(C\log(t+1)\). Cartan decomposition then gives symplectic frames at the two flags whose matrix norms and inverse norms are bounded by \(C(t+1)^m\), for a fixed exponent \(m\). The differential of their projective action is bounded by another fixed power. Thus, in a frame normalized at the first point, the Fubini–Study length of the top-line path from depth \(R\) to the central circle satisfies

\[
\operatorname{Length}_{\mathrm{FS}}
\le C\int_R^{L/2}(t+1)^m e^{-ct}\,dt
\le C'e^{-c'R}.
\tag{17}
\]

The same assertion holds from the other boundary. Fixed additional paths in component compact subsets change only the constants. This explains why the exponential estimate withstands the polynomial distortion of frames along a plumbing collar.

Second, (15) has a useful direction-sensitive form. In the frame at \(z_0\), if \(v\ne0\),

\[
\left|Q\left(\frac{v}{\|v\|},\Omega_*\right)\right|
\le C\|N\|_{\mathrm F}^{-1/2} e^{-cR/2}.
\tag{18}
\]

A lower bound on \(\|N\|\) is necessary to extract this directional conclusion. In the application where the normalized monodromy at one component basepoint converges to a nonidentity rank-one transvection, a crossing path with bounded angular increment has hyperbolic length \(O(\log L)\). After identifying flat fibers along this path, relative symplectic frames have norm and inverse norm at most \(CL^m\). Therefore the same vector has norm at least \(C^{-1}L^{-m}\) in a frame normalized at the other end or at the center. This polynomial lower bound makes the right side of (18) tend to zero at the central circle, even after either endpoint frame change. An additional integral twist changes this identification by \(T^k\), but \(T^kv=v\); thus the vector-norm conclusion does not require a bound on the lifted twist. A polynomial bound for an arbitrarily prescribed full transition matrix is not asserted.

In particular, if the top line of an endpoint component tends to a constant polarized line, (17) identifies that line with the central top-line limit in its own frame. Combining this with (18) forces it to be symplectically orthogonal to every limiting normalized vanishing-cycle direction in that frame. This remains a meaningful constraint when the endpoint monodromy itself tends to the identity. The nonidentity monodromy at the opposite component provides the needed anchor.

The argument is specific to rank-one monodromy and the weight-three contact relation. For higher-rank nilpotent logarithms, \(Q(\Omega,N\Omega)=0\) does not imply \(N\Omega=0\); for arbitrary escaping horizontal disks there need not even be a periodic untwisting. Neither situation is covered by (2).
