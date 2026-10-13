# An elliptic covering family can disappear from a closed ALE quotient

Date: 2026-10-14. Status: an explicit algebraic deformation countermodel, including Ricci-flat Kähler metrics on fixed compact domains and on a diagonal exhaustion. The metrics have boundary and are incomplete; complete metrics and compact Calabi–Yau realizations are not supplied.

## Conclusion and scope

For each \(m\in\{2,3,4,6\}\), the closed product quotient from [the ALE classification note](primitive-closed-ale-quotient.md) admits a smooth family of complex deformations \(U_t\) with the following properties:

* \(U_0=(Y_m\times E)/\mu_m\), where \(Y_m\) is the exact hyperkähler ALE space of type \(A_{m-1}\) with a regular planar monopole configuration, and the residual action is free on \(Y_m\).
* Each \(U_t\) is a smooth quasi-projective threefold with trivial canonical bundle and an ample line bundle \(L_t\) of a fixed integral topological class. The family is smoothly trivial, and its complex structure and holomorphic volume form converge on every compact subset as \(t\to0\).
* The central elliptic fibers cover \(U_0\), all have \(L_0\)-degree \(h\), and have trivial normal bundle. For every \(t\ne0\), every compact irreducible curve of \(U_t\) lies in a single divisor \(D_t\cong\mathbf A^1\times E\). Its compact curves are precisely the elliptic slices of this divisor, still of degree \(h\). No family of compact curves covers a three-dimensional open subset of \(U_t\).
* On each fixed smooth compact truncation, there are Ricci-flat Kähler forms in the fixed integral class converging to the chosen complete product Ricci-flat form on \(U_0\). A diagonal choice gives the same convergence on an increasing exhaustion. The deformed metrics are incomplete boundary metrics.

Thus smooth convergence of complex structures, local Ricci-flat Kähler metrics, holomorphic volume forms, and integral periods does not by itself preserve the covering elliptic family. The construction does not establish complete Ricci-flat metrics on \(U_t\) for \(t\ne0\), controlled metrics at infinity, or realizations inside compact Calabi–Yau threefolds. Those are stronger requirements. In particular, this is not a counterexample to the global deformation-finiteness problem.

## A complete algebraic Hamiltonian flow

Fix \(m\in\{2,3,4,6\}\), a primitive \(m\)-th root \(\zeta\), and an integer \(a\) coprime to \(m\). Use the affine presentation

\[
Y_m=\{(x,y,z)\in\mathbf C^3:xy=z^m-1\},
\qquad
g(x,y,z)=(\zeta^a x,\zeta^{-a}y,\zeta z).
\tag{1}
\]

This is the smoothing complex structure on the regular planar \(A_{m-1}\) ALE model. The cyclic action is an isometry of that metric, as in the preceding classification note. It is free: if \(g^k\), \(0<k<m\), fixed a point, the \(z\)-coordinate would vanish, so \(xy=-1\), whereas coprimality would force both nonzero coordinates to be fixed by nontrivial scalars.

The residue form is

\[
\Omega_Y=\frac{dx}{x}\wedge dz
\tag{2}
\]

on \(x\ne0\), and extends to a nowhere-zero holomorphic two-form on \(Y_m\). We have \(g^*\Omega_Y=\zeta\Omega_Y\).

Define

\[
D=x\partial_z+mz^{m-1}\partial_y,
\qquad
V=x^{m-1}D.
\tag{3}
\]

The derivation \(D\) preserves \(xy-z^m+1\), is locally nilpotent, and annihilates \(x\). Therefore \(V\) is locally nilpotent too. It generates an algebraic additive-group action \(\phi_s=\exp(sV)\), defined for every \(s\in\mathbf C\). Explicitly,

\[
x\longmapsto x,
\qquad
z\longmapsto z+s x^m,
\qquad
y\longmapsto y+\frac{(z+s x^m)^m-z^m}{x}.
\tag{4}
\]

The last expression is polynomial: every term in its numerator is divisible by \(x^m\). In particular, the action fixes \(\{x=0\}\) pointwise, since \(m\ge2\).

Contraction and conjugation give

\[
\iota_V\Omega_Y=-d\left(\frac{x^m}{m}\right),
\qquad
g_*V=\zeta V,
\qquad
g\phi_sg^{-1}=\phi_{\zeta s}.
\tag{5}
\]

Thus the action is holomorphic symplectic and has exactly the character needed for the elliptic quotient.

## Suspension and free finite quotient

Choose \(E=\mathbf C/\Lambda\) so that multiplication by \(\alpha=\zeta^{-1}\) preserves \(\Lambda\). For \(m=2\), any elliptic curve works; for \(m=3,6\), take a hexagonal lattice, and for \(m=4\), a square lattice. On \(Y_m\times\mathbf C_w\), let

\[
T_\lambda^t(y,w)=\bigl(\phi_{t\overline\lambda}(y),w+\lambda\bigr),
\qquad \lambda\in\Lambda.
\tag{6}
\]

Here the symbol \(y\) in the pair denotes a point of \(Y_m\). The action is free and properly discontinuous, because its second component is the lattice translation action. Its quotient \(Z_t\) is a holomorphic \(Y_m\)-bundle over \(E\).

The map

\[
\widetilde g(y,w)=(g(y),\alpha w)
\tag{7}
\]

normalizes (6). Indeed, \(\overline{\alpha\lambda}=\zeta\overline\lambda\), and (5) gives

\[
\widetilde g T_\lambda^t\widetilde g^{-1}=T_{\alpha\lambda}^t.
\tag{8}
\]

It therefore defines a residual order-\(m\) action on \(Z_t\). Set \(U_t=Z_t/\langle\widetilde g\rangle\).

There is an explicit smooth trivialization

\[
F_t:Y_m\times E\longrightarrow Z_t,
\qquad
F_t([y,w])=[\phi_{t\overline w}(y),w].
\tag{9}
\]

The formula is independent of the lift \(w\in\mathbf C\), by (6), and commutes with the residual action by (5). Hence the action on \(Z_t\) is smoothly conjugate to the free action on \(Y_m\times E\). In particular it remains free for every \(t\), and the finite quotient is a smooth threefold. The descended maps (9) identify all \(U_t\) smoothly with \(U_0\).

The forms \(\Omega_Y\wedge dw\) descend through both actions: the lattice action preserves the surface form, and the finite action multiplies its two factors by \(\zeta\) and \(\zeta^{-1}\). Thus \(K_{U_t}\cong\mathcal O_{U_t}\). The pulled-back complex structures and volume forms vary smoothly in \(t\) and converge in \(C^\infty\) on every fixed compact subset. The trivialization is a smooth one; it is not asserted to be holomorphic when \(t\ne0\).

## Algebraization and an integral Kähler class

The additive cocycle \(\lambda\mapsto t\overline\lambda\) defines a \(\mathbf G_a\)-torsor \(P_t\to E\), with class \(t\xi\in H^1(E,\mathcal O_E)\), where \(\xi\ne0\). One elementary check of nonvanishing is useful: triviality for \(t\ne0\) would give an entire \(f\) satisfying \(f(w+\lambda)-f(w)=t\overline\lambda\). Then \(f'\) is elliptic and entire, so constant; the resulting identity \(b\lambda=t\overline\lambda\) cannot hold for two real-linearly independent periods.

This torsor is algebraic. For example, encode it as the affine hyperplane \(u=1\) in the rank-two vector bundle with analytic transition

\[
(v,u,w)\longmapsto(v+t\overline\lambda\,u,u,w+\lambda).
\tag{10}
\]

GAGA over the projective curve \(E\) algebraizes the bundle, its extension structure, and the finite lift \((v,u,w)\mapsto(\zeta v,u,\alpha w)\). Equivalently, algebraic Čech representatives for \(t\xi\) give the whole parameter family. Classification of additive torsors by \(H^1(\mathcal O)\) is the usual abelian torsor correspondence; see [Stacks, §21.4](https://stacks.math.columbia.edu/tag/03AG).

The associated bundle

\[
Z_t=P_t\times^{\mathbf G_a}Y_m
\tag{11}
\]

uses the polynomial action (4). It is affine of finite type over \(E\), since this holds on every torsor-trivializing open subset. It is consequently quasi-projective. More precisely, for any integer \(h>0\),

\[
A=\mathcal O_E(h[0]),
\qquad
\pi_t^*A\text{ is ample on }Z_t.
\tag{12}
\]

This is [Stacks, Lemma 29.38.7(2)](https://stacks.math.columbia.edu/tag/0892): an ample line bundle stays ample under a quasi-affine pullback. The divisor \(h[0]\) is invariant under the elliptic finite action, so \(A\) has its natural linearization. The pulled-back linearization descends along the free finite quotient to a line bundle \(L_t\) on \(U_t\). Ampleness descends under a finite surjection. Thus \(L_t\) is ample, and \(U_t\) is a smooth quasi-projective Kähler threefold.

The construction gives a line bundle on the deformation family; its integral first Chern class is fixed under (9). On every central elliptic fiber, and on the surviving elliptic slices described below, its degree is \(h\). No very-ampleness statement for a prescribed \(h\) is needed or claimed.

The topology is also unchanged: \(b_1(U_t)=0\) and \(b_2(U_t)=1\). Indeed, transfer on the central quotient gives no invariant part of \(H^1(E,\mathbf R)\), no invariant part of \(H^2(Y_m,\mathbf R)\), and exactly the elliptic area class in degree two. Here \(H^1(Y_m)=0\), while its degree-two representation is the reduced permutation representation on the \(m\) monopoles, cyclically permuted by \(g\).

## Every compact curve is confined to a divisor

The function \(x\) is invariant under the additive action, and \(x^m\) is invariant under \(g\). Hence \(x^m\) is a global regular function on \(U_t\).

Suppose \(t\ne0\) and \(C\subset U_t\) is a compact irreducible curve. Lift it through the finite étale cover \(Z_t\to U_t\), and normalize a connected lifted component, obtaining a compact smooth curve \(\widetilde C\). The function \(x\) is constant on \(\widetilde C\), say \(x=c\).

If \(c\ne0\), the locus \(x=c\) in \(Z_t\) is the additive affine-line torsor over \(E\) with transition

\[
z\longmapsto z+t\overline\lambda\,c^m.
\tag{13}
\]

Its class is \(tc^m\xi\ne0\). The projection \(f:\widetilde C\to E\) cannot be constant, because the fiber in (13) is an affine line and contains no compact curve. Therefore \(f\) is a finite surjective map. The inclusion of \(\widetilde C\) would trivialize the pulled-back torsor. But

\[
f^*:H^1(E,\mathcal O_E)\longrightarrow H^1(\widetilde C,\mathcal O_{\widetilde C})
\tag{14}
\]

is injective: the trace map composed with pullback is multiplication by \(\deg f\ne0\). This contradicts the nonzero torsor class.

Consequently \(c=0\). On \(Y_m\), the locus \(x=0\) is the disjoint union of the \(m\) affine lines \(\{x=0,z^m=1\}\); the additive flow fixes each of them pointwise. On \(Z_t\), it is their product with \(E\). The finite action permutes these \(m\) components transitively and has trivial stabilizer on the set of components. Therefore

\[
D_t:=\{x^m=0\}_{\mathrm{red}}\subset U_t
\quad\cong\quad\mathbf A^1\times E.
\tag{15}
\]

Every compact irreducible curve of \(D_t\) is a fiber of its projection to \(\mathbf A^1\). This proves the claimed complete description of compact curves and the failure of coverage.

For \(m\ge3\), the surviving elliptic curves even retain trivial normal bundle. The vector field \(V\) vanishes to order at least two in the transverse coordinate \(x\), so the differential of every suspension transition on their rank-two normal bundle is the identity. Their actual reduced local family nevertheless has only one parameter, as (15) proves. For \(m=2\), the linear term in (4) is \(y\mapsto y+2s z x+O(x^2)\), so the normal bundle is a nontrivial extension of \(\mathcal O_E\) by itself when \(t\ne0\); it has one independent section. These facts distinguish actual motion from the dimension of the normal-bundle section space.

## Kähler convergence on a fixed compact truncation

Let \(\omega_Y\) be the chosen exact ALE Kähler form. It has a global real potential on the affine Stein surface \(Y_m\). To see this directly, write \(\omega_Y=d\beta\) with \(\beta\) real. Its \((0,1)\)-part is \(\bar\partial\)-closed, and \(H^1(Y_m,\mathcal O)=0\) gives \(\beta^{0,1}=\bar\partial f\). Reality then gives

\[
\omega_Y=\partial\bar\partial(f-\overline f)
=2i\partial\bar\partial\operatorname{Im}f.
\tag{16}
\]

Use the convention \(dd^c=i\partial\bar\partial\), and average the resulting potential \(\rho\) over \(\mu_m\). Let \(\omega_E\) be the flat area-one form on \(E\). The central product form is

\[
\omega_0=dd^c\rho+h\omega_E.
\tag{17}
\]

The gauge-invariant function

\[
\rho_t([y,w])=\rho\bigl(\phi_{-t\overline w}(y)\bigr)
\tag{18}
\]

is well-defined on \(Z_t\), invariant under its finite action, and hence defines a global smooth function on \(U_t\). The form \(\pi_t^*\omega_E\) on \(Z_t\) is likewise invariant and descends, even though \(U_t\) itself maps naturally only to \(E/\mu_m\). Define the closed real \((1,1)\)-form

\[
\omega_t'=dd^c_{J_t}\rho_t+h\pi_t^*\omega_E
\tag{19}
\]

using this descended notation. It represents \(c_1(L_t)\).

On each fixed smooth compact truncation of \(U_0\), identified by (9), these forms converge in \(C^\infty\) to (17). Positivity is open, so (19) is Kähler on that truncation for all sufficiently small \(t\). This gives the stated local convergence with the fixed integral class. Each entire \(U_t\) separately has a global Kähler form by quasi-projectivity. No same-class positive extension of (19) agreeing on all truncations, or complete Ricci-flat extension, is inferred here.

## What a persistence theorem would need

The primary compact result [Bakker et al., *Deformations of fibered Calabi–Yau varieties*, Theorem 1.1](https://benjamin-bakker.github.io/fibered_CY.pdf#page=2) assumes a smooth projective family of K-torsion varieties, \(H^2(X_0,\mathcal O)=0\), and an existing global fibration with projective base. It extends that fibration. Theorem 1.2 instead assumes a smooth proper Kähler family and an extending line bundle that is semiample centrally; a homologically equivalent extension remains relatively semiample. Neither theorem applies to the nonproper total spaces here.

The same paper's Example 3.3 constructs a strict projective Calabi–Yau threefold \(D\subset\mathbf P^3\times\mathbf P^1\) of bidegree \((4,2)\) with an elliptic curve of normal bundle \(\mathcal O_C^2\) and obstructed embedded deformations. One starts with a quartic K3 containing a line, takes a residual plane cubic, and chooses the coefficient of the mixed base term to vanish on that cubic. This concerns one curve, not a pre-existing covering family; the suspension above treats the latter issue directly. See [§3, pp. 12–14](https://benjamin-bakker.github.io/fibered_CY.pdf#page=12).

A sufficient local replacement would be a relative Douady component over the ambient deformation parameter that is smooth of relative dimension two near the central family, together with a universal evaluation map that is locally biholomorphic centrally. The inverse function theorem then preserves a nearby covering family after shrinking. Smoothness of the central family alone does not give this relative smoothness. Its first-order necessary condition includes the vanishing of the ambient deformation's image in \(H^1(C,N_{C/U_0})\). For the suspension, that class is the nonzero additive cocycle multiplied by the transverse vector \(V\) at the chosen central fiber; it is nonzero away from the fixed divisor.

## An unmarked curve count does not force coverage

There is a separate obstruction to replacing curve persistence by a nonzero genus-one count. For a compact smooth surface \(S\), [Edidin–Qin, Lemma 2.3, equations (2.15)–(2.17)](https://arxiv.org/pdf/math/0601257#page=5) calculate the fiber-class theory of \(E\times S\). In degree one, the actual unmarked elliptic-curve moduli space is \(S\), its obstruction bundle is \(T_S\), and its virtual cycle is \(c_2(T_S)\cap[S]\), of dimension zero. More generally their connected fiber invariant is \(\chi(S)\sigma_1(d)/d\). Thus an existing two-dimensional family can carry only a zero-dimensional virtual count.

For the central quotient \(p:U_0\to B=Y_m/\mu_m\), relative duality and \(K_{U_0}\cong\mathcal O\) give

\[
R^1p_*\mathcal O_{U_0}\cong K_B,
\qquad
\operatorname{Ob}\cong T_B\otimes K_B\cong\Omega_B^1.
\tag{20}
\]

This rank-two obstruction bundle on the surface \(B\) again has top Chern class \(c_2(B)\). Its rank is compatible with isolated zeros of an obstruction section, so a numerical count would not by itself require an open covering family.

Moreover \(B\) is noncompact, so this family is not a proper moduli space and does not directly define a numerical ordinary Gromov–Witten invariant. Its Euler characteristic is \(1\), whereas the ALE Chern–Weil mass is

\[
\int_B c_2(g_B)=1-\frac1{m^2}.
\tag{21}
\]

Their difference is the end contribution already computed in the ALE classification note. The fractional curvature cost cannot simply be relabeled as a compact curve count. Obtaining low-degree curves through a very general point still requires an incidence or relative-persistence mechanism beyond the available metric budget.

## Ricci-flat metrics on a fixed domain

The preceding Kähler construction can be strengthened locally without claiming a complete metric. The following boundary lemma records all hypotheses needed for this step.

Let \(M\) be a smooth compact connected manifold with smooth nonempty boundary. Suppose \(J_t\) is a smooth family of integrable complex structures on a neighborhood of \(M\), \(\Omega_t\) is a smoothly varying nowhere-zero holomorphic volume form, and \(\omega_t^0\) is a smooth family of positive closed real \((1,1)\)-forms. Assume \(\omega_0^0\) is Ricci-flat and its volume form is \(c_0\nu_0\), where \(\nu_t\) is the positive real volume form associated to \(\Omega_t\), and \(c_0>0\) is constant. Then, for sufficiently small \(t\), there is a real function \(u_t\), zero on \(\partial M\), such that

\[
\omega_t=\omega_t^0+dd^c_{J_t}u_t>0,
\qquad
\omega_t^3=c_0\nu_t,
\qquad
u_t\longrightarrow0\quad\text{smoothly on }M.
\tag{22}
\]

In particular \(\omega_t\) is Ricci-flat and has the same de Rham class as \(\omega_t^0\).

Here is the analytic argument. Fix an integer \(k\ge2\) and \(0<\alpha<1\). On the open set where the perturbed form is positive, consider

\[
\mathcal F(t,u)
=\log\frac{(\omega_t^0+dd^c_{J_t}u)^3}{c_0\nu_t},
\qquad
u\in C^{k+2,\alpha}(M;\mathbf R),
\quad u|_{\partial M}=0.
\tag{23}
\]

This is a smooth map to \(C^{k,\alpha}(M;\mathbf R)\), and \(\mathcal F(0,0)=0\). Its derivative in \(u\) is a fixed positive multiple of the scalar Laplacian of \(\omega_0^0\), with zero Dirichlet boundary condition. The Dirichlet Laplacian is an isomorphism between these Hölder spaces: uniqueness follows from the maximum principle, and existence and the boundary estimates are the usual uniformly elliptic Dirichlet theory. The Banach implicit function theorem gives (22); elliptic boundary regularity gives smoothness and smooth convergence. The equation makes the logarithm of the volume ratio constant, so the Ricci form vanishes.

Strict pseudoconvexity of the boundary is unnecessary for this local argument. Positivity is an open condition near the already positive central form, and the linearized scalar boundary problem is elliptic on every smooth domain. There is also no missing total-volume compatibility condition: the domain has boundary, and fixing \(u\) there does not fix the normal derivative or the boundary flux of \(dd^c u\). The constant \(c_0\) in (23) is held fixed throughout.

Apply the lemma to a smooth compact truncation \(M\subset U_0\), using the explicit differentiable identification with \(U_t\). The line bundles \(L_t\) form a relative holomorphic line bundle and have one fixed smooth topological class. On the central space, the averaged global ALE potential and a Hermitian metric on \(\mathcal O_E(h[0])\) give a Hermitian metric on \(L_0\) whose normalized curvature is the product Ricci-flat Kähler form \(\omega_0\). Extend that Hermitian metric smoothly to \(L_t\) on a neighborhood of \(M\). Its curvature \(\omega_t^0\) is closed, of type \((1,1)\) for \(J_t\), represents \(c_1(L_t)\), converges to \(\omega_0\), and is positive for small \(t\). These are precisely the reference forms required in (23). The relative holomorphic volume forms provide \(\nu_t\), with the central product normalization fixing \(c_0\).

For every nonzero sufficiently small \(t\), the resulting metric is Ricci-flat on the interior of \(M\), while every compact holomorphic curve contained there remains confined to the divisor \(D_t\). Thus even the Ricci-flat condition on a fixed bounded neighborhood does not force the local covering family to persist.

Choose smooth compact domains \(M_j\) exhausting \(U_0\). Applying the lemma separately on each \(M_j\), choose \(t_j\ne0\) so small that the pulled-back metric and complex structure are within \(1/j\) of their central values in \(C^j\) on \(M_j\). This gives Ricci-flat Kähler metrics in the integral class on an increasing sequence of domains that converge smoothly on every compact subset to the complete central model. Their domains still have boundary; no compatibility between the different boundary solutions and no complete extension is claimed.

This exhaustion can also obey the numerical local curvature budget. For example take \(h=3\). The central total mass is \(3(1-m^{-2})<3\). Smooth dependence on each fixed \(M_j\) permits the additional choice

\[
\int_{M_j}c_2(g_{t_j})\wedge\omega_{t_j}<12.
\tag{24}
\]

The density is nonnegative for these Ricci-flat Kähler metrics. Equation (24) is a bound on an incomplete domain, not a claim that the domain has a compact filling with \(c_2H=12\). The local line bundle is ample; a primitive very ample extension to a compact threefold is also not constructed.

## Ordinary periods and growth at the end

The deformation is invisible to the ordinary de Rham periods of the local holomorphic volume form. Put \(f=x^m/m\). Under the inverse of the smooth gauge, which applies \(\phi_{t\bar w}\) to the \(Y_m\)-coordinate, (5) gives

\[
\Omega_t
=\Omega_0-t\,df\wedge dw\wedge d\bar w
=\Omega_0-t\,d\bigl(f\,dw\wedge d\bar w\bigr)
\tag{25}
\]

as forms on the fixed differentiable space. Both \(f\) and \(dw\wedge d\bar w\) are invariant under the residual cyclic action, so the primitive in (25) descends to \(U_0\). All periods over transported compact three-cycles are therefore unchanged. This is a nonproper phenomenon and does not contradict local Torelli for compact Calabi–Yau threefolds.

There is, however, a concrete obstruction to treating this family as a uniformly decaying deformation at the ALE end. The asymptotic coordinates have weights

\[
\operatorname{wt}(x)=\operatorname{wt}(y)=m,
\qquad
\operatorname{wt}(z)=2.
\]

On the covering cone \(\mathbf C^2\), write \(x=u^m\), \(y=v^m\), and \(z=uv\). The leading Hamiltonian vector field becomes a nonzero constant multiple of \(u^{m^2-1}\partial_v\). Consequently

\[
|V|\asymp r^{m^2-1}
\tag{26}
\]

on every fixed cone sector on which \(|u|\asymp r\). In the explicit smooth gauge, the deformed \((0,1)\)-distribution is generated by the vertical \((0,1)\)-vectors and a horizontal vector of the form \(\partial_{\bar w}-tV\), with the sign depending on the direction of the identification. The vertical complex structure is unchanged. Thus the horizontal-to-vertical block of \(J_t-J_0\) has norm comparable to \(|t|\,|V|\), and is unbounded at infinity for fixed \(t\ne0\).

In particular, no \(J_t\)-Hermitian metric can be uniformly quasi-isometric to the product metric in this fixed gauge. Indeed, if \(C^{-1}g_0\le g\le Cg_0\) and \(g\) is \(J_t\)-Hermitian, then \(|J_t v|_{g_0}\le C|v|_{g_0}\), contradicting the unbounded mixed block. This excludes product asymptotics in the specified identification, rather than every possible complete asymptotic geometry.

The first-order deformation class is represented, up to sign and a nonzero scalar convention, by \(V\otimes d\bar w\). Its harmonic \(d\bar w\)-component on the compact elliptic factor cannot be changed by adding the \(\bar\partial\) of a globally defined periodic vector field: averaging the derivative in the elliptic variable gives zero. It therefore has no representative that decays uniformly at the end in this marked product structure.

This identifies the relevant distinction between the local countermodel and a possible complete classification theorem. The parameter permitted by the bounded-domain construction may shrink with the exhaustion. Neither (26) nor the infinitesimal averaging argument proves that \(U_t\) admits no complete finite-energy Ricci-flat metric in some other asymptotic description. A theorem forcing controlled complete asymptotics or eliminating the nontrivial additive monodromy would be additional global input.

## A complete metric obstruction from dual end bounds

There is a sufficient end condition that rules out complete Ricci-flat extensions on these particular deformations. It requires two compatible bounds, rather than only a curvature integral.

Work on the finite cover \(Z_t\to U_t\) before the residual cyclic quotient. The translation coordinate defines a global closed holomorphic one-form \(\alpha=dw\) and a global holomorphic vector field \(W=\partial_w\), since the lattice monodromy is independent of \(w\). They satisfy \(\alpha(W)=1\). Suppose a complete Ricci-flat Kähler metric on \(Z_t\) satisfies, for some \(a>0\),

\[
\limsup_{p\to\infty}|\alpha|_g^2\le a,
\qquad
\limsup_{p\to\infty}|W|_g^2\le a^{-1}.
\tag{27}
\]

Here \(p\to\infty\) means escape from every compact subset, and the norms on tangent and cotangent vectors are dual Hermitian norms. These bounds hold, for example, under genuine product asymptotics in which the specified \(\alpha\) and \(W\) approach dual constant tensors.

The Bochner formulas for holomorphic tangent and cotangent sections, with vanishing Ricci tensor, show that both squared norms are subharmonic. If either norm exceeded its bound in (27), it would attain a strictly larger maximum on a compact set, contradicting the strong maximum principle. Thus the two bounds hold everywhere. On the other hand, Cauchy–Schwarz gives

\[
1=|\alpha(W)|^2
\le |\alpha|_g^2|W|_g^2\le1.
\tag{28}
\]

Equality forces \(|\alpha|_g^2=a\), \(|W|_g^2=a^{-1}\), and metric duality at every point. The Bochner formulas then force both tensors to be parallel. In particular, \(\ker dw\) is orthogonal to \(W\), and the real and imaginary parts of \(W\) generate parallel translations. On the original universal cover \(Y_m\times\mathbf C\), the metric is therefore a product in the original coordinates, with its \(Y_m\)-metric independent of \(w\). Consequently every prescribed monodromy \(\phi_{t\bar\lambda}\) must be an isometry of that transverse metric.

For \(t\ne0\) this is impossible. The nonidentity map \(\phi_{t\bar\lambda}\), for any nonzero lattice element \(\lambda\), fixes \(\{x=0\}\) pointwise and has unipotent derivative there. For \(m=2\) the derivative has a nontrivial unipotent shear; for \(m\ge3\) it is the identity because the vector field vanishes to higher order along that divisor. An isometry fixing a point has an orthogonal, hence semisimple, derivative. A unipotent such derivative must be the identity, and an isometry of a connected Riemannian manifold is determined by its value and derivative at one point. It would follow that \(\phi_{t\bar\lambda}\) is the identity, contrary to (4).

Thus a complete Ricci-flat metric satisfying (27) can occur in this family only at \(t=0\). No decay rate is needed in this criterion. Both compatible end bounds are essential to the argument, and finite \(L^2\)-curvature alone has not been shown to supply them. The global finite cover, the specific form \(dw\), and the specific vector field \(\partial_w\) are also used; an unrelated torus cover that exists only near infinity does not suffice.
