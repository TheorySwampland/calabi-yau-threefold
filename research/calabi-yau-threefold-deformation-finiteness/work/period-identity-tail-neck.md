# The identity-tail curve cannot shrink at unbounded MUM content

Date: 2026-10-14. Status: a derived boundary-exclusion theorem for the [ten-puncture family](period-mum-content-counterfamily.md). It uses the previously established component compactness and conservation of outer Higgs energy. It does not exclude a realization on a smooth base, nor a degeneration pinching curves that cross the specified separating curve.

## Statement

Let \(\rho_n\) be the ten-puncture representation, and let \(\kappa\) be the simple separating curve enclosing its last four conifold generators. Thus

\[
\rho_n(\kappa)
=\tau_r\tau_s\tau_{r+s}\tau_{2r+s}=I,
\qquad r=f_1,\quad s=-3e_1+e_2.
\tag{1}
\]

Suppose \(U_j\) carries a polarized real weight-three VHS of Hodge numbers \((1,1,1,1)\) with marked monodromy \(\rho_{n_j}\), where \(n_j\to\infty\). Then the hyperbolic lengths of these specified curves cannot tend to zero:

\[
\boxed{n_j\longrightarrow\infty
\quad\Longrightarrow\quad
\ell_{U_j}(\kappa)\not\longrightarrow0.}
\tag{2}
\]

Equivalently, there are \(N<\infty\) and \(\varepsilon>0\) such that every such realization with \(n>N\) satisfies \(\ell_U(\kappa)\ge\varepsilon\). This equivalence follows by choosing, if no such pair existed, a realization with \(n>j\) and \(\ell_U(\kappa)<1/j\).

Further degeneration on both sides of \(\kappa\), arbitrary twists, and parameter-dependent changes of marking within either side are allowed. The result concerns the explicitly marked isotopy class: it does not give a lower bound for every separating curve with identity monodromy. No assertion is made here about sequences with bounded \(n\).

## Prefix congruence

Write \(L=\mathbf Z^4\) in the basis \((e_1,e_2,f_1,f_2)\), with the alternating form and positive transvections from the family note. The subgroup on the six-puncture side is

\[
\Gamma_n^-=
\langle\tau_{a_n},\tau_w,\tau_{b_n+w},\tau_{2b_n+w},\tau_d\rangle,
\tag{3}
\]

where \(a_n=e_1+ne_2\), \(b_n=e_1-ne_2\), \(w=e_2+3f_1\), and \(d=f_2\). The MUM generator belongs to this subgroup by the product relation. Its boundary generator has trivial image by (1).

The primitive vector

\[
c=e_1+3f_2
\tag{4}
\]

is fixed by the whole reduction of \(\Gamma_n^-\) modulo \(n\). Indeed, direct pairing gives

\[
\begin{array}{c|ccccc}
v&a_n&w&b_n+w&2b_n+w&d\\ \hline
\omega(v,c)&3n&0&-3n&-6n&0.
\end{array}
\tag{5}
\]

Since \((\tau_v-I)c=\omega(v,c)v\), every generator fixes \(c\) modulo \(n\). This calculation works over \(\mathbf Z/n\mathbf Z\), including composite \(n\).

There is consequently a stable flag

\[
0\subset\langle c\rangle\subset c^\perp\subset L/nL
\tag{6}
\]

whose first and last rank-one graded pieces have trivial action. The first coordinate of \(c\) is one and \(\omega(c,f_1)=1\), so this is a flag of free direct summands. The middle quotient \(c^\perp/\langle c\rangle\) is a free unimodular symplectic module of rank two. Its action, denoted \(M(g)\), has determinant one. Therefore

\[
\operatorname{tr}(g)\equiv2+\operatorname{tr}M(g)\pmod n.
\tag{7}
\]

For arbitrary \(g,h\in\Gamma_n^-\), Cayley--Hamilton on that rank-two quotient gives

\[
\begin{aligned}
\mathcal P(g,h)
&=(\operatorname{tr}g-2)(\operatorname{tr}h-2)
-\operatorname{tr}(gh)-\operatorname{tr}(gh^{-1})+4\\
&\in n\mathbf Z.
\end{aligned}
\tag{8}
\]

It also follows immediately from (6) that \(\det(g-I)\in n\mathbf Z\) for every prefix word. The stronger vanishing-lattice formula gives \(q(\Gamma_n^-)=36n^2\): the vectors in (3) generate the same lattice as \(a_n,b_n,w,d\), whose determinant is \(-6n\). The elementary flag calculation, rather than this stronger formula, is sufficient below.

On the four-puncture side, \(W=\langle r,s\rangle_{\mathbf R}\) is a nondegenerate symplectic plane, and every tail generator acts trivially on \(W^\perp\). Hence its subgroup \(\Gamma^+\) has real representation \(W\oplus\mathbf1^{\oplus2}\), and

\[
\mathcal P(g,h)=0\qquad(g,h\in\Gamma^+).
\tag{9}
\]

Both (8) and (9) hold for all subgroup words and are invariant under simultaneous conjugation. They do not hold for arbitrary words alternating between the two subgroups; indeed the full group has determinant divisor one.

## Component limit

Suppose, contrary to (2), that \(n_j\to\infty\) and \(\ell_{U_j}(\kappa)\to0\). Cut along this short curve. After taking a subsequence, compactness for the pointed pieces supplies a stable limit on each side, allowing further nodes. Equivalently, choose the stable degeneration with \(\kappa\) among its vanishing cycles. Curves crossing \(\kappa\) cannot simultaneously be vanishing cycles by the hyperbolic collar lemma.

Each punctured component of the normalization lies on one of the two sides. Its nearby fundamental-group elements therefore have monodromy in a conjugate of \(\Gamma_{n_j}^-\) or \(\Gamma^+\). Choices of generators, internal braids, and twists can depend on \(j\). Only subgroup membership up to conjugacy is needed, so (8) or (9) still applies.

By [independently normalized component compactness](period-component-energy.md#independently-normalized-component-limit), each component has a polarized real VHS limit after its own real symplectic normalization. Its limiting complex representation is semisimple. For each fixed pair of words \(g,h\) in its component generators, all traces in \(\mathcal P(g,h)\) converge and are bounded.

On a prefix component, \(\mathcal P(g,h)\) is an integer divisible by \(n_j\), so it is eventually zero. On a tail component it is already zero by (9). Every limiting component thus satisfies the exact identity

\[
(\chi(g)-2)(\chi(h)-2)
=\chi(gh)+\chi(gh^{-1})-4
\quad\text{for all }g,h.
\tag{10}
\]

The [character lemma](period-braid-congruence.md#exact-character-identity-forces-a-fixed-part) implies that each semisimple limiting representation has two or four fixed vectors. The [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma) then makes its outer Higgs arrow zero. This applies to every component, including components created by further degeneration and the component containing the MUM puncture. No fixed basis or limiting integral lattice is required.

## Energy contradiction

For the original ten-puncture variation, [the Hodge-profile calculation](period-new-parabolic.md#hodge-restriction) gives \(\deg E^{3,0}=1\). Alternatively, its irreducibility and unipotent peripheral monodromy already give the sufficient bound

\[
\int_{U_j}\mu_{3,0,j}=\deg E_j^{3,0}\ge1.
\tag{11}
\]

The [outer-energy conservation theorem](period-no-neck-energy.md#conservation-consequence) includes all newly formed necks, all original punctures, and arbitrary node twists. Since the outer arrow on every limiting component is zero, it gives

\[
\lim_j\int_{U_j}\mu_{3,0,j}
=\sum_v\int_{U_v}\mu_{3,0,v}=0,
\tag{12}
\]

contradicting (11). This proves (2).

## Limitation

The obstruction excludes every stable boundary stratum obtained by pinching the specified identity-tail curve and then degenerating either side further. An unbounded sequence of putative realizations must avoid those strata. It could still approach a degeneration whose vanishing cycles cross \(\kappa\), because the resulting component subgroups need not lie in either subgroup of (3) and (9).

The proof uses \(n_j\to\infty\) essentially: bounded multiples of \(n_j\) then become zero. For a fixed \(n\), the same reasoning does not force a fixed part on prefix components. The previously known impossibility of the retained six-puncture CY-type representation only applies once that particular component and its Hodge type are actually supplied; it does not automatically treat every further degeneration.

Finally, a degree-one period map onto the normalization of its image would not close this gap by itself. It identifies the base curve with that normalization, but it does not prove that the induced map from the curve's fundamental group into the arithmetic monodromy group is injective. The identity-tail kernel cannot be contradicted from degree one without an additional injectivity theorem for that period image.

## Crossing continuation

A [fixed crossing curve](period-crossing-building.md) has a dense constant component with a quasi-unipotent node. Its [Hodge obstruction](period-crossing-hodge-obstruction.md) excludes retaining that whole component, but not its further degeneration. A different [finite-node pattern](period-finite-node-energy-pattern.md) realizes inverse real finite nodes and the required energy totals. The [corrected signed-node calculation](period-actual-finite-cluster.md#hodge-exclusion) separates that real pattern from the actual integral order-ten leaf and excludes CY-type realization of the entire leaf; it does not exclude further stable degeneration.
