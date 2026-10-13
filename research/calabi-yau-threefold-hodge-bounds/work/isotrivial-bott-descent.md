# Bott connection on the pencil base

## Result

In the smooth relatively minimal rational setting of [Boundary cost for isotrivial fiber holonomy](isotrivial-holonomy-boundary.md), the linear Bott connection has a global restriction that is stronger than finite monodromy. After choosing the canonical rational frame of \(N_{A/X}\simeq K_A\simeq\mathcal O_A(-C_s)\), its connection form is the pullback of a rational one-form on the pencil base.

Write the cofactor divisor as

\[
G=C_s+\sum_{i=1}^{\ell} b_iF_i,
\qquad b_i\ge1,
\qquad b=\sum_i b_i,
\tag{1}
\]

where \(F_i=f^{-1}(t_i)\) are scheme-theoretic fibers, and \(f^{-1}(t_s)=rC_s\). If the linear holonomy on a general elliptic fiber is trivial, then there is a unique rational one-form \(\beta\) on \(\mathbf P^1\) satisfying

\[
\nabla\sigma=\sigma\otimes f^*\beta,
\qquad
\operatorname{div}(\sigma)=-C_s.
\tag{2}
\]

Its poles are supported at \(t_s,t_1,\ldots,t_\ell\), with

\[
\operatorname{Res}_{t_s}\beta=-\frac1r,
\qquad
\operatorname{ord}_{t_s}(\beta)_\infty=1,
\qquad
\operatorname{ord}_{t_i}(\beta)_\infty\le b_i.
\tag{3}
\]

Consequently the irregular part of this rank-one connection is the differential of a rational function on the base with polar degree at most \(b-\ell\). In particular, when \(b=2\) and nontrivial order-two fiber holonomy survives, the two \(I_0^*\) fibers each occur once in (1), and the Bott connection is logarithmic everywhere on \(A\).

This is a new deduction within the exploration, pending independent review. It concerns the connection on the embedded surface normal bundle, rather than a transverse projective structure on an ambient neighborhood.

## Hypothesis and convention

Let \(A\) be a smooth invariant divisor in a smooth projective threefold \(X\) with \(K_X\simeq\mathcal O_X\). Assume that \(A\) is a relatively minimal rational genus-one surface, \(f:A\to\mathbf P^1\) has connected fibers, \(K_A\sim-C_s\), and the distinguished fiber is \(rC_s\), with \(C_s\) a smooth everywhere-Kupka strong saddle-node curve. Assume (1), with the \(t_i\) distinct and different from \(t_s\), and assume trivial linear foliation holonomy on every smooth fiber outside this boundary. The last condition holds in the surviving order-two branch considered in [the holonomy reduction](order-two-riccati-holonomy.md).

On the regular part of \(A\), the foliation normal and the surface normal are naturally identified. The linear Bott connection extends meromorphically to

\[
N:=N_{A/X}\simeq K_A\simeq\mathcal O_A(-C_s).
\tag{4}
\]

We use the convention \(\nabla e=e\otimes\eta_e\); its parallel transport in the frame \(e\) is multiplication by \(\exp(-\int\eta_e)\). For a local equation \(u=0\) of \(A\), write a holomorphic defining form of the foliation as

\[
\omega=a\,du+u\theta.
\tag{5}
\]

The coefficient \(a|_A\) defines \(G\). In the normal frame dual to \(du\), the connection form is

\[
\eta_e=\left.\frac{\theta}{a}\right|_A.
\tag{6}
\]

Indeed, the linearized leaf equation is \(du/u=-\theta/a\). Integrability gives \(d_A(\theta/a)=0\), and changing a normal frame transforms (6) by the usual logarithmic differential. This proves the meromorphic connection assertion directly and fixes the signs used below. The invariant-hypersurface construction and its relation with the cofactor are discussed in [Pereira, *Closed meromorphic 1-forms*, §3.4, Proposition 3.8 and the discussion before Theorem 3.9](https://arxiv.org/html/2206.09745#S3.SS4).

In particular, along a component \(Z\subset G\), a holomorphic normal frame satisfies

\[
\operatorname{ord}_Z(\eta_e)_\infty
\le \operatorname{coeff}_Z G.
\tag{7}
\]

No logarithmic-pole hypothesis is used in (7).

## Descent

Choose a rational section \(\sigma\) of \(N\) with divisor \(-C_s\), using (4). It is unique up to a nonzero constant. The equation

\[
\nabla\sigma=\sigma\otimes\eta
\tag{8}
\]

defines a rational closed one-form \(\eta\) on \(A\), with poles contained in \(C_s+\operatorname{Supp}G\). Rationality follows either from the algebraic local construction (5)–(6), or from meromorphicity on the projective surface.

Let \(F\) be a smooth fiber away from the boundary. The frame \(\sigma|_F\) is nowhere vanishing, and \(\eta|_F\) is holomorphic. Trivial linear holonomy says

\[
\int_\gamma\eta\in2\pi i\mathbf Z
\qquad(\gamma\in\pi_1(F)).
\tag{9}
\]

Thus \(\exp(\int\eta|_F)\) is a well-defined nowhere vanishing holomorphic function on the compact connected elliptic curve \(F\). It is constant, so

\[
\eta|_F=0.
\tag{10}
\]

The same argument would work for finite linear fiber holonomy after raising the exponential to a fixed positive power.

Equation (10) implies \(\eta\wedge df=0\) as rational forms. Locally over a smooth parameter disk, write \(\eta=h(t,z)\,dt\). Since \(d\eta=0\), the coefficient \(h\) is constant along every fiber. Connectedness of the fibers, or equivalently the equality between the algebraic closure of \(\mathbf C(\mathbf P^1)\) in \(\mathbf C(A)\) and \(\mathbf C(\mathbf P^1)\), gives

\[
\eta=f^*\beta
\tag{11}
\]

for a unique rational one-form \(\beta\) on the base. This establishes (2). In particular, the argument uses full compact fibers; finite holonomy on a punctured fiber would not give (10).

## Pole order

Fix \(t_i\ne t_s\), and let \(Z\) be a component of \(F_i\) with fiber multiplicity \(m\). Near a general point of \(Z\), choose a local coordinate \(x\) such that

\[
f-t_i=x^m.
\tag{12}
\]

The rational frame \(\sigma\) is holomorphic and nonzero there. If \(\beta\) has a pole of order \(p\ge1\) at \(t_i\), then

\[
\operatorname{ord}_Z(f^*\beta)_\infty
=m(p-1)+1.
\tag{13}
\]

On the other hand, (1) gives \(\operatorname{coeff}_Z G=b_i m\). Combining (7) and (13),

\[
m(p-1)+1\le b_i m
\quad\Longrightarrow\quad
p\le b_i.
\tag{14}
\]

The final inequality uses integrality of \(p\). Notice that the multiplicity-two central component of an \(I_0^*\) fiber does not allow an extra base pole order.

Along \(C_s\), the Bott connection in a holomorphic normal frame is holomorphic. In a Kupka product chart, the strong separatrix is the nonzero-eigenvalue axis of the transverse saddle-node; its transverse linear variational coefficient divided by the strong-axis vector-field coefficient is holomorphic at the origin. This also follows directly from the vanishing transverse eigenvalue. Therefore the only pole introduced by the frame \(\sigma\), whose divisor is \(-C_s\), is

\[
\eta=-\frac{dx}{x}+\text{a holomorphic one-form}
\tag{15}
\]

for a local equation \(x=0\) of \(C_s\). Since \(f-t_s=x^r\) after absorbing a unit, (11) and (15) give precisely the first two assertions of (3). The residue theorem on \(\mathbf P^1\) then gives

\[
\sum_{i=1}^{\ell}\operatorname{Res}_{t_i}\beta=\frac1r.
\tag{16}
\]

These signs refer to the connection convention preceding (5).

## Irregular part

Partial fractions on \(\mathbf P^1\) write

\[
\beta=\beta_{\log}+dR,
\tag{17}
\]

where \(\beta_{\log}\) is logarithmic, has the same residues as \(\beta\), and is supported at \(t_s,t_1,\ldots,t_\ell\). The rational function \(R\), unique up to a constant, has no pole at \(t_s\) and satisfies

\[
(R)_\infty\le\sum_{i=1}^{\ell}(b_i-1)t_i,
\qquad
\deg(R)_\infty\le b-\ell.
\tag{18}
\]

Thus the irregular part is pulled back from the base, and every distinct cofactor fiber uses one unit of the available pole-order budget before any irregular term can occur. If all \(b_i=1\), then \(R\) is constant and the connection is logarithmic on \(A\). The order-two boundary theorem forces \(\ell\ge2\) when full fiber holonomy is nontrivial; hence \(b=2\) is such a logarithmic case.

## Transverse singularity restriction

A convergent weak separatrix of a saddle-node of multiplicity \(q+1\ge2\) has an irregular linear Bott connection. In formal transverse coordinates,

\[
v=x(1+\alpha y^q)\frac{\partial}{\partial x}
+y^{q+1}\frac{\partial}{\partial y},
\qquad A=(x=0),
\tag{19}
\]

the normal connection on \(A\) is

\[
-\left(\frac1{y^{q+1}}+\frac\alpha y\right)dy.
\tag{20}
\]

Its pole order \(q+1\) is unchanged by a holomorphic change of normal frame. It equals the cofactor order along the weak branch. Consequently, a logarithmic connection as above excludes a generic transverse weak saddle-node along every boundary component.

There is a stronger multiplicity restriction even when \(b>2\). Suppose a generic transverse slice along a component \(Z\subset F_i\) gives an isolated saddle-node, with the smooth branch \(A\cap\text{slice}\) its weak separatrix and without an additional divisorial factor in the restricted defining form. Then (19)–(20), (1), and (13) require

\[
q+1=b_i m=m(p-1)+1.
\tag{21}
\]

This forces \(m=1\), and then \(p=b_i=q+1\ge2\). Therefore a multiplicity-two central component of an \(I_0^*\) fiber cannot have this generic reduced weak-saddle-node transverse type. For a reduced isolated planar singularity, the other possibilities with a smooth invariant branch have cofactor order one; hence a generic isolated planar restriction at this central component must be nonreduced. The qualification about the restricted form matters: a special slice tangent to an additional leaf can acquire a divisorial factor and cannot be used to read the ambient cofactor order.

## Scope

The descent and pole bound are global statements on the embedded compact surface. They do not turn its nonlinear virtually cyclic holonomy into an analytic flow. They also do not extend a specified transverse projective structure through a nonreduced or dicritical boundary singularity: even finite meridian holonomy and a logarithmic Bott connection leave that problem open. The distinction is important here because the central \(I_0^*\) components are not covered by a generic reduced-transverse-type assumption.

The proof uses the global smoothness of \(A\), the canonical relation \(K_A\sim-C_s\), the complete-fiber cofactor formula (1), and finite linear holonomy on complete general fibers. A normalization conductor or an arbitrary resolution changes these inputs. No extension to those settings, rational transverse structure on all of \(X\), normal-bundle effectivity, or Hodge bound is asserted.
