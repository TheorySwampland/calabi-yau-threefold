# Primitive additive suspension: the forced parallel period form

Date: 2026-10-14. Batch 29 exploration. This note completes a new author proof, which awaits independent review. It uses the [noncollapse and period-form note](primitive-additive-suspension-noncollapse.md), the [curvature-decay note](primitive-additive-suspension-curvature-decay.md), and the [holonomy note](primitive-additive-suspension-holonomy.md). The retained [no-line theorem](primitive-additive-suspension-line.md) is not re-audited.

## Result

For \(m\geq2\) and \(t\neq0\), let

\[
Y_m=\{xy=z^m-1\},\qquad
Z_t=(Y_m\times\mathbb C_w)/\Lambda,
\qquad
\gamma_\lambda=(\phi_{t\overline\lambda},w+\lambda),
\]

where \(\phi\) is the flow of

\[
V=x^{m-1}(x\partial_z+mz^{m-1}\partial_y).
\]

**Theorem.** The nontrivial additive suspension \(Z_t\) admits no complete Ricci-flat Kähler metric satisfying

\[
\operatorname{Vol}B(p,R)\geq cR^4\quad(R\geq1),
\qquad
\int_{Z_t}|\mathrm{Rm}|^2\,dV<\infty.
\]

The lower volume bound automatically becomes two-sided quartic growth by the retained orbit-packing argument. The new step proved here is that any metric with these hypotheses would make its bounded holomorphic period form parallel. Its real part then produces a line on the universal cover, contradicting the retained no-line theorem. No extension to metrics without the volume or energy hypotheses is asserted.

## Retained input

Assume such a metric exists and write \(M=Z_t\). The preceding three notes establish the following facts.

* There is a bounded, nowhere-zero closed holomorphic one-form

    \[
    \alpha=dw+dG(x),\qquad G\in\mathcal O(\mathbb C),
    \]

    whose periods are \(\lambda\in\Lambda\). On every fixed elliptic slice \(E_y\simeq\mathbb C/\Lambda\), its restriction is \(dw\).

* The metric has \(|\mathrm{Rm}|=O(r^{-10/3})\), where \(r=d(p,\cdot)\), and satisfies Chen–Li's strong holonomy control condition.

* The unique end is a TALE \(T^2\)-fibration over a four-dimensional ALE end. Its asymptotic base is \(\mathbb R^4/\mathcal G\), where \(\mathcal G\neq1\) is finite and acts freely on \(S^3\). The preceding cone argument puts \(\mathcal G\subset SU(2)\), so it has no nonzero invariant real covector.

* The compact holomorphic curves \(E_y\) escape through this end, have a common Kähler area \(A>0\), and induce isomorphisms on the fundamental group \(\pi_1(E_y)\to\pi_1(M)=\Lambda\).

A closed holomorphic one-form is locally the differential of a holomorphic function. Its real and imaginary local primitives are harmonic on a Kähler manifold, so \(\delta\alpha=0\). Thus the already constructed \(\alpha\) is a bounded closed and coclosed complex one-form. No existence theorem for general bounded harmonic representatives of ordinary cohomology classes is needed.

## End topology and monodromy

The map

\[
[q,w]\longmapsto\bigl(\phi_{-t\overline w}(q),[w]\bigr)
\]

is a smooth trivialization \(M\simeq Y_m\times E\). The end of \(Y_m\) has cross-section \(L=S^3/\mu_m\), with the \((1,-1)\) action; only \(\pi_1(L)=\mathbb Z_m\) and the rational homology of \(S^3\) will be used. Consequently, for a sufficiently far end \(\mathcal E\),

\[
\pi_1(\mathcal E)=\mathbb Z_m\times\mathbb Z^2,
\qquad
H_2(\mathcal E;\mathbb R)=\mathbb R[E_y].
\]

The trivialization fixes the elliptic slices because the flow fixes their entire divisor. Thus a sufficiently far slice represents the displayed generator.

Write \(\mathcal F\simeq T^2\) for a TALE fiber and \(B\) for its ALE base. Since the universal cover of \(B\) is \(\mathbb R^4\setminus B_0\), one has \(\pi_2(B)=0\) and finite \(\pi_1(B)\). The fibration exact sequence makes \(\pi_1(\mathcal F)\) inject into \(\pi_1(\mathcal E)\), with finite quotient. Its image in \(\pi_1(M)=\mathbb Z^2\) is therefore a rank-two finite-index subgroup: the kernel of \(\pi_1(\mathcal E)\to\pi_1(M)\) is finite, and cannot meet the injected torsion-free fiber group nontrivially.

In particular, the two complex periods of \(\alpha\) on a fiber are real-linearly independent. The linear fiber monodromy is trivial. One way to see this is that conjugation by \(\pi_1(\mathcal E)\) is trivial because this group is abelian; by fiber injectivity this is exactly the action on \(\pi_1(\mathcal F)\). Equivalently, the faithful rank-two period map forces any monodromy matrix to be the identity. Hence the TALE fibration is a principal \(T^2\)-bundle, with translational transition functions.

## Required geometric estimate

The source for the end coordinates is [Chen–Li, *On the geometry of asymptotically flat manifolds*, arXiv:1908.07248v3](https://arxiv.org/pdf/1908.07248): Corollary 5.8, printed p. 56; Theorem 5.16, p. 66; Theorem 5.17, p. 67; Proposition 5.18, pp. 68–69; and Appendix Theorem A.1, p. 82. The argument below is a deduction from those estimates, not a quoted harmonic-form theorem.

Their higher-order AF hypothesis is available here. The preceding cone proof supplies, at every sufficiently far point, a minimizing lift with injectivity radius at least a fixed positive multiple of \(r\). On a sufficiently small ball of this radius, distance downstairs remains comparable to \(r\). Ricci-flat elliptic curvature estimates on the lifted ball, using \(|\mathrm{Rm}|=O(r^{-10/3})\), give

\[
|\nabla^j\mathrm{Rm}|=O(r^{-10/3-j})
\quad(j\geq0).
\]

Thus Chen–Li's HOAF condition holds with \(K(r)=O(r^{-4/3})\); it is not an extra metric assumption.

Let \(\bar g\) be their torus-invariant metric and put \(e=g-\bar g\). Theorem 5.17(ii),(v), with covariant derivatives for the original metric \(g\), gives

\[
|e|=O(r^{-7/3}),\qquad
|\nabla e|=O(r^{-10/3}),\qquad
|\nabla^2e|=O(r^{-13/3}).
\]

The invariant metric has an orthogonal principal connection \(\theta=(\theta^1,\theta^2)\), normalized by \(\theta^a(V_b)=\delta^a_b\) for the fundamental vertical fields. The estimates for these fields in Proposition 5.18, combined with the invariant metric estimates, give connection curvature

\[
\mathcal R=d\theta,\qquad
|\partial^j\mathcal R|=O(r^{-7/3-j})
\]

in the ALE base chart. Here and below the base radius is uniformly comparable to the distance \(r\). The fiber Gram matrix converges to a positive-definite constant matrix \(Q_\infty\), with

\[
\partial^j(Q-Q_\infty)=O(r^{-4/3-j}).
\]

Appendix Theorem A.1 supplies equivariant ALE coordinates for the base metric \(b\). We only need the permitted rate

\[
\partial^j(b-\delta)=O(r^{-1-j}).
\]

## Flat connection from infinity

On the base cover \(\mathbb R^4\setminus B_0\), define the vector-valued one-form

\[
\mathcal A_j(x)=-\int_1^\infty t\,x^i\mathcal R_{ij}(tx)\,dt.
\]

The integral and its derivatives converge because \(\mathcal R=O(r^{-7/3})\). The radial homotopy identity, with the term at infinity vanishing, gives

\[
d\mathcal A=\mathcal R,
\qquad
\partial^j\mathcal A=O(r^{-4/3-j}).
\]

Indeed, the coefficients of the pulled-back two-form under \(x\mapsto tx\) are \(O(t^{2-7/3})\to0\). The construction commutes with the linear \(\mathcal G\)-action, so \(\mathcal A\) descends to the ALE base. Therefore

\[
\beta=\theta-\pi^*\mathcal A,
\qquad d\beta=0
\]

is a globally defined flat principal connection on the end. It is bounded and asymptotically vertical.

Pull the bundle back to the simply connected base cover. A flat connection gives a global product trivialization

\[
\widehat{\mathcal E}
=(\mathbb R^4\setminus B_0)\times(\mathbb R^2/\Lambda_{\mathcal F}),
\qquad \beta=dy.
\]

The finite base deck group preserves \(\beta\) and has trivial linear fiber part, so its action in this gauge is

\[
\gamma(x,y)=(\gamma x,y+t_\gamma),
\]

where \(t_\gamma\) is a constant torus translation. Chosen lifts of these translations to \(\mathbb R^2\) need not form a finite group; the scaling argument only needs each fixed translation divided by the scaling radius to tend to zero.

## Coordinate convergence needed for harmonic functions

In the preceding flat gauge, unwrap the torus to \(\mathbb R^2_y\). The metric is

\[
g=b_{ij}(x)\,dx^i dx^j
 +Q_{ab}(x)(dy^a+\mathcal A^a)(dy^b+\mathcal A^b)
 +e(x,y).
\]

Only two derivatives of this expression are required. Corollary 5.8(ii),(iii) controls the Christoffel symbols and their first derivatives in the local unwrapped product coordinates. Together with the preceding covariant estimates, it gives coordinate control of \(e\). Passing to the global ALE/flat-connection gauge preserves the following conservative bound:

\[
|\partial^j e|=O(r^{-7/3}),\qquad 0\leq j\leq2,
\]

where the derivatives can be in either base or fiber directions. To see the required coordinate-change control, use the ALE bounds for \(b\), the derivative bounds for the vertical fields and \(Q\), and the displayed bounds for \(\mathcal A\): the corresponding frames and the coordinate changes through order three are uniformly bounded on fixed-size lifted charts. The tensor-to-coordinate derivative conversion therefore preserves this weaker estimate. No claim about arbitrary mixed derivative orders is necessary.

Define

\[
D_R(x,z)=(Rx,Rz),\qquad g_R=R^{-2}D_R^*g.
\]

On every compact subset of \((\mathbb R^4\setminus\{0\})\times\mathbb R^2\), the base, connection, and fiber estimates imply convergence of their metric terms to

\[
g_0=dx^2+Q_\infty\,dz^2.
\]

For the error, a derivative of total order \(j\leq2\) after scaling is bounded by

\[
R^j O(R^{-7/3})=O(R^{j-7/3})\longrightarrow0.
\]

Consequently \(g_R\to g_0\) in \(C^2_{\mathrm{loc}}\). This finite-order convergence is enough for the interior harmonic estimates used next. In particular, simultaneous scaling of the unwrapped fiber causes no derivative gap.

## Vertical asymptote of the period form

Choose a constant complex row vector \(a\) so that \(a\cdot\beta\) and \(\alpha\) have the same fiber periods. The closed form \(\alpha-a\cdot\beta\) has zero periods on all end loops: every class in the end fundamental group has a positive power in the fiber subgroup, since the base fundamental group is finite. Hence

\[
\alpha-a\cdot\beta=df
\]

for a single-valued complex function \(f\) on the original end. Since both forms are bounded,

\[
|df|\leq C,\qquad |f(x,y)|\leq C(1+|x|).
\]

The growth bound follows by integrating from a fixed compact set along end paths of length \(O(1+|x|)\), which exist in the uniformly comparable product geometry.

On the unwrapped torus, let \(u=f+a\cdot y\). Then \(du=\alpha\), so \(u\) is exactly harmonic. Define

\[
F_R(x,z)=R^{-1}f(Rx,Rz),\qquad
U_R=F_R+a\cdot z.
\]

Thus

\[
\Delta_{g_R}U_R=0,\qquad
|dU_R|_{g_R}\leq C,
\qquad
|F_R(x,z)|\leq C(|x|+R^{-1}).
\]

On compact subsets away from \(x=0\), the established metric convergence and ordinary interior elliptic estimates give \(C^1_{\mathrm{loc}}\) subsequential convergence of \(U_R\). Let \(F_\infty=U_\infty-a\cdot z\). The fiber periods of \(F_R\) are \(\Lambda_{\mathcal F}/R\); their shrinking mesh and the uniform gradient bound imply that \(F_\infty\) is independent of \(z\). The finite group action becomes

\[
(x,z)\longmapsto(\gamma x,z+t_\gamma/R),
\]

so \(F_\infty\) is \(\mathcal G\)-invariant. It satisfies

\[
\Delta_{\mathbb R^4}F_\infty=0\quad(x\neq0),
\qquad
|F_\infty(x)|\leq C|x|.
\]

The origin is a removable singularity, with value zero. An entire harmonic function of at most linear growth is affine; this follows, for example, by applying the interior second-derivative estimate on arbitrarily large balls. The value at zero removes the constant term. Since \(\mathcal G\) has no nonzero invariant covector, its linear term vanishes as well. Therefore every such limit is zero.

This yields uniform decay of \(df\). Otherwise take \(p_j\) with \(r_j\to\infty\) and \(|df(p_j)|\geq\varepsilon>0\), scale by \(R_j=|x(p_j)|\), and choose bounded fiber representatives. The rescaled points lie in a fixed compact annulus, where the preceding \(C^1\) subsequential convergence gives \(|df(p_j)|\to0\), a contradiction. Hence

\[
\boxed{\alpha=a\cdot\beta+o(1)\quad\text{uniformly on the end}.}
\]

This proves verticality as well as a constant norm limit. A norm limit alone would not suffice for the area argument below. The real and imaginary parts of \(a\) are independent because the fiber period map has rank two.

## Exact calibrated area identity

Use the norm convention

\[
q=|\operatorname{Re}\alpha|_g^2
=\tfrac12|\alpha|_{g,\mathbb C}^2,
\qquad
\Psi=\frac{i}{2}\alpha\wedge\overline\alpha.
\]

For a unit tangent vector \(v\) to any complex curve, with complex orientation \((v,Jv)\),

\[
\Psi(v,Jv)=|\alpha(v)|^2\leq q,
\qquad \omega(v,Jv)=1.
\]

Thus \(\Psi|_C\leq q\,\omega|_C\) for every complex curve. The vertical asymptote gives a uniform limit \(q\to c>0\).

Fix a sufficiently far elliptic slice and set

\[
A=\int_{E_y}\omega>0,\qquad
B=\int_{E_y}\Psi>0.
\]

These numbers do not depend on the slice. The second is determined by its fixed lattice periods. Because \(H_2(\mathcal E;\mathbb R)=\mathbb R[E_y]\), a TALE fiber has

\[
[\mathcal F]=k[E_y].
\]

Here \(k\neq0\): the two fiber periods of \(\alpha\) are real-linearly independent, so the integral of \(\Psi\) on the torus is the nonzero oriented area of their period parallelogram. Therefore closedness of \(\omega\) and \(\Psi\) gives exact equalities

\[
\int_{\mathcal F}\omega=kA,
\qquad
\int_{\mathcal F}\Psi=kB.
\]

Take the fibers to infinity. Their metrics converge to \(Q_\infty\), and \(\alpha\) converges to the constant vertical form \(a\cdot dy\). The limiting vertical plane is complex. Indeed, the kernel of this nonzero complex-linear covector is its horizontal four-plane, because its real and imaginary vertical coefficients are independent; that kernel is \(J\)-invariant, and its orthogonal vertical complement is therefore \(J\)-invariant. This reasoning applies in every convergent local frame, using \(\nabla J=0\).

On that limiting complex line, \(\Psi_\infty=c\,\omega_\infty\). The convergence is uniform along the bounded-size fibers. It follows that

\[
kB=\lim\int_{\mathcal F}\Psi
=c\lim\int_{\mathcal F}\omega
=ckA.
\]

Canceling \(k\neq0\) gives the essential exact identity

\[
\boxed{B=cA.}
\]

This equality uses end homology and the vertical asymptote. Fixed area and fixed periods alone would only give an inequality and would not complete the proof.

## Maximum principle and contradiction

Ricci-flatness and the Bochner formula make \(q\) subharmonic, with its Laplacian a nonnegative constant multiple of \(|\nabla\alpha|^2\). Since \(M\) has one end and \(q\to c\) uniformly there, the maximum principle gives \(q\leq c\) everywhere: a value larger than \(c\) would force an interior global maximum in a compact set.

On a fixed compact elliptic slice,

\[
B=\int_{E_y}\Psi
\leq\int_{E_y}q\,\omega
\leq cA
=B.
\]

Equality forces \(q=c\) on this slice. The strong maximum principle now makes \(q\) constant on connected \(M\), and Bochner gives

\[
\nabla\alpha=0.
\]

Its nonzero real part lifts to a nonzero parallel real one-form on the complete simply connected universal cover. The resulting Euclidean de Rham factor supplies a line. This contradicts the retained no-line theorem for the nontrivial additive suspension with finite curvature energy, proving the stated nonexistence result.

## Scope and author check

The four-note chain now establishes the metric exclusion under the stated quartic-growth and finite-energy hypotheses. The main research problem is not thereby declared solved. The new arguments remain subject to independent review, as does their assembly with the retained theorem.

The author checks for this step cover the exact Chen–Li hypotheses and finite-order estimates, the vanishing of linear fiber monodromy, the radial connection construction, the exactly harmonic scaled primitive, and the equality \(B=cA\). Local links and Markdown formatting were checked. No independent re-audit of the retained no-line proof or broad harmonic-form existence theorem was used.
