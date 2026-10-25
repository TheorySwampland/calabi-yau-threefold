# A movable wall criterion with several null primes

Date: 2026-10-25. Status: a deduction from the generic ADE intersection form and the accepted movable multicurve theorem, pending separate mathematical review. A common effective curve class with nonnegative intersection against every null prime automatically has an annihilator meeting the movable interior. This removes the one-prime restriction from the degree-seven node-attachment argument when the attaching curve is outside the other null primes.

## A positive exceptional cycle

Let \(f:X\to Y\) be a projective crepant morphism from a smooth strict projective Calabi–Yau threefold, with fibres of dimension at most one. Write \(E_1,\ldots,E_e\) for its exceptional primes, and let \(\gamma_i\) be the class of the sum of a generic monodromy orbit of geometric fibre components.

The accepted [generic-fibre description of the movable cone](one-prime-movable-face-production.md#the-movable-cone-only-sees-generic-divisorial-fibres) gives

$$
\operatorname{Mov}(X/Y)^\circ
=\{D:D\gamma_i>0\text{ for every }i\}.
\tag{1}
$$

The \(\gamma_i\) are independent. With these orbit-sum normalizations, the matrix \(M=(E_i\gamma_j)\) is block diagonal over the distinct centre curves. Its blocks are symmetric negative definite, with nonnegative off-diagonal entries, by the transverse ADE form. Hence there are positive rational numbers \(z_i\) such that

$$
Z=\sum_i z_iE_i,\qquad Z\gamma_j<0\quad\text{for every }j.
\tag{2}
$$

For example solve \((-M)z=\mathbf1\). If the solution had a nonzero negative part, pairing the equation with that part would contradict positive definiteness and the nonpositive off-diagonal entries of \(-M\). Once \(z\ge0\), a zero coordinate would make the corresponding coordinate of \((-M)z\) nonpositive. Thus \(z>0\). This construction includes folded ADE blocks.

## An explicit interior annihilator

Let \(\alpha\ne0\) be a rational effective relative curve class satisfying

$$
E_i\alpha\ge0\qquad(1\le i\le e).
\tag{3}
$$

Choose an ample rational Cartier divisor \(A\). Then \(A\alpha>0\), \(Z\alpha\ge0\), and the rational divisor

$$
\boxed{D=(A\alpha)(-Z)+(Z\alpha)A}
\tag{4}
$$

satisfies

$$
D\alpha=0,\qquad
D\gamma_j=(A\alpha)(-Z\gamma_j)+(Z\alpha)A\gamma_j>0.
\tag{5}
$$

Thus \(\alpha^\perp\) meets the actual movable interior. Strict positivity gives a relatively open neighbourhood in that hyperplane, as required by [movable multicurve exposure](movable-orthogonal-multicurve-wall.md).

Condition (3) is sufficient, not necessary. The exact linear-algebra criterion is

$$
\boxed{
\alpha^\perp\cap\operatorname{Mov}(X/Y)^\circ\ne\varnothing
\iff
\alpha\notin\Gamma,\qquad
\Gamma=\sum_i\mathbf R_{\ge0}\gamma_i.
}
\tag{6}
$$

If \(\alpha\in\Gamma\setminus\{0\}\), every divisor in (1) pairs positively with it. If \(\alpha\) is outside the span of the \(\gamma_i\), a functional vanishing on that span adjusts \(D\alpha\) without changing (1). Otherwise write \(\alpha=\sum_i a_i\gamma_i\). Failure to lie in \(\Gamma\) gives a negative coefficient. The coefficients cannot all be nonpositive, because an ample divisor is positive on both \(\alpha\) and every \(\gamma_i\). They therefore have both signs. Choose positive numbers \(d_i\) with \(\sum_i a_id_i=0\), and use independence of the \(\gamma_i\) to choose \(D\gamma_i=d_i\).

For an unoriented numerical line the excluded set in (6) is \(\Gamma\cup(-\Gamma)\). Effectivity excludes the negative cone in the stated formulation.

For a rational linear subspace \(U\subset N_1(X/Y)_{\mathbf R}\), the corresponding exact criterion is

$$
\boxed{
U^\perp\cap\operatorname{Mov}(X/Y)^\circ\ne\varnothing
\iff U\cap\Gamma=\{0\}.
}
\tag{6a}
$$

Necessity is immediate from strict positivity. For sufficiency, project the polyhedral cone \(\Gamma\) to \(N_1(X/Y)/U\). The hypothesis implies that no positive combination of its nonzero generators vanishes in the quotient, so the quotient cone is pointed. A linear functional strictly positive on those finitely many generators pulls back to the required divisor. This also follows directly from the finite-dimensional strict separation alternative.

In particular, if two connected marked roots \(a,b\) are independent modulo the span of all the \(\gamma_i\), their span \(U\) satisfies (6a). The [connected-pair theorem](movable-connected-pair-removal.md) then supplies an actual rank-two small smoothing with \(\Delta S\ge-1\), and with strict null-prime decrease whenever some \(E_i\) pairs nontrivially with \(U\). This gives a several-prime sufficient condition without replacing global projectivity by a local curve diagram.

## An actual small transition

Suppose at least two distinct fibre components have classes on the positive line \(\mathbf R\alpha\), and (3) holds. The movable multicurve theorem produces an actual projective primitive small contraction on a smooth flop model, with at least two exceptional components and contracted numerical line \(\mathbf R\alpha\). The accepted primitive criterion supplies a projective smoothing with

$$
\Delta h^{1,1}=-1,\qquad \Delta S\ge0.
\tag{7}
$$

If at least one intersection in (3) is positive, the null-prime label matrix of this primitive small transition has rank one. Flops retain the divisor marking; changing the effective orientation of the final line does not make its nonzero label vanish. The [small-transition count theorem](small-transition-null-prime-decrease.md) then gives

$$
\boxed{e_T\le e-1,\qquad \Delta S\ge0.}
\tag{8}
$$

If every intersection in (3) is zero, the transition remains permitted and lowers \(h^{1,1}\). Such a configuration is excluded on a [zero-label saturated model](zero-label-small-transition-exhaustion.md). Neither assertion requires preservation of a named surface through the exposing flops.

Consequently, on a saturated model, every repeated effective numerical line of fibre components must have negative intersection with some exceptional prime. That prime contains every component on the line, since an effective Cartier divisor has nonnegative degree on a curve not contained in it. This restricts the remaining geometry without asserting that every such negative configuration disappears.

## Degree-seven node attachment with several primes

Suppose \(E_1\) has the primitive smooth rational degree-seven conic geometry, with reducible fibre \(A_0+B_0=F\). Let \(C\) be an actual ordinary flopping curve outside \(E_1\), meeting its fibre node transversely once. Assume also

$$
C\not\subset E_j\qquad(j\ne1).
\tag{9}
$$

After flopping \(C\), the two disjoint marked curves have common class

$$
[A_0']=[B_0']=\alpha=F/2+[C].
\tag{10}
$$

Primitivity gives \([A_0]=[B_0]=F/2\). The transformed exceptional primes satisfy

$$
E_1'\alpha=0,\qquad
E_j'\alpha=\tfrac12E_jF+E_jC\ge0\quad(j\ne1).
\tag{11}
$$

Indeed a generic ruling fibre of \(E_1\) is not contained in a distinct prime, so \(E_jF\ge0\), and (9) gives \(E_jC\ge0\). Formula (11) is the ordinary-flop curve transformation; it does not assume that \(E_j\) is disjoint from the attachment.

If some value in (11) is positive, there is an actual primitive small smoothing with (8). This includes another prime meeting \(C\), or another generic exceptional divisor meeting the ruling fibre of \(E_1\). If all the values vanish, zero-label saturation excludes the configuration. Thus the node-attachment exclusion extends beyond one prime under (9).

The same argument works without (9) whenever the actual values \(\tfrac12E_jF+E_jC\) are all nonnegative. The outside-prime condition is a geometric sufficient condition.

The remaining multi-prime obstruction is explicit: the common line can lie in the positive cone of generic divisorial fibre classes and fail (6). In this node setup, failure of the sufficient criterion requires another prime to contain the attaching curve with sufficiently negative intersection. This note does not rule out that configuration, make all residual divisors primitively contractible on one common model, or settle the other repeated-fibre attachment patterns.
