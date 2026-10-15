# Local deformation classes of the three-branch germ

Date: 2026-10-16. Scope: formal local algebra of the actual generic [four-parameter family](flag-coupled-union-r0-family.md) on its \(B\)-invertible chart. This note gives the full local tangent module, explicit affine smoothings, and their required companion terms. It introduces no global deformation scan or repeated family check.

Let the characteristic-zero field \(k\) contain \(\rho\ne0\), and put

\[
q=yD-\rho xW,\qquad g=yC,\qquad B=D+\rho/2.
\]

The affine chart is

\[
A=\frac{k[x,W,y,D,C,B^{-1}]}{(q,g)}.
\tag{1}
\]

Its distinguished point is \(x=W=y=D=C=0\), where \(B=\rho/2\) is a unit. All the following formal statements can be read in the completion at that point.

## The local tangent module

The pair \(q,g\) is a regular sequence: \(q\) is irreducible, and \(yC\) is nonzero in the domain obtained by quotienting by \(q\). Thus \(I/I^2\) is free of rank two. The Koszul syzygy imposes no relation on a pair of first-order corrections \((F,G)\in A^2\). Every such pair gives an abstract local first-order deformation before quotienting by changes of ambient coordinates.

Write \(e_q,e_g\) for the two correction classes. The Jacobian columns are

\[
\begin{array}{c|ccccc}
 &x&W&y&D&C\\\hline
q&-\rho W&-\rho x&D&y&0\\
g&0&0&C&0&y
\end{array}
\]

and therefore

\[
T^1_A=\frac{A e_q\oplus A e_g}
{(W e_q,\ x e_q,\ y e_q,\ D e_q+C e_g,\ y e_g)}.
\tag{2}
\]

At the distinguished point its fiber has dimension two, with basis the constant classes \(e_q,e_g\). Linear terms in \(x,W,y\) in the first equation are coordinate changes. A term \(D e_q\) equals \(-C e_g\), so it changes the relative attachment unless the second equation is changed compatibly. A linear term must therefore be evaluated in (2); its degree alone does not determine whether it changes the whole germ.

For the quadric component \(C=0\) considered intrinsically, the first-order node smoothing space is one-dimensional: its Jacobian quotient is \(k\). Linear terms in its four variables move its critical point. After a nonlinear parameter-dependent translation they can produce a constant critical value at higher order, so first-order vanishing alone does not rule out higher-order smoothing.

The original germ also has an elementary normal-crossing description away from \(D=0\). Eliminating \(y=\rho xW/D\) gives \(xWC=0\), a union of three coordinate hypersurfaces. The distinguished point is where this description ceases to apply and the first component has its quadric node.

## Coefficient perturbations, including the exact R1 source

Write \(w=1+W\) and \(L=xW+y/2\). Suppose the only change in the displayed equation is

\[
yB=p(W)L,
\tag{3}
\]

where \(p(W)\) is a unit deforming \(\rho\). The coordinate change

\[
D'=B-\frac{p(W)}2,\qquad
X'=\frac{p(W)}\rho x,\qquad
W'=W,\quad y'=y,\quad C'=C
\tag{4}
\]

takes the local ideal exactly to

\[
(y'D'-\rho X'W',\ y'C').
\tag{5}
\]

The inverse is \(x=\rho X'/p(W')\), \(B=D'+p(W')/2\). These are valid formal coordinates near the moving section because \(p(0)\) is a unit. The `B`-invertibility condition remains automatic on this completed germ. This is a formal local equivalence; it need not identify every point of the entire affine `B`-open.

For the [exact global continuation of \(R_1\)](flag-coupled-union-r1-extension.md),

\[
p(W)=\rho+\sigma r(1+W).
\tag{6}
\]

This is its actual full-family chart expression. On \(\rho+\sigma r\ne0\), the node persists and moves to

\[
x=y=C=W=0,\qquad B=(\rho+\sigma r)/2.
\tag{7}
\]

Thus this coefficient change contributes no new local deformation class, to any formal order in \(\sigma\). Its separate global integration certificate is given in the linked note.

The first-order version is also transparent. In \(A\),

\[
L=xW+y/2=yB/\rho.
\tag{8}
\]

A correction \(F=\psi L\), \(G=0\), is a multiple of \(y e_q\), hence zero in (2).

## A concrete affine smoothing

Keep \(q\) fixed and replace the second equation by

\[
yC=\epsilon.
\tag{9}
\]

This is a flat local complete-intersection deformation. One elementary flatness proof eliminates \(\epsilon\) from the total space, leaving the domain \(k[x,W,y,D,C,B^{-1}]/(q)\), with the base parameter acting as \(yC\). It is torsion-free, hence flat, over the principal ideal domain \(k[\epsilon]\). For \(\epsilon\ne0\), both \(y,C\) are units, and the equations give

\[
C=\epsilon/y,\qquad D=\rho xW/y.
\]

The generic-fiber ring is exactly

\[
k(\epsilon)\left[
x,W,y^{\pm1},
\left(\rho xW/y+\rho/2\right)^{-1}
\right].
\tag{10}
\]

It is a smooth integral open subset of \(\mathbf G_m\times\mathbf A^2\). The extra inverse in (10) is precisely the original requirement \(B\ne0\).

For comparison, changing only the local first equation to \(q=\epsilon\), while retaining \(yC=0\), smooths the quadric component but leaves two components:

\[
(C,q-\epsilon),\qquad (y,\rho xW+\epsilon).
\tag{11}
\]

They meet along \(C=y=0\), \(\rho xW=-\epsilon\), a nonempty surface. Since \(x,W\) are units there, eliminating \(W\) gives the transverse equation \(yC=0\). Thus a nonzero quadric smoothing coefficient alone does not smooth the entire local union.

## A smoothing with zero constant corrections

Constant correction values at the distinguished point do not detect every smoothing. Consider the exact local deformation

\[
F_1=yD-\rho xW-\epsilon C,\qquad
F_2=yC-\epsilon x.
\tag{12}
\]

Both corrections vanish at the origin, and the origin remains a section. This family is flat. Its two equations form a complete intersection, all fibers have dimension three, and its total space has dimension four. The total space is Cohen–Macaulay; a component supported in a single fiber would contradict those dimensions. Thus every nonzero polynomial in the base parameter is a nonzerodivisor, and the family is torsion-free and flat over \(k[\epsilon]\). For \(\epsilon\ne0\), eliminate \(x=yC/\epsilon\). The remaining equation is

\[
G=\epsilon yD-C(\rho yW+\epsilon^2)=0,
\tag{13}
\]

with \(D+\rho/2\) inverted. This hypersurface is smooth: a singular point would satisfy \(G_D=\epsilon y=0\), hence \(y=0\), but then \(G_C=-\epsilon^2\ne0\). It is integral because, as a polynomial linear in \(D\), its coefficient \(\epsilon y\) and constant term \(-C(\rho yW+\epsilon^2)\) are coprime. Thus (13), and its `B`-invertible open, is a smooth integral threefold. At the origin section itself, the derivatives \((F_1)_C=-\epsilon\) and \((F_2)_x=-\epsilon\) already have rank two.

The tangent class is

\[
C e_q+x e_g.
\tag{14}
\]

Its image in the two-dimensional fiber \(T^1_A\otimes_A k\) is zero, although the module class is nonzero and the exact deformation smooths the germ. For example, quotienting (2) further by \((D,y,W)\) gives \(k[C]e_q\oplus k[x]e_g\), in which (14) remains nonzero. Consequently vanishing of the two constant correction values is not a sufficient obstruction to smoothing. A global restriction argument must control the full local module (2), or a stronger invariant, rather than just evaluation at the singular point.

## Mandatory companion terms for a global restriction

The two-generator presentation has no intrinsic first-order compatibility obstruction. A deformation originating from the full chart must nevertheless assign compatible corrections to its additional, locally redundant equations. Let

\[
H_C=xWC,\qquad Q_E=BE-C^2.
\]

The actual chart satisfies the exact relation

\[
Cq-D(yC)+\rho H_C=0.
\tag{15}
\]

For a first-order map \(\phi\), put \(F=\phi(q)\), \(G=\phi(yC)\). Equation (15) forces

\[
\boxed{\quad \phi(H_C)=\frac{DG-CF}{\rho}.\quad}
\tag{16}
\]

In particular:

* A constant quadric source \((F,G)=(1,0)\) needs \(\phi(H_C)=-C/\rho\).
* The smoothing source \((F,G)=(0,1)\) needs \(\phi(H_C)=D/\rho\).
* The zero-constant smoothing (12) needs \(\phi(H_C)=(Dx-C^2)/\rho\).

These are necessary companion terms, rather than optional changes of presentation. If \(yC\) and \(H_C\) are both held fixed, (15) forces \(CF=0\). In \(A\), \(\operatorname{Ann}(C)=(y)\): this follows by cancelling \(C\) in the domain \(k[[x,W,y,D,C]]/(q)\) before quotienting by \(yC\). Hence \(F\in(y)\), and its class in (2) is zero. Thus every compatible first-order change of only the first equation, with these attachment equations fixed, is locally trivial.

Other required local companions are equally explicit. If \(H=\phi(Q_E)\), the identities

\[
B(yE)-C(yC)-yQ_E=0,\qquad
B(xWE)-C(xWC)-xWQ_E=0
\]

give

\[
\phi(yE)=\frac{CG+yH}{B},\qquad
\phi(xWE)=\frac{C\phi(H_C)+xWH}{B}.
\tag{17}
\]

In the gauge \(H=0\), the smoothing source (9) therefore needs

\[
\phi(xWC)=D/\rho,\qquad
\phi(yE)=C/B,\qquad
\phi(xWE)=CD/(\rho B).
\tag{18}
\]

For (12), the corresponding companions in this gauge are

\[
\phi(xWC)=\frac{Dx-C^2}{\rho},\qquad
\phi(yE)=\frac{Cx}{B},\qquad
\phi(xWE)=\frac{C(Dx-C^2)}{\rho B}.
\tag{19}
\]

All these expressions are regular on the specified generic chart. Whether they arise from an allowed global homogeneous deformation is a separate restriction problem. The local result supplies actual affine smoothings and the exact companion patterns that any global realization must meet; a family supported only in the \(yB\) tail cannot supply them.

## The global restriction target

There is a direct interface with a homogeneous global first-order correction \(h\), using the additive-tail convention. On \(z_0=1\), the actual relation \(xz_1=rA\) eliminates \(A\). Its deformed version gives

\[
A=x(1+W)-\frac{\epsilon}{r}\,h(xz_1),
\]

where coefficient functions on the right are evaluated on the undeformed chart to first order. Substituting into the deformed relation \(yB=\rho(A-x+y/2)+\epsilon h(yB)\) gives the local source

\[
\boxed{\quad
F=h(yB)|_A-\frac{\rho}{r}h(xz_1)|_A,
\qquad G=h(yC)|_A.
\quad}
\tag{20}
\]

Here \(|_A\) means the full accepted chart substitution, including \(u=a=c=0\) and \(E=C^2/B\). The intrinsic restriction is the class of \(F e_q+G e_g\) in (2). Evaluating (20) only at \(z_0=1,z_1=r,B=\rho/2\), with the remaining original coordinates zero, gives the two constant tests. Equation (14) shows why the full module reduction retains information that these two evaluations lose.

## Thirty-fifth-batch continuation

The [nonzero-chi local normal form](flag-coupled-union-chi-local-opening.md) admits explicit smooth integral affine openings. The global localization has a four-head companion formula, so these local directions are not determined by one raw coefficient. Nevertheless the [full attachment relations](flag-coupled-union-attachment-syzygies.md) rule out the xB and B-squared yC coefficients even with all companions permitted. The AB candidate survives those relations and eleven exhibited identities in the [b-path calculation](flag-coupled-union-chi-b-path.md); this is only a partial cochain. Another full syzygy kills the relevant z18-squared source coefficient. The global deformation image remains unresolved.
