# Complete-intersection surface extension

Date: 2026-10-12. Status: a sharp numerical bound and a sharper, sharp bound for actual smooth extensions. The proof classifies the complete-intersection multidegrees that can occur for at least one smooth extension, and proves boundedness of all smooth strict Calabi–Yau threefolds admitting such a surface. It does not address threefolds without such an ample surface.

## Statement

Let \(S\subset\mathbf P^{c+2}\) be a smooth complete-intersection surface of multidegree \((d_1,\ldots,d_c)\), where \(d_i\ge2\), and put

\[
m=\sum_i(d_i-1)-3>0,\qquad P=\prod_i d_i.
\]

Suppose that \(S\) is a smooth ample divisor in a smooth strict Calabi–Yau threefold \(X\). There is an ample line bundle \(A\) on \(X\) satisfying

\[
\mathcal O_X(S)\simeq A^{\otimes m},\qquad
A|_S\simeq\mathcal O_S(1),\qquad
A^3=\frac Pm\le16.
\]

The bound \(16\) is attained. Moreover,

\[
A^3\in\{2,3,4,5,6,8,9,12,16\}.
\]

For comparison, the proposed numerical condition

\[
\frac Pm\in\mathbf Z_{>0},\qquad
\frac{P}{2m}\left[\sum_i d_i^2-(c+3)-m^2\right]\ge0
\]

already implies the sharp bound \(P/m\le32\). The value \(32\) occurs numerically only for seven quadrics, and is compatible with the Calabi–Yau Riemann–Roch congruence. That multidegree cannot have an actual smooth ample-divisor extension.

## Numerical bound

Write

\[
x_i=d_i-1\ge1,\quad s=\sum_i x_i=m+3,\quad
q=4s-6-\sum_{i<j}x_i x_j,\quad v=\frac{\prod_i(x_i+1)}{s-3}.
\]

Then the displayed second Chern intersection is \(b=vq\). Consequently its nonnegativity is exactly \(q\ge0\). We prove \(v\le32\) from this inequality alone, without needing either integrality or Riemann–Roch.

Put \(y_i=x_i-1\), \(T=\sum_i y_i\), and \(E=\sum_{i<j}y_i y_j\). The inequality is

\[
E+(c-5)T\le4c-6-\binom c2.
\]

For \(c\ge8\) its right side is negative and its left side is nonnegative. Thus \(c\le7\).

* If \(c=7\), then \(E+2T\le1\), so \(T=0\). All the degrees are \(2\), and \((m,v,b)=(4,32,32)\).
* If \(c=6\), then \(E+T\le3\). For \(T=0,1,2,3\), the largest possible values of \(v\) are respectively \(64/3,24,144/5,80/3\). Indeed, the maximizing distributions of the nonzero \(y_i\) are respectively empty, \((1)\), \((1,1)\), and \((3)\); when \(T=3\), the inequality forces \(E=0\). All four values are below \(32\).
* If \(c=5\), then \(E\le4\). At most three \(y_i\) are positive. Zero or one positive entry gives \(v=16\). Two positive entries \(a,b\) satisfy \(ab\le4\), and give

    \[
    v=16+\frac{8ab}{a+b+2}\le\frac{64}{3}.
    \]

    For the inequality, put \(z=\sqrt{ab}\le2\), use \(a+b\ge2z\), and note that \(4z^2/(z+1)\) increases with \(z>0\). Three positive entries must all be \(1\), giving \(v=108/5\). These values are again below \(32\).

For \(c\le4\), order the entries so that \(t=x_c=\max_i x_i\), and put

\[
u=\sum_{i<c}x_i=s-t,\qquad B=\prod_{i<c}(x_i+1).
\]

Since \(\sum_i x_i^2\le ts\), one has

\[
\sum_{i<j}x_i x_j\ge\frac{su}{2}.
\]

Together with \(q\ge0\), this gives \(u<8\), hence \(u\le7\). If \(c\ge3\) and \(u=7\), the pair sum \(e\) of the prefix entries is at least \(6\): merging positive entries decreases that pair sum, and the minimum for two positive entries of total \(7\) is \(1\cdot6\). Now

\[
0\le q=22-e-3t
\]

gives \(t\le5\). The previous lower bound on the full pair sum gives \(s\ge12\), so \(t=s-7\ge5\). All these inequalities are therefore equalities. Equality in \(\sum_i x_i^2\le ts\) forces every \(x_i=t=5\), contradicting \(s=12\). Thus \(u\le6\) when \(c\ge3\).

For \(u\ge4\),

\[
v=B\frac{t+1}{t+u-3}\le B.
\]

For \(c=3,4\), pad the prefix with zero entries to length three and apply the arithmetic–geometric mean inequality to \(x_i+1\); this gives \(B\le((u+3)/3)^3\le27\). For \(c=2\), one has \(B=u+1\le8\). If \(u\le3\), use \(t\ge4-u\), the fact that the displayed ratio decreases with \(t\), and \(x+1\le2^x\) for positive integers \(x\), to obtain

\[
v\le B(5-u)\le2^u(5-u)\le16.
\]

This last argument also covers \(c=1\). The bound \(32\) follows, with equality only for seven quadrics. At equality, \(2v+b=96\), so the Riemann–Roch congruence does not discard this numerical case.

The optional [arithmetic enumeration](ci-combinatorics.py) uses the proved bound \(u\le7\) and exact divisor conditions to enumerate the integral possibilities satisfying Riemann–Roch. It gives five infinite families and 27 remaining sorted tuples; no arbitrary degree cutoff is used. The proof of the bound above does not depend on running that program.

## Exact section ring

The [integral extension lemma](canonical-extension.md#integral-condition) applies because adjunction gives \(K_S\simeq\mathcal O_S(m)\). A smooth complete-intersection surface is simply connected, and the homotopy Lefschetz theorem for the smooth ample divisor \(S\subset X\) gives \(\pi_1(X)\simeq\pi_1(S)=0\). Thus both second integral cohomology groups are torsion-free. Also \(H^1(S,\mathcal O_S)=0\) and \(H^1(X,\mathcal O_X)=0\), so their Picard groups inject into integral cohomology.

The saturated restriction map therefore lifts \(c_1(\mathcal O_S(1))\) to an integral class on \(X\). Its rational class is \([S]/m\), so the Lefschetz \((1,1)\) theorem gives an ample line bundle \(A\) representing it. Injectivity of the two first Chern maps now gives the exact line-bundle identities

\[
A|_S\simeq\mathcal O_S(1),\qquad A^{\otimes m}\simeq\mathcal O_X(S).
\]

In particular, this step has no remaining torsion ambiguity.

For every integer \(k\),

\[
H^1(X,A^{\otimes k})=0.
\]

For \(k>0\), this is Kodaira vanishing with \(K_X\simeq\mathcal O_X\). For \(k<0\), it follows by Serre duality from \(H^2(X,A^{\otimes(-k)})=0\). For \(k=0\), it is the strict Calabi–Yau assumption.

Let \(\sigma\in H^0(X,A^{\otimes m})\) cut out \(S\), and define the section rings

\[
R_X=\bigoplus_{k\ge0}H^0(X,A^{\otimes k}),\qquad
R_S=\bigoplus_{k\ge0}H^0(S,\mathcal O_S(k)).
\]

The divisor exact sequence and the vanishing just proved give

\[
R_X/(\sigma)\simeq R_S,\qquad
H_{R_X}(t)=\frac{H_{R_S}(t)}{1-t^m}
=\frac{\prod_i(1-t^{d_i})}{(1-t)^{c+3}(1-t^m)}.
\]

Here the standard projective normality of a complete intersection identifies \(R_S\) with its homogeneous coordinate ring; equivalently, its Koszul resolution gives the displayed Hilbert series.

On the other hand, put \(v=A^3\) and \(b=c_2(X)\cdot A\). Riemann–Roch and Kodaira vanishing give, for every positive \(k\),

\[
h^0(X,A^{\otimes k})=\frac v6 k^3+\frac b{12}k.
\]

Consequently

\[
H_{R_X}(t)
=1+\frac v6\frac{t(1+4t+t^2)}{(1-t)^4}
+\frac b{12}\frac{t}{(1-t)^2}.
\]

This rational function has no pole away from \(t=1\). If \(m>1\), evaluate the possible poles of the previous expression at a primitive \(m\)-th root of unity. Some numerator factor must vanish there. Therefore

\[
\boxed{\text{If }m>1,\text{ then }m\mid d_j\text{ for at least one }j.}
\]

The stronger restriction comes from the entire section ring, not merely its leading Hilbert coefficient.

## Degree classification and sharp bound

If \(m=1\), then \(\sum_i(d_i-1)=4\). The partitions of \(4\) give precisely

\[
\mathcal C=\{(5),(2,4),(3,3),(2,2,3),(2,2,2,2)\}.
\]

Their products are \(5,8,9,12,16\).

If \(m>1\), choose \(d_j=km\) using the preceding divisibility. The definition of \(m\) becomes

\[
(k-1)m+\sum_{i\ne j}(d_i-1)=4.
\]

If \(k=1\), removing the degree \(m\) leaves one of the five lists in \(\mathcal C\). In particular,

\[
v=\frac Pm=\prod_{i\ne j}d_i
\le2^{\sum_{i\ne j}(d_i-1)}=16.
\]

If \(k\ge2\), then \((k-1)m\le4\), with \(m\ge2\). The complete small list is

| \(m\) | \(k\) | Remaining \(d_i-1\) | Full multidegree | \(v=P/m\) |
| --- | --- | --- | --- | --- |
| 2 | 2 | \((2)\) | \((3,4)\) | 6 |
| 2 | 2 | \((1,1)\) | \((2,2,4)\) | 8 |
| 2 | 3 | Empty | \((6)\) | 3 |
| 3 | 2 | \((1)\) | \((2,6)\) | 4 |
| 4 | 2 | Empty | \((8)\) | 2 |

The list \((2,2,4)\) already has an entry equal to \(m=2\), so it belongs to the previous family. Thus, up to reordering, the necessary multidegrees are exactly:

* A list in \(\mathcal C\), with \(m=1\).
* A list obtained by adjoining an arbitrary \(m\ge2\) to a list in \(\mathcal C\).
* One of \((6),(8),(3,4),(2,6)\), with the values of \(m\) in the table.

This proves the asserted bound and the nine possible volume values. It also bounds the codimension by \(5\) for an actual extension, although an individual degree can be arbitrarily large. For instance, the family \((5,m)\) always has \(v=5\).

Seven quadrics have \(m=4\), and no degree is divisible by \(4\); their numerical value \(32\) is therefore excluded. There is also an immediate coefficient contradiction: restriction would give \(h^0(X,A)=h^0(S,\mathcal O_S(1))=10\), whereas its numerical Riemann–Roch value would be \((2\cdot32+32)/12=8\).

## Realization

Every multidegree on the necessary list occurs for at least one smooth pair \((X,S)\).

For a list \(\mathbf a\in\mathcal C\), take a smooth complete-intersection Calabi–Yau threefold \(X\) of that multidegree in ordinary projective space, with hyperplane line bundle \(A\). A general member of \(|mA|\) is smooth. For \(m=1\), it is a complete intersection of type \(\mathbf a\) inside the hyperplane; for \(m\ge2\), it has type \((\mathbf a,m)\) in the original projective space. Adjunction and the Koszul resolution give \(K_X\simeq\mathcal O_X\) and the strict cohomology vanishings.

For the four extra types, take smooth bases and smooth branch divisors in the following cyclic covers. In the table, \(H\) is the hyperplane class of the base, \(A\) its pullback, and \(S\) is the reduced ramification divisor.

| Surface type | Base threefold \(Y\) | Cover order \(r\) | Cover line bundle \(L\) | Branch divisor in \(|rL|\) | \(S\sim mA\) | \(A^3\) |
| --- | --- | --- | --- | --- | --- | --- |
| \((6)\) | \(\mathbf P^3\) | 3 | \(2H\) | Sextic | \(2A\) | 3 |
| \((8)\) | \(\mathbf P^3\) | 2 | \(4H\) | Octic | \(4A\) | 2 |
| \((3,4)\) | Cubic threefold in \(\mathbf P^4\) | 2 | \(2H\) | Quartic section | \(2A\) | 6 |
| \((2,6)\) | Quadric threefold in \(\mathbf P^4\) | 2 | \(3H\) | Sextic section | \(3A\) | 4 |

The cover is smooth because the base and branch are smooth. The formula \(K_X=\pi^*(K_Y+(r-1)L)\) gives trivial canonical bundle in every row. The decomposition \(\pi_*\mathcal O_X=\bigoplus_{j=0}^{r-1}L^{-j}\), together with the vanishing of intermediate cohomology of hyperplane twists on these threefold complete intersections, gives \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). The reduced ramification divisor maps isomorphically to the branch surface and has class \(\pi^*L=mA\). The finite pullback \(A\) is ample.

For sharpness, take a smooth intersection of four quadrics in \(\mathbf P^7\). Its hyperplane class satisfies \(A^3=16\), and any general positive-degree hypersurface section provides an example. The integral restriction argument forces this same value for the line bundle extending \(\mathcal O_S(1)\). In fact \(\operatorname{Pic}(X)=\mathbf Z A\) by Lefschetz, so its smallest ample volume is also \(16\).

This is a classification of multidegrees that occur for some smooth pair. It does not assert that every smooth surface of an allowed multidegree has a smooth extension; for example, the lower-degree threefold naturally containing a given surface can be singular.

## Consequence and remaining gap

Every smooth strict Calabi–Yau threefold containing an ordinary projective complete-intersection surface as a smooth ample divisor has an ample line bundle of volume at most \(16\). The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) therefore proves boundedness, and finite smooth deformation types, for this entire subclass. The proof allows arbitrary Picard number initially; in this subclass Lefschetz also forces \(\pi_1(X)=0\).

The general research question remains open in this route. There is no argument that an arbitrary smooth strict Calabi–Yau threefold admits a smooth ample divisor which, with some projective embedding, is an ordinary complete-intersection surface. Taking high powers of an ample line bundle supplies smooth projective surfaces but does not give the complete-intersection Hilbert series used above. The exact rational-function cancellation is the additional mechanism responsible for the uniform bound here.

## Provenance

The numerical estimate, pole-cancellation argument, degree classification, and constructions above are explicit derivations for this exploration. The only general inputs are the integral Lefschetz argument already recorded in [Canonical extension](canonical-extension.md), standard adjunction and complete-intersection cohomology, Kodaira vanishing, Serre duality, Riemann–Roch, and the cyclic-cover canonical-bundle formula also used there. No further literature search or independent review was commissioned for this batch.
