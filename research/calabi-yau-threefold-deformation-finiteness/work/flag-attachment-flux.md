# Boundary flux in the flag attachment

Date: 2026-10-12. Status: a necessary boundary invariant for an entire unit tetrahedral band, and a complete obstruction for collars with a straight core and straight preparatory paths. The obstruction allows the exterior vertices and the collar coordinates to vary. It does not cover bent cores, prove charge growing with length, or decide projective smoothability.

## Result

Use the first collar \(U_L\), \(L\ge2\), and the paths \(A_{\rm near},A_{\rm far},B_{\rm near},B_{\rm far}\) of [flag-gluing.md](flag-gluing.md). Suppose it has a coherent integral affine development with unit tetrahedra and complete interior edge fans. Impose the following additional straightness hypotheses:

* The core \(p_0,\ldots,p_L\) develops to a straight segment, in its path order.
* The preparatory paths \(a_1,w_{31},b_1\) and \(a_7,w_{32},b_{22}\) develop to straight segments, in their path orders.

Then this developed collar cannot be extended through both fixed bands

\[
A_{\rm near}*B_{\rm far},
\qquad
A_{\rm far}*B_{\rm near}
\tag{1}
\]

using coherently oriented integral unit tetrahedra. At least one band is impossible. For the six-ray fan used in the two retained collar constructions, already the first band is impossible, for any positive number of edges in \(B_{\rm far}\).

Every intermediate exterior vertex is free. The collar coordinates may also vary: the parameterization below includes all collars for a representative fan under the straightness hypotheses. Thus the statement does not require an exterior arithmetic progression or retain only one previously chosen collar.

Both the positive-height collar of [flag-collar-height.md](flag-collar-height.md) and the changed collar with a seventy-two-tetrahedron strip in [flag-gluing.md](flag-gluing.md) satisfy these hypotheses. A continuation of either model must use a charged attachment or change the straightness assumptions. The existing positive-height collar remains a valid local normal toric deformation.

## Boundary invariant

Let \(c_0,\ldots,c_r\) and \(b_0=P,b_1,\ldots,b_N=Q\) be ordered paths in \(\mathbf R^3\). Define

\[
d_i=c_{i+1}-c_i,\qquad
k_i=c_i\times c_{i+1},\qquad
S=\sum_{j=0}^{N-1}b_j\times b_{j+1}.
\]

If every tetrahedron \((c_i,c_{i+1},b_j,b_{j+1})\) has coherent determinant one, then

\[
d_i\cdot S+k_i\cdot(Q-P)=N
\qquad(0\le i<r).
\tag{2}
\]

Indeed,

\[
\det(d_i,b_j-c_i,b_{j+1}-c_i)
=d_i\cdot(b_j\times b_{j+1})
+k_i\cdot(b_{j+1}-b_j).
\]

Summing over \(j\) proves (2), eliminating all intermediate vertices. Consequently every relation \(\sum_i\lambda_i d_i=0\) gives the necessary condition

\[
N\sum_i\lambda_i
=\left(\sum_i\lambda_i k_i\right)\cdot(Q-P).
\tag{3}
\]

This is invariant under a common affine coordinate change. Translation adds a cross product with \(\sum_i\lambda_i d_i=0\) to the right-hand side. An invertible linear change multiplies scalar triple products by its determinant, preserving compatibility of the coherently oriented volume equations.

For four edges, a convenient computational form is

\[
\det\!\begin{pmatrix}
d_0^T&N-k_0\cdot(Q-P)\\
d_1^T&N-k_1\cdot(Q-P)\\
d_2^T&N-k_2\cdot(Q-P)\\
d_3^T&N-k_3\cdot(Q-P)
\end{pmatrix}=0.
\tag{4}
\]

This is necessary, not sufficient. It does not ensure that even the first unit step exists.

## Original endpoint obstruction strengthened

For the changed collar in [flag-gluing.md](flag-gluing.md),

\[
\begin{aligned}
c_0&=(0,-2,4L-1),&
c_1&=(0,-1,2L),&
c_2&=(0,0,L),\\
c_3&=(1,0,0),&
c_4&=(4-2L,2L-2,-1),
\end{aligned}
\]

and \(P=(-1,2,1)\), \(Q=(2,-1,1)\). Set \(\lambda=(1,1-2L,2L-3,1)\). Then

\[
\sum_i\lambda_i d_i=0,\qquad \sum_i\lambda_i=0,
\qquad
\sum_i\lambda_i k_i=(L-1)(2L+1,2L-1,2),
\]

so that

\[
\left(\sum_i\lambda_i k_i\right)\cdot(Q-P)=6(L-1)\ne0.
\tag{5}
\]

Thus no real unit band of any positive length joins these endpoints while retaining this collar. The previously tested arithmetic progression was not responsible for the failure. The determinant (4) is \(-6(L-1)^2\), independently of \(N\).

## Collar parameter

Allow the collar to vary, beginning with the representative transverse fan

\[
(v_0,\ldots,v_5)
=((1,0),(0,1),(-1,2),(0,-1),(1,-1),(2,-1)).
\tag{6}
\]

Straightness and unit volume put the core at \(p_j=(0,0,j)\), after an integral affine change. Write \(r_i=(v_i,z_i)\), with ring labels \((a_1,w_{31},b_1,a_7,w_{32},b_{22})\).

An integral shear makes \(z_0=z_1=0\). The straight preparatory paths are midpoint subdivisions: consecutive projected unit determinants force their two primitive subsegments to have equal length. Hence

\[
(z_0,\ldots,z_5)=(0,0,0,u,(u+v)/2,v),
\qquad u,v\in\mathbf Z,\quad u+v\equiv0\pmod2.
\tag{7}
\]

The outer link of each ring edge is \(p_L,A,B,p_0\). In a quotient basis with \(p_j=(1,j)\), write \(A=(a,b)\), \(B=(c,d)\). The three unit equations give

\[
b=La+1,\qquad d=-1,\qquad
(La+1)(Lc+1)=1-L.
\tag{8}
\]

For \(L\ge2\), integrality implies

\[
(a,c)=(0,-1)\quad\text{or}\quad(-1,0).
\tag{9}
\]

The factors in (8) have opposite signs and are congruent to one modulo \(L\). Their smallest possible positive and negative absolute values are \(1\) and \(L-1\); any larger value makes the product's absolute value exceed \(L-1\).

The shared outer vertices force the same choice on all six ring edges. The supporting covectors of consecutive rays are

\[
\ell_0=\ell_1=\ell_5=(1,1),\qquad
\ell_2=(-3,-1),\qquad
\ell_3=\ell_4=(0,-1).
\]

If \(a_i\in\{0,-1\}\) is the first coordinate of \(A(i)\), then

\[
\ell_i(A(i)_{xy})=1-a_i,\qquad
\ell_i(B(i)_{xy})=2+a_i.
\tag{10}
\]

Repeated covectors give \(a_0=a_1=a_5=\alpha\) and \(a_3=a_4=\beta\). Put \(a_2=\gamma\). Solving for \(b_2\) makes \(\alpha+\gamma\) even, hence \(\gamma=\alpha\). Solving for \(a_6\) makes \((\beta-\alpha)/3\) integral, hence \(\beta=\alpha\).

Every integral collar in this fan is therefore of the form

\[
\begin{aligned}
b_2&=(-(1-\alpha),\,2(1-\alpha),\,L\alpha+1),\\
b_{21}&=(2(1-\alpha),\,-(1-\alpha),\,(1-\alpha)v+L\alpha+1),\\
a_2&=(s,\,2+\alpha-s,\,-1),\\
a_6&=(0,\,-2-\alpha,\,(2+\alpha)u-1),
\end{aligned}
\tag{11}
\]

where

\[
\alpha\in\{0,-1\},\qquad s,u,v\in\mathbf Z,\qquad
u+v\equiv0\pmod2,\qquad
v(2+\alpha-s)=0.
\tag{12}
\]

The last equation equates the height expressions for \(a_2\). This parameterization includes every collar for this fan under the straightness hypotheses. Further global embedding requirements could only reduce it.

## Band exclusion

Take \(c=(a_6,a_7,a_0,a_1,a_2)\), \(P=b_2\), \(Q=b_{21}\) from (7), (11). Two necessary conditions suffice:

1. The four equations \(\det(c_{i+1}-c_i,P-c_i,W-c_i)=1\) for the first new vertex \(W\) must be consistent.
2. The complete \(N\)-step band must satisfy (4).

Their augmented determinants, using (12), are

| Quotient choice | First-step determinant | Band determinant |
| --- | --- | --- |
| \(\alpha=0\) | \(2(L-1)(2L+s-4)\) | \(3(L-1)((s-2)(u-2L)-2(L-1))\) |
| \(\alpha=-1\) | \(-2(s-5)(u-2L+2)\) | \(-(N+6)((s-1)(u-2L)+2)\) |

These identities come directly from the displayed four-equation systems. They hold for symbolic parameters and are used only as necessary conditions.

For \(\alpha=0\), first-step consistency forces \(s=4-2L\). Equation (12) then gives \(v=0\), and band consistency forces \(u=2L-1\). This contradicts \(u+v\) being even.

For \(\alpha=-1\), band consistency gives

\[
(s-1)(u-2L)=-2.
\tag{13}
\]

Thus \(s\ne1\) and \(v=0\). First-step consistency requires \(s=5\) or \(u=2L-2\). The first option gives the nonintegral value \(u=2L-\tfrac12\). The only remaining possibility is

\[
s=2,\qquad u=2L-2,\qquad v=0.
\tag{14}
\]

Its first-step system is

\[
\begin{pmatrix}
-5&-2&0\\
2L-7&2L-4&2\\
4L&4L-1&4\\
L+3&L+2&1
\end{pmatrix}W
=
\begin{pmatrix}3\\2L+1\\4L+1\\L+4\end{pmatrix}.
\tag{15}
\]

The first three rows have determinant \(14\). The unique solution is

\[
W=\left(-\frac{19}{7},\,\frac{37}{7},\,\frac{11(1-L)}7\right),
\tag{16}
\]

which is never integral. This excludes both branches, for every positive \(N\). In the actual first exterior band, \(N=19\).

## Change of transverse fan

For any smooth complete six-ray fan with the two straight preparatory midpoints, normalize \(v_0=(1,0)\), \(v_1=(0,1)\). Then \(v_2=(-1,2)\). Write \(v_5=(k,-1)\), \(v_4=(-1-kh,h)\). The other midpoint gives

\[
v_3=(-2-k(2h+1),\,2h+1).
\]

The remaining unit determinant is

\[
(2k-1)(2h+1)=-3.
\tag{17}
\]

Exactly four possibilities remain:

| \(k,h\) | \(v_3\) | \(v_4\) | \(v_5\) |
| --- | --- | --- | --- |
| \(-1,0\) | \((-1,1)\) | \((-1,0)\) | \((-1,-1)\) |
| \(0,1\) | \((-2,3)\) | \((-1,1)\) | \((0,-1)\) |
| \(1,-2\) | \((1,-3)\) | \((1,-2)\) | \((1,-1)\) |
| \(2,-1\) | \((0,-1)\) | \((1,-1)\) | \((2,-1)\) |

Simultaneously reversing both cycle labels rotates ring indices by three; after renormalization it exchanges the first and fourth rows, and the second and third rows. Exchanging the two join factors reverses ring order by \(i\mapsto2-i\), reverses the core orientation, and exchanges the second and fourth rows. These integral affine changes and relabelings preserve straightness and carry every row to (6).

A factor exchange carries the first band in (1) to the second, whose far path has four edges. The exclusion applies to every positive band length, including four. Hence completion through both bands is impossible for every candidate fan, proving the result.

## Failed boundary correction

The boundary invariant alone can be made to vanish. For \(\alpha=0,v=0\), it is

\[
(s-2)(u-2L)=2(L-1).
\tag{18}
\]

The choice \(s=1,u=2\) satisfies (18) for every \(L\), removing the previous endpoint flux mismatch. Its first-step determinant is nevertheless \(2(L-1)(2L-3)\ne0\) for every integer \(L\ge2\). There is not even a real first exterior vertex. This bounded exact attempt illustrates why flux compatibility is not sufficient gluing data.

## Scope for smoothing

These are statements about coherent integral affine developments. They do not construct a normal family or prove positive compatible smoothing orders.

If an algebraic smoothing yields a marked straight collar and has zero charge throughout an attached band and its attachment strata, [smoothing-node-parameter.md](smoothing-node-parameter.md) and [smoothing-zero-affine.md](smoothing-zero-affine.md) give the corresponding affine structure away from vertices. The collar together with a full band is a subdivided join of an interval and a circle, hence a three-ball. Its interior minus finitely many vertices is simply connected, so its development would supply the unit band excluded above. Under these hypotheses, charge must occur at a fixed exterior attachment.

No lower bound increasing with \(L\) follows. Nor has it been proved that arbitrary projective smoothings preserve the straight core or either preparatory path. Bending these paths changes the classification; a charged seam interrupts the common affine development. Both remain genuine alternatives.

The numerical suggestion that tube insertion might arise from a common polarization ray \(H_L=H_0+LF\) is not used. No divisor \(F\), semiampleness statement, or identification of smooth fibers has been obtained from the attachment.
