# Real selection from a scalar quotient wall

Date: 2026-10-27. Status: a fixed first-wall selection for every nonnef real closed movable class, and a reduction of the scalar-quotient equality problem to strict orbifold Chern negativity for a rational big movable class on one adjacent canonical target. Completed quotient-target positivity excludes every adjacent target having only quotient singularities. The remaining target must have an isolated nonquotient point on its new exceptional curve locus; an explicit local example shows that such a singularity change is possible. These deductions await independent mathematical review.

## Result

Let \(Y\) be a normal projective \(\mathbb Q\)-factorial threefold with Cartier trivial canonical divisor and only smooth points or isolated scalar \(\frac13(1,1,1)\) quotient points. For a crepant resolution \(f:X\to Y\), the intrinsic Cartier Riemann–Roch functional agrees with the orbifold Chern functional:
\[
c_Y(D):=c_2(X)f^*D=\widehat c_2(Y)D.
\tag{RS1}
\]
Indeed, a general sufficiently ample surface on \(Y\) misses its isolated singular points; both sides restrict to the same smooth surface calculation. Linearity then gives equality on \(N^1(Y)_{\mathbb R}\).

Suppose
\[
D\in\overline{\operatorname{Mov}}(Y),
\qquad c_Y(D)=0,
\qquad D\notin\operatorname{Nef}(Y).
\tag{RS2}
\]
Then there is a **fixed** extremal small contraction and its flop
\[
g:Y\longrightarrow Z\longleftarrow Y^+:g^+,
\qquad \rho(Y/Z)=1,
\tag{RS3}
\]
with \(Y^+\) canonical and \(D\) strictly negative on the old contracted ray. For a fixed old contracted curve \(C\), put \(\delta=-DC>0\). The [scalar wall-charge theorem](general-scalar-quotient-wall-charge.md) gives a constant \(\lambda_g>0\), depending only on this wall and the choice of \(C\), such that
\[
\boxed{
\widehat c_2(Y^+)D^+
=-\frac{\lambda_g}{15}\delta<0.
}
\tag{RS4}
\]
Here \(D^+\) is still closed movable. In particular, there exists a **rational big effective movable** class \(B\) on this one target \(Y^+\) with
\[
\boxed{\widehat c_2(Y^+)B<0.}
\tag{RS5}
\]

Thus the real scalar equality problem reduces to an ordinary finite-history positivity question on an adjacent canonical target. It does not require a uniform lower bound over all later walls, rational points in the original Chern-zero face, or termination of the original irrational history.

The precise sufficient continuation is:

> If every target \(Y^+\) which can occur in (RS3) satisfies \(\widehat c_2(Y^+)B\ge0\) for rational big effective movable \(B\), then every class in (RS2) is nef.

Only positivity on those rational big classes is needed. A theorem on their full closed movable cone would be stronger than the input required by this reduction.

The completed [asymptotic quotient-target theorem](general-canonical-escape-cost.md) now supplies that stronger positivity whenever \(Y^+\) has only quotient singularities. Therefore any target produced from a hypothetical class in (RS2) must contain a nonquotient point on its new exceptional curve locus. Such points form a finite set, because a canonical threefold has quotient singularities in codimension two. The remaining obstruction is consequently
\[
\boxed{
\begin{gathered}
Y^+\text{ has an isolated nonquotient point over the first wall},\\
B\in\operatorname{Mov}(Y^+)_{\mathbb Q}\cap\operatorname{Big}(Y^+),
\qquad \widehat c_2(Y^+)B<0.
\end{gathered}
}
\tag{RS5a}
\]
Here “isolated” describes the nonquotient locus; the point may lie on a curve of Du Val singularities.

## A common first wall exists

The following lemma is valid more generally on a projective \(\mathbb Q\)-factorial klt variety with numerically trivial canonical divisor, in any dimension where the required small log flip exists.

**Lemma.** If \(D\) is closed movable and nonnef, there is a fixed projective extremal small contraction \(g\), with \(D\) negative on its contracted ray. Every sufficiently close rational class is negative on the same ray and can use the same flop as its first directed step.

**Proof.** Choose an ample Cartier divisor \(H\), and set
\[
\tau=\inf\{t\ge0:D+tH\text{ is nef}\},
\qquad A=D+\tau H.
\tag{RS6}
\]
The ample cone is open, so \(D+tH\) is ample for sufficiently large \(t\). Closedness of the nef cone and nonnefness of \(D\) give \(0<\tau<\infty\), with \(A\) nef and nonample. Since \(D\) is pseudoeffective and \(\tau>0\), \(A\) is big.

For completeness, the local rationality needed here follows directly from the klt cone theorem. Write a Kodaira decomposition
\[
A\equiv A_0+B,
\qquad A_0\text{ ample},\qquad B\ge0.
\]
Choose \(\epsilon>0\) so that \((Y,\epsilon B)\) is klt. Its cone theorem, with the ample perturbation \(\frac\epsilon2A_0\), expresses the portion of the curve cone on which
\[
K_Y+\epsilon B+\tfrac\epsilon2A_0
\equiv\epsilon A-\tfrac\epsilon2A_0
\]
is negative using finitely many rational extremal rays. The nonzero \(A\)-null face lies entirely in this negative portion. If an \(A\)-null class is decomposed according to the cone theorem, nefness of \(A\) makes every nonzero summand \(A\)-null; a summand in the remaining nonnegative portion would have
\(-\frac\epsilon2A_0\)-degree nonnegative, which is impossible. Consequently the \(A\)-null face is generated by finitely many contractible rational extremal rays.

This is the usual big-nef local cone argument; compare [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9](https://arxiv.org/pdf/alg-geom/9701006#page=4). The argument just given uses a klt boundary on \(Y\), so it does not import that paper's terminal-total-space assumption into the present scalar setting.

Choose one such ray \(R\), represented by a contracted curve \(C\). Then
\[
DC=-\tau HC<0.
\tag{RS7}
\]
Its contraction is birational: a fibre-type contraction on which the nef class \(A\) is numerically trivial would make \(A\) a numerical pullback from a lower-dimensional base, contrary to bigness. The contraction cannot be divisorial either. A contracted divisor would be covered by curves in \(R\), whereas a closed movable divisor has nonnegative degree on a general curve of any such covering family. That last assertion follows first for a moving effective system, by choosing a member not containing the covered divisor, and then by taking limits. It contradicts (RS7).

Thus \(g\) is small. The threefold log flip exists and, since \(K_Y\) is trivial, is a crepant flop with canonical target \(Y^+\). Relative Picard rank one makes every nearby class negative on the same ray and positive on the same opposite ray after that flop. In particular, if \(D_n\to D\), then eventually
\[
-D_nC\ge\tfrac12\delta.
\tag{RS8}
\]
The chosen contraction and its opposite model are independent of \(n\). \(\square\)

This lemma does not say that every scaling program must choose that contraction, or that all nearby classes share their subsequent wall histories. It supplies one legal common first step, which is all the charge estimate requires.

## From the first charge to a rational big obstruction

For a scalar source, the canonical rank-ten bundle
\[
\mathcal W_Y=\operatorname{Sym}^{[3]}\Omega_Y^{[1]}
\]
satisfies \(-\operatorname{ch}_2(\mathcal W_Y)=15\widehat c_2(Y)\). The companion theorem proves
\[
15\bigl(\widehat c_2(Y)U-\widehat c_2(Y^+)U^+\bigr)
=\lambda_g(-UC)
\tag{RS9}
\]
for every real class \(U\) directed through the fixed wall. Its strictness comes from canonical bundle descent: zero charge would make \(\mathcal W_Y\) relatively numerically flat, so it would descend to \(\operatorname{Sym}^{[3]}\Omega_Z^{[1]}\) as an actual bundle. The scalar-cotangent criterion would make \(Z\) \(\mathbb Q\)-factorial, which is incompatible with a nontrivial projective small contraction onto \(Z\).

Applying (RS9) to (RS2) gives (RS4) directly. Small birational maps identify divisorial linear systems and hence identify their closed movable cones. Thus \(D^+\) is closed movable, without any hypothesis on its divisorial negative part on a resolution.

Choose an ample class \(H^+\). For sufficiently small \(s>0\),
\[
\widehat c_2(Y^+)(D^++sH^+)<0.
\]
This perturbed class lies in the big interior of the closed movable cone. Approximate it by rational effective movable classes; bigness and the displayed strict inequality are open conditions, so a sufficiently close approximant gives (RS5). This approximation takes place in the ambient movable cone. It need not preserve a Chern-zero equation, an image-curve annihilator, or an exact exceptional support.

Equivalently, for any rational approximants \(D_n\to D\) which remain movable, (RS8)–(RS9) give a fixed positive decrement. Since \(\widehat c_2(Y)D_n\to0\), the target pairings stay strictly negative for all sufficiently large \(n\). The denominator of \(D_n\) never enters the estimate.

The argument therefore closes any branch in which one available first target has an already proved orbifold movable-positivity theorem. In particular, [quotient-target positivity, (AC4)](general-canonical-escape-cost.md#result) closes the full branch where that target has only quotient singularities, including singular curves and quotient enhancement points. Its smooth strict crepant-resolution hypothesis persists here: take a projective crepant terminalization of \(Y^+\). It is a minimal model crepant birational to the smooth crepant resolution of \(Y\), hence is connected to it by terminal threefold flops and is smooth; the required cohomological vanishing persists by rational singularities. This does not assume that \(Y^+\) itself is terminal or smooth in codimension two.

## A scalar wall can create a Du Val curve

The first target need not remain isolated. There is a simple actual toric local model, also illustrating the distinction between a canonical-target wall and a single flop on its smooth crepant resolution.

In the height-one plane of \(N=\mathbb Z^3\), take
\[
v_0=(0,0,1),\quad v_1=(1,0,1),\quad
v_2=(2,3,1),\quad v_3=(-1,-3,1).
\tag{RS10}
\]
The convex quadrilateral has cyclic order \(v_0,v_2,v_1,v_3\). Subdivision along the diagonal \(v_0v_1\) gives the two cones
\[
\langle v_0,v_1,v_2\rangle,
\qquad\langle v_0,v_1,v_3\rangle.
\]
Each has lattice determinant three and regular proper faces. Their two singular points are scalar \(\frac13(1,1,1)\) quotients. Subdivision along the other diagonal gives
\[
\langle v_2,v_3,v_0\rangle,
\qquad\langle v_2,v_3,v_1\rangle.
\]
The diagonal \(v_2v_3\) has lattice length three, with intermediate height-one points \((0,-1,1)\) and \((1,1,1)\). The new exceptional curve therefore has generic transverse type \(A_2\); each displayed affine chart is the quotient \(\mathbb A^1\times(\mathbb A^2/\mu_3)\), with transverse weights \((1,-1)\). Both subdivisions are projective over the same affine toric cone and give a genuine extremal small crepant wall.

There is also an exact charge calculation. The sublattice
\[
N'=\mathbb Z v_0+\mathbb Z v_1+\mathbb Z v_2
\]
has index three and contains \(v_3=v_0+v_1-v_2\). In \(N'\), the wall is the ordinary Atiyah flop. The quotient group acts with two scalar fixed points on the old side and fixes the entire new curve on the other side. Consequently its old exceptional curve maps with degree three to \(C\), while the new exceptional curve maps with degree one to \(C^+\). The ordinary canonical \(\operatorname{Sym}^3\)-cotangent cost is thirty times the negative old curve degree. Dividing the covered Chern pairing by three gives
\[
\boxed{\lambda_g=30,\qquad q_{C^+}=10,\qquad
D^+C^+=-3DC.}
\tag{RS11}
\]
Thus the creation of a codimension-two singular curve does not destroy the strict first-wall gap. It changes the geometry on which the remaining positivity theorem must operate.

This is a local canonical flop, not a projective Calabi–Yau counterexample. Its role is to show that omitting Du Val curves from the target analysis is a genuine restriction, even for the simplest scalar source.

## A nonquotient point can also appear

The [explicit nonquotient-target construction](general-scalar-flop-nonquotient-example.md) shows that quotient preservation itself is false for an algebraic local extremal flop. Its master hypersurface is
\[
xy+zv+u(x^4+y^4)=0,
\qquad
\operatorname{wt}(x,y,z,u,v)=(1,1,3,-2,-1).
\tag{RS12}
\]
The positive GIT phase is smooth apart from one scalar \(\mu_3\) point. The negative phase has one point analytically equal to the ordinary threefold node divided by scalar \(-1\), and is otherwise smooth. The actual algebraic master ring is factorial, giving algebraically \(\mathbb Q\)-factorial phases and relative Picard number one. The new point is not analytically \(\mathbb Q\)-factorial and is not a finite quotient of a smooth germ. This algebraic versus analytic distinction is part of the construction, not an omitted hypothesis.

The exact local Čech and Cartier Riemann–Roch calculation in that note gives
\[
\boxed{\lambda_g=90,\qquad q_{C^+}=60.}
\tag{RS13}
\]
Thus the strict canonical wall charge survives the appearance of the nonquotient point. The example is projective over an affine base. A compact projective Calabi–Yau realization, or selection of this wall by a class satisfying (RS2), is not established.

This particular point has favorable initial numerical data on its analytic crepant resolution. Its exceptional divisor is \(Q=\mathbb P^1\times\mathbb P^1\), with normal bundle \(K_Q\), so
\[
Q^3=8,\qquad c_2(X)Q=-4,
\qquad \Theta_Q Q=\frac43,
\qquad c_2(X)Q+3\Theta_Q Q=0.
\tag{RS14}
\]
It is therefore a test case for a point-fiber initial certificate, rather than a counterexample to Chern positivity. The completed [single-fiber theorem](general-single-fiber-chern-selection.md#result) supplies \(c_Y\ge0\) on the full closed movable cone when a smooth projective crepant resolution has one integral exceptional prime over each of its distinct isolated singular points. Its positivity statement permits planes; excluding planes is needed for its own equality-to-nef statement. Since \(c_Y=\widehat c_2(Y)\) in this isolated setting, it also excludes (RS5a) for every adjacent target satisfying those global single-fiber hypotheses, including the quadric local type above.

In the presence of singular curves, the explicit curve correction in [the orbifold comparison, (AC5)](general-canonical-escape-cost.md#result) must still be retained. The single-fiber theorem's mixed conic extension proves intrinsic positivity on the original singular-curve annihilator. It supplies no automatic orbifold positivity away from that annihilator, and the class \(B\) in (RS5a) was not constructed to lie there. Intersecting point configurations and nonquotient enhancement points outside the single-fiber hypotheses therefore remain distinct from the case just excluded.

## Exact remaining input

The fixed-first-wall and denominator issues are settled by (RS6)–(RS9), and all-quotient first targets are excluded by the completed asymptotic theorem. The remaining statement needed for the scalar real equality theorem is orbifold Chern nonnegativity for rational big movable divisors on the adjacent canonical targets with isolated nonquotient points which the selector can produce. It is enough to establish it on one selected target for each hypothetical class in (RS2).

Neither ordinary Miyaoka nonnegativity against nef divisors nor pseudoeffectivity of the orbifold Chern curve class supplies that statement: the class in (RS5) is movable and may be nonnef. The existing smooth-resolution compensation budget also cannot simply be identified with this first canonical-target charge. An absolute negative part can exceed the relative fixed part over \(Z\), so its positive-part program need not follow the chosen canonical-target factorization.

The reduction is compatible with a full exceptional-support or symmetric-power construction, but requires its actual initial estimate at the remaining nonquotient points, together with any singular-curve correction. The local example (RS12) rules out solving that step by an unrestricted quotient-preservation assertion. No general positivity theorem for these starting points, no infinite-history termination, and no unrestricted deformation-finiteness conclusion is asserted here.

Continuation on 2026-10-27, thirty-seventh batch: The [adjacent comparison](general-scalar-adjacent-compensation.md) now separates the additional absolute fixed part and gives the exact unproved compensation inequality. An isolated uncovered target must coalesce at least two old scalar points into one multiprime point. The ancestral symmetric tower scales exactly from rank ten and does not remove its first-wall correction asymptotically.
