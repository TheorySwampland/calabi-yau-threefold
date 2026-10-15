# Rational conic quadratic obstruction

Research date: 2026-10-16. Status: new local-to-global deformation calculation, pending independent mathematical review. This note proves the central quadratic obstruction needed by the all-component degree-seven argument. It does not obtain an all-component conclusion merely from a nonzero quadratic term.

## Setting

Let \(Y\) be a complex threefold with hypersurface singularities along a smooth compact rational curve \(C\). Assume that every point of \(C\setminus\{p\}\) is an ordinary double curve point and that the germ at the remaining point is

\[
f=xy-tz^2=0,
\qquad
C=\{x=y=z=0\},
\qquad
p=\{t=0\}.
\tag{1}
\]

Write \(\mathcal T^1=\mathcal Ext_Y^1(\Omega_Y^1,\mathcal O_Y)\). Assume its maximal finite-support subsheaf \(Q\) and its quotient satisfy

\[
Q\simeq\mathbf C_p,
\qquad
L:=\mathcal T^1/Q\simeq K_C^{\otimes2}(p)\simeq\mathcal O_{\mathbf P^1}(-3).
\tag{2}
\]

These hypotheses hold for a normal rational type-III contraction whose exceptional conic bundle has precisely one ordinary reducible fibre, equivalently \(E^3=7\), by [rational-conic-one-fibre-local-model.md](rational-conic-one-fibre-local-model.md).

Locally at \(p\),

\[
\mathcal T^1
\simeq
\mathbf C\{t,z\}/(tz,z^2),
\tag{3}
\]

with torsion generator \(z\) and free-quotient generator represented by the constant deformation of \(f\). In particular, \(\mathcal T^1\) itself need not be an \(\mathcal O_C\)-module; only \(Q\) and \(L\) in (2) are used as sheaves on \(C\).

## Result

Let \(v\) be any first-order deformation of \(Y\) whose local deformation class is a nonzero section of \(Q\). Then \(v\) does not extend to a deformation over \(\mathbf C[\varepsilon]/(\varepsilon^3)\).

More precisely, after normalizing its local torsion class to \(z\), the image of its primary obstruction in the obstruction space of the formal neighborhood of \(C\) is

\[
\boxed{
\operatorname{ob}_{C}(v)
=
\delta\!\left(\frac{e}{4t}\right)
\ne0
\quad\text{in }H^1(C,L).
}
\tag{4}
\]

Here \(e\) is the frame of \(L\) induced by the equation (1), and \(\delta\) is the connecting homomorphism for

\[
0\longrightarrow L\longrightarrow L(p)
\longrightarrow L(p)|_p\longrightarrow0.
\tag{5}
\]

A convention for the order of the two Čech patches can change the sign in (4). Rescaling the torsion generator rescales (4) quadratically. Neither affects its nonvanishing.

## Formal obstruction space

Let \(\widehat Y_C\) denote the completion along \(C\). The sheaves occurring in a locally free presentation of the cotangent complex can be completed along \(C\). Their cohomology in degree at least two vanishes: the infinitesimal neighborhoods are supported on a curve, and formal coherent cohomology is computed by their inverse system. Thus the local-to-global spectral sequence gives

\[
\operatorname{Ext}^2_Y
(\Omega_Y^1,\widehat{\mathcal O}_{Y,C})
\simeq H^1(C,\mathcal T^1)
\simeq H^1(C,L).
\tag{6}
\]

The local \(\mathcal Ext^2\)-sheaf vanishes because \(Y\) is a hypersurface, while \(H^1(Q)=0\) gives the second isomorphism. This is the same formal-neighborhood obstruction space used in [Gross, *Primitive Calabi–Yau Threefolds*, proof of Theorem 1.7, Step 1](https://arxiv.org/pdf/alg-geom/9512002#page=13).

Any global second-order extension would restrict to one on \(\widehat Y_C\). It therefore suffices to obstruct the latter. The direct overlap calculation below also establishes the necessary obstruction without choosing a global obstruction-theory splitting.

## Overlap calculation

Use a small disc \(U_0\subset C\) around \(p\), and \(U_1=C\setminus\{p\}\), together with their formal neighborhoods in \(Y\). Shrinking the disc if necessary, the model (1) is available over \(U_0\). The reduced bases \(U_0,U_1,U_0\cap U_1\) are Stein; coherent cohomology on their formal thickenings has no positive degree. Hence a first-order deformation is represented by its local hypersurface deformation classes on these patches.

The torsion section is represented near \(p\) by

\[
f+\varepsilon z,
\tag{7}
\]

and it has zero local class on \(U_1\). Thus the first-order deformation on the latter patch can be trivialized. On the overlap \(t\ne0\), the change

\[
w=z-\frac{\varepsilon}{2t}
\]

gives the exact identity

\[
xy-tz^2+\varepsilon z
=
xy-tw^2+\frac{\varepsilon^2}{4t}.
\tag{8}
\]

This explains both facts at once: the torsion deformation is trivial to first order away from \(p\), and extending its overlap identification to second order creates the free smoothing parameter \(e/(4t)\).

An arbitrary second-order correction on \(U_0\) contributes a regular local section of \(L\); an arbitrary second-order correction on \(U_1\) contributes a section of \(L|_{U_1}\). Their difference changes the overlap parameter by a Čech coboundary. Thus the obstruction class is the connecting class in (4).

## Independence from locally trivial gluing

A first-order deformation with the prescribed torsion class can also have locally trivial gluing data. This does not change the image (4).

Indeed, after the coordinate change in (8), the overlap deformation is trivial modulo \(\varepsilon^2\). Any other first-order overlap identification differs by an infinitesimal automorphism of the central hypersurface. Such an automorphism extends to second order by exponentiating its derivation. It acts trivially, modulo \(\varepsilon^3\), on a deformation parameter that already has order \(\varepsilon^2\). Consequently the coefficient \(e/(4t)\) in the free quotient is unchanged.

Equivalently, a derivation of the central hypersurface preserves the reduced singular ideal \(I_C\). In particular, its action on the local torsion representative \(z\) vanishes upon restriction to \(C\). Mixed terms involving a locally trivial direction therefore have no contribution to \(L\); their possible contribution is supported at \(p\), and \(H^1(Q)=0\). A purely locally trivial deformation has no \(H^1(\mathcal T^1)\) obstruction component. This shows that (4) depends only on the image of \(v\) in \(H^0(Q)\), not on a choice of its lift to the global tangent space.

## Nonvanishing

By (2),

\[
L(p)\simeq\mathcal O_{\mathbf P^1}(-2),
\qquad
H^0(C,L(p))=0.
\]

The connecting map

\[
\delta:H^0(C,L(p)|_p)\longrightarrow H^1(C,L)
\]

in (5) is therefore injective. The principal part \(e/(4t)\) is nonzero in its one-dimensional domain. This proves (4).

The argument works more generally whenever the local model is (1), the torsion is the line generated by \(z\), and the simple principal part in (5) has nonzero connecting class. The degree-seven hypothesis supplies this last condition through \(L=\mathcal O(-3)\).

## Use in the full deformation germ

The conclusion just proved is a second-order obstruction. By itself it does not rule out an analytic branch tangent to the locally trivial locus. For example, a quadratic term in a normal variable does not exclude a second branch once mixed terms with other base parameters are allowed.

A separate global argument can supply the missing step. Suppose that:

* the deformations obtained by blowing down deformations of a smooth resolution form a smooth embedded divisor \(S\) in a minimal ambient space for \(\operatorname{Def}(Y)\);
* the ambient dimension is \(\dim S+1\);
* the tangent dimension of \(\operatorname{Def}(Y)\) equals that ambient dimension at every nearby point of \(S\).

Choose a normal coordinate \(u\) with \(S=\{u=0\}\). Every defining equation vanishes on \(S\), and its normal derivative also vanishes throughout \(S\). Hence every equation is divisible by \(u^2\). Formula (4) shows that some equation has nonzero \(u^2\) coefficient at the origin. That equation is \(u^2\) times a unit. Consequently the defining ideal is exactly \((u^2)\), and the reduced germ is \(S\).

The persistence, tangent-dimension, and embedded-divisor hypotheses in this last argument are separate global inputs. The present note supplies the required nonzero quadratic coefficient, including its independence from locally trivial first-order gluing.

