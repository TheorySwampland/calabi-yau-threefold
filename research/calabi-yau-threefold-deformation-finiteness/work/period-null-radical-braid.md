# An actual null-radical four-conifold cut

Date: 2026-10-14. Status: an explicit Hurwitz braid and exact matrix identities. The original five-conifold tuple admits an actual four-puncture cut whose common fixed line is the null line \(\mathbf R(r+d)\). Inside that branch an actual three-puncture collar has regular-unipotent, or MUM, Jordan type. Its rank-two semisimplification has a positive rank-one boundary and admits no further quasi-unipotent pair cut, even after an internal braid.

These are statements about the marked representation and topological cuts. They do not construct a polarized rank-four degeneration, establish the required independent normalizations, or prove compatible Hodge gluing.

## Coordinate

Use the split basis \((p,r,w,d)\) and conventions of [the mixed-root construction](period-root-two-transvection.md#split-coordinate):

\[
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}
\oplus\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad \omega(u,v)=u^tJv,
\qquad \tau_v=I+vv^tJ.
\]

The original vectors are

\[
w=(0,0,1,0)^t,\qquad d=(0,0,0,1)^t,
\qquad r=(0,1,0,0)^t,\qquad s=(-3,-3,1,9)^t.
\]

Write \(W=\tau_w\), \(D=\tau_d\), \(R=\tau_r\), and \((S,U,V)=(\tau_s,\tau_{s+r},\tau_{s+2r})\). Then

\[
SUV=R^{-1},\qquad [W,R]=[D,R]=I,
\qquad Q=(WDSUV)^{-1}.
\tag{1}
\]

The braid below acts only on the five conifold strands, leaving \(Q\) fixed.

## Block conjugation

Read moves chronologically, with

\[
H_i:(X,Y)\longmapsto(Y,Y^{-1}XY).
\tag{2}
\]

A full twist \((H_i\cdots H_{j-1})^{j-i+1}\) conjugates every factor in that consecutive block by the inverse of its block product. In particular, set

\[
Z_4=(H_2H_3H_4)^4,\qquad Z_3=(H_3H_4)^3.
\]

The chronological segment \(Z_4^{-7}Z_3^7\) conjugates \((S,U,V)\) by \(D^7\), while leaving \(W,D\) unchanged: the first twist contributes \((DR^{-1})^7=D^7R^{-7}\), and the second contributes \(R^7\).

Next apply \(H_2H_3H_4\). This moves \(D\) to the right of the triple without altering the triple; its transported value is still \(D\), because its conjugating block product is \(R^{-1}\). The order is now \((W,S',U',V',D)\). On these positions the segment

\[
(H_3^{-1}H_2^{-1}H_1^{-1})^4(H_2H_3)^3
\]

conjugates the triple by \(W\) and leaves \(W,D\) unchanged. The first factor contributes \(WR^{-1}\), and the second contributes \(R\). Finally \(H_4^{-1}H_3^{-1}H_2^{-1}\) returns \(D\) to its second position, again without changing the triple.

Consequently the complete 150-move word is

\[
\boxed{
(H_4^{-1}H_3^{-1}H_2^{-1})^{28}
(H_3H_4)^{21}
(H_2H_3H_4)
(H_3^{-1}H_2^{-1}H_1^{-1})^4
(H_2H_3)^3
(H_4^{-1}H_3^{-1}H_2^{-1}).
}
\tag{3}
\]

It sends the original five vectors exactly to

\[
\boxed{(w,d,t,t+r,t+2r),\qquad
t=WD^7s=(-3,-3,3,2)^t.}
\tag{4}
\]

Thus this construction uses the retained \(w\)-strand essentially. A braid confined to the original last four strands would preserve their span and its radical \(\mathbf R(r+3d)\), so it could not produce the new radical.

## Null branch

The final four-conifold branch has span

\[
F=\langle d,t,r\rangle=(r+d)^\perp,
\qquad \operatorname{rad}(F)=\mathbf Rk,
\qquad k=r+d.
\tag{5}
\]

Its product is unchanged:

\[
P=D\tau_t\tau_{t+r}\tau_{t+2r}=DR^{-1}
=I+N_d-N_r.
\tag{6}
\]

Here \(N_v=vv^tJ\), so \((P-I)^2=0\) and \(\operatorname{rank}(P-I)=2\). For a vector \(v=(x,z,y,h)^t\in F\), one has \(x+y=0\), and therefore

\[
(P-I)v=xr-yd=x(r+d)=xk.
\tag{7}
\]

Hence the branch node acts as the identity on \(F/\mathbf Rk\). This is the null-radical case: the rank-two boundary disappears on the middle quotient, even though its original rank-four matrix has rank-two displacement. Every branch factor fixes \(k\), and its rank-four semisimplification is the rank-two quotient \(F/\mathbf Rk\) plus two trivial rank-one factors.

## Nested collar

The first three displayed branch factors form a contiguous subbranch with product

\[
C=D\tau_t\tau_{t+r}
=\begin{pmatrix}
4&-9&-6&9\\
5&-11&-8&12\\
-3&9&7&-9\\
1&-3&-3&4
\end{pmatrix}.
\tag{8}
\]

Direct calculation gives

\[
\chi_C(X)=(X-1)^4,
\qquad \operatorname{rank}(C-I)^j=(3,2,1,0)_j
\quad(1\le j\le4),
\qquad (C-I)^3=9N_k.
\tag{9}
\]

Thus the actual rank-four collar has regular-unipotent Jordan type. This statement alone does not supply a polarized limiting mixed Hodge structure.

On \(F/\mathbf Rk\), one has \(r=-d\). The three conifold directions become \((d,t,t-d)\). Equation (6), whose image on this quotient is the identity, gives

\[
\boxed{\overline C^{-1}=\tau_{t-2d}.}
\tag{10}
\]

The boundary as seen from this rank-two triple component is consequently a positive transvection. It has rank one; it is not a regular-unipotent rank-four boundary after semisimplification.

There is also an obstruction to further pair cuts within this rank-two component. On its invariant lattice

\[
L=\mathbf Zd+\mathbf Zt,\qquad \omega(d,t)=-3,
\]

the four peripheral directions \(d,t,t-d,t-2d\) reduce to the four distinct lines of \(\mathbf P^1(\mathbf F_3)\). Every peripheral transvection, and thus every transport word, acts as the identity on \(L/3L\). Two directions belonging to distinct peripheral markings therefore remain independent modulo three after arbitrary independent transport. Their intersection is a nonzero multiple of three, so

\[
|\omega(u,v)|\ge3,\qquad
\operatorname{tr}(\tau_u\tau_v)=2-\omega(u,v)^2\le-7.
\tag{11}
\]

Every essential pair cut on the four-punctured rank-two component has such a product up to conjugation and inversion. Its spectrum is therefore not on the unit circle. This excludes further quasi-unipotent pair cuts of that quotient component; it does not establish the existence of the parent rank-four degeneration.

## Certificate

The [exact certificate](period-null-radical-braid.py) executes (3), checks preservation of the full product after every adjacent move, and checks the exact final vectors, the branch span and radical, (6)–(10), and the four distinct residue lines used in (11). Run it with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-null-radical-braid.py
```
