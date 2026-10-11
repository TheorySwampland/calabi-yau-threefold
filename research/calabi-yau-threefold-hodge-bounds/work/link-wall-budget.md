# Wall budget for a two-boundary K3 link

Date: 2026-10-12. Status: complete auxiliary derivation for the stated class of links. The [direct divisor budget](link-divisor-budget.md) additionally proves integral effectivity of the normal defect and the bounded-chain theorem; the [conic bound](link-conic-bound.md) provides a complementary route. These results do not resolve the unrestricted Calabi–Yau threefold boundedness problem.

## Statement

Let \(V\) be a smooth projective complex threefold, birational to a \(\mathbb P^1\)-bundle over a K3 surface, with disjoint smooth K3 divisors \(D_0,D_\infty\) satisfying

\[
K_V+D_0+D_\infty\sim0.
\]

The automatic faithful \(\mathbb C^*\)-action and fixed-locus formula are proved in [link-localization.md](link-localization.md). Choose the orientation in which the normal weight of \(D_0\) is \(+1\). Identify the two boundary K3 surfaces by the birational map induced by generic orbits; because smooth K3 surfaces are minimal, this map is an isomorphism. Denote the resulting common K3 surface by \(S\), and transport both normal classes to \(S\):

\[
N_0=N_{D_0/V},\qquad N_\infty=N_{D_\infty/V},\qquad E=-N_0-N_\infty.
\]

Let \(A\) be any integral ample divisor on \(S\), and put \(T=A\cdot E\). Write \(C_1,\ldots,C_k\) for the interior fixed curves, with genera \(g_j\), and let \(2p\) be the number of isolated fixed points. Then

\[
\boxed{\quad k+p\le T,\qquad
\sum_jg_j\le T+\frac{T^2}{2A^2}.\quad}
\]

In particular,

\[
\begin{aligned}
b_2(V)&\le23+T,&
b_3(V)&\le2T+\frac{T^2}{A^2},\\
h^{1,1}(V)&\le21+T,&
h^{2,1}(V)&\le T+\frac{T^2}{2A^2},\\
\rho(V)-\rho(S)-1&\le T.
\end{aligned}
\]

The proof gives an effective rational divisor representative of \(E\). It works directly with the quotient surfaces and does not require a factorization of \(V\) by projective threefold flops.

## Quotient surface

Fix an ample linearized line bundle on \(V\), and traverse the regular GIT chambers from the chamber next to \(D_0\) to the chamber next to \(D_\infty\). There are finitely many chambers and intervening critical values. For the standard construction and birational maps between adjacent quotients, see [Occhetta–Romano–Solá Conde–Wiśniewski, Section 2.2, Construction 2.10 and Proposition 2.12](https://link.springer.com/article/10.1007/s40879-022-00540-w). Only this general quotient construction is used; the later theorems in that paper imposing equalized actions or Picard number one are not used.

Let \(Q_r\) be a regular chamber quotient. Its stable locus lies in \(V\setminus(D_0\cup D_\infty)\), has finite stabilizers, and has no fixed point. On that locus, the two-form

\[
\sigma=\iota_v\Omega
\]

is invariant, horizontal, and nondegenerate in the two directions transverse to the orbit. Here \(\Omega\) is the invariant logarithmic volume form and \(v\) the infinitesimal generator. Thus \(\sigma\) descends to a symplectic form on the quotient orbifold.

A finite stabilizer is cyclic. Its action on a transverse two-dimensional slice is faithful and has determinant one: faithfulness follows from finite-order local linearization on the smooth threefold, and determinant one from invariance of \(\Omega\). Hence every quotient singularity is of type \(A_{m-1}\), for some stabilizer order \(m\). In particular, \(Q_r\) is \(\mathbb Q\)-factorial, and its minimal resolution carries a nowhere-zero holomorphic two-form.

Every \(Q_r\) is birational to the first quotient \(D_0\). Its minimal resolution is therefore a K3 surface. All these minimal resolutions are canonically identified with \(S\) by their common function field, since a birational map between smooth projective K3 surfaces is an isomorphism. Write

\[
\pi_r:S\longrightarrow Q_r.
\]

The first and last chamber quotients are the boundaries themselves. This also follows directly from the open attracting cells: the first stable locus is the punctured normal line bundle of \(D_0\), and the last is the punctured normal line bundle of \(D_\infty\).

## Orbit line

On a regular quotient orbifold, the orbit \(\mathbb C^*\)-bundle has an associated orbifold line bundle. Choose its convention so that the punctured total space of a line bundle with weight \(+1\) has that same line bundle as its associated line. A tensor power descends to a line bundle on \(Q_r\), because stabilizer orders are bounded. Its rational first Chern class pulls back to a well-defined class

\[
e_r\in\operatorname{NS}(S)_{\mathbb Q}.
\]

This is the rational Euler class of the orbit bundle, independent of the chosen tensor power. At the two ends,

\[
e_{\mathrm{start}}=N_0,\qquad e_{\mathrm{end}}=-N_\infty.
\]

The sign at the second end is due to its normal weight \(-1\).

Adjacent orbit line bundles agree away from the images of the fixed components on the intervening wall. Their difference can therefore be computed separately in neighborhoods of those components. The local models below are the quotients of their tangent representations. Analytic equivariant linearization at an isolated fixed point, and the equivariant normal model along a fixed curve, suffice to compute the divisor coefficients.

## Fixed curve contribution

An interior fixed curve has normal weights \(+1,-1\), as shown in [link-localization.md](link-localization.md). In local normal coordinates \(x,y\), the invariant coordinate is \(u=xy\). Both adjacent quotient surfaces are smooth near the image of the fixed curve. The image is the curve \(u=0\), so its inverse image on \(S\) is a smooth curve isomorphic to the fixed curve. We continue to denote it by \(C_j\).

On the negative side, an orbit representative is \((u,1)\); on the positive side it is \((1,u)\). On \(u\ne0\), the latter is obtained from the former by the action of \(u^{-1}\). With the orbit-line convention above, the transition changes by the divisor \(u=0\). Consequently the Euler-class jump across this fixed curve, in the chosen orientation, is

\[
\Delta e=[C_j].
\]

This statement is global along the curve: the local equation \(u\) has exactly the transition functions of its Cartier divisor.

## Isolated point contribution

At an isolated fixed point the three nonzero tangent weights sum to zero. Up to reversing all signs and permuting coordinates, write them as

\[
(a,b,-m),\qquad m=a+b,\qquad a,b>0.
\]

Faithfulness gives \(\gcd(a,b)=1\). In particular, there is no additional common stabilizer factor.

For these weights, the negative-side quotient is

\[
\mathbb A^2/\mu_m(a,b),
\]

which is the \(A_{m-1}\) surface singularity. The positive-side quotient is the coarse space of

\[
\operatorname{Tot}\bigl(\mathcal O_{\mathbb P(a,b)}(-m)\bigr).
\]

Its zero section \(B\) is a weighted exceptional curve with

\[
B^2=-\frac{m}{ab}.
\]

The orbit line on the negative-side affine quotient is rationally trivial, while on the positive side its restriction to \(B\) is \(\mathcal O_{\mathbb P(a,b)}(-1)\), of degree \(-1/(ab)\). It follows that the jump is

\[
\Delta e=\frac1m[B]
\]

on the partial resolution. Indeed, the difference is supported on \(B\), and intersection with \(B\) determines the coefficient:

\[
\frac{-1/(ab)}{-m/(ab)}=\frac1m.
\]

If the weights instead are \((-a,-b,+m)\), the same positive jump occurs. Before crossing, the orbit line on the weighted exceptional curve is \(\mathcal O(+1)\); after crossing, it is rationally trivial. The difference is again represented by \(B/m\) on the common resolution.

To express the jump on \(S\), let

\[
R_1,\ldots,R_{m-1}
\]

be the \(A_{m-1}\) chain on the minimal resolution, numbered so that the strict transform of \(B\) is \(R_a\). Reversing the numbering exchanges \(a,b\) and changes nothing below. If \(C\) is the positive Cartan matrix of type \(A_{m-1}\), then

\[
(C^{-1})_{ia}=\frac{\min(i,a)\bigl(m-\max(i,a)\bigr)}m.
\]

The pullback of the Euler-class jump is the effective rational cycle

\[
F_q=\sum_{i=1}^{m-1}
\frac{\min(i,a)\bigl(m-\max(i,a)\bigr)}{mab}\,R_i.
\]

For completeness, its intersection with \(R_i\) is zero for \(i\ne a\), while its intersection with \(R_a\) is \(-1/(ab)\). Its coefficient at \(R_a\) is \(1/m\). These are precisely the pullback conditions for \(B/m\).

Crucially, the sum of its coefficients is independent of the weights:

\[
\begin{aligned}
\sum_{i=1}^{m-1}
\frac{\min(i,a)\bigl(m-\max(i,a)\bigr)}{mab}
&=\frac1{ab}\sum_{i=1}^{m-1}(C^{-1})_{ia}\\
&=\frac1{ab}\,\frac{a(m-a)}2\\
&=\frac12.
\end{aligned}
\]

Thus every isolated fixed point contributes a positive cycle of total coefficient \(1/2\), even when its tangent weights are large.

## Telescope and estimate

Sum the jumps over all walls. Multiple fixed components at one critical value have disjoint local images in the wall quotient, so their contributions add. The common resolution identifies all summands as curves or rational cycles on \(S\). The endpoint formula yields

\[
\boxed{\quad
E=-N_0-N_\infty
\equiv\sum_{j=1}^k C_j+\sum_{q\ \mathrm{isolated}}F_q.
\quad}
\]

Here numerical equivalence suffices; the orbit-line construction also gives equality of rational divisor classes.

Since \(A\) is integral and ample, \(A\cdot R_i\ge1\) for every irreducible exceptional curve. Therefore

\[
A\cdot F_q\ge\frac12.
\]

Similarly, \(d_j:=A\cdot C_j\) is a positive integer. There are \(2p\) isolated points by Poincaré duality, so

\[
T=A\cdot E\ge\sum_jd_j+p\ge k+p.
\]

Adjunction on \(S\), followed by the Hodge index theorem, gives

\[
g_j=1+\frac{C_j^2}2\le1+\frac{d_j^2}{2A^2}.
\]

Consequently

\[
\sum_jg_j
\le k+\frac{\sum_jd_j^2}{2A^2}
\le T+\frac{T^2}{2A^2}.
\]

Substituting these inequalities in the exact Białynicki–Birula formulas from [link-localization.md](link-localization.md) proves the statement.

## Scope

For this class of smooth two-boundary K3 links, a fixed ample-degree bound on the total normal defect controls all the topological contributions of the link, including isolated fixed points. The result replaces the missing global threefold factorization by a calculation on the canonical K3 resolutions of its quotient surfaces.

For the smooth disjoint-K3 semistable chains containing a Bini–Favale end considered in this research unit, the global inputs are established in the [direct divisor-budget theorem](link-divisor-budget.md): normal defects add along the chain, and a polarization from the bounded final cap bounds their total degree. That theorem concludes boundedness of the smoothing Hodge pairs with arbitrary smooth internal links and arbitrarily many components. The [conic-bound theorem](link-conic-bound.md) supplies a complementary proof. The present note retains the quotient-wall calculation as an auxiliary derivation; its scope does not extend to arbitrary Calabi–Yau degenerations.
