# Chern compensation and double contact

Date: 2026-10-23. Status: derived mixed-intersection budget and a sharp reduction of a possible plane-compensation deficit to one ordinary Atiyah flop. The unchanged-plane case is excluded geometrically. New arguments remain subject to mathematical review; general constrained canonical positivity and deformation finiteness remain unresolved.

Subsequent update: the [history-compensation theorem](general-exceptional-history-compensation.md) excludes the exceptional ordinary double contact after an arbitrary finite history of smooth single-curve flops. It also treats numerically semiample endpoints of dimension one; under the accepted numerical-semiampleness input, rational initial classes require no endpoint-dimension restriction. Multiple-curve steps and general exceptional configurations remain outside that theorem.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(E\simeq\mathbb P^2\) have normal bundle \(\mathcal O_E(-3)\), and suppose a pseudoeffective class has divisorial Zariski decomposition

\[
L=P+aE,\qquad N_\sigma(L)=aE,\qquad a>0,
\qquad L|_E\equiv0.
\tag{1}
\]

Thus \(P|_E=bh\), where \(h\) is the line class and \(b=3a>0\). Assume that \(P\) admits a finite directed sequence of smooth projective flops ending at a nef class \(P_r\) of numerical dimension at least two. The positivity sought for a crepant pullback is

\[
c_2(X)L=c_2(X)P-2b\ge0.
\tag{2}
\]

If (2) fails, the local weighted flop terms contain exactly one term with

\[
n=1,\qquad k=2,\qquad
\frac{2b}{3}<u\le\frac{5b}{7}.
\tag{3}
\]

Here \(u\) is the negative \(P\)-degree of the weighted local curve class, \(k\) its degree against the current transform of \(E\), and \(n\) its multiplicity. Arbitrarily large positive incidences and arbitrary negative incidences are permitted in this theorem; they cannot replace the exceptional term (3).

If each contraction has exceptional locus a single smooth rational curve, Toda’s multiplicity theorem strengthens (3): the exceptional term must come from an ordinary Atiyah flop, and its actual curve has intersection number two with the current transform of \(E\). It cannot arise from a higher multiple in a flop of greater length.

Finally, this exceptional step cannot occur while the transform is still the original plane with restricted class \(bh\). A line through the length-two intersection scheme forces a later flop cost which exceeds the available Chern budget. More generally, the same exclusion holds if the current transform is a plane with restricted class \(b_i h\), where \(b_i\le b\).

Consequently compensation is proved whenever a single-curve flop sequence as above has no ordinary Atiyah step of actual incidence two. It is also proved if every such step occurs on a plane with \(b_i\le b\). The remaining geometric case is double contact with an already transformed exceptional surface. Endpoints of numerical dimension one are outside the mixed-budget argument.

## The mixed-intersection budget

Write \(P_i,E_i\) for the transforms before step \(i\). Index the nonzero local flop terms by \(j\), allowing several terms at one step. For their effective weighted classes \(\beta_j\), put

\[
u_j=-P_i\beta_j>0,
\qquad k_j=E_i\beta_j\in\mathbb Z,
\qquad n_j\in\mathbb Z_{>0},
\qquad S=\sum_jn_ju_j.
\tag{4}
\]

The cubic and Chern transformation formulas used in [the smooth Chern analysis](general-exceptional-selection.md) give

\[
P_r^2E_r=b^2-\sum_jn_jk_ju_j^2,
\qquad
P_rE_r^2=-3b+\sum_jn_jk_j^2u_j,
\tag{5}
\]

and

\[
c_2(X)P=c_2(X_r)P_r+2S.
\tag{6}
\]

The initial products are \(P^2E=b^2\) and \(PE^2=-3b\). The signs of the \(k_j\) are unrestricted.

First, endpoint orthogonality follows directly from volume and weak Morse inequalities:

\[
P_r^2E_r=0.
\tag{7}
\]

Indeed, divisorial Zariski decomposition gives \(\operatorname{vol}(L)=\operatorname{vol}(P)\). Volume is unchanged under strict transform by a flop, since section spaces agree for rational classes and volume is continuous for real classes. Hence

\[
\operatorname{vol}(P_r+aE_r)=\operatorname{vol}(P_r)=P_r^3.
\]

For \(0<s<a\), monotonicity makes \(\operatorname{vol}(P_r+sE_r)=P_r^3\) as well. Choose an ample \(A\) so that \(E_r+A\) is ample. Applying the weak Morse estimate to \(P_r+s(E_r+A)\) and \(sA\) gives

\[
\operatorname{vol}(P_r+sE_r)
\ge P_r^3+3sP_r^2E_r+O(s^2).
\]

Since \(P_r\) is nef and \(E_r\) effective, the linear coefficient is nonnegative; equality of volumes forces it to vanish. This uses the same [weak Morse inequality](general-exceptional-chern-correction.md#the-transverse-numerical-dimension-two-branch) as the earlier envelope argument, and does not require bigness of \(P_r\).

Second, the numerical-dimension assumption supplies

\[
P_rE_r^2\le0.
\tag{8}
\]

For a fixed ample \(A\), apply Hodge index to the ample form \((P_r+\epsilon A)(-)(-)\), using \(P_r\) as its positive-square vector. Equation (7) gives

\[
(P_r+\epsilon A)E_r^2
\le
\frac{\epsilon^2(P_rAE_r)^2}
{P_r^3+\epsilon P_r^2A}.
\]

The denominator is positive when \(\nu(P_r)\ge2\); letting \(\epsilon\downarrow0\) proves (8). Combining (5), (7), and (8) gives the two budgets

\[
\boxed{\ \sum_jn_jk_ju_j^2=b^2,\qquad
T:=\sum_jn_jk_j^2u_j\le3b.\ }
\tag{9}
\]

Nef Chern nonnegativity and (6) show that failure of (2) necessarily implies

\[
S<b.
\tag{10}
\]

Thus (9)–(10) are numerical consequences of a hypothetical negative Chern pairing, rather than extra conjectural assumptions.

## One exceptional weighted term

Assume (9)–(10). If every positive-incidence term satisfied \(k_ju_j\le b\), then

\[
b^2=\sum_jn_jk_ju_j^2
\le b\sum_{k_j>0}n_ju_j
\le bS<b^2,
\]

a contradiction. Thus some term has \(k_ju_j>b\).

For \(k_j=1\), this is impossible because \(u_j\le S<b\). For \(k_j\ge3\), the second budget in (9) gives

\[
k_ju_j\le\frac{3b}{n_jk_j}\le b.
\]

If \(k_j=2\) and \(n_j\ge2\), the same bound is at most \(3b/4\). Therefore an exceptional term must have \(k=2,n=1,u>b/2\). It is unique: two such terms alone would contribute more than \(4b\) to \(T\).

Remove this term, and denote the remaining sums by \(S_0,T_0,B_0\), where \(B_0\) is the signed quadratic moment. Then

\[
S_0<b-u,\qquad T_0\le3b-4u,
\qquad B_0=b^2-2u^2.
\tag{11}
\]

For a remaining positive term with \(k=1\), its weight is less than \(b-u\). For one with \(k\ge2\),

\[
kv\le\frac{T_0}{nk}\le\frac{3b-4u}{2}<b-u,
\]

because \(u>b/2\). Negative terms only decrease \(B_0\). Consequently \(B_0<(b-u)^2\), and (11) yields

\[
b^2<2u^2+(b-u)^2,
\qquad u>\frac{2b}{3}.
\tag{12}
\]

For the upper bound, each negative term satisfies

\[
n|k|v^2
=\frac{(nk^2v)^2}{n|k|^3}
\le(nk^2v)^2.
\]

The total absolute value of the negative moment is therefore at most \(T_0^2\). Hence

\[
b^2\ge2u^2-(3b-4u)^2,
\qquad
2(7u-5b)(u-b)\ge0.
\]

Since \(u<S<b\), this gives \(u\le5b/7\). This proves (3).

## Higher flop length cannot supply the exceptional term

Assume now that every step contracts a single smooth rational curve \(C_i\). Use its actual class, rather than a possibly smaller global lattice generator, to write the local terms as \(d[C_i]\). For \(1\le d\le\ell_i\), their multiplicities satisfy \(n_{i,d}\ge1\), where \(\ell_i\) is the length of the contraction. For length one, the multiplicity \(n_{i,1}\) is its width, and width one is the ordinary Atiyah case. These facts are explicit in [Toda, *Non-commutative width and Gopakumar–Vafa invariants*, Remark 1.4, §2.1, and Definition 2.4](https://arxiv.org/pdf/1411.1505).

The exceptional weighted incidence is \(d(E_iC_i)=2\), so there are only two possibilities.

* If \(d=2\) and \(E_iC_i=1\), the degree-one term also occurs and contributes at least \(u/2\) to \(S\). Thus \(S\ge3u/2>b\), contradicting (10).
* If \(d=1\) and \(E_iC_i=2\), any length \(\ell_i\ge2\) would supply a degree-two term contributing at least \(2u\), again contradicting (10). Hence the length is one. The exceptional term has multiplicity one, so the width is one.

The unique candidate is therefore an ordinary Atiyah flop with actual incidence \(E_iC_i=2\). The argument has not assumed that higher-length flops can be deformed together with the exceptional plane; it uses their positive multiplicities directly.

## A line forces the missing payment

Suppose the exceptional step occurs with \(E_i\simeq\mathbb P^2\) and \(P_i|_{E_i}=b_i h\), where \(b_i\le b\). Because \(E_iC_i=2>0\), the flopping curve is not contained in the plane. Its intersection with the plane is a scheme of length two, contained in a line \(\ell\subset E_i\). This includes a double contact at one point as well as two distinct transverse points.

On the common blowup of the Atiyah flop, the strict transform of \(\ell\) meets the exceptional divisor with total multiplicity at least two. The usual divisor relation therefore gives

\[
P_{i+1}\ell^+\le b_i-2u\le b-2u<0.
\tag{13}
\]

The degree of a surviving curve cannot increase during a directed flop. On a common resolution, the difference between the old pullback and the new pullback of the directed divisor is effective and exceptional; intersecting a strict transform of a curve not contracted by the step gives precisely this inequality. Thus the transform of \(\ell^+\) cannot survive to the nef endpoint.

At a later step it must itself be contracted. That step has a single rational exceptional curve, and its degree-one local multiplicity is at least one. Its contribution to \(S\) is therefore at least \(2u-b\). Together with the exceptional step, this gives

\[
S\ge u+(2u-b)=3u-b>b,
\]

contradicting (10) and (12). This excludes the candidate whenever the plane condition above holds. In particular, it excludes the first flop meeting the original plane if all preceding steps were disjoint from it.

## Remaining geometric step

The new budgets improve the earlier criterion which only allowed positive weighted incidences at most one. They allow all other incidences and all higher flop lengths, except for the unique ordinary double-contact event in (3). The direct plane argument then excludes that event before the surface has changed, and whenever its current plane degree is at most the initial degree.

A transformed exceptional surface can have exceptional curves, contractions, or a nonnormal locus. The original line argument does not automatically supply a curve of degree at most \(b\) through the two new contacts. No general cost estimate for that prior birational history has been proved here. The case \(\nu(P_r)=1\) also lacks (8), so it is not covered by the reduction.

These are specific remaining geometric cases, not constructed counterexamples. The argument does not establish general positivity on the canonical target. Any subsequent selection must also retain the effective inverse-flop curve constraints proved in [the exact face-descent theorem](general-canonical-face-descent.md#result); the compensation calculation does not remove those constraints.
