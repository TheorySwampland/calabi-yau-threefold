# Local openings of the actual positive-E family

Date: 2026-10-16. Status: exact local algebra at the [five-parameter \(\chi\)-family](flag-coupled-union-chi-family.md). Three explicit local perturbations have smooth integral generic fibers on the stated opens. The \(AB\) perturbation survives the separate [bare attachment obstruction](flag-coupled-union-attachment-syzygies.md), but its global extension is not established. No global deformation matrix or previous family certificate is recomputed here.

## The actual generic local type

Work over a characteristic-zero field containing \(r,\rho\ne0\), and put

\[
\beta=\frac\chi r,\qquad \alpha=\rho\beta,\qquad
B=D+\frac\rho2,\qquad w=1+W.
\]

The accepted \(z_0=1\), \(B\ne0\) chart has equations

\[
q_\chi=yD-\rho xW+\frac{\alpha C^2}{B},\qquad
g=yC,
\qquad A=xw-\frac{\beta C^2}{B}.
\tag{1}
\]

An invertible coordinate and equation change gives a useful exact normal form. Set \(X=Bx\), \(Y=By\), and multiply the two equations by \(B\). Then

\[
Q=YD-\rho XW+\alpha C^2,\qquad G=YC,
\qquad B=D+\rho/2\text{ invertible}.
\tag{2}
\]

Let \(R\) denote this local ring. The Jacobian presentation of its complete-intersection tangent module is

\[
T^1_R=
\frac{R e_Q\oplus R e_G}
{(W e_Q,\ X e_Q,\ Y e_Q,\ D e_Q+C e_G,
\ 2\alpha C e_Q+Y e_G)}.
\tag{3}
\]

For the actual generic \(\chi\)-fiber, \(\alpha\) is a unit. Multiplying the last relation by \(C\) and using \(YC=0\) gives \(C^2e_Q=0\). Therefore continuing to vary \(\chi\) at a nonzero \(\chi\)-fiber has zero intrinsic local first-order class. More strongly, replacing \(X,Y\) by \(\alpha X',\alpha Y'\) and dividing both equations by \(\alpha\) identifies every nonzero \(\alpha\) with \(\alpha=1\).

This does not contradict the nonzero quadratic class established in the earlier note: that class was computed at \(\chi=0\), on the four-parameter fiber. The local module changes after the two branches merge. At \(\alpha\ne0\), a source involving \(C e_Q\) can also be written as \(-Y e_G/(2\alpha)\); controlling only the first equation misses this interaction with the attachment equation.

## A linear opening on the entire B-unit chart

The former zero-constant smoothing still works without any \(\chi\)-dependent correction:

\[
q_\chi=\epsilon C,\qquad yC=\epsilon x.
\tag{4}
\]

For \(\epsilon\ne0\), eliminate \(x=yC/\epsilon\). The remaining hypersurface is

\[
F=yD-\frac\rho\epsilon yCW+\frac{\alpha C^2}{B}-\epsilon C=0.
\tag{5}
\]

At a singular point, the derivatives in \(W,D\) imply

\[
yC=0,\qquad y=\alpha C^2/B^2.
\]

If \(\alpha\ne0\), these force \(C=y=0\), where \(F_C=-\epsilon\ne0\). If \(\alpha=0\), they force \(y=0\) and the same contradiction follows. Thus the entire \(B\)-unit fiber is smooth, including points away from the distinguished section.

As a polynomial in \(W\), (5) is primitive and linear over \(k[D,C,y,B^{-1}]\): neither \(y\) nor \(C\) divides its constant term \(yD+\alpha C^2/B-\epsilon C\). It is therefore irreducible, and the quotient is a domain. The argument persists over every field extension, so the fiber is geometrically integral of dimension three.

The pair in (1) is a regular sequence. Its lift (4) is consequently a flat formal complete-intersection deformation at \(\epsilon=0\). Both correction functions vanish at the original point \(x=W=y=D=C=0\), which remains a section and becomes smooth for \(\epsilon\ne0\). Constant correction values still do not detect this opening at the actual \(\chi\)-fiber.

## A determinantal candidate with source xB

The related local family

\[
q_\chi=\epsilon C,\qquad yC=\epsilon Bx
\tag{6}
\]

is also smooth and geometrically integral on the entire \(B\)-unit generic fiber. Eliminate \(x=yC/(\epsilon B)\) and multiply the first equation by \(\epsilon B\). Its hypersurface equation is

\[
H=y\bigl[\epsilon BD-\rho CW\bigr]
  +\epsilon C\bigl(\alpha C-\epsilon B\bigr).
\tag{7}
\]

At a singular point, \(H_W=-\rho yC=0\). If \(y=0\), the equations \(H=H_C=0\) would require a common root of \(C(\alpha C-\epsilon B)\) and \(2\alpha C-\epsilon B\), which is impossible because \(\epsilon B\ne0\). If \(C=0\) and \(y\ne0\), the equation gives \(D=0\), but then \(H_D=\epsilon y\rho/2\ne0\). This exhausts the possibilities. Primitivity as a polynomial linear in \(W\) follows from the same coprimality with \(yC\) used above, and proves geometric integrality.

The short-path companion is particularly simple:

\[
BE=C^2,\qquad yC=\epsilon Bx,\qquad yE=\epsilon Cx.
\tag{8}
\]

These are the three minors of

\[
\begin{pmatrix}B&C&y\\ C&E&\epsilon x\end{pmatrix}.
\]

However, the global [attachment-syzygy calculation](flag-coupled-union-attachment-syzygies.md) excludes the literal quadratic tail \(h(yC)=xB\). Equations (6)–(8) therefore demonstrate a genuine affine opening and a compatible short subsystem, not a global continuation.

Changing only the second equation in (6), while keeping \(q_\chi=0\), would not suffice even locally: for every nonzero \(\epsilon\), the locus \(D=y=C=x=0\), with \(W\) arbitrary, remains singular. The companion \(\epsilon C\) in the first equation removes this particular failure.

## The surviving AB candidate opens the distinguished germ

Replacing the lower-right matrix entry by \(\epsilon A\) instead gives the candidate tails \(yC\mapsto AB\), \(yE\mapsto AC\). The separate global obstruction leaves this candidate unexcluded. Its local geometry is explicit:

\[
q_\chi=\epsilon C,\qquad yC=\epsilon AB,
\qquad A=xw-\beta C^2/B.
\tag{9}
\]

On \(Bw\ne0\) and \(\epsilon\ne0\), the second equation eliminates

\[
x=\frac{C(y+\epsilon\beta C)}{\epsilon Bw}.
\]

Substitution into the first gives

\[
H_A=y\bigl[\epsilon BwD-\rho WC\bigr]
       +\epsilon\alpha C^2-\epsilon^2BwC=0.
\tag{10}
\]

Here the cancellation \(w-W=1\) removes the apparent extra \(\chi\)-term. No additional local correction is required.

For smoothness, suppose all derivatives vanish. If \(C=0\), the \(y\)-derivative forces \(D=0\), the \(D\)-derivative then forces \(y=0\), and the \(C\)-derivative is \(-\epsilon^2Bw\ne0\). If \(C\ne0\), combining \(H_A=0\) with its \(y\)-derivative gives

\[
\alpha C=\epsilon Bw.
\]

Thus \(\alpha\ne0\). Its \(C\)- and \(y\)-derivatives then give

\[
\rho Wy=\epsilon^2Bw,\qquad D=\rho W/\alpha.
\]

The first equation makes \(W,y\) nonzero. The \(D\)-derivative is equivalent to

\[
y(2D+\rho/2)=\epsilon C.
\]

Substituting the previous identities forces \(2D+\rho/2=D\), hence \(B=D+\rho/2=0\), a contradiction. Therefore (10) is smooth on the whole stated open.

It is also geometrically integral. As a polynomial linear in \(y\), its constant term is \(\epsilon C(\alpha C-\epsilon Bw)\). The coefficient \(\epsilon BwD-\rho WC\) is not divisible by \(C\). If \(\alpha\ne0\), its reduction modulo \(\alpha C-\epsilon Bw\) is the nonzero expression \(\epsilon Bw(D-\rho W/\alpha)\); if \(\alpha=0\), that factor is already a unit. Thus the coefficients are coprime and the linear polynomial is primitive. The regular-sequence lifting criterion again gives a flat formal deformation at \(\epsilon=0\).

In particular, (9) smooths the distinguished point, where \(w=1\). The restriction \(w\ne0\) matters: on \(w=0\), the original equations in (9) retain a singular section \(x=y=C=0\), with \(D\) free and \(B\ne0\). Their second equation has zero gradient there, while the first has nonzero \(x\)-derivative. Thus this is a smoothing of the specified germ, not of the entire \(B\)-open.

## The four global heads that determine the local source

Use additive tails for a global first-order correction \(h\), and fix the original chart coordinates \(x,w,y,B,C\). Set \(H=h(BE)\), where the actual equation is \(BE=C^2\). The two triangular equations become

\[
E=\frac{C^2}{B}+\epsilon\frac{H}{B},\qquad
A=xw-\frac\beta B C^2
 -\epsilon\left(\frac{h(xz_1)}r+\frac{\beta H}{B}\right).
\]

All coefficient functions are evaluated on the undeformed actual chart to first order. Consequently the local sources for the fixed equations \((q_\chi,g)\) are

\[
\boxed{\quad
F=h(yB)|_{\mathrm{chart}}
 -\frac\rho r h(xz_1)|_{\mathrm{chart}}
 -\frac{\rho\chi}{rB}h(BE)|_{\mathrm{chart}},
\qquad G=h(yC)|_{\mathrm{chart}}.
\quad}
\tag{11}
\]

The minus sign on the last term follows from the positive additive tail \(BE=C^2+\epsilon H\). This fourth head cannot be omitted at \(\chi\ne0\). In the normal form (2), the intrinsic class is represented by \(BF e_Q+BG e_G\), modulo (3). Changes of the chosen chart coordinates contribute Jacobian classes and are already accounted for by this quotient.

For example, choosing \(h(yB)=Cz_0\), \(h(yC)=AB\), and \(h(xz_1)=h(BE)=0\) produces the two local sources in (9). This specifies their desired restriction only; it leaves the other necessary global corrections unresolved.

## Mandatory companions and the other endpoint

Put

\[
K_C=\left(xW-\frac{\beta C^2}{B}\right)C.
\]

The locally redundant attachment equation satisfies the exact identity

\[
Cq_\chi-Dg+\rho K_C=0.
\]

Therefore every compatible local correction obeys

\[
\phi(K_C)=\frac{DG-CF}{\rho}.
\tag{12}
\]

For \(F=C,G=AB\), this is \((DAB-C^2)/\rho\). It is an essential companion, not an optional change of presentation.

Before elimination, the unchanged global equations include

\[
P_C=(A-x)C-(b-v)B,\qquad
P_E=(A-x)E-(b-v)C,\qquad Q_E=BE-C^2.
\]

Their exact syzygies imply

\[
B h(yE)-C h(yC)-y h(BE)=0,
\qquad
B h(AE)-C h(AC)-(A-x)h(BE)=0.
\tag{13}
\]

The first equation admits \(h(yE)=AC\) when \(h(yC)=AB\) and \(h(BE)=0\). Further identities involve \(bz_0,vz_0\); these detect restrictions invisible on the \(z_0\)-unit chart and are treated in the [attachment-syzygy note](flag-coupled-union-attachment-syzygies.md). None of the affine smoothings above bypasses those global conditions.

There is also a precise limit to what the short companion alone reveals on the other endpoint. On the accepted \(b=1\) germ, write \(\omega\) for its local coordinate, so its equations are \(c\omega=0\), \(E(\omega+vX_b)=0\). The core elimination gives

\[
C=\frac{\omega E}{1-v}.
\]

In its [full local tangent module](flag-coupled-local-deformation.md), the second equation class \(e_b\) satisfies \((\omega+vX_b)e_b=Ev e_b=0\). Hence \(\omega E e_b=0\), and therefore \(C e_b=0\). The individual contribution of \(h(yE)=AC\), or \(xC\), is zero in that module.

This does not prove that a global continuation is trivial on the \(b\)-chart. Its other required companions can affect the conormal sources involving \(cA,cy,vx\). Conversely, a continuation preserving the whole \(b\)-chart would retain its five components even if it realized (9) on the opposite endpoint. The present result identifies a local opening and its exact global compatibility targets; construction or exclusion of such a projective continuation remains separate.

All arguments above are direct polynomial identities, eliminations, and Jacobian calculations. No new numerical certificate is needed, and no frozen source or earlier calculation was modified.
