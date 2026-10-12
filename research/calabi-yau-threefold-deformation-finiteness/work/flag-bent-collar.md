# A positive collar with an arbitrary core bend

Date: 2026-10-12. Status: an explicit integral regular lifting of the entire first flag collar for every length \(L\ge2\) and every integral horizontal bend vector. The proof gives a normal toric local deformation of that collar. It leaves the farther exterior unchanged and does not construct a global Calabi–Yau smoothing.

## Result

The one-bend phenomenon of [flag-bend.md](flag-bend.md) extends through all eighteen outer tetrahedra of the first collar, after using the alternative ring from [flag-affine.md](flag-affine.md). The bend vector can be any \(w\in\mathbf Z^2\). There is an explicit integral height whose affine interpolant on every collar tetrahedron lies strictly below every other collar vertex.

In particular, positive smoothing orders, primitive tetrahedral polarization, and normal toric algebraic gluing on this whole collar impose no bound on \(w\). The construction does not modify the upper endpoint or the four outer vertices, so it does not resolve an attachment obstruction depending only on those vertices.

## Coordinate

Put \(n=L-1\ge1\), and use the ring

\[
(v_0,\ldots,v_5)=((1,0),(0,1),(-1,2),(0,-1),(1,-1),(2,-1)),
\qquad r_i=(v_i,0).
\tag{1}
\]

The core and outer vertices are

\[
\begin{aligned}
p_0&=(w,-1),&q_k=p_{k+1}&=(0,0,k),\quad0\le k\le n,\\
A_1&=(-1,2,1),&A_2&=(2,-1,1),\\
B_1&=(1,1,0),&B_2&=(0,-2,0).
\end{aligned}
\tag{2}
\]

The labels are \(A_1=b_2\), \(A_2=b_{21}\), \(B_1=a_2\), and \(B_2=a_6\). As before,

\[
A(i)=\begin{cases}A_1&i=0,1,2,\\A_2&i=3,4,5,\end{cases}
\qquad
B(i)=\begin{cases}B_1&i=5,0,1,\\B_2&i=2,3,4.\end{cases}
\tag{3}
\]

For each ring edge \(\{r_i,r_{i+1}\}\), join it to the consecutive pairs in the cyclic list

\[
p_0,q_0,q_1,\ldots,q_n,A(i),B(i).
\tag{4}
\]

These are precisely the \(6L+18\) collar tetrahedra. All belong entirely to \(z\ge0\) or entirely to \(z\le0\). Varying \(w\) applies the integral piecewise linear homeomorphism

\[
\Phi_w(x,z)=\begin{cases}(x-zw,z)&z\le0,\\ (x,z)&z\ge0\end{cases}
\tag{5}
\]

to the configuration with \(w=0\). It is affine with determinant one on every tetrahedron. The sole core bend is

\[
p_0+p_2-2p_1=(w,0).
\tag{6}
\]

For a direct volume check, let \(\ell_i\) be the primitive integral covector with \(\ell_i(v_i)=\ell_i(v_{i+1})=1\). In the ring-edge quotient coordinates \((1-\ell_i(x),z)\), (4) becomes

\[
(1-\ell_i(w),-1),(1,0),(1,1),\ldots,(1,n),(0,1),(-1,0).
\tag{7}
\]

Every consecutive determinant is one, including the closing pair. Thus the coherent tetrahedron determinants are one for every \(w\). These rays also form a complete fan. The global strict support proved below supplies an embedding of the whole collar, not merely individual quotient fans.

## Height formula

The following fixed covectors and vectors will be used:

\[
\begin{aligned}
(\ell_0,\ldots,\ell_5)
&=((1,1),(1,1),(-3,-1),(0,-1),(0,-1),(1,1)),\\
(\beta_0,\ldots,\beta_5)
&=((0,0),(-1,0),(-9,-4),(-2,-4),(-1,-3),(0,-1)),\\
\epsilon&=(1,0,0,1,0,0),&d&=(0,1,0,0,2,1).
\end{aligned}
\tag{8}
\]

Set

\[
P=\frac{n(n+1)}2,\qquad
N=\frac{(n+1)(n+2)}2=\frac{L(L+1)}2,
\qquad
\alpha_i=n+\epsilon_i,\quad\gamma_i=N+d_i,
\tag{9}
\]

and write \(s_i(x)=\ell_i(x)-1\). Define

\[
C=1+\max\bigl(\{0\}\cup
\{\beta_i(w),\ \beta_i(w)+\gamma_i s_i(w):0\le i<6\}\bigr).
\tag{10}
\]

The preliminary integral height is

\[
\begin{aligned}
(H(r_0),\ldots,H(r_5))&=(0,0,1,4,2,1),\\
H(q_k)&=\frac{k(k-1)}2,&H(p_0)&=C,\\
H(A_1)=H(A_2)&=L,&H(B_1)&=N,\quad H(B_2)=N+8.
\end{aligned}
\tag{11}
\]

Finally put

\[
S=\max\{1,s_3(w),s_4(w),s_5(w)\},\qquad M=nS+1,
\qquad H^*(v)=M H(v)+\mathbf 1_{\{v=A_2\}}.
\tag{12}
\]

All these quantities are integers. For the simple nonzero bend \(w=(1,0)\), they reduce to \(C=1\), \(S=1\), and \(M=L\).

## Supporting plane

Every tetrahedral affine interpolant of \(H\) has the form

\[
F(x,z)=\beta_i(x)+a\,s_i(x)+b z.
\tag{13}
\]

The five tetrahedron types, besides their two ring vertices, have these coefficients:

| Remaining pair | Range | \(a\) | \(b\) |
| --- | --- | --- | --- |
| \(q_k,q_{k+1}\) | \(0\le k<n\) | \(k(k+1)/2\) | \(k\) |
| \(q_n,A(i)\) | all \(i\) | \(P+n\epsilon_i\) | \(\alpha_i\) |
| \(A(i),B(i)\) | all \(i\) | \(\gamma_i\) | \(\alpha_i\) |
| \(p_0,q_0\) | all \(i\) | \(0\) | \(\beta_i(w)-C\) |
| \(B(i),p_0\) | all \(i\) | \(\gamma_i\) | \(\beta_i(w)+\gamma_i s_i(w)-C\) |

The first three are called upper tetrahedra. They satisfy

\[
0\le a\le\gamma_i,\qquad b\ge0.
\tag{14}
\]

The last two are lower tetrahedra. By (10), their coefficients satisfy \(b\le-1\).

The fixed ring-height data satisfy

\[
s_i(v_j)\le0,
\qquad
H(r_j)-\beta_i(v_j)\begin{cases}=0&j=i,i+1,\\\ge1&j\ne i,i+1.\end{cases}
\tag{15}
\]

Thus every ring vertex outside any of these tetrahedra has strictly positive residual \(H-F\).

For the other exterior vertices, denote by \(\overline A(i)\) and \(\overline B(i)\) the other vertex of the same letter. Direct substitution gives

\[
\begin{aligned}
H(A(i))-\beta_i(A(i)_{xy})&=\alpha_i,&s_i(A(i)_{xy})&=0,\\
H(B(i))-\beta_i(B(i)_{xy})&=\gamma_i,&s_i(B(i)_{xy})&=1,\\
H(\overline A(i))-\beta_i(\overline A(i)_{xy})&=\alpha_i+c_i,&s_i(\overline A(i)_{xy})&=-t_i,\\
H(\overline B(i))-\beta_i(\overline B(i)_{xy})&=N+g_i,&s_i(\overline B(i)_{xy})&=-u_i,
\end{aligned}
\tag{16}
\]

where

\[
\begin{aligned}
c&=(0,3,15,6,6,3),&t&=(0,0,6,3,3,0),\\
g&=(8,8,13,6,4,6),&u&=(3,3,5,2,2,3).
\end{aligned}
\tag{17}
\]

These finite identities, together with the next inequalities, establish support against every vertex.

## Upper support

At \(p_0\), (10) and (14) give

\[
F(p_0)=\beta_i(w)+a s_i(w)-b
\le\max\{\beta_i(w),\beta_i(w)+\gamma_i s_i(w)\}
\le C-1.
\tag{18}
\]

For an upper core tetrahedron with index \(k\), its residual at \(q_l\) is

\[
\frac{(l-k)(l-k-1)}2,
\tag{19}
\]

positive except at the two vertices of the tetrahedron. With \(T_k=k(k+1)/2\), its four exterior residuals are

\[
\alpha_i-k,\qquad
\gamma_i-T_k,\qquad
\alpha_i+c_i+t_iT_k-k,\qquad
N+g_i+u_iT_k.
\tag{20}
\]

All are positive for \(0\le k<n\).

For a top tetrahedron \(\{r_i,r_{i+1},q_n,A(i)\}\), its axis residual is

\[
H(q_l)-F(q_l)=\frac{(n-l)(n-l+2\epsilon_i+1)}2,
\tag{21}
\]

which is positive for \(l<n\). Its residual at \(B(i)\) is

\[
\gamma_i-(P+n\epsilon_i)=n(1-\epsilon_i)+1+d_i\ge1.
\tag{22}
\]

For a middle tetrahedron \(\{r_i,r_{i+1},A(i),B(i)\}\), its axis residual is

\[
\frac{l(l-1)}2+\gamma_i-\alpha_i l.
\tag{23}
\]

This decreases on \(0\le l\le n\), with minimum (22). For either a top or a middle tetrahedron, its residuals at the other two exterior vertices are

\[
c_i+t_i a,\qquad N+g_i+u_i a.
\tag{24}
\]

The latter is positive. The former is positive except for \(i=0\), when it is zero. Together with (15) and (18), this exhausts the upper support inequalities.

## Lower support

For a lower tetrahedron, \(a\) is either zero or \(\gamma_i\), and \(b\le-1\). At \(q_l\) its residual is

\[
\frac{l(l-1)}2+a-bl.
\tag{25}
\]

This is positive except when \(a=0,l=0\), the included vertex \(q_0\). Its residuals at the two \(A\)-vertices are

\[
\alpha_i-b,\qquad\alpha_i+c_i+t_i a-b,
\tag{26}
\]

both positive. Since the \(B\)-vertices lie in \(z=0\), their residuals are \(\gamma_i-a\) and \(N+g_i+u_i a\). The first vanishes exactly when \(B(i)\) belongs to the lower tetrahedron; otherwise it is positive. The second is always positive. Ring vertices were handled by (15), and \(p_0\) belongs to the tetrahedron.

Therefore every lower nonfacet residual is an integer at least one. In the entire collar, the only nonfacet zero residuals are

\[
\begin{aligned}
\sigma&=\{r_0,r_1,q_n,A_1\},&v&=A_2,\\
\sigma&=\{r_0,r_1,A_1,B_1\},&v&=A_2.
\end{aligned}
\tag{27}
\]

## Strictness

If \(A_2\notin\sigma\), (12) scales every residual by \(M\), and increases the residual at \(A_2\) by one. This removes (27).

If \(A_2\in\sigma\), then \(\sigma\) is a top or middle tetrahedron with \(i=3,4,5\). The barycentric coefficient of \(A_2\) is respectively

\[
\lambda_{A_2}(x,z)=n s_i(x)+z
\qquad\text{or}\qquad
\lambda_{A_2}(x,z)=z.
\tag{28}
\]

Every collar vertex \(v\notin\sigma\) satisfies \(\lambda_{A_2}(v)\le nS\). For a top tetrahedron, the base ring vertices have nonpositive coefficient, the \(B\)-vertices have coefficient at most \(n\), the axis vertices have coefficient \(l-n\le0\), the other \(A\)-vertex has coefficient at most one, and

\[
\lambda_{A_2}(p_0)=n s_i(w)-1\le nS-1.
\]

For a middle tetrahedron the assertion follows from \(-1\le z\le n\). Consequently

\[
H^*(v)-F_\sigma^*(v)
=M\bigl(H(v)-F_\sigma(v)\bigr)-\lambda_{A_2}(v)
\ge M-nS=1.
\tag{29}
\]

This proves strict global support for every collar tetrahedron, for every \(L\ge2\) and every \(w\in\mathbf Z^2\). Lower facets project with disjoint interiors and meet along their common vertex faces, so the developed collar is embedded. It is a regular unimodular subcomplex of the lower subdivision of the full vertex configuration.

## Normal local family

The saturated semigroup construction of [flag-collar-height.md](flag-collar-height.md) applies to this new configuration and \(H^*\). Each collar cell is a unit lattice tetrahedron with an integral supporting plane. Its corresponding central component is a reduced \(\mathbf P^3\), with the primitive polarization \(\mathcal O_{\mathbf P^3}(1)\). Remove the horizontal toric boundary and the central components indexed by lower cells outside the collar. The result is a normal algebraic flat family on the collar interior, with smooth nearby fiber \((\mathbf C^*)^3\).

For each interior triangle, the unit affine relation has coefficients summing to two. Its rational monomial node coefficient therefore has degree two and no residual divisor away from coordinate lines. The order is the positive integer height bend supplied by (29). These statements hold simultaneously because the charts come from one toric construction.

At the actual bend face \(\{q_0,r_i,r_{i+1}\}\), write \(w=\kappa_i v_i+\mu_i v_{i+1}\). Then

\[
p_0+q_1=(2-\kappa_i-\mu_i)q_0+\kappa_i r_i+\mu_i r_{i+1}.
\tag{30}
\]

The node monomial and smoothing order are

\[
q_i=X_{q_0}^{2-\kappa_i-\mu_i}X_{r_i}^{\kappa_i}X_{r_{i+1}}^{\mu_i},
\qquad m_i=M\bigl(C-\beta_i(w)\bigr)\ge M>0.
\tag{31}
\]

Thus arbitrarily large integral bend vectors remain compatible with positive integral orders on the full first collar. The associated node monomials may have negative boundary exponents, as permitted by the intrinsic rational degree-two parameter.

## Attachment limit

Changing \(w\) in this construction moves only \(p_0\). It leaves \(q_n=p_L\), the ring, and \(A_1,A_2,B_1,B_2\) fixed. Any necessary exterior-band condition involving only those fixed data is therefore unchanged. In particular, this family does not remove the previously derived obstruction for its displayed farther-band data. A successful global attachment must alter additional collar parameters or use a different development.

The normal toric family here supplies a local first-collar model. It is not a smoothing of the full flag sphere and has no asserted global Calabi–Yau compactification.

## Calculation record

Exact rational arithmetic checked all vertex–tetrahedron residuals for \(w=(1,0)\) and \(L=2,3,4,10,100\), and for \((L,w)=(2,(2,-3)),(3,(-5,4)),(10,(10,10)),(2,(0,0))\). Before the final perturbation there were exactly the two incidences (27); afterward the minimum nonfacet residual was one. The proof (13)–(29) establishes the result for all parameters independently of these checks.
