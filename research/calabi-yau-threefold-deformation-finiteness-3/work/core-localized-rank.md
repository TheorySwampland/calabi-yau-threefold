# Localized cubic counting and the rank of an accessible core

Date: 2026-11-01. Status: new deduction awaiting independent review. This note assembles the ten-variable section, geometric stratification and localized counting arguments. The BBGW preprint and Bernert's singular-series theorem are ordinary literature inputs, with the precise transfer recorded in the linked notes.

## Result

**Theorem.** Every accessible canonical core \(Z\) satisfies

\[
\boxed{\rho(Z)\le9.}
\tag{1}
\]

Here an accessible core is the actual canonical target of the contraction procedure in [nef-rank-reduction.md](nef-rank-reduction.md): it has \(K_Z\simeq\mathcal O_Z\), the retained strict-CY cohomology, and every nonzero rational nef class is ample. The theorem bounds the Picard number of this target. It does not bound the Picard number of the original smooth source or the degree of an ample Cartier divisor.

The new input over the earlier rank-fourteen bound is a localized ten-variable asymptotic on a chosen real boundary sheet. Existence of an arbitrary rational zero alone would not give this conclusion.

## Ten-variable reduction

Suppose for contradiction that \(\rho(Z)\ge10\). Choose a rational ample class \(e\) and a rational ten-dimensional subspace

\[
W\subset N^1(Z)_{\mathbf Q},\qquad e\in W.
\]

Let \(f\) be the intersection cubic restricted to \(W\), in fixed rational coordinates and with denominators cleared, and let

\[
C_W=\operatorname{Amp}(Z)\cap W_{\mathbf R}.
\]

The [ten-variable section theorem](core-ten-variable-section.md) supplies the inherited package needed by the arithmetic argument. In particular, \(C_W\) is a full positive component of \(f\), its closure is pointed, and

\[
\partial C_W\cap W(\mathbf Q)=\{0\}.
\tag{2}
\]

The cubic is geometrically integral and nonconical, has no rational singular point or rational projective line, is semistable, and is good in the precise integer Hessian-rank sense used by the circle method. Its projective Gauss map is birational, and its full Hessian is nonsingular on a dense open subset of the zero hypersurface.

Consequently there is a nonzero real zero \(x_0\in\partial C_W\) with nonsingular Hessian, and a sufficiently small fixed box \(\mathcal B\) about \(x_0\), disjoint from the origin, such that

\[
\mathcal B\cap\{f=0\}\subset\partial C_W.
\tag{3}
\]

This box lies on the actual ample-cone boundary. The use of a rational section has not changed the real component to be approximated.

## Arithmetic assembly

The following deductions replace the relevant global uses of the assumption \(Y(\mathbf Q)=\varnothing\) in the ordinary BBGW proof.

| Interface | Supplied input |
| --- | --- |
| Arbitrary rational restrictions and exceptional hyperplanes | [core-restricted-cubic.md](core-restricted-cubic.md) proves the singular-locus bound for every rational restriction without a rational line, and obtains all ten-variable conclusions of BBGW Corollary 4.4. |
| Second moments on fixed rational codimension-two frequency spaces | [core-binary-fiber.md](core-binary-fiber.md) includes pure-cube binary restrictions: hypothetical reducibility of the generic affine fiber would force a fixed cone direction. Orthogonality and the fixed-degree finite-field curve bound then give the required second moment. |
| Rational frequency stratification | [core-frequency-stratification.md](core-frequency-stratification.md) retains the rational codimension gains on every nonordinary singular-support component and on all deeper ordinary strata. The one extra ordinary dual hypersurface is kept in its proper frequency branch. |
| Ordinary dual contribution | [core-dual-count.md](core-dual-count.md) replaces the missing codimension gain by Pila's uniform affine count. After the divisor weights are included, the additional term remains inside the same ten-variable envelope of BBGW Proposition 10.9. |
| Local positivity and the complete circle method | [core-localized-count.md](core-localized-count.md) combines the retained squarefull, cubefull and mixed-modulus estimates with a small fixed real support and positive finite-place densities. |

The ordinary ten-variable existence theorem is used earlier to obtain a rational point of the cubic, and unirationality gives a rational point in its full-Hessian open locus. A primitive integral representative \(\xi\) then supplies a nonsingular point over every \(\mathbf Q_p\), including the finite set of localization primes. No claim puts \(\xi\) on the desired real boundary component. That component is selected by the real weight, and the localized asymptotic is the additional conclusion proved in the last linked note.

Choose a nonnegative smooth weight \(w\), supported in \(\mathcal B\), with \(w(x_0)>0\). The complete localized counting statement gives a fixed modulus \(M\), an allowed residue set \(\Omega[M]\), and a positive constant \(c_{f,w,M}\) such that

\[
N_w(P):=
\sum_{\substack{x\in\mathbf Z^{10},\ f(x)=0\\
x\bmod M\in\Omega[M]}}
w(x/P)
=c_{f,w,M}P^7+o(P^7).
\tag{4}
\]

The singular integral is positive because \(x_0\) is a smooth zero and \(w(x_0)>0\). The localized singular-series factors are positive because the chosen finite-place neighborhoods contain \(\xi\); the precise convergence and localization estimates are recorded in [core-localized-count.md](core-localized-count.md).

## Boundary contradiction

For all sufficiently large \(P>0\), (4) is positive. There is therefore an integer vector \(x\) with \(f(x)=0\) and \(w(x/P)>0\). The support avoids the origin, so \(x\ne0\). By (3),

\[
x/P\in\partial C_W.
\]

The boundary is a cone. Multiplying by the positive real number \(P\) gives \(x\in\partial C_W\), contradicting (2). This proves (1). The conclusion does not require \(P\) to be rational.

## Scope

Every nonfibered smooth member still contracts to an accessible canonical core, and an ample Cartier class on that core pulls back with the same positive cube. The present theorem reduces the rank range of the remaining algebraic selection problem to one through nine.

No uniform bound for an ample Cartier cube has been obtained, even in rank one. Exceptional divisors of the original smooth source are not counted by (1). Thus the unrestricted deformation-finiteness problem remains unresolved, and the new rank theorem itself awaits independent review.
