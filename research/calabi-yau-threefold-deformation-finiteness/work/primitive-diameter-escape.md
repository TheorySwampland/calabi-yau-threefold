# Degree growth forces normalized diameter escape

Date: 2026-10-14. Status: complete argument from the cited metric compactness and contact-filling results, pending independent review. The degree bound is non-effective. This note removes the additional critical-curvature hypothesis from the earlier conditional metric argument; it does not establish an unconditional degree bound or settle the full deformation-finiteness problem.

## Statement

Let \(X\) be a smooth projective Calabi–Yau threefold with

\[
K_X\cong\mathcal O_X,\qquad h^1(X,\mathcal O_X)=h^2(X,\mathcal O_X)=0,
\qquad \operatorname{Pic}(X)/\operatorname{tors}=\mathbf Z[H],
\]

where \(H\) is ample. Write \(d=H^3\), and let \(g\) be the Ricci-flat Kähler metric with

\[
[\omega]=\frac{c_1(H)}{d^{1/3}},\qquad
\int_X\omega^3=1,\qquad \operatorname{Vol}_g(X)=\frac16.
\tag{1}
\]

**Theorem.** For every \(D>0\), there is a finite, non-effective \(B(D)\) such that

\[
c_2(X)H=12,\qquad \operatorname{diam}(X,g)\le D
\quad\Longrightarrow\quad H^3\le B(D).
\tag{2}
\]

Consequently, any sequence in this branch with \(H_i^3\to\infty\) satisfies

\[
\operatorname{diam}(X_i,g_i)\longrightarrow\infty.
\tag{3}
\]

The same proof gives \(B(D,C)\) under \(0<c_2(X)H\le C\). No uniform bound on \(\int|\operatorname{Rm}|^3\) is assumed. The hypotheses imply \(b_1(X)=0\) and \(b_2(X)=1\), which are the topology used below.

## A quotient-collar obstruction

The following lemma strengthens the small-domain collar criterion in [the exact-bubble note](primitive-exact-bubble-obstruction.md). It requires neither a diameter bound on the enclosed domain nor a small-volume estimate.

**Lemma.** Let \((X,\omega,J)\) be a connected compact Kähler threefold with \(b_1(X)=0\), \(b_2(X)=1\). Let \(G\subset U(3)\) be a nontrivial finite group acting freely on \(S^5\). There is no embedded, cooriented hypersurface \(\Sigma\cong S^5/G\) with a collar satisfying all of the following:

* The designated interior side is strictly pseudoconvex.
* Its induced contact structure is contactomorphic, with its positive coorientation, to the standard contact structure on \(S^5/G\).
* On the collar, \(\omega=d\beta\), and the boundary orientation of the designated interior side satisfies

\[
\int_\Sigma\beta\wedge\omega^2>0.
\tag{4}
\]

In particular, a Kähler collar sufficiently smoothly close to an outward spherical collar in the flat quotient \(\mathbf C^3/G\) is impossible.

**Proof.** A connected cooriented embedded hypersurface in a compact manifold with \(b_1=0\) separates: otherwise a closed curve could have intersection number one with it, giving a nonzero real cohomology class of degree one. Denote the closures of the designated interior and the other component by \(W\) and \(V\), respectively, so that

\[
\partial W=\Sigma,\qquad \partial V=-\Sigma.
\]

The finite sphere quotient is a real homology sphere. The Mayer–Vietoris sequence, applied after adding collars, therefore gives

\[
H^2(X,\mathbf R)\cong H^2(W,\mathbf R)\oplus H^2(V,\mathbf R).
\tag{5}
\]

Suppose \([\omega|_V]=0\), and choose \(\theta\) with \(d\theta=\omega|_V\). On \(\Sigma\), the form \(\theta-\beta\) is closed and hence exact because \(H^1(\Sigma,\mathbf R)=0\). Stokes' theorem and (4) give

\[
0<\int_V\omega^3
=-\int_\Sigma\theta\wedge\omega^2
=-\int_\Sigma\beta\wedge\omega^2<0,
\]

a contradiction. Thus \(H^2(V,\mathbf R)\ne0\). Equation (5) and \(b_2(X)=1\) now imply

\[
H^2(W,\mathbf R)=0,\qquad \omega|_W\text{ is exact}.
\tag{6}
\]

The interior of a compact strictly pseudoconvex complex domain is 1-convex: near the boundary, minus the logarithm of a strictly pseudoconvex defining function supplies a strictly plurisubharmonic exhaustion outside a compact set. Its Remmert reduction has a compact analytic exceptional set. Exactness of the Kähler form excludes every positive-dimensional compact analytic subvariety \(Z\), since for \(k=\dim_{\mathbf C}Z>0\),

\[
0=\int_Z\omega^k>0.
\]

The exceptional set is therefore empty, and the interior is Stein. The standard strictly pseudoconvex Stein-domain construction, with an inward collar adjustment if necessary, supplies a Stein, hence Weinstein, filling of the contact boundary of \(W\). This uses the usual 1-convex/Remmert argument also recalled in [Conlon–Hein, Appendix A](https://arxiv.org/pdf/1205.6347#page=25); it does not require an asymptotically conical metric on \(W\).

But [Zhou, Proposition 2.5](https://arxiv.org/html/2208.06086v3#S2.SS1) states that the standard contact link \(S^{2n-1}/G\), for a nontrivial finite \(G\subset U(n)\) acting freely on the sphere and \(n\ge3\), has no Weinstein filling. Applying this with \(n=3\) is the contradiction. No terminality hypothesis on the quotient is needed for this proposition. \(\square\)

For the last assertion, let a fixed flat quotient annulus carry \(\omega_0=d\beta_0\), with \(\beta_0\) the radial primitive. Smooth convergence of Kähler forms on the annulus gives primitives \(\beta_i\to\beta_0\): its real second cohomology vanishes, and one may use a fixed continuous right inverse for \(d\) on exact two-forms. Hence the integral in (4) stays positive. Strict pseudoconvexity is open under smooth convergence of the complex structure, and Gray stability identifies the nearby contact distribution with the standard one. These facts concern only the collar, not the geometry of either complementary domain.

## Vanishing curvature and an unpolarized orbifold limit

Suppose (2) fails. After passing to a sequence, take

\[
d_i\longrightarrow\infty,\qquad c_2(X_i)H_i=12,
\qquad \operatorname{diam}(X_i,g_i)\le D.
\]

The Ricci-flat Kähler Chern–Weil identity, with a fixed positive normalization constant \(a_{\rm CW}\), yields

\[
E_i:=\int_{X_i}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
=a_{\rm CW}\,c_2(X_i)[\omega_i]
=12a_{\rm CW}d_i^{-1/3}\longrightarrow0.
\tag{7}
\]

Hölder's inequality and (1) then give

\[
\int_{X_i}|\operatorname{Rm}_{g_i}|\,dV_{g_i}
\le\frac1{\sqrt6}E_i^{1/2}\longrightarrow0.
\tag{8}
\]

Ricci curvature is zero. Bishop–Gromov comparison and the total-volume and diameter bounds give a uniform noncollapsing estimate; for example,

\[
\operatorname{Vol}_{g_i}B(x,r)\ge
\frac{r^6}{6(D+1)^6}
\quad\text{for }0<r<\operatorname{diam}(X_i,g_i).
\tag{9}
\]

After a subsequence, the compact spaces converge in the Gromov–Hausdorff sense to a noncollapsed compact limit \(Y\).

The crucial applicable result is **Proposition 7** of [Chen–Donaldson, *Integral bounds on curvature and Gromov–Hausdorff limits*](https://arxiv.org/pdf/1112.1594#page=13), Journal of Topology **7** (2014), 543–556, [DOI](https://doi.org/10.1112/jtopol/jtt037). It says that an \(L^1\)-flat limit is a Euclidean orbifold: each point has a neighborhood isometric to a quotient of a Euclidean ball by a finite orthogonal group. Their definition of an \(L^1\)-flat limit is in §3.1, PDF page 6: it uses noncollapsed Einstein convergence and vanishing \(L^1\) curvature on a ball slightly larger than the limiting unit ball.

Equation (8) supplies that hypothesis at every fixed scale, including after any fixed rescaling. Thus every point of \(Y\) has a flat orbifold chart. This is an application of the stated Proposition 7; its proof in §4.1 sketches the final codimension induction, which is not reproved here.

There is **no polarization or integrality assumption** in this proposition. The normalized classes \([\omega_i]=c_1(H_i)/d_i^{1/3}\) need not be integral, and we do not treat them as integral. In particular, we do not apply a compactness or local rigidity theorem whose hypotheses require a fixed integral Kähler class. No critical \(L^3\) curvature bound enters this step.

## The local group preserves the Calabi–Yau structure

On compact subsets of the regular part of \(Y\), noncollapsed Einstein convergence is smooth after choosing embeddings. The same Chen–Donaldson paper describes the requisite smooth charts in §2, PDF pages 3–4: its metric charts converge in \(C^r\) for arbitrary fixed \(r\), by Einstein elliptic regularity. This local metric statement is also unpolarized.

The complex structures \(J_i\) are parallel. Normalize global parallel holomorphic volume forms \(\Omega_i\) to have a fixed nonzero norm. After taking a subsequence, both tensors converge smoothly on regular compact subsets to parallel tensors \(J_\infty,\Omega_\infty\). This follows directly from their parallel equations and the smooth metric convergence; the compact freedom of phase in \(\Omega_i\) causes no obstruction.

In a flat orbifold chart, pull these tensors to the regular part of the Euclidean ball. The usual noncollapsed Ricci-limit codimension bound excludes codimension-one singular strata, so removing the remaining fixed subspaces does not disconnect the ball. The pulled-back tensors are therefore constant and extend across the fixed loci. Invariance under the chart group follows from descent on the regular set. Consequently every local group preserves a complex structure, the Hermitian metric, and a nonzero complex volume form:

\[
G\subset SU(3).
\tag{10}
\]

This is the only use of the globally trivial canonical bundle beyond the existence of the Ricci-flat metric. It excludes complex reflections and restricts the possible nontrivial fixed subspaces to complex lines or the origin.

## Exclusion of a codimension-four quotient stratum

Suppose a nonidentity element of some group in (10) fixes a nonzero vector. Its fixed space is a complex line: fixing a complex two-plane would force its third eigenvalue also to be one. At a generic nonzero point of that line, the stabilizer \(K\ne1\) fixes the line pointwise and acts on its orthogonal normal plane as a subgroup of \(SU(2)\). A nonidentity element of \(SU(2)\) fixes no nonzero vector, so \(K\) acts freely on \(S^3\). A sufficiently small neighborhood of the corresponding point of \(Y\) is therefore exactly

\[
\mathbf R^2\times(\mathbf R^4/K).
\tag{11}
\]

Apply **Theorem 1** of [Chen–Donaldson, the same paper, PDF page 1](https://arxiv.org/pdf/1112.1594#page=1), with \(n=6\) and \(k=4\). Its assumptions are a complete manifold with bounded Ricci curvature and a uniform lower volume bound for balls of radius less than its diameter. If a unit ball is sufficiently Gromov–Hausdorff close to \(\mathbf R^{n-k}\times(\mathbf R^k/K)\), with \(K\) nontrivial and free on \(S^{k-1}\), it has an \(L^{k/2}\) curvature lower bound depending only on dimension and noncollapsing.

Choose a radius \(r>0\) **fixed before letting \(i\to\infty\)**, small enough for a larger ball around the point in (11) to stay inside its exact quotient chart. Rescale the corresponding approximating balls by \(r^{-2}\). Equations (9) and (11) give the theorem's hypotheses for all sufficiently large \(i\). Thus for a fixed \(\zeta>0\),

\[
\int_{B_{g_i}(x_i,r)}|\operatorname{Rm}_{g_i}|^2\,dV_{g_i}
\ge\zeta r^2.
\tag{12}
\]

This contradicts (7). Keeping \(r\) fixed is essential: an energy estimate at a radius tending to zero would not contradict (7).

Hence each remaining local group acts freely on \(S^5\). Every possible singularity of \(Y\) is an isolated flat quotient \(\mathbf C^3/G\) with \(G\subset SU(3)\) nontrivial and free on the sphere.

## Exclusion of an isolated quotient singularity

Suppose such a point exists. Choose a fixed closed spherical annulus around it, strictly inside its orbifold chart. This annulus lies entirely in the regular locus of \(Y\). Smooth Einstein convergence on regular compact subsets supplies actual embeddings of a slightly larger annulus into \(X_i\), with the pulled-back metrics converging smoothly to the flat quotient metric.

The parallel complex structures converge as above. A fixed spherical slice consequently becomes an embedded hypersurface \(\Sigma_i\cong S^5/G\) in \(X_i\), with a Kähler collar smoothly close to the standard flat quotient collar. Its outward radial orientation is strictly pseudoconvex, its contact distribution is the standard one up to Gray stability, and its local Kähler primitive has positive boundary integral as in (4).

The quotient-collar lemma applies because \(b_1(X_i)=0\) and \(b_2(X_i)=1\). It gives a contradiction. No estimate on the diameter or volume of the side enclosed by \(\Sigma_i\) is required, and no smooth convergence through the singular point is being asserted.

Thus \(Y\) has no singular point.

## The final contradiction

The limit \(Y\) is a compact smooth flat manifold. Since the entire limit is regular, the noncollapsed Einstein convergence is globally smooth after diffeomorphisms. The pulled-back \(J_i\) converge smoothly to \(J_\infty\); for large \(i\) they are homotopic as almost complex structures. Their complex tangent bundles therefore have the same Chern classes under these diffeomorphisms.

The flat connection of \((Y,g_\infty,J_\infty)\) gives

\[
c_2(Y,J_\infty)=0\quad\text{in }H^4(Y,\mathbf R).
\]

It follows that \(c_2(X_i)=0\) in real cohomology for all sufficiently large \(i\), contradicting \(c_2(X_i)H_i=12\). This proves (2). If degrees tend to infinity but diameters do not, a subsequence has a common finite diameter bound, contradicting (2); hence (3).

For the stated extension \(0<c_2(X_i)H_i\le C\), equation (7) still tends to zero, and the same final contradiction uses positivity of \(c_2(X_i)H_i\). The argument furnishes existence of a finite bound, with no computable value claimed.

## Scope

The proof uses four distinct inputs: the rank-one topology of a compact Kähler threefold; Chern–Weil and noncollapsed Einstein compactness; the unpolarized Chen–Donaldson \(L^1\)-flat orbifold result and codimension-four energy gap; and Zhou's obstruction to a Weinstein filling of a nontrivial higher-dimensional spherical quotient contact link.

The remaining global possibility is normalized diameter divergence. In particular, the exact Stenzel-type bubbles discussed in [the preceding note](primitive-exact-bubble-obstruction.md) are not excluded in a diameter-divergent sequence. The theorem gives a necessary escape mechanism for any degree-unbounded primitive sequence, not a proof that such a sequence exists or that all normalized diameters are bounded.

## Collapse continuation

The [curvature-collapse continuation](primitive-collapse-curvature.md) shows that a degree-divergent sequence must also satisfy \(D_i^2\sup|\mathrm{Rm}_{g_i}|\to\infty\). Finite fundamental group and the symplectic collapse theorem exclude bounded sectional curvature after diameter normalization. A separate intersection argument excludes unwrapped negative transverse cycles over closed positive-area curves. Neither result controls collapse with unbounded curvature, open bases or transverse-cycle monodromy.
