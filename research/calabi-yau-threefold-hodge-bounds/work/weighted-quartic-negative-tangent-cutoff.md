# The universal weighted quartic negative tangent cutoff

Date: 2026-10-27. Status: new synthesis of the accepted quartic constant theorem, actual quintic coefficient rank, local polynomial structure, and full-cone HN criterion; pending separate mathematical review. A curvewise rank-one span bound removes poles from the quartic normal coefficients when the section count is sufficiently large relative to the quartic count. The complementary range satisfies the established HN inequality. Together they eliminate every actual negative cone tangent of weight at most minus four, including the Francia-containing branch.

## Result

Use the actual nonfibred minimum-selector source

$$
R=P/I=\bigoplus_{n\ge0}H^0(X,nH),\qquad
V=H^3\ge730,\qquad
r=\dim R_1,\qquad c=c_2(X)H,\qquad
r=\frac{2V+c}{12}.
\tag{1}
$$

The minimal weighted presentation has generator weights at most four. Put

$$
W=\frac{R_4}{R_1R_3+R_2R_2},\qquad w=\dim W.
\tag{2}
$$

Then

$$
\boxed{T_R^1(-m)=0\qquad\text{for every integer }m\ge4.}
\tag{3}
$$

No freeness of \(|H|\), absence of Francia cycles, or Chern ceiling is imposed. The argument treats the full cone tangent space, including classes supported by singularities of the ample model. This is a vanishing theorem, not production of an extension or an absolute volume bound. The negative weights still requiring analysis are one, two and three.

## The actual quintic matrix

Write

$$
L=R_1,\qquad
M_5=\frac{R_5}{R_2R_3},\qquad
m_5=\dim M_5.
\tag{4}
$$

The accepted [quintic coefficient calculation](quintic-equation-weighted-source-recovery.md#the-quintic-coefficient-space) gives a surjection and a general two-dimensional space \(T\subset L\) with

$$
\mu:L\otimes W\twoheadrightarrow M_5,\qquad
\mu(T\otimes W)=M_5,\qquad
m_5\le2w.
\tag{5}
$$

These statements come from the actual multiplication \(Q_5=Q_2Q_3\) after the mixed regular parameter sequence. Put \(\Lambda=\ker\mu\). For chosen quartic variables \(w_a\), its coefficient vectors have actual quintic equation lifts

$$
F_\rho=\sum_{a=1}^w\ell_{\rho a}w_a-f_\rho\in I_5,
\qquad
\ell_{\rho a}\in L,
\tag{6}
$$

where \(f_\rho\) uses only generators of weights at most three.

For \(0\ne\lambda\in L^*\), evaluation gives

$$
\operatorname{ev}_\lambda:\Lambda\longrightarrow W.
\tag{7}
$$

Let \(\mathcal D\subset\mathbf P(L^*)\) be its closed rank-failure locus. Dualizing (5), identify

$$
E=\mu^*(M_5^*)\subset L^*\otimes W^*,
\qquad
E\hookrightarrow T^*\otimes W^*.
\tag{8}
$$

The second map is restriction and is injective. The rank-failure condition is precisely

$$
[\lambda]\in\mathcal D
\quad\Longleftrightarrow\quad
\lambda\otimes\alpha\in E
\text{ for some }0\ne\alpha\in W^*.
\tag{9}
$$

If \(\lambda|_T=0\), such a nonzero tensor contradicts the injection in (8). Hence \(\mathcal D\) avoids \(\mathbf P(T^\perp)\), and

$$
\dim\mathcal D\le1
\quad\text{whenever }\mathcal D\ne\varnothing.
\tag{10}
$$

This is the accepted full-rank lemma, restated in its rank-one form. If \(w=0\), the rank-failure locus is empty.

## The span of a rank-failure curve

First, the vector-space span of all covectors represented by \(\mathcal D\) has dimension at most \(m_5\). Choose independent such covectors \(\lambda_1,\ldots,\lambda_t\), with corresponding nonzero \(\alpha_i\) in (9). The tensors \(\lambda_i\otimes\alpha_i\) are independent: contraction by linear functionals dual to the \(\lambda_i\) separates them. They lie in \(E\), so

$$
t\le\dim E=m_5.
\tag{11}
$$

A stronger bound holds separately for each integral curve \(C\subset\mathcal D\). Consider the projective incidence

$$
\mathcal Z_C=
\{([\lambda],[\alpha])\in C\times\mathbf P(W^*):
\lambda\otimes\alpha\in E\}.
\tag{12}
$$

Its projection onto \(C\) is surjective by (9). Choose an irreducible component dominating \(C\), then an integral projective curve in that component still dominating \(C\), and normalize it to \(\Gamma\). Such a multisection exists by cutting with sufficiently general ample hyperplanes until the generic fibre is zero-dimensional, then taking a dominating component.

Let

$$
l=\dim\operatorname{Span}\lambda(\Gamma),\qquad
s=\dim\operatorname{Span}\alpha(\Gamma),\qquad
d=\dim\operatorname{Span}\{\lambda(t)\otimes\alpha(t):t\in\Gamma\}.
\tag{13}
$$

The first span is the span of \(C\), and \(s\le w\). Pulling back the two \(\mathcal O(1)\)'s gives line bundles on the smooth integral curve \(\Gamma\). Their coordinate section spaces have dimensions \(l,s\), and their product space has dimension \(d\). The elementary multiplication bound is

$$
d\ge l+s-1.
\tag{14}
$$

For a direct proof, choose a smooth point and bases adapted to vanishing order. The orders in each basis are strictly increasing. The products consisting of all \(l\) first-basis sections times the first second-basis section, followed by the last first-basis section times the remaining \(s-1\) second-basis sections, have \(l+s-1\) distinct orders. They are nonzero and linearly independent on the integral curve.

The tensor span in (13) lies in \(E\cap(L^*\otimes\operatorname{Span}\alpha(\Gamma))\). Restriction in (8) injects it into a space of dimension \(2s\). Therefore

$$
l+s-1\le d\le2s,\qquad
\boxed{l\le s+1\le w+1.}
\tag{15}
$$

A point has vector-span dimension one, so the same upper bound applies to every irreducible subvariety of \(\mathcal D\). Together with (11), every such subvariety has vector-span dimension at most \(\min(m_5,w+1)\).

## Atomicity excludes divisorial rank failure

For every effective prime \(B\subset X\), the accepted [atomic restriction theorem](minimum-selector-positive-prime-degree.md#restriction-to-an-arbitrary-prime) gives

$$
h^0(X,H-B)\le1.
\tag{16}
$$

In particular, the first system is nonzero at the generic point of every prime. The vector-span dimension of the rational \(|H|\)-image of \(B\) is the rank of restriction of \(L\) to \(B\), hence is at least \(r-1\).

If the coefficient matrix in (6) failed to have rank \(w\) generically on \(B\), the irreducible closure of this image would lie in \(\mathcal D\). Equations (10), (11) and (15) would give

$$
r-1\le\min(m_5,w+1).
\tag{17}
$$

Thus either of the following conditions ensures full coefficient rank at the generic point of every prime divisor on \(X\):

$$
\boxed{r\ge m_5+2\quad\text{or}\quad r\ge w+3.}
\tag{18}
$$

This includes exceptional primes and primes of zero \(H^2\)-degree. Their restriction rank, rather than their positive degree, is used. There is no assumption that a single coefficient minor works at every prime.

## Remove the poles of the normal coefficient

Assume one of the conditions (18). Let

$$
\varphi:I/I^2\longrightarrow R
\tag{19}
$$

be an actual homogeneous conormal map of degree \(-m\), for \(m\ge4\). It kills the ideal \(J_4=P\cdot I_{\le4}\). For \(m\ge5\), this follows directly from degree. For \(m=4\), it is the weighted assertion \(\operatorname{ct}_4=0\) of [the quartic constant theorem](no-francia-quartic-constant-vanishing.md#result). Minimality makes \(I_{\le4}\) independent of the quartic variables, so ambient quartic translations do not change those constants; every representative of a weight-minus-four class kills \(J_4\).

The accepted [local polynomial theorem](quartic-polynomial-host-exclusion.md#result) gives a homogeneous open on which

$$
(A_4)_f\simeq R_f[u_1,\ldots,u_w],\qquad
u_a=w_a-r_a,\qquad
I/J_4=(u_1,\ldots,u_w).
\tag{20}
$$

Consequently there are homogeneous rational coefficients

$$
q_a\in\operatorname{Frac}(R)_{4-m},
\qquad
\varphi=\sum_a q_a\,\frac{\partial}{\partial w_a}
\quad\text{on the actual conormal module over this open}.
\tag{21}
$$

The displayed derivatives are valid because each recovered \(r_a\) in (20) belongs to the localized lower-generator algebra. Applying (21) to the actual quintics (6) gives identities in the fraction field:

$$
\boxed{\varphi(F_\rho)=\sum_a\ell_{\rho a}q_a.}
\tag{22}
$$

These identities hold independently of whether another point lies in the product open. The left side belongs to \(R_{5-m}\), and the same rational \(q_a\) occur in every row.

View \(q_a\) as a rational section of \(\mathcal O_X((4-m)H)\). At the generic point of any prime \(B\), choose \(b\in R_1\) nonvanishing there. Normalize (22) by \(b^{5-m}\). The coefficient matrix is \((\ell_{\rho a}/b)\), the unknowns are \(q_a/b^{4-m}\), and the right-hand sides are regular functions in the discrete valuation ring \(\mathcal O_{X,\eta_B}\).

By (18), some \(w\times w\) coefficient minor is a unit in that ring. Inverting this matrix makes every \(q_a/b^{4-m}\) regular. Hence each \(q_a\) has no divisorial pole anywhere on the smooth source. Normality of \(X\) extends it to a global section:

$$
\boxed{q_a\in H^0(X,(4-m)H).}
\tag{23}
$$

For \(m=4\), these sections are constants. Subtracting the corresponding ambient quartic translation from \(\varphi\) makes it zero on the product open, hence zero everywhere because its values lie in the domain \(R\). For \(m\ge5\), the space in (23) is zero: a nonzero section of \(-aH\), \(a>0\), would give an effective divisor whose intersection with the nef \(H^2\) is \(-aV<0\). Thus \(\varphi=0\).

We have proved

$$
\boxed{
r\ge m_5+2\ \text{or}\ r\ge w+3
\quad\Longrightarrow\quad
T_R^1(-m)=0\quad(m\ge4).
}
\tag{24}
$$

Only \(X\), not the lower-equation ring \(C_4\), was required to be normal. The argument removes poles from rational conormal coefficients; it does not assume a global polynomial product.

## The complementary range satisfies the full HN criterion

It remains to treat \(r<w+3\), equivalently \(r\le w+2\). The accepted [weighted quartic budget](weighted-francia-top-resolution-strand.md#result) gives

$$
2w\le10+V-3r.
\tag{25}
$$

Since \(w\ge r-2\), it follows that

$$
5r\le V+14,\qquad
\delta:=r-3\le\frac{V-1}{5}.
\tag{26}
$$

Here \(\delta>0\), since \(c\ge0\) and \(V\ge730\). The accepted prime-degree floor makes \(\delta\) a lower bound for \(A^2B\) for every prime Weil divisor on the ample model \(Y\), where \(H=f^*A\). The [minimum-selector cDV theorem](minimum-selector-cdv-ample-model.md#result) applies because \(r\ge3\), so \(Y\) is locally a hypersurface. Thus all geometric hypotheses of the general [full-cone HN criterion](cdv-full-cone-negative-tangent-vanishing.md#result) hold. We use its general inequality, not its separate illustrative Chern-ceiling range.

Riemann–Roch in (1) gives \(c=12\delta+36-2V\). The decreasing function of \(\delta>0\) below, together with (26), yields

$$
\begin{aligned}
4\delta-\frac{\delta^2}{V}-c
&=2V-36-8\delta-\frac{\delta^2}{V}\\
&\ge
\frac{9V-858-1/V}{25}
>0
\qquad(V\ge730).
\end{aligned}
\tag{27}
$$

Therefore \(c<m\delta-\delta^2/V\) for every \(m\ge4\). The accepted HN theorem gives

$$
\operatorname{Ext}^1_Y
(\Omega_Y^1,\mathcal O_Y(-mA))=0
\qquad(m\ge4).
\tag{28}
$$

The [full section-cone comparison](semismall-cone-tangent-source-injection.md#result), together with the actual local complete-intersection property, identifies this with the full \(T_R^1(-m)\). No restriction to locally trivial deformations is made.

The alternatives \(r\ge w+3\) and \(r\le w+2\) exhaust the integer possibilities. Equations (24) and (28) therefore prove the universal cutoff (3). The previous kernel and host-exclusion notes remain valid; this theorem closes the higher negative tangent window without producing a class in the remaining weights.
