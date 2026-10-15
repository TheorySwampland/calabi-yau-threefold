# Fractional root mass

Date: 2026-10-16. Status: a complete coefficient threshold for an integral Néron–Severi class supported on a negative-definite root configuration. No classification of ADE overlattices is used. The result treats fractional root coefficients; the remaining case in which every coefficient is integral is separate.

## Setup and statement

Let \(S\) be a projective K3 surface, and let \(R_1,\ldots,R_r\) be distinct smooth rational curves whose intersection matrix is negative definite. Put

\[
C_{ij}=-R_iR_j,
\qquad C_{ii}=2,
\qquad C_{ij}\le0\quad(i\ne j).
\tag{1}
\]

Thus \(C\) is positive definite. Let \(J\in\operatorname{NS}(S)\) be integral and ample, and suppose that an integral Néron–Severi class \(N\) has the expression

\[
N=\sum_{i=1}^r a_iR_i,
\qquad a_i\in\mathbf Q_{>0}.
\tag{2}
\]

The coefficients in (2) need not be integral; the assertion that \(N\) is an integral class is an independent hypothesis. Suppose that the class \(A=J+N\) has a reduced effective representative. Define its root coefficient mass by

\[
t=\sum_i a_i.
\tag{3}
\]

**Theorem.** If some \(a_i\) is nonintegral and \(t<7\), then

\[
A^2\ge J^2>0.
\tag{4}
\]

Consequently, if \(A^2\le0\) and some root coefficient is nonintegral, then \(t\ge7\). In particular, an independently established upper bound \(t\le27/4\) forces all root coefficients to be integral. The theorem alone does not eliminate that integral-coefficient case.

## Effectivity in the negative span

First, \(C^{-1}\) is entrywise nonnegative. Indeed, write \(C=2I-B\), where \(B\) is symmetric and entrywise nonnegative. Positive definiteness of \(C\) gives \(\lambda_{\max}(B)<2\). Since \(B\) is nonnegative, its spectral radius is \(\lambda_{\max}(B)\), and therefore

\[
C^{-1}=\frac12\sum_{m=0}^{\infty}\left(\frac B2\right)^m
\tag{5}
\]

is entrywise nonnegative.

**Lemma.** If an effective integral divisor \(E\) is numerically equivalent to \(\sum_i x_iR_i\), with \(x_i\in\mathbf Q\), then \(E\) is supported on the \(R_i\) and each \(x_i\) is its integral multiplicity there.

**Proof.** Write

\[
E=\sum_i e_iR_i+M,
\tag{6}
\]

where \(e_i\) are nonnegative integers and the effective divisor \(M\) contains none of the \(R_i\). Set \(m_i=MR_i\ge0\). Intersecting the numerical equivalence with the \(R_i\) gives

\[
C(e-x)=m.
\tag{7}
\]

Equation (5) implies \(e-x\ge0\) componentwise. Intersecting with an ample class \(H\) now gives

\[
HM=\sum_i(x_i-e_i)HR_i\le0.
\tag{8}
\]

Ample positivity forces \(M=0\). Equation (7) then gives \(e=x\), proving the assertion. \(\square\)

## Fractional part

Write

\[
a=u+v,
\qquad v_i=\lfloor a_i\rfloor\in\mathbf Z_{\ge0},
\qquad 0\le u_i<1.
\tag{9}
\]

Assume throughout the proof of the theorem that \(u\ne0\). The class

\[
U=N-\sum_i v_iR_i=\sum_i u_iR_i
\tag{10}
\]

is integral in \(\operatorname{NS}(S)\). Define

\[
q=Cu,
\qquad k_0=u^TCu=-U^2,
\qquad t_0=\sum_i u_i.
\tag{11}
\]

Every \(q_i\) is integral, because \(q_i=-UR_i\). Also,

\[
q_i=2u_i-\sum_{j\ne i}(R_iR_j)u_j<2,
\qquad\text{so}\qquad q_i\le1.
\tag{12}
\]

The even K3 lattice and positive definiteness of \(C\) make \(k_0\) a positive even integer. In fact \(k_0\ne2\). If \(U^2=-2\), K3 Riemann–Roch gives an effective divisor in one of the classes \(U,-U\). Since \(JU=\sum_i u_iJR_i>0\), the class \(-U\) cannot be effective. The negative-span effectivity lemma would then make every \(u_i\) integral, contradicting \(u\ne0\) and \(0\le u_i<1\).

Thus (11)–(12) give the key estimate

\[
4\le k_0=\sum_i u_iq_i\le\sum_i u_i=t_0.
\tag{13}
\]

If \(t<7\), equation (13) implies

\[
\sum_i v_i=t-t_0<3,
\qquad\text{hence}\qquad \sum_i v_i\le2.
\tag{14}
\]

This reduces the proof to three forms of the integral part \(v\), without enumerating the root configuration.

## Coefficient estimate

Put \(j_i=JR_i\), so each \(j_i\) is an integer at least one. Since \(A\) has a reduced effective representative, every root curve satisfies

\[
AR_i\ge-2.
\tag{15}
\]

Indeed, the intersection is nonnegative if \(R_i\) is not a component of the representative; if it is a component, its multiplicity is one and the remaining components meet it nonnegatively.

Consider the quantity

\[
\begin{aligned}
\Delta
&=-N^2-2JN\\
&=k_0-2j\mathbin{\cdot}u
+2v\mathbin{\cdot}(q-j)+v^TCv.
\end{aligned}
\tag{16}
\]

The desired inequality is \(\Delta\le0\), because

\[
A^2=J^2-\Delta.
\tag{17}
\]

### At most one unit

If \(v=0\) or \(v=e_i\), then \(v^TCv\le2\). Using \(j_i\ge1\), \(q_i\le1\), and \(k_0\le t_0\), equation (16) gives

\[
\Delta\le k_0-2t_0+2\le-t_0+2<0.
\tag{18}
\]

Here \(e_i\) denotes the \(i\)-th coordinate vector.

### Two distinct units

If \(v=e_i+e_j\) with \(i\ne j\), then

\[
v^TCv=4+2C_{ij}\le4.
\tag{19}
\]

The same estimate gives

\[
\Delta\le k_0-2t_0+4\le-t_0+4\le0.
\tag{20}
\]

### Two units at one vertex

If \(v=2e_i\), then \((Ca)_i=q_i+4\). Reducedness (15) yields

\[
j_i-q_i-4=AR_i\ge-2,
\qquad j_i\ge q_i+2.
\tag{21}
\]

Set \(\delta=\max(0,q_i+1)\). Then \(j_i\ge1+\delta\), while all other \(j_j\ge1\). Substituting this into (16) gives

\[
\Delta\le k_0-2t_0
+4q_i+4-2\delta(u_i+2).
\tag{22}
\]

The final three terms in (22) are nonpositive. More explicitly, they are at most zero when \(q_i\le-1\), equal \(-2u_i\) when \(q_i=0\), and equal \(-4u_i\) when \(q_i=1\). These are all possibilities by (12). Therefore

\[
\Delta\le k_0-2t_0\le-t_0<0.
\tag{23}
\]

The cases (18), (20), and (23) exhaust (14). Equation (17) proves (4), and hence the theorem. \(\square\)

## Scope

The integrality of the whole class \(N\) is essential to the proof: it makes the fractional part \(U\) an integral K3 lattice class, so that evenness and Riemann–Roch yield (13). In a general Zariski decomposition \(N=P+R\), the negative part \(R\) need not be an integral Néron–Severi class, even when \(N\) is integral. The theorem therefore applies directly to the case \(P=0\), \(N=R\); it cannot be applied to the fractional coefficients of an arbitrary negative part without first establishing its integrality.

The reducedness assumption on \(A\) is used in (21). Omitting it would remove the estimate controlling a coefficient with two integral units. No assumption that the root lattice is primitive, and no list of even sets or ADE discriminant groups, enters the argument.
