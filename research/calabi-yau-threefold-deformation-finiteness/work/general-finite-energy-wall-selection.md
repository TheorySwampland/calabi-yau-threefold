# Finite wall energy with an integral cubic

Date: 2026-10-23.

Status: a formal obstruction to numerical boundary selection, with a complete construction below. It is not a Calabi–Yau construction and does not decide deformation finiteness. Independent mathematical review remains pending.

Continuation: [uniform divisor positivity at an actual wall limit](general-log-pole-wall-positivity.md) obtains a bilinear inequality on the full pseudoeffective cone from a uniform estimate for arbitrary reduced effective divisors. The actual-wall application separately assumes finite second mixed wall moment, \(\operatorname{vol}(D+tH)=o(t)\), and \(\mu(D)=0\); finite wall energy alone still does not give nef attainment.

Subsequent update: [the global cone theorem](general-global-chamber-selection.md) proves a mixed inequality against the entire pseudoeffective cone. It rules out using the full Chern-positive cone constructed here as a geometric pseudoeffective or movable cone, even after adding marked models. A narrower compatible cone remains possible; the sector construction itself and its stated numerical properties are unchanged.

## Result

The [preceding Hodge argument](general-cubic-wall-attainment.md) isolates finite full second wall energy as one remaining case. The earlier [rank-four lattice example](general-zero-envelope-attainment.md#a-higher-rank-lattice-obstruction) satisfied Chern transport and positivity but did not have an intersection cubic. The construction here adds an integral cubic on every chamber, exact cubic flop transport, all line-bundle Riemann–Roch congruences, and the full Hodge signature at every point of the approaching ray.

More precisely, there are a rank-four curve lattice \(L\), primitive wall vectors \(\beta_n\in L\), an integral interior divisor \(H\in L^\vee\), an algebraic divisor \(D\in L^\vee\otimes\mathbb R\) of rational rank four, integral Chern vectors \(c_n\in L\), and integral symmetric intersection cubics \(F_n\) with the following properties.

* The local spectra are positive integral degree-one spectra: \(w_n=W_n=N\), for one fixed positive integer \(N\).
* Writing \(a_n=-D\beta_n>0\) and \(h_n=H\beta_n>0\), the wall parameters \(\tau_n=a_n/h_n\) decrease strictly to zero, and \(\sum_n W_na_nh_n^2<\infty\).
* The transport formulas are \(c_{n+1}=c_n+2N\beta_n\) and \(F_{n+1}=F_n-N\beta_n^3\).
* All \(c_n\) are nonnegative on one full-dimensional pointed cone \(C\), with \(H\in\operatorname{int}C\) and \(D\in\partial C\). Nevertheless, \(c_nD>0\) for every \(n\), while \(\inf_n c_nD=0\).
* For every integral divisor \(v\), \(F_n(v)/6+c_n(v)/12\) is an integer.
* On the interval \(\tau_n<t<\tau_{n-1}\), the cubic selected at \(L_t=D+tH\) is \(F_n\). It has positive volume and its polarized quadratic form \(F_n(L_t,-,-)\) has signature \((1,3)\). The same assertions hold on the initial interval \(t>\tau_0\), using \(F_0\), and at a wall either adjacent cubic gives the same quadratic form.
* These cubic restrictions patch to a positive \(C^2\) homogeneous function on the sector \(\{sD+tH:s,t>0\}\). Its cube root is concave, and its restriction \(f(t)\) to \(D+tH\) satisfies \(f(t)\sim A_0t^2\), with \(A_0>0\).

These properties remain compatible with infinitely many walls and a zero Chern infimum that is never attained. Thus finite second energy, algebraicity, integral cubic transport, Riemann–Roch integrality, and Hodge index along the entire sector do not by themselves prove attainment. The distinction between this sector and a global movable cone is essential: no global chamber fan, effective divisor cone, smooth projective realization, or finite birational group is supplied.

## Arithmetic wall sequence

Let

\[
p(u)=u^4-9u^3+26u^2-24u+1,
\qquad K=\mathbb Q[u]/(p),
\qquad L=\mathbb Z[u].
\tag{1}
\]

Modulo two, \(p=u^4+u^3+1\) has no linear factor and is not divisible by the unique irreducible quadratic \(u^2+u+1\); hence it is irreducible. Its four roots are positive, with disjoint rational isolating intervals

\[
\frac1{23}<\lambda<\frac1{22},\qquad
\frac{17}{10}<r_2<\frac{19}{10},\qquad
\frac{33}{10}<r_3<\frac{34}{10},\qquad
\frac{38}{10}<r_4<\frac{39}{10}.
\tag{2}
\]

The endpoint signs alternate on each displayed interval. Put \(\Lambda=r_4\). In particular,

\[
\lambda\Lambda^2<\frac1{22}\left(\frac{39}{10}\right)^2<1.
\tag{3}
\]

Multiplication by \(u\), in the basis \(1,u,u^2,u^3\), is

\[
T=\begin{pmatrix}
0&0&0&-1\\
1&0&0&24\\
0&1&0&-26\\
0&0&1&9
\end{pmatrix}\in\operatorname{SL}_4(\mathbb Z).
\tag{4}
\]

Set \(\beta_n=u^n=T^n\beta_0\), with \(\beta_0=1\). Every \(\beta_n\) is primitive. On \(V=\operatorname{Hom}(L,\mathbb R)\), use

\[
D=-\sigma_1,\qquad H=\operatorname{Tr}_{K/\mathbb Q},
\tag{5}
\]

where \(\sigma_1(u)=\lambda\). Thus

\[
a_n=\lambda^n,\qquad
h_n=\lambda^n+r_2^n+r_3^n+r_4^n\in\mathbb Z_{>0}.
\tag{6}
\]

The \(h_n\) increase strictly, and \(h_n\asymp\Lambda^n\). Therefore \(\tau_n\) decreases strictly to zero and (3) gives

\[
\sum_{n\ge0}Na_nh_n^2<\infty.
\tag{7}
\]

The coordinates of \(D\) in the dual integral basis are \(-(1,\lambda,\lambda^2,\lambda^3)\). Irreducibility of \(p\) proves that its minimal rational linear span is all of \(V\). There is consequently no contradiction with the preceding attainment theorem on a rational two-plane.

## Chern envelope

Choose \(N\) as specified below, and set

\[
c_n=-\frac{2Nu^n}{1-u}.
\tag{8}
\]

The coordinates of \(c_0/N\) are

\[
\left(-\frac{12}{5},\frac{36}{5},-\frac{16}{5},\frac25\right).
\tag{9}
\]

In particular these are integral after multiplying by any \(N\) divisible by five, and

\[
c_{n+1}-c_n=2N\beta_n,\qquad
c_nD=\frac{2N\lambda^n}{1-\lambda}>0.
\tag{10}
\]

Since \(p'(1)/p(1)=-1\),

\[
c_0H=2N,\qquad
c_nH=2N+2N\sum_{k<n}h_k>0.
\tag{11}
\]

Define

\[
C=\{v\in V:c_n(v)\ge0\text{ for every }n\}.
\tag{12}
\]

The first four \(c_n\) are linearly independent, so \(C\) is pointed. Also \(c_nH\asymp\Lambda^n\) and \(\|c_n\|=O(\Lambda^n)\); hence \(H\) is an interior point. The normalized \(c_n\) have a nonzero limiting direction which annihilates \(D\), proving \(D\in\partial C\). Equations (10) give an unattained zero infimum there.

For \(L_t=D+tH\),

\[
c_{n+1}(L_t)-c_n(L_t)=2N(-a_n+th_n).
\tag{13}
\]

It follows that the minimum is \(c_n(L_t)\) exactly when \(\tau_n\le t\le\tau_{n-1}\), with \(c_0\) selected for \(t\ge\tau_0\). Every selected Chern value is positive. This is the same wall ordering that will select the cubic.

## Rational cubic resolvent

Write \(v\) as a row in the dual integral basis, so \((vT)(a)=v(ua)\). There is a unique rational cubic \(R_1\) solving

\[
R_1(v)-R_1(vT)=v(1)^3.
\tag{14}
\]

Indeed, on the twenty-dimensional space of cubic polynomials the determinant of the operator on the left is

\[
\det(I-\operatorname{Sym}^3T)=770316578125\ne0.
\tag{15}
\]

In the ordinary monomial basis, the least common denominator of the coefficients of \(R_1\) is \(1370975\). Take

\[
N=6\cdot1370975=8225850,\qquad R=NR_1.
\tag{16}
\]

All polynomial coefficients of \(R\) are then divisible by six, and (9) shows that every coordinate of \(c_0\) is divisible by twelve. Define

\[
R_n(v)=R(vT^n)=R(v)-N\sum_{k<n}(v\beta_k)^3.
\tag{17}
\]

Although the full formal geometric series of cubic tensors diverges, its contractions with \(D\) converge absolutely. More precisely, with symmetric polarization understood,

\[
R(D,U,V)
=N\sum_{k\ge0}(D\beta_k)(U\beta_k)(V\beta_k)
=-N\sum_{k\ge0}a_k(U\beta_k)(V\beta_k).
\tag{18}
\]

To see this without exchanging divergent series, diagonalize \(T\) over its four real embeddings. Every polarized monomial containing the \(D\) direction has eigenvalue \(\lambda r_ir_j\), whose absolute value is less than one by (3). On these components the inverse in (14) is exactly the convergent geometric series. This proves (18), including its specializations with another occurrence of \(D\).

## A rational cubic with the required boundary Hessian

In embedding coordinates, write

\[
v(a)=\sum_{i=1}^4 x_i\sigma_i(a).
\]

Here \(D=(-1,0,0,0)\) and \(H=(1,1,1,1)\). Put

\[
\gamma=u^{-1}-1,\qquad \gamma_i=\sigma_i(\gamma),\qquad
Q(x)=\sum_{i=1}^4\gamma_i\prod_{j\ne i}x_j.
\tag{19}
\]

The polynomial \(Q\) has rational coefficients in the integral dual coordinates. An explicit rational formula avoids any assumption about the Galois group. If

\[
G_{ij}=\operatorname{Tr}(u^{i+j}),\quad 0\le i,j\le3,
\qquad z=G^{-1}v^\mathsf T,
\qquad Z=\sum_{i=0}^3z_iT^i,
\]

then

\[
Q(v)=\operatorname{Tr}\bigl((T^{-1}-I)\operatorname{adj}(Z)\bigr).
\tag{20}
\]

Indeed, the embeddings of the trace-dual element represented by \(z\) are exactly the \(x_i\). Here

\[
G=\begin{pmatrix}
4&9&29&99\\
9&29&99&349\\
29&99&349&1254\\
99&349&1254&4559
\end{pmatrix},\qquad \det G=1125,
\tag{21}
\]

and (20) has coefficient denominator \(75\).

The root intervals give \(\gamma_1>21\), \(-1<\gamma_j<0\) for \(j\ge2\), and \(\sum_i\gamma_i=20\). Consequently

\[
Q(D+tH)=At^2+20t^3,\qquad
A=\gamma_1-20=\lambda^{-1}-21>0.
\tag{22}
\]

Also \(Q(D,D,-)=0\), and \(Q(D,-,-)\) has signature \((1,2,0)\), with radical \(\mathbb RD\).

In fact \(Q(L_t,-,-)\) has signature \((1,3)\) for every \(t>0\). Here is a direct proof. Set \(c_1=\gamma_1\), \(c_j=-\gamma_j\) for \(j\ge2\), change \(y_1=-x_1\), \(y_j=x_j\), and then put \(y_i=c_i z_i\). The resulting polynomial is the positive multiple \((\prod_i c_i)e_3(z)\), where \(e_3\) is the third elementary symmetric polynomial. The path becomes

\[
z=\left(\frac{1-t}{c_1},\frac t{c_2},\frac t{c_3},\frac t{c_4}\right),\qquad
c_1-(c_2+c_3+c_4)=20>0.
\tag{23}
\]

For \(z=(a,b,c,d)\), the Hessian of \(e_3\) has zero diagonal and off-diagonal entries equal to the sums of the other two coordinates. Its determinant is

\[
\det\operatorname{Hess}(e_3)=-4(e_1e_3-4e_4).
\tag{24}
\]

If \(0<t\le1\), the coordinates are nonnegative, with \(b,c,d>0\), and the positive monomial expansion of \(e_1e_3-4e_4\) makes (24) strictly negative. If \(t>1\), then \(a<0\) and

\[
|a|(b^{-1}+c^{-1}+d^{-1})
=\frac{t-1}{t}\frac{c_2+c_3+c_4}{c_1}<1.
\tag{25}
\]

Thus all pair sums are positive, \(e_1,e_3>0\), and \(e_4<0\), again making (24) negative. A principal three-by-three Hessian submatrix has positive off-diagonal entries and zero diagonal, so it has signature \((1,2)\). Interlacing and the negative determinant force the full signature \((1,3)\). This also proves the stated boundary signature by setting \(t=0\) on the transverse three-dimensional block.

## Hodge-compatible chamber cubic

For a positive integer multiple \(M\) of \(450\), put

\[
F_n=R_n+MQ.
\tag{26}
\]

Its coefficients define an integral symmetric trilinear form, and

\[
F_{n+1}(v)-F_n(v)=-N(v\beta_n)^3.
\tag{27}
\]

The initial \(F_0\) has all polynomial coefficients divisible by six. Together with the divisibility of \(c_0\), this gives the initial Riemann–Roch congruence. Across a wall, the change is

\[
\frac{F_{n+1}(v)-F_n(v)}6+
\frac{c_{n+1}(v)-c_n(v)}{12}
=\frac{N(m-m^3)}6\in\mathbb Z,
\qquad m=v\beta_n\in\mathbb Z.
\tag{28}
\]

This proves the congruence on every chamber. In particular, positive volume at an integral class is also subject to the usual integral cubic lower bound; no continuous replacement of the lattice is being made.

It remains to verify a single choice of \(M\) gives the required positivity and Hodge signature along all of \(L_t\). This needs control of the smallest eigenvalue near zero; ordinary unscaled convergence of Hessians would not suffice.

Let \(n=n(t)\) be selected by \(\tau_n\le t\le\tau_{n-1}\). Call indices \(k<n\) the head and \(k\ge n\) the tail. On the head \(th_k\le a_k\); on the tail \(a_k\le th_k\). Since \(\|\beta_k\|\le C h_k\), (18) gives

\[
\begin{aligned}
R_n(L_t,U,V)
&=-N\sum_{k\ge n}a_k(U\beta_k)(V\beta_k)
 +tR(H,U,V)\\
&\hspace{1em}-Nt\sum_{k<n}h_k(U\beta_k)(V\beta_k)
\longrightarrow0.
\end{aligned}
\tag{29}
\]

The tail tends to zero by (7). The head tends to zero by dominated convergence, using \(th_k\le a_k\) and the summable bound \(Ca_kh_k^2\).

The mixed entries satisfy the stronger estimates

\[
\begin{aligned}
R_n(L_t,D,U)
&=N\sum_{k\ge n}a_k(a_k-th_k)(U\beta_k),\\
\frac{|R_n(L_t,D,U)|}{t}
&\le C_U N\sum_{k\ge n}a_kh_k^2\longrightarrow0,\\
0\le\frac{R_n(L_t,D,D)}{t^2}
&=\frac N{t^2}\sum_{k\ge n}a_k^2(th_k-a_k)
\le N\sum_{k\ge n}a_kh_k^2\longrightarrow0.
\end{aligned}
\tag{30}
\]

Therefore the matrix of \(R_n(L_t,-,-)\), in a basis whose first vector is \(D/t\) and whose other vectors span a fixed complement \(W\), tends to zero.

Use \(W=\{x_1=0\}\), write \(H=-D+H_W\), and let \(B=Q(D,-,-)|_W\). In the same rescaled basis, the matrix of \(Q(L_t,-,-)\) converges to

\[
\begin{pmatrix}
0&b^\mathsf T\\
b&B
\end{pmatrix},\qquad
b=B(H_W,-).
\tag{31}
\]

The transverse block has signature \((1,2)\). Its Schur complement is

\[
-b^\mathsf T B^{-1}b
=-Q(D,H,H)=-A/3<0.
\tag{32}
\]

Thus (31) is nondegenerate with signature \((1,3)\). Equations (29)–(32) prove that \(F_n(L_t,-,-)\) has that signature for all sufficiently small \(t>0\), uniformly for \(M\ge1\). The same estimates, evaluated on \(L_t=(1-t)D+tH_W\), give

\[
R_{n(t)}(L_t)=o(t^2),\qquad
F_{n(t)}(L_t)=MA t^2+o(t^2)>0.
\tag{33}
\]

Away from zero only finitely many wall intervals remain. Normalize \(L_t\) by \(1+t\); then the portion \(t\ge\epsilon\), including its \(t=\infty\) limit \(H\), is compact. The quadratic forms of \(Q\) are uniformly nondegenerate there and its volumes are uniformly positive. The finitely many normalized \(R_n\) are bounded. Hence one sufficiently large integer multiple \(M\) of \(450\) gives positivity and signature \((1,3)\) on this entire compact portion as well. This completes the construction.

## Scope of the chamber assertion

The cubics differ by a cube of the wall equation. Their values and first two derivatives therefore agree at \(L_t\beta_n=0\). The selected positive volume is \(C^2\) across every positive wall parameter; zero is the only accumulation point.

For a cubic \(F\) with \(F(L)>0\) and \(F(L,-,-)\) of signature \((1,3)\), the Hodge inequality gives

\[
F(L,U,U)\le\frac{F(L,L,U)^2}{F(L)}.
\tag{34}
\]

Consequently \(F^{1/3}\) has negative-semidefinite Hessian on the relevant sector. Continuity of its first derivative across the walls makes the cube root of the patched volume concave on the whole two-dimensional sector. The construction therefore satisfies more than a pointwise scalar inequality at isolated parameters.

Positivity and the full ambient Hodge signature also hold in an open neighborhood of each interior point of a selected interval, by continuity. At a positive wall parameter both adjacent cubics have the same nondegenerate quadratic form, so both have these properties on sufficiently small neighborhoods. These neighborhoods can be chosen inside \(\operatorname{int}C\). The tail wall equations stay uniformly positive near any fixed \(L_t\), because \(\beta_k/h_k\) converges and \(a_k/h_k\to0\); thus there is no hidden positive-parameter accumulation of other walls.

None of this supplies one globally defined movable cone whose complete chamber decomposition consists of actual nef cones. In particular, a rational integral class lying outside the constructed sector need not have a selected model, and there is no assertion of global effectivity or of the mixed-intersection inequalities involving classes from different chamber closures. Those are substantial omitted geometric conditions, not consequences of the numerical construction.

## Consequence for the next argument

Finite full energy makes the contracted tensors converge, but does not make the integral cubic tensors themselves converge. Here

\[
F_n(H)=F_0(H)-N\sum_{k<n}h_k^3\longrightarrow-\infty,
\tag{35}
\]

while

\[
F_n(D,-,-)\longrightarrow MQ(D,-,-).
\tag{36}
\]

Thus one cannot apply discreteness of the integral cubic lattice to the limit in (36). Contraction by an irrational divisor has discarded precisely the diverging tensor components. The limiting quadratic form even has the expected irrational radical \(\mathbb RD\) and the allowed signature \((1,2,0)\).

This construction closes the specific suggestion that adding the actual cubic transport law, its Riemann–Roch congruences, and all Hodge inequalities on \(D+tH\) would automatically eliminate the earlier finite-energy lattice example. A successful continuation has to add a condition not present here: global control of effective and nef chamber cones, an implication of finite birational group for those global cones, or a projective realization restriction on the sequence of integral cubics. The note does not establish that such a condition fails. It identifies where actual geometry must enter.

## Exact arithmetic record

The determinants and coefficient denominators in (15)–(16) and (20)–(21) were calculated by rational arithmetic with SymPy. They are reproducible directly from (4): form the twenty-by-twenty matrix of \(m(v)\mapsto m(v)-m(vT)\) in degree-three monomials, solve its linear system with right-hand side \(v_0^3\), and use (20) for \(Q\). No floating-point eigenvalue test is used in the proof. Irreducibility, root separation, energy convergence, and the Hodge signature have the explicit exact arguments above.
