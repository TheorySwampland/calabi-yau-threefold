# Escape moments and the cost of marked curves

Date: 2026-10-27. Status: exact matrix and cubic identities for an actual fixed part, a strict cubic escape inequality, a common-endpoint lower bound, and ordered curve constraints absent from the moment equations. A formal family shows that the stated moments and coarse integrality alone do not force compensation. It is not a realized flop history. These deductions await independent mathematical review. A general combined initial-defect and unavoidable-cost theorem remains unresolved.

## The actual moment ledger

Use a rational exact decomposition on a smooth projective Calabi–Yau threefold,

\[
L=P_0+N_0,\qquad
N_0=\sum_{i=1}^s a_iE_i=N_\sigma(L)\ne0,
\qquad a_i>0,\qquad L|_{E_i}\equiv0.
\tag{EM1}
\]

Take a finite directed smooth-flop history reaching nef \(P_r\), and retain its exact fixed part \(N_r\). The [common endpoint](general-shared-exceptional-selection.md) contracts precisely the transformed fixed support. All formulas below refer to this actual history and these actual weights.

Keep the positive local terms in the smooth-flop formulas unaggregated. Index them by \(\nu\), write \(n_\nu\in\mathbb Z_{>0}\) for their multiplicities, and put

\[
\delta_\nu=-P_\nu\gamma_\nu>0,\qquad
k_\nu=(E_{1,\nu}\gamma_\nu,\ldots,E_{s,\nu}\gamma_\nu)^{\mathsf T}.
\tag{EM2}
\]

For an ordinary step, there is one term and \(k_\nu\in\mathbb Z^s\). For a general smooth flop, the same formulas use the effective local curve classes and positive multiplicities from the [reducible-fiber convention](general-canonical-compensation-selection.md#local-cost-with-several-curve-components). In particular every actual contracted irreducible curve supplies a positive term.

Define

\[
M_{ij}=N_0E_iE_j,\qquad
a=(a_1,\ldots,a_s)^{\mathsf T},\qquad
b=Ma,
\]

\[
A=\sum_\nu n_\nu\delta_\nu k_\nu k_\nu^{\mathsf T},
\qquad
S=\sum_\nu n_\nu\delta_\nu,\qquad
Q=\sum_\nu n_\nu\delta_\nu^3.
\tag{EM3}
\]

The endpoint matrix is

\[
\boxed{
H=(P_rE_{i,r}E_{j,r})_{ij}
=-M+A\preceq0.
}
\tag{EM4}
\]

The sign comes from the complete exceptional configuration at the common endpoint. The subsequent \(P_r\)-trivial flops do not change this matrix. It follows also that \(M\succeq0\), as proved independently by the rank-two bundle argument in [the actual-weight theorem](general-partitioned-log-bundle.md#the-intersection-form-of-the-actual-negative-part).

Endpoint orthogonality \(P_r^2E_{i,r}=0\), together with \(P_0^2E_i=N_0^2E_i\), gives the exact second moment

\[
\boxed{
\sum_\nu n_\nu\delta_\nu^2k_\nu=b=Ma.
}
\tag{EM5}
\]

Finally,

\[
\boxed{
c_2(X)L=c_2(X_r)P_r+2S+c_2(X)N_0,
\qquad
P_r^3=L^3-N_0^3+Q.
}
\tag{EM6}
\]

Thus the initial Chern debt must be paid jointly by \(2S\) and the endpoint contribution. A separate lower bound \(2S\ge-c_2N_0\) is not part of these identities and is false in relative examples.

## An exact cubic escape identity

Let

\[
\ell_\nu=L_\nu\gamma_\nu=a^{\mathsf T}k_\nu-\delta_\nu.
\]

Expanding a square and using (EM4)–(EM5) gives

\[
\begin{aligned}
\sum_\nu n_\nu\delta_\nu\ell_\nu^2
&=Q-2a^{\mathsf T}b+a^{\mathsf T}Aa\\
&=Q-N_0^3+a^{\mathsf T}Ha.
\end{aligned}
\]

Consequently

\[
\boxed{
Q-N_0^3
=\sum_\nu n_\nu\delta_\nu(L_\nu\gamma_\nu)^2
-P_rN_r^2.
}
\tag{EM7}
\]

Both terms on the right are nonnegative. This identifies two precise sources of strict cubic gain: a step on which the total class \(L\) is not numerically trivial, or a nonzero negative endpoint square for the fixed part.

For the nonzero exact negative part in (EM1), equality is impossible:

\[
\boxed{Q>N_0^3>0.}
\tag{EM8}
\]

The second inequality is the [strict actual-weight cube theorem](general-partitioned-log-bundle.md#the-intersection-form-of-the-actual-negative-part). If \(Q=N_0^3\), (EM7) makes \(L_\nu\gamma_\nu=0\) for every positive local term. Positivity of the actual-component terms makes every step \(L\)-trivial. Common pullbacks then preserve the numerical triviality of \(L\) on the transformed fixed support. At the endpoint, \(P_r\) is nef, and the effective \(N_r\) is nonnegative on curves outside its support, while \(L_r\) is zero on curves inside that support. Hence \(L_r\) is nef and has zero negative part, a contradiction. This is the [\(L\)-trivial-history obstruction](general-toroidal-zero-history.md#numerical-pullback-across-a-trivial-flop).

Since the multiplicities in (EM3) are positive integers, repeat each \(\delta_\nu\) exactly \(n_\nu\) times and expand the cube of their sum. One obtains \(Q\le S^3\). In particular

\[
\boxed{S>(N_0^3)^{1/3}.}
\tag{EM9}
\]

This inequality includes the exact fixed-part and incidence information used in the equality argument. It is still too weak, by itself, to offset an arbitrary negative value of \(c_2N_0\).

## A lower bound retaining the endpoint matrix

The block moment matrix is positive semidefinite:

\[
\begin{pmatrix}A&b\\ b^{\mathsf T}&Q\end{pmatrix}
=\sum_\nu n_\nu\delta_\nu
\begin{pmatrix}k_\nu\\ \delta_\nu\end{pmatrix}
\begin{pmatrix}k_\nu^{\mathsf T}&\delta_\nu\end{pmatrix}
\succeq0.
\tag{EM10}
\]

Thus \(b\in\operatorname{im}A\), and, writing \(A^\dagger\) for the Moore–Penrose inverse,

\[
Q\ge b^{\mathsf T}A^\dagger b
=a^{\mathsf T}M(M+H)^\dagger Ma.
\tag{EM11}
\]

Let the actual common endpoint have generic transverse group \(G_C\) and \(r_C\) geometric exceptional vertices over each singular curve \(C\). Put

\[
\mathcal E=
\sum_C\left(r_C+1-\frac1{|G_C|}\right)\beta C.
\tag{EM12}
\]

The [Chern comparison](general-shared-exceptional-selection.md#the-exact-shared-chern-identity) gives \(c_2(X_r)P_r\ge\mathcal E\). Combining (EM6), (EM10) and \(Q\le S^3\) gives

\[
\boxed{
c_2(X)L
\ge c_2(X)N_0+
2\left(a^{\mathsf T}M(M+H)^\dagger Ma\right)^{1/3}
+\mathcal E.
}
\tag{EM13}
\]

The quantity \(\mathcal E\) belongs to the actual transverse configuration; it cannot be replaced by a sum that separately charges each exceptional prime.

When the transverse information is not specified, the existing uniform estimate gives

\[
\mathcal E\ge
-\frac12\operatorname{tr}H-\frac14\mathbf1^{\mathsf T}H\mathbf1.
\tag{EM14}
\]

This produces an entirely numerical lower bound from \(M,H,a,c_2N_0\). It retains more information than the total cost alone, but no general nonnegativity of its right side is proved.

## A formal obstruction to using the moments alone

The [realized relative support](general-relative-initial-defect-obstruction.md#the-intersection-and-chern-calculation) \(N=S+2T\), with \(S\simeq\mathbb F_3\) and \(T\simeq\mathbb P^2\), has

\[
a=\binom12,\qquad
M=\begin{pmatrix}10&-5\\-5&15\end{pmatrix},
\qquad b=\binom0{25},
\qquad N^3=50,\qquad c_2N=-16.
\tag{EM15}
\]

The following is only a formal list of moment terms. It is not a proposed history on that relative threefold. For an integer \(K\ge3\), take

\[
(k,\delta)=((0,1),5),
\]

and take the six terms

\[
k=\pm K(1,0),\quad \pm K(0,1),\quad \pm K(1,-1),
\qquad
\delta=\frac5{2K^2}.
\tag{EM16}
\]

All multiplicities are one. Direct substitution gives

\[
\sum\delta kk^{\mathsf T}=M,\qquad
\sum\delta^2k=b,\qquad H=0,
\]

\[
S=5+\frac{15}{K^2},\qquad
Q=125+\frac{375}{4K^6}>50.
\tag{EM17}
\]

Thus the matrix bound, second moment, strict cubic inequality, positive multiplicities, and integral \(k\)-vectors all hold. The formal point-only endpoint has no required singular-curve contribution. If its remaining Chern contribution is assigned zero, the raw bound would be

\[
2S+c_2N=-6+\frac{30}{K^2}<0.
\tag{EM18}
\]

A common rescaling makes both the coefficients \(a_i\) and all \(\delta\)'s integral while preserving this strict sign. Nevertheless, these terms are not claimed to satisfy the degree divisibilities of the particular relative divisor in the cited example, nor to arise from actual curves. Their role is to show exactly what the displayed moments and coarse integrality do not encode.

This simplest formal family is already rejected by the full-boundary logarithmic transport theorem: for \(H=0\), its total \(\Theta_E\)-cost would be \(2S-15<0\) for \(K\ge3\). It is therefore not a counterexample even to the established local compensation. The point of recording it is that a moment-only proof cannot omit the logarithmic or ordered geometric constraints that reject it.

## Ordered intersection vectors of a marked curve

There is a further concrete incidence condition for a history of ordinary flops. Fix integral divisors \(E_1,\ldots,E_s\), and follow an irreducible curve \(D\) until it is contracted. At a step where \(D\) survives, let \(m_j\ge0\) be its integral contact multiplicity with the ordinary center. The common blow-up gives

\[
v_{j+1}(D)=v_j(D)+m_jk_j,
\qquad
P_{j+1}D_{j+1}=P_jD_j-m_j\delta_j,
\tag{EM19}
\]

where \(v_j(D)=(E_{i,j}D_j)_i\). This retains the order of the steps and the same nonnegative integer \(m_j\) in both equations.

Suppose \(P_tD=-b<0\) at some stage. Degree cannot increase along later directed flops, so \(D\) must be contracted before the nef endpoint. If its contraction is step \(h\), (EM19) gives the necessary relation

\[
\boxed{
(k_h,\delta_h)
=(v_t(D),b)+
\sum_{j=t}^{h-1}m_j(k_j,\delta_j),
\qquad m_j\in\mathbb Z_{\ge0}.
}
\tag{EM20}
\]

The sum only includes steps before the contraction of this particular curve. In particular

\[
\boxed{
v_t(D)\in
\operatorname{span}_{\mathbb Z}\{k_j:j\ge t\},
\qquad
\delta_h\ge b.
}
\tag{EM21}
\]

Neither the lattice condition nor the ordered nonnegative relation follows from (EM4)–(EM5). The latter equations only retain aggregate quadratic moments.

For example, suppose a support component has a family of \(P_t\)-degree-zero curves whose intersection vector is \(v\), and every point where a proposed ordinary center meets that component lies on such a curve. If all remaining wall vectors lie in a lattice \(\Lambda\) but \(v\notin\Lambda\), an outside center cannot meet that component. It would make one such curve negative by (EM19), while (EM21) would prevent its later contraction.

The generic fibers of a transverse \(A_2\) configuration have vectors \((-2,1)\) and \((1,-2)\). They are nonzero modulo \(K\mathbb Z^2\) for \(K\ge3\). Thus cheap opposite-vector terms lying in \(K\mathbb Z^2\) cannot simply be appended across a region swept out by those zero-degree fibers. Contacts concentrated in a special locus require their actual component vectors and cannot be treated as generic contacts.

## The future cost of distinct negative curves

The cost constraint has a version that does not require ordinary intermediate steps. Let \(D_1,\ldots,D_q\) be distinct irreducible curves at a given stage, with

\[
P_tD_\alpha=-b_\alpha<0.
\]

Each must eventually be contracted: surviving curve degrees do not increase under directed smooth flops. Their strict transforms remain distinct until contraction. Positivity of the actual-component terms in the local Chern formula makes the cost of a step at least the sum of the negative degrees of these marked components that it contracts. Therefore

\[
\boxed{
S_{\mathrm{remaining}}\ge\sum_{\alpha=1}^q b_\alpha.
}
\tag{EM22}
\]

This includes a reducible contraction, where several marked curves can disappear in the same step. Each is charged through its own positive local component term; they are not identified merely because they have the same global numerical class.

Now take an ordinary step of cost \(\delta\), and distinct surviving curves \(D_\alpha\) with old degrees \(c_\alpha\) and contact multiplicities \(m_\alpha\). Their new negative degrees are \((m_\alpha\delta-c_\alpha)_+\). Equation (EM22) gives

\[
\boxed{
S_{\mathrm{from\ this\ step}}
\ge
\delta+\sum_\alpha(m_\alpha\delta-c_\alpha)_+.
}
\tag{EM23}
\]

For a family of zero-degree ruling fibers meeting an outside center, the sum retains every affected fiber and its contact multiplicity. For a curve transported from an earlier inverse flop, its creation cost must also be included. The single-plane expensive-curve argument is one application of this same calculation with a carefully selected marked line; the present statement applies to any finite collection of actual curves.

If a marked negative curve has positive geometric genus, a finite smooth-flop history to a nef class is already impossible: strict transform preserves its normalization genus, while every contracted component of a smooth threefold flop is rational. Thus such a curve supplies an obstruction stronger than a numerical lower cost.

## Remaining implication

The exact escape identity (EM7) explains strict cubic gain, and (EM13) retains the singular-curve endpoint budget. The ordered relations (EM20) and the distinct-curve cost (EM23) identify additional information that arbitrary moment lists lose.

What is still missing is a general geometric supply of marked curves whose forced future cost pays the negative initial logarithmic defect, with contacts tracked through the actual history. The existing relative obstruction shows why the initial sign alone is insufficient; the formal moment family shows why forgetting the ordered curves is insufficient. Neither construction is a compact counterexample, and no unrestricted Chern-compensation or deformation-finiteness theorem is claimed.

Continuation: [the asymptotic cotangent theorem](general-canonical-escape-cost.md) proves the complete shared compensation inequality for a history beginning on the global Hilbert resolution of an arbitrary quotient target, including its singular curves and enhancement points. It uses a universal-cluster tower with quartic ambient growth and only cubic exceptional growth. That global argument does not derive the missing marked-curve supply or remove the arbitrary nonquotient-start gap in the present numerical route.
