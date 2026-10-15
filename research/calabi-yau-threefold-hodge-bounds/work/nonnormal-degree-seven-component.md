# Nonnormal degree-seven smoothing component

Research date: 2026-10-16. Status: new deductions, pending independent mathematical review. This note takes the all-component gain formula in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md) as input and investigates only its nonnormal degree-seven residual. It does not establish a zero-gain smoothing or exclude one.

Batch-thirty-two update: [the full analytic miniversal calculation](nonnormal-seven-type-ii-miniversal.md) closes the question left open here. Both arbitrary nonnormal degree-seven germs have a unique reduced smoothing component, with gain one. The necessary conditions below remain valid, but the possible zero-gain component is now excluded.

## Result

Let \(X\to Z\rightsquigarrow Y\) be an actual primitive projective type-II transition, with nonnormal exceptional divisor \(E\). Write \(V\to (Z,p)\) for its resolved analytic germ, \(F\) for the chosen Milnor fiber, and

\[
g=h^{2,1}(Y)-h^{2,1}(X),\qquad
d_{\mathrm{res}}=\dim\operatorname{Def}(V).
\]

The following necessary conditions hold for a zero-gain component.

* If the normalization of \(E\) is \(\mathbf F_3\), then \(H_*(F,\mathbf Z)\cong H_*(S^2,\mathbf Z)\).
* If the normalization is \(\mathbf F_5\), then \(F\) is an integral homology ball.
* Every local smoothing component \(S\) satisfies \(\dim S=d_{\mathrm{res}}+g\). Consequently a zero-gain component has dimension \(d_{\mathrm{res}}\), one less than the known compatible positive-gain component.
* Such a zero-gain component cannot contain the image of \(\operatorname{Def}(V)\to\operatorname{Def}(Z,p)\). Its intersection with that smooth image must be a proper analytic subgerm.

Thus the unresolved object is an additional smaller smoothing component, confined to a proper subset of the resolution-deformation locus, with the integral Milnor homology specified above. Neither a torsion correction nor the existence of Gross's positive branch settles this object.

## Exceptional surface

[Gross, Theorem 5.2 and its proof](https://arxiv.org/pdf/alg-geom/9506022#page=38), gives two nonnormal possibilities. Let \(C_0\) denote the negative section of \(\mathbf F_a\), and \(f\) a ruling fiber.

| Type | Normalization | Anticanonical pullback | Conductor identification |
| --- | --- | --- | --- |
| A | \(\mathbf F_3\) | \(C_0+5f\) | \(C_0\to\ell\simeq\mathbf P^1\) has degree two |
| B | \(\mathbf F_5\) | \(C_0+6f\) | \(C_0\) and one fiber \(f\) map isomorphically to \(\ell\) |

Here \(\ell=\operatorname{Sing}(E)_{\mathrm{red}}\). In type A the degree-two map has two branch points; in type B the two conductor components meet at one point. Gross obtains these values of \(a\) from the requirement that the surface embed as a divisor in a smooth Calabi–Yau threefold.

The two rational Betti possibilities are also recorded in [Rossi, Theorem 5.13](https://arxiv.org/pdf/1001.0457#page=34). The following integral calculation makes the distinction explicit.

## Integral topology

The underlying topological surface is the pushout of the normalization along its reduced conductor. The conductor inclusion is a cofibration after compatible triangulation. Therefore the ordinary pushout computes the homotopy pushout, and its Mayer–Vietoris sequence applies with integral coefficients. In type A it gives

\[
H_2(E,\mathbf Z)
=\frac{\mathbf Z[C_0]\oplus\mathbf Z[f]\oplus\mathbf Z[\ell]}
 {\langle[C_0]-2[\ell]\rangle}
\cong\mathbf Z^2.
\tag{1}
\]

In type B the conductor has the topology of two spheres meeting at a point, so

\[
H_2(E,\mathbf Z)
=\frac{\mathbf Z[C_0]\oplus\mathbf Z[f]\oplus\mathbf Z[\ell]}
 {\langle[C_0]-[\ell],\,[f]-[\ell]\rangle}
\cong\mathbf Z.
\tag{2}
\]

In both cases the same exact sequence gives

\[
H_0(E)=H_4(E)=\mathbf Z,\qquad H_1(E)=H_3(E)=0,
\tag{3}
\]

and all homology is torsion-free. Since \(C_0^2=-a\) and \(C_0\cdot f=1\), the anticanonical classes in the table give

\[
K_E\cdot f=-1,\quad K_E\cdot\ell=-1\quad\text{in type A},
\qquad
K_E\cdot\ell=-1\quad\text{in type B}.
\tag{4}
\]

In particular \(c_1(K_E)\in H^2(E,\mathbf Z)\) is primitive.

Choose a compact resolved Milnor neighborhood, still denoted \(V\), with boundary \(L\); it retracts onto \(E\). The retraction and the dimension-three CW bound for a smoothing fiber are the local topological input in [Rossi, Proposition 2.7 and Theorem 2.5](https://arxiv.org/pdf/1001.0457#page=9). In the integral boundary sequence, the map

\[
H_4(V)\longrightarrow H_4(V,L)\cong H^2(V)
\]

sends \([E]\) to \(c_1(\mathcal O_V(E))|_E=c_1(K_E)\). Its dual is the primitive pairing \(H_2(V)\to H^4(V)\cong\mathbf Z\). Equations (1)–(4), Poincaré–Lefschetz duality, and the exact sequence therefore give

\[
H_1(L)=H_4(L)=0,\qquad
H_2(L)=H_3(L)=\mathbf Z^{\,b_2(E)-1}.
\tag{5}
\]

Also \(H_0(L)=H_5(L)=\mathbf Z\). Thus type B has an integral homology-sphere link. No assertion about its fundamental group or contact structure is made.

Now assume \(g=0\). The accepted rational calculation gives \(b_3(F)=0\) and \(b_2(F)=b_2(E)-1\). Since \(F\) has the homotopy type of a finite three-dimensional CW complex, \(H_3(F,\mathbf Z)\) is free, hence zero. Also \(H^4(F)=H^5(F)=0\). The integral sequence of \((F,L)\) has the segment

\[
0\longrightarrow H^2(F)\longrightarrow H_3(L)
\longrightarrow 0\longrightarrow H^3(F)
\longrightarrow H_2(L)\longrightarrow H_2(F)\longrightarrow0,
\tag{6}
\]

and the lower-degree segment gives \(H_1(F)=0\). The map \(H_2(L)\to H_2(F)\) is surjective. In type B its source is zero, so \(H_2(F)=0\). In type A its source is \(\mathbf Z\), and its target has rational rank one; a quotient of \(\mathbf Z\) with rank one is \(\mathbf Z\). All homology above degree three vanishes. This proves the two integral conclusions in the result.

## Component dimension

[Wang, Theorem 3.1](https://arxiv.org/pdf/2203.13855#page=7), applies to an equivariant resolution of an isolated normal Cohen–Macaulay threefold singularity. For a rational Gorenstein singularity with a crepant resolution it specializes to

\[
\dim S=h^1(V,\Theta_V)-h^2(V,\Theta_V)
+\frac{e(E)-e(F)}2.
\tag{7}
\]

Here all correction terms in Wang's formula vanish: the singularity is rational, its canonical sheaf is locally trivial, and crepancy gives \(\omega_V\cong\mathcal O_V\) and \(R^i\pi_*\mathcal O_V=0\) for \(i>0\).

The equivariance condition also holds for the actual resolution under consideration. Gross's Theorem 5.2 identifies the contraction with the blow-up of the singular point. A local vector field preserves the unique singular point, so it preserves its maximal ideal and lifts to the blow-up. Thus \(\pi_*\Theta_V=\Theta_Z\).

[Gross, Proposition 3.4](https://arxiv.org/pdf/alg-geom/9506022#page=24), proves that \(\operatorname{Def}(V)\) is smooth, so \(h^1(V,\Theta_V)=d_{\mathrm{res}}\). The same proof uses degeneration of the holomorphic de Rham spectral sequence in total degree greater than three. In total degree four, the only nonzero term is \(H^2(V,\Omega_V^2)\): \(H^1(V,\Omega_V^3)=H^1(V,\mathcal O_V)=0\), and coherent cohomology above degree two vanishes because the contraction is over a Stein germ with fibers of dimension at most two. Therefore

\[
h^2(V,\Theta_V)=h^2(V,\Omega_V^2)=b_4(V)=b_4(E)=1.
\tag{8}
\]

Finally the accepted surgery formula gives \(e(E)-e(F)=2(1+g)\). Combining (7) and (8) proves

\[
\boxed{\dim S=d_{\mathrm{res}}+g.}
\tag{9}
\]

The argument is local; the reference to an actual projective smoothing identifies the local Euler defect with its global Hodge gain.

## Missing component

By the proof of [Gross, Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43), the blow-down map

\[
\operatorname{Def}(V)\longrightarrow\operatorname{Def}(Z,p)
\]

is an immersion. Its image \(R\) is a smooth irreducible germ of dimension \(d_{\mathrm{res}}\). Every sufficiently small deformation represented by \(R\) retains an exceptional del Pezzo surface, hence contracts to a singular germ. Gross proves that \(R\) is contained in a smoothing component by deforming the exceptional surface to a smooth degree-seven del Pezzo surface. The accepted compatible-smoothing calculation assigns gain one to that component, so (9) assigns it dimension \(d_{\mathrm{res}}+1\).

Suppose a zero-gain smoothing component \(S_0\) existed. By (9), \(\dim S_0=d_{\mathrm{res}}\). It cannot contain \(R\): containment between these irreducible germs of the same dimension would imply \((S_0)_{\mathrm{red}}=R\), whereas \(R\) contains no smoothing point. Consequently

\[
R\cap S_0\subsetneq R.
\tag{10}
\]

Equation (10) identifies exactly why moving to a general smooth exceptional surface cannot decide the question: the hypothetical extra component need not survive that motion.

The normal high-degree analytic-rigidity theorem does not supply the missing assertion. [Tamás, Theorem 1.1 and Introduction](https://arxiv.org/pdf/math/0204015#page=2), assumes that the exceptional divisor is normal and explicitly leaves nonnormal analytic rigidity unresolved in that work. Nor can one replace the contracted germ with the cone over the nonnormal surface: such a cone is nonnormal away from its vertex and cannot model the present isolated normal singularity.

The remaining useful local alternatives are therefore concrete: exclude a component satisfying (9)–(10), or exclude a Stein Milnor filling with the integral homology in the result and the specific contact boundary induced by this contraction. The ordinary boundary homology calculation alone provides no such exclusion.
