# Zero Chern envelope and integral wall polygon

Date: 2026-10-23.

Status: new two-plane attainment theorem and an explicit limitation of its higher-rank extension, subject to independent mathematical review. The original deformation-finiteness proposition remains unresolved.

Subsequent update: [the cubic Hodge bound](general-cubic-wall-attainment.md) confines divergent second wall energy to one numerical curve direction. Its transverse finite-energy hyperplane supports the movable cone; under finite birational group, its entire contact face contains no nonzero actually effective real class. This uses the full ambient intersection form, but still leaves finite-energy nonattainment and the remaining longitudinal divergence open.

## Result

Let \(Z\) be a smooth strict projective Calabi–Yau threefold, let \(H\) be an ample integral divisor, and let \(D\ne0\) be a closed movable class. Suppose that \(D,H\) lie in a rational two-dimensional divisor subspace. Use the actual negative wall set \(J_D\) and its positive integral weights \(w_\beta,W_\beta\) from [the actual-wall theorem](general-chern-chamber-selection.md#an-envelope-from-actual-flop-lines).

**Theorem.** If

\[
\mu(D)=0,
\qquad
\sum_{\beta\in J_D}w_\beta(-D\beta)(H\beta)<\infty,
\tag{1}
\]

then \(J_D\) is finite. Consequently \(D\) is nef on a smooth marked model and its Chern infimum is attained.

There is no algebraicity or finite-birational-group assumption. The first mixed moment hypothesis is weaker than the previously proposed hypothesis \(\sum W_\beta(-D\beta)(H\beta)^2<\infty\). The mechanism is the integer area of a polygon traced by actual marked Chern forms; positivity of an arbitrary scalar wall series would not supply that area constraint.

For an irrational nonbig ray in such a rational plane, the volume consequence is

\[
\frac{\operatorname{vol}(D+tH)}{t^2}\longrightarrow+\infty.
\tag{2}
\]

This full-limit statement is proved below, but quadratic-growth exclusion itself is already a consequence of the earlier continued-fraction construction and positive integral volume. It should not be interpreted as resolving the remaining finite-\(\operatorname{Bir}\) rank-two case. The new information is the attainment theorem (1), and the resulting necessary divergence of its mixed wall moment at any unattained zero envelope.

An explicit rank-four integral-lattice model has an unattained zero envelope, finite second mixed moment, primitive integral wall vectors, positive integral local spectra, and Chern positivity on one full-dimensional pointed cone. It is not realized by a Calabi–Yau threefold. It shows why those numerical ingredients alone cannot extend (1) to arbitrary rational rank.

## The ordered Chern polygon

Put

\[
a_\beta=-D\beta>0,\qquad h_\beta=H\beta\in\mathbb Z_{>0},
\qquad \tau_\beta=a_\beta/h_\beta.
\tag{3}
\]

For each positive threshold, only finitely many walls have larger \(\tau_\beta\), by the finite inversion set of a generic big movable class. Thus the distinct knots can be ordered decreasingly, with zero as their only possible accumulation point.

Let \(c_n\) be the marked Chern form after all walls in the first \(n\) knots have been crossed while moving toward \(D\). If several walls have the same knot, cross them as one group. The established formula gives

\[
c_n=c_2(Z)+2\sum_{\text{first }n\text{ knots}}w_\beta\beta.
\tag{4}
\]

Assume for contradiction that \(J_D\) is infinite and \(\mu(D)=0\). Define

\[
e_n=c_n(D)>0,\qquad q_n=c_n(H)>0.
\tag{5}
\]

The strict inequality for \(e_n\) follows from the nonempty positive tail:

\[
e_n=2\sum_{\text{remaining wall}}w_\beta a_\beta.
\tag{6}
\]

Hence \(e_n\downarrow0\). Meanwhile \(q_n\to\infty\), since its increments are sums of positive integers \(2w_\beta h_\beta\). If the initial value \(c_2(Z)H\) were zero, Chern positivity on the movable cone would make the whole functional zero and the earlier null-nefness theorem would exclude flops. Thus the positive starting value in (5) is legitimate in the present infinite-wall case.

Interpolate consecutive points \((q_n,e_n)\) by straight segments. This produces a positive continuous decreasing convex function

\[
e:[q_0,\infty)\longrightarrow\mathbb R_{>0},
\qquad e(q)\longrightarrow0.
\tag{7}
\]

On the segment corresponding to a knot \(\tau\), its slope is \(-\tau\). The knots decrease as \(q\) increases, so these slopes increase and the polygon is convex.

## Integral area bound

After rescaling \(D\) by a positive scalar and choosing the sign of an integral class \(B\) in the rational plane, write

\[
D=\alpha H+B.
\tag{8}
\]

The classes \(H,B\) need only be integral and linearly independent; they need not form a saturated lattice basis. Every marked Chern form and wall vector takes integral values on them.

Let \(c\) be a vertex Chern form on a segment of slope \(-\tau_\beta\), and write \(e=c(D)\), \(q=c(H)\). Then

\[
q\beta(B)-c(B)h_\beta
=-q a_\beta-e h_\beta
\in\mathbb Z_{<0}.
\tag{9}
\]

Its absolute value is therefore at least one. Along the corresponding straight segment, \(e+q\tau_\beta\) is constant. Thus the same bound holds throughout that segment:

\[
h_\beta(e-qe')=h_\beta(e+q\tau_\beta)\ge1.
\tag{10}
\]

For one wall, the horizontal length is \(\Delta q=2w_\beta h_\beta\), and

\[
w_\beta a_\beta h_\beta
=\frac12\int_{\text{segment}}(-e')h_\beta\,dq
\ge\frac12\int_{\text{segment}}
\frac{-e'}{e-qe'}\,dq.
\tag{11}
\]

For a group of walls with equal \(\tau\), the same inequality follows by summing: (10) holds for each of them, while the total horizontal length is \(2\sum w_\beta h_\beta\). Therefore

\[
\sum_{\beta\in J_D}w_\beta a_\beta h_\beta
\ge\frac12\int_{q_0}^{\infty}
\frac{-e'(q)}{e(q)-qe'(q)}\,dq.
\tag{12}
\]

The integral diverges for every polygon (7), as the following elementary lemma shows.

## Convex integral lemma

**Lemma.** If \(e(q)>0\) is continuous, decreasing, convex and piecewise linear on every compact subinterval of \([q_0,\infty)\), with strictly negative slopes and \(e(q)\to0\), then

\[
\int_{q_0}^{\infty}\frac{-e'}{e-qe'}\,dq=\infty.
\tag{13}
\]

Set \(u=\log q\) and

\[
k(u)=-\frac{qe'(q)}{e(q)}>0.
\]

Since \(e\) is continuous and tends to zero,

\[
\int_{\log q_0}^{\infty}k(u)\,du=\infty.
\tag{14}
\]

The integral in (13) is

\[
I=\int_{\log q_0}^{\infty}\frac{k(u)}{1+k(u)}\,du.
\tag{15}
\]

Between vertices, direct differentiation of the linear function \(e\) gives \(k'=k+k^2\). At a vertex the derivative \(e'\) jumps upward, so \(k\) jumps downward. Every upward crossing from \(k=1/2\) to \(k=1\) therefore costs at least

\[
\int_{1/2}^{1}\frac{dk}{(1+k)^2}=\frac16
\tag{16}
\]

in (15). Downward jumps can only increase the total continuous upward travel required for such a crossing.

If \(I\) were finite, there could be only finitely many such crossings. Also \(k\) cannot stay at least \(1/2\) eventually, since the integrand in (15) would then be at least \(1/3\). After the last crossing, it follows that eventually \(k<1\). But then \(k/(1+k)\ge k/2\), contradicting (14). This proves the lemma.

Equations (12)–(13) contradict (1). Thus \(J_D\) is finite, and the accepted actual-wall criterion gives smooth nef attainment. This completes the theorem.

In particular, for an unattained zero envelope in a rational two-plane containing an ample class,

\[
\boxed{\sum_{\beta\in J_D}w_\beta(-D\beta)(H\beta)=\infty.}
\tag{17}
\]

This conclusion uses the actual marked Chern forms in one fixed integral divisor lattice. The earlier scalar examples did not contain that information.

## Full quadratic-growth limit

Now assume \(D\) is nonbig. Write \(f(t)=\operatorname{vol}(D+tH)\) and \(b_\beta=W_\beta h_\beta^3\). The convergent first wall moment from [the quadratic lower-bound argument](general-boundary-volume-selection.md#the-dimensional-limitation) gives

\[
A=3D_Z^2H-3\sum_\beta b_\beta\tau_\beta^2\ge0.
\tag{18}
\]

Subtract the constant and linear terms in the actual cubic hinge formula. The exact identity is

\[
\frac{f(t)}{t^2}
=\frac At+3DH^2+tH^3+
\sum_\beta b_\beta\tau_\beta\Psi(t/\tau_\beta),
\tag{19}
\]

where

\[
\Psi(u)=
\begin{cases}
3-u,&0<u\le1,\\
3/u-1/u^2,&u\ge1.
\end{cases}
\tag{20}
\]

This function is positive and decreasing, with limit three at zero. If \(A>0\), the quotient in (19) tends to infinity. If \(A=0\), monotone convergence gives the extended limit

\[
\lim_{t\downarrow0}\frac{f(t)}{t^2}
=3DH^2+3\sum_\beta W_\beta a_\beta h_\beta^2.
\tag{21}
\]

Thus a bounded subsequence of the ratio forces \(f(t)=O(t^2)\), not merely a subsequential bound.

For an irrational \(D=\alpha H+B\), choose one-sided continued-fraction approximants \(p_n/q_n>\alpha\), with

\[
L_n=p_nH+q_nB=q_nD+\epsilon_nH,
\qquad 0<\epsilon_n<q_n^{-1}.
\tag{22}
\]

Each \(L_n\) is integral and big movable, so its integral nef transform has positive integral cube. But \(f(t)=O(t^2)\) would give

\[
1\le\operatorname{vol}(L_n)
=q_n^3f(\epsilon_n/q_n)
\le Cq_n\epsilon_n^2
\le C/q_n\longrightarrow0,
\tag{23}
\]

a contradiction. This proves (2). The direct argument (23) already follows from the earlier rational-plane approximation. Formula (19) adds the full-limit formulation. The new attainment theorem supplies a separate geometric explanation: a finite second moment implies (1), once the earlier \(f=o(t)\) argument selects \(\mu(D)=0\).

The plane condition is substantive. A class whose minimal rational span has dimension two need not share that plane with any ample class. No assertion (2) is made for that different situation.

## A higher-rank lattice obstruction

The following exact model concerns the Chern envelope and its wall moments. It does not assert existence of a compatible Calabi–Yau intersection cubic or of a smooth threefold.

On the lattice \(\mathbb Z^4\), take

\[
S=\begin{pmatrix}
0&0&1&0\\
0&0&-8&1\\
1&0&0&-8\\
0&1&0&0
\end{pmatrix},\qquad
\beta_n=S^n(-e_1)\quad(n\ge1),
\tag{24}
\]

and let

\[
H=(-1,1,-1,1),\qquad
D=(1,\lambda,\lambda^2,\lambda^3),
\quad \lambda^4+8\lambda-1=0,\quad0<\lambda<1/8.
\tag{25}
\]

Divisor vectors are rows and curve/Chern vectors are columns. The matrix is unimodular, so every \(\beta_n\) is primitive. Direct multiplication gives \(DS=\lambda^2D\), hence

\[
a_n=-D\beta_n=\lambda^{2n}>0.
\tag{26}
\]

Put \(J=\operatorname{diag}(-1,1,-1,1)\). The matrix

\[
JSJ=\begin{pmatrix}
0&0&1&0\\
0&0&8&1\\
1&0&0&8\\
0&1&0&0
\end{pmatrix}
\tag{27}
\]

is nonnegative and primitive. Its column sums are \(1,1,9,9\), so \(h_n=H\beta_n\) is a nondecreasing sequence of positive integers. The knots \(\tau_n=a_n/h_n\) consequently decrease strictly to zero.

Take ordinary spectra \(n_n(1)=4\), so \(w_n=W_n=4\), and set

\[
c_0=(0,1,0,1)^T,\qquad
c_n=S^nc_0=c_0+8\sum_{i=1}^n\beta_i.
\tag{28}
\]

The identity follows from \(Sc_0-c_0=8S(-e_1)\). Therefore

\[
c_n(D)=\lambda^{2n}(\lambda+\lambda^3)>0,
\qquad
c_n(H)=2+8\sum_{i=1}^nh_i>0.
\tag{29}
\]

In particular the infimum at \(D\) is zero and is unattained. Ordered knots make \(\inf_n c_n(D+tH)\) exactly the associated positive-weight hinge envelope; the identity at zero can also be checked directly from

\[
\lambda+\lambda^3=\frac{8\lambda^2}{1-\lambda^2}.
\tag{30}
\]

The second mixed moment is nevertheless finite. The matrix \(S\) is the square of the companion matrix of \(x^4+8x-1\). If \(-R\) is that polynomial's negative real root, then \(2<R<2.1\), and the Perron root of (27) is \(R^2\). Thus \(h_n\le C R^{2n}\), while

\[
\lambda^2R^4<\frac{2.1^4}{64}<1.
\]

It follows that

\[
\sum_{n\ge1}W_na_nh_n^2
\le4C^2\sum_{n\ge1}(\lambda^2R^4)^n<\infty.
\tag{31}
\]

There is also a common pointed cone on which all Chern forms are nonnegative:

\[
\mathcal K=\{x\in\mathbb R^4:x c_n\ge0\text{ for every }n\ge0\}.
\tag{32}
\]

Indeed, \(Jc_n\ge0\), so \(Hc_n=\|c_n\|_1\); a fixed ball around \(H\) lies in \(\mathcal K\). The determinant

\[
\det[c_0,Sc_0,S^2c_0,S^3c_0]=4096
\tag{33}
\]

shows that the cone is pointed. Equations (29) and the growing norm of \(c_n\) put \(D\) on its boundary, although every individual inequality is strict at \(D\).

The direction has rational rank four. Modulo three, \(x^4+8x-1\) is \(x^4-x-1\); it has no root, and division by the three monic irreducible quadratics over \(\mathbb F_3\) leaves the nonzero remainders \(-x,1-x,1-x\). Hence it is irreducible over \(\mathbb Q\).

The matrix identities, determinant and finite-field remainders were checked exactly with SymPy. They are also displayed explicitly above; the spectral estimate uses the rigorous intervals \(0<\lambda<1/8\) and \(2<R<2.1\), rather than floating-point root values.

This model preserves finite lattice rank, primitive wall integrality, the relation between \(w\) and \(W\), exact Chern transport, zero-envelope nonattainment, and positivity on a common cone with an integral interior class. Those properties alone therefore cannot prove higher-rank attainment. The missing constraints must use further geometry, such as the actual intersection cubic and the realization of the wall system by smooth threefolds.

## Remaining geometric gap

The integral polygon supplies a genuine additional obstruction on a rational two-plane: every unattained zero envelope spends infinite first mixed wall moment. It does not show that the relevant moment is finite for every finite-birational-group contact. Nor does finite \(\operatorname{Bir}\) currently force quadratic volume decay, a semialgebraic volume germ, or the critical \(O(t^{3/2})\) estimate from the earlier bounded-polarization theorem.

The rank-four lattice construction prevents promotion of the polygon argument through Chern positivity and integrality alone. It is an obstruction to that method, not a counterexample to deformation finiteness. A geometric bound on the mixed wall moment, or additional restrictions linking the actual Chern polygon to the cubic forms of its smooth models, remains the most direct continuation.
