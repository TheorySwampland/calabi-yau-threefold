# Anisotropic complex-structure decay on a quartic TALE end

Date: 2026-10-16. Batch 33 author calculation, awaiting independent review. This sharpens the block estimates in [the complex-end note](primitive-tale-complex-end.md). It does not construct a holomorphic elliptic fibration.

## Result and geometric input

Let a Ricci-flat Kähler six-manifold have a full TALE end with four-dimensional tangent cone. Assume the limiting vertical two-plane is complex. This holds in the unresolved nontrivial-base-group case with a global parallel holomorphic volume form, by the complex-end note. Work on the finite product end cover and unwrap the torus for calculations. Write the coordinates as

\[
(x,y)\in(\mathbb R^4\setminus B)\times\mathbb R^2,
\qquad r=|x|.
\]

The flat-connection gauge retained in [the parallel-form note](primitive-additive-suspension-parallel-form.md) gives

\[
g=\bar g+e,
\qquad
\bar g=b_{ij}(x)\,dx^i dx^j
+Q_{ab}(x)(dy^a+A^a_i(x)dx^i)(dy^b+A^b_j(x)dx^j),
\tag{1}
\]

where, to every finite derivative order needed below,

\[
\partial_x^I(b-\delta)=O(r^{-1-|I|}),
\qquad
\partial_x^I(Q-Q_\infty)=O(r^{-4/3-|I|}),
\qquad
\partial_x^I A=O(r^{-4/3-|I|}),
\tag{2}
\]

and

\[
|\nabla_g^k e|_g=O(r^{-7/3-k}).
\tag{3}
\]

The source for this input is [Chen–Li, Theorem 5.17, Proposition 5.18, and Appendix Theorem A.1](https://arxiv.org/pdf/1908.07248), used in precisely the gauge constructed in the linked parallel-form note. Full TALE Ricci-flat curvature decay gives the higher derivative condition by elliptic estimates on the regular unwrapped balls. In particular, (3) is the all-orders version of the first three estimates already used there.

Use the fixed splitting into horizontal and vertical coordinate directions, denoted by \(H\) and \(V\). Superscripts on a block indicate the output and subscripts its input. Let \(J_\infty\) be the limiting constant complex structure, with \(J_\infty H=H\) and \(J_\infty V=V\). Then

\[
\begin{split}
\partial_x^I\partial_y^L(J^H_H-J^H_{\infty,H})&=O(r^{-1-|I|}),\\
\partial_x^I\partial_y^L J^V_H&=O(r^{-4/3-|I|}),\\
\partial_x^I\partial_y^L J^H_V&=O(r^{-4/3-|I|}),\\
\partial_x^I\partial_y^L(J^V_V-J^V_{\infty,V})&=O(r^{-4/3-|I|}).
\end{split}
\tag{4}
\]

Constants may depend on the finite multiindices \(I,L\). No decay gain for a vertical derivative is required in (4). These estimates suffice for the anisotropic weighted Newlander–Nirenberg compactification criterion.

## Converting the metric estimates

First, (3) can be converted to coordinate estimates without losing a power for every derivative. This is stronger than the deliberately conservative finite-order bound used in the harmonic-form argument.

Let \(D=\nabla^g-\nabla^{\bar g}\). The difference-of-connections formula and \(g=\bar g+e\) give schematically

\[
D=g^{-1}*\nabla^{\bar g}e,
\qquad
\nabla^g e=\nabla^{\bar g}e+D*e.
\tag{5}
\]

Because \(e=o(1)\), the last identity is a uniformly invertible linear relation between \(\nabla^g e\) and \(\nabla^{\bar g}e\). Thus \(\nabla^{\bar g}e=O(r^{-10/3})\). Differentiating (5) inductively, with (3), gives

\[
|(\nabla^{\bar g})^k e|=O(r^{-7/3-k}).
\tag{6}
\]

Every nonlinear correction contains a lower derivative of \(e\) and is smaller than the asserted leading bound. The coefficients of \(\bar g\) are independent of \(y\); (2) gives coordinate Christoffel symbols \(O(r^{-2})\), with each horizontal derivative gaining a power of \(r^{-1}\). Consequently tensor-to-coordinate conversion in (6), by induction, gives

\[
|\partial_x^I\partial_y^L e|=O(r^{-7/3-|I|-|L|}).
\tag{7}
\]

The extra vertical decay in (7) is only used to make the connection estimates immediate; the conclusion (4) asks for less.

For a fixed horizontal coordinate direction \(\partial_{x^i}\), let \(\Gamma_i\) denote the connection matrix in the fixed coordinate frame. Directly from (1), (2), and (7),

\[
(\Gamma_i)^H_H=O(r^{-2}),
\qquad
(\Gamma_i)^V_H,(\Gamma_i)^H_V,(\Gamma_i)^V_V=O(r^{-7/3}).
\tag{8}
\]

Each horizontal derivative improves these orders by its order. For a vertical coordinate direction,

\[
\Gamma_{y^a}=O(r^{-7/3}),
\tag{9}
\]

with the same horizontal derivative improvement. Vertical derivatives of the invariant metric vanish; vertical derivatives of the remaining connection terms are controlled by (7). In particular they do not worsen (8)–(9).

For example, the potentially important \(V\leftarrow H\) entries of \(\Gamma_i\) involve \(\partial_x(QA)\) and the inverse-metric off-diagonal block times \(\partial_x b\). Their respective orders are \(r^{-7/3}\) and \(r^{-10/3}\). Thus the slower \(r^{-2}\) horizontal connection does not appear as an inhomogeneous source for a mixed block of \(J\).

## Parallel transport preserves the faster mixed rate

Parallelness gives, in this frame,

\[
\partial_{x^i}J=J\Gamma_i-\Gamma_iJ.
\tag{10}
\]

Put \(U=J^V_H\). Its block equation is

\[
\partial_{x^i}U
=U(\Gamma_i)^H_H
+J^V_V(\Gamma_i)^V_H
-(\Gamma_i)^V_HJ^H_H
-(\Gamma_i)^V_VU.
\tag{11}
\]

The norm of \(J\) in the fixed frame is uniformly bounded. Along a radial ray, (8) and (11) therefore have the form

\[
\frac{dU}{dr}=\mathcal A(r)U+F(r),
\qquad
|\mathcal A(r)|\leq Cr^{-2},
\qquad |F(r)|\leq Cr^{-7/3},
\qquad U(\infty)=0.
\tag{12}
\]

The fundamental solution for \(\mathcal A\) between \(r\) and any larger radius is uniformly bounded, since \(r^{-2}\) is integrable. Integrating (12) from infinity gives

\[
|U(r)|\leq C\int_r^\infty s^{-7/3}\,ds
=O(r^{-4/3}).
\tag{13}
\]

The same argument gives \(J^H_V=O(r^{-4/3})\). In the \(V\leftarrow V\) equation, all connection blocks have order at most \(r^{-7/3}\), and the mixed products are smaller; integration from the fixed limit gives \(J^V_V-J^V_{\infty,V}=O(r^{-4/3})\). The horizontal block has derivative \(O(r^{-2})\), recovering its already known \(O(r^{-1})\) rate.

To obtain derivatives, use the full coordinate equations (10), rather than differentiating only the radial estimate. The first horizontal derivative of either mixed block is \(O(r^{-7/3})\): the \(O(r^{-2})\) horizontal connection is multiplied by a mixed block that already decays as \(r^{-4/3}\). Differentiating this identity inductively, using the derivative estimates for (8), proves the horizontal gains in (4). Equation (9) handles vertical derivatives; further mixed differentiation uses the same induction. This proves (4).

## The compactification weights

Choose constant complex coordinates \((z^1,z^2,w)\) compatible with \(J_\infty\), with \(w\) periodic. In a projective infinity chart set

\[
s=1/z^1,\qquad \zeta=z^2/z^1,\qquad \rho=|s|\asymp r^{-1}.
\tag{14}
\]

The coordinates tangent to the candidate divisor are \((\zeta,w)\). Horizontal covectors and vectors transform with orders

\[
dz=O(\rho^{-2})\,ds+O(\rho^{-1})\,d\zeta,
\qquad
\partial_z=O(\rho^2)\partial_s+O(\rho)\partial_\zeta.
\tag{15}
\]

For \(\Phi=J-J_\infty\), equations (4) and (15) imply the following bounds, with \(h\) denoting either tangent coordinate:

\[
\begin{split}
|\partial_s^a\partial_h^b\Phi_s^h|&\leq C_{a,b}\rho^{-2/3-a},\\
|\partial_s^a\partial_h^b\Phi_h^s|&\leq C_{a,b}\rho^{4/3-a},\\
|\partial_s^a\partial_h^b\Phi_s^s|
+|\partial_s^a\partial_h^b\Phi_h^h|&\leq C_{a,b}\rho^{1/3-a}.
\end{split}
\tag{16}
\]

Real and conjugate derivatives obey the same estimates. Some components decay substantially faster than displayed. The weakest one is the vertical-output, radial-input component: \(J^V_H=O(r^{-4/3})\) becomes \(O(\rho^{-2/3})ds\otimes\partial_w\). The tangent component \(d\zeta\otimes\partial_w\) has order \(\rho^{1/3}\). The horizontal-to-horizontal terms satisfy stronger weights because their original rate is \(r^{-1}\).

Thus (16) is exactly the four-block hypothesis of [Chi Li, Proposition 6.1](https://arxiv.org/html/1405.2433#S6.SS1.thm1), with the positive noninteger exponent \(\eta=1/3\). That local theorem requires only finitely many derivatives, through \(2n+1=7\) in complex dimension three; those are supplied by the preceding argument. The separate compactification note applies the theorem and patches its holomorphic charts. This calculation makes no assertion that the normal bundle of the resulting divisor is ample, nor that its elliptic ruling extends to neighboring fibers.
