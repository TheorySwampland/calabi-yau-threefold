# A radial cover criterion for scalar coalescence

Date: 2026-10-27. Status: a structural weighted-complete-intersection criterion producing a crepant quotient partial model with an explicit favorable surface coefficient; an exact obstruction to ascending a smooth crepant resolution through a finite quasi-étale cover; and a genuine sign boundary for radial extraction. No theorem that scalar ancestry forces the required cover or weighted presentation is proved. These deductions await independent mathematical review.

## The radial extraction criterion

Let
\[
V=\{F_1=\cdots=F_c=0\}\subset\mathbb A^{c+3}
\]
be a normal three-dimensional weighted complete-intersection cone, smooth away from its vertex. Write its positive coordinate weights and equation degrees as
\[
w_1,\ldots,w_{c+3},\qquad d_1,\ldots,d_c,
\qquad I=\sum_iw_i-\sum_jd_j>0.
\tag{RC1}
\]
Assume that the grading subgroup \(\mu_I\subset\mathbb G_m\) acts freely on \(V\setminus\{0\}\), and put
\[
U=V/\mu_I,\qquad
\mathcal E=[(V\setminus\{0\})/\mathbb G_m],\qquad
v=\frac{\prod_jd_j}{\prod_iw_i}.
\tag{RC2}
\]
The stack \(\mathcal E\) is a smooth proper surface. There is a projective crepant partial extraction \(W\to U\), with quotient singularities on \(W\), whose smooth canonical stack is
\[
\mathcal W=\operatorname{Tot}_{\mathcal E}K_{\mathcal E}.
\tag{RC3}
\]
Its exceptional stack divisor is the zero section \(\mathcal E\). In particular the exceptional divisor can contain quotient strata whose resolution produces many intersecting crepant primes.

The exact coefficient required by [the partial-extraction theorem](general-crepant-extraction-compensation.md#a-partial-extraction-criterion) is
\[
\boxed{
\theta_{\mathcal E}
=\int_{\mathcal E}\left(c_2(T_{\mathcal E})
-\frac13c_1(T_{\mathcal E})^2\right)
=\frac v6\left[
I^2-3\left(\sum_iw_i^2-\sum_jd_j^2\right)
\right].
}
\tag{RC4}
\]
Consequently a projective \(\mathbb Q\)-factorial canonical Calabi–Yau threefold admitting a smooth strict projective Calabi–Yau crepant resolution has movable Chern nonnegativity if all its nonquotient singularities are isolated germs of the form (RC1)–(RC2) with the bracket in (RC4) nonnegative, and its other singularities are quotient singularities. The conclusion is
\[
\widehat c_2(Y)D\ge0
\qquad
\left(D\in\overline{\operatorname{Mov}}(Y)\right).
\tag{RC5}
\]
This is a sufficient structural class; scalar coalescence is not asserted to land in it.

## Construction and coefficient

Adjunction on the weighted-projective stack gives
\[
K_{\mathcal E}=\mathcal O_{\mathcal E}(-I).
\]
The radial weighted blow-up of \(V\) has stack model
\(\operatorname{Tot}\mathcal O_{\mathcal E}(-1)\). Taking the grading quotient replaces its fiber coordinate \(t\) by \(s=t^I\), giving (RC3). Its coarse contraction is the normalized weighted blow-up of
\[
\operatorname{Spec}R^{\mu_I}
=\operatorname{Spec}\bigoplus_{m\ge0}R_{mI}.
\]
It is projective and is an isomorphism off the vertex.

The residue volume of the complete intersection has grading weight \(I\), so it descends to \(U\). In radial coordinates it has the form
\(t^{I-1}dt\wedge\eta\); after \(s=t^I\), this becomes
\(I^{-1}ds\wedge\eta\), nonvanishing along the zero section. This proves crepancy. The total canonical bundle of (RC3) is trivial. Its finite stabilizers act with determinant one and have no pseudoreflections, so its coarse space has canonical quotient singularities. Freeness in (RC2) removes stabilizers away from the zero section. Thus this stack is the canonical stack used in the partial-extraction criterion.

With \(H=c_1(\mathcal O_{\mathcal E}(1))\), the weighted Euler and conormal sequences give
\[
\int_{\mathcal E}H^2=v,\qquad
c_1(T_{\mathcal E})=IH,\qquad
\operatorname{ch}_2(T_{\mathcal E})
=\frac12\left(\sum_iw_i^2-\sum_jd_j^2\right)H^2.
\tag{RC6}
\]
Since \(c_2=(c_1^2-2\operatorname{ch}_2)/2\), equation (RC4) follows.

For an algebraic germ these extractions globalize independently at the finitely many relevant points. A sufficiently divisible Veronese of the weighted filtration presents the normalized extraction as the normalized blow-up of a primary ideal. That ideal contains a power of the maximal ideal and therefore is finite-jet data. If the weighted description was given analytically, this primary ideal descends to the algebraic local ring through the common finite quotient by that maximal-ideal power. Extending it by the unit ideal away from the point gives a global coherent ideal. The resulting projective modifications are disjoint over distinct points. Their complement retains the original quotient singularities. Applying the cited partial-extraction theorem proves (RC5).

This argument does not apply the ordinary complete-intersection theorem to a quotient ring, and does not require a smooth crepant resolution of the finite cover \(V\).

## A direct favorable range

For a hypersurface of weighted degree \(d\), the condition
\[
d\ge2\max_iw_i
\tag{RC7}
\]
implies strict positivity in (RC4). Indeed,
\[
\sum_iw_i^2\le\frac d2\sum_iw_i\le d^2
\]
because there are four weights, each at most \(d/2\). Therefore
\[
\theta_{\mathcal E}\ge \frac{vI^2}{6}>0.
\tag{RC8}
\]
More generally, the numerical condition \(\sum_jd_j^2\ge\sum_iw_i^2\) gives the same conclusion for any codimension.

The calibration family
\[
V_k=\{x_1^2+x_2^2+x_3^2+w^k=0\},
\qquad
U_k=V_k/\mu_{k+2}(k,k,k,2),
\qquad k\ge3\text{ odd},
\tag{RC9}
\]
has \(d=2k\), \(I=k+2\), and \(v=1/k^2\). Its cover action is free off the vertex because \(k\) and \(2\) are both coprime to \(k+2\). Formula (RC4) gives
\[
\boxed{\theta_{\mathcal E_k}
=\frac{2(k+2)(k-1)}{3k^2}>0.}
\tag{RC10}
\]
Thus the entire family has a favorable quotient partial extraction, regardless of the number of primes in a smooth crepant refinement. The [weighted chart construction and smooth crepant refinement](general-cotangent-rigid-hyperquotient.md#result) of that family are separate from this coefficient calculation.

## A genuine boundary of the radial criterion

A finite hypersurface cover does not force the coefficient of every radial extraction to be nonnegative. Consider the node
\[
V=\{xy+zt=0\}
\]
with weights \((1,n-1,1,n-1)\), equation degree \(n\), and \(I=n\). The grading subgroup acts as
\(\mu_n(1,-1,1,-1)\), freely away from the vertex. The preceding construction therefore supplies an actual crepant quotient partial extraction of the isolated nonquotient germ \(V/\mu_n\). Its surface coefficient is
\[
\boxed{
\theta_n
=-\frac{n(n^2-6n+6)}{3(n-1)^2}<0
\qquad(n\ge5).
}
\tag{RC11}
\]
For instance \(\theta_5=-5/48\).

These germs also admit smooth projective crepant resolutions locally over the affine germ: the node quotient is a three-dimensional Gorenstein toric cone, and a regular unimodular triangulation of its height-one lattice polygon gives such a resolution. The negative coefficient is therefore a boundary of the proposed partial model, not a failure to realize a smooth crepant refinement. It does not disprove movable positivity or exclude a different favorable partial model. No occurrence as a scalar first-wall target or compact Calabi–Yau realization is claimed.

## Why a cover does not preserve crepant smoothness

Let \(\pi:V\to U\) be finite quasi-étale, with \(K_V=\pi^*K_U\). If a divisorial valuation \(E'\) upstairs lies over \(E\) with ramification index \(e\), the canonical ramification formula gives
\[
a(E',V)+1=e\bigl(a(E,U)+1\bigr).
\tag{RC12}
\]
In particular, for a crepant valuation downstairs,
\[
\boxed{a(E',V)=e-1.}
\tag{RC13}
\]
This is also the discrepancy formula recalled in [Dervan–Papazachariou, *On divisorial stability of finite covers*, proof of Theorem 3.16](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/on-divisorial-stability-of-finite-covers/B2C3916BC7086D70CA4507E5ED6BD283). It follows directly by normalizing a common model and retaining the ramification divisor.

Thus normalized base change of a crepant resolution is generally not crepant over the cover. In (RC3), the radial ramification index is \(I\), and the corresponding weighted extraction upstairs has discrepancy \(I-1\).

This is a material obstruction in (RC9). Its cover can be written
\[
uv+x_3^2+w^k=0.
\]
For odd \(k\), \(x_3^2+w^k\) is irreducible, so the threefold germ is factorial; it is also isolated terminal of compound \(A\) type. A projective smooth crepant resolution would have to be small, because the germ is terminal, but a nontrivial projective small morphism onto a factorial target is impossible. The quotient nevertheless has the crepant quotient partial model above and a smooth crepant refinement. Smooth crepant resolution therefore does not ascend under finite quasi-étale covers, even in this calibration.

## The remaining scalar-ancestry question

An isolated three-dimensional complete intersection has simply connected puncture: its link is one-connected by the complete-intersection connectivity theorem, recalled in [Lê–Massey, *A remark on vanishing cycles with two strata*, Section 5](https://arxiv.org/pdf/1108.3945#page=3). Consequently a connected finite quasi-étale cover of an isolated germ by an isolated complete intersection, if one exists, is already its universal punctured cover. The desired cover assertion is therefore a statement about the actual universal local cover being a complete intersection.

The scalar source charts do not by themselves construct that local cover after coalescence. Nor does the count or incidence of discrepancy-zero divisors identify its local ring. Even when a finite complete-intersection cover exists, (RC13) prevents assuming the cover has a smooth crepant resolution, and (RC11) prevents assuming a chosen radial extraction has favorable coefficient.

If a global finite quasi-étale cover satisfied all hypotheses of [the ordinary complete-intersection positivity theorem](general-nonquotient-cotangent-compensation.md), positivity could instead descend directly: finite pullback preserves movability and multiplies the isolated-singularity Chern functional by the cover degree. Local covers need not assemble into such a global cover, so that argument is conditional on substantially more data.

The positive result here is (RC1)–(RC8): a weighted presentation with the indicated coefficient supplies the needed quotient partial model directly. Proving that every scalar-coalescence germ has such a presentation, another covered partial model, or a different favorable local certificate remains open.
