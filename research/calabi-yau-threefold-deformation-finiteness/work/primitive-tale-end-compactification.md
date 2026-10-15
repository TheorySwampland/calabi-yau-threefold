# An analytic divisor compactification of the product-covered TALE end

Date: 2026-10-16. Batch 33 author argument, awaiting independent review. The final section assembles the separate analytic-shadowing argument to obtain a holomorphic elliptic end fibration.

## Result and scope

The actual integrable complex structure on a product-covered end admits an analytic compactification by the model divisor, provided its horizontal-to-vertical block decays faster than \(r^{-1}\). The local input is Proposition 6.1 of Chi Li, *On sharp rates and analytic compactifications of asymptotically conical Kähler metrics*, Duke Mathematical Journal **169** (2020), 1397–1483, [DOI](https://doi.org/10.1215/00127094-2019-0073), [author PDF](https://sites.math.rutgers.edu/~cl1412/papers/rates.pdf), [arXiv HTML, Section 6](https://arxiv.org/html/1405.2433#S6).

This uses the local proposition, not Li's global theorem for an ample divisor. The divisor here has a normal bundle that is positive along its projective-line factor and trivial along its elliptic factor, so the global ample-divisor theorem should not be invoked.

More precisely, the end is a differentiable product

\[
U_R=(\mathbb C^2\setminus\overline B_R)\times E,
\qquad J_0=J_{\mathbb C^2}\oplus J_E,
\]

where \(E\) is a fixed elliptic curve. Write \(H=T\mathbb C^2\), \(V=TE\), and \(\Phi=J-J_0\). The first subscript of a block below denotes its output and the second its input. Suppose that \(J\) is integrable and, through at least seven derivatives,

\[
\left|\partial_x^a\partial_y^b\Phi_{AB}\right|
\le C_{a,b}r^{-\tau_{AB}-|a|},
\qquad |a|+|b|\le7,
\qquad A,B\in\{H,V\}.
\tag{1}
\]

Here \(x\) denotes Euclidean base coordinates, \(y\) denotes flat local coordinates on \(E\), and the tensor components are measured in the product frame. It suffices that

\[
\gamma_*:=\min\{\tau_{HH},\ \tau_{VH}-1,\ \tau_{HV}+1,\ \tau_{VV}\}>0.
\tag{2}
\]

Then, after increasing \(R\), one can attach a smooth complex divisor

\[
D\simeq\mathbb P^1\times E,
\qquad N_{D/\overline U}\simeq\operatorname{pr}_{\mathbb P^1}^{*}\mathcal O_{\mathbb P^1}(1).
\tag{3}
\]

This is a statement about the actual \(J\), with a convergent local holomorphic atlas. The local compactification by itself does not give a holomorphic elliptic fibration on \(U_R\); the final section combines it with a separate argument that does. No assertion is made that a finite cover of the end extends across the compact core.

The block rates established in [the metric-to-complex-structure calculation](primitive-tale-complex-block-decay.md) are

\[
\tau_{HH}=1,
\qquad \tau_{VH}=\tau_{HV}=\tau_{VV}=\frac43.
\tag{4}
\]

They give \(\gamma_*=1/3\). Thus the horizontal rate \(r^{-1}\) is compatible with this compactification; the decisive strict improvement is in the horizontal-to-vertical block. Subject to the geometric input recorded in that calculation, these are estimates for the actual parallel complex structure.

## Conversion to the local weighted hypotheses

Compactify the model base to \(\mathbb P^2\). Near one chart of its line at infinity, use

\[
s=z_1^{-1},\qquad t=z_2/z_1,
\]

and a local coordinate \(w\) on \(E\). On a relatively compact \(t\)-chart, \(r\asymp|s|^{-1}\). The divisor is \(\{s=0\}\), with tangential variables \((t,w)\).

The base coordinate transformations have the orders

\[
ds=O(r^{-2})\,dz,
\qquad dt=O(r^{-1})\,dz,
\qquad
\partial_s=O(r^2)\,\partial_z,
\qquad
\partial_t=O(r)\,\partial_z.
\tag{5}
\]

Consequently, the component bounds for the transformed tensor, with rows denoting outputs and columns denoting inputs, are

\[
\begin{array}{c|ccc}
 &s&t&w\\\hline
s& O(|s|^{\tau_{HH}})&O(|s|^{\tau_{HH}+1})&O(|s|^{\tau_{HV}+2})\\
t& O(|s|^{\tau_{HH}-1})&O(|s|^{\tau_{HH}})&O(|s|^{\tau_{HV}+1})\\
w& O(|s|^{\tau_{VH}-2})&O(|s|^{\tau_{VH}-1})&O(|s|^{\tau_{VV}})
\end{array}.
\tag{6}
\]

The same table applies to components with conjugate indices. From (1), each \(s\) or \(\bar s\) derivative lowers the displayed exponent by one, while \(t,\bar t,w,\bar w\) derivatives do not lower it. For example, a \(t\)-derivative contributes \(O(r)\) times one base derivative, whose \(r^{-1}\) improvement cancels that factor. Derivatives of the coordinate-change factors obey the same rule.

Choose a nonintegral \(0<\gamma<\gamma_*\). Write \(v=s\) for the normal variable and \(h=(t,w)\) for the tangential variables. Table (6) implies

\[
\begin{aligned}
\partial_v^{j_1}\partial_h^{j_2}\Phi^{h}_{v}
 &=O(|s|^{\gamma-1-j_1}),
&\quad
\partial_v^{j_1}\partial_h^{j_2}\Phi^{v}_{h}
 &=O(|s|^{\gamma+1-j_1}),\\
\partial_v^{j_1}\partial_h^{j_2}\Phi^{v}_{v}
 &=O(|s|^{\gamma-j_1}),
&
\partial_v^{j_1}\partial_h^{j_2}\Phi^{h}_{h}
 &=O(|s|^{\gamma-j_1}),
\end{aligned}
\tag{7}
\]

for \(j_1+j_2\le7\). These are precisely the component hypotheses of Li's local Proposition 6.1 in complex dimension three. Notice that \(\Phi^w_s\) itself may diverge in the compactifying differentiable coordinates; the weighted theorem permits that component.

## Holomorphic charts and gluing

The local proposition produces holomorphic coordinates for \(J\) on sufficiently small punctured product charts. We use only the following weakened consequence of its weighted coordinate estimates: for \(0<\nu<\gamma\), the new normal coordinate \(\sigma\) and tangential coordinates \(q=(q^1,q^2)\) satisfy

\[
\sigma=s+O(|s|^{1+\nu}),
\qquad q=(t,w)+O(|s|^\nu),
\tag{8}
\]

with the corresponding weighted derivative bounds. Equivalently the inverse coordinate maps have these estimates in \((\sigma,q)\). The charts extend homeomorphically over \(\sigma=0\), and their restriction there is \((t,w)\). Only these fractional bounds are needed below.

Take finitely many smaller charts covering the model divisor. On a chart overlap, the original model transitions have the form

\[
s_j=a_{ji}(t_i)s_i,
\qquad t_j=\varphi_{ji}(t_i),
\qquad w_j=w_i+c_{ji},
\tag{9}
\]

after choosing flat local elliptic coordinates. The new coordinate transitions are holomorphic away from the divisor and bounded near it by (8). The removable-singularity theorem extends their components across the divisor. The inverse transitions extend in the same way, so their compositions are the identity by the identity theorem. This gives a genuine complex atlas on the attached neighborhood.

Its divisor transitions are exactly

\[
(t_i,w_i)\longmapsto(\varphi_{ji}(t_i),w_i+c_{ji}),
\]

and hence identify the divisor with \(\mathbb P^1\times E\). Moreover (8)–(9) give

\[
\lim_{s_i\to0}\frac{\sigma_j}{\sigma_i}=a_{ji}(t_i).
\tag{10}
\]

These are the normal transition functions of the line at infinity in \(\mathbb P^2\), pulled back to \(D\). This proves (3). The argument requires neither ampleness of \(N_D\) on all of \(D\) nor an undeformed ALE complex surface transverse to \(E\).

## The holomorphic volume form has a pole of order three

Suppose additionally that \(g\) is uniformly equivalent to the product metric on \(U_R\), and that the given nowhere-zero \(J\)-holomorphic volume form \(\Omega\) has \(g\)-norm bounded above and below by positive constants. The latter holds for a parallel volume form with fixed normalization. Then \(\Omega\) extends meromorphically across the attached divisor and

\[
\operatorname{div}(\Omega)=-3D
\tag{11}
\]

on this neighborhood.

Indeed, \(dz_1\wedge dz_2\wedge dw=-s^{-3}ds\wedge dt\wedge dw\), so the product Riemannian volume density in the old compactifying coordinates is comparable to \(|s|^{-6}\). The inverse coordinate estimates in (8) have real Jacobian block orders

\[
D( s,t,w)/D(\sigma,q)
=
\begin{pmatrix}
I+O(|\sigma|^\nu)&O(|\sigma|^{1+\nu})\\
O(|\sigma|^{\nu-1})&I+O(|\sigma|^\nu)
\end{pmatrix}.
\tag{12}
\]

The product of the off-diagonal blocks is \(O(|\sigma|^{2\nu})\); the Schur-complement determinant is therefore \(1+o(1)\), even when the lower left block is unbounded. Also \(|s|\asymp|\sigma|\). It follows that the \(g\)-volume density in the holomorphic coordinates is comparable to \(|\sigma|^{-6}\).

Writing \(\Omega=f(\sigma,q)d\sigma\wedge dq^1\wedge dq^2\), the norm assumption now gives

\[
c|\sigma|^{-3}\le |f(\sigma,q)|\le C|\sigma|^{-3}.
\]

Thus \(\sigma^3f\) extends holomorphically and remains nonzero at \(\sigma=0\), proving (11). In particular \(K_{\overline U}\simeq\mathcal O_{\overline U}(-3D)\) on the attached neighborhood.

## From the compactification to an actual elliptic fibration

The additional ingredients are [the nonlinear graph obstruction system](primitive-tale-end-obstruction-system.md) and [analytic torus shadowing](primitive-tale-analytic-torus-shadowing.md). Their combination gives the following conclusion for the full TALE geometric input retained above, when the limiting vertical plane is complex:

\[
q:\mathcal U\longrightarrow S
\tag{13}
\]

is a proper holomorphic submersion from a neighborhood of \(D\) in the covered compactification to a smooth complex surface neighborhood of a curve \(C\simeq\mathbb P^1\). Its fibers are elliptic curves, \(q^{-1}(C)=D\), and \(q|_D:D\to C\) is the projection to the projective-line factor. In particular, restricting (13) to \(\mathcal U\setminus D\) gives an actual holomorphic fibration on a sufficiently far covered end.

The bridge is essential: positivity of the normal line bundle along \(\mathbb P^1\) alone does not imply that the elliptic ruling extends. The graphwise construction instead produces approximate embedded tori whose normal Cauchy–Riemann defect decays to every polynomial order. In the compactifying charts the derivatives needed for any fixed Hölder norm grow at most polynomially, so this defect remains flat in the parameter \(s\), while the normal distance of the tori from \(D\) is bounded below by \(c|s|\).

A real-analytic normal-graph operator, finite-dimensional Lyapunov–Schmidt reduction, and the Łojasiewicz distance inequality then produce exact complex curves within an arbitrarily high power of \(|s|\) of those approximate tori. Thus curves outside \(D\) approach every elliptic curve \(E_p=\{p\}\times E\) in \(D\). The normal sequence

\[
0\longrightarrow\mathcal O_E\longrightarrow N_{E_p/\overline U}
\longrightarrow\mathcal O_E\longrightarrow0
\tag{14}
\]

gives \(h^0(N_{E_p/\overline U})\le2\). The existing projective-line family, together with these outside curves approaching all its points, forces the local Douady space to have complex dimension two along that family. Equality with the tangent-space bound makes it smooth there. It also forces the extension (14) to split, so evaluation of normal sections is an isomorphism at every point of \(E_p\). The universal-family evaluation map is therefore locally biholomorphic along \(D\). Compactness of \(D\), followed by shrinking the surface neighborhood, makes evaluation an isomorphism on neighborhoods and gives (13). The shadowing note records the complete argument and its primary analytic sources.

The base normal line bundle is determined as well. Since \(q\) is a submersion and \(D=q^{-1}(C)\),

\[
q|_D^*N_{C/S}=N_{D/\overline U}
=\operatorname{pr}_{\mathbb P^1}^{*}\mathcal O(1),
\qquad N_{C/S}\simeq\mathcal O_{\mathbb P^1}(1).
\tag{15}
\]

This identifies the topology and the normal bundle of the complex surface end without asserting that its complex structure is the undeformed affine plane.

## Descent through the finite TALE group

The flat-connection gauge in [the period-rigidity note](primitive-tale-period-rigidity.md), in its section on finite end monodromy, records the actual finite deck action as

\[
\gamma(z,w)=(B_\gamma z,\chi_\gamma w+t_\gamma).
\tag{16}
\]

Here \(B_\gamma\) is the linear ALE base action, while the fiber action is affine with constant translation. The limiting-complex-structure argument in [the complex-end note](primitive-tale-complex-end.md) makes \(B_\gamma\) complex linear and the affine fiber map holomorphic. Thus (16) extends continuously to the model divisor by

\[
([z],w)\longmapsto([B_\gamma z],\chi_\gamma w+t_\gamma).
\tag{17}
\]

The compactifying holomorphic charts differ from the model charts by quantities tending to zero, so the actual \(J\)-biholomorphisms have the same continuous limits. Their expressions and inverse expressions in those charts are bounded. Removable singularities therefore extend them to biholomorphisms of the attached neighborhood.

The action takes \(E_p\) to \(E_{[B_\gamma p]}\), hence acts on the local Douady surface \(S\). The universal family and its evaluation map are natural under biholomorphisms. Consequently (13) is equivariant after taking an invariant smaller neighborhood. Finite quotients give a proper holomorphic map

\[
q_G:\mathcal U/G\longrightarrow S/G,
\tag{18}
\]

where \(S/G\) is a normal complex surface. Its restriction away from the attached divisor is the required actual holomorphic end quotient on the original manifold.

For the actual ALE base group, the action on \(S\setminus C\) is free after a further shrinking around \(C\). Indeed, if a nonidentity element fixes \(p\in C=\mathbb P^1\), then the corresponding line in \(\mathbb C^2\) is an eigenspace of \(B_\gamma\), with eigenvalue \(\lambda\). Freeness on \(S^3\) gives \(\lambda\ne1\). Equations (8)–(10) and (16) show that its derivative on the normal line to \(C\) is \(\lambda^{-1}\), hence is not one. A finite-order holomorphic action is linearizable at a fixed point, by averaging local coordinates. If \(B_\gamma\) is scalar, the local fixed set is precisely \(C\); otherwise its projective fixed points are isolated and the local fixed set is the corresponding point of \(C\). Thus no fixed points lie outside \(C\) sufficiently near \(C\). Compactness and finiteness make this neighborhood uniform for all elements.

It follows that the downstairs end base is smooth and (18) restricts to a proper holomorphic submersion with smooth elliptic fibers on a sufficiently far original end. Topologically its base retracts to the spherical space form \(S^3/G\), so its second real cohomology vanishes. This uses the punctured disk-bundle neighborhood of \(C\), whose normal bundle is \(\mathcal O(1)\), and the finite equivariant tubular identification. Singularities of the compactified base quotient along the added curve are irrelevant to this end statement.

This constructs the holomorphic end quotient without extending the finite end cover across the compact core. The separate [global elliptic-quotient theorem](primitive-tale-global-elliptic-quotient.md) extends the map itself over that core by a compact-cycle argument when compact analytic divisors are absent. Its conclusion supplies the hypothesis of [the quotient-filling criterion](primitive-tale-holomorphic-quotient-filling.md). The earlier [Hartogs reduction](primitive-tale-hartogs-reduction.md) remains an alternative extension mechanism when suitable end holomorphic functions are available.
