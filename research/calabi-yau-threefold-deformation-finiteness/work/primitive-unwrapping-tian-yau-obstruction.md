# A Tian–Yau obstruction to complete compatible unwrapping

Date: 2026-10-16. Batch 35 exploration. The construction below is an actual complete Ricci-flat Kähler threefold with collapsing pointed rescalings. Small neighborhoods admit noncollapsed covers, but no exhaustion of any complete smooth six-manifold admits compatible local diffeomorphisms realizing a smooth limit of those rescalings. The obstruction is the nonzero Euler class of a circle bundle over a compact K3 surface. The argument is a new deduction from the cited Tian–Yau asymptotics and awaits independent review.

The curvature bounds hold on pointed balls with radii tending to infinity. They do **not** hold uniformly on the entire rescaled manifolds. Thus this example establishes an extraction obstruction under pointed curvature bounds, not a counterexample to extraction from the compact, globally curvature-normalized primitive sequence in the main problem.

## The complete metric and its model

Let \(D\subset\mathbb P^3\) be a smooth quartic K3 surface, and set

\[
X=\mathbb P^3\setminus D,
\qquad L=N_{D/\mathbb P^3}=\mathcal O_D(4),
\qquad P=S(L).
\tag{1}
\]

The Tian–Yau construction gives a complete Ricci-flat Kähler metric \(g\) on \(X\). The input used here is its Calabi end with exponential decay in all derivatives. A precise source is Hein–Sun–Viaclovsky–Zhang, [*Asymptotically Calabi metrics and weak Fano manifolds*, arXiv:2111.09287v2](https://arxiv.org/pdf/2111.09287v2): equation (1.5) specifies the model; Definition 1.1, equations (1.7)–(1.9), specifies the decay; Theorem 2.9 on printed page 11 supplies the complete metric. We use the smooth Fano case \((\mathbb P^3,D)\).

Here are explicit conventions and a derivation of the real metric from the potential. Let \(g_D\) be the Ricci-flat Kähler metric with Kähler form \(\omega_D\in2\pi c_1(L)\). Choose a Hermitian metric on \(L\), put

\[
t=-\log|\xi|^2,
\qquad z=t^{1/3},
\qquad d^c=i(\bar\partial-\partial),
\qquad \eta=\tfrac12d^ct.
\]

On the punctured line bundle, \(d\eta=\pi^*\omega_D\); the restriction of \(\eta\) to a circle fiber has period \(\pm2\pi\). The model potential is \(\tfrac34t^{4/3}\). Differentiating gives

\[
\omega_C=z\pi^*\omega_D+dz\wedge\eta,
\qquad
g_C=z\pi^*g_D+\frac32z^2\,dz^2+\frac23z^{-2}\eta^2.
\tag{2}
\]

For the radial coefficient, one can use \(dt=3z^2dz\) and write the vertical metric as \((6z^2)^{-1}dt^2+(2/3)z^{-2}\eta^2\). Formula (2) fixes all constants directly from the potential, without importing a different normalization of the connection form.

Identify an end of \(X\) with \((z_*,\infty)\times P\). With this identification, for every \(k\geq0\),

\[
|\nabla_{g_C}^k(g-g_C)|_{g_C}
=O(e^{-\delta z^{3/2}})
\tag{3}
\]

for some \(\delta>0\). The same asymptotic structure identifies the end projection \(\pi:X\setminus K\to D\). Only (2)–(3), completeness of \(g\), and the topology of \(P\) enter the remaining proof.

## Pointed scaling and small covers

Fix a point of \(P\), choose \(Z_i\to\infty\), and let \(q_i\) be the corresponding point at \(z=Z_i\). Define

\[
g_i=Z_i^{-1}g,
\qquad
u=Z_i^{1/2}(z-Z_i),
\qquad
\varepsilon_i=Z_i^{-3/2},
\qquad
a_i=1+\varepsilon_i u=z/Z_i.
\tag{4}
\]

On a contractible coordinate neighborhood in \(D\), write \(\eta=d\psi+A\), allowing a reversal of the fiber coordinate. Unwrap the circle and use \(v=\varepsilon_i\psi\). The model metric becomes exactly

\[
Z_i^{-1}g_C
=a_i g_D+\frac32a_i^2\,du^2
+\frac23a_i^{-2}(dv+\varepsilon_i A)^2.
\tag{5}
\]

On bounded coordinate sets this converges smoothly to

\[
g_D+\frac32du^2+\frac23dv^2.
\tag{6}
\]

The error (3) remains negligible after scaling, including all derivatives: the polynomial scaling factors are dominated by the exponential. Hence (6) is also the smooth local unwrapped limit of the actual Ricci-flat metrics.

In particular, sufficiently small fixed-size neighborhoods of \(q_i\) have covers with a uniform lower volume bound for a fixed-radius ball. One can take a cylinder over a contractible ball in \(D\), a bounded \(u\)-interval, and the full circle fiber. Its universal cover has the coordinates in (5); such cylinders contain and are contained in pointed balls of comparable fixed radii. The circle lengths downstairs are \(O(\varepsilon_i)\).

This scaling supplies curvature control much farther out than a fixed ball. Radial distance to a fixed compact core satisfies

\[
d_{g_i}(q_i,K)\asymp Z_i^{3/2}.
\tag{7}
\]

Indeed, the radial part of (2) gives distance comparable to \(Z_i^{-1/2}\int^{Z_i}z\,dz\). If

\[
R_i\to\infty,
\qquad R_i=o(Z_i^{3/2}),
\tag{8}
\]

then throughout \(B_{g_i}(q_i,R_i)\) one has \(z/Z_i\to1\) uniformly. Formula (5), in finitely many base charts and radial charts of fixed scaled size, therefore gives

\[
\sup_{B_{g_i}(q_i,R_i)}
|\nabla_{g_i}^k\mathrm{Rm}_{g_i}|
\leq C_k
\quad(k\geq0).
\tag{9}
\]

The exponentially small perturbation preserves these estimates. For example, \(R_i=Z_i\) is allowed.

## The local circle loses rank at a fixed larger radius

Write \(h=c_1(\mathcal O_D(1))\). Up to fiber orientation,

\[
e(P)=c_1(L)=4h\ne0.
\tag{10}
\]

The class \(h\) is primitive in the even unimodular K3 lattice: if \(h=mv\) with \(m\geq2\), then \(h^2=4\) forces \(m=2\) and \(v^2=1\), contrary to evenness. Unimodularity consequently makes the pairing with \(h\) surjective onto \(\mathbb Z\). Since \(D\) is simply connected, Hurewicz and the homotopy sequence of the circle bundle give

\[
\pi_2(D)\longrightarrow\pi_1(S^1)=\mathbb Z
\longrightarrow\pi_1(P)\longrightarrow0,
\qquad
\operatorname{im}(\pi_2(D)\to\mathbb Z)=4\mathbb Z.
\]

Thus \(\pi_1(P)=\mathbb Z/4\). The small fiber generates an infinite cyclic group in a trivializing cylinder, but its fourth power contracts in the whole cross-section \(P\).

The cross-section \(\{z=Z_i\}\) has uniformly bounded diameter in \(g_i\): horizontally lift a bounded-length path in the compact \(D\), and then adjust along a fiber of length \(O(\varepsilon_i)\). A fixed-radius ball \(B_{g_i}(q_i,R_0)\) therefore contains the entire cross-section, including a null-homotopy of the fourth power of the small fiber. For large \(i\), this ball still lies in the end by (7).

Every cover of this larger ball restricts over a sufficiently small trivializing cylinder to components whose covering degree in the circle direction is at most four. A sufficiently small fixed-radius ball centered at a lift of \(q_i\) consequently has volume \(O(\varepsilon_i)\). Increasing the covering degree elsewhere cannot unwrap this fiber to macroscopic length. This already prevents constructing a noncollapsed complete limit by taking covers of larger and larger pointed balls.

## No complete limit through arbitrary compatible local diffeomorphisms

The preceding covering argument alone does not address arbitrary local diffeomorphisms. The following argument does, under exactly the type of domain compatibility required in [the period-transport note](primitive-unwrapped-period-transport.md).

Suppose, to obtain a contradiction, that there are a connected complete smooth Riemannian six-manifold \((Z,g_Z,z_0)\), an exhaustion by open domains \(U_i\subset Z\), and local diffeomorphisms

\[
f_i:U_i\longrightarrow X,
\qquad f_i(z_0)=q_i,
\qquad f_i^*g_i\longrightarrow g_Z
\tag{11}
\]

smoothly on every compact subset. No injectivity or uniform bound on overlap multiplicity is assumed.

**The end projections converge globally on the source.** Given a compact subset of \(Z\), join it to \(z_0\) inside a larger compact connected set. Smooth metric convergence bounds the lengths of a finite family of connecting paths. Its image under \(f_i\) stays within bounded \(g_i\)-distance of \(q_i\), and hence eventually lies in the end by (7). Therefore

\[
F_i=\pi\circ f_i
\]

is eventually defined on each compact subset of \(Z\).

In the coordinates (5), the map \(\pi\) is simply projection to \(D\). Its covariant derivatives are uniformly bounded, its second covariant derivative tends to zero, and its four nonzero singular values tend to one, relative to \(g_i\) and \(g_D\). These are tensorial statements, so they remain valid after arbitrary local diffeomorphisms. Equations (3) and (11) preserve the estimates. Compactness of \(D\), followed by a diagonal subsequence, gives a smooth map

\[
F:Z\longrightarrow D,
\qquad
\nabla dF=0,
\tag{12}
\]

which is a rank-four Riemannian submersion. Its horizontal distribution is parallel, and the local metric is (6).

**Completeness forces a compact K3 slice.** Pass to the complete simply connected Riemannian universal cover \(\widetilde Z\). The parallel horizontal and vertical distributions and the de Rham splitting theorem give

\[
\widetilde Z=N^4\times\mathbb R^2.
\]

The restriction of the lifted \(F\) to \(N\) is a local isometry to \((D,g_D)\). Both manifolds are complete; a local isometry from a connected complete manifold is a covering of its connected target. Since \(D\) is simply connected, this restriction is an isometry \(N\cong D\).

The projection to \(Z\) of a slice \(D\times\{0\}\) consequently defines a smooth compact map

\[
j:D\longrightarrow Z,
\qquad F\circ j=\operatorname{id}_D.
\tag{13}
\]

The image is compact, so it lies in \(U_i\) for all large \(i\).

**The slice cannot lift through the circle bundle.** Set

\[
\psi_i=F_i\circ j:D\longrightarrow D.
\]

These maps converge smoothly to the identity. They are therefore homotopic to the identity for large \(i\), and

\[
\psi_i^*e(P)=e(P)\ne0.
\tag{14}
\]

On the other hand, \(f_i\circ j\) maps into the end \((z_*,\infty)\times P\). Composing with radial retraction gives a lift \(D\to P\) of \(\psi_i\). Such a lift is a section of \(\psi_i^*P\), forcing \(\psi_i^*e(P)=0\), contrary to (14).

Thus (11) is impossible for every complete smooth \(Z\). The proof requires only convergence of Riemannian metrics through compatible local diffeomorphisms. It does not require transport of polarizations, complex structures, curvature energy, or compact-support cohomology.

## Scope for the primitive problem

This example makes the compatibility gap concrete in complex dimension three. Every fixed pointed ball has uniformly bounded curvature; small covers are noncollapsed; even balls of radii (8) have the uniform bounds (9). Nevertheless, short local deck directions die at a fixed larger radius, and no complete smooth compatible unwrapping exists.

The missing global hypothesis is essential. The fixed Tian–Yau metric has bounded nonzero curvature, while

\[
\sup_X|\mathrm{Rm}_{g_i}|
=Z_i\sup_X|\mathrm{Rm}_g|
\longrightarrow\infty.
\tag{15}
\]

The region carrying this growing curvature escapes to distance comparable to \(Z_i^{3/2}\). Normalizing (15) to one rescales back to a fixed multiple of \(g\), so it removes the scaling that kept the compact K3 at bounded size. Moreover, \(X\) is noncompact. Therefore this construction does not decide whether the compact Ricci-flat Kähler threefolds with \(b_2=1\), finite fundamental group, and a global curvature maximum normalization admit a complete compatible unwrapping. It shows why pointed curvature estimates and local covering noncollapse alone do not settle that question.
