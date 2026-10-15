# A circle-bundle obstruction to complete unwrapping

Date: 2026-10-16. Batch 35 exploration. This note gives a new obstruction to assembling local unwrapping charts into one complete smooth limit, and applies it to published complete Ricci-flat seven-manifolds. The argument awaits independent review. These examples are not compact Kähler threefolds.

## Conclusion

Bounded curvature, Ricci-flatness, simple connectivity and even \(b_2=1\) do not, in arbitrary dimension, guarantee a complete noncollapsed smooth limit obtained through local diffeomorphisms on an exhaustion. Nontrivial circle-bundle topology can obstruct precisely those maps, although every sufficiently small base chart admits an ordinary noncollapsed unwrapping.

The examples below can be normalized so that

\[
\sup_P|\operatorname{Rm}_{g_i}|=|\operatorname{Rm}_{g_i}|(p_i)=1,
\qquad \operatorname{inj}_{g_i}(p_i)\longrightarrow0.
\tag{1}
\]

They have real dimension seven. Consequently they rule out a dimension-independent extraction argument using only the listed Riemannian and topological assumptions; they do not settle extraction for the actual compact Ricci-flat Kähler six-manifolds. The latter requires an additional mechanism that rules out this obstruction or uses the compact Kähler hypotheses essentially.

## An abstract obstruction

Let \((B,h)\) be a connected complete simply connected Riemannian manifold, and let

\[
\pi:P\longrightarrow B
\]

be a principal circle bundle with nonzero real first Chern class

\[
e=c_1(P)_{\mathbf R}\ne0.
\tag{2}
\]

Let \(\theta_i\) be connections, normalized to take value one on the circle generator \(K\). Suppose \(P\) carries circle-invariant metrics

\[
g_i=\pi^*h_i+\epsilon_i^2u_i^2\theta_i^2,
\qquad \epsilon_i\longrightarrow0,
\tag{3}
\]

where the following hold:

* \(h_i\to h\) and \(u_i\to1\) smoothly on compact subsets of \(B\).
* \(h_i\ge ch\) for a fixed \(c>0\), everywhere on \(B\).
* The curvature forms \(F_i=d\theta_i\), considered as forms on \(B\), have uniformly bounded derivatives of every order on compact subsets.

Fix \(p_i\in P\) with \(\pi(p_i)\) in a fixed compact set. There cannot exist a connected complete \((\dim B+1)\)-dimensional Riemannian manifold \((Z,g,z)\), an exhaustion by open sets \(U_i\subset Z\), and local diffeomorphisms

\[
f_i:U_i\longrightarrow P,
\qquad f_i(z)=p_i,
\qquad f_i^*g_i\longrightarrow g
\quad\text{smoothly on compact subsets.}
\tag{4}
\]

No injectivity or overlap-multiplicity condition is imposed on \(f_i\). The obstruction therefore applies to the full map notion used in [the unwrapped period-transport theorem](primitive-unwrapped-period-transport.md).

### The vertical direction becomes parallel

Write \(\ell_i=\epsilon_i u_i\), and let

\[
V_i=\ell_i^{-1}K
\]

be the globally defined unit vertical field. The connection-metric formulas give, on the inverse image of each fixed compact subset of \(B\),

\[
|\nabla V_i|\le C\bigl(\ell_i|F_i|+|d\log u_i|\bigr)\longrightarrow0.
\tag{5}
\]

For example, the horizontal component of \(\nabla_XV_i\) is \(\ell_i(i_XF_i)^\sharp/2\), up to the sign convention for curvature, while \(\nabla_{V_i}V_i=-\nabla\log u_i\). Differentiating these formulas gives the corresponding convergence for higher covariant derivatives. The second fundamental tensor of

\[
\pi:(P,g_i)\longrightarrow(B,h_i)
\]

has the same two controlling terms and therefore tends to zero, with derivatives, on such compact sets.

Assume (4) for contradiction and put \(q_i=\pi\circ f_i\). The lower bound \(h_i\ge ch\) makes \(q_i\) uniformly Lipschitz on every fixed compact source region. Since the source basepoints project into a fixed compact set, images of each fixed compact region lie in a fixed bounded subset of \(B\), after adjoining paths to \(z\). Completeness of \(B\) makes this subset relatively compact. The derivative bounds just obtained and smooth convergence in (4) now give, after a diagonal subsequence,

\[
q_i\longrightarrow q:Z\longrightarrow B,
\qquad f_i^*V_i\longrightarrow V
\tag{6}
\]

smoothly on compact subsets. Here \(f_i^*V_i\) means the vector field defined using the inverse of the differential of the local diffeomorphism. The limit satisfies

\[
|V|=1,\qquad \nabla V=0,\qquad dq(V)=0,
\qquad g=q^*h+V^\flat\otimes V^\flat.
\tag{7}
\]

Moreover \(dq\) is parallel: the second fundamental tensors tend to zero. Thus \(q\) is locally a product projection, with one-dimensional parallel kernel.

### Completeness forces the entire base into the unwrapping

The universal Riemannian cover of the complete \(Z\) is complete. The parallel unit field in (7) gives a de Rham splitting

\[
\widetilde Z\cong\mathbf R\times N,
\tag{8}
\]

where \(N\) is connected and complete. The lift of \(q\) is independent of the \(\mathbf R\)-coordinate, and its restriction \(q_N:N\to B\) is a local isometry.

A local isometry from a complete connected Riemannian manifold to a connected Riemannian manifold is a covering map: geodesic lifting continues for the entire finite length of any target geodesic, and normal neighborhoods give the covering neighborhoods. Since \(B\) is simply connected, \(q_N\) is an isometry. Under this identification,

\[
\widetilde Z\cong\mathbf R\times B,
\qquad \widetilde q=\operatorname{pr}_B.
\tag{9}
\]

This is the step unavailable for a collection of unrelated local charts. Completeness makes the horizontal factor cover all of \(B\), including the compact cycles that detect \(e\).

### The required maps kill a class that the product retains

The pullback bundle \(\pi^*P\to P\) has its tautological section, so \(\pi^*e=0\). Hence every \(q_i=\pi\circ f_i\) satisfies

\[
q_i^*e=0\quad\text{on }U_i.
\tag{10}
\]

Choose a fixed closed curvature representative \(F/(2\pi)\) of \(e\). On any fixed compact two-cycle \(C\subset Z\), smooth convergence in (6) and (10) give

\[
\int_Cq^*F=\lim_i\int_Cq_i^*F=0.
\tag{11}
\]

Thus \(q^*e=0\) in ordinary real cohomology. Pulling this equality to (9) gives

\[
\operatorname{pr}_B^*e=0
\quad\text{in }H^2(\mathbf R\times B;\mathbf R),
\]

which contradicts (2), because projection onto \(B\) is a homotopy equivalence. This proves the obstruction.

The proof uses nonzero real Chern class. It makes no assertion that torsion circle bundles have the same obstruction; they can become trivial on a finite cover.

## A complete Ricci-flat application

The published input is [Foscolo–Haskins–Nordström, Theorem 1.1](https://arxiv.org/pdf/1709.04904#page=4): a circle bundle with nonzero \(c_1\) over an AC Calabi–Yau threefold \((B,\omega_0)\), satisfying \(c_1\smile[\omega_0]=0\), admits complete \(G_2\) metrics collapsing with bounded curvature. Their [Theorem 8.1](https://arxiv.org/pdf/1709.04904#page=40) and [metric formula preceding (3.8)](https://arxiv.org/pdf/1709.04904#page=18) give

\[
g_\epsilon=\sqrt{a_\epsilon}\,g_{B,\epsilon}
+\epsilon^2a_\epsilon^{-1}\theta_\epsilon^2,
\qquad
a_\epsilon\to1,\quad g_{B,\epsilon}\to h,\quad\theta_\epsilon\to\theta
\tag{12}
\]

with derivatives and weighted control at infinity. More precisely, the theorem bounds \(a_\epsilon-1\) and \(\epsilon(\theta_\epsilon-\theta)\) by \(O(\epsilon^2)\) in each fixed weighted Hölder norm. Thus it controls the normalized vertical direction, not merely the absolute size of a perturbation of a collapsing metric. Equation (5) applies with \(u_\epsilon=a_\epsilon^{-1/2}\).

Take the small resolution of \(x^2+y^2+z^3-w^3=0\) from [their Theorem 9.3](https://arxiv.org/pdf/1709.04904#page=46). Its base is simply connected, with \(H^2(B;\mathbf Z)=\mathbf Z^2\) and \(H^4(B;\mathbf R)=0\). Choose a primitive nonzero \(e\). The required cup-product condition is automatic.

The homotopy sequence of the circle bundle contains

\[
\pi_2(B)\xrightarrow{\langle e,\cdot\rangle}\mathbf Z
\longrightarrow\pi_1(P)\longrightarrow0.
\tag{13}
\]

By Hurewicz and primitivity, the first map is surjective, so \(P\) is simply connected. The real Gysin sequence gives

\[
H^2(P;\mathbf R)\cong H^2(B;\mathbf R)/\mathbf R e,
\qquad b_2(P)=1.
\tag{14}
\]

The metrics are Ricci-flat because their holonomy is \(G_2\). The obstruction proved above shows that they admit no complete seven-dimensional smooth limit of the form (4), based over a fixed compact part of \(B\).

## Curvature maximum normalization

The weighted metric estimates in (12), together with the AC base and the \(O(r^{-2})\) connection curvature, give a uniform curvature bound and uniform curvature decay outside larger and larger base compact sets. Locally unwrapping the circle makes (12) converge smoothly to \(h+dt^2\). Since \(h\) is nonflat, the global maxima

\[
Q_i=\max_P|\operatorname{Rm}_{g_{\epsilon_i}}|
\]

satisfy \(0<c\le Q_i\le C\). They are attained because curvature tends to zero at infinity. Uniform decay also keeps their projections in a fixed compact part of \(B\).

Choose maximum points \(p_i\) and replace \(g_{\epsilon_i}\) by \(Q_i g_{\epsilon_i}\). After a subsequence \(Q_i\to Q>0\); the base metric in (3) now converges to \(Qh\), and the circle parameter is still tending to zero. The obstruction is unchanged and (1) holds. Each unit ball projects into a uniformly bounded base ball and is contained in its full circle-bundle preimage. Integration along fibers gives unit-ball volume \(O(\epsilon_i)\). The curvature bound then implies the claimed injectivity-radius collapse.

Thus global curvature maximum normalization does not repair the failure of complete unwrapping in these Ricci-flat examples.

## Consequence for the primitive threefold program

The examples identify a concrete obstruction that any proposed general extraction theorem must address. Local unwrapping forgets a nonzero circle Chern class. Completeness of a putative global unwrapping recovers the entire horizontal base, while the approximating maps would force that same class to vanish.

Neither finite fundamental group nor \(b_2=1\) prevents this mechanism in general Ricci-flat geometry. The compactness and Kähler structure of the actual six-dimensional sequence may do so, but no such implication is proved here. In particular, this note does not construct a counterexample inside the target sequence, derive full TALE asymptotics, or pass the original curvature energy through an unbounded number of sheets.

The available period theorem remains useful once compatible maps on an exhaustion are obtained. This obstruction shows why existence of those maps is a substantive geometric assertion, rather than a formal consequence of taking all local universal covers.
