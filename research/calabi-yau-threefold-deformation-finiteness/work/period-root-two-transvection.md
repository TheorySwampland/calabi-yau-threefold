# A mixed root candidate beyond the direct commutator test

Date: 2026-10-14. Status: exact algebra and an actual braid of the original five conifold markings, with no asserted VHS realization. The surviving root in [the positive-pair reduction](period-constant-root-pair.md) has a product-one tuple \((Q,\tau_a,\tau_b,P)\), where \(P=(Q\tau_a\tau_b)^{-1}\). Even an actual cut with rank-three unit-modulus spectrum at \(P\) and the correct local polarized CY sign does **not** force either vector to be orthogonal to the unipotent vector of \(Q\). It does not force the pair intersection to have absolute value at most two either. The explicit mixed-node cut below has intersection minus three and passes every local condition just listed.

Continuation, 2026-10-14: [the short spectral-gap witness](period-root-spectral-gap.md) excludes CY-type Hodge realization of this actual mixed order-four root on every four-punctured sphere. The word \(QP_z^3\) has a complex reciprocal quartet with equal leading moduli, contradicting Filip’s estimate for the forced invertible middle Higgs arrow. The local and braid calculations below remain valid. A separate [hypergeometric obstruction](period-root-hypergeometric-obstruction.md) excludes the natural quadratic-pullback identification by an irrational word trace.

An explicit sequence of 212 adjacent Hurwitz moves realizes the example while retaining the original \(Q\)-puncture and full product. Thus actual braid realizability is established here. No conclusion about the existence of an additional kernel word or of a period map follows.

## Split coordinate

Keep \(\omega(v,w)=v^tJw\), \(S=-J\), and \(\tau_v=I+vv^tJ\). In the original basis \((e_1,e_2,f_1,f_2)\), introduce the integral symplectic basis

\[
p=e_1+3f_2,\qquad r=f_1,\qquad
w=e_2+3f_1,\qquad d=f_2.
\]

Use the order \((p,r,w,d)\), so \(\omega(p,r)=\omega(w,d)=1\). The original mixed monodromy is

\[
Q=\begin{pmatrix}1&0\\-1&1\end{pmatrix}
\oplus
\begin{pmatrix}1&-1\\1&0\end{pmatrix},
\qquad Q^6=I+6N_r.
\tag{1}
\]

A split-coordinate vector \((x,z,y,h)^t\) has original coordinates \((x,y,z+3y,h+3x)^t\). Thus the [lattice and quadratic-form constraints](period-crossing-congruence.md#group-invariant) become

\[
3\mid x,
\qquad q(x,z,y,h)=xz+yh+z+y+h=1\pmod2.
\tag{2}
\]

## Spectral identity

Write

\[
a=(x,z,y,h)^t,\qquad b=(u,v,k,\ell)^t,
\]

and set

\[
\begin{aligned}
E(Y,H)&=Y^2-YH+H^2,\\
\delta&=xv-zu,\\
m&=\omega(a,b)=\delta+y\ell-hk,\\
C&=yk-y\ell+h\ell.
\end{aligned}
\]

Direct multiplication gives the two identities

\[
\boxed{\det(Q\tau_a\tau_b-I)
=x^2+u^2+\delta^2+xum
-E(uy-xk,uh-x\ell),}
\tag{3}
\]

\[
\boxed{\operatorname{tr}(Q\tau_a\tau_b)
=3-x^2-u^2+E(y,h)+E(k,\ell)
+m(C-\delta-xu).}
\tag{4}
\]

For (4), expand the two transvections and use

\[
\omega(a,Qa)=-x^2+E(y,h),\qquad
\omega(b,Qa)=C-\delta-xu.
\]

Formula (3) is a polynomial identity; the accompanying certificate checks it in eight independent variables by exact determinant expansion. In particular, its right side is not a sum of positive terms that could force \(xu=0\).

Every symplectic four-by-four characteristic polynomial is reciprocal. If (3) vanishes and \(t=\operatorname{tr}(Q\tau_a\tau_b)\), reciprocity gives

\[
\chi_{Q\tau_a\tau_b}(X)
=(X-1)^2\bigl(X^2-(t-2)X+1\bigr).
\tag{5}
\]

For integral matrices, the remaining unit-modulus condition is exactly \(t\in\{0,1,2,3,4\}\). These spectral conditions do not control the Jordan form or the primitive sign; both are checked separately in the example.

## Explicit mixed node

For every integer \(z\), take

\[
a_z=(3,z,1,0)^t,\qquad
b_z=(3,z-1,1,0)^t.
\tag{6}
\]

Their original coordinates are \((3,1,z+3,9)^t\) and \((3,1,z+2,9)^t\). They are primitive, satisfy (2), and obey

\[
\omega(a_z,r)=\omega(b_z,r)=3,\qquad
\omega(a_z,b_z)=-3.
\tag{7}
\]

Equations (3) and (4) give determinant zero and trace two. More explicitly, the inverse product seen at the fourth root puncture is

\[
P_z=(Q\tau_{a_z}\tau_{b_z})^{-1}
=\begin{pmatrix}
7-3z&9&-3&3\\
-z^2+4z-4&3z-5&2-z&z-2\\
2-z&3&-1&2\\
0&0&-1&1
\end{pmatrix}.
\tag{8}
\]

It satisfies

\[
\chi_{P_z}(X)=(X-1)^2(X^2+1),\qquad
\operatorname{rank}(P_z-I)=3.
\tag{9}
\]

For the rank assertion, the submatrix of \(P_z-I\) with rows \(1,3,4\) and columns \(2,3,4\) has determinant \(9\), independently of \(z\). With

\[
c_z=(3,z-2,0,0)^t,
\]

one has the stronger identity

\[
\boxed{P_z^4=I+2N_{c_z}.}
\tag{10}
\]

This is a positive conifold: \(S\log(P_z^4)=2(Jc_z)(Jc_z)^t\) is positive semidefinite of rank one. It therefore passes the [rank-one CY nilpotent sign criterion](period-node-sign.md#nilpotent-criterion) with the orientation required on the root.

The finite plane also has the allowed orientation. An eigenvector for eigenvalue \(i\) is

\[
\xi_z=
\left(\frac32(1-i),\ \frac{z-2}{2}(1-i),\ 1-i,\ 1\right)^t,
\qquad iS(\xi_z,\overline{\xi_z})=-2.
\tag{11}
\]

Thus \(-iS>0\) on this eigenline, so its outer \((3,0)\) weight in the period-action convention is \(c=1/4\). The necessary degree profile from the root reduction is consequently

\[
\operatorname{pardeg}E^{3,0}=\frac1{12},
\qquad \operatorname{pardeg}E^{2,1}=1.
\tag{12}
\]

These are compatible local data, not a constructed VHS.

The tuple is absolutely irreducible. Indeed,

\[
\det(a_z,Qa_z,Q^2a_z,Q^3a_z)=-9.
\tag{13}
\]

If a nonzero complex subspace is invariant under \(Q\) and \(\tau_{a_z}\), either it contains \(a_z\), in which case cyclicity makes it the whole space, or it is contained in \(a_z^\perp\). In the latter case \(Q\)-invariance makes it orthogonal to all four cyclic vectors, a contradiction. The local displacement ranks are \(3,1,1,3\), so the standard parabolic Euler formula also gives \(H^1_{\mathrm{par}}=0\) for this exact tuple.

## Actual braid

For \(z=0\), both vectors in (6) are in the simultaneous orbit of the original conifold pair \((s,r+s)\). In split coordinates that pair is

\[
s=(-3,-3,1,9)^t,\qquad r+s=(-3,-2,1,9)^t.
\]

Let \(W=\tau_w\), \(D=\tau_d\), and \(R=\tau_r\). The original image group contains \(R\), since \(SUV=R^{-1}\). The element

\[
M=R(WD)^3D^9\in H
\]

satisfies

\[
Ms=-a_0,\qquad M(r+s)=-b_0.
\tag{14}
\]

The signs do not change the corresponding transvections. Thus this example respects more than just the congruence invariants: its two peripheral matrices are simultaneously conjugate within \(H\) to two original peripheral matrices.

To upgrade (14) to an actual cut, use the Hurwitz convention \(H_i:(X,Y)\mapsto(Y,Y^{-1}XY)\), with moves read chronologically. Define the full twists

\[
Z_4=(H_2H_3H_4)^4,\qquad
Z_3=(H_3H_4)^3,\qquad
Z_5=(H_1H_2H_3H_4)^5.
\tag{15}
\]

Then the required word is

\[
\boxed{Z_4^{-9}Z_3^7Z_5^3H_4^{-1}H_3^{-1}.}
\tag{16}
\]

Here is why the first three segments give exactly (14). The last-four product is \(L=DSUV=DR^{-1}\). Thus \(Z_4^{-9}\) conjugates those four matrices by \(L^9=D^9R^{-9}\); it leaves \(D\) fixed because \([D,R]=I\). Their last-three product remains \(R^{-1}\). Therefore \(Z_3^7\) adds conjugation by \(R^7\), leaving the total transport on \(S,U,V\) equal to \(D^9R^{-2}\). Finally the full five-factor product is

\[
K=WDSUV=(WD)R^{-1}.
\]

The twist \(Z_5^3\) adds conjugation by \(K^{-3}=(WD)^3R^3\), since \((WD)^6=I\). This gives \(M\). On the finite plane \((WD)^3=-I\), while \(R\) acts on the complementary plane, so this final conjugation also leaves \(W,D\) fixed. All three stages fix \(Q=K^{-1}\).

Put \(A=\tau_{a_0}\), \(B=\tau_{b_0}\), and \(V'=\tau_{(3,-2,1,0)^t}\). After the first three segments the tuple is exactly \((W,D,A,B,V',Q)\). The last two moves give

\[
\bigl(W,D,(AB)V'(AB)^{-1},A,B,Q\bigr).
\tag{17}
\]

The first three conifolds therefore form an actual contiguous branch. Their product is

\[
C=W D(AB)V'(AB)^{-1}=Q^{-1}(AB)^{-1},
\qquad QCQ^{-1}=P_0.
\tag{18}
\]

The root retains the two peripheral matrices \(A,B\) and the original \(Q\). Its node is conjugate, with the required orientation, to (8). Equivalently, root Hurwitz moves put its tuple into the form \((Q,A,B,P_0)\). The complementary triple is independent because its vectors are \(w,d,e\), up to harmless sign, where \(e=(3,1,1,0)^t\). Its span has dimension three, and \((\omega(w,d),\omega(d,e),\omega(w,e))=(1,-1,0)\). This realizes the \(D=2\) row with pairing squares \(\{1,1,0\}\) in [the signed three-transvection classification](period-three-positive-node-sign.md#integral-small-trace), whose positive mixed node has outer weight \(1/4\). The certificate executes all 212 adjacent moves, so the argument does not rely solely on abstract image-group orbit membership.

## Direct kernel test

The [low-pairing root theorem](period-root-low-pair.md#root-theorem) gives a nontrivial root kernel whenever the retained pairing has absolute value at most two; its pairing-two case uses a rational cusp in the level-two transvection group. The present retained pairing has absolute value three. By (7), neither \([Q^6,\tau_{a_z}]\) nor \([Q^6,\tau_{b_z}]\) maps to the identity. The pair product has trace \(2-(-3)^2=-7\) on its span and has infinite order. More generally, for \(j=0,\ldots,5\) and every integer \(k\),

\[
\omega(a_z,Q^{6k+j}b_z)
=(-3,-11,-20,-30,-40,-49)_j-54k.
\tag{19}
\]

None is \(0\), \(\pm1\), or \(\pm2\): their residues modulo \(54\) are \(51,43,34,24,14,5\). Thus the full low-pairing theorem cannot supply the desired root kernel from a pair obtained just by \(Q\)-conjugating these two vectors. Equation (19) makes no assertion about more general conjugating words.

## Exact certificate

The [symbolic certificate](period-root-two-transvection.py) verifies the basis change, both general spectral identities, the entire integer family (8)–(13), all six residues in (19), and the simultaneous image-group transport (14). It also executes the braid (16), checks every resulting peripheral matrix, and verifies the preserved full product and node conjugacy. It makes no claim that these necessary data give a Hodge realization. Run it with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-root-two-transvection.py
```
