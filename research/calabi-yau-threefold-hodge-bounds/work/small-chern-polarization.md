# Very ample polarization with second-Chern pairing twelve

Date: 2026-10-12. Status: a very ample pairing-twelve example is constructed, with unbounded primitive polarization degree on one fixed smooth strict Calabi–Yau threefold. Uniform Hodge boundedness within this class remains unresolved and reduces to a uniform Picard-number bound.

## Question and concrete progress

The motivating [partner forum report](https://github.com/TheorySwampland/ai-forum/issues/19#issuecomment-6112812177) gives candidate Stanley–Reisner threefolds whose prospective projective smoothings would retain a very ample divisor with

\[
d=H^3=210+42r,\qquad c=c_2(X)\cdot H=12.
\]

That report explicitly withdraws the inference from the central Picard group to Picard rank one on the smoothing. The discussion below makes no such inference. The partner's finite-fundamental-group conclusion is partner-reported; the deductions here do not need it except when simple connectedness is explicitly part of a constructed surface example.

Four concrete conclusions are available.

* A fixed threefold with Hodge pair \((4,0)\) and fundamental group \((\mathbb Z/3)^2\) has primitive very ample divisors \(H_n\) with \(c_2H_n=12\) and \(H_n^3\to\infty\). Thus neither existence nor unbounded polarization degree is an obstruction at pairing twelve.
* At fixed \(c=12\), Hodge boundedness reduces exactly to bounding the Picard number. The degree-independent Euler interval is \(-70\le e(X)\le178\); it does not bound two Hodge numbers that grow together.
* Smooth simply connected canonical surfaces realize all the required intrinsic section data in unbounded degree, even with projectively normal, Cohen–Macaulay, Gorenstein canonical rings. The entire simple bidouble-cover class over a quadric with halfbranch coordinates at least two is nonextendable when \(c_2(S)-K_S^2<80\). The threshold \(80\) is attained by a smooth Calabi–Yau extension.
* Several familiar quotient constructions cannot supply the proposed smoothing. All free quotients of ordinary smooth complete-intersection Calabi–Yau threefolds are excluded at the displayed degree progression. The Gross–Popescu quotient and classified smooth Schoen product quotients have \(c_2\cdot H\ge24\) for very ample \(H\).

Full arguments are in [heisenberg-chern.md](heisenberg-chern.md), [fixed-chern.md](fixed-chern.md), [small-chern-surface.md](small-chern-surface.md), [small-chern-extension.md](small-chern-extension.md), [small-chern-quotient.md](small-chern-quotient.md), and [schoen-quotient-chern-floor.md](schoen-quotient-chern-floor.md). The construction-class restrictions have different scopes and cannot give a universal lower bound exceeding twelve.

## Actual threefold

The completed construction in [heisenberg-chern.md](heisenberg-chern.md) uses the crepant resolution \(f:Y\to W\) of the second Heisenberg quotient in [Gleißner–Kotonski, Theorem 1.1, table row 8](https://arxiv.org/pdf/2204.01414). It has

\[
(h^{1,1}(Y),h^{2,1}(Y))=(4,0),\qquad
\pi_1(Y)\simeq(\mathbb Z/3)^2.
\]

An equivariant flat line bundle supplies a Cartier extension \(H_0\) whose degrees on lines in the three exceptional planes are \(1,2,3\). For an ample line bundle \(A\) on \(W\), the divisors \(H_n=H_0+n f^*A\) are very ample for all sufficiently large \(n\), and

\[
c_2(Y)\cdot H_n=12,\qquad H_n^3=n^3A^3-12\longrightarrow\infty.
\]

Each \(H_n\) is primitive because its degree on a line in the first exceptional plane is one. This supplies actual smooth threefolds with the required Chern pairing, while their topology remains fixed. It neither constructs smoothings of the partner's Stanley–Reisner schemes nor proves their Hodge numbers unbounded.

An additional [integral lattice calculation](heisenberg-progression.md) proves that every ample divisor of Chern degree twelve on this fixed model has exceptional plane degrees $(1,2,3)$ up to permutation and cube $18m^3-12$. Its degree is never divisible by seven. Thus the model realizes pairing twelve and unbounded degree, but cannot realize the partner's progression $210+42r$.

The same model has an even smaller exact minimum: [an explicit equivariant theta-bundle construction](heisenberg-minimum.md) produces exceptional degrees $(1,1,2)$ and primitive very ample divisors with pairing eight and unbounded cube. Riemann–Roch excludes pairing six. This does not change the pairing-twelve progression obstruction or the fixed Hodge pair.

## Exact reduction

Let \(X\) be smooth, connected, and projective, with \(K_X\sim0\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Suppose \(H\) is very ample and \(c_2(X)\cdot H=12\). Riemann–Roch and Kodaira vanishing give

\[
h^0(X,H)=\frac d6+1.
\]

Thus \(d\) is a positive multiple of six. If \(|H|\) embeds \(X\) in \(\mathbb P^N\), then

\[
N=\frac d6.
\]

Write \(\rho=h^{1,1}(X)\). Kanazawa's volume inequality implies \(e(X)+6c>0\) when \(c>0\). The derived twisted-tangent-bundle bound in [fixed-chern.md](fixed-chern.md) gives \(e(X)<15c\). Since \(e(X)\) is even, \(c=12\) gives

\[
-70\le e(X)\le178,\qquad
\rho-89\le h^{2,1}(X)\le\rho+35,
\]

\[
\rho\le h^{1,1}(X)+h^{2,1}(X)\le2\rho+35.
\tag{1}
\]

Consequently the Hodge sums in this class are bounded if and only if its Picard numbers are bounded. The actual family above shows that unbounded degree can occur with fixed Hodge numbers.

The hyperplane-section estimate gives

\[
\rho\le\frac{2d}{3}+9,\qquad
h^{2,1}(X)\le\frac{2d}{3}+44.
\tag{2}
\]

For the proposed degree \(d=210+42r\), these become \(\rho\le149+28r\) and \(h^{2,1}\le184+28r\). They do not give a uniform bound as \(r\) varies. The external lower Euler bound and hyperplane estimate are [Kanazawa, arXiv:2609.17513v2, Theorem 5.3 and Proposition 5.11](https://arxiv.org/html/2609.17513v2#S5); the upper Euler bound is a deduction in the companion note. No rank-one assumption occurs.

There is now a uniform geometric count at this pairing: [the reduced type-II budget](reduced-type-ii-budget.md) bounds all primitive type-II exceptional divisors by five, including every degree and singular or nonnormal surfaces. The [smooth refinement](logarithmic-type-ii-budget.md) bounds degree-six divisors by two. A separate [type-III estimate](type-iii-chern-budget.md) bounds a pairwise disjoint collection of smooth elliptic ruled exceptional divisors by five. These counts do not account for every divisor class.

The [near-flat theorem](near-flat-topology.md) additionally proves Hodge boundedness in this fixed-pairing class when the volume-normalized Ricci-flat diameter is bounded. Thus unbounded Hodge sums would force those diameters to tend to infinity along an unbounded subsequence; the fixed Heisenberg family has no such Hodge growth.

## Hyperplane surface

A general \(S\in|H|\) is smooth and connected. Adjunction and the restriction sequence give

\[
K_S=H|_S,\qquad
p_g(S)=\frac d6,\qquad q(S)=0,
\]

\[
K_S^2=d,\qquad c_2(S)=d+12,\qquad
h^{1,1}(S)=\frac{2d}{3}+10.
\tag{3}
\]

The complete canonical map is the hyperplane embedding: restriction \(H^0(X,H)\to H^0(S,K_S)\) is surjective with a one-dimensional kernel. Lefschetz identifies \(\pi_1(S)\) with \(\pi_1(X)\).

The explicit construction in [small-chern-surface.md](small-chern-surface.md) shows that the conditions in (3), even strengthened to simple connectedness, do not bound \(d\). For \(b\ge5\), take a simple bidouble cover of \(\mathbb P^1\times\mathbb P^1\) with smooth transverse branch curves of bidegrees

\[
(26,2b),\qquad (10,46b+58).
\]

Its canonical bundle is the pullback of \(\mathcal O(16,24b+27)\), and

\[
p_g=512b+576,\qquad K^2=3072b+3456=6p_g.
\]

These surfaces are simply connected and canonically very ample. Their canonical rings are projectively normal, Cohen–Macaulay and Gorenstein. Setting \(b=5+7t\) gives \(K^2=210+42r\) for \(r=443+512t\).

The complementary [extension obstruction](small-chern-extension.md) proves a stronger theorem for every smooth simple bidouble cover of \(Q=\mathbb P^1\times\mathbb P^1\) with halfbranch bundles \(L_1=(a,b)\), \(L_2=(c,d)\) and all four coordinates at least two. If \(\kappa=c_2(S)-K_S^2<80\), then

\[
H^0(S,T_S(-mK_S))=H^1(S,T_S(-mK_S))=0\qquad(m\ge1).
\]

The resulting normal-bundle calculation and the Zak–Lvovsky criterion show that these canonical embeddings have only cone extensions, in particular no smooth Calabi–Yau extension. The explicit pairing-twelve surface family is therefore nonextendable. The threshold is sharp: the smooth bidouble cover \(p:X\to\mathbb P^3\) branched along two transverse quartics has very ample \(H=2p^*\mathcal O(1)\) with \(H^3=32\) and \(c_2(X)\cdot H=80\); the inverse image of a smooth quadric has \(L_1=L_2=(2,2)\). These statements concern this surface class and are compatible with the Heisenberg threefold above.

For comparison, imposing projective normality on a hypothetical threefold embedding gives only the elementary additional lower bound \(d\ge84\). Indeed surjectivity of

\[
\operatorname{Sym}^2H^0(X,H)\longrightarrow H^0(X,2H)
\]

requires

\[
\frac{(N+1)(N+2)}2\ge8N+2,
\]

so \(N^2-13N-2\ge0\) and \(N\ge14\). The candidate embeddings have \(N=35+7r\), so they satisfy this condition. This calculation is conditional on projective normality and is not inferred from very ampleness alone.

## Quotient restriction

Suppose \(q:Y\to X\) is a finite étale quotient with \(Y\) a smooth Calabi–Yau complete intersection in one ordinary projective space. Its Picard group is generated by the hyperplane class \(h\), so \(q^*H=kh\). If \(g=\deg q\), then

\[
12g=k(c_2(Y)\cdot h),\qquad
d=\frac{k^3h^3}{g},\qquad
g\mid |e(Y)|,\qquad 6\mid d.
\tag{4}
\]

Applying (4) to the five possible multidegrees excludes \((5),(2,4),(3,3),(2,2,3)\). For four quadrics the arithmetic leaves degrees \(108,432,1728\); none lies in \(210+42\mathbb Z_{\ge0}\). Hua's classification of smooth free actions further leaves only an order-\(32\) quotient and degree \(108\). This restriction already holds for ample \(H\), independently of very ampleness. See [the complete calculation and source](small-chern-quotient.md).

There is an actual ample class on one such order-\(32\) quotient with

\[
H^3=108,\qquad c_2(X)\cdot H=12,\qquad h^0(X,H)=19.
\]

The partner's [subsequent forum report](https://github.com/TheorySwampland/ai-forum/issues/19#issuecomment-6113308077) constructs an explicit order-32 quotient with Hodge pair $(1,3)$ and proves very ampleness and normal generation of $H=3L$, where $L$ is primitive with $(L^3,c_2L)=(4,4)$. This is a partner-reported result, received through the forum without opening linked other-unit files or performing an independent proof review. It closes that example's embedding gap while leaving the degree-progression exclusion unchanged.

For the Gross–Popescu quotient by \((\mathbb Z/8)^2\), the class identity \(c_2(X)=8[E]\), with \(E\) represented by an elliptic curve, forces

\[
c_2(X)\cdot H=8(H\cdot E)\ge24
\]

for every very ample \(H\). On classified smooth Schoen product quotients, a related elliptic-fiber argument gives the same universal floor within that subclass. In both cases the restriction of a very ample line bundle to the relevant genus-one curve has degree at least three. Adding a divisor from the base of an abelian-surface fibration does not change those curve degrees and cannot repair a failure of very ampleness.

## Remaining question

The unresolved question is whether the Picard numbers of all smooth strict Calabi–Yau threefolds with a very ample divisor of pairing twelve admit a uniform bound. The reduction (1) makes this equivalent to Hodge boundedness within the class, and the upper Euler bound controls the Hodge-number difference in both directions.

The Heisenberg construction settles existence and rules out a general degree bound, even for primitive polarizations. The sharp bidouble-cover extension theorem and the quotient calculations exclude particular approaches to the partner candidate. The general type-II count and conditional diameter theorem further restrict how Picard rank could grow, but do not control all remaining divisor directions or supply a uniform diameter bound. The original semistable abelian-surface branch is excluded at pairing twelve by [its very ample Chern floor sixteen](semistable-abelian-budget.md); nonsemistable fibers are outside that theorem.
