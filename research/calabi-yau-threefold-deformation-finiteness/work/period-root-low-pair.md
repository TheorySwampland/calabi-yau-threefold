# A low retained pairing gives the four-point root its own kernel

Date: 2026-10-14. This addresses the remaining four-puncture root in [the constant-side tree analysis](period-constant-root-pair.md#remaining-root). If its two retained conifold vectors have symplectic pairing of absolute value at most two, its representation has a nontrivial kernel in the root's own fundamental group. The maximal-middle-Higgs obstruction then excludes a positive-outer-energy CY-type realization of that root.

The pairing-two case does not require either retained vector to be orthogonal to the original \(r\). A genuine eleven-move braid below produces a MUM node and two retained vectors with nonzero first coordinates; the new argument still supplies an explicit root kernel. Thus merely testing the two original retained vectors would miss an actual case.

## Root theorem

Keep the fixed mixed matrix \(Q\), with

\[
Q^6=\tau_r^6=I+6N_r,\qquad r=f_1,
\qquad N_v=vv^tJ.
\]

Let a four-punctured sphere have the three free peripheral generators \(q,a,b\), represented by \(Q,\tau_v,\tau_w\); the fourth peripheral matrix is determined by their product, with the appropriate cyclic order. Assume \(v,w,r\) are rational, \(\omega(v,w)\) is integral, and the two transvections are positive. Then

\[
\boxed{|\omega(v,w)|\le2\quad\Longrightarrow\quad
\ker\rho\ne\{1\}.}
\tag{1}
\]

The pairing is integral for the prescribed transported conifold vectors. Also, without any bound on this pairing, either equality \(\omega(r,v)=0\) or \(\omega(r,w)=0\) already supplies the nontrivial kernel word \([q^6,a]\) or \([q^6,b]\).

For pairing zero, use \([a,b]\). For pairing \(\pm1\), the product \(\tau_v\tau_w\) has order six on their symplectic plane and acts identically on its orthogonal complement; hence \((ab)^6\) is a nontrivial kernel word. It remains to prove (1) when the pairing is \(\pm2\).

Changing the sign of a vanishing vector leaves its transvection unchanged, so take \(\omega(v,w)=2\). On \(E=\langle v,w\rangle\), the two generators are

\[
U=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
V=\begin{pmatrix}1&0\\-2&1\end{pmatrix}.
\tag{2}
\]

They act identically on \(E^\perp\). The elementary cusp property needed below is

\[
\text{every rational line in }E\text{ is fixed by a nonidentity unipotent
element of }\langle U,V\rangle.
\tag{3}
\]

Here is a direct proof, avoiding any assertion about an arbitrary higher-level two-parabolic group. For a primitive integer pair \((p,q)\), multiplication by powers of \(U\) and \(V\) subtracts arbitrary even multiples of one coordinate from the other. If \(|p|\ge|q|>0\), choose such a subtraction with \(|p'|\le|q|\); unless the absolute values are equal, the maximum decreases. Equality forces \(|q|=1\) by primitivity. Repeating, and doing the symmetric operation when \(|q|>|p|\), reduces the line to one of

\[
\mathbf Re_1,\qquad \mathbf Re_2,\qquad
\mathbf R(e_1+e_2).
\]

The first two are fixed by \(U\) and \(V\), respectively. The third is fixed by the nonidentity unipotent

\[
(UV)^2=\begin{pmatrix}5&-4\\4&-3\end{pmatrix}.
\]

Conjugating one of these three elements back proves (3). This is the familiar rational-cusp property of the level-two group, but the argument above supplies everything required here.

If \(E\subset r^\perp\), either original transvection already commutes with \(Q^6\). Otherwise

\[
\ell=E\cap r^\perp
\]

is a rational line. By (3), there is a nonidentity unipotent \(h\in\langle\tau_v,\tau_w\rangle\) whose image line is \(\ell\). It has the form \(I+cN_z\), for \(0\ne z\in\ell\) and \(c\ne0\), and therefore commutes with \(Q^6\). Choose a word \(h(a,b)\) representing it. The word

\[
[q^6,h(a,b)]
\tag{4}
\]

is nontrivial in the free group on \(q,a,b\): the nonempty word \(h(a,b)\) uses only the other two generators and cannot commute with \(q^6\). Its monodromy is the identity, proving (1).

## Consequence for the surviving Hodge profile

The surviving positive-outer-energy root in the [previous note](period-constant-root-pair.md#remaining-root) has \(H^1_{\mathrm{par}}=0\) and an isomorphic middle logarithmic Higgs arrow. Passing to a finite cover removes its outer finite parts without changing that property. The [Filip kernel obstruction](period-higgs-kernel.md#primary-theorem-and-a-kernel-consequence) therefore rules out (4), just as it rules out the simpler kernel words above.

Consequently any still-unexcluded positive-outer-energy root must satisfy all three conditions

\[
\boxed{|\omega(v,w)|\ge3,\qquad
\omega(r,v)\ne0,\qquad\omega(r,w)\ne0.}
\tag{5}
\]

One can strengthen (5) by applying the same test to any two positive transvections already known to lie in the root group. For example, a conjugate of \(\tau_w\) by a power of \(Q\) or by a word in the two original transvections is still a positive transvection. A small pairing of such a pair, together with the corresponding free-group nontriviality check, may expose additional kernels. No general claim that such a pair always exists is made.

## A genuine braid with neither retained vector orthogonal to \(r\)

Start with the five conifold vectors

\[
(w,d,s,r+s,2r+s)
\]

and the fixed \(Q\). For an adjacent pair use

\[
H_i:(x,y)\longmapsto\bigl(y,x+\omega(x,y)y\bigr),
\qquad
H_i^{-1}:(x,y)\longmapsto\bigl(y+\omega(x,y)x,x\bigr).
\]

The signs of individual vectors may be changed after a move, since the matrices are unchanged. Read the following word chronologically, with one-based adjacent indices:

\[
H_2^{-1},\ H_3,\ H_2^{-5},\ H_3,\ H_4^2,\ H_3.
\tag{6}
\]

After normalizing the sign of each vector so its first nonzero entry is positive, the tuple is

\[
\begin{aligned}
u_1&=(0,1,3,0)^t,\\
u_2&=(3,-1,5,6)^t,\\
u_3&=(3,-1,3,6)^t,\\
v&=(24,-8,20,43)^t,\\
w'&=(30,-10,25,54)^t.
\end{aligned}
\tag{7}
\]

The first three vectors are independent. Their pairings are

\[
\omega(u_1,u_2)=-3,\quad
\omega(u_2,u_3)=-6,\quad
\omega(u_1,u_3)=-3.
\]

Their product \(P=\tau_{u_1}\tau_{u_2}\tau_{u_3}\) is regular unipotent. In fact

\[
\chi_P(X)=(X-1)^4,\qquad
\operatorname{rank}(P-I)=3,
\qquad
(P-I)^3=36N_{(0,1,2,0)^t}.
\tag{8}
\]

The cubic primitive form for the root orientation \(P\) is positive, so this node passes the local MUM sign test. The root tuple is \((P,\tau_v,\tau_{w'},Q)\), and the full product is one because (6) is an actual Hurwitz word. Both retained vectors have nonzero first coordinate, so neither commutes directly with \(Q^6\).

Nevertheless,

\[
\omega(v,w')=-2,\qquad
5v-4w'=-d.
\]

Put \(A=\tau_v\), \(B=\tau_{w'}\), and \(G=(AB)^2\). The exact identities are

\[
Gv=-d,\qquad GAG^{-1}=D,
\qquad [Q^6,D]=I.
\tag{9}
\]

Thus this particular four-point root has the explicit nontrivial kernel word

\[
\left[q^6,(ab)^2a(ab)^{-2}\right].
\tag{10}
\]

The example proves that the direct orthogonality test is insufficient even for a genuine transported triple with the correct MUM sign. It also illustrates why the root's own transvection subgroup provides more information than its two named vanishing vectors.

## Verification and scope

The [new exact certificate](period-root-low-pair.py) executes precisely the eleven moves (6), verifies the unchanged five-factor product, checks (7)–(9), and checks the displayed level-two matrices. Run from the repository root:

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-root-low-pair.py
```

This excludes a class of roots and one explicit actual braid. The [mixed-root construction](period-root-two-transvection.md) supplies a genuine braid with retained pairing \(-3\), neither vector orthogonal to \(r\), and a correctly signed fourth-order mixed node. Thus actual braid membership and the local polarized node data do not force the low-pairing hypothesis. The [signed-triple classification](period-three-positive-node-sign.md) further restricts the remaining root node types, but no bound on the original parameter \(n\) follows yet.
