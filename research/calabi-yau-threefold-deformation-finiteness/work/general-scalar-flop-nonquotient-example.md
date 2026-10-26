# An extremal scalar flop with a nonquotient target

Date: 2026-10-27. Status: an explicit algebraic local counterexample to preservation of quotient singularities under a canonical extremal flop, together with its exact Cartier Riemann–Roch and orbifold Chern wall cost. Every construction and calculation used below is given explicitly. The example is projective over an affine base; no compact projective Calabi–Yau realization is asserted. These deductions await independent mathematical review.

## Result

There is a nontrivial projective small crepant diagram
\[
g:Y\longrightarrow Z\longleftarrow Y^+:g^+,
\qquad \rho(Y/Z)=\rho(Y^+/Z)=1,
\tag{NQ1}
\]
with the following properties.

* Both threefolds are normal, algebraically \(\mathbb Q\)-factorial, and have Cartier trivial canonical divisor.
* The source \(Y\) is smooth except at one scalar \(\frac13(1,1,1)\) quotient point. Its reduced exceptional fiber consists of two rational curves meeting at that point.
* The target \(Y^+\) is smooth except at one isolated canonical singularity analytically isomorphic to an ordinary threefold node divided by scalar \(-1\). This singularity is **not** a quotient of a smooth germ by a finite group. The reduced new exceptional fiber is one rational curve.

For either old component \(C\) and the new curve \(C^+\), the intrinsic local wall functional satisfies
\[
15\bigl(\widehat c_2(Y)D-\widehat c_2(Y^+)D^+\bigr)
=90(-DC)=60(D^+C^+)
\tag{NQ2}
\]
whenever \(-D\) is relatively ample on the old side. Thus the coefficient in the [scalar wall-charge theorem](general-scalar-quotient-wall-charge.md) is
\[
\boxed{\lambda_g=90,\qquad q_{C^+}=60.}
\tag{NQ3}
\]
All pairings in (NQ2) are local differences, or equivalently the contribution of this wall inside any compatible proper realization. Individual absolute Chern intersection numbers are not assigned to these nonproper threefolds.

In particular, quotient singularities on a scalar source do not force quotient singularities on an adjacent canonical target, even for an algebraic extremal flop with an isolated target singularity. A positivity theorem restricted to targets having only quotient singularities therefore cannot be extended to all such local walls by a general preservation theorem.

## Graded construction

Let \(\mathbb G_m\) act on \(\mathbb A^5\) with weights
\[
\begin{array}{c|rrrrr}
\text{coordinate}&x&y&z&u&v\\ \hline
\text{weight}&1&1&3&-2&-1.
\end{array}
\tag{NQ4}
\]
Put
\[
F=xy+zv+u(x^4+y^4),\qquad
R=\mathbb C[x,y,z,u,v]/(F),\qquad V=\operatorname{Spec}R.
\tag{NQ5}
\]
The equation has weight two, equal to the sum of the five ambient weights. Define
\[
U_+=V\setminus V(x,y,z),\qquad
U_-=V\setminus V(u,v),
\tag{NQ6}
\]
and take the geometric GIT quotients
\[
Y=U_+/\mathbb G_m,\qquad Y^+=U_-/\mathbb G_m,
\qquad Z=\operatorname{Spec}R_0.
\tag{NQ7}
\]
Equivalently, the two projective morphisms to \(Z\) are the relative Proj constructions from the nonnegative and nonpositive graded pieces of \(R\). Away from the image \(o\in Z\) of the origin, the two quotients coincide. Indeed, a point with both a positive-weight and a negative-weight coordinate nonzero has a nonzero weight-zero monomial, and its orbit is closed. Every nonzero closed orbit lies in this common locus.

The exceptional fibers are
\[
g^{-1}(o)_{\mathrm{red}}
=\{xy=0\}\subset\mathbb P(1,1,3)
=C_x\cup C_y,
\qquad
(g^+)^{-1}(o)_{\mathrm{red}}=\mathbb P(2,1)=C^+.
\tag{NQ8}
\]
Each old component is \(\mathbb P(1,3)\). The two components meet at the point with only \(z\) nonzero. Both contractions are therefore small, and the common open locus is dense.

Every stabilizer on \(U_+\) or \(U_-\) is finite. The action on their intersection is free: a nonzero \(x\) or \(y\) already forces trivial stabilizer, while with \(x=y=0\), the equation and the presence of both signs leave only nonzero \(z,u\), whose weights are coprime. The common quotient away from \(o\) is smooth.

## Factorial master ring and relative rank

The hypersurface is integral: its equation is primitive and linear in \(v\), with relatively prime coefficient \(z\) and constant term \(xy+u(x^4+y^4)\). Its singular locus is exactly
\[
\operatorname{Sing}V=\{x=y=z=v=0\}\cong\mathbb A^1_u.
\tag{NQ9}
\]
For example, the equations \(F_z=F_v=0\) give \(v=z=0\), and \(F_u=0\) gives \(x^4+y^4=0\). Multiplying \(F_x=0\) by \(x\) and \(F_y=0\) by \(y\) gives \(u x^4=u y^4\). If \(u=0\), then \(F_x=F_y=0\) directly gives \(x=y=0\); otherwise the preceding equalities again give \(x=y=0\). Hence the singular locus has codimension three, and the hypersurface is normal.

Moreover,
\[
R[z^{-1}]=\mathbb C[x,y,u,z,z^{-1}].
\tag{NQ10}
\]
The element \(z\) is prime in \(R\), because
\[
R/(z)=\mathbb C[x,y,u,v]/\bigl(xy+u(x^4+y^4)\bigr)
\tag{NQ11}
\]
is a domain. The displayed polynomial is primitive and linear in \(u\), since \(\gcd(xy,x^4+y^4)=1\). Thus [Nagata's factoriality criterion, Stacks Project, Lemma 10.120.7](https://stacks.math.columbia.edu/tag/0AFU) proves that \(R\) is a UFD. Its units are constants: after (NQ10), a unit must be \(c z^k\), and primality and noninvertibility of \(z\) force \(k=0\).

Each omitted locus in (NQ6) has codimension two. Consequently
\[
\operatorname{Cl}(U_\pm)=0,\qquad
\Gamma(U_\pm,\mathcal O^*)=\mathbb C^*,\qquad
\operatorname{Pic}^{\mathbb G_m}(U_\pm)\cong\mathbb Z.
\tag{NQ12}
\]
For the last assertion, an equivariant line bundle is trivial as an ordinary line bundle, and its linearization is a character because all units are constant.

Pulling back a Weil divisor from either coarse quotient gives an invariant principal divisor on \(U_\pm\), hence an equivariant line bundle represented by a character. A sufficiently divisible power has trivial action at every finite stabilizer and descends to a line bundle on the coarse quotient. Therefore both coarse spaces are algebraically \(\mathbb Q\)-factorial. Their rational Picard groups have rank at most one. Since each projective contraction is nontrivial and has a relatively ample character, its relative Picard rank is exactly one. This proves the extremality assertion in (NQ1).

The argument uses the **actual algebraic master ring**. It does not assert factoriality after analytic completion; that distinction is essential below.

## Source chart

The singular line (NQ9) is omitted from \(U_+\), so the source stack is smooth. Any source point with \(x\ne0\) or \(y\ne0\) has trivial stabilizer. In the chart \(z=1\), eliminate \(v\):
\[
v=-xy-u(x^4+y^4).
\tag{NQ13}
\]
The remaining coordinates \((x,y,u)\) have residual \(\mu_3\)-weights
\[
(1,1,-2)\equiv(1,1,1)\pmod3.
\tag{NQ14}
\]
Thus this chart is exactly \(\mathbb A^3/\frac13(1,1,1)\), and only its origin is singular. This proves the source assertion without a classification theorem.

## Target chart and the nonquotient point

The chart \(v=1\) is smooth: the equation eliminates \(z\). The chart \(u=1\) is
\[
\left\{xy+zv+x^4+y^4=0\right\}\big/\mu_2,
\tag{NQ15}
\]
where \(\mu_2\) acts by scalar \(-1\) on \((x,y,z,v)\). The covering hypersurface has only one singular point, its origin, and its quadratic part \(xy+zv\) is nondegenerate. The equivariant analytic Morse lemma identifies the germ with
\[
N/\langle-1\rangle,
\qquad N=\{xy+zv=0\}\subset\mathbb A^4.
\tag{NQ16}
\]
The equivariance can also be seen directly in two variables: the two smooth branches of \(xy+x^4+y^4\) have distinct tangents and are preserved by simultaneous sign change; their odd local equations, multiplied by an even unit square root, give odd coordinates whose product is that function.

Blowing up the node \(N\) at its vertex gives an exceptional quadric
\[
Q\cong\mathbb P^1\times\mathbb P^1,
\qquad N_{Q/\operatorname{Bl}_0N}=\mathcal O_Q(-1,-1).
\tag{NQ17}
\]
Scalar \(-1\) fixes \(Q\) and negates its normal coordinate. The quotient of this blow-up is smooth; analytically it is the total space of
\[
\mathcal O_Q(-2,-2)=K_Q.
\tag{NQ18}
\]
Its contraction of the zero section is a crepant resolution of (NQ16). Equivalently, the blow-up of the node has discrepancy one, and the degree-two quotient is ramified to order two along \(Q\), canceling that discrepancy. Thus the target point is canonical and nonterminal.

It is not a quotient singularity of a smooth threefold germ. One way to see this is that (NQ16) is the anticanonical affine cone over \(Q\); its analytic local class group has rational rank
\[
\operatorname{rank}_{\mathbb Q}
\left(\operatorname{Pic}(Q)/\mathbb Z[\mathcal O_Q(2,2)]\right)=1.
\tag{NQ19}
\]
In particular, it is not analytically \(\mathbb Q\)-factorial, whereas a finite quotient of a smooth germ is analytically \(\mathbb Q\)-factorial: the norm of a local defining equation makes a finite multiple of any Weil divisor principal.

There is also a covering interpretation. The punctured node is the \(\mathbb C^*\)-bundle associated to \(\mathcal O_Q(-1,-1)\). Its fundamental group is trivial because the boundary homomorphism
\(\pi_2(Q)=\mathbb Z^2\to\pi_1(\mathbb C^*)=\mathbb Z\)
is \((a,b)\mapsto a+b\). It is therefore the universal cover of the regular locus of (NQ16). Its normal completion is the singular node, so the universal local uniformizing space is not smooth.

There is no conflict between (NQ19) and the algebraic \(\mathbb Q\)-factoriality established from (NQ12). The coordinate change in (NQ16) is analytic; the analytic divisors giving the rank-one class group need not algebraize on the actual Zariski germ. Algebraic \(\mathbb Q\)-factoriality must not be used here to exclude an analytic small resolution or to replace the actual chart by its completed node equation in the factoriality argument.

## Canonical divisor

The residue form on the smooth locus of \(V\) has \(\mathbb G_m\)-weight
\[
1+1+3-2-1-\deg F=0.
\tag{NQ20}
\]
Contracting it with the generating vector field gives the common nonvanishing three-form on the free quotient locus. The source chart (NQ14) has determinant-one stabilizer. The target chart (NQ15) also has invariant residue volume: the scalar involution has determinant one on four coordinates and preserves its equation. These forms extend as generators of the Cartier canonical sheaves. Hence \(K_Y\sim K_{Y^+}\sim0\), with the same rational volume form, and the small birational map is crepant. The same form gives \(K_Z\sim0\); the canonical source and crepant map show that \(Z\) is canonical.

## Exact local Riemann–Roch calculation

Let \(H\) denote the rational divisor represented by character \(+1\), with the convention that \(H\) is relatively ample on \(Y\). The coarse curve degrees are
\[
HC_x=HC_y=\frac13,
\qquad H^+C^+=-\frac12.
\tag{NQ21}
\]
These follow from the restrictions \(\mathcal O_{\mathbb P(1,3)}(1)\) and \(\mathcal O_{\mathbb P(2,1)}(-1)\). The multiple \(6H\) is Cartier on both sides.

The wall cost can be computed directly with Čech cohomology, without assuming a weighted residue formula. Write
\[
S=\mathbb C[x,y,z,u,v],\qquad I_-=(u,v).
\]
The sequence \(u,v\) is regular on \(R\): its ideal has height two and \(R\) is Cohen–Macaulay. Applying local cohomology to
\(0\to S(-2)\xrightarrow{F}S\to R\to0\)
therefore gives
\[
0\longrightarrow H^2_{I_-}(S)(-2)
\xrightarrow{F}H^2_{I_-}(S)
\longrightarrow H^2_{I_-}(R)\longrightarrow0.
\tag{NQ22}
\]
The middle module has basis
\[
x^a y^b z^c u^{-p}v^{-q},
\qquad a,b,c\ge0,\quad p,q\ge1,
\]
whose weight is \(a+b+3c+2p+q\). Since \(H^1(U_-,\mathcal O)=H^2_{I_-}(R)\), (NQ22) yields
\[
\sum_m\dim H^1(U_-,\mathcal O)_m\,t^m
=\frac{t^3}{(1-t)^3(1-t^3)}.
\tag{NQ23}
\]
Every graded piece is finite dimensional.

On the positive side, the corresponding local cohomology sequence for \(I_+=(x,y,z)\) injects \(H^1(U_+,\mathcal O)=H^2_{I_+}(R)\) into \(H^3_{I_+}(S)(-2)\). A basis element of \(H^3_{I_+}(S)\) has the form
\(x^{-a}y^{-b}z^{-c}u^p v^q\), with \(a,b,c\ge1\) and \(p,q\ge0\), hence weight at most \(-5\). After the shift, all weights are at most \(-3\). Consequently
\[
H^1(U_+,\mathcal O)_m=0\qquad(m\ge0).
\tag{NQ24}
\]

For \(m\in6\mathbb Z_{\ge0}\), these weight pieces compute the cohomology of the descended Cartier line bundles. Their degree-zero cohomology agrees, because both equal \(R_m\). Higher direct images above degree one vanish, since both contractions have fibers of dimension at most one. Thus the finite relative Euler difference is
\[
\begin{aligned}
\Delta\chi(m)
&:=\chi(Y,\mathcal O_Y(mH))
-\chi(Y^+,\mathcal O_{Y^+}(mH^+))\\
&=\dim H^1(U_-,\mathcal O)_m
=\frac{m^3}{18}-\frac m6.
\end{aligned}
\tag{NQ25}
\]
The first line denotes the relative difference of derived push-forwards, whose cohomology is supported at \(o\); it is not a subtraction of two infinite-dimensional spaces. Explicitly, for \(m=3n\), the coefficient in (NQ23) is
\[
\sum_{j=1}^{n}\binom{3j-1}{2}
=\frac32 n^3-\frac12n
=\frac{m^3}{18}-\frac m6.
\tag{NQ26}
\]

Cartier Riemann–Roch localized to a crepant threefold wall gives
\[
\Delta\chi(m)
=\frac{m^3}{6}\,\Delta(H^3)
+\frac m{12}\,
\bigl(\widehat c_2(Y)H-\widehat c_2(Y^+)H^+\bigr).
\tag{NQ27}
\]
One may compute this on a common proper compactification; all contributions outside the wall cancel. Canonical-divisor terms have zero local contribution because the canonical bundle is trivial near the exceptional locus. Both singular loci are isolated, so the Cartier Riemann–Roch Chern functional agrees with the Chern functional computed on the smooth locus: a general sufficiently ample surface misses these points. This remains true at the isolated nonquotient point of \(Y^+\). There is no nonconstant local correction for the Cartier multiples used here, and the constant cancels, as also follows from \(\Delta\chi(0)=0\).

Comparing (NQ25) and (NQ27) gives the exact local identities
\[
\boxed{
\Delta(H^3)=\frac13,
\qquad
\widehat c_2(Y)H-\widehat c_2(Y^+)H^+=-2.
}
\tag{NQ28}
\]
As a separate consistency check, the tangent class on the common quotient locus is represented by
\(\sum_{w\in\{1,1,3,-2,-1\}}\mathcal O(wH)-\mathcal O(2H)-\mathcal O\).
It has \(\operatorname{ch}_2=6H^2\), hence \(\widehat c_2=-6H^2\); (NQ28) has exactly the resulting sign and coefficient. The Čech calculation is what justifies the local intersection jump, rather than this consistency check.

Finally write \(D=-aH\) modulo a pullback from \(Z\), with \(a>0\). By (NQ21) and (NQ28),
\[
-DC=\frac a3,\qquad D^+C^+=\frac a2,
\qquad
\widehat c_2(Y)D-\widehat c_2(Y^+)D^+=2a.
\tag{NQ29}
\]
Multiplication by fifteen, the factor for the rank-ten canonical third symmetric cotangent power, proves (NQ2)–(NQ3).

## Scope of the obstruction

This example settles a local issue, not the original deformation-finiteness problem. It supplies an actual algebraic extremal canonical flop with the specified scalar source and a nonquotient target. It does not supply a compact projective Calabi–Yau threefold containing this wall, or show that a Chern-zero movable class selects this particular wall in a compact model.

Accordingly, the [real first-wall reduction](general-real-scalar-quotient-selection.md) cannot be closed by asserting local preservation of quotient singularities. A global argument excluding such walls specifically for its Chern-zero selector, or a positivity theorem which includes the resulting nonquotient targets, would be an additional substantive input. The strict scalar first-wall charge itself survives, with the explicit positive value (NQ3).
