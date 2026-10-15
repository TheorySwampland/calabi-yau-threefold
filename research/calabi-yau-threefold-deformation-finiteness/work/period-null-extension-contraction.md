# The extension residue and its contraction at the actual MUM collar

Date: 2026-10-16. Status: exact algebra for the terminal triple in [the actual null-radical braid](period-null-radical-braid.md). Its first extension is locally split at the three conifold punctures and has a nonzero residue at the fourth puncture. The square of that residue determines the highest nilpotent term. A symplectic conjugation contracts this term arbitrarily fast while preserving every character value and keeping the positive rank-one quotient boundary fixed.

The construction concerns representations and their integral lattices. It does not produce a period map, an admissible normal function, or a polarized degeneration with a prescribed plumbing parameter.

## Adapted basis

Keep the split basis \((p,r,w,d)\), the form \(J=J_2\oplus J_2\), and \(\tau_v=I+vv^tJ\). The exact terminal triple is

\[
(T_0,T_1,T_2)=(\tau_d,\tau_t,\tau_{t+r}),
\qquad t=(-3,-3,3,2)^t,
\qquad k=r+d.
\]

Use the integral symplectic basis

\[
\mathcal B=(k,e,f,\ell)=(r+d,d,p-w,-p).
\]

Its form, with block sizes \((1,2,1)\), is

\[
\Omega=\begin{pmatrix}0&0&1\\0&J_2&0\\-1&0&0\end{pmatrix},
\qquad J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{1}
\]

The three conifold vectors have coordinates \(z_i=(a_i,v_i,0)^t\), where

\[
(a_0,a_1,a_2)=(0,-3,-2),\qquad
v_0=\binom10,\quad v_1=\binom5{-3},\quad v_2=\binom4{-3}.
\tag{2}
\]

In particular \(v_0-v_1+v_2=0\). Every transvection in this parabolic has the explicit form

\[
T(a,v)=
\begin{pmatrix}
1&a v^tJ_2&a^2\\
0&I+vv^tJ_2&a v\\
0&0&1
\end{pmatrix}.
\tag{3}
\]

It fixes \(k\) and preserves \(F=k^\perp\). Write \(E=F/\mathbf Rk\); the three quotient matrices \(A_i=I+v_iv_i^tJ_2\) are independent of the scalars \(a_i\).

## First extension

Allow \(a=(a_0,a_1,a_2)\) to vary while keeping the three \(v_i\) fixed. Restricting (3) to \(F\) gives the extension

\[
0\longrightarrow\mathbf Rk\longrightarrow F\longrightarrow E\longrightarrow0.
\tag{4}
\]

Each of the three peripheral extensions is locally split: its upper row \(a_iv_i^tJ_2\) lies in the row image of \(A_i-I\). A simultaneous splitting is a row \(h\in E^*\) satisfying

\[
h v_i=a_i\qquad(i=0,1,2).
\tag{5}
\]

Since \(v_0,v_1\) are independent and \(v_0-v_1+v_2=0\), such a row exists exactly when

\[
\boxed{\eta=a_0-a_1+a_2=0.}
\tag{6}
\]

More generally, the space of extensions locally split at these three punctures, modulo global splittings, is one-dimensional over \(\mathbf R\), with coordinate \(\eta\). Indeed, all locally split upper rows have the form in (3), and changing the splitting adds \((hv_0,hv_1,hv_2)\) to \(a\). These form exactly the kernel of the functional in (6). This assertion is over \(\mathbf R\), not a classification of integral extension classes.

The actual triple has \(\eta=1\). For example, the first two equations in (5) force \(h=(0,1)\), whereas the last would require \(h=(0,2/3)\).

Let \(C=T_0T_1T_2\), and let \(D=C^{-1}\) be the fourth peripheral matrix. Its quotient is

\[
\overline D=I+9N_q,
\qquad q=\binom1{-1},\qquad N_q=qq^tJ_2.
\tag{7}
\]

The upper row \(\alpha_D\) of \(D|_F\) satisfies

\[
\alpha_D=(-3a_1+6a_2,\,-a_0-2a_1+5a_2),
\qquad \alpha_Dq=\eta.
\tag{8}
\]

Because \(q\) spans \(\ker(\overline D-I)\), this last scalar is precisely the boundary obstruction to a local splitting. Changing the splitting adds a row of \(\overline D-I\), which annihilates \(q\). Requiring a local splitting at all four punctures imposes \(\eta=0\), so the resulting parabolic extension space is zero. The actual extension therefore does **not** lie in the class of extensions with zero local residue at every puncture. In particular its existence is not an assertion of a parabolic normal-function class.

## Local cubic identity

This boundary calculation has a general symplectic form. Suppose a unipotent matrix fixes \(k\) and, in the splitting (1), has blocks

\[
M=\begin{pmatrix}1&\alpha&\beta\\0&A&\gamma\\0&0&1\end{pmatrix},
\qquad A=I+\mu N_q,\quad q\ne0.
\tag{9}
\]

Symplecticity gives \(\gamma=AJ_2\alpha^t\). Put

\[
\delta=\alpha q.
\]

Equivalently, for any lift \(\widetilde q\in F\),

\[
(M-I)\widetilde q=\delta k.
\tag{10}
\]

This description is independent of the lift. With \(H=A-I\), one has \(H^2=0\) and

\[
\alpha H\gamma
=\mu(\alpha q)(q^tJ_2\gamma)
=-\mu\delta^2.
\]

Block multiplication therefore proves

\[
\boxed{(M-I)^3=-\mu\delta^2N_k.}
\tag{11}
\]

The central entry \(\beta\) does not occur. Moreover \(\delta=0\) implies \((M-I)^2=0\): the potentially nonzero blocks of the square are \(\mu\delta q^tJ_2\), \(-\mu\delta q\), and \(-\mu\delta^2\). If \(\mu\ne0\), regular-unipotent Jordan type is thus equivalent to a nonzero first-extension residue \(\delta\).

For the family (3), equations (7)–(8) give the exact identity

\[
\boxed{(D-I)^3=-9\eta^2N_k.}
\tag{12}
\]

In particular the actual triple has \((D-I)^3=-9N_k\). Also \((\log D)^3=(D-I)^3\), since \((D-I)^4=0\).

## Symplectic contraction

For \(\varepsilon>0\), take the Levi scaling

\[
G_\varepsilon=\operatorname{diag}(\varepsilon,I_2,\varepsilon^{-1})
\tag{13}
\]

in the basis \(\mathcal B\). It is symplectic and satisfies

\[
G_\varepsilon T(a_i,v_i)G_\varepsilon^{-1}
=T(\varepsilon a_i,v_i).
\tag{14}
\]

The first-extension blocks have weight one, and the central block has weight two. These weights follow from the isotropic-line flag and the reciprocal symplectic weights of \(k\) and \(\ell\); choosing a splitting does not produce a lower bound on their sizes.

For the actual triple the fourth peripheral matrix becomes

\[
D_\varepsilon=
\begin{pmatrix}
1&-3\varepsilon&-4\varepsilon&5\varepsilon^2\\
0&10&9&-13\varepsilon\\
0&-9&-8&12\varepsilon\\
0&0&0&1
\end{pmatrix}.
\tag{15}
\]

Consequently

\[
D_\varepsilon\longrightarrow
\operatorname{diag}(1,I+9N_q,1)
=\tau_{(0,3,-3,0)^t},
\qquad
(D_\varepsilon-I)^3=-9\varepsilon^2N_k.
\tag{16}
\]

The limiting boundary is a positive rank-one transvection with a fixed nonzero quotient coefficient. For every positive \(\varepsilon\), all three matrices are simultaneously conjugate to the exact original triple. Thus the trace and characteristic polynomial of **every group word** are unchanged. In fact all families (3), even at \(\eta=0\), have the same word characters because their diagonal blocks are always \((1,A_i,1)\).

The exact character therefore supplies no lower bound on the cubic nilpotent term. Substituting any positive function \(\varepsilon(s)\to0\) gives its decay rate \(9\varepsilon(s)^2\) in (16). No relation between \(s\) and a geometric collar length is asserted.

## Integral anchor

Let \(\Lambda\) be the original symplectic lattice and put \(\Lambda_\varepsilon=G_\varepsilon\Lambda\). The conjugated representation is integral on the symplectic unimodular lattice \(\Lambda_\varepsilon\). Its marked invariant vector

\[
k_\varepsilon=G_\varepsilon k=\varepsilon k
\]

is still primitive in that lattice. Relative to \(k_\varepsilon\), the integral boundary residue remains \(1\), and (16) is simply

\[
(D_\varepsilon-I)^3=-9N_{k_\varepsilon}.
\tag{17}
\]

Primitivity and an integral residue therefore do not prevent contraction in independently normalized real frames: a symplectic unimodular lattice can have an arbitrarily short primitive vector. This does not contradict the lower bound for nonzero integral vectors in one fixed Euclidean lattice.

Conversely, if an additional normalization really requires \(Gk=k\), then

\[
\bigl(GDG^{-1}-I\bigr)^3=-9N_k
\]

cannot shrink. More generally, controlling the norm of the transported primitive vector controls this term exactly. Such a metric normalization is extra information beyond the integral marked local system or its character.

## Certificate

The [new symbolic certificate](period-null-extension-contraction.py) checks the adapted basis, the three parabolic lifts, the one-dimensional extension obstruction and boundary residue, the general identity (11), the symplectic contraction, and its fixed positive quotient boundary. It does not rerun the braid certificate or search for a kernel word.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-null-extension-contraction.py
```
