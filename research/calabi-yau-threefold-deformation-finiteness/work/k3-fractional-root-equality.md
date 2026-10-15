# Fractional root equality

Date: 2026-10-16. Status: a complete equality classification at fractional root mass seven. This note refines the threshold in [Fractional root mass](k3-fractional-root-mass.md); it does not assert uniqueness of the ambient Néron–Severi lattice.

## Statement

Let \(S\) be a projective K3 surface, let \(R_1,\ldots,R_r\) be distinct smooth rational curves with negative-definite intersection matrix, and let \(J\in\operatorname{NS}(S)\) be integral and ample. Suppose that

\[
JR_i=1\quad\text{for every }i,
\qquad J^2=2,
\qquad N=\sum_{i=1}^r a_iR_i\in\operatorname{NS}(S),
\qquad a_i\in\mathbf Q_{>0}.
\tag{1}
\]

Assume that at least one coefficient \(a_i\) is nonintegral, that the class \(A=J+N\) has a reduced effective representative, and that

\[
A^2=0,
\qquad \sum_i a_i=7.
\tag{2}
\]

**Theorem.** There are exactly eight curves in the support of \(N\), they are pairwise disjoint, and after relabeling their coefficients are

\[
a_1=a_2=a_3=\frac32,
\qquad a_4=\cdots=a_8=\frac12.
\tag{3}
\]

In particular, their half-sum is an integral Néron–Severi class:

\[
U=\frac12(R_1+\cdots+R_8)\in\operatorname{NS}(S).
\tag{4}
\]

Thus the fractional support is an even set of eight disjoint roots, and exactly three roots carry one additional integral unit. The assertion classifies the support and coefficients under (1)–(2), without requiring the root lattice or its saturation to equal the full Néron–Severi lattice.

## Fractional part

Set \(C_{ij}=-R_iR_j\), so \(C\) is positive definite, \(C_{ii}=2\), and \(C_{ij}\le0\) for \(i\ne j\). Write

\[
a=u+v,
\qquad v_i=\lfloor a_i\rfloor,
\qquad 0\le u_i<1,
\qquad U=\sum_i u_iR_i.
\tag{5}
\]

Here \(u\ne0\), and \(U\) is integral because both \(N\) and \(\sum_i v_iR_i\) are integral. Define

\[
q=Cu,
\qquad p=Cv,
\qquad k_0=u^TCu=-U^2,
\qquad t_0=\sum_i u_i,
\qquad V=\sum_i v_i=7-t_0.
\tag{6}
\]

The entries \(q_i=-UR_i\) are integers and satisfy

\[
q_i=2u_i-\sum_{j\ne i}(R_iR_j)u_j<2,
\qquad q_i\le1.
\tag{7}
\]

The fractional-part estimate from [Fractional root mass](k3-fractional-root-mass.md) gives

\[
4\le k_0\le t_0.
\tag{8}
\]

For completeness, positive definiteness and the even K3 lattice make \(k_0\) a positive even integer. If \(k_0=2\), Riemann–Roch and \(JU=t_0>0\) make \(U\) effective. An effective integral divisor in the negative span of the \(R_i\) has integral root multiplicities, contradicting (5). Indeed, writing such a divisor as \(E=\sum_i e_iR_i+M\), with \(M\) containing none of the \(R_i\), gives \(C(e-u)=(MR_i)_i\ge0\). The inverse of a positive-definite matrix with nonpositive off-diagonal entries is entrywise nonnegative, so \(e-u\ge0\); intersecting with an ample class forces \(M=0\) and hence \(e=u\). This excludes \(k_0=2\). Finally, (7) gives \(k_0=\sum_i u_iq_i\le t_0\).

## Equality estimate

Since \(A\) has a reduced effective representative, \(AR_i\ge-2\). Using \(JR_i=1\), this becomes

\[
p_i+q_i=(Ca)_i\le3.
\tag{9}
\]

Equations (7) and (9) imply the pointwise bound

\[
p_i+2q_i-2
\le\min\{p_i,4-p_i\}
\le2.
\tag{10}
\]

Put \(K=-N^2=a^TCa\). Conditions (1)–(2) give \(K=J^2+2JN=16\), so

\[
\begin{aligned}
2=K-2\sum_i a_i
&=k_0-2t_0+\sum_i v_i(p_i+2q_i-2)\\
&\le k_0-2t_0+2V\\
&\le14-3t_0\\
&\le2.
\end{aligned}
\tag{11}
\]

Every inequality in (11) is therefore an equality. In particular,

\[
k_0=t_0=4,
\qquad V=3,
\qquad q_i=1\quad\text{whenever }u_i>0.
\tag{12}
\]

The last assertion follows from \(k_0=t_0\), because each summand \(u_i(1-q_i)\) is nonnegative. Moreover, if \(v_i>0\), equality must hold throughout (10). The unique value of \(p_i\) for which \(\min\{p_i,4-p_i\}=2\) is \(p_i=2\), and then equality gives \(q_i=1\). Thus

\[
v_i>0\Longrightarrow p_i=2,\ q_i=1
\Longrightarrow u_i>0.
\tag{13}
\]

For the second implication, if \(u_i=0\), then \(q_i=-\sum_{j\ne i}(R_iR_j)u_j\le0\), a contradiction. Hence the integral part has no support outside the fractional part.

## Root support

Suppose that two roots \(R_i,R_j\) in the support of \(u\) meet. Since their intersection is a positive integer, (7) and (12) give

\[
1=q_i\le2u_i-u_j,
\qquad
1=q_j\le2u_j-u_i.
\tag{14}
\]

Adding these inequalities gives \(u_i+u_j\ge2\), contradicting \(u_i,u_j<1\). Therefore all roots in the support of \(u\) are pairwise disjoint. Equation (12) now gives \(2u_i=1\) at every such root. Since \(t_0=4\), there are exactly eight of them.

By (13), these eight roots also contain the support of \(v\). Thus, at any root with \(v_i>0\), pairwise disjointness and (13) give \(2v_i=p_i=2\). Consequently every positive \(v_i\) equals one, and \(V=3\) gives exactly three such roots. Since every \(a_i\) was assumed positive, there are no additional roots in the support of \(N\). This proves (3)–(4). \(\square\)

## Geometric form

Set \(P=J+U\). The forced configuration gives

\[
P^2=6,
\qquad PR_i=0\quad(1\le i\le8),
\qquad A=P+R_1+R_2+R_3.
\tag{15}
\]

The class \(P\) is nef: it has zero intersection with the eight roots, while every other irreducible curve \(T\) satisfies \(PT=JT+\tfrac12\sum_i R_iT>0\). In every reduced effective representative of \(A\), the three curves \(R_1,R_2,R_3\) occur as isolated components, because \(AR_i=-2\) for \(i=1,2,3\). Removing them leaves a reduced effective representative of the nef class \(P\), with square six. These conclusions concern the forced divisor configuration; further classes may occur in \(\operatorname{NS}(S)\).

## Four-center lift obstruction

Suppose that the residual representative of \(P\) is one smooth irreducible center. Then the first block has exactly the four centers \(P,R_1,R_2,R_3\), as in [the actual local construction](k3-local-pseudoeffective-normal-example.md). Its restriction span is

\[
W=\langle J,P,R_1,R_2,R_3\rangle_{\mathbf Q}
=\langle P,U,R_1,R_2,R_3\rangle_{\mathbf Q}.
\tag{16}
\]

Consider either of the opposite equality degree patterns

\[
(i,H^2)=(2,40)\quad\text{or}\quad(3,54),
\qquad HR_j=i\quad(1\le j\le8).
\tag{17}
\]

No rational class \(H\) with these intersections belongs to \(W\). Indeed, write \(H=aP+bU+\sum_{j=1}^3c_jR_j\). Its intersections with \(R_4,\ldots,R_8\) give \(b=-i\), and those with \(R_1,R_2,R_3\) then give \(c_j=0\). Thus

\[
H=aP-iU,
\qquad H^2=6a^2-4i^2.
\tag{18}
\]

The two possibilities in (17) would require \(a^2=28/3\) or \(a^2=15\), respectively, neither of which is a rational square. Therefore the actual four-center example cannot satisfy the opposite-polarization lift condition in these equality patterns. Any remaining realization with such a lift must have more than one center in the residual square-six divisor; the root configuration classification alone does not exclude those decompositions.
