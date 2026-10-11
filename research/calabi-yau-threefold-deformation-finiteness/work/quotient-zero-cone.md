# The Euler-zero cone obstruction

Date: 2026-10-12. Status: three precise limitations of proposed cone arguments. This note supplies no new closure of the remaining quotient case.

Consider a simply connected strict Calabi–Yau threefold of Picard number four with zero Euler characteristic and numerical data
\[
F=cQ,\qquad W=\ker c,\qquad
q=Q|_W\text{ of signature }(1,2).
\]
Write \(C\) for its actual nef cone, or for the common very-general nef cone when explicitly indicated, and \(K=C\cap W\). The non-virtually-cyclic case produces a full-dimensional null face \(K\subset W\), by [quotient-lorentz-group.md](quotient-lorentz-group.md). The transfer to actual members is treated separately in [quotient-lorentz-transfer.md](quotient-lorentz-transfer.md).

## Interior exclusion does not remove a boundary wall

The full-face argument proves that every rational \(L\in\operatorname{relint}K\) has numerical dimension two and has no prime divisor \(E\) with \(L|_E\equiv0\). Its key step is the availability, for every \(w\in W\), of both perturbations
\[
L+\epsilon w,\qquad L-\epsilon w\in K.
\]
That step fails at a relative-boundary point. If a timelike class \(L_0\in\partial_WK\) acquires an orthogonal prime, polarization only forces
\[
[E]\in W\cap L_0^{\perp_q}.
\]
This is a two-dimensional negative-definite space, not the zero space. Thus the existing proof does not exclude such a boundary divisor. It also does not show that every boundary point is detected by an orthogonal prime: supporting curve classes and limits of curve classes still have to be controlled.

Every class in \(K\) has cube zero. Consequently local polyhedrality results stated inside the big cone cannot be used to replace these missing boundary arguments. For a precise primary statement of that scope, see [Lutz, Proposition 2.2](https://arxiv.org/html/2410.05949v3#S2), which recalls Kawamata's local rational polyhedrality theorem for the movable cone intersected with the big cone. The contraction interpretation there likewise uses bigness.

Therefore the absence of orthogonal primes at interior null classes does not presently prove that \(K\) is the whole future Lorentz cone. The separate index-cover obstruction for a semiample interior null class is recorded in [quotient-zero-contraction.md](quotient-zero-contraction.md); it does not turn the interior perturbation argument into a statement about all boundary points.

## A nonnull fibration edge is not forced

Complete the square over \(\mathbb Q\), putting
\[
F(t,w)=t\bigl(q(w)+\delta t^2\bigr),\qquad t=c.
\tag{1}
\]
Let \(B\) be the symmetric matrix of \(q\). At a point with \(t>0\),
\[
\operatorname{Hess}F(t,w)=
\begin{pmatrix}
6\delta t&2(Bw)^T\\
2Bw&2tB
\end{pmatrix}.
\tag{2}
\]
The lower block has signature \((1,2)\), and its Schur complement is
\[
\frac{2}{t}\bigl(3\delta t^2-q(w)\bigr).
\]
Thus the Hodge signature \((1,3)\), together with positive volume, gives the necessary ample-cone inequalities
\[
q(w)>3\delta t^2,\qquad q(w)>-\delta t^2.
\tag{3}
\]
For a nef limit with \(t>0\), their weak versions hold by continuity. A nonbig such class would satisfy
\[
q(w)=-\delta t^2\ge3\delta t^2,
\]
so necessarily
\[
\delta\le0.
\tag{4}
\]
In particular, if \(\delta>0\), every nef class with \(c>0\) is big; a nonbig edge with positive Chern intersection cannot be forced from this numerical form.

When \(\delta\le0\), condition (4) merely permits the quadratic component \(Q=0\) to meet the closure of the numerical Hodge region. It does not prove that the actual nef cone reaches it at \(c>0\), and does not produce a rational nef point there. For \(\delta=0\), the rational complementary line \(w=0\) is on \(Q=0\), but its nefness is still unproved. For \(\delta<0\), even the existence of an appropriate rational point of the quadratic hypersurface requires an argument. The desired positive-Chern fibration therefore remains an additional geometric conclusion, not a consequence of the factorization and Hodge signature.

## The null face does not determine the whole stabilizer

Suppose one could prove that \(K\) equals the entire future Lorentz cone in \(W\). This identifies the integral stabilizer of that face with the appropriate time-orientation-preserving orthogonal group. It does not identify
\[
\Gamma(C,F,c)=
\{g\in\operatorname{GL}(\Lambda):gC=C,\ F\circ g=F,\ c\circ g=c\}
\]
with that arithmetic group.

In the splitting (1), an element preserving \(F,c\) acts by \((t,w)\mapsto(t,Aw)\), with \(A\in O(q)\). To preserve \(C\), it must additionally preserve the slice
\[
S=\{w\in W:(1,w)\in C\}.
\]
Knowledge of \(K\) supplies the recession cone of this slice; it does not specify the slice itself or show that all integral orthogonal transformations preserve it. The actual cone stabilizer can therefore only be asserted to be a subgroup of the arithmetic face stabilizer until an extension-from-face result is proved.

The finite-subgroup conjugacy theorem for the arithmetic ambient group consequently remains insufficient here. A proof would still have to supply finite index, polyhedral type, finite generation, or another property of the group preserving the entire nef cone. No such property is established by the three cone observations above.
