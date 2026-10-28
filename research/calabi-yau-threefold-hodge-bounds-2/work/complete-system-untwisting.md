# The degree cost of complete-system untwisting

Date: 2026-10-28. Status: new quantitative obstruction for an actual candidate lower field, with proofs below, pending separate mathematical review. Improving a section's contact at a source centre can increase the degree of the resulting map on an existing generic curve. The exact pole formula below tests that proposed field change. The accompanying canonical-ideal calculation treats arbitrary curve and point centres and explains why their orders do not themselves give a smaller integral source divisor. No new uniformly bounded Calabi–Yau sector or universal untwisting operation is proved.

## The actual quotient and candidate field

Let $X$ be a smooth projective threefold, let $P$ be an integral Cartier divisor, and choose nonzero sections

$$
q,s\in H^0(X,\mathcal O_X(P)).
$$

Write $P_q=\operatorname{div}(q)$ and $P_s=\operatorname{div}(s)$. They are actual effective divisors, both linearly equivalent to $P$.

Assume that an actual rational quotient has been resolved to a diagram

$$
W\xrightarrow{a}X,
\qquad g:W\longrightarrow T,
\tag{1}
$$

where $a$ is projective birational, $W$ is smooth projective, $T$ is a normal projective surface, and $g$ has smooth geometrically connected generic fibre $C$ over $K_0=\mathbf C(T)$. In particular, $K_0\subset F:=\mathbf C(X)$ is the actual base-field inclusion supplied by this diagram. Neither existence of such a quotient with a desired base nor horizontality of any chosen exceptional divisor is inferred from a branch valuation.

For a prime divisor $Q\subset W$ horizontal over $T$, put

$$
m_Q=\operatorname{mult}_Q(a^*P_q),
\qquad r_Q=\operatorname{mult}_Q(a^*P_s),
\qquad d_Q=[\mathbf C(Q):K_0].
\tag{2}
$$

The number $d_Q$ is finite because $Q$ and $T$ both have dimension two. It is a residue degree of this actual quotient, not the degree of an unrelated covering correspondence.

**Theorem.** If $f=s/q$ is nonconstant on $C$, then

$$
R=K_0(f)\subset F
$$

is an actual subfield of transcendence degree three and

$$
\boxed{
[F:R]=\deg(f|_C)
=\sum_{Q\text{ horizontal}}(m_Q-r_Q)_+\,d_Q.
}
\tag{3}
$$

Only the finitely many horizontal components of $a^*P_q$ can contribute. If $K_0$ has a smooth rationally connected projective model $T_0$, then $R$ has the rationally connected projective model $T_0\times\mathbf P^1$.

Suppose further that $(X,P_s)$ is log canonical. For any finite set of distinct $a$-exceptional horizontal primes $Q_i$, put

$$
A_i=A_X(Q_i),\qquad m_i=m_{Q_i},\qquad d_i=d_{Q_i},
\qquad
\delta=\sum_i(m_i-A_i)_+d_i.
\tag{4}
$$

Then

$$
\boxed{[F:R]\ge\delta.}
\tag{5}
$$

If $\delta>0$, nonconstancy on $C$ is automatic. Thus an existing degree-$e$ rationally connected lower field cannot be improved by this particular replacement whenever $\delta\ge e$.

### Proof of the degree formula

A horizontal prime $Q$ determines one closed point of the generic curve $C$, with residue field $\mathbf C(Q)$ and degree $d_Q$ over $K_0$. Its local ring on $C$ is the same discrete valuation ring as the local ring at the generic point of $Q$ on $W$: nonzero elements of $K_0$ have valuation zero there. Therefore

$$
\operatorname{ord}_{Q|_C}(f)=r_Q-m_Q.
\tag{6}
$$

Every closed point of $C$ is obtained from a horizontal prime in this way. The degree of the pole divisor of a nonconstant function on a smooth proper curve equals its map degree to $\mathbf P^1$. This proves (3), including its field-degree interpretation. Geometric connectedness makes $K_0$ the constant field of $C$.

Log canonicity gives

$$
r_i\le A_X(Q_i)=A_i
$$

simultaneously at every selected valuation. Substitution in (3) proves (5). If $f$ belonged to $K_0$, its valuation would be zero at every horizontal prime; this is impossible when some $m_i>A_i\ge r_i$. Hence $\delta>0$ also proves nonconstancy. $\square$

## What happens to a high-contact cubic pencil

The relevant section replacement starts with the denominator $q$ of the actual cubic canonical pencil and chooses another section $s$ of its complete source system. A general log-canonical member is available when $P$ is ample by [Kawamata, *On effective non-vanishing and base-point-freeness*, Proposition 4.2, arXiv:math/0003169v2](https://arxiv.org/pdf/math/0003169). The same input can be pulled back from a crepant ample model when $P$ descends as a Cartier divisor. It is not necessary to assume this existence theorem for (3); formula (3) applies to any actual replacement section, and (5) applies whenever the chosen member is log canonical.

For a smooth curve blowup, $A_i=2$. If its exceptional divisor is horizontal for the quotient (1), a common pole order $m_i\ge5$ already gives

$$
[F:R]\ge3d_i\ge3.
$$

This rules out a degree-two replacement. If $m_i\ge6$, the resulting degree is at least four, so it is strictly larger than the original cubic degree. For a blowup of a smooth point, $A_i=3$: the corresponding thresholds are $m_i\ge6$ and $m_i\ge7$. General nonordinary valuations are handled by their actual integer discrepancy $A_i$, and contributions from multiple horizontal centres add with their residue degrees $d_i$.

These assertions require the particular exceptional divisors to be horizontal over the actual surface quotient. Vertical centres contribute nothing to (3). The result neither constructs that quotient nor says that every replacement must use the denominator $q$.

The mechanism is the opposite of the proposed degree improvement. At a horizontal centre where the old numerator and denominator both vanished to order $m_i$, their common contact cancelled in the original ratio. A replacement with order $r_i<m_i$ removes that cancellation and introduces a pole of order $m_i-r_i$ on the generic curve. Better contact on the threefold is therefore not the same quantity as smaller field degree.

More precisely, let $b_i=\operatorname{ord}_{Q_i}|P|$ be the order of the complete system. A general section simultaneously has $r_i=b_i$ for any specified finite collection of valuations. Its contribution to (3) is exactly $(m_i-b_i)_+d_i$. Selecting a special replacement with higher order can reduce this pole cost, but that is an additional selection condition; the existence of a low-contact complete-system section does not supply it.

## The source class is not changed by a generic section

Suppose the original two-dimensional subsystem has no fixed prime divisor. Then neither does the complete system. A general replacement $s$ avoids each of the finitely many prime components of $P_q$, so

$$
\operatorname{div}_\infty(s/q)=P_q.
\tag{7}
$$

Its integral polar divisor still has class $P$ and the same volume. This is an equality on the original smooth source, independent of how the base ideal is resolved.

There is an especially rigid version in Picard rank one. Assume the numerical class of $P$ is the positive primitive integral generator and that $s/q$ is nonconstant. If $P_s$ and $P_q$ had a nonzero common prime divisor $E$, then the effective remainder $P-E$ would be numerically nonpositive. A nonzero effective divisor has positive intersection with the square of an ample divisor, so the remainder must vanish. Both sections would have the same effective divisor and their ratio would be constant, a contradiction. Thus every nonconstant replacement in this primitive system has polar class $P$.

This does not preclude using a different integral class or obtaining a divisorial common factor in a nonprimitive system. It identifies the exact class-preserving limitation of the proposed complete-system operation in the Picard-one minimum sector.

## The canonical extension ideal at arbitrary centres

Let $L/F$ be a connected quadratic extension, let $Z\to X$ be its normalization, and let $h:Y\to X$ be an equivariant smooth resolution of the finite cover. Write the reduced branch divisor as

$$
B\sim2N,
$$

where $N$ is the actual integral half-branch line bundle, including its torsion data. The cover is locally $z^2=b$, with $b$ a section of $2N$ and $\operatorname{div}(b)=B$.

Set $\mathcal J=\mathcal J(X,B/2)$. The exact anti-invariant canonical sheaf is

$$
\boxed{
(h_*\omega_Y)^-
=\omega_X\otimes\mathcal O_X(N)\otimes\mathcal J.
}
\tag{8}
$$

Here the superscript denotes the minus eigensheaf of the quadratic involution. This is a one-canonical-power statement for the anti-invariant summand, complementary to the invariant pluricanonical ideals of [branch-pluricanonical-ideal.md](branch-pluricanonical-ideal.md).

For completeness, choose a local source volume form $\Omega_X$. An anti-invariant rational top form has the shape $(\sigma/z)h^*\Omega_X$, where $\sigma$ is a rational section of $N$. If $v$ is a source divisorial valuation and $w$ an extension, put $a_v=A_X(v)$ and $b_v=v(B)$. Its order is

$$
\operatorname{ord}_w((\sigma/z)h^*\Omega_X)
=r\,v(\sigma)-\frac r2b_v+r a_v-1.
\tag{9}
$$

The ramification index is $r=2$ when $b_v$ is odd and $r=1$ when it is even. A residue extension can still be nontrivial in the latter case. Integrality in the even case and half-integrality in the odd case make nonnegativity of (9) equivalent to

$$
\boxed{
v(\sigma)+A_X(v)>\frac12v(B),
\quad\text{or equivalently}\quad
v(\sigma)\ge\left\lfloor\frac{v(B)}2\right\rfloor-A_X(v)+1.
}
\tag{10}
$$

This is precisely the multiplier-ideal condition and proves (8). The argument treats multiple, nonordinary, infinitely near, and point centres without a normal-crossing assumption on the branch.

Since $B$ is reduced, (10) imposes no vanishing at a prime divisor of $X$. Hence $\mathcal J$ is the unit ideal in codimension one and

$$
\boxed{(\mathcal O_X(N)\otimes\mathcal J)^{**}=\mathcal O_X(N).}
\tag{11}
$$

Thus removing the exceptional or point-centred canonical defect is not, by itself, subtraction of an integral divisor. A smaller class requires a common prime fixed divisor of an actual global section system or a different construction; (11) supplies neither.

In the reduced-zero tie of [parity-selector-descent.md](parity-selector-descent.md), one has $N\sim P$ and the two reduced divisors $P_q$ and $Z_0$ form the branch. At a common-contact valuation with

$$
v(P_q)=v(Z_0)=m,
$$

(10) requires order at least $m-A_X(v)+1$. If $m\ge2A_X(v)$, every log-canonical complete-system member, whose order is at most $A_X(v)$, fails this extension condition. Such an extra section exists on the source but cannot be used as a holomorphic anti-invariant canonical form on the existing smooth closure. At the critical noncanonical value $m=A_X(v)$, the required order is only one, so the same argument forces no positive gap.

The irregularity-zero issue is treated separately in [cubic-branch-obstruction-space.md](cubic-branch-obstruction-space.md#what-zero-irregularity-implies). In particular, isolated singularities of the original-source double normalization with ample half-branch class already force $q(L)=0$. That hypothesis therefore does not remove the point-centred extension problem in (10); its cohomological proof is not repeated here.

## The remaining field change

The actual candidate lower field in (3) is available only after the quotient (1) has been supplied. Its degree is governed by pole cancellation on that quotient. Equations (3)–(5) now give a quantitative selection test: an extra section must retain enough contact at horizontal centres if it is to lower the degree.

Changing a primitive generator of the original cubic extension does not change its lower field. Likewise, replacing the canonical generator by a source section that violates (10) does not produce a new holomorphic canonical orbit. The unique standard summand in [the cubic canonical representation](cubic-field-reduction.md#the-canonical-representation) remains the one attached to the given $S_3$ action. A new rationally connected lower field requires an additional construction.

The new obstruction is therefore concrete: complete-system contact improvement can preserve the source divisor class, leave the canonical extension ideal unsatisfied, and increase the degree of the proposed lower field. The note makes these three tests precise. It does not exclude all uses of extra sections, prove that the required surface quotient exists, or supply an untwisting operation for the remaining $q(L)=0$, noncanonical, finite-automorphism class.
