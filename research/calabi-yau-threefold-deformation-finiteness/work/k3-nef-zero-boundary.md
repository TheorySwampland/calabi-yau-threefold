# A nef boundary with zero cube on a disjoint-center block

Date: 2026-10-13. Status: an explicit geometric example restricting possible approaches to the remaining [disjoint-center gluing problem](k3-disjoint-center.md). It constructs one allowed smooth block, not a matching second block or a Calabi–Yau smoothing.

## Result

There is a smooth quartic K3 surface \(S\subset\mathbf P^3\) containing a smooth elliptic quartic \(C\) and four mutually disjoint lines \(R_0,R_\infty,R_1,R_{-1}\), all disjoint from \(C\). On the blowup \(Y\) of \(\mathbf P^3\) along these five curves, there is a nonzero semiample divisor \(D\) such that

\[
D^3=0,\qquad (D|_S)^2=0,\qquad
N_{S/Y}\cdot D|_S=0,
\qquad N_{S/Y}^2=-8.
\tag{1}
\]

Consequently a proposed general proof cannot rule out every zero-cube nef limit with nonzero isotropic boundary restriction perpendicular to the normal class. Such limits already occur on genuine disjoint low-genus curve blowups of \(\mathbf P^3\).

## Explicit quartic and curve

Work over \(\mathbf C\), and put

\[
\begin{aligned}
Q_a&=x_0^2-x_1^2,&Q_b&=x_0^2+x_1^2,\\
Q_c&=x_2^2-x_3^2,&Q_d&=x_2^2+x_3^2.
\end{aligned}
\]

The diagonal quartic

\[
S=\{Q_aQ_b-Q_cQ_d=0\}
=\{x_0^4-x_1^4-x_2^4+x_3^4=0\}
\]

is smooth. The quadrics \(Q_a,Q_b,Q_c,Q_d\) have no common projective zero. Therefore the ratios \([Q_a:Q_c]=[Q_d:Q_b]\), using the second wherever the first is undefined, give a morphism \(S\to\mathbf P^1\). Its finite fiber at \(t\) is

\[
F_t=\{Q_a=tQ_c,\ Q_d=tQ_b\}.
\tag{2}
\]

The fiber \(C=F_2\) is a smooth complete intersection of two quadrics, hence an elliptic quartic. Smoothness follows directly from the two diagonal quadrics: the four ratios of corresponding coefficients are \(-2,2,-1/2,1/2\), all distinct, so a rank-deficient Jacobian would force at most one coordinate to be nonzero, contrary to the equations.

The fibers at \(0,\infty,1,-1\) are unions of four lines. Choose, respectively,

\[
\begin{aligned}
R_0&=\{x_0=x_1,\ x_2=\mathrm i x_3\},\\
R_\infty&=\{x_0=\mathrm i x_1,\ x_2=x_3\},\\
R_1&=\{x_0=x_2,\ x_3=x_1\},\\
R_{-1}&=\{x_0=\mathrm i x_2,\ x_1=\mathrm i x_3\}.
\end{aligned}
\tag{3}
\]

Substitution verifies the indicated fiber for each line. Distinct fibers are disjoint, so these four lines are mutually disjoint and avoid \(C\).

Let \(H=\mathcal O_S(1)\). Their intersection data are

\[
H^2=4,\quad HC=4,\quad C^2=0,
\qquad HR_j=1,\quad R_j^2=-2,
\qquad CR_j=R_jR_k=0\ (j\ne k).
\tag{4}
\]

## Semiample divisor

Let \(Y_0=\operatorname{Bl}_C\mathbf P^3\). Since \(C\) is the complete intersection of its two defining quadrics, their pencil gives a morphism \(Y_0\to\mathbf P^1\), with semiample divisor

\[
D_0=2P-\mathcal E_C.
\]

Blow up the strict transforms of the four lines to obtain \(Y\). They are smooth and disjoint. Let \(D\) be the pullback of \(D_0\). It remains semiample and defines the composite morphism to \(\mathbf P^1\). In particular \(D^3=0\). Equivalently, the blowup intersection formula gives

\[
D_0^3=8-3\cdot2\cdot4+16=0.
\]

The strict transform of \(S\) is isomorphic to \(S\) and is anticanonical in \(Y\). Its normal class and the boundary restriction of \(D\) are

\[
n=4H-C-\sum_jR_j,
\qquad f=D|_S=2H-C.
\tag{5}
\]

Using (4),

\[
n^2=-8,\qquad f^2=0,\qquad nf=0,\qquad Hf=4>0.
\]

Thus \(f\) is nonzero and nef, and (1) follows. The vanishing of the rational exceptional coefficients in \(D\) is allowed for a nef boundary ray, even though an ample bundle on \(Y\) has strictly positive coefficients for all five exceptional divisors.

## Geometric meaning and limit

A general fiber of \(Y_0\to\mathbf P^1\) is a smooth quadric surface. Each of the four lines maps with degree two to this base, because the restricted quadric pencil is base-point-free of degree two on the line. A general fiber of \(Y\to\mathbf P^1\) is therefore a quadric blown up at eight points. Its anticanonical boundary is the elliptic curve obtained from the residual intersection with \(S\), and has square zero. This alone does not assert that the surface's anticanonical linear system is a pencil.

The example identifies a genuine geometric boundary case that survives the elementary nef and cubic tests. It does not provide a second block with the opposite normal, a projective gluing, the required restriction rank for a Picard-one smoothing, or a smoothing itself. Those remain separate requirements. In particular it does not weaken the additional three-center finiteness theorem in [k3-low-genus-boundary.md](k3-low-genus-boundary.md), whose center pattern and Fano index are different.
