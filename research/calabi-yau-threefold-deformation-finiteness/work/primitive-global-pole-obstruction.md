# A global obstruction to the affine differential model

Date: 2026-10-14. Status: proved global restrictions on primitive section spaces, and a classification of algebraic solutions for the exact constant-coefficient model from [primitive-foliation-specialization.md](primitive-foliation-specialization.md). These statements exclude that model on a Calabi–Yau threefold even after a generically finite cover and a common rational gauge. They do not exclude a system with general rational coefficients or give a primitive-degree bound.

Subsequent result (2026-10-14): [primitive-global-operator.md](primitive-global-operator.md) controls the additional operator's target twist, and [finite-characteristic termination](primitive-characteristic-termination.md) bounds the primitive coprime-symbol branch without a variable-coefficient pole theorem. The exact-model exclusions below remain valid, but the pole gap described at the end is no longer an obstruction to that branch's degree bound.

## A prime hyperplane divisor

Let \(X\) be a smooth projective variety with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],\qquad H\text{ ample}.
\]

Every effective divisor \(D\in|H|\) is prime and reduced. Indeed, write \(D=\sum_i m_iD_i\), where the \(D_i\) are distinct prime divisors. Write \(D_i\equiv a_iH\). The integers \(a_i\) are positive because \(D_iH^{\dim X-1}>0\). Consequently

\[
1=\sum_i m_i a_i
\]

forces one component with both coefficients one.

Fix \(s_0\in H^0(X,H)\setminus\{0\}\), and put \(D_0=(s_0=0)\). Every nonconstant ratio \(f=s/s_0\), with \(s\in H^0(X,H)\), has polar divisor exactly \(D_0\), with order one. Its numerator has a distinct prime divisor: equality of the two divisors would make the ratio constant. In particular, the same section-ratio space cannot contain \(1,f,f^2\) for a nonconstant \(f\).

This gives a projectively invariant consequence. For any subspace \(V\subset H^0(X,H)\), the kernel of multiplication

\[
\operatorname{Sym}^2V\longrightarrow H^0(X,2H)
\]

contains no nonzero quadratic form of rank at most four. Rank one and rank two are excluded because the section ring is a domain. A rank-three relation can be written, using three independent sections, as

\[
s_1^2=s_0s_2.
\]

Its divisor equality \(2D_1=D_0+D_2\) forces all three prime divisors to coincide, contradicting independence. A rank-four relation can similarly be written using four independent sections as

\[
s_0s_1=s_2s_3.
\]

Equality of the sums of prime divisors forces a matching pair, again contradicting independence. These arguments allow torsion in the Picard group and use neither completeness of \(V\) nor \(K_X=0\).

The coefficient model of the preceding note already violates this condition:

\[
u_0=1,\qquad u_4=x,\qquad u_8=x^2/2,
\qquad u_4^2=2u_0u_8.
\tag{1}
\]

Thus its canonical truncations cannot be primitive ample section spaces. The rank-three equation persists under an arbitrary common rational rescaling and a projective change of basis. If a relation is first exhibited after a dominant cover, injectivity of pullback makes it a relation downstairs too.

## Algebraic solution classification

The following result excludes much more than the particular truncations in (1).

**Theorem.** Let \(F=\mathbf C(x,y,t)\), with its three coordinate derivations, extended uniquely to an algebraic closure. Fix integers \(m>k\ge1\). Every element \(u\) algebraic over \(F\) satisfying

\[
(\partial_x\partial_t-\partial_y^2)u=0,
\qquad
(\partial_x^m-\partial_t^k)u=0
\tag{2}
\]

belongs to \(\mathbf C[x,y,t]\). In particular, this holds for the previous model \((m,k)=(3,2)\).

**Proof.** Consider any irreducible polynomial \(h\in\mathbf C[x,y,t]\). At a generic smooth point of \(h=0\), use \(r=h\) as a normal coordinate and two tangent coordinates. After adjoining the necessary residue-field coefficients, an algebraic branch of \(u\) has a Puiseux expansion

\[
u=\sum_j a_j r^{j/e}.
\]

The coordinate derivations preserve exponent classes modulo \(\mathbf Z\): their coefficients in these local coordinates are regular and have integral normal expansions. If a nonintegral exponent class occurs, take its least exponent \(\lambda\); if the integral class has a pole, take its least exponent \(\lambda<0\). In either case, every falling factorial

\[
(\lambda)_a=\lambda(\lambda-1)\cdots(\lambda-a+1),\qquad a\ge1,
\]

is nonzero. Write \(a\ne0\) for the coefficient at this least exponent in the selected class. Other exponent classes cannot cancel its differential contributions.

Suppose first that \(h_x\) is nonzero modulo \(h\). In the second equation of (2), the term \(\partial_x^m u\) has unique lowest exponent \(\lambda-m\), with coefficient

\[
(\lambda)_m(h_x)^m a.
\]

The term \(\partial_t^k u\) has exponent at least \(\lambda-k>\lambda-m\), a contradiction. Thus \(h\mid h_x\). Degree in \(x\) implies \(h_x=0\) as a polynomial, so \(h\) is independent of \(x\) and \(\partial_x\) preserves its normal exponent.

If \(h_y\) were nonzero modulo \(h\), the first equation of (2) would now have unique lowest exponent \(\lambda-2\), from \(-\partial_y^2u\), with coefficient

\[
-(\lambda)_2(h_y)^2a.
\]

The mixed derivative \(\partial_x\partial_t\) lowers the exponent by at most one. Hence \(h_y=0\) as well. Since \(h\) is irreducible over \(\mathbf C\), it is a scalar multiple of \(t-c\).

At this divisor, \(\partial_x\) preserves exponents whereas \(-\partial_t^k u\) has unique lowest exponent \(\lambda-k\), with nonzero coefficient \(-(\lambda)_ka\). This final contradiction shows that every branch has only nonnegative integral exponents along every finite prime divisor.

Every conjugate of \(u\) satisfies (2), because embeddings of algebraic extensions commute with the uniquely extended derivations. Let \(Z\) be the normalization of \(\mathbf A^3\) in \(F(u)\). It is finite over \(\mathbf A^3\). The preceding branch analysis shows both that \(u\) has no pole on \(Z\) and that the finite morphism is unramified at every codimension-one point. More explicitly, adjoining a Puiseux series with integral exponents creates no ramification in the strict henselian normal parameter; the possible algebraic extension of the residue field is separable in characteristic zero.

Purity of the branch locus therefore makes \(Z\to\mathbf A^3\) finite étale; the precise criterion is [Stacks Project, Lemma 58.21.4](https://stacks.math.columbia.edu/tag/0BMB). The complex analytic space \(\mathbf C^3\) is simply connected, so a connected finite étale cover has degree one. Hence \(u\in F\), and the absence of finite poles makes \(u\) a polynomial. \(\square\)

The theorem does not assert a degree bound for these polynomials. Their degrees are unbounded. For example, coefficients of

\[
\exp\bigl(z^{2k}x+z^{m+k}y+z^{2m}t\bigr)
\]

satisfy (2). This is consistent with the infinite tangential rank of the local countermodel.

## Consequence for a Calabi–Yau section space

Let \(X\) be a smooth projective threefold with a birational linear system \(V\subset H^0(X,H)\). Let \(\pi:Y\dashrightarrow X\) be dominant and generically finite. Suppose \(x,y,t\in\mathbf C(Y)\) form a transcendence basis and, in one common rational trivialization of \(\pi^*H\), every pullback section satisfies the exact system (2).

The theorem puts every scalar representative in \(\mathbf C[x,y,t]\). Ratios of these representatives generate \(\pi^*\mathbf C(X)\), because the section map is birational. Thus

\[
\pi^*\mathbf C(X)\subset\mathbf C(x,y,t).
\tag{3}
\]

Both fields have transcendence degree three. Inclusion (3) gives a dominant generically finite rational map \(\mathbf P^3\dashrightarrow X\). In other words, \(X\) is unirational.

If \(K_X\simeq\mathcal O_X\), this is impossible. Resolve the rational map to obtain a dominant generically finite morphism \(W\to X\), where \(W\) is smooth and birational to \(\mathbf P^3\). Pullback of a nonzero holomorphic three-form on \(X\) is nonzero on \(W\), while birational invariance gives \(H^0(W,K_W)=H^0(\mathbf P^3,K_{\mathbf P^3})=0\).

Therefore the exact constant-coefficient system cannot annihilate a birational primitive section space on a Calabi–Yau threefold, even after any generically finite cover and any common rational gauge. Very ampleness in the [second-jet defect setting](primitive-second-jet-defect.md) supplies the required birationality. Primitivity is unnecessary for this stronger constant-coefficient obstruction; it was essential to the elementary quadratic obstruction above.

## A low-rank quadratic boundary

For orientation, the prohibition on rank at most four leaves a short unavoidable rank interval on the low-Chern ray. Put \(n=h^0(X,H)\), and assume \(c_2(X)H=12\). Then

\[
H^3=6(n-1),\qquad h^0(X,2H)=8n-6.
\]

The kernel \(I_2\) of quadratic multiplication consequently has dimension at least

\[
\binom{n+1}{2}-8n+6.
\]

Inside the vector space of all quadrics, of dimension \(T=\binom{n+1}{2}\), the cone of forms of rank at most \(r\) has dimension

\[
\frac{r(2n-r+1)}2.
\]

For \(r=9\), the sum of this dimension and the displayed lower bound for \(\dim I_2\) is \(T+n-30\). When \(n\ge31\), the projective dimension theorem therefore forces a nonzero quadric in \(I_2\) of rank at most nine. Its rank must lie between five and nine by the prime-divisor argument. Normal generation is not needed for this conclusion. For rank at most eight, the corresponding dimension sum is only \(T-22\), so the same lower-bound argument does not force an intersection.

This observation supplies global algebraic equations in a bounded rank interval, but does not presently connect them to the differential characteristic line.

## Remaining requirement

The affine example remains a valid obstruction to a deduction based only on orders, symbols, and characteristic multiplicities. Its precise global realizations have now been excluded by two independent mechanisms: prime hyperplane divisors rule out its low-rank quadratic relation, while algebraic solution classification excludes all birational section spaces satisfying the exact constant system.

The forced operators on a Calabi–Yau threefold have rationally varying coefficients. Those coefficients can have poles, and their local singular terms can cancel the Puiseux terms used above. The former absence of global twist and branch control has now been superseded: [the global operator construction](primitive-global-operator.md) produces an independent operator with target \(H^M\) up to torsion, with \(M\le1665\) or \(326\) for symbol twist one or two; [the characteristic-cover estimate](characteristic-cover-branch.md) puts its branch locus in a divisor whose coefficient relative to \(H\) is at most \(819400\) or \(63700\), respectively. These results require the stated everywhere-rank-nine hypotheses and do not themselves give the local coefficient normal form needed by the Puiseux proof, or control the singularity of the null foliation. For this pole argument, a reduction to the exact model or a replacement theorem for the actual variable coefficients is still required. No general tangential-rank or primitive-degree bound follows from the argument in this note. Separately, [finite-characteristic termination](primitive-characteristic-termination.md) now bounds the primitive coprime-symbol branch by a different mechanism, without those pole or foliation estimates.
