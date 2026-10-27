# Coalescence through a charged contained flop

Date: 2026-10-27. Status: a componentwise history certificate for positivity at an isolated target adjacent to a scalar source. An uncovered target requires a charged flop whose old center is contained in the transformed exceptional boundary, with a quantified excess over the contributions from the other steps. A weighted complete-intersection partial-model criterion and a finite anti-nef contact calculation give complementary tests. No theorem that every scalar coalescence satisfies one of these tests is proved. These deductions await independent mathematical review.

## Result

Retain the projective canonical first wall

\[
Y\longrightarrow Z\longleftarrow Y^+,
\tag{CC1}
\]

where both models are \(\mathbb Q\)-factorial, \(Y\) has trivial Cartier canonical divisor and only smooth points or isolated scalar \(\frac13(1,1,1)\) points, and the smooth crepant models satisfy the strict Calabi–Yau hypotheses of the existing compensation theorem. Let \(f:X\to Y\) be its smooth crepant resolution, with disjoint exceptional planes \(E_1,\ldots,E_s\), and choose a smooth projective crepant resolution \(f^+:X^+\to Y^+\).

Consider any comparison by elementary smooth flops

\[
X=X_0\dashrightarrow X_1\dashrightarrow\cdots
\dashrightarrow X_r=X^+.
\tag{CC2}
\]

Such a comparison exists over \(Z\). It need not be the absolute positive-part history of a chosen movable class. Write \(E_{i,j}\) for the transformed prime. Transport the actual scalar rank-ten bundle

\[
\mathcal W_0=f^*\operatorname{Sym}^{[3]}\Omega_Y^{[1]}
\]

by reflexive extension, and set

\[
J_j=-\operatorname{ch}_2(\mathcal W_j).
\tag{CC3}
\]

Choose an old contracted curve \(C_j\) at the \(j\)-th elementary step. There is a coefficient \(\kappa_j\ge0\), depending on this step and this choice of curve normalization, such that the exact component charge is

\[
\boxed{
b_i:=J_rE_{i,r}
=\sum_{j=0}^{r-1}\kappa_j(E_{i,j}C_j).
}
\tag{CC4}
\]

Assume now that \(Y^+\) has only isolated singularities. If one comparison (CC2) has

\[
b_i\ge0\qquad\text{for every }i,
\tag{CC5}
\]

then

\[
\boxed{
\widehat c_2(Y^+)B\ge0
\quad\text{for every }
B\in\overline{\operatorname{Mov}}(Y^+).
}
\tag{CC6}
\]

In particular, (CC5) holds if every step with \(\kappa_j>0\) has no old contracted curve contained in any \(E_{i,j}\). Zero-cost contained flops do not affect the certificate.

This criterion uses the actual smooth history and its component intersections. It does not require an ordinary flop, a normal strict-transform boundary, a complete-intersection target, or a single exceptional prime over each target point. It also does not presume that the canonical first wall occurs inside an absolute positive-part history.

## The component calculation

At one elementary smooth flop, the difference

\[
J_jA_j-J_{j+1}A_{j+1}
\]

is a linear functional supported on its exceptional ray. It vanishes for a divisor pulled back from the common contraction base. Relative Picard number one therefore makes it a multiple of \(-A_jC_j\). The [general reflexive transport theorem](general-reflexive-flop-compensation.md#result), applied to any rational class negative on that ray, proves that the multiple is nonnegative:

\[
J_jA_j-J_{j+1}A_{j+1}
=\kappa_j(-A_jC_j),
\qquad\kappa_j\ge0.
\tag{CC7}
\]

Equation (CC7) is a linear identity for every corresponding divisor class, not only for a class directing the flop. Apply it to \(E_{i,j}\):

\[
J_{j+1}E_{i,j+1}-J_jE_{i,j}
=\kappa_jE_{i,j}C_j.
\tag{CC8}
\]

Initially \(J_0E_i=0\), because \(\mathcal W_0\) is pulled back from \(Y\) and \(E_i\) maps to a point. Telescoping proves (CC4).

If an effective Cartier divisor does not contain an integral curve, its degree on that curve is nonnegative. Consequently every noncontained step has favorable sign in (CC8). A negative summand requires both \(\kappa_j>0\) and \(E_{i,j}C_j<0\), so its old curve is contained in that component. For an elementary contraction with several curve components, they are numerically proportional; the statement and the sign are independent of which actual component is used to normalize \(\kappa_j\).

The final numbers \(b_i\) do not depend on the comparison path: they are pairings of the unique reflexive transform on the fixed \(X^+\). Formula (CC4) expresses them as a signed sum of local charges and permits a geometric sufficient condition for their sign.

## From the component certificate to positivity

Let \(B\) be rational, big and effective movable on the isolated target, and write its actual absolute decomposition on this fixed resolution as

\[
L=(f^+)^*B=P+M,
\qquad
M=N_\sigma(L)=\sum_i m_iE_{i,r}\ge0.
\tag{CC9}
\]

The final sheaf in (CC2) has the canonical cotangent symbol away from the full exceptional divisor. Because every exceptional component maps to a point, the initial bulk identity is

\[
J_rL=15\widehat c_2(Y^+)B.
\tag{CC10}
\]

The [finite absolute history and full-support endpoint](general-forced-escape-compensation.md) apply to \(P\), with no requirement that they follow (CC2). Their total rank-ten transport cost \(C_{\mathrm{abs}}\) and their complete endpoint pairing \(H\) are nonnegative. The latter retains the endpoint Du Val surface charge as well as the nef orbifold Chern term. Splitting (CC10) and telescoping gives

\[
\boxed{
15\widehat c_2(Y^+)B
=\sum_i m_i b_i+C_{\mathrm{abs}}+H.
}
\tag{CC11}
\]

Condition (CC5) proves positivity for these rational big classes. Ambient approximation and linearity give (CC6) on the full closed movable cone.

There is also a real equality consequence. If \(b_i>0\) for every exceptional prime, (CC11) makes every limiting exceptional coefficient vanish along rational approximation to a real Chern-zero movable class. The total pullback is then closed movable with zero smooth Chern pairing, hence nef by the existing smooth movable Chern-zero theorem. Nefness descends. If only some \(b_i\) are positive, the same argument eliminates exactly those components from every coefficient limit; it asserts no strictness on the zero rows.

## The necessary contained contribution

Suppose instead that a rational big movable \(B\) on this isolated \(Y^+\) has

\[
\widehat c_2(Y^+)B<0.
\]

Using (CC11), its actual \(M\) must satisfy

\[
J_rM<0.
\tag{CC12}
\]

Transport the same coefficient vector back through (CC2), writing
\(M_j=\sum_i m_iE_{i,j}\). Equation (CC4) gives

\[
J_rM=\sum_j\kappa_jM_jC_j.
\tag{CC13}
\]

Therefore every comparison to this fixed resolution has a genuinely charged contained-center contribution. More precisely,

\[
\boxed{
\begin{aligned}
&\sum_{M_jC_j<0}\kappa_j(-M_jC_j)
-\sum_{M_jC_j\ge0}\kappa_jM_jC_j\\
&\hspace{15mm}=-J_rM
\ge -15\widehat c_2(Y^+)B>0.
\end{aligned}
}
\tag{CC14}
\]

A negative term is supported inside \(\operatorname{Supp}M_j\), not merely inside an auxiliary boundary component with zero actual coefficient. The inequality quantifies how much its contribution must exceed those of the other steps.

For the hypothetical real scalar equality and its fixed first-wall gap \(\gamma_g>0\), the [exact adjacent comparison](general-scalar-adjacent-compensation.md#consequence-for-a-real-scalar-equality-limit) gives a coefficient limit \(M_\infty\) on the fixed \(X^+\) with

\[
\boxed{-J_rM_\infty\ge15\gamma_g.}
\tag{CC15}
\]

Thus (CC14) retains the fixed first-wall margin in this limit. It does not demand a denominator bound or a uniform lower bound over unrelated later walls.

Initially no elementary small contraction on \(X\) can contract a curve contained in one of its exceptional planes. Every curve class on that plane is a positive multiple of its line class; contracting one would contract the whole plane, contrary to smallness. Hence the first step in (CC2) has nonnegative degree against every \(E_i\). An uncovered isolated target requires at least one later, charged contained step; in particular it cannot be produced by a single elementary smooth comparison. The related one-ordinary-flop obstruction using the relative fixed divisor is recorded in [the intersection note](general-scalar-coalescence-intersection.md).

Combined with the earlier discrepancy-zero valuation count, an isolated remaining obstruction therefore requires both the coalescence of at least two old scalar points into one multiprime point fiber and a comparison with the negative contained contribution in (CC14). A union of two surfaces meeting after one ordinary bridge flop does not, by itself, supply the required canonical first-wall diagram.

## The horizontal ideal contact

The [intersection calculation](general-scalar-coalescence-intersection.md) gives another finite test after preparing a resolution so that \(P\) is nef over the isolated target. Then \(-M\) is relatively nef. The cone of effective relatively anti-nef exceptional cycles is rational polyhedral, and its members automatically have positive-semidefinite supported square form.

Let \(Q_3\) be the effective ancestral curve correction. It satisfies

\[
J_rE_{i,r}=-Q_3E_{i,r}.
\tag{CC16}
\]

Components of \(Q_3\) lying inside a point fiber pair nonpositively with \(M\), so they have favorable sign for \(J_rM\). The remaining components map onto the new flopping curves. If a rational anti-nef cycle \(F\) is represented by a relatively generated primary ideal,

\[
I\mathcal O_{X^+}=\mathcal O_{X^+}(-qF),
\]

then on the normalization of such a horizontal curve \(\Gamma\),

\[
qF\Gamma
=\deg\operatorname{div}(I\mathcal O_{\widetilde\Gamma})\ge0.
\tag{CC17}
\]

Thus the adverse term is an actual contact order of a point ideal with the horizontal curve. Testing its linear functional on the finitely many rational rays of the prepared anti-nef cone is a finite local certificate. Equivalently, the exceptional-pairing projection of \(Q_3\) must lie in the relative cone of vertical curves. A favorable value on all rays proves the initial sign for every actual negative part realized on that prepared model. Passing the test on the finite list of relative prepared models supplies whole-movable positivity for the isolated target. The powers of a primary ideal show why anti-nefness and supported-square positivity alone cannot provide an upper bound for an adverse contact; the additional global requirement that \(M\) be the absolute fixed part of \((f^+)^*B\) still matters.

## A covered partial-model class

The [radial extraction criterion](general-scalar-coalescence-cover.md) supplies a separate structural class, without estimating (CC14). Let a normal isolated weighted complete-intersection cone of dimension three have weights \(w_i\), degrees \(d_j\), and

\[
I=\sum_iw_i-\sum_jd_j>0.
\]

Assume that its grading subgroup \(\mu_I\) acts freely off the vertex. The quotient has a crepant partial extraction with only quotient singularities and smooth exceptional stack \(\mathcal E\). Its exact coefficient is

\[
\boxed{
\theta_{\mathcal E}
=\frac{\prod_jd_j}{6\prod_iw_i}
\left[I^2-3\left(\sum_iw_i^2-\sum_jd_j^2\right)\right].
}
\tag{CC18}
\]

A nonnegative bracket gives orbifold movable positivity through the established partial-extraction theorem. The local modifications globalize independently over the isolated points. Other quotient singularities, including their image-curve corrections, remain part of that theorem.

For hypersurfaces, \(d\ge2\max_iw_i\) guarantees a strictly positive coefficient. In particular the odd-\(k\) family
\(\{x_1^2+x_2^2+x_3^2+w^k=0\}/\mu_{k+2}(k,k,k,2)\)
has coefficient \(2(k+2)(k-1)/(3k^2)>0\), regardless of its number of crepant primes. This uses the quotient partial model directly. A finite quasi-étale cover need not inherit a smooth crepant resolution: above a crepant valuation with ramification index \(e\), its discrepancy is \(e-1\). Nor is (CC18) automatically nonnegative for every weighted presentation; the companion note gives the precise sign boundary.

## The old stack has no automatic uniformizing cover

Scalar source charts do not yield one finite smooth cover of a neighborhood of the entire contracted fiber. The already established [nonquotient first-wall example](general-scalar-flop-nonquotient-example.md) gives a concrete obstruction to that inference, without introducing a new local format.

Its smooth canonical source stack has exceptional fiber

\[
\{xy=0\}\subset\mathbb P(1,1,3),
\]

whose two components are the weighted projective stacks \(\mathbb P(1,3)\). Each contains a point with stabilizer \(\mu_3\). On the other hand,

\[
\pi_1^{\mathrm{\acute et}}\bigl(\mathbb P(1,3)\bigr)=1.
\tag{CC19}
\]

One way to see this is the analytic quotient-stack fibration
\(\mathbb C^*\to\mathbb C^2\setminus\{0\}\to\mathbb P(1,3)\): the middle space is simply connected and the acting group is connected, so the stack has trivial topological fundamental group. The complex finite-cover correspondence gives (CC19).

A finite étale cover of a neighborhood of that source fiber by a scheme would restrict to a finite étale scheme cover of \(\mathbb P(1,3)\). Such a cover cannot exist: every connected finite étale cover is the stack itself, which has nontrivial stabilizer. Thus the local scalar uniformizers cannot be assembled into a finite scheme cover around this whole fiber. The opposite node-modulo-involution point does have its own hypersurface cover, but that cover is not produced by uniformly covering the old fiber and applying a smooth flop.

This obstruction does not rule out an independently constructed finite complete-intersection cover of a new point. It explains why that additional structure cannot be inferred solely from the scalar charts or from a count of old planes.

The completed [cotangent-relation theorem](general-cotangent-relation-compensation.md) now proves positivity for arbitrary isolated finite hypersurface quotients directly from their local module presentations, without a global cover or an upstairs smooth crepant model. Together with the ordinary complete-intersection theorem, it removes those germ types from the negative-target residual. The weighted criterion (CC18) remains an independent partial-model construction, including favorable weighted complete intersections of higher codimension. Nothing above proves that every remaining scalar coalescence has a hypersurface cover; finiteness of its local fundamental group alone supplies no such presentation of the universal cover.

## The remaining target

The component certificate proves a new positivity branch and identifies a necessary charged contained contribution in every uncovered isolated branch. The anti-nef contact cone provides a finite local test for that contribution, while the weighted partial-model criterion gives an independent favorable class of singularities.

If \(Y^+\) has a singular curve, the identity replacing (CC11) is

\[
15\widehat c_2(Y^+)B
=\sum_i m_i b_i+C_{\mathrm{abs}}+H-E_3(B),
\tag{CC20}
\]

with the initial ADE charge \(E_3(B)\) retained. Nonnegative component rows alone do not prove whole-cone orbifold positivity in that case. If \(B\) annihilates every singular image curve of \(Y^+\), this term vanishes and the intrinsic and orbifold functionals agree. These are equations on the newly created curves, and they are not available for the first-wall obstruction class.

What remains is a geometric reason why the charged contained contribution in (CC14) cannot dominate for an actual scalar first target and its absolute fixed part, or a structural theorem placing every such target inside a favorable initial-sheaf or partial-model class. Neither the finite local cone, the existence of local scalar charts, nor the rank-ten symmetric tower supplies that statement by itself. Unrestricted real equality-to-nef and deformation finiteness remain unresolved.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [prepared weighted-charge theorem](general-contained-charge-compensation.md) shows that relative preparation maximizes the actual fixed-part-weighted ancestral initial charge. The [surface restriction formula](general-contained-cotangent-charge.md) supplies a component certificate from logarithmic BMY or an empty rational boundary. [Actual relative history](general-contained-relative-history.md) also proves that contained steps cannot always be removed and that first coalescence requires a later mixed-sign correction. The general selected weighted inequality is still open. Independently, [local-stack compensation](general-stack-conormal-compensation.md) excludes a negative adjacent target whenever all its nonquotient points admit the stated finite isolated-LCI uniformization.
