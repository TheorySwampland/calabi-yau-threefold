# A nonlinear obstruction system for an elliptic product end

Date: 2026-10-16. Batch 33. New author argument, awaiting review. This note constructs a convergent family of approximate elliptic fibers, derives an exact homogeneous equation for its remaining obstruction, and proves that the obstruction vanishes to every polynomial order at infinity. It does not claim that the obstruction vanishes identically. The [first-order calculation](primitive-tale-end-linearization.md) is retained without reproof.

## Hypotheses and result

Let

\[
U_R=\{Z\in\mathbb C^2:|Z|>R\},\qquad
E=\mathbb C/\Lambda,
\qquad X=U_R\times E,
\]

and let \(J\) be a smooth integrable complex structure on \(X\). Use the global translation-invariant forms \(dW,d\bar W\) on \(E\). Assume \(J\) approaches the product structure with some rate \(\tau>0\): in the fixed product frame, its Beltrami coefficients satisfy

\[
\left|\partial_Z^I\partial_E^L\mu\right|
\leq C_{I,L}r^{-\tau-|I|},\qquad r=|Z|.
\tag{1}
\]

Here \(\partial_Z^I\) denotes real horizontal derivatives; every fixed number of vertical derivatives is permitted. In particular, the stronger estimates assigning a factor \(r^{-1}\) to every product derivative imply (1). No Kähler assumption is used below.

After increasing \(R\), represent a \((1,0)\) coframe for \(J\) as

\[
\begin{aligned}
\theta^a&=dZ^a-A^a_j\,d\bar Z^j-C^a\,d\bar W,
&&a,j\in\{1,2\},\\
\theta^3&=dW-B_j\,d\bar Z^j-D\,d\bar W.
\end{aligned}
\tag{2}
\]

Repeated horizontal indices are summed. Every coefficient in (2) satisfies (1).

**Proposition.** On a sufficiently far-out product end there are smooth periodic functions \(f_b:E\to\mathbb C^2\), \(g_b:E\to\mathbb C\), with zero fiber means, and smooth functions

\[
t:U_{R_1}\to\mathbb C,
\qquad h:U_{R_1}\to\mathbb C^2,
\]

such that the maps

\[
F_b(w)=(b+f_b(w),\,w+g_b(w)),
\qquad V=\partial_{\bar w}+t(b)\partial_w
\tag{3}
\]

satisfy

\[
\theta^a(dF_bV)=h^a(b),\qquad
\theta^3(dF_bV)=0.
\tag{4}
\]

All four unknowns decay as \(O(r^{-\tau})\); their \(k\)-th horizontal parameter derivatives decay as \(O(r^{-\tau-k})\), with any fixed number of vertical derivatives on \(f,g\). The map \(\Psi(b,w)=F_b(w)\) is a diffeomorphism onto its image after restricting farther out, and its image contains a product end.

Moreover, there are smooth matrix coefficients \(\mathcal A_i^j,\mathcal B_i\) on the base such that

\[
\boxed{\quad
\partial_{\bar b^i}h+
\mathcal A_i^j\partial_{b^j}h
=\mathcal B_i h,
\qquad i=1,2,
\quad}
\tag{5}
\]

with estimates

\[
\left|\partial_b^I\mathcal A_i^j\right|
\leq C_I r^{-\tau-|I|},
\qquad
\left|\partial_b^I\mathcal B_i\right|
\leq C_I r^{-\tau-1-|I|}.
\tag{6}
\]

Thus the remaining obstruction is a decaying solution of a homogeneous overdetermined elliptic system which approaches \(\bar\partial h=0\). The subsequent corollary improves its decay to every polynomial order. Neither result supplies a uniqueness theorem for (5) on the exterior domain.

## The convergent fiber construction

For each fixed \(b\), impose (4) with \(f,g\) of mean zero. This is a nonlinear first-order equation on the fixed compact elliptic curve, with the constant unknowns \(h\in\mathbb C^2\) and \(t\in\mathbb C\). At the product structure and the zero solution, the differential in the unknowns is

\[
(\dot f,\dot g,\dot h,\dot t)
\longmapsto
\bigl(\partial_{\bar w}\dot f-\dot h,
\partial_{\bar w}\dot g+\dot t\bigr).
\tag{7}
\]

For any fixed \(k\geq2\) and \(0<\alpha<1\), this is an isomorphism from the mean-zero \(C^{k+1,\alpha}\) functions together with the displayed constants to \(C^{k,\alpha}(E,\mathbb C^3)\). Indeed, constants account for the entire cokernel of \(\bar\partial_E\), while that operator has an inverse on mean-zero functions.

The Banach implicit function theorem therefore solves (4) when the coefficients of (2) are sufficiently small in a fixed neighborhood of \(\{b\}\times E\). The constants and neighborhood size can be chosen uniformly for all sufficiently large \(|b|\), because the curve, its metric, and the inverse in (7) are fixed. Applying the theorem at one fixed regularity, differentiating the equations, and using elliptic regularity gives the smooth solution. Uniqueness in the small mean-zero neighborhood identifies the solutions obtained at higher regularity.

The equations contain derivatives of \(f,g\) only in \(w\). Hence this construction has no horizontal derivative loss. Dependence on \(b\) is ordinary parameter dependence: differentiating once in \(b\) introduces a horizontal derivative of a coefficient of (2), and the same uniformly invertible fiber operator controls the derivative of the solution. Induction gives the claimed horizontal estimates.

In particular, \(\partial_b f,\partial_b g=O(r^{-\tau-1})\), while the vertical derivatives are \(O(r^{-\tau})\). Thus \(\Psi\) is locally invertible far out. Its bounded displacement, small derivative, and degree-one homotopy to the identity make it a diffeomorphism on a further tail onto an image containing a still farther tail. Equivalently, one can extend its small displacement through a cutoff on a larger product space and use the resulting small global perturbation of the identity. Only its restriction to the original end is used here.

Since \(|t|<1\), the vector field \(V\) defines a constant complex structure on each parameter torus. Equation (4) is an actual convergent construction; only its constant horizontal error \(h(b)\) remains.

## A normal coframe adapted to the approximate fibers

Pull the forms (2) back by \(\Psi\), denoting them by \(\Theta^a,\Theta^3\). In the rest of the proof, all vector fields live in the \((b,w)\) coordinates. Put

\[
\bar V=\partial_w+\bar t(b)\partial_{\bar w},
\qquad
\kappa^a=\frac{\Theta^a(\bar V)}{\Theta^3(\bar V)},
\qquad
\eta^a=\Theta^a-\kappa^a\Theta^3.
\tag{8}
\]

The denominator tends to one. The forms \(\eta^1,\eta^2,\Theta^3\) are a \((1,0)\) coframe, and (4) gives

\[
\eta(V)=h,\qquad
\eta(\bar V)=0,\qquad
\Theta^3(V)=0.
\tag{9}
\]

Solving the first two identities for the vertical coordinate evaluations gives

\[
\eta(\partial_w)=q h,
\qquad
q=-\frac{\bar t}{1-|t|^2}.
\tag{10}
\]

Define the matrix

\[
P^a_j=\eta^a(\partial_{b^j}).
\tag{11}
\]

The parameter estimates from the preceding construction imply

\[
P=I+O(r^{-\tau-1}),
\qquad
\partial_E^L(P-I)=O(r^{-\tau-1})
\tag{12}
\]

for each fixed \(L\), with one additional factor \(r^{-1}\) per horizontal derivative. To see the improved horizontal rate, evaluate the pullbacks of (2) on \(\partial_b\): the leading term is \(db\), and every other term contains \(\partial_b f\) or \(\partial_b g\). The subtraction in (8) also has that property because \(\Theta^3(\partial_b)=O(r^{-\tau-1})\) and \(\kappa=O(r^{-\tau})\).

Let

\[
R_a=\Psi_*^{-1}\partial_{Z^a}.
\tag{13}
\]

Equation (2) gives the exact evaluations

\[
\eta^a(R_c)=\delta^a_c,
\qquad
\Theta^3(R_c)=0.
\tag{14}
\]

Consequently

\[
V-h^aR_a\in T^{0,1}_{\Psi^*J}.
\tag{15}
\]

Finally choose the canonical horizontal \((0,1)\) fields with zero \(\partial_{\bar w}\) coefficient:

\[
H_i=\partial_{\bar b^i}
+a_i^j(b,w)\partial_{b^j}
+u_i(b,w)\partial_w.
\tag{16}
\]

They exist because \(\Psi^*J\) is close to the product structure. Their coefficients satisfy \(a_i,u_i=O(r^{-\tau})\), with the horizontal and vertical derivative estimates used above.

## Integrability gives a homogeneous equation before averaging

Set

\[
(S_i)^a{}_c=d\eta^a(H_i,R_c).
\tag{17}
\]

Since \(J\) is integrable, the exterior derivative of a \((1,0)\) form vanishes on two \((0,1)\) vectors. Equations (15)–(17) therefore imply

\[
d\eta(H_i,V)=S_i h.
\tag{18}
\]

This identity is exact. In particular, it has no term independent of \(h\).

The coefficient \(S_i\) has the estimate

\[
S_i=O(r^{-\tau-1}).
\tag{19}
\]

There is no need to assume an extra decay factor for vertical derivatives to prove (19). Indeed, \(\Theta^3(H_i)=\Theta^3(R_c)=0\), so the term \(d\kappa^a\wedge\Theta^3\) drops out of (17). In the original coordinates, the other terms are \(d\theta^a(\Psi_*H_i,\partial_{Z^c})\) and \(\kappa^a d\theta^3(\Psi_*H_i,\partial_{Z^c})\). Because (2) has only \(d\bar Z,d\bar W\) in its variable part, contraction with \(\partial_{Z^c}\) differentiates its coefficients only in that horizontal direction. Equation (1) then gives (19), together with its differentiated estimates.

The commutator calculated from (3) and (16) is

\[
[H_i,V]
=-V(a_i^j)\partial_{b^j}
+\bigl(H_i t-Vu_i\bigr)\partial_w.
\tag{20}
\]

Using \(\eta(H_i)=0\), (9)–(11), and (20), equation (18) becomes

\[
P V(a_i)
=-\partial_{\bar b^i}h-a_i^j\partial_{b^j}h
+\left[S_i+q(H_i t-Vu_i)I\right]h.
\tag{21}
\]

Here \(a_i\) is regarded as a column vector. This is the required homogeneous identity before taking fiber averages.

## Averaging and coefficient bounds

Let \(\langle\cdot\rangle\) denote average over the fixed flat measure of \(E\). For each \(b\), \(V=\partial_{\bar w}+t(b)\partial_w\) has constant coefficients, so

\[
\langle V\varphi\rangle=0
\tag{22}
\]

for every periodic smooth function or matrix \(\varphi\). Multiply (21) by \(P^{-1}\) and average. Put

\[
M=\langle P^{-1}\rangle,
\qquad
N_i^j=\langle a_i^jP^{-1}\rangle.
\tag{23}
\]

The result is

\[
M\partial_{\bar b^i}h+N_i^j\partial_{b^j}h=K_i h,
\tag{24}
\]

where an integration by parts in the term involving \(Vu_i\) gives the explicit matrix

\[
\begin{aligned}
K_i={}&\langle P^{-1}S_i\rangle\\
&+q\left[
M\partial_{\bar b^i}t
+N_i^j\partial_{b^j}t
+\left\langle (VP^{-1})u_i\right\rangle
\right].
\end{aligned}
\tag{25}
\]

The integration by parts is useful: a pointwise estimate on \(qVu_i\) alone would give only \(O(r^{-2\tau})\) under (1). Equation (12) instead gives

\[
VP^{-1}=O(r^{-\tau-1}),
\tag{26}
\]

and hence (19), (23), and (25) yield

\[
M=I+O(r^{-\tau-1}),\quad
N_i^j=O(r^{-\tau}),\quad
K_i=O(r^{-\tau-1}).
\tag{27}
\]

The same argument after horizontal differentiation gives the corresponding symbol estimates. Inverting \(M\) proves (5)–(6), with \(\mathcal A_i^j=M^{-1}N_i^j\) and \(\mathcal B_i=M^{-1}K_i\). \(\square\)

## The obstruction decays to every polynomial order

The following quantitative Hartogs estimate is useful because it involves only points at least as far out as the point being estimated.

**Lemma.** Let \(f:U_R\to\mathbb C^m\) be smooth and tend uniformly to zero at infinity. If

\[
|\bar\partial f(z)|\leq C|z|^{-\sigma-1}
\quad\text{for some }\sigma>0,
\tag{28}
\]

then

\[
|f(z)|\leq C_\sigma C|z|^{-\sigma}.
\tag{29}
\]

**Proof.** At \(z\in U_R\), choose a unit vector \(v\in\mathbb C^2\) Hermitian-orthogonal to \(z\). The affine complex line \(z+\mathbb C v\) stays inside \(U_R\), since

\[
|z+sv|^2=|z|^2+|s|^2.
\tag{30}
\]

Apply the one-variable Cauchy–Green formula to \(F(s)=f(z+sv)\) on disks centered at zero and let their radius tend to infinity. The boundary integral tends to zero because \(F\to0\). The integral involving \(\partial_{\bar s}F/s\) is absolutely convergent by (28). Consequently, up to the harmless choice of sign in the Cauchy–Green convention,

\[
f(z)=-\frac1\pi\int_{\mathbb C}
\frac{\partial_{\bar s}F(s)}{s}\,dA(s).
\tag{31}
\]

Using \(\partial_{\bar s}F=\bar v^i\partial_{\bar z^i}f\) and polar coordinates gives

\[
|f(z)|
\leq 2C\int_0^\infty
(|z|^2+\rho^2)^{-(\sigma+1)/2}\,d\rho
=C_\sigma C|z|^{-\sigma}.
\tag{32}
\]

The same argument applies componentwise, or directly to the vector-valued integral. \(\square\)

**Corollary.** The obstruction constructed in the proposition satisfies

\[
|\partial_b^I h|=O(r^{-N-|I|})
\quad\text{for every }N>0
\text{ and every horizontal multiindex }I.
\tag{33}
\]

**Proof.** Suppose first that \(h=O(r^{-\sigma})\), with \(\sigma>0\). The principal symbol of the first-order operator in (5) is injective for every nonzero real covector when \(r\) is sufficiently large, because it is a small perturbation of the symbol of \(\bar\partial\) on vector-valued functions. Applying its formal adjoint gives a strongly elliptic second-order system with uniformly controlled coefficients on balls whose radii are a fixed small multiple of the distance to the origin.

After rescaling any such ball to unit size, (6) bounds every coefficient derivative uniformly. Standard interior elliptic estimates, followed by Sobolev embedding or Schauder estimates, therefore give

\[
|\partial_b^I h|=O(r^{-\sigma-|I|})
\tag{34}
\]

on a farther exterior domain. The loss of a fixed factor in the inner radius affects neither the rate nor the validity of an asymptotic statement.

Equations (5), (6), and (34) imply

\[
|\bar\partial h|=O(r^{-\sigma-\tau-1}).
\tag{35}
\]

The lemma, with exponent \(\sigma+\tau\), now gives

\[
h=O(r^{-\sigma-\tau}).
\tag{36}
\]

Start with the already established rate \(\sigma=\tau\) and repeat (34)–(36). After \(m\) repetitions the rate is \((m+1)\tau\); since \(\tau>0\), these exponents exceed every prescribed \(N\). A final application of (34) gives all derivative estimates in (33). Constants may depend on \(N\); no uniform control of those constants is claimed. \(\square\)

## What remains to obtain an actual elliptic fibration

If one proves \(h=0\), equation (4) makes each \(F_b(E)\) an actual compact complex curve. There is also a direct check that the transverse complex structure descends: with \(h=0\), equation (21) gives \(V(a_i)=0\). A scalar function on the compact elliptic curve with its constant complex structure annihilated by \(V\) is constant, so the coefficients \(a_i^j\) are independent of \(w\). The projected fields \(\partial_{\bar b^i}+a_i^j(b)\partial_{b^j}\) then define an integrable base complex structure, and the projection in the \((b,w)\) coordinates is holomorphic.

The outstanding step is therefore uniqueness for a solution of (5) that vanishes to every polynomial order, with the small matrix coefficients (6). The quantitative Hartogs estimate leaves the term \(r\mathcal A\partial h\) if used for direct absorption. Ordinary interior gradient estimates control a farther exterior by a nearer one: this suffices for the rate bootstrap above, but does not by itself give an absorption inequality on the same exterior domain. A suitable uniqueness theorem at infinity, or an additional analytic argument after compactification, is still needed to conclude \(h=0\). No such final uniqueness assertion is made in this note.

This reduction concerns a holomorphic projection to a possibly deformed transverse surface. It does not require that the transverse deformation be trivial, and it does not construct holomorphic coordinates on that surface. The infinite-dimensional transverse \(\bar\partial\)-cohomology of a complex two-dimensional exterior is therefore not discarded.
