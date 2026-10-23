# Boundary volume and rational-span selection

Date: 2026-10-23.

Status: derived results, subject to independent mathematical review. The accepted actual-wall identities, nef Chern estimate and boundedness bridge are used unchanged. The general finiteness problem remains unresolved.

Subsequent update: the [anisotropic boundary theorem](general-anisotropic-boundary-selection.md) characterizes nef attainment by finite inward Chern slope and third-volume-difference regularity, with weaker sufficient thresholds for algebraic directions. Its separate sublinear-volume construction proves zero Chern infimum for quadratic growth in every algebraic rational rank when the minimal span contains an ample class. That conclusion is weaker than the no-flop model selected below from bounded volume and does not imply attainment.

## Result

The bounded-polarization argument has a stronger endpoint than nef attainment.

Let \(D\neq0\) be a closed movable class and let \(V_D\) be its smallest rational divisor subspace. Suppose that \(V_D\) meets the interior of the common movable cone. Under finite \(\operatorname{Bir}(Z)\), any sequence of integral big movable classes of bounded volume converging projectively to \(D\) forces a smooth marked model with identically zero Chern functional. There are then no flops, so the smooth birational orbit has one isomorphism type.

A higher-dimensional approximation lemma constructs such sequences under precise arithmetic and volume assumptions. Put \(r=\dim V_D\ge2\), assume \(V_D\) contains an ample seed class \(H\), and set

\[
\gamma_r=\frac{3(r-1)}r.
\tag{1}
\]

If the direction is nonsingular for simultaneous rational approximation and

\[
\operatorname{vol}(D+tH)=O(t^{\gamma_r}),
\tag{2}
\]

then the bounded-volume sequence exists. Thus (2), with finite \(\operatorname{Bir}\), selects the Chern-zero, no-flop sector.

In rational rank three the exponent is \(2\). The arithmetic hypothesis holds for a direction whose three coordinates form a basis of a cubic number field, with a chosen real embedding. Both signatures are included.

For badly approximable directions the conclusion is stronger: if the Chern functional is not identically zero and \(\operatorname{Bir}\) is finite, then

\[
\frac{\operatorname{vol}(D+tH)}{t^{\gamma_r}}
\longrightarrow+\infty.
\tag{3}
\]

The restrictions on the minimal rational span, the arithmetic condition, and the volume growth are substantive. They have not been proved for arbitrary remaining contact directions.

## Chern-zero selection from bounded volume

Let \(L_n\) be integral big movable divisors in the common divisor lattice, and suppose

\[
q_n\longrightarrow\infty,\qquad
L_n/q_n\longrightarrow D\neq0,\qquad
\sup_n\operatorname{vol}(L_n)<\infty.
\tag{4}
\]

The scalars \(q_n\) may be real; the classes \(L_n\) are integral.

Make \(L_n\) nef on smooth models \(X_n\). The [uniform nef Chern estimate](general-wall-attainment.md#a-uniform-nef-chern-estimate) bounds \(c_2(X_n)L_n\) in terms of their bounded cubes. The accepted boundedness bridge and fixed-birational-class finiteness then give finitely many unmarked isomorphism types among \(X_n\).

If \(\operatorname{Bir}(Z)\) is finite, pass to one repeated marked model \(X\). Closedness of its nef cone and the bounded Chern degrees give

\[
D_X\text{ nef},
\qquad
c_2(X)D_X
=\lim_n\frac{c_2(X)L_n}{q_n}
=0.
\tag{5}
\]

A rational linear functional vanishing on \(D\) vanishes on its minimal rational span \(V_D\). The Chern functional therefore annihilates \(V_D\). If \(V_D\) contains an interior movable class, the accepted Chern nonnegativity on the whole movable cone implies

\[
\boxed{c_2(X)\equiv0\quad\text{on }N^1(X)_{\mathbb R}.}
\tag{6}
\]

The interior-point condition is used at precisely this step. A nonnegative linear functional cannot vanish at an interior point without vanishing identically.

The [real Chern-null nefness result](general-exceptional-selection.md#the-real-null-case) now gives
\(\overline{\operatorname{Mov}}(X)=\operatorname{Nef}(X)\). Hence there is no nontrivial marked flop chamber. Every smooth birational model is isomorphic to \(X\), including \(Z\), and its Chern functional also vanishes.

The standard flatness criterion identifies this as the abelian-cover case, already distinguished in [the Chern-zero contraction note](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef). No classification of an arbitrary irrational face is needed for the no-flop conclusion.

## An inward approximation lemma

Choose a rational lattice basis of \(V_D\), and scale \(D\) so that

\[
D=(\alpha,1),\qquad
\alpha\in\mathbb R^d,\qquad d=r-1.
\]

The minimality of \(V_D\) means that \(1,\alpha_1,\ldots,\alpha_d\) are linearly independent over \(\mathbb Q\).

For \(Q\ge1\), consider the determinant-one lattice

\[
\Lambda_Q=
\left\{
\left(Q^{1/d}(p-m\alpha),\,m/Q\right):
(p,m)\in\mathbb Z^d\times\mathbb Z
\right\}.
\tag{7}
\]

The nonsingularity condition used here is that there are \(Q_j\to\infty\) and \(\delta>0\) with
\(\lambda_1(\Lambda_{Q_j})\ge\delta\). Bad approximation gives this bound for every \(Q\ge1\).

Minkowski's second theorem bounds the last successive minimum at these scales: the determinant is one and every earlier minimum is at least \(\delta\). Consequently the covering radii are bounded by one constant \(R\). Indeed, \(r\) independent vectors of uniformly bounded length span a sublattice whose fundamental parallelotope already has uniformly bounded covering radius. The second-minimum theorem is stated and proved in [Henk, Theorem 1.3](https://arxiv.org/pdf/math/0204158).

This covering-radius conclusion supplies the inward direction that ordinary symmetric Dirichlet approximation would not supply.

Let \(H\in V_D\) be ample. Project along \(D\) onto the first \(d\) coordinates. Choose a sufficiently large multiple of the projected \(H\), denoted \(v\), so that the whole radius-\(R\) ball around \(v\), after one fixed correction \(a_0D\), is contained in a compact subset of the ample cone of \(V_D\).

A lattice point within distance \(R\) of \((v,R+1)\) has

\[
m\asymp Q_j,\qquad
Q_j^{1/d}(p-m\alpha)\in B(v,R).
\]

Its integral vector \(L_j=(p,m)\) can be written

\[
L_j
=q_jD+t_jA_j,
\qquad
q_j=m-a_0Q_j^{-1/d}\asymp Q_j,
\qquad
t_j=Q_j^{-1/d},
\tag{8}
\]

where \(A_j\) runs through one fixed compact subset of the ample cone. In particular, every \(L_j\) is big movable and

\[
\|L_j-q_jD\|=O(q_j^{-1/d}).
\tag{9}
\]

The same construction works at every sufficiently large scale when the direction is badly approximable.

## The critical exponent

By compactness, \(bH-A_j\) is ample for one fixed \(b>0\). Volume monotonicity and homogeneity give

\[
\operatorname{vol}(L_j)
\leq q_j^3
\operatorname{vol}\left(D+\frac{bt_j}{q_j}H\right).
\]

Thus, if \(f(t)=\operatorname{vol}(D+tH)=O(t^\gamma)\), then

\[
\operatorname{vol}(L_j)
=O\left(q_j^{\,3-\gamma r/(r-1)}\right).
\tag{10}
\]

At \(\gamma=\gamma_r\), the exponent is zero. Equations (4)–(6) therefore prove the selection statement.

There is also an unconditional integrality obstruction. If \(f(t)=o(t^{\gamma_r})\), the same construction gives \(\operatorname{vol}(L_j)\to0\). But a big movable integral class has an integral nef transform, whose cube is a positive integer. Consequently

\[
\boxed{
f(t)\neq o(t^{\gamma_r})
\quad\text{for the nonsingular directions considered here}.}
\tag{11}
\]

No birational-group hypothesis is used in (11).

### Matching every small scale

For a badly approximable direction, take \(Q=t^{-d/(d+1)}\) in (8). Then \(q\asymp Q\) and the ample perturbation parameter after dividing by \(q\) is at most \(Kt\), for a fixed \(K\).

For \(K\ge1\), pseudoeffectivity of \(D\) gives

\[
f(Kt)\leq K^3f(t),
\tag{12}
\]

because \(K(D+tH)-(D+KtH)=(K-1)D\) is pseudoeffective. It follows that the integral class chosen at this scale satisfies

\[
1\leq\operatorname{vol}(L_t)
\leq C\,\frac{f(t)}{t^{\gamma_r}}.
\tag{13}
\]

In particular \(f(t)\ge c t^{\gamma_r}\) for all sufficiently small \(t\).

If the ratio on the right of (13) has a bounded subsequence and \(\operatorname{Bir}(Z)\) is finite, that subsequence supplies (4), and hence \(c_2(Z)\equiv0\) and no flops. Taking the contrapositive proves (3).

This strengthens the earlier rational-plane conclusion from an unbounded limsup to divergence of the whole ratio for badly approximable rays, including quadratic irrational rays.

## A number-field class of directions

The arithmetic assumption above is automatic for a useful explicit class. Let \(K\) be a degree-\(r\) number field with a chosen real embedding \(\sigma_1\), and let \(d_1,\ldots,d_r\) be a rational basis. Suppose the coordinates of \(D\) in a rational divisor basis are

\[
D=(\sigma_1(d_1),\ldots,\sigma_1(d_r)).
\tag{14}
\]

Trace duality associates each integral vector \(z=(z_i)\) with a unique \(a\in K\) such that

\[
z_i=\operatorname{Tr}_{K/\mathbb Q}(ad_i).
\]

All these \(a\) lie in a fixed fractional lattice. Hence their nonzero algebraic norms have a uniform positive lower bound.

The embedding matrix is invertible. If \(z=qD+e\), with \(q\ge1\) and \(\|e\|\le1\), inversion gives

\[
\sigma_1(a)=q+O(\|e\|),
\qquad
\sigma_j(a)=O(\|e\|)\quad(j\neq1).
\]

For complex embeddings the paired factors are counted with their usual multiplicity. Therefore

\[
0<c_0\leq
\left|\operatorname{Norm}_{K/\mathbb Q}(a)\right|
\leq Cq\|e\|^{r-1},
\qquad
\|e\|\geq c q^{-1/(r-1)}.
\tag{15}
\]

This is bad approximation to the line through \(D\), and gives a uniform lower bound for the first minima in (7). The trace and norm constructions are standard; see [Milne, Algebraic Number Theory](https://www.jmilne.org/math/CourseNotes/ANT.pdf).

In particular, a cubic-field basis direction whose minimal rational span contains an ample class satisfies all the arithmetic hypotheses in rational rank three. Under finite \(\operatorname{Bir}\), either \(c_2(Z)\equiv0\) and there are no flops, or

\[
\frac{\operatorname{vol}(D+tH)}{t^2}\longrightarrow+\infty.
\tag{16}
\]

This covers totally real and complex cubic fields. It does not assert that every algebraic boundary direction has coordinates forming a full field basis in its minimal rational span.

## The dimensional limitation

The exponents in (1) are \(3/2\), \(2\), \(9/4\), and so on. The increase past \(2\) is a genuine limitation of this isotropic approximation method.

The accepted actual-wall formula gives a quadratic lower bound at every nonzero closed movable nonbig class. Put \(a_\beta=-D\beta>0\), \(h_\beta=H\beta>0\), and retain the cubic weights \(W_\beta\). First finite differences and volume monotonicity give

\[
\sum_{\beta\in J_D}W_\beta a_\beta^2h_\beta\leq D^2H.
\tag{17}
\]

To see this, subtract the cubic wall formula at \(0\) from the formula at \(t\), divide by \(t\), and let \(t\downarrow0\). Each wall difference tends monotonically to \(3a_\beta^2h_\beta\).

Expanding with this convergent first-difference moment gives a nonnegative linear term, the ordinary quadratic and cubic terms, and the nonnegative convexity remainders

\[
(a_\beta-th_\beta)_+^3-a_\beta^3+3a_\beta^2h_\beta t.
\]

Consequently

\[
\boxed{
\operatorname{vol}(D+tH)
\geq3t^2DH^2+t^3H^3.}
\tag{18}
\]

Since \(D\neq0\) is pseudoeffective and \(H\) is ample, \(DH^2>0\). Thus critical \(O(t^{\gamma_r})\) decay with \(r\ge4\) cannot occur. A higher-rank argument would need unequal approximation scales in different directions, or another geometric selection mechanism.

The minimal-span condition also cannot be dropped. If an integral form \(\ell\) vanishes on \(D\), but an intended inward error satisfies \(\ell(e)>0\), then for an integral approximant \(L=qD+e\),

\[
\ell(e)=\ell(L)\in\mathbb Z_{>0}.
\]

Such errors cannot tend to zero. An ample direction outside the minimal rational span therefore cannot simply be added to a shrinking Dirichlet approximation.

## An actual irregular boundary

There is a geometric obstruction to extracting the missing regularity from directional Chern minimization alone. On a general tetraquadric, Filip–Lesieutre–Tosatti construct nonbig movable classes with

\[
\liminf_{s\downarrow0}
\frac{\log\operatorname{vol}(D+sA)}{\log s}=\delta,
\qquad
\limsup_{s\downarrow0}
\frac{\log\operatorname{vol}(D+sA)}{\log s}=\frac32,
\tag{19}
\]

for every \(\delta\in[1,3/2)\). These actual Calabi–Yau volume functions have no single power asymptotic and are not semialgebraic near the boundary. [FLT, Theorem 1.3.1](https://arxiv.org/pdf/2312.01012).

For the tetraquadric, \(c_2=(24,24,24,24)\). Their chamberwise degree-one function is therefore \(\mu/24\). The comparison in [FLT, Proposition 4.2.10 and §4.4.2](https://arxiv.org/pdf/2312.01012) gives
\(\operatorname{vol}(D+sA)\asymp s\,\mu(D+sA)\).
Compact returns give the unattained value \(\mu(D)=0\); for \(\delta=1\), the envelope has no positive Hölder exponent. Every marked Chern form is nonnegative on the entire pseudoeffective cone, since that cone equals the closed movable cone here.

These examples have infinite birational group. They concern the directional infimum and its minimizing nef chamber, not minimization of a fixed transported polarization over all birational markings. They therefore do not refute a finite-group selection theorem. They do show that actual wall spectra, directional minimality and effective-dual positivity alone do not supply the required regularity.

## Remaining selection problem

The new approximation argument reaches an actual no-flop model whenever its arithmetic and growth hypotheses hold. Cubic-field directions supply a concrete rational-rank-three class where the arithmetic condition is automatic, and badly approximable directions admit a sharper full-limit obstruction.

For an arbitrary remaining finite-group contact, neither nonsingularity nor an ample direction in its minimal rational span has been established. In rational rank three the necessary quadratic growth is also unproved; in higher rational rank the present common-scale approximation is insufficient by (18). The general task still requires a geometric reason that forces the contact into one of these regions or controls the wall contribution by another method.
