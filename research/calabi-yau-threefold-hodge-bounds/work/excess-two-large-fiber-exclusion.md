# Excess-two exclusion of a large general fiber

Date: 2026-10-14.

Status: derived argument, pending independent review. This is a contraction reduction in the excess-two branch of the ample-bundle problem.

## Statement

Let \(Y\) be a smooth Fano manifold of dimension \(n\geq11\), let \(r=n-3\), and let \(E\) be ample of rank \(r\), with \(\det E=-K_Y\) and \(\rho(Y)=1\). On \(Z=\mathbf P_Y(E)\), use the quotient convention and write \(\xi=c_1(\mathcal O_Z(1))\). Assume the comparison theorem has supplied the nef supporting divisor

\[
D=(r+2)\xi+\pi^*K_Y
\]

for the second extremal contraction \(\varphi:Z\to T\). Thus the excess is two. The existing comparison argument and the ray-length calculation are inputs here.

If \(\varphi\) is of fiber type, a smooth general fiber cannot have dimension \(f\geq r+1\). Consequently, its only remaining possible dimensions are

\[
f=r-1=n-4\quad\text{or}\quad f=r=n-3.
\]

The complementary argument in [excess-two-general-fiber-exclusion.md](excess-two-general-fiber-exclusion.md) excludes these two dimensions. Taken together, the two arguments force \(\varphi\) to be birational, subject to review.

## Restriction to a general fiber

Suppose \(\varphi\) is of fiber type. Its general fiber \(F\) is smooth, and put

\[
f=\dim F,\qquad A=\xi|_F,\qquad j=\pi|_F:F\to Y.
\]

The line bundle \(A\) is ample. Since \(-K_Z=r\xi\), adjunction gives

\[
-K_F=rA.
\]

The restriction of \(D\) to \(F\) vanishes, so

\[
j^*(-K_Y)=(r+2)A
\]

numerically. Define

\[
G=j^*E\otimes A^{-1},\qquad
q:\mathbf P_F(G)\to F,\qquad
\eta=c_1(\mathcal O_{\mathbf P_F(G)}(1)).
\]

Then \(G\) is nef and \(c_1(G)=2A\). Indeed, under the natural map \(\theta:\mathbf P_F(j^*E)\to Z\), the divisor \(\theta^*D\) is numerically \((r+2)\eta\). The composite \(\varphi\circ\theta\) therefore bounds the numerical dimension of \(\eta\):

\[
\nu(\eta)\leq\dim T=\dim Z-f=2r+2-f.
\tag{1}
\]

Equivalently, powers of \(\eta\) above this dimension vanish numerically. This follows by pulling back general hyperplanes from a sufficiently ample embedding of the contraction target.

Use the positive Segre convention

\[
s_j(G)=q_*(\eta^{r-1+j}),\qquad
\left(\sum_{j\geq0}s_j(G)t^j\right)
\left(\sum_{j\geq0}(-1)^jc_j(G)t^j\right)=1.
\tag{2}
\]

All subsequent Chern and Segre equalities may be read in the numerical intersection ring.

## Fiber dimension at least \(r+2\)

If \(f\geq r+2\), equation (1) gives \(\nu(\eta)\leq r\), hence

\[
s_j(G)=0\qquad(j\geq2).
\]

Since \(s_1(G)=2A\), equation (2) gives

\[
c_j(G)=(2A)^j.
\]

In particular,

\[
c_{r+1}(G)=(2A)^{r+1}\neq0.
\]

The nonvanishing follows by intersecting with \(A^{f-r-1}\), since \(A^f>0\). It contradicts \(\operatorname{rank}G=r\). No classification of \(F\), no Picard-rank assumption on \(F\), and no low-degree cohomology input are needed in this case.

## Del Pezzo fiber

It remains to exclude \(f=r+1\). Here

\[
-K_F=(f-1)A,
\]

so \(F\) is a smooth del Pezzo manifold of dimension \(f\geq9\).

The classification in Kuznetsov–Prokhorov, *On higher-dimensional del Pezzo varieties*, [Theorem 1.2](https://arxiv.org/pdf/2206.01549), gives \(1\leq d:=A^f\leq4\) in this dimension. The four models are a sextic in \(\mathbf P(1^f,2,3)\), a quartic in \(\mathbf P(1^{f+1},2)\), a cubic hypersurface, or an intersection of two quadrics. The smooth high-dimensional case is nonconical; the degree-at-least-five models in that theorem have dimension at most six when nonconical.

These models have

\[
H^4(F,\mathbf Q)=\mathbf Q A^2.
\tag{3}
\]

For the weighted cases as well as the ordinary complete intersections, this follows from Mavlyutov, *Cohomology of complete intersections in toric varieties*, [Proposition 1.4, page 134](https://msp.org/pjm/1999/191-1/pjm-v191-n1-p08-p.pdf): restriction from the complete simplicial toric ambient space is an isomorphism below the dimension of an ample complete intersection. Weighted projective space has one-dimensional rational cohomology in each even degree. The weighted hypersurfaces above avoid the ambient singular locus.

Now equation (1) gives \(\nu(\eta)\leq r+1\). Therefore \(s_j(G)=0\) for \(j\geq3\). Write

\[
s_2(G)=bA^2,\qquad b\in\mathbf Q.
\]

Nef Segre positivity gives \(b\geq0\), and integrality gives

\[
bd=\int_Fs_2(G)A^{f-2}\in\mathbf Z.
\tag{4}
\]

By equation (2), the Chern classes have the form \(c_j(G)=a_jA^j\), where

\[
a_0=1,\qquad a_1=2,\qquad
a_j=2a_{j-1}-ba_{j-2}.
\tag{5}
\]

Nef Chern positivity gives \(a_j\geq0\) for \(j<f\), and the rank condition gives \(a_f=0\). The required numerical nonnegativity is the nef limit of the standard Schur positivity used elsewhere in the unit; see [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md).

If \(0\leq b\leq1\), the recurrence has \(a_j>0\) for every \(j\), a contradiction. This follows directly from its real characteristic roots \(1\pm\sqrt{1-b}\); when \(b=1\), \(a_j=j+1\).

Suppose \(b>1\), and define \(\theta\in(0,\pi/2)\) by \(\cos\theta=b^{-1/2}\). The recurrence becomes

\[
a_j=b^{j/2}\frac{\sin((j+1)\theta)}{\sin\theta}.
\]

Since \(a_f=0\) and all preceding \(a_j\) are nonnegative, the first zero must occur at \(f\): an earlier zero would be followed by a negative term, while crossing a multiple of \(\pi\) without a zero also gives a negative term. Hence

\[
\theta=\frac{\pi}{f+1},\qquad
b=\sec^2\!\left(\frac{\pi}{f+1}\right).
\]

As \(f\geq9\),

\[
1<b\leq\sec^2(\pi/10)<\frac54.
\tag{6}
\]

But equations (4) and \(d\leq4\) imply that \(b>1\) entails

\[
b\geq1+\frac1d\geq\frac54,
\]

contradicting (6). This excludes the del Pezzo fiber.

## Scope

The proof uses smoothness only for a general fiber of a contraction of fiber type. It does not apply directly to general fibers over a birational exceptional image, which may be singular and have a different adjunction formula.

The remaining contraction problem is consequently birational. The degree-one case is bounded separately in [del-pezzo-nef-excess-two-bound.md](del-pezzo-nef-excess-two-bound.md), which gives \(M_X^3\leq124\). Without that degree-one condition, a bound for the original Calabi–Yau zero loci still requires a further reduction of the birational contraction.
