# Anisotropic wall height and boundary regularity

Date: 2026-10-23.

Status: new deductions from the established actual-wall formulas, subject to independent mathematical review. The unrestricted deformation-finiteness proposition remains unresolved.

Subsequent update: [zero-envelope attainment on a rational two-plane](general-zero-envelope-attainment.md) uses the integral Chern lattice to show that zero Chern infimum and a finite first mixed wall moment force attainment. This supplies a weaker moment hypothesis in that special setting. It does not establish the needed moment bound at arbitrary irrational contacts or local finiteness of all approaching chambers.

The preceding [boundary-volume argument](general-boundary-volume-selection.md) cannot produce bounded polarizations by common-scale approximation in rational rank at least four: its required volume decay contradicts the quadratic lower bound. A different selection mechanism uses the discrete wall contribution to derivatives, without constructing inward lattice approximants. Finite inward slope of the Chern envelope, or a finite lower third difference of volume, is exactly equivalent to smooth nef attainment. Algebraic directions admit weaker sufficient regularity thresholds controlled by their rational rank and by an anisotropic product of wall coordinates.

## Result

Fix a smooth strict projective Calabi–Yau threefold \(Z\), an integral ample class \(H\), and a nonzero nonbig class \(D\in\overline{\operatorname{Mov}}(Z)\). Put

\[
f(t)=\operatorname{vol}(D+tH),\qquad
g(t)=\mu(D+tH)=\inf_Yc_2(Y)(D+tH)_Y.
\tag{1}
\]

The infimum is over smooth marked models. The following conditions are equivalent:

* \(D\) is nef on a smooth marked model, equivalently its Chern infimum is attained.
* The inward quotient \((g(t)-g(0))/t\) is bounded above along a sequence \(t\downarrow0\).
* The quotient \(\Delta_t^3f(0)/t^3\) is bounded below along a sequence \(t\downarrow0\), where \(\Delta_t^3f(0)=f(3t)-3f(2t)+3f(t)-f(0)\).
* \(f\) is a cubic polynomial on some interval \([0,\epsilon)\).
* \(f\) is semialgebraic on some interval \((0,\epsilon)\).

No finiteness hypothesis on \(\operatorname{Bir}(Z)\), algebraicity assumption on \(D\), or movable-interior condition on its minimal rational span is needed for these equivalences.

There is a further sufficient criterion when a positive rescaling of \(D\) has algebraic coordinates. Let \(r\ge2\) be the dimension of its minimal rational divisor subspace. Either of the bounds

\[
\Delta_t^3f(0)=O(t^\gamma),\qquad \gamma>3-\frac3r,
\tag{2}
\]

or

\[
g(t)-g(0)=O(t^\lambda),\qquad \lambda>1-\frac1r,
\tag{3}
\]

forces attainment. For \(r\ge3\), a quadratic boundary jet with remainder \(O(t^{2+\alpha})\) suffices when \(\alpha>1-3/r\). Thus every positive such exponent suffices in rank three, while rank four requires \(\alpha>1/4\). These are remainder estimates; the leading volume term may be linear or quadratic. They do not demand the impossible higher-rank estimate \(f(t)=O(t^\gamma)\) with \(\gamma>2\).

The same thresholds improve if the actual wall coordinates have anisotropic growth. The precise product condition is given below. Its validity, and either required regularity estimate, remain additional geometric input in the general residual case.

A separate, weaker endpoint extends inward approximation to every algebraic direction. If its minimal rational span contains an ample class and \(f(t)=O(t^\gamma)\) with \(\gamma>2(r-1)/r\), then \(\mu(D)=0\). In particular quadratic growth selects a zero Chern infimum in every rational rank. It does not select one model attaining that infimum.

## Discrete wall measure

Use the actual wall set and the positive integral local weights from [the actual-wall theorem](general-chern-chamber-selection.md#an-envelope-from-actual-flop-lines). For \(\beta\in J_D=\{\beta:D\beta<0\}\), set

\[
a_\beta=-D\beta>0,\qquad
h_\beta=H\beta\in\mathbb Z_{>0},\qquad
\tau_\beta=\frac{a_\beta}{h_\beta},
\]

\[
b_\beta=W_\beta h_\beta^3\in\mathbb Z_{>0},\qquad
v_\beta=w_\beta h_\beta\in\mathbb Z_{>0}.
\tag{4}
\]

The established formulas become

\[
f(t)=(D+tH)_Z^3+\sum_{\beta\in J_D}b_\beta(\tau_\beta-t)_+^3,
\tag{5}
\]

\[
g(t)=c_2(Z)(D+tH)-2\sum_{\beta\in J_D}v_\beta(\tau_\beta-t)_+.
\tag{6}
\]

Both series converge at zero. In particular \(\sum b_\beta\tau_\beta^3\) and \(\sum v_\beta\tau_\beta\) are finite. For each \(\epsilon>0\), only finitely many walls have \(\tau_\beta>\epsilon\): choose a smaller positive generic parameter, whose class is ample on a smooth model and has finite inversion set. Consequently every infinite wall set has \(\tau_\beta\to0\) along a subsequence, and (5) is locally a finite sum on the positive parameter axis.

The actual-wall theorem also identifies finite \(J_D\) with smooth nef attainment. The arguments below use its actual geometric wall set, not an arbitrary collection of positive virtual curve spectra.

## First Chern slope

Subtract (6) at zero. Every summand has the same sign, and

\[
\frac{g(t)-g(0)}t
=c_2(Z)H+2\sum_{\beta\in J_D}
v_\beta\min\left(\frac{\tau_\beta}{t},1\right).
\tag{7}
\]

As \(t\downarrow0\), each summand increases to \(v_\beta\). Monotone convergence gives

\[
\lim_{t\downarrow0}\frac{g(t)-g(0)}t
=c_2(Z)H+2\sum_{\beta\in J_D}v_\beta.
\tag{8}
\]

Since every \(v_\beta\) is a positive integer, the limit is finite exactly when \(J_D\) is finite. In particular every unattained class has infinite inward Chern slope. Merely knowing that \(\mu(D)\) is finite or zero does not control this slope.

## Third volume difference

Define

\[
F(u)=\operatorname{vol}_{\mathbb R^3}
\{(x,y,z)\in[0,1]^3:x+y+z<u\}.
\tag{9}
\]

Thus \(F\) is nondecreasing, \(F(u)=0\) for \(u\le0\), and \(F(u)=1\) for \(u\ge3\). A single hinge has almost-everywhere third derivative

\[
\frac{d^3}{dt^3}\bigl[b(\tau-t)_+^3\bigr]
=-6b\,\mathbf1_{t<\tau}.
\]

Integrating this identity over \([0,t]^3\) gives its forward third difference. Substitution into (5) yields

\[
\frac{\Delta_t^3f(0)}{t^3}
=6H^3-6\sum_{\beta\in J_D}b_\beta F(\tau_\beta/t).
\tag{10}
\]

The termwise subtraction is legitimate: the original hinge values at the four arguments are dominated by their summable values at zero. Alternatively, all third differences have one sign and can be handled by monotone convergence of finite partial sums.

The right-hand sum increases as \(t\downarrow0\), so

\[
\boxed{
\lim_{t\downarrow0}\frac{\Delta_t^3f(0)}{t^3}
=6\left(H^3-\sum_{\beta\in J_D}W_\beta(H\beta)^3\right).}
\tag{11}
\]

The value is \(-\infty\) when \(J_D\) is infinite. The equivalence with the stated third-difference criterion follows directly. If \(J_D\) is finite, choose \(\epsilon\) below its smallest positive \(\tau_\beta\); every hinge is then an ordinary cubic, so \(f\) is exactly cubic. Conversely a cubic germ has a finite third difference and therefore finite \(J_D\).

Semialgebraicity is equivalent as well. At each distinct positive \(\tau_\beta\), the third derivative of (5) jumps upward by

\[
6\sum_{\tau_{\beta'}=\tau_\beta}b_{\beta'}>0.
\tag{12}
\]

There is no cancellation. Hence the second derivative fails to be differentiable at exactly these knots, locally away from zero. A semialgebraic function has a semialgebraic differentiability locus; a semialgebraic subset of the line is a finite union of points and intervals. Infinitely many isolated knots accumulating at zero are therefore impossible for a semialgebraic germ. The same argument works in any o-minimal structure in which the germ is definable. No definability of the actual volume germ is asserted.

## Exact remainder after a quadratic jet

Suppose

\[
f(t)=At+Bt^2+o(t^2).
\tag{13}
\]

The second-difference argument from [the second-wall-moment theorem](general-wall-attainment.md#a-second-actual-wall-moment) applies after subtracting \(At\). It proves

\[
\sum_{\beta\in J_D}b_\beta\tau_\beta
=\sum_{\beta\in J_D}W_\beta a_\beta h_\beta^2<\infty.
\tag{14}
\]

Expand each hinge to order two and use (14). The coefficients of the constant, linear and quadratic terms are fixed by (13), while the exact remainder is

\[
\frac{f(t)-At-Bt^2}{t^3}
=H^3-\sum_{\beta\in J_D}b_\beta\kappa(\tau_\beta/t),
\qquad
\kappa(u)=1-(1-u)_+^3.
\tag{15}
\]

Here \(u>0\), and \(0<\kappa(u)\le\min\{1,3u\}\), which gives convergence for every \(t>0\). Since \(\kappa(\tau/t)\uparrow1\), an infinite wall set forces this normalized remainder to tend to \(-\infty\). A lower cubic support

\[
f(t)\ge At+Bt^2-Ct^3
\tag{16}
\]

even along a sequence tending to zero, therefore suffices for attainment. The quadratic expansion itself is weaker and does not suffice.

## Anisotropic algebraic height

Assume a rescaling of \(D\) has algebraic coordinates, and let \(V_D\) be its minimal rational divisor subspace, of dimension \(r\ge2\). Choose a rational basis and rescale to write

\[
D=B_0+\alpha_1B_1+\cdots+\alpha_{r-1}B_{r-1},
\tag{17}
\]

where \(1,\alpha_1,\ldots,\alpha_{r-1}\) are real algebraic and linearly independent over \(\mathbb Q\). Any positive scalar absorbed in this notation changes only the constants and parameter scale. Clear one common denominator in the rational classes \(B_j\), and put \(x_j=B_j\beta\) in the resulting integral coordinate convention.

[Schmidt, *Simultaneous approximation to algebraic numbers by rationals*, Theorem 2 and its corollary, p. 189](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6099-11511_2006_Article_BF02392334.pdf#page=1), give the following multiplicative lower bound. For every \(\epsilon>0\), there is \(c_\epsilon>0\) such that

\[
|D\beta|
\ge c_\epsilon
\left(\prod_{j=1}^{r-1}\max\{1,|x_j|\}\right)^{-1-\epsilon}
\quad\text{whenever }D\beta\ne0.
\tag{18}
\]

To cover zero coordinates, apply Schmidt's theorem to the nonzero subset of the \(x_j\), then take the minimum constant over the finitely many subsets. When all transverse coordinates vanish, the pairing is a nonzero integral multiple of one fixed constant. The finitely many exceptional tuples have nonzero pairings by rational independence, so they are absorbed into \(c_\epsilon\). Taking distance to the nearest integer handles every possible \(x_0\).

Write

\[
P(\beta)=\prod_{j=1}^{r-1}\max\{1,|x_j|\}.
\]

Suppose that, for all actual negative walls sufficiently close to the boundary,

\[
P(\beta)\le C h_\beta^\kappa
\tag{19}
\]

for some \(\kappa\ge0\). Equations (18)–(19) imply

\[
\tau_\beta\ge c_\epsilon h_\beta^{-\eta},
\qquad \eta=1+\kappa(1+\epsilon).
\tag{20}
\]

The automatic choice is \(\kappa=r-1\). Indeed, the established effective seed orientation puts \(\beta/h_\beta\) in a compact slice of the closed curve cone, so every \(|x_j|\le C_jh_\beta\). Smaller \(\kappa\) measures actual anisotropic growth of the transported curve coordinates; it is not automatic from algebraicity.

**Theorem.** Under (17) and (19), either

\[
\Delta_t^3f(0)=O(t^\gamma),\qquad
\gamma>3-\frac3{1+\kappa},
\tag{21}
\]

or

\[
g(t)-g(0)=O(t^\lambda),\qquad
\lambda>\frac{\kappa}{1+\kappa},
\tag{22}
\]

forces finite \(J_D\) and smooth nef attainment.

For (21), it suffices to treat \(\gamma<3\), since any stronger bound also supplies one with an exponent strictly between the threshold and three. At \(t=\tau_\beta/3\), formula (10), positivity and \(F(3)=1\) give

\[
h_\beta^3\le b_\beta\le H^3+C\tau_\beta^{\gamma-3}.
\tag{23}
\]

Choose \(\epsilon>0\) small enough that \(\eta(3-\gamma)<3\). By (20), the right side of (23) is at most \(H^3+C'h_\beta^{\eta(3-\gamma)}\), which bounds \(h_\beta\). Integral curve vectors in the fixed compact-height slice are finite, so there are only finitely many such walls. Walls whose \(\tau_\beta\) are bounded away from zero were already finite.

For (22), reduce similarly to \(\lambda<1\). At \(t=\tau_\beta\), equation (7), \(c_2(Z)H\ge0\), and \(v_\beta\ge h_\beta\) give

\[
2h_\beta\tau_\beta\le g(\tau_\beta)-g(0)
\le C\tau_\beta^\lambda.
\tag{24}
\]

Choose \(\epsilon\) with \(\eta(1-\lambda)<1\). Substituting (20) bounds \(h_\beta\) just as before. This proves the theorem. Taking \(\kappa=r-1\) yields (2)–(3).

The theorem does not assume that the number field containing the coefficients has degree \(r\). Its exponent depends on their rational linear rank. It also needs no ample class in \(V_D\). In rank two, for example, quadratic volume growth gives (2) for every algebraic direction, even when the field degree is greater than three. The earlier degree-at-most-three norm argument retains its stronger rank-three endpoint \(f(t)=O(t^2)\), which the arbitrary-algebraic-rank argument does not establish.

## Sublinear volume selection

Suppose additionally that \(V_D\) contains the ample class \(H\). Put \(d=r-1\), choose rational coordinates in this space with \(D=(\alpha,1)\), and use the determinant-one lattices from [the inward approximation lemma](general-boundary-volume-selection.md#an-inward-approximation-lemma):

\[
\Lambda_Q=\{(Q^{1/d}(p-m\alpha),m/Q):(p,m)\in\mathbb Z^d\times\mathbb Z\}.
\tag{25}
\]

Schmidt's simultaneous theorem, Theorem 1 and its corollary in the same paper, implies

\[
\lambda_1(\Lambda_Q)\ge c_\delta Q^{-\delta}
\quad\text{for every }\delta>0.
\tag{26}
\]

Indeed, a lattice vector of norm \(u\le1\) has \(|m|\le uQ\) and \(\|p-m\alpha\|\le uQ^{-1/d}\). The simultaneous algebraic lower bound \(\|p-m\alpha\|\ge c_\epsilon |m|^{-1/d-\epsilon}\), with finitely many exceptions absorbed into the constant, forces a lower bound for \(u\) by an arbitrarily small negative power of \(Q\). The case \(m=0\) has length at least \(Q^{1/d}\). This proves (26).

Minkowski's second theorem now bounds the covering radius \(R_Q\) by \(C_\eta Q^\eta\) for every \(\eta>0\); increase it to at least one. The prior inward construction still works when the radius grows: use an ample target whose transverse coordinates are a fixed sufficiently large multiple of \(R_Q\), and a last-coordinate target that is a fixed multiple of \(R_Q\). It gives integral big movable classes

\[
L_Q=q_QD+e_QA_Q,
\qquad
q_Q\asymp QR_Q,\qquad
e_Q=R_QQ^{-1/d},
\tag{27}
\]

where \(A_Q\) lies in one fixed compact subset of the ample cone. As before, a bounded correction along \(D\), now multiplied by \(e_Q\), ensures that all normalized errors are ample. Since \(e_Q/q_Q\asymp Q^{-r/d}\), volume monotonicity gives

\[
\frac{\operatorname{vol}(L_Q)}{q_Q}
\le C Q^2R_Q^2 f(C'Q^{-r/d}).
\tag{28}
\]

If \(f(t)=O(t^\gamma)\) with \(\gamma>2d/r\), choose \(\eta>0\) so small that \(2+2\eta-\gamma r/d<0\). The right side of (28) tends to zero.

Make each \(L_Q\) nef on a smooth model \(X_Q\). The [uniform nef Chern estimate](general-wall-attainment.md#a-uniform-nef-chern-estimate) and nonnegativity of every marked Chern form on the common movable cone give

\[
0\le q_Q\mu(D)
\le c_2(X_Q)L_Q
\le C_0\operatorname{vol}(L_Q)+C_1.
\tag{29}
\]

Divide by \(q_Q\to\infty\) and use (28). Hence \(\mu(D)=0\).

This construction produces sublinear volume, not bounded volume. It therefore gives no repeated marked model, even when \(\operatorname{Bir}(Z)\) is finite. The higher-rank quadratic lower bound is compatible with (28): quadratic growth lies strictly above the sublinear-volume threshold \(2(r-1)/r\), but below the bounded-volume threshold \(3(r-1)/r\) when \(r\ge4\).

## Limitation of scalar positivity

The preceding regularity cannot be inferred just from a quadratic lower bound, convergence of the first two wall moments, and concavity of the cube root. A scalar comparison makes this explicit.

For \(i\ge1\), set

\[
h_i=2^i,\qquad a_i=2^{-4i},\qquad W_i=1,
\qquad \tau_i=2^{-5i},\qquad b_i=2^{3i},
\]

\[
P_0(t)=-\frac1{4095}+\frac3{127}t+3t^2+t^3,
\qquad
f_0(t)=P_0(t)+\sum_{i\ge1}(a_i-h_it)_+^3.
\tag{30}
\]

The three convergent geometric series are

\[
\sum_i b_i\tau_i^3=\frac1{4095},\qquad
\sum_i b_i\tau_i^2=\frac1{127},\qquad
\sum_i b_i\tau_i=\frac13.
\tag{31}
\]

Expansion as in (15) gives

\[
f_0(t)=4t^2+t^3\left[1-\sum_i b_i\kappa(\tau_i/t)\right]
=4t^2-\Theta(t^{12/5}).
\tag{32}
\]

The last comparison follows by splitting the geometric series at \(2^{-5i}\asymp t\): the head has sum comparable to \(t^{-3/5}\), and the tail is bounded above by \(3t^{-1}\sum b_i\tau_i\) over that tail, of the same order. The largest head term gives the lower estimate. Convexity of each hinge, after removing its constant and linear terms, also gives

\[
f_0(t)\ge3t^2+t^3.
\tag{33}
\]

Differentiating the locally finite expression for positive \(t\), and estimating the same tails, yields

\[
f_0'(t)=8t+O(t^{7/5}),\qquad
f_0''(t)=8+O(t^{2/5}).
\]

Therefore

\[
3f_0f_0''-2(f_0')^2=-32t^2+o(t^2)<0
\tag{34}
\]

near zero, so \(f_0^{1/3}\) is concave there. All walls have positive integral \(h_i,W_i\), yet infinitely many remain.

This is a scalar analytic obstruction only. The values \(a_i,h_i\) and \(P_0\) have not been realized by one finite-rank divisor/curve lattice with an integral intersection cubic, and no Calabi–Yau counterexample is obtained. The example isolates the missing role of arithmetic or further geometric regularity; it cannot be used against the algebraic-height theorem.

## Remaining geometric problem

The exact criterion replaces one difficult assertion by a sharply quantified equivalent one: failure of nef attainment forces infinite inward Chern slope, divergent negative normalized third volume difference, and infinitely many noncancelling third-derivative jumps. Algebraic directions require less regularity, and geometric restrictions on the product of wall coordinates would improve the threshold even in large Picard rank.

No argument here forces an arbitrary finite-birational-group contact to satisfy those estimates, to have algebraic coordinates, or to have the anisotropic product bound with a small exponent. The sublinear-volume construction gives a zero infimum under weaker growth, but does not force its attainment. Nef attainment at one contact also does not by itself give a finite neighborhood of all approaching chambers. The full deformation-finiteness problem still needs a global geometric mechanism for these residual contacts, together with the separate primitive-volume bound.
