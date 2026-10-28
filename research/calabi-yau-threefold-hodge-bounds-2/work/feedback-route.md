# Source feedback and the remaining Hodge bound

Date: 2026-10-28. Baseline: `7e68658`. This record connects the current batch's new constructions and their exact limitations. It is a synthesis of the linked author arguments, with the short quantitative deductions given explicitly below. The unrestricted Hodge-bound proposition remains unresolved. All new deductions await separate mathematical review; unchanged inputs and supplied papers were not independently audited.

The previous batch produced a generic-surface canonical volume and a rational-map degree of order $V^{3/4}$ from the actual minimum source volume $V$. This batch obtains genuine feedback to the source Chern pairing and an actual bounded-degree canonical-image subfield. It also identifies why several proposed recovery operations do not return a smaller source class.

## Source convention

Let $X$ be a smooth strict projective Calabi–Yau threefold, with no fibred smooth flop model, and let $H$ be an actual integral nef-big minimum positive integral movable-volume selector. Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
$$

The existence and invariance of this minimum, the section-atomic property, the covering-degree input, and boundedness for bounded minimum volume retain their inherited evidence status. The new arguments do not assume that $|H|$ is free, except where a result explicitly says so. An ample minimum is a further hypothesis in the finite-projection and smooth-metric constructions.

## A smaller Chern ratio is forced on the source

[The complete-kernel theorem](normal-selector-feedback.md) keeps every section in the high-jet system. With

$$
m=\lfloor V^{1/4}\rfloor,\qquad
D_m=m(m+1)(m+2),\qquad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor,
$$

put $R_0=V-ND_m\ge36$ and $j=h^1(X,H\otimes I_Q^m)$ at the chosen very general point tuple. Outside the inherited Hodge-sum-$42$ alternative, its full image has dimension three and its resolved moving divisor $M$ satisfies

$$
\boxed{c+12j+2R_0\le12M^3+36.}
\tag{1}
$$

The extra $c/12$ sections and the nonnegative superabundance $j$ are the feedback that was lost when only six sections were retained.

For $V\ge20^4$, the first ordinary exceptional planes improve the moving-cube comparison to

$$
M^3\le V-mN(m-2)^2<8V^{3/4}.
$$

For $V\ge27^4$, the same multipoint positivity bound gives the stronger nef divisor $a^*H-m\sum E_i$, and hence

$$
\boxed{M^3\le V-Nm^3<4V^{3/4},\qquad
c+12j<48V^{3/4}-36.}
\tag{2}
$$

No generation of the prescribed fat-point ideal is inferred. Every additional base condition is retained in the actual moving divisor.

[The adjoint-section construction](jet-adjoint-section-field.md) supplies a stronger source alternative, with a different point count reserving 31 sections:

$$
N=\left\lfloor\frac{V-186}{D_m}\right\rfloor,\qquad R_0=V-ND_m\ge186.
$$

It gives a connected pencil with trace $H$, generic-surface canonical volume $0<v<8V^{3/4}$, and geometric genus

$$
p\ge\frac{c+12j}{12}+\frac{R_0}{6}-1.
$$

The precise quadratic-quotient criterion then gives, outside the Hodge-$42$ and inherited bounded quadratic-quotient alternatives,

$$
\boxed{c+12j\le4v-2R_0+40<32V^{3/4}-332.}
\tag{3}
$$

Here $j$ belongs to this reserve-186 system; it is not identified with the reserve-36 superabundance in (1).

Consequently, for every fixed $\varepsilon>0$, the sector $c\ge\varepsilon V$ is uniformly Hodge bounded. Outside the stated bounded alternatives, (3) gives

$$
V<\max\{20^4,(32/\varepsilon)^4\}.
\tag{4}
$$

Thus a sequence escaping every uniform Hodge bound must have $V\to\infty$ and $c/V\to0$ on its actual minimum selectors. This is a new bounded sector for every fixed positive ratio. It leaves the absolute size of $c$ uncontrolled.

## The canonical subfield now comes from the selected source system

The [source-field integration](jet-surface-canonical-field.md) and its [adjoint proof](jet-adjoint-section-field.md) give more than a numerical genus estimate. For the complete high-jet space $U$ and its actual base ideal $\mathfrak b$, let

$$
A=H^0(X,H\otimes\mathcal J(\mathfrak b)).
$$

The residue sequence gives the complete canonical system of a general resolved pencil member from $A$, and $U\subseteq A$. Thus the resulting global field satisfies

$$
\boxed{K_{\rm jet}\subseteq R:=\mathbf C(a/a_0:a\in A)\subseteq\mathbf C(X),
\qquad [\mathbf C(X):R]\le9.}
\tag{5}
$$

The index divides $[\mathbf C(X):K_{\rm jet}]$. In degrees at least five the generic canonical image is geometrically ruled, so a projective model of $R$ is uniruled; the inherited finite-fundamental-group reduction then makes the target rationally connected. The complementary infinite-fundamental-group source sector is already bounded.

Degree one remains possible. Degree two, three, and four retain their stated image and descent conditions. Therefore (5) does not produce a bounded-degree RC field for every source. It does, however, identify an actual bounded-degree canonical subfield constructed from the minimum system itself. It is distinct from the arbitrary cubic canonical-orbit pencil of the previous batch.

The adjoint loss is controlled against the two fewer jet layers:

$$
0\le h^0(X,H\otimes I_Q^{m-2})-\dim A\le Nm^2.
$$

This is a bound for lost global sections. It is not a bound for the length of a conductor or an ideal supported on a curve.

## The residual cone and direct Hodge scale

The inherited very-low-Chern-ratio theorem says that $c\le V/8$ and $V\ge730$ force

$$
T^1_{R(X,H)}(-k)=0\qquad(k\ge1).
$$

Equation (3) therefore places every remaining source with $V\ge256^4$ in this full negative-tangent-vanishing regime. This includes the full cone and its ample-model singularities. Universal production of a nonzero negative cone tangent cannot simply be assumed in the remaining branch. Degree-zero Artin deformation and an actual intersection with another tensor component are different questions.

There is also a direct, though still volume-dependent, Hodge consequence in the ample sector. The published very-ample inequality $c_3(X)\ge-6c_2(X)A$, applied to $A=10H$, gives

$$
h^{2,1}(X)-h^{1,1}(X)\le30c.
\tag{6}
$$

The fixed very-ample multiple and inequality are stated in [Kanazawa, arXiv:2609.17513v2, Introduction and Theorem 5.3](https://arxiv.org/html/2609.17513v2). Combining (3) with (6) makes this Hodge-number difference $O(V^{3/4})$. In Picard rank one it gives $h^{2,1}\le1+960V^{3/4}$ in the remaining high-volume branch. This does not control arbitrary Picard number, and it supplies no absolute bound even in rank one.

For a free minimum, write the Artin reduction's Hilbert vector as $(1,a,b,a,1)$. Its exact identity is

$$
a=r-4,\qquad b=4a+22-c/2.
$$

Thus the new ratio constraint drives $b/a\to4$ along any hypothetical unbounded sequence. It does not trigger the earlier high-Chern normality condition. The surviving normal endpoint and its actual graded lift remain geometric problems.

## A reducible actual inverse quartic gives a Hodge bound

[The apolar theorem](apolar-selector-geometry.md) closes a new sector without requiring volume boundedness in every case. Its hypotheses are Picard rank one, the actual minimum $H$, and a degree-one-generated Artinian reduction by four regular linear parameters. These imply that the full ring is generated in degree one and that $H$ is very ample on the smooth source. Mere normality of the first image does not replace this standard-generation hypothesis.

Let $F$ be the concise inverse quartic of this actual reduction. If $F$ is reducible, the theorem gives

$$
\boxed{h^{1,1}+h^{2,1}\le42,
\quad V<120^4,
\quad\text{or}\quad54\le c\le90.}
\tag{6a}
$$

The whole stated sector is uniformly Hodge bounded. In the last alternative, $h^{1,1}+h^{2,1}\le271$ directly, without a proved volume bound.

The linear-algebra mechanism treats overlapping factors. For a concise reducible quartic in $a\ge70$ variables with second catalecticant rank $b\le4a+22$, either $b\le3a-2$, or it is a product of two quadrics with one factor of rank four and $4a-23\le b\le4a-5$. The first case forces the positive source ratio $c\ge2V/5+48$, now bounded by (2). The second gives $54\le c\le90$ through the actual Hilbert-vector identity. Very ampleness then permits the stronger direct estimate $h^{2,1}\le3c$.

A separately chosen reducible quartic with the same Hilbert vector is not enough. The remaining source problem includes irreducible inverse quartics and nonstandard Artinian reductions.

## An Artinian change has an exact lifting obstruction

[The graded-family theorem](graded-endpoint-production.md) supplies an actual projective framework for that distinction. Fix the free module over $S=\mathbf C[x_0,x_1,x_2,x_3]$ with shifts $(1,a,b,a,1)$. Its finite-dimensional space of full unital graded multiplication tables, subject to associativity, produces flat projective families finite flat over $\mathbf P^3$. On the Artinian Gorenstein locus, the relative dualizing sheaf is trivial and the structure-sheaf cohomology is $(1,0,0,1)$. Smooth fibres are strict Calabi–Yau threefolds.

For an actual lift $R$ and $J=S_+R$, the exact first-order obstruction is

$$
\delta:T^1(A/\mathbf C,A)_0\longrightarrow T^2(R/S,J)_0.
\tag{6b}
$$

An Artinian change lifts through that $R$ exactly when its class lies in $\ker\delta$. If $\delta$ vanishes identically at the smooth source, reduction of the framed multiplication space is smooth there, and actual nearby Artinian families lift étale locally to smooth projective Calabi–Yau families. No such vanishing is proved universally, and no actual intersection with the bounded reducible-quartic sector is produced.

There is a further restriction on that particular target. The apolar lemma already excludes every reducible concise quartic in a fixed Hilbert stratum with $a\ge70$, $b>3a-2$, and $c=8a-2b+44>90$. Standard Picard-one sources escaping the established Hodge bounds eventually satisfy all three conditions: volume growth and the Chern-ratio bound give the first two, while the direct Hodge bound forces $c>90$. In these strata, a fixed-Hilbert-vector degree-zero Artinian family cannot reach a reducible quartic even before the lifting obstruction is considered. Other endpoints or an operation changing this fixed graded data remain separate possibilities.

The actual first parameter jets give concrete mixed associativity tests $[\nu,\kappa_i]=0$ in $HH^3(A,A)_{-1}$. These are jets of the Artinian fibre over its four parameters, not negative deformations of the full cone. Thus the negative-cone vanishing above does not remove this degree-zero route.

The four-plane parameter locus on a fixed embedded source is the affine complement of its Cayley–Chow divisor. Compactness arguments in that locus therefore meet its base-point boundary. The automatic lift $S\otimes A$ is a nonreduced thickening, and its scalar rescaling family is isotrivial away from that fibre. Neither supplies the desired new source endpoint.

## Relative canonical recovery restores the old class

[The recovery theorem](crepant-volume-recovery.md) proves an exact statement for every connected rational pencil with integral movable trace $D$ on a smooth Calabi–Yau source. On a smooth graph, write $K_W=E$ using the source volume form and let $F$ be a fibre. Then

$$
K_{W/\mathbf P^1}=E+2F,
\qquad \Omega^n|2nF|\subseteq|nK_{W/\mathbf P^1}|.
$$

The fixed part of the complete relative pluricanonical system is at most $nE$, and $E$ is source-exceptional. Its moving source trace is therefore exactly

$$
\boxed{2nD.}
\tag{7}
$$

For the selected minimum pencil this is $2nH$. In the recorded birational $|5K_{\rm rel}|$ construction, the image degree is at most $750v$, while its actual source hyperplane trace is $10H$ with volume $1000V$. Saturating the rank-one relative algebra on the source precisely restores the discarded exceptional valuation conditions; its reflexive hull is $\mathcal O_X(2nH)$.

The current sharper estimate $v<8V^{3/4}$ also gives the explicit conditional comparison

$$
\frac{\operatorname{vol}(10H)}{\deg(\text{relative canonical image})}
\ge\frac{4V}{3v}>\frac16V^{1/4}.
\tag{8}
$$

Thus this inflation would diverge along a hypothetical unbounded minimum sequence. No such unbounded sequence is constructed here. Formula (7), which needs no unbounded-sequence assumption, already rules out direct recovery of a smaller integral trace by this operation.

The companion construction in the same note realizes the critical $V^{3/4}$ scale using actual generated pencils on point blowups. Its point-exceptional surfaces survive on the relative canonical model; fixed boundary denominator two and Cartier canonical class do not make the relevant adjoint wall uniform. This is an actual construction for each eligible source, not an assertion that eligible source volumes are unbounded. The exact formulas explain this construction's recovery cost. Without an actual unbounded minimum-source family, they do not refute an additional universal reverse estimate with exponent below $4/3$; such an estimate could itself prove boundedness.

## The small jet ring is not a new Calabi–Yau source ring

For the actual moving divisor $M$ of the full jet system, [normal-selector-feedback.md](normal-selector-feedback.md#why-normalizing-the-jet-image-does-not-lower-the-source-minimum) proves

$$
S=\bigoplus_{k\ge0}H^0(W,kM)\subsetneq R(X,H).
$$

Both rings are normal and have the same graded fraction field, but their cubic section-growth coefficients are $M^3$ and $V$. The larger source ring is therefore not integral or finite over $S$. A further finite normalization cannot restore it.

The projective model of $S$ necessarily retains a prime divisor exceptional over $X$. The canonical divisor defined by the source volume form is effective and nonzero there, so this normalized jet image is not a $K$-trivial source replacement. Its final projection to $\mathbf P^3$ has nonzero, hence big, extraction-image support on that target.

A nonbig-support repair of this same field must involve a genuinely contracted source prime. Atomicity forces its full-system image to be a curve spanning at least $\mathbf P^{\dim U-2}$. This is a necessary condition, not a construction of the prime or of a successful repair.

## All extraction support is controlled quantitatively

[The full high-jet extraction calculation](high-jet-extraction.md) retains old base curves and every further residual-base valuation. With the original nef comparison $Q=a^*H-(m-2)\sum E_i$, it constructs an integral effective exceptional $C=Q-M$ satisfying

$$
K_W^\Omega\le2C,\qquad T=CM^2\le Q^3-M^3.
$$

For the final map to $\mathbf P^3$ of degree $e=M^3$, it proves

$$
\deg E_{\rm red}\le T,\qquad
e\deg\Gamma^-\le2T,\qquad
\deg(\text{reduced branch}\cup E_{\rm red})\le4Q^3\le40V^{3/4}.
\tag{9}
$$

These estimates control the whole support, not only the first exceptional planes. They do not turn a nonzero divisor on $\mathbf P^3$ into a nonbig divisor, prove canonicality of the original-source normalization, or bound the degree absolutely.

## Making the blowup projection finite gives an actual bad family

[The point-and-section family](jet-map-family-production.md) addresses the ample-minimum branch, including Picard rank one. On the selected point blowup, put

$$
A=6144\left(a^*H-(m-5)\sum E_i\right).
$$

This is very ample, and general quadruples of its sections produce finite maps to $\mathbf P^3$ of degree less than $19\cdot6144^3V^{3/4}$. The points and sections vary in a genuine nonempty open family.

Every member is intrinsically unfavorable for the current extraction route: its extraction dimension is three, its normal closure is of general type, and the normal-closure normalization over the original source is noncanonical. Finiteness makes every source prime visible as a target divisor, while each exceptional plane also maps to a divisor. The latter's full pullback pushes to a big divisor on $X$ supported in the mixed-sheet locus.

[The branch calculation](jet-projection-branch-defect.md) strengthens this generically to non-log-canonicity. If $q=6144$, $k=m-5$, and the reduced target branch has degree $d$, then

$$
d=4e+2N(qk)^2,\qquad
\operatorname{mult}_{p_i}B_X=qk(d-8)+4\ge22.
$$

The normalization has log discrepancy at most $-8$ over each selected point. The intrinsic unfavorable-family conclusion does not require the simple-branch assumption used for this explicit certificate.

This does not exclude the original six-section or full-kernel maps, whose graph can have useful nonfinite geometry. It excludes this particular regularization by an ample free multiple and general finite projection.

## A cube-one reset and the certificate exponent

[The iteration obstruction](iterated-degree-production.md) produces, from any free nef-big $H$ on a smooth $K$-trivial threefold, an actual point blowup with a nef-big divisor $L$ such that

$$
L^3=1,\qquad
h^0(Y,kL)=\binom{k+2}{2}\quad(1\le k\le H^3+1).
$$

Every one of these systems has surface image. Growing multiples of a fixed free source polarization make the failure of a uniform generically finite multiple unconditional; they do not provide an unbounded minimum or an unbounded Hodge family.

The same note proves the exact limitation for the specified weighted, convex, and clustered positivity certificates:

$$
(D+c/2)D^{1/3}\ge3\cdot2^{1/3}(V-D).
$$

With the new Chern feedback, their comparison cube remains $\Omega(V^{3/4})$. This is a limitation of that certificate class, not a lower bound for the actual degree of every rational map and not a prohibition on a new geometric construction.

## Point packing has no logarithmic discriminant charge

[The local Chern calculation](local-positivity-feedback.md) constructs an actual semiample adjoint on a point blowup. If $Q_t=a^*H-tE$ is nef and big with integral $t\ge2$, then

$$
A=K_Y+Q_t=a^*H-(t-2)E
$$

is semiample, but its source trace is $H$, and restoring the source adds exactly $N(t-2)^3$ to its cube.

The bundle calculation is exact:

$$
\Omega_Y^1(\log E)\simeq a^*\Omega_X^1(E),\qquad
6c_2\bigl(\Omega_Y^1(\log E)\bigr)-2c_1\bigl(\Omega_Y^1(\log E)\bigr)^2
=6a^*c_2(X).
$$

Its pairing with $Q_t$ is $6c$, independent of point number and weight. The raw logarithmic second Chern pairing is $c-3Nt$ and can be negative on actual nef packings; $K_Y+E$ is not nef. Higher-Chern point terms require vector-bundle positivity or differential jet generation not supplied by the scalar Seshadri bound.

## Direct canonical boundary charge is controlled

[The boundary theorem](non-toroidal-charge-control.md), with its [vanishing-cycle proof](canonical-vanishing-charge.md), applies to every normal canonical central fibre in a smooth four-dimensional total CY3 degeneration. It allows arbitrary singular curves and enhancement points. If $h=h^{2,1}$ and $v_k$ denotes the dimension of degree-$k$ vanishing cohomology, then

$$
\boxed{\kappa_{\rm BCOV}=\frac{v_2+v_3}{6}-\alpha^{1,2}\ge-\frac{2h}{3}.}
\tag{10}
$$

The generic transverse Du Val monodromy has no eigenvalue one. This makes the eigenvalue-one perverse summand point-supported and identifies the degree-two correction without a separate uncontrolled singular-curve term.

In the existing compact-family estimate, $b$ unselected normal canonical fibres therefore contribute at most $4bh$ to the selected-node allowance. An actual comparison after local base change of degree $e_s$ replaces $b$ by $\sum_s1/e_s$. The whole vanishing inventory is bounded by the stated global Hodge-degree expression plus $6|S|h$.

This is direct control of an entire canonical boundary sector. The right side still contains unknown Hodge numbers and base complexity, with no absorption argument. Reducible dlt fibres and singular total spaces remain outside the theorem unless the specified canonical comparison is produced. Universal smooth SNC Kulikov replacement remains unavailable.

## The original pencil-base Hodge correction is sublinear

[The Hodge-trace refinement](jet-pencil-hodge-trace.md) constructs another actual pencil in the same minimum class $H$. It lowers the imposed order to $\ell=m-5$ and uses vanishing to realize ordinary leading jets, while retaining arbitrary old nonreduced base components. For its reduced base curve $D$ and normalized components $\widetilde D_j$,

$$
\sum_j g(\widetilde D_j)<25V^{3/4},\qquad
b_1(D)<50V^{3/4}.
\tag{11}
$$

The selected singularities have $\ell^2$ branches and normalization length $\ell^2(\ell-1)$. The useful gain is the corrected quantity $\delta-b+1=\ell^2(\ell-2)+1$, so possible disconnection under partial normalization is included.

For the scheme-theoretic graph $\mathcal G=\operatorname{Bl}_C X$, even when it is singular or nonnormal, the ordinary mixed Hodge structures satisfy

$$
0\longrightarrow H^k(X,\mathbf Q)
\longrightarrow H^k(\mathcal G,\mathbf Q)
\longrightarrow H^{k-2}(D,\mathbf Q)(-1)
\longrightarrow0.
\tag{12}
$$

Source trace splits off $H^k(X)$ and removes the original-base correction. This is actual control of a specified part of the graph cohomology. It does not bound finite covers of base components, Jacobians from arbitrary later resolution centres, or the conductor and intersection cohomology that survive source trace. No smooth-ample Lefschetz-pencil identity is applied to this arbitrary-base pencil.

## Numerical packing does not give metric compactness

[The metric analysis](normalized-positivity-hodge.md) separates symplectic packing from actual Ricci-flat geometry. The normalized class has cube one and very-general Seshadri constant at least $1/3$, but this supplies no controlled metric radius for the packed mass.

A standard maximally unipotent quintic degeneration is an actual counterexample to that implication: its hyperplane polarization is the minimum, normalized positivity holds at every point, and its normalized Ricci-flat diameter tends to infinity. Its Hodge numbers remain fixed. Thus the example does not exclude selecting a suitable deformation representative, or using extra high-volume geometry, to obtain metric control.

For the normalized metric the curvature energy is proportional to $c/V^{1/3}$, so the new source feedback gives only $O(V^{5/12})$, not a uniform energy bound. Even a uniform $L^2$ bound would not give the dimension-six scale-invariant $L^3$ bound or the diameter and conjugate-radius hypotheses used in the cited Betti theorem.

The note does prove a precise sufficient direct Hodge criterion: one geodesic ball of uniformly controlled radius carrying a fixed fraction of total volume, together with a uniform relative conjugate-radius lower bound, bounds total Betti number. Neither condition is produced by the current numerical packing.

## Fixed cubic projection data do not vary the lower field

[The cubic-field variation theorem](ample-branch-field-production.md), proved in [ample-branch-map-variation.md](ample-branch-map-variation.md), concerns rational targets. A generated line bundle $M$ with $M^3=3$ on a smooth nonuniruled threefold has exactly four sections. Consequently a connected family of cubic morphisms from a fixed smooth resolution of the source changes the target coordinates but preserves the embedded rational lower field. This does not cover families whose unresolved base centres move.

There is also a global obstruction to changing one coordinate while keeping the other two generic projection coordinates. If $K=\mathbf C(\mathbf P^3)\subset F=\mathbf C(X)$ has degree three and $k=\mathbf C(\mathbf P^2)$ comes from a general projection of that target, its generic curve has

$$
g=4+\frac12K_WM^2.
$$

Every cubic subfield of $F$ containing this $k$ is the original $K$. A genuinely different coordinate has degree at least

$$
\max\{4,3+\lceil K_WM^2/4\rceil\}.
$$

The zero-extraction genus-four case is half-canonical and still has no second cubic pencil. A special ruled presentation with genus four and a non-half-canonical trigonal pencil does give an actual distinct cubic rational subfield; genus two gives a quadratic one. These hypotheses are not produced by the general projection, and the new cubic field has no proved improvement in half-branch singularities.

## A full-image symmetry produces a new cubic quotient

[The explicit promotion theorem](new-frame-cubic-production.md) applies when the complete $|H|$ is free and birational. Choose independent sections $s_0,s_1$ with reduced zero divisors and no common prime, and complete them to a basis. The actual functions

$$
u=s_0/s_1,\qquad
J=\frac{27(1-u)^2}{(u+3)^3},\qquad
a_i=\frac{s_i}{s_0+3s_1}
$$

define a subfield $K_*\subset\mathbf C(X)$ whose index is exactly one or three. It is proper precisely when the specified order-three linear transformation preserves the full dualizing-image ideal of the double cover $z^2=s_0s_1$. Preserving that universal quadric alone is insufficient.

When the test succeeds, the action regularizes on the finite flat double cover of the canonical ample model of $X$. Its quotient gives an actual finite cubic map from that model to an uniruled target, and the sources are uniformly Hodge bounded. For rationally connected target, including the finite-fundamental-group residual source class, the actual $H^3$ and smooth normal-closure volume are bounded as well. Canonicality of the upper normalization is not required. The infinite-fundamental-group sector contributes its existing Hodge bound, with no asserted bound for this particular polarization.

In the inherited atomic setting, the matrix family is exhaustive for regular $S_3$ promotions on this finite model after the permitted basis choices. High-jet section existence has not been shown to force full-ideal invariance. If the complementary codimension-one subsystem is already birational, it generates the whole source field and the test necessarily has index one.

## Ordinary cubic branch points force a geometric obstruction

[The point-production theorem](cubic-point-production.md) gives a new actual field-replacement criterion: a smooth ample prime divisor on a strict Calabi–Yau threefold that is a smooth double plane branched in degree at least eight produces a degree-two morphism to a rationally connected threefold. The proof uses the actual nearby divisor family to preserve canonical degree two; it does not infer the total degree from one possibly nonnormal special image. A normal ample divisor with rational singularities and the same surface field is also sufficient, because its canonical model is that smooth double plane.

For an actual non-Galois cubic RC subfield, assume its original-source double branch is smooth off a nonempty finite set of ordinary non-klt points, with smooth projectivized tangent curves. On their point blowup define

$$
A=\pi^*N-\sum_i\bigl(\lfloor m_i/2\rfloor-2\bigr)E_i.
$$

Under this nonempty ordinary-point hypothesis, the theorem proves that $A$ cannot be ample, without a Picard-number assumption. If $A$ is nef and big and one multiplicity is even and at least eight, an $S_3$ orbit supplies a represented source divisor birational to the tangent double plane and forces the lowest allowed anti-invariant jet. An ample normal source divisor with rational singularities would trigger the quadratic replacement. Thus a Picard-one source with minimum RC degree three must retain a nonnormal or nonrational singularity on that produced divisor.

For a single point and ample $N$, the nonampleness forces $\varepsilon(N;p)\le\lfloor m/2\rfloor-2$, with approximating low-ratio curves contained in the branch. It does not give their genus or a quotient from them.

The same note proves that for semiample $N$, the fixed-cover global canonical-extension certificate holds exactly when the original double normalization is already canonical. Forced vanishing of all branch sections therefore cannot repair a fixed noncanonical ample-branch cover. These ordinary-point results do not cover arbitrary nonordinary defects or prove a universal cubic canonicalization.

## Remaining direction

The new positive step is source feedback: every fixed positive Chern ratio is bounded, and the actual minimum system now supplies a bounded-degree canonical subfield with explicit uniruled sectors. The residual source has $c/V\to0$ if its minimum volume grows, and eventually has no negative full-cone tangent.

The missing step is still geometric. It could be an absolute bound for the surviving Chern pairing or direct Hodge dimension, a controlled canonical-image field in the remaining degree range, successful full-image cubic symmetry, an operation at the required contracted source prime, or a degree-zero deformation to a suitable endpoint available in its actual Hilbert stratum. The recovery, normalization, finite-projection, and cube-reset operations analyzed above do not provide that step.

The independent canonical-boundary charge, metric, logarithmic-Chern, tangent-stability, cubic-point-defect, and graded-lifting investigations retain their stated hypotheses. They are not silently promoted to an absolute source bound. The original uniform Hodge-bound proposition remains unresolved and active.
