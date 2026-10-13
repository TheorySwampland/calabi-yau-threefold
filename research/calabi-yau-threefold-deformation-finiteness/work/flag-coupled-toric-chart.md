# The coupled component near the b-point

Date: 2026-10-14. Status: exact local geometry and a deformation mechanism; no global smoothing is asserted.

## Result

Fix the coupling parameter \(s\ne0\) in [flag-resonant-scroll-continuation.md](flag-resonant-scroll-continuation.md). On \(b=1\), put
\[
\delta=pc-v+s,\qquad Y=y/\delta.
\]
The function \(\delta\) is a unit at the coordinate point \(P_b\). On this neighborhood, the central component has the determinantal presentation
\[
R_Z=
\frac{\mathbf k[p,c,v,x,Y]}
{(xY-p^2,\ pv-cY^2,\ vx-cpY)}
\,[\delta^{-1}],
\qquad T=cY.
\tag{1}
\]
It is a normal toric threefold localized at a unit, with four boundary prime divisors. Its local canonical class still has infinite Cartier index, but its canonical module has two generators. Its reduced conductor boundary has ideal
\[
I_D=(cY,cp).
\tag{2}
\]

The non-\(\mathbf Q\)-Gorenstein property is not an intrinsic local smoothing obstruction. The entire full fiber on this neighborhood has an explicit flat smoothing, obtained by contracting and then smoothing its short exterior path. The equations, complete monic certificate, and smooth integral generic fiber appear in [flag-coupled-local-smoothing.md](flag-coupled-local-smoothing.md). This note records the component geometry and explains why the local smoothing has to change the exterior simultaneously.

## Exact chart

Every long-path coordinate vanishes on \(b=1\), because its unchanged product with \(b\) is zero. Therefore the coupling parameters \(r,\tau\) do not enter this chart. The existing eliminations remain
\[
u=pc,\quad a=p^2c-vp,\quad q=vc,\quad d=T^2-v^2.
\]
The modified equations involving \(y\) become
\[
cy=T\delta,\qquad Ty=pv\delta.
\]
With \(Y=y/\delta\), they give \(T=cY\) and \(pv=cY^2\). The retained equations \(vx=Tp\) and \(Tx=up\) give
\[
vx=cpY,\qquad c(xY-p^2)=0.
\]
Consequently the central equations of the full, unsaturated fiber are
\[
F_1=pv-cY^2,\qquad
F_2=vx-cpY,\qquad
F_3=cH,\qquad H=xY-p^2.
\tag{3}
\]
Saturation by \(T\) replaces the last equation by \(H=0\), giving (1).

The surviving exterior coordinates are \(A=a_3,B=a_4,C=a_5,E=a_6\). The exact full chart is
\[
\frac{\mathbf k[p,c,v,x,Y,A,B,C,E]}
{\bigl(F_1,F_2,F_3,\ p(A,B,C,E),\
c(A,B,C),\ Y(B,C,E),\ AC,AE,BE\bigr)}
[\delta^{-1}].
\tag{4}
\]
For example, the equations \(TA=TB=TC=0\) follow from \(T=cY\) and \(cA=cB=cC=0\), while \(TE=0\) follows from \(YE=0\). All equations involving the eliminated variables reduce to (3)–(4), and the reverse substitution recovers them. This identifies a neighborhood of \(P_b\), not only a formal tangent approximation.

In the central component, the three equations in (1) are the two-by-two minors of
\[
\begin{pmatrix}x&p&cY\\p&Y&v\end{pmatrix}.
\tag{5}
\]
The associated toric character exponents, in the basis \((p,Y,c)\), are
\[
p=(1,0,0),\quad Y=(0,1,0),\quad c=(0,0,1),\quad
x=(2,-1,0),\quad v=(-1,2,1).
\]
The binomial ideal is the corresponding codimension-two toric ideal. The maximal-minor presentation is Cohen–Macaulay. Its four boundary divisors have regular generic points: on the four respective charts one may take the unit pairs
\[
(p,Y),\qquad(Y,v),\qquad(c,v),\qquad(c,x).
\]
The remaining local parameter is respectively \(c,c,Y,p\), using
\[
x=p^2/Y,\quad v=cY^2/p;\qquad
p=cY^2/v,\quad x=c^2Y^3/v^2;\qquad
Y=p^2/x,\quad v=cp^3/x^2.
\]
The dense torus is smooth. These cover the generic points of the coordinate boundary, so Serre's criterion proves normality.

## Canonical class and conductor

The primitive dual rays are
\[
n_1=(0,0,1),\quad n_2=(1,0,1),\quad
n_3=(2,1,0),\quad n_4=(1,2,0).
\tag{6}
\]
Their character valuations are

| Ray | \(p\) | \(Y\) | \(c\) | \(x\) | \(v\) | \(T=cY\) |
|---|---:|---:|---:|---:|---:|---:|
| \(n_1\) | 0 | 0 | 1 | 0 | 1 | 1 |
| \(n_2\) | 1 | 0 | 1 | 2 | 0 | 1 |
| \(n_3\) | 2 | 1 | 0 | 3 | 0 | 1 |
| \(n_4\) | 1 | 2 | 0 | 0 | 3 | 2 |

Write \(D_i\) for the corresponding divisors. They are respectively the quadric \(c=v=0,\ xY=p^2\), the plane \(c=p=x=0\), the plane \(p=Y=x=0\), and the plane \(p=Y=v=0\), in this affine presentation. The first divisor is the deformation that merges the two earlier boundary branches \(E_2,\Pi_x\). The other three continue \(Q_y,S_v,E_1\).

The ray relation
\[
3n_2+n_4=3n_1+2n_3
\tag{7}
\]
has coefficient sums four and five. No rational character can therefore take value one on every primitive ray. Thus \(K_Z\) is not \(\mathbf Q\)-Cartier at \(P_b\). More precisely, the class group is free of rank one, and
\[
[D_1]=-3[D_4],\quad [D_2]=3[D_4],\quad
[D_3]=-2[D_4],\quad [K_Z]=[D_4].
\tag{8}
\]
The toric Cartier criterion applies locally at the fixed point, so localization at the unit \(\delta\) does not remove this obstruction.

The two elements \(cY,cp\) annihilate the ideal \((A,B,C,E,H)\) selecting \(Z\) inside (4). Their image in \(R_Z\) has valuation minimum one along all four \(D_i\). It is radical: after quotienting by \(cY,cp\), the defining ideal is
\[
(xY-p^2,\ pv,\ vx,\ cp,\ cY).
\]
These generators have a Gröbner basis with squarefree leading ideal
\[
(xY,pv,vx,cp,cY).
\]
The only nontrivial shared-factor reductions of the binomial use \(pv\) or \(cp\), so no further generator is needed.

Each of the four surfaces is attached to an exterior component in (4): the first to \(L_1\), the second to the \(A\)-branch, and the last two to the \(E\)-branch. Every exterior component lies over this boundary. The annihilator argument from the earlier component note therefore gives the exact conductor (2). Since the full chart is Gorenstein and \(R_Z\) is Cohen–Macaulay of the same dimension, canonical-module duality gives
\[
\omega_{R_Z}\cong(cY,cp).
\tag{9}
\]
The two generators are minimal at \(P_b\); the local canonical type is two. This also follows from the final rank two of the Hilbert–Burch resolution of (1).

## Two local deformation directions

Replacing the entry \(cY\) in (5) by \(cY+\epsilon\) smooths the determinantal component near the origin: when \(\epsilon\ne0\), that matrix entry is a unit, and the rank-one equations eliminate two variables with independent linear terms. But this particular first-order component deformation does not extend across (4) while retaining its prescribed component restriction.

Indeed the full equations have the syzygy
\[
xF_1-pF_2+YF_3=0.
\]
The entry perturbation prescribes first-order values \(Y,p,0\), up to a simultaneous sign. Their substitution gives \(H=xY-p^2\). Corrections vanishing on \(Z\) restrict on \(L_1=\operatorname{Spec}\mathbf k[p,x,Y]\) to multiples of \(H\), because the other exterior coordinates vanish there. They would require
\[
H\bigl(1+x\alpha-p\beta+Y\gamma\bigr)=0
\]
for regular \(\alpha,\beta,\gamma\) at the origin. The factor in parentheses is a unit, whereas \(H\ne0\) on \(L_1\). This proves the claimed incompatibility of that specific direction.

A different entry perturbation does extend. Replace the two occurrences of \(p\) in (5) by \(p+\epsilon\) in its top row and \(p\) in its bottom row, and replace every exterior relation \(p w=0\) by \((p+\epsilon)w=0\). The full central equations become
\[
(p+\epsilon)v-cY^2,\quad vx-cpY,\quad
c\bigl(xY-p(p+\epsilon)\bigr).
\tag{10}
\]
Together with the retained exterior relations from (4), these are a monic Gröbner basis over \(\mathbf k[\epsilon]\) for the weight order
\[
(p,c,v,x,Y,A,B,C,E)=(2,1,2,4,1,1,1,1,1).
\]
Its leading monomials do not involve \(\epsilon\), proving flatness. On \(p+\epsilon\ne0\), all exterior path coordinates vanish, and the full chart reduces exactly to
\[
\mathbf k[p,c,x,Y,(p+\epsilon)^{-1}]
\big/\bigl(c[xY-p(p+\epsilon)]\bigr).
\tag{11}
\]
For \(\epsilon\ne0\), near the original vertex this is an ordinary double crossing of two smooth components with smooth intersection. Thus even this simpler continuation substantially changes the local boundary without giving a complete smoothing. The Kustin–Miller family in the linked note supplies the stronger full local smoothing.

## Globalization requirement

The contracted local smoothing has three independent slots:
\[
\begin{gathered}
cA+\alpha E,\qquad YE+\beta v,\qquad
\gamma A+xv-cpY,\\
pA-\alpha\beta Y,\qquad pE+c\beta Y,\qquad
pv-cY^2,\qquad c(p^2-xY)-\alpha\beta\gamma.
\end{gathered}
\tag{12}
\]
They arise from the three-by-four matrix
\[
M=
\begin{pmatrix}
c&\alpha&0&0\\
0&Y&\beta&0\\
\gamma&0&x&-Y
\end{pmatrix},
\qquad \mathbf u=(A,E,v,cp)^{\mathsf T}.
\]
The equations are \(M\mathbf u=0\) and \(p\mathbf u+\boldsymbol\Delta=0\), where \(\Delta_j=(-1)^{j+1}\det(M_{\widehat j})\). The linked smoothing note supplies the monic certificate and the flat specialization \(\alpha=\epsilon\delta,\ \beta=\gamma=\epsilon\).

This unequal choice of slots removes an apparent denominator from the six most visible equations. Put
\[
\Delta=u-v+s b.
\]
On the original projective chart, \(Y=y/\Delta\), and the central equations give \(\Delta v=b(d+s v)\). The visible equations induced by this local choice have the following homogeneous quadratic form:
\[
\begin{aligned}
cA&=-\epsilon\Delta E,&
yE&=-\epsilon b(d+s v),\\
vx-pT&=-\epsilon bA,&
pA&=\epsilon^2 b y,\\
pE&=-\epsilon bT,&
Tx-up&=-\epsilon^3 b\Delta.
\end{aligned}
\tag{13}
\]
Equation (13) is a list of necessary visible changes for that local construction, not a flat global family. Companions on the other coordinates must still be found.

In particular, when the short path is contracted with apex \(b\), its retained relations are \(AC=bB,\ AE=bC,\ BE=C^2\). On \(b=1\), these give \(C=AE,\ B=A^2E\). The local smoothing (12) consequently forces
\[
cC=-\alpha E^2,\quad cB=-\alpha CE,\quad
YC=-\beta Av,\quad YB=-\beta A^2v.
\tag{14}
\]
For the choice used in (13), the first equation in (14) would homogenize to
\[
cC=-\epsilon\,\frac{\Delta E^2}{b},
\tag{15}
\]
if these path relations were kept without companions. This is not immediately a polynomial quadratic. Interchanging the roles of \(\alpha,\beta\), by taking \(\alpha=\epsilon,\ \beta=\epsilon\delta\), makes the \(cC,cB\) changes polynomial, but the analogous direct expression for \(yC\) becomes
\[
yC=-\epsilon\,\frac{\Delta A(d+s v)}{b}.
\tag{16}
\]
These calculations identify where a naive homogenization loses regularity. They are not an all-order obstruction: changing the path relations, the central companions, or the local deformation direction may change these expressions. The substantive local conclusion is smoothability of the full chart; compatibility with the remaining projective chart is a separate deformation problem.

## Certificate

[flag-coupled-toric-chart-calculation.m2](flag-coupled-toric-chart-calculation.m2) checks torus saturation and the two-step resolution of the central ideal, its canonical type two, the exact reduced boundary intersection, the incompatible four-ray relation, and the monic sixteen-equation split-\(p\) family:

~~~sh
M2 --script research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-toric-chart-calculation.m2
~~~

The new targeted run passed. The complete smoothing has its separate certificate in the linked local-smoothing note. Neither script redoes a global tangent enumeration or certifies projective globalization.
