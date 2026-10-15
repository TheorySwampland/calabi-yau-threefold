# Root coefficient sum below eight

Date: 2026-10-16. Status: proved for an integral class supported on a negative-definite K3 root configuration. Under a reduced nonpositive center sum, a root coefficient sum less than eight forces exactly the Nikulin configuration already realized locally at coefficient sum seven. The proof permits arbitrary positive integral degrees of the roots; it does not assume these degrees equal one in advance.

## Statement

Let \(S\) be a projective K3 surface, let \(J\) be an integral ample divisor, and let \(R_1,\ldots,R_r\) be distinct smooth rational curves with negative-definite intersection matrix. Suppose that an integral Néron–Severi class has the expression

\[
N=\sum_i a_iR_i,
\qquad a_i\in\mathbf Q_{>0},
\qquad t=\sum_i a_i<8.
\tag{1}
\]

If \(A=J+N\) has a reduced effective representative and \(A^2\le0\), then, after relabeling,

\[
\begin{gathered}
r=8,\qquad R_iR_j=0\quad(i\ne j),\\
N=\frac32(R_1+R_2+R_3)+\frac12(R_4+\cdots+R_8),\\
U=\frac12\sum_{i=1}^8R_i\in\operatorname{NS}(S).
\end{gathered}
\tag{2}
\]

In particular,

\[
t=7,\qquad J^2=2,\qquad JR_i=1\quad\text{for all }i,
\qquad N^2=-16,\qquad A^2=0.
\tag{3}
\]

There is no case in which all the coefficients \(a_i\) are integral. The configuration (2) is locally attainable by [the four-center construction](k3-local-pseudoeffective-normal-example.md). The theorem classifies the displayed root configuration, not the entire Néron–Severi lattice.

## Common inequality

Put

\[
C_{ij}=-R_iR_j,\qquad j_i=JR_i\ge1,
\qquad \Delta=-N^2-2JN,
\qquad A^2=J^2-\Delta.
\tag{4}
\]

The matrix \(C\) is positive definite, with diagonal entries two and nonpositive off-diagonal entries. Its two-by-two principal minors give \(R_iR_j\in\{0,1\}\). Thus the roots define a simple intersection graph. Reducedness gives

\[
AR_i=j_i-(Ca)_i\ge-2.
\tag{5}
\]

Indeed, an absent component has nonnegative intersection with \(A\); a component that occurs has coefficient one, its own square is \(-2\), and the other components contribute nonnegatively.

## Integral coefficient

We first prove the stronger conclusion

\[
a_i\in\mathbf Z_{>0},\quad \sum_i a_i\le7
\quad\Longrightarrow\quad \Delta\le0.
\tag{6}
\]

Write \(q=Ca\), and let \(s_i=\sum_{k\sim i}a_k\), so that \(q_i=2a_i-s_i\). By (5), \(j_i\ge\max(1,q_i-2)\), and therefore

\[
\Delta\le\sum_i a_i\phi(q_i),
\qquad \phi(q)=\min(q-2,4-q).
\tag{7}
\]

For integral \(q\), the only positive value of \(\phi(q)\) occurs at \(q=3\), where it equals one.

If \(a_i=1\), its contribution in (7) is \(-s_i\). A weight-two vertex contributes positively only when \(s_i=1\), in which case its contribution is two and it has exactly one neighbor, of weight one. The latter vertex's contribution includes \(-2\) from this edge. Assign that summand to the positive weight-two vertex. All such assignments use separate edge contributions, even if several vertices share a neighbor. This proves (6) when all weights are at most two.

Suppose next that a vertex has weight \(m\ge4\). The total weight of all other vertices is at most \(7-m\), so

\[
q_i\ge2m-(7-m)=3m-7\ge5.
\tag{8}
\]

Its contribution in (7) is at most \(-4\). The remaining total weight is at most three. A remaining weight-three vertex cannot have a positive contribution, since its neighbor weight sum is either zero or at least four. Otherwise at most one positive weight-two vertex remains, contributing at most two; all weight-one contributions are nonpositive. Thus the entire sum in (7) is nonpositive.

It remains to consider maximum weight three. If there is exactly one weight-three vertex, its contribution can be positive only when its neighbor weight sum is three. The neighbor weights are then \((2,1)\) or \((1,1,1)\). An edge to a weight-one neighbor contributes \(-3\) at that neighbor, canceling the positive contribution three. A weight-two neighbor of the weight-three vertex has neighbor weight sum at least three, so it is not positive. Any other positive weight-two contribution is canceled by its own edge to a weight-one vertex as above. No negative edge contribution is used twice.

Two weight-three vertices use weight six, leaving at most one weight-one vertex. If the two weight-three vertices are not adjacent, each has neighbor weight sum at most one and contributes nonpositively. If they are adjacent and no further vertex occurs, then

\[
\Delta=18-6(j_1+j_2).
\tag{9}
\]

If \(j_1=j_2=1\), both intersections \(AR_1,AR_2\) equal \(-2\), forcing both curves to occur in the reduced representative of \(A\). Their mutual intersection would then give \(AR_1\ge-1\), a contradiction. Hence \(j_1+j_2\ge3\), proving \(\Delta\le0\).

Finally, suppose the weights are \((3,3,1)\) and the weight-three vertices are adjacent. If the weight-one vertex meets exactly one of them, then \(-N^2=14\), so \(\Delta\le14-2\sum_i a_i=0\). If it meets both, the three roots form a triangle, whose intersection matrix is not negative definite. If it meets neither, then

\[
q=(3,3,2),
\qquad \Delta=20-6(j_1+j_2)-2j_3.
\tag{10}
\]

The same reducedness argument gives \(j_1+j_2\ge3\); together with \(j_3\ge1\), it yields \(\Delta\le0\). This exhausts the integral case and proves (6). Consequently \(A^2\ge J^2>0\), which contradicts the hypothesis of the theorem.

## Fractional coefficient

Assume now that at least one \(a_i\) is nonintegral. Decompose the coefficient vector into fractional and integral parts:

\[
a=u+v,\qquad 0\le u_i<1,\qquad v_i\in\mathbf Z_{\ge0},
\qquad U=\sum_i u_iR_i=N-\sum_i v_iR_i.
\tag{11}
\]

The class \(U\) is integral and nonzero. Set

\[
q=Cu,\qquad p=Cv,
\qquad k_0=u^TCu=-U^2,
\qquad t_0=\sum_i u_i,
\qquad V=\sum_i v_i.
\tag{12}
\]

The entries of \(q\) are integers because \(U\) is integral. The fractional coefficient bounds give \(q_i<2\), hence \(q_i\le1\).

By [the negative-span effectivity lemma](k3-fractional-root-mass.md), a nonzero integral class with fractional coefficients in a negative-definite root span cannot have square \(-2\): Riemann–Roch would make it effective, but every effective integral divisor in that span has integral root multiplicities. The even K3 lattice and positive definiteness therefore give

\[
4\le k_0=\sum_i u_iq_i\le t_0,
\qquad JU=\sum_i j_i u_i\ge t_0.
\tag{13}
\]

Since \(t=t_0+V<8\) and \(V\) is an integer,

\[
V\le3.
\tag{14}
\]

At each vertex, \(j_i\ge1\ge q_i\), while (5) gives \(j_i\ge p_i+q_i-2\). Consequently

\[
p_i+2q_i-2j_i
\le\min(p_i,4-p_i)
\le2.
\tag{15}
\]

Expanding \(\Delta\) and applying (13)–(15),

\[
\begin{aligned}
2\le J^2\le\Delta
&=k_0-2JU+\sum_i v_i(p_i+2q_i-2j_i)\\
&\le k_0-2JU+2V\\
&\le6-t_0\\
&\le2.
\end{aligned}
\tag{16}
\]

Here \(J^2\ge2\) follows from ampleness and the even K3 lattice. Every inequality in (16) is an equality. Thus

\[
J^2=2,\qquad A^2=0,\qquad
k_0=t_0=JU=4,\qquad V=3.
\tag{17}
\]

The equalities \(k_0=t_0\) and \(JU=t_0\) imply

\[
u_i>0\quad\Longrightarrow\quad q_i=j_i=1.
\tag{18}
\]

If \(v_i>0\), equality also holds throughout (15). It forces \(p_i=2\) and \(q_i=j_i\). Since \(q_i\le1\le j_i\), both equal one. An index with \(u_i=0\) instead has \(q_i=-\sum_{k\ne i}(R_iR_k)u_k\le0\). Hence

\[
v_i>0\quad\Longrightarrow\quad u_i>0,\quad p_i=2.
\tag{19}
\]

If two roots in the support of \(u\) met, equation (18) would give

\[
1\le2u_i-u_j,\qquad 1\le2u_j-u_i,
\tag{20}
\]

and thus \(u_i+u_j\ge2\), contrary to \(u_i,u_j<1\). Therefore these roots are pairwise disjoint. Equation (18) now gives \(u_i=1/2\), and \(t_0=4\) gives exactly eight of them. By (19), every positive \(v_i\) lies on one of these eight roots and satisfies \(2v_i=p_i=2\). Since \(V=3\), exactly three coefficients are upgraded from \(1/2\) to \(3/2\). This proves (2) and (3).

## Scope

The integral argument proves more than needed for the main theorem: its root estimates remain valid if \(A=J+P+R\), where \(P\) is nef and \(PR_i=0\), and the coefficients of \(R\) are integral with sum at most seven. The intersections \(AR_i=j_i-(Ca)_i\) and the reducedness argument are unchanged, so

\[
A^2=J^2+2JP+P^2-\bigl(-R^2-2JR\bigr)\ge J^2>0.
\tag{21}
\]

The fractional proof above specifically uses that the class supported on the roots is integral. For a general Zariski decomposition \(N=P+R\), integrality of \(N\) does not by itself make \(R\) integral. That nonzero-nef-part case requires the separate elliptic argument. Within the vanishing-nef-part case, (1) is fully classified without assuming a Fano index, a prescribed root degree, or an ADE table.
