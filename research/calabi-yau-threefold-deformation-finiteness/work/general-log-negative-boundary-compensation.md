# A weighted boundary formula for a log-negative point fiber

Date: 2026-10-27. Status: an exact neighbor formula for the SNC component charge, a reduction of negative ruled rows, and a surface-contraction ledger that preserves the actual weights. Crepant point contraction and exceptional anti-nefness alone do not imply a nonnegative weighted charge: the existing isolated quotient example already has a negative value. The additional scalar ancestry required at the selected first wall is not resolved. The new deductions await independent mathematical review.

## Result

Let \(f:X\to Y\) be a projective birational crepant morphism from a smooth threefold, and let

\[
E=\sum_i S_i,\qquad M=\sum_i m_iS_i,\qquad m_i\ge0,
\tag{LB1}
\]

be its full reduced exceptional divisor, mapped to one point, and an effective exceptional real divisor. Assume that every \(S_i\) is a smooth proper rational surface, that \(E\) is SNC, and that \(-M\) is \(f\)-nef. Put \(D_i=(E-S_i)|_{S_i}\). For the rank-ten charge of [the cotangent restriction calculation](general-contained-cotangent-charge.md#the-surface-charge), set

\[
b_i=15e(S_i\setminus D_i)-5(K_{S_i}+D_i)^2,
\qquad B_i=\frac{b_i}{5},
\qquad JM=\sum_i m_ib_i.
\tag{LB2}
\]

Suppose first that all irreducible double curves are rational. Write \(\rho_i=\rho(S_i)\), let \(n_i\) be the number of irreducible components of \(D_i\), and let \(t_i\) count triple points on \(S_i\). There is an exact identity

\[
\boxed{
\frac{JM}{5}
=4\sum_i m_i\left(\rho_i-1-n_i+\frac{t_i}{2}\right)
+\sum_C(-MC),
}
\tag{LB3}
\]

where the second sum runs once over each irreducible double curve of \(E\). Its second term is nonnegative. Thus a nonnegative first term is a sufficient weighted compensation criterion. The first term need not be nonnegative on an actual crepant point fiber.

There is a more precise expression for an adverse ruled row. Suppose \(S_i\simeq\mathbb F_e\), with boundary one section \(H\) and \(v\) fibers. Let \(m=m_i\), let \(a\) be the coefficient in \(M\) of the neighbor meeting \(S_i\) along \(H\), and let \(b_\ell\) be the coefficient of the neighbor along the \(\ell\)-th boundary fiber. Then

\[
\boxed{
mB_i=-MH+aH^2+\sum_{\ell=1}^v(b_\ell-m).
}
\tag{LB4}
\]

For a \(\mathbb Q\)-factorial target, actual contraction geometry forces the negative section into the full boundary whenever \(e\ge2\). If its double curves are rational, a negative row on such a ruled surface consequently has \(H=C_0\), \(C_0^2=-e\), and

\[
\boxed{
mB_i=-MC_0-ea+\sum_{\ell=1}^v(b_\ell-m).
}
\tag{LB5}
\]

This displays the contribution that its neighbor must pay. Exceptional anti-nefness controls the first summand but supplies no general payment of the other two.

## The double-curve identity

For a smooth rational surface \(S_i\), Noether's formula gives

\[
e(S_i)=\rho_i+2,\qquad K_{S_i}^2=10-\rho_i.
\]

If the boundary components are rational, inclusion-exclusion and adjunction yield

\[
\begin{aligned}
e(S_i\setminus D_i)&=\rho_i+2-2n_i+t_i,\\
(K_{S_i}+D_i)^2&=10-\rho_i-4n_i
-\sum_{C\subset D_i}C_{S_i}^2+2t_i.
\end{aligned}
\]

Therefore

\[
\boxed{
B_i=4(\rho_i-1)-2n_i
+\sum_{C\subset D_i}C_{S_i}^2+t_i.
}
\tag{LB6}
\]

Take a double curve \(C\subset S_i\cap S_j\), and put \(q_i=C_{S_i}^2\), \(q_j=C_{S_j}^2\). Crepancy and adjunction on this complete-intersection curve give \(q_i+q_j=-2\). At a triple point \(p\in C\), let \(k(p)\) be the third surface index. Then

\[
MC=m_iq_j+m_jq_i+T_C,
\qquad T_C=\sum_{p\in C\text{ triple}}m_{k(p)}.
\tag{LB7}
\]

Consequently

\[
m_i(q_i-2)+m_j(q_j-2)
=-4(m_i+m_j)-MC+T_C.
\tag{LB8}
\]

Every triple point contributes \(m_i+m_j+m_k\) both to \(\sum_CT_C\) and to \(\sum_i m_it_i\). Summing (LB8) in (LB6) proves (LB3). Thus the transfer across a double curve is determined by the actual ambient restriction \(MC\), not by an independently assigned surface weight.

The rationality of the double curves is not needed for a weaker criterion. If a double curve has genus \(g_C\), the same computation uses \(q_i+q_j=2g_C-2\) and gives

\[
\frac{JM}{5}
=4\sum_i m_i\left(\rho_i-1-n_i+\frac{t_i}{2}\right)
+4\sum_{C\subset S_i\cap S_j}g_C(m_i+m_j)
+\sum_C(-MC).
\tag{LB9}
\]

The extra genus term is nonnegative. No hypothesis about the homotopy type of the dual complex is used.

## The ruled reduction

Write \(S=\mathbb F_e\), with negative section \(C_0\) and ruling fiber \(F\), so that

\[
C_0^2=-e,\qquad C_0F=1,\qquad
K_S=-2C_0-(e+2)F.
\]

First suppose that the reduced SNC rational boundary consists of \(r\) sections

\[
H_\ell\equiv C_0+s_\ell F,
\qquad q_\ell=H_\ell^2=-e+2s_\ell,
\]

and \(v\) distinct fibers. Its nodes comprise the pairwise section intersections and the section-fiber intersections. Hence (LB6), with \(\rho(S)=2\), becomes

\[
\boxed{
B(S,D)=4-2r+(r-2)v+\frac{r+1}{2}\sum_{\ell=1}^r q_\ell.
}
\tag{LB10}
\]

For \(r=2\), this is \(3H_1H_2\ge0\). If \(e\ge1\) and \(r\ge3\), at most one section is \(C_0\); every other section has square at least \(e\). Thus

\[
B(S,D)\ge(r-2)\left(v-2+\frac{(r+1)e}{2}\right)\ge0.
\tag{LB11}
\]

The remaining rows in this description are

\[
r=0:\quad B=4-2v,
\qquad
r=1:\quad B=2-v+H^2.
\tag{LB12}
\]

These cases capture every negative row with reduced SNC rational boundary on a Hirzebruch surface, after choosing a ruling when \(e=0\). Here is why multisections introduce no missing negative case. A smooth rational irreducible curve \(C\equiv uC_0+wF\), with \(u\ge2\), satisfies

\[
(u-1)(2w-eu-2)=0.
\]

Since \(C\ne C_0\), its intersection with \(C_0\) is nonnegative; hence \(eu\le2\). For \(e\ge2\) there are no such multisections. For \(e=1\) the only possible class is \(2C_0+2F\), a bisection of square four. This single boundary curve has \(B=6\). Adding a rational boundary curve \(R\) changes \(B\) by

\[
B(S,D+R)-B(S,D)=R^2+DR-2.
\tag{LB13}
\]

In the presence of this bisection, adding \(C_0\) costs at most three; every other possible added component has a nonnegative increment. Thus a boundary containing a bisection has \(B\ge3\). Finally, on \(\mathbb F_0\), if both total bidegrees of \(D\) are at least two then \(K_S+D\) is effective and logarithmic Bogomolov–Miyaoka–Yau gives \(B\ge0\). Otherwise exchange the two rulings to make the total horizontal degree at most one. The boundary then has the form (LB12). The inequality used here is [Langer, *Logarithmic orbifold Euler numbers of surfaces with applications*, Theorem 0.1](https://arxiv.org/pdf/math/0012180#page=2), whose hypothesis is an effective positive multiple of the log canonical divisor.

This is a reduction on an already smooth ruled surface. It does not assert that every log surface minimal model is smooth or ruled.

## What the actual point contraction adds

Assume now that \(Y\) is \(\mathbb Q\)-factorial. There is a positive exceptional rational divisor

\[
A=\sum_i a_iS_i,\qquad a_i>0,
\qquad -A\text{ is }f\text{-ample}.
\tag{LB14}
\]

Indeed, choose an \(f\)-ample Cartier divisor \(H\). The divisor \(f_*H\) is \(\mathbb Q\)-Cartier, and \(H-f^*f_*H\) is exceptional and \(f\)-ample. The negativity lemma makes it nonpositive, so its negative is an effective \(A\) with the stated ampleness. Each exceptional coefficient is strictly positive: if an exceptional surface were absent from \(A\), then \(A\) would restrict to an effective divisor on that proper surface, contradicting ampleness of its negative.

Suppose \(S_i\simeq\mathbb F_e\) with \(e\ge2\). If \(C_0\) were not a component of \(D_i\), then

\[
AC_0=a_iK_{S_i}C_0+\sum_{j\ne i}a_j(S_j|_{S_i})C_0
\ge a_i(e-2)\ge0,
\]

contrary to (LB14). Thus \(C_0\subset D_i\). If the double curves are rational, combining this fact with the ruled reduction proves that a negative row on such an \(S_i\) has exactly one horizontal boundary component, namely \(C_0\), and some fibers. In particular,

\[
\boxed{B_i=2-e-v.}
\tag{LB15}
\]

The given divisor \(M\) need only be anti-nef; it need not be proportional to the auxiliary \(A\). For a boundary with sections \(H_\ell\equiv C_0+s_\ell F\) and fibers, write \(m=m_i\), let \(a_\ell\) be the neighboring weight along \(H_\ell\), and put \(\beta=\sum b_\ell\) over the fiber neighbors. Then

\[
M|_{S_i}
=\left(\sum a_\ell-2m\right)C_0
+\left(\sum a_\ell s_\ell+\beta-(e+2)m\right)F.
\]

The nef cone of \(\mathbb F_e\) gives the exact restrictions

\[
\boxed{
\sum a_\ell\le2m,
\qquad
\sum a_\ell(s_\ell-e)+\beta\le(2-e)m.
}
\tag{LB16}
\]

For the adverse boundary in (LB15), these specialize to

\[
a\le2m,\qquad ea\ge(e-2)m+\beta.
\tag{LB17}
\]

They control neighboring weights, but do not replace the number \(v\) of fiber components by a positive charge. More precisely, a single section of square \(q\) satisfies

\[
MH=m(-2-q)+aq+\beta.
\]

Together with (LB12) this proves (LB4) and (LB5). If the section has nonnegative square and every fiber neighbor has weight at least \(m\), (LB4) is a nonnegative row certificate. For the forced negative section, the term \(-ea\) remains an explicit adjacent debt.

## A surface contraction preserves the weights but removes an attachment

For a smooth SNC pair with \(\kappa(K_S+D)=-\infty\), the log surface MMP ends in a log Mori fiber space. This follows from the log MMP and abundance in [Fujino, *Minimal model theory for log surfaces*, Theorem 1.1](https://arxiv.org/pdf/1001.3902#page=2). Log canonicity is preserved from this SNC starting point. The endpoint may be a singular log del Pezzo surface; it cannot simply be declared to be a smooth \(\mathbb P^2\) or \(\mathbb F_e\).

There is a useful weighted statement for any particular projective birational surface contraction \(\pi:S\to T\) to a \(\mathbb Q\)-factorial surface. Retain the actual restriction

\[
N=M|_S=mK_S+\sum_R c_RR,\qquad -N\text{ nef},
\qquad N'=\pi_*N.
\tag{LB18}
\]

Let \(C_1,\ldots,C_k\) be the contracted curves, with negative definite intersection matrix \(Q=(C_aC_b)\). Write

\[
N-\pi^*N'=\sum_a\lambda_aC_a.
\]

Then

\[
Q\lambda=(NC_a)_a\le0.
\tag{LB19}
\]

The entries of \(Q^{-1}\) are nonpositive, so \(\lambda_a\ge0\). For a noncontracted curve, intersection with \(\sum\lambda_aC_a\) is nonnegative. The identity

\[
\pi^*(-N')=-N+\sum_a\lambda_aC_a
\]

therefore shows that \(-N'\) is nef. This preserves the weighted nef datum under the surface operation. It does not preserve all ambient attachments: a double curve contracted on \(S_i\) is still a curve on its neighboring threefold divisor unless an actual ambient operation is supplied. Also, the ratios \(c_R/m\) can exceed one, so the weighted expression in (LB18) is not automatically a log-canonical boundary.

The loss at a single boundary contraction is explicit. Suppose \(C\subset D\) is rational, \(C^2=-n<0\), and meets the remaining boundary in \(d\) distinct transverse points. Let \(c\) be its coefficient in \(N\), and let \(\gamma\) be the sum of the other boundary coefficients at those contacts. Then

\[
\lambda=\frac{nc-(n-2)m-\gamma}{n}\ge0,
\qquad
K_S+D=\pi^*(K_T+D')+\frac{2-d}{n}C.
\tag{LB20}
\]

For \(d=0,1\), this is a log-negative boundary contraction. Its surface singularity is \(\frac1n(1,1)\), including a smooth point for \(n=1\). The local orbifold Euler contribution of the target point is \(1/n\) for \(d=0\), and zero for \(d=1\). Define

\[
B_{\rm orb}(T,D')=3e_{\rm orb}(T,D')-(K_T+D')^2.
\]

Since the old exceptional curve belongs entirely to the boundary, comparison of the complements and of the displayed squares gives

\[
\boxed{
B(S,D)-B_{\rm orb}(T,D')=\frac1n
\quad(d=0,1).
}
\tag{LB21}
\]

The corresponding rank-ten amount is \(5/n\). For \(d=2\) the amount is zero and the operation is log crepant. An interior \((-1)\)-curve disjoint from \(D\) has amount \(4\), or \(20\) in rank-ten normalization. These recover the relevant smooth contractions in [the contained-flop formula](general-contained-cotangent-charge.md#an-adverse-ordinary-step-is-a-surface-blow-down).

More generally, suppose a connected rational boundary configuration is contracted to one point and that the target pair is log canonical. Put

\[
\ell_a=(K_S+D)C_a=-2+\operatorname{val}(C_a)
+\#\{\text{external boundary contacts on }C_a\},
\]

where valence counts intersection points within the contracted configuration. If \(\varepsilon\) is the local target orbifold Euler number, the exact formula is

\[
\boxed{
B(S,D)-B_{\rm orb}(T,D')
=-\ell^{\mathsf T}Q^{-1}\ell-3\varepsilon.
}
\tag{LB22}
\]

It follows by solving the log discrepancy coefficients as \(Q^{-1}\ell\); the old contracted boundary has no complement contribution. The local orbifold number and its finite-quotient rule are as in [Langer, definition preceding (0.2.1) and property (0.2.2)](https://arxiv.org/pdf/math/0012180#page=2). No sign for (LB22) is asserted without control of \(\varepsilon\).

This also identifies a forbidden shortcut. Contracting the negative section in (LB15) when \(v\ge3\) gives the coefficient \((2-v)/e<0\) in (LB20); the target reduced pair is not log canonical. That contraction is not a step of the log MMP of \((S,D)\). The negative row cannot be removed by applying the surface inequality after this contraction.

## The realized obstruction and the remaining condition

The [existing relative initial-defect example](general-relative-initial-defect-obstruction.md#the-quotient-and-its-resolution) contains a projective crepant resolution of an isolated \(\frac15(1,1,3)\) point whose full exceptional fiber is

\[
S\simeq\mathbb F_3,\qquad T\simeq\mathbb P^2,
\qquad S\cap T=C_0\text{ on }S\text{ and a line on }T.
\tag{LB23}
\]

The divisor \(S+T\) is SNC. Both log rows are negative:

\[
B_S=B_T=-1,\qquad b_S=b_T=-5.
\]

For \(M=mS+nT\), direct restriction gives

\[
-M|_S=(2m-n)C_0+5mF,
\qquad
-M|_T=(3n-m)H.
\]

Consequently

\[
\boxed{
-M\text{ is relatively nef}\iff \frac m3\le n\le2m,
\qquad JM=-5(m+n)<0\text{ for }M\ne0.
}
\tag{LB24}
\]

The choice \(m=n=1\) is even relatively anti-ample. In (LB3), the sum \(\sum_i m_i(\rho_i-1-n_i+t_i/2)\) is \(-n\) and \(-M(S\cap T)=3n-m\), so the right side is exactly \(-m-n\). Thus the obstruction persists after the full ambient double-curve relation and the actual nef cone are imposed.

This is an existing noncompact local quotient configuration, not a new singularity catalogue or a counterexample to the selected scalar first-wall theorem. That theorem has extra source ancestry, and the quotient sector already has other positivity arguments. What fails here is the proposed implication from bare crepant point contraction, rational SNC surface geometry, and an effective anti-nef exceptional cycle to a nonnegative weighted logarithmic charge.

For the remaining scalar problem, (LB3) supplies a concrete sufficient incidence inequality, while (LB5) specifies the neighbor debt of every adverse ruled row with rational double curves and \(e\ge2\). A surface MMP can carry the weighted nef data by (LB19), but it cannot erase that debt or identify the changed surface with an actual transformed threefold divisor. Proving that scalar ancestry pays these terms remains additional work. None of these arguments extends coefficient-one log canonicity to a nonnormal boundary; the [type-III correction](general-type-iii-singularity-correction.md#the-corrected-scope) remains in force.
