# Local weighted solvability and a regular conic collar

Date: 2026-11-01. Status: a local sufficient theorem and an explicit domain obstruction; new arguments await independent review. This does not establish analytic realization of every unpolarized metric limit.

## Result

The boundary issue in the [bubble algebraization note](metric-bubble-algebraization.md) has a precise operator formulation. A coercive estimate on compactly supported test forms is not enough, even when the data to be solved are compactly supported. The needed estimate is on the full Neumann graph domain, or just its closed-form sector.

There is a positive result when the limiting cone has a smooth link. Smooth convergence on its outer annulus supplies a uniformly strictly pseudoconvex collar. Boundary subellipticity prevents escape of test-form mass through that collar; the Ricci-flat Bochner identity and interior Sobolev inequality prevent concentration at the vertex. This gives a uniform local weighted solver and lifts Lipschitz holomorphic functions from the cone to the approximating domains. No integral polarization or globally plurisubharmonic approximating weight is required.

The unrestricted case still permits singular rays meeting every outer sphere. That case does not supply the regular collar used here.

## The operator domain

On a smoothly bounded domain \(D\) in a complex manifold with smooth weight \(\phi\), let

\[
T=\bar\partial_{\max}:L^2_{0,0}(D,e^{-\phi})\longrightarrow L^2_{0,1}(D,e^{-\phi}),
\qquad
S=\bar\partial_{\max}:L^2_{0,1}(D,e^{-\phi})\longrightarrow L^2_{0,2}(D,e^{-\phi}).
\tag{1}
\]

The adjoint \(T^*\) is the weighted Neumann adjoint. For smooth one-forms its domain imposes vanishing complex-normal component at \(\partial D\), not vanishing of every boundary coefficient. The relevant energy is

\[
Q_\phi(v)=\|Sv\|_\phi^2+\|T^*v\|_\phi^2,
\qquad v\in\operatorname{Dom}S\cap\operatorname{Dom}T^*.
\tag{2}
\]

**Lemma 1.** If

\[
\|v\|_\phi\le C\|T^*v\|_\phi
\quad\text{for }v\in\operatorname{Dom}T^*\cap\ker S,
\tag{3}
\]

then every \(f\in\ker S\) has a solution \(Tu=f\) with \(\|u\|_\phi\le C\|f\|_\phi\). In particular, full graph-domain coercivity \(\|v\|_\phi^2\le C^2Q_\phi(v)\) suffices.

**Proof.** Let \(P\) be the orthogonal projection to \(\ker S\). Since \(\operatorname{ran}T\subset\ker S\), for any \(v\in\operatorname{Dom}T^*\) the vector \(Pv\) belongs to \(\operatorname{Dom}T^*\) and satisfies \(T^*Pv=T^*v\). Thus

\[
|\langle f,v\rangle|=|\langle f,Pv\rangle|
\le C\|f\|_\phi\|T^*v\|_\phi.
\]

This defines a bounded functional on \(\operatorname{ran}T^*\). Hahn–Banach and Riesz representation give \(u\) with the stated norm and \(\langle u,T^*v\rangle=\langle f,v\rangle\). Since \(T\) is closed, this is \(Tu=f\). ∎

The boundary condition and density of smooth forms satisfying it are standard; see [Haslinger, *Complex analysis, the \(\bar\partial\)-Neumann problem, and Schrödinger operators*, Proposition 4.7, Proposition 4.12 and Remark 4.13(c)](https://www.mat.univie.ac.at/~has/dbar/dbar1.pdf#page=48). Compact tests alone are not a core for (2). On an ordinary Euclidean ball, compact-test closure in this joint graph norm has zero full trace, whereas Neumann forms may have nonzero tangential trace.

Sun–Zhang explicitly use completeness to pass their compact-test estimate to the joint domain in [arXiv:2610.29891v1, Theorems 2.4–2.5](https://arxiv.org/html/2610.29891v1#S2.SS2). Their Question 5.1 asks for a local analogue; it does not supply that passage on a ball with outer boundary.

## Compact tests do not suffice

**Proposition 2.** There is a Ricci-flat Kähler domain of complex dimension three on which compactly supported tests obey an unweighted coercive estimate, but a smooth compactly supported \(\bar\partial\)-closed \((0,1)\)-form has no distributional primitive.

**Proof.** Let \(M=\mathbf C^3/\Lambda\) be a flat complex torus. Remove a small closed coordinate ball \(\overline B\), and put \(D=M\setminus\overline B\). For a compactly supported smooth one-form \(v\) on \(D\), the Ricci-flat Bochner identity and Dirichlet Poincaré inequality give

\[
\|v\|_2^2\le C\|\nabla v\|_2^2
=2C\bigl(\|\bar\partial v\|_2^2+\|\bar\partial^*v\|_2^2\bigr).
\tag{4}
\]

Take a nonzero global parallel form \(\gamma=d\overline z_1\). Choose a smooth cutoff \(\chi\) supported in the coordinate chart and equal to one on a neighborhood of \(\overline B\), and extend \(\chi\overline z_1\) by zero to \(M\). The form

\[
f=\gamma-\bar\partial(\chi\overline z_1)
\tag{5}
\]

is smooth and closed on \(M\), vanishes near \(\overline B\), and has nonzero Dolbeault class \([\gamma]\). Its restriction is therefore compactly supported in \(D\). If \(\bar\partial u=f\) on \(D\) distributionally, then \(u\) is holomorphic on the collar where \(f=0\). Hartogs extension across the ball, followed by gluing on that collar, extends \(u\) to a distributional solution on \(M\). This contradicts \([f]=[\gamma]\ne0\). ∎

This is not a counterexample on a sufficiently small metric ball or on the strict CY class. It shows exactly why an argument using only (4), zero extension, or a changed minimal realization cannot establish the desired local conclusion without further domain information.

## Regular conic collar

Here is one geometric package that supplies the missing domain estimate. Work in complex dimension three. Let \((M_i,g_i,J_i,p_i)\) be Ricci-flat Kähler manifolds with uniform noncollapse on balls of radius two, converging in pointed GH sense to a Ricci-flat Kähler cone \(C(Y)\). Assume that the cone is smooth away from its vertex, so \(Y\) is a smooth compact link. Use smooth Kähler convergence on compact regular annuli.

Choose smoothly bounded domains \(D_i\), enclosing \(p_i\), with the following properties:

* Their closures converge to \(\overline D_\infty=\{r\le1\}\subset C(Y)\), with volume convergence and smooth Kähler convergence away from the vertex.
* A fixed-width collar of \(\partial D_i\) is identified smoothly with a collar of \(\{r=1\}\), with all coefficients converging. The inward sides agree under this identification.
* Smooth weights \(\phi_i\) satisfy uniform bounds for \(|\phi_i|+|d\phi_i|\), and converge smoothly on every regular compact subset, including the collar, to \(\phi_\infty=a r^2/2\), where \(a>0\).

The first two conditions can be obtained by taking the image of a conic level sphere in the smooth annulus and its bounded inside domain. Equivalently, one may include these explicit domain conditions in the hypothesis. The sphere is strictly pseudoconvex because \(r^2\) is a strict Kähler potential on the regular cone. This property persists on \(\partial D_i\). The weights may be constructed by Lipschitz extension and smoothing, followed by patching on successively larger regular annuli; their Hessians are not assumed positive on the interiors.

The uniform local Sobolev inequality used below is

\[
\|w\|_{L^3}^2\le C\bigl(\|dw\|_2^2+\|w\|_2^2\bigr)
\tag{6}
\]

for functions supported in the ambient interior ball. It follows from the Ricci bound and noncollapse. It can instead be supplied as an explicit analytic hypothesis.

**Theorem 3.** In this setting, there is \(C<\infty\) such that, for all sufficiently large \(i\),

\[
\|v\|_{\phi_i}^2\le C Q_{\phi_i}(v)
\quad\text{for every }v\in\operatorname{Dom}S_i\cap\operatorname{Dom}T_i^*.
\tag{7}
\]

Consequently every weighted \(L^2\), distributionally \(\bar\partial\)-closed \((0,1)\)-form \(f\) on \(D_i\) admits a solution with

\[
\bar\partial u=f,
\qquad \|u\|_{\phi_i}^2\le C\|f\|_{\phi_i}^2.
\tag{8}
\]

**Proof.** Suppose (7) fails. By density in the Neumann graph domain, take smooth forms satisfying the normal boundary condition, with

\[
\|v_i\|_{\phi_i}=1,
\qquad Q_{\phi_i}(v_i)\longrightarrow0.
\tag{9}
\]

There are two separate compactness arguments.

First, choose an interior cutoff \(\zeta_i\), equal to one on a fixed inner ball and vanishing before the outer collar, with a uniform derivative bound. The compact-support Bochner estimate of [Sun–Zhang, Lemma 2.1](https://arxiv.org/html/2610.29891v1#S2.SS1), applied to \(\zeta_i v_i\), gives

\[
\|\nabla(e^{-\phi_i/2}\zeta_i v_i)\|_2^2\le C.
\tag{10}
\]

Only the first derivative of \(\phi_i\) occurs in this bound. Kato's inequality and (6) give a uniform \(L^3\) bound for \(\zeta_i v_i\). Thus

\[
\int_{B(p_i,\varepsilon)}|v_i|^2\le C\operatorname{Vol}(B(p_i,\varepsilon))^{1/3}
\le C'\varepsilon^2.
\tag{11}
\]

Test-form mass cannot concentrate at the vertex. Interior elliptic compactness gives strong \(L^2\) convergence on compact regular subsets after a subsequence.

Second, strict pseudoconvexity supplies a boundary subelliptic estimate of order \(1/2\). For a cutoff \(\tau_i\) supported in the fixed collar, it gives

\[
\|\tau_i v_i\|_{H^{1/2}}^2
\le C\bigl(Q_{\phi_i}(v_i)+\|v_i\|_{\phi_i}^2\bigr).
\tag{12}
\]

The constants are uniform because the collar coefficients converge smoothly and its Levi form has a fixed positive lower bound. This is a local boundary estimate; it does not assume any positivity of \(\phi_i\) in the interior. The classical input is described in [D'Angelo–Kohn, *Subelliptic Estimates and Finite Type*, §3 and §9](https://library.slmath.org/books/Book37/files/dangelo.pdf), including the strongly pseudoconvex \(1/2\)-estimate and domains in complex manifolds. In fixed collar coordinates, Rellich compactness for \(H^{1/2}\) gives strong \(L^2\) compactness up to the boundary. In particular mass cannot escape into a thinning outer boundary layer.

Together, (11)–(12) give a limit form \(v_\infty\) on \(D_\infty\setminus\{0\}\), of weighted norm one, satisfying

\[
\bar\partial v_\infty=0,
\qquad \bar\partial^*_{\phi_\infty}v_\infty=0.
\tag{13}
\]

It has finite \(W^{1,2}\) norm near the vertex by (10). The outer Neumann condition also passes to the limit: test the adjoint identity against smooth functions supported in the common collar, using strong \(L^2\) convergence there and smooth convergence of the coefficients. Thus (13) has the correct boundary realization, not merely the formal interior equation.

The vertex does not add a boundary term. The radial Hardy inequality in real dimension six, applied to \(|v_\infty|\) and Kato's inequality, gives

\[
\int_{r<1/2}r^{-2}|v_\infty|^2<\infty.
\tag{14}
\]

For a radial cutoff \(\chi_\varepsilon\) vanishing at \(r<\varepsilon\), equal to one at \(r>2\varepsilon\), its derivative error is bounded by the integral of \(r^{-2}|v_\infty|^2\) on \(\{\varepsilon<r<2\varepsilon\}\), and tends to zero. Hence

\[
Q_{\phi_\infty}(\chi_\varepsilon v_\infty)\longrightarrow0.
\tag{15}
\]

The weighted Bochner–Kodaira identity with outer Neumann boundary condition has nonnegative Levi boundary term on the conic sphere. Its interior weight term is uniformly positive, since \(\phi_\infty=a r^2/2\). Applying this identity to the cut-off forms, with standard graph-domain approximation away from the vertex, gives

\[
Q_{\phi_\infty}(\chi_\varepsilon v_\infty)
\ge c_a\|\chi_\varepsilon v_\infty\|_{\phi_\infty}^2,
\qquad c_a>0.
\tag{16}
\]

Equations (15)–(16) contradict the norm-one limit. This proves (7); Lemma 1 proves (8). ∎

The proof does not infer the full estimate from compact tests. Compact tests control only the inner part of a possible near-kernel sequence; the independent boundary estimate (12) supplies the missing compactness.

## Lifting an actual cone function

**Corollary 4.** In the setting of Theorem 3, let \(F\) be a holomorphic function on the regular cone ball of radius slightly greater than one, continuous and Lipschitz across the vertex. Then there are holomorphic functions \(F_i\) on \(D_i\) converging smoothly to \(F\) on compact regular subsets and uniformly on each smaller closed cone ball.

**Proof.** The scalar version of the [map-transfer construction](metric-projective-limit.md#transfer-to-a-smooth-approximant) gives smooth \(\widetilde F_i\) with one derivative bound, matching the transported \(F\) on increasing compact regular subsets. The complement has vanishing volume; hence

\[
\|\bar\partial\widetilde F_i\|_2\longrightarrow0.
\]

Apply (8) to obtain \(u_i\) with \(\bar\partial u_i=\bar\partial\widetilde F_i\) and \(\|u_i\|_2\to0\). Then \(F_i=\widetilde F_i-u_i\) is holomorphic. Interior elliptic estimates on a fixed regular compact subset give \(u_i\to0\) smoothly there, since its inhomogeneous data tend smoothly to zero. The holomorphic functions \(F_i\) have uniformly bounded \(L^2\) norms. Interior harmonic mean-value and gradient estimates on noncollapsed Ricci-flat balls therefore give uniform bounds and equicontinuity on each smaller ball. Their convergence on the dense regular set identifies the uniform limit with \(F\). ∎

This is actual holomorphic function production on approximating domains. A full analytic-space realization still requires a compatible collection of functions, separation and local properness. No such global realization is asserted merely from Corollary 4.

## Remaining case

The regular-link hypothesis is substantive. If a cone has a positive-dimensional singular set, its link meets that set, so no whole outer conic sphere lies in the smooth convergence region. The uniform collar estimate (12) is then not supplied by the argument. Shrinking the radius leaves the same singular directions; it does not repair this defect. A general replacement could be a boundary compactness estimate that tolerates those directions, or an alternative domain with controlled pseudoconvex boundary.

The torus example isolates the formal domain mistake, while Theorem 3 shows a sufficient way to avoid it. Neither result asserts the full local theorem in Sun–Zhang Question 5.1, a uniformly bounded diameter representative in every deformation class, or unrestricted deformation finiteness.
