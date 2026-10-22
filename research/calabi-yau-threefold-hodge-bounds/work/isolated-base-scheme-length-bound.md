# Isolated base-scheme length bound

Date: 2026-10-23. Status: a compact new consequence of the accepted moving-volume and discrepancy budgets, pending separate independent mathematical review. It bounds the entire zero-dimensional scheme at isolated base points, not merely the number of points. No conclusion is asserted for embedded points on a base curve.

## Result

Retain the nonfree high-Chern minimum-volume branch, with

$$
V=L^3\ge730,\qquad
j=\frac{c_2(X)L-2V}{4},\qquad
\beta=V-d,\qquad s=10-j-\beta.
$$

The final bounds in [primary-canonical-image-scroll-exclusion.md](primary-canonical-image-scroll-exclusion.md) give $1\le\beta\le5-j$ and, at $s=5$, discrepancy degree $t\le6$.

Let $I_x$ be the complete base ideal at an isolated base point $x$, let $e_x=e(I_x)$ be its Hilbert–Samuel multiplicity in the regular local threefold ring, and let $\ell_x=\operatorname{length}(\mathcal O_{X,x}/I_x)$. Then

$$
\boxed{\sum_x\ell_x\le\sum_x e_x\le4.}
\tag{1}
$$

If $\sum_xe_x=4$, the entire base locus is isolated, $\beta=4$, and $j\in\{0,1\}$. If also $j=1$, there is one base point, and in analytic local coordinates its ideal is exactly one of

$$
\boxed{
(s,y^2,yz,z^2)\quad\text{or}\quad(s,y^2,z^2).
}
\tag{2}
$$

Their lengths are three and four respectively. More generally, any isolated base point whose ideal is not a complete intersection is the unique point of the entire base locus and has the first ideal in (2), with $\beta=4$ and $j=0$ or $1$.

## Multiplicity on the normalized blowup

On the normalized blowup of the complete base ideal, write

$$
P=b^*L,\qquad M=P-F,\qquad
\beta=PMF+M^2F.
$$

These are the Cartier divisors and the effective exceptional base divisor used in [canonical-image-base-defect-bound.md](canonical-image-base-defect-bound.md#base-degree-on-the-normalized-blowup). Let $F_x$ be the part over an isolated point. The local excess-intersection identity is

$$
M^2F_x=e(I_x).
\tag{3}
$$

One way to identify this number is to choose three general local linear combinations of the complete-system generators. They form a parameter reduction of the primary ideal $I_x$; their intersection multiplicity is $e(I_x)$. On the blowup their strict transforms have no common point over $x$, since $M$ is free and its exceptional fibre has dimension two. The local excess contribution is $M^2F_x$; the terms containing $P$ vanish over the point. Equivalently, the normal Hilbert–Samuel polynomial has leading coefficient $F_x^3/6=M^2F_x/6$. Integral closure preserves that leading coefficient.

All remaining terms in the global identity are nonnegative. Consequently

$$
E_{\mathrm{iso}}:=\sum_xe_x\le\beta\le5-j.
\tag{4}
$$

In a regular Cohen–Macaulay local ring of dimension three, choose a parameter reduction $Q\subseteq I_x$. Multiplicity is unchanged by reduction, while the parameter sequence is regular. Therefore

$$
e(I_x)=e(Q)=\operatorname{length}(\mathcal O_{X,x}/Q)
\ge\operatorname{length}(\mathcal O_{X,x}/I_x).
\tag{5}
$$

Equality holds precisely when $I_x=Q$, that is, when $I_x$ is a parameter ideal. The residue field is infinite, so such reductions exist. Thus it remains to exclude $E_{\mathrm{iso}}=5$.

## The local canonical cluster

If $a_x=\operatorname{ord}_x I_x$, then $I_x\subseteq\mathfrak m_x^{a_x}$ and multiplicity monotonicity gives $e_x\ge a_x^3$. Equation (4) therefore forces $a_x=1$. A general section $D\in|L|$ is smooth at all the isolated points. Globally it is normal Du Val by [nef-big-conductor-normality.md](nef-big-conductor-normality.md).

At an isolated point, take its local defining equation as a regular parameter $s\in I_x$. After completion,

$$
\widehat{\mathcal O}_{X,x}\simeq\mathbf C[[s,y,z]],
\qquad I_x=(s,J),\qquad
J\subset\mathbf C[[y,z]]
$$

with $J$ primary. The complete canonical restriction has local base ideal $J$, because the ambient restriction is surjective. The associated graded ring for $(s,J)$ is the polynomial extension of that for $J$, so

$$
e(I_x)=e(J).
\tag{6}
$$

Resolve this two-dimensional base ideal by ordinary point blowups, including its infinitely near points, and denote the successive moving multiplicities by $m_i>0$. Orthogonality of the total-transform exceptional basis gives

$$
e(J)=\sum_i m_i^2.
\tag{7}
$$

This is also the local drop of the moving canonical square.

The discrepancy intersection has a parallel exact formula. On the smooth minimal canonical surface, write $|K|=|N|+Z$; on a full point resolution use total-transform exceptional classes $E_i^*$. Then

$$
M=\pi^*N-\sum_i m_iE_i^*,\qquad
K_{\mathrm{res}}-M=\pi^*Z+\sum_i(m_i+1)E_i^*.
$$

Hence the global fixed-canonical intersection is

$$
t=M(K_{\mathrm{res}}-M)
=NZ+\sum_i m_i(m_i+1).
\tag{8}
$$

The clusters over isolated ambient points are disjoint from the canonical fixed curves. Their contribution is therefore at least

$$
t_{\mathrm{iso}}=\sum_{\text{isolated clusters}}m_i(m_i+1),
\qquad t\ge t_{\mathrm{iso}}.
\tag{9}
$$

The value of $t$ agrees with the threefold discrepancy degree on a common resolution; further blowups have zero moving degree.

## Excluding total multiplicity five

If $E_{\mathrm{iso}}=5$, equation (4) forces $\beta=5$ and $j=0$, so $s=5$ and the accepted discrepancy bound is $t\le6$. But a sum of positive integral squares equal to five is either $4+1$ or five copies of one. In either case

$$
t_{\mathrm{iso}}
=\sum_i m_i^2+\sum_i m_i
\ge5+3=8,
$$

a contradiction. This proves (1).

If $E_{\mathrm{iso}}=4$, the residual volume budget is at most one. A nonzero canonical fixed part costs at least two, because $NZ$ is a positive even integer. Thus there is no canonical fixed curve and hence no ambient base curve, including no null base curve. The entire base is isolated. Its normalized-blowup contribution is exactly (3), so $\beta=4$ and $j\le1$.

For $j=1$, again $s=5$ and $t\le6$. The integral-square partitions of four are one multiplicity two or four multiplicities one. The latter gives $t_{\mathrm{iso}}=8$ and is impossible. Thus there is exactly one proper surface base point of multiplicity two, resolved by one blowup. There is no infinitely near point, since one would require an earlier proper point as well.

## The two local ideals

In this last case, the quadratic initial forms of $J$ have no common zero on the exceptional $\mathbf P^1$. Their span has dimension two or three.

If its dimension is three, Nakayama's lemma gives $J=(y,z)^2$. If it is two, choose two elements with these initial forms. The initial quadrics are a regular sequence, so their intersection length is four. The ideal they generate is contained in $J$, while $J$ has colength at least four unless its quadratic span has dimension three. Therefore these two elements generate $J$, its Hilbert function is $(1,2,1)$, and $(y,z)^3\subseteq J$. Higher terms can consequently be discarded. A base-point-free pencil of binary quadrics is equivalent, by linear source and target changes over $\mathbf C$, to the pencil spanned by $y^2,z^2$. This proves (2).

Finally, if an isolated ideal is not a complete intersection, inequality (5) is strict. Since $e_x\le4$, it has colength at most three. Order one gives embedding dimension at most two; an algebra of length at most two, or of embedding dimension one, has a parameter ideal in the ambient regular ring. Thus the only non-complete-intersection possibility has length three and embedding dimension two, hence square-zero maximal ideal. Its ambient ideal is $(s,(y,z)^2)$ and its multiplicity is four. The preceding total-multiplicity argument then makes it the unique point of the entire base locus, with $\beta=4$ and $j=0$ or $1$.

These are local restrictions on the remaining actual base scheme. They do not prove that this scheme is empty or bound the polarization volume.
