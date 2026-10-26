# Locally free compensation across a smooth flop

Date: 2026-10-27. Status: the surface discriminant argument extends to every elementary flop between smooth projective threefolds when the corresponding reflexive sheaf is locally free along the old exceptional locus. A length-two local calculation explains why singularities of the old slice cannot simply be avoided. The subsequent [general reflexive theorem](general-reflexive-flop-compensation.md) retains and proves the sign of the additional sheaf correction, removing this note's local-freeness hypothesis. The deductions await independent mathematical review; unrestricted deformation finiteness is unresolved.

## Result

Let
\[
X\xrightarrow{f}Y\xleftarrow{f^+}X^+
\tag{LF1}
\]
be an elementary flop between smooth projective threefolds, with exceptional loci contained in curves and relative Picard number one. Let \(\mathcal F,\mathcal F^+\) be corresponding rank-\(r\) reflexive sheaves: their restrictions agree on the common open set. Use the normalized discriminant
\[
\mathfrak d_r(\mathcal F)
=c_2(\mathcal F)-\frac{r-1}{2r}c_1(\mathcal F)^2.
\tag{LF2}
\]
Assume that \(\mathcal F\) is locally free on a neighborhood of the whole old exceptional locus. No local-freeness assumption on \(\mathcal F^+\) along the new exceptional locus is imposed.

For corresponding divisor classes \(P,P^+\), suppose that \(P\) is negative on the contracted ray, equivalently \(P^+\) is positive on the new contracted ray. Then
\[
\boxed{
\mathfrak d_r(\mathcal F)P
\ge
\mathfrak d_r(\mathcal F^+)P^+.
}
\tag{LF3}
\]
The exceptional curves can have arbitrary length and width. The transformed test surface need not be normal or have rational singularities.

In particular, for a reduced divisor \(E\), put
\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
\Theta_E=\mathfrak d_3(\mathcal F_E).
\tag{LF4}
\]
Whenever \(\mathcal F_E\) is locally free along the old exceptional locus, (LF3) proves logarithmic compensation
\[
\Theta_EP\ge\Theta_{E^+}P^+.
\tag{LF5}
\]
SNC support is one sufficient condition, since then \(\mathcal F_E=\Omega_X^1(\log E)\) is locally free. Local freeness, rather than SNC support itself, is the hypothesis used in the proof.

## A smooth graph surface

Choose a sufficiently positive integral divisor \(H^+\) on \(X^+\) whose relative class is positive. A general member
\[
S^+\in |H^+|
\]
is a smooth projective surface, intersects the exceptional curves in finitely many points, and avoids the finite nonfree locus of \(\mathcal F^+\). It can also avoid the images, in the common open set, of all nonfree points of \(\mathcal F\) outside the old exceptional locus.

Let \(S\subset X\) be its reduced strict transform. Take a smooth resolution of the graph of the induced birational map of surfaces, giving
\[
\begin{array}{ccc}
T&\xrightarrow{\pi}&S^+\\
\downarrow h&&\\
X.&&
\end{array}
\tag{LF6}
\]
Here \(h(T)=S\), and \(\pi\) is a proper birational morphism of smooth projective surfaces. The surface \(S\) is allowed to be nonnormal. The choices and the local-freeness hypothesis ensure that \(h(T)\) misses every nonfree point of \(\mathcal F\). Therefore
\[
B=h^*\mathcal F,
\qquad
V=\mathcal F^+|_{S^+}
\tag{LF7}
\]
are vector bundles, identified away from the exceptional curves of \(\pi\).

Projection for operational Chern classes gives the exact identities
\[
\int_T\mathfrak d_r(B)
=\mathfrak d_r(\mathcal F)S,
\qquad
\int_{S^+}\mathfrak d_r(V)
=\mathfrak d_r(\mathcal F^+)S^+.
\tag{LF8}
\]
There is no normalization or conductor correction in (LF8): these are Chern classes of a vector bundle pulled back from the smooth ambient threefold, and \(h_*[T]=[S]\). In particular, singularities of \(S\) do not require a comparison of its structure-sheaf Euler characteristic with that of \(T\).

Every proper birational morphism between smooth surfaces factors into finitely many point blow-ups. The [surface-chain discriminant theorem](general-reflexive-flop-discriminant.md#a-chain-of-surface-blow-ups) consequently gives
\[
\int_T\mathfrak d_r(B)
-\int_{S^+}\mathfrak d_r(V)
\ge0.
\tag{LF9}
\]
More precisely, it expresses the difference as a sum of nonnegative local quotient lengths, higher-direct-image lengths and determinant remainders \(d_i(r-d_i)/(2r)\), with \(0\le d_i<r\). Finite defects of intermediate reflexive hulls are retained.

Together, (LF8) and (LF9) prove (LF3) for the class of \(S\). The discriminant-transport difference is zero on classes pulled back from \(Y\): the two pushforward codimension-two classes agree, since their possible difference is supported over the zero-dimensional exceptional image. It therefore defines a linear functional on the one-dimensional relative divisor space. The class of \(S^+\) and \(P^+\) lie on the same positive ray, which proves (LF3) for \(P\).

The same proof works in an analytic neighborhood when an appropriate relatively positive smooth test surface and its proper graph resolution are available; the projective formulation above provides them without an additional local existence hypothesis.

## A nonnormal slice in length two

The remaining arbitrary-reflexive case cannot be reduced universally to a surface with isolated singularities. Here is a direct calculation in the simplest Laufer length-two flop.

Use the quiver presentation and divisor construction of [Collinucci–Fazzi–Valandro, equations (4.3), (4.20)–(4.21), (5.12) and (5.15)](https://arxiv.org/pdf/1802.00813#page=17). It has two matrix loops \(a,b\), a column \(d\), and a row \(c\), with relations
\[
(b^2+dc)d=0,
\qquad c(b^2+dc)=0,
\qquad ab+ba=0,
\qquad a^2+bdc+dcb+b^3=0.
\tag{LF10}
\]
On the old chart where \(bd\wedge d\ne0\), fix the basis \(bd=e_1,d=e_2\). Solving (LF10) gives coordinates \((\gamma,\alpha,\beta)\):
\[
b=\begin{pmatrix}0&1\\\beta&0\end{pmatrix},
\qquad
a=\begin{pmatrix}\alpha&\gamma\\-\beta\gamma&-\alpha\end{pmatrix},
\qquad
c=(\beta\gamma^2-\alpha^2,-\beta),
\qquad d=\binom01.
\tag{LF11}
\]
For completeness, the first relation forces \(b_{11}=0\) and \(c_2=-b_{21}\). Anticommutation then forces \(a_{22}=-a_{11}\) and \(a_{21}=-b_{21}a_{12}\). The final relation becomes \(c_1=-a_{11}^2+b_{21}a_{12}^2\); the remaining row relation is automatic. Thus (LF11) is an actual smooth chart, with old exceptional curve
\[
C=\{\alpha=\beta=0\}.
\tag{LF12}
\]

The opposite degree-one divisor family has local equations
\[
\sigma_{\lambda}
=\lambda_1(ca\wedge c)
+\lambda_2(cb\wedge c)
+\lambda_3(cab\wedge c).
\tag{LF13}
\]
On the new exceptional curve, the first two sections are its homogeneous coordinates and the third vanishes. A general member therefore meets the new curve at one simple point and is smooth there. After shrinking its neighborhood, it is a smooth target test surface.

On the old side, however, every entry of \(c\) vanishes on \(C\). Each determinant in (LF13) is quadratic in the entries of \(c\), so
\[
\sigma_{\lambda}\in I_C^2.
\tag{LF14}
\]
Thus the reduced strict transform is singular along the old curve. It is nonnormal there, since a normal surface is regular in codimension one. This is not a failure of choosing a general member: every member of the displayed family has the same order-at-least-two property. For example, with \(q=\beta\gamma^2-\alpha^2\), one generator is
\[
cb\wedge c=\beta^3-q^2.
\tag{LF15}
\]
These observations concern the actual transformed divisor on the smooth threefold; they are not merely statements about the exceptional normal cone.

## The remaining correction

The example does not obstruct (LF3): a locally free ambient sheaf still pulls back to a vector bundle on the graph resolution, and (LF8) remains exact. It does show why the argument for an arbitrary reflexive sheaf needs more than moving finitely many isolated surface singularities away from its nonfree points.

For arbitrary reflexive \(\mathcal F\), an isolated nonfree point on \(C\) can lie necessarily on the singular locus of the transformed slice. Although \(\mathcal F\) has a locally free resolution of length at most one on the smooth threefold, its ordinary pullback to \(T\) need not be a vector bundle or even torsion-free. Removing curve-supported torsion or passing to a reflexive hull changes the Chern classes. The positivity theorem for a torsion-free sheaf on a smooth surface then controls the altered sheaf, and does not by itself give the required sign for this correction.

The [general reflexive compensation theorem](general-reflexive-flop-compensation.md#the-torsion-correction) now resolves this correction. A local length-one presentation supplies a framed kernel bundle whose quotient is exactly the pullback torsion. Surface-chain positivity for that kernel bundle and negative definiteness of the exceptional intersection form make the full correction nonnegative, strictly so when curve torsion is present. Thus (LF3) extends to arbitrary reflexive sheaves and every directed smooth flop. The argument above remains the direct locally free case, and the Laufer calculation explains why the general proof must retain the ambient sheaf instead of assuming a normal slice.
