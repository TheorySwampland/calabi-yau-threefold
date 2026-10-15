# Exclusion of the line and section endpoint

Date: 2026-10-16. Status: the remaining endpoint in the [late-center pencil limit](k3-late-center-pencil-limit.md) is excluded. Consequently the first local weighted Gram matrix is bounded in the residual chamber \(\alpha\ge\beta,\ a\le b_1\). This statement does not by itself bound the opposite local data or the mixed gluing degree.

## Endpoint data

Suppose, for contradiction, that the later first-block center has unbounded degree in this residual chamber. The preceding pencil-limit argument, its weighted-genus identity, and the residual endpoint arithmetic reduce to the following case.

The first original threefold is \(\mathbf P^3\), with hyperplane restriction \(P\) and anticanonical restriction \(J=4P\). The earlier center \(C_1\) is a line. The integral nef class

\[
F_0=P-C_1
\]

is an elliptic pencil, and \(F_0C_2=1\). Thus the smooth later center \(C_2\) maps with degree one to the pencil base \(\mathbf P^1\), so \(C_2\) is rational. Write

\[
n=PC_2,\qquad n\longrightarrow\infty.
\]

The relevant intersections are

\[
P^2=4,\qquad C_1^2=C_2^2=-2,\qquad
C_1C_2=n-1,\qquad F_0C_1=3,\qquad F_0C_2=1.
\tag{1}
\]

Normalize the first ample divisor to have original anticanonical coefficient one:

\[
\ell=J-pC_1-qC_2=\alpha H-\beta C_3,
\qquad \alpha\ge\beta>0.
\tag{2}
\]

Use the endpoint variables

\[
p=4-qT,\qquad T=1+x,\qquad
b=\beta/q,\qquad v=(\alpha-\beta)/q,\qquad A=b+v=\alpha/q.
\tag{3}
\]

The pencil-limit argument gives

\[
q\to0,\qquad qn\to8,\qquad
x>0,\qquad x=O(q),\qquad b,v=O(q).
\tag{4}
\]

Put \(Q=\ell^2\). Positivity on the opposite exceptional divisor gives

\[
0<Q<g\alpha^2=gq^2A^2,
\qquad g=H^2\le64.
\tag{5}
\]

In particular \(Q=O(q^4)\).

## A sharper coefficient bound

Here is the specialization of the weighted-genus estimate needed below. Its nonnegative expression is

\[
\mathcal E=
4(T^2-1)+(2b+v)(12T-4)+32b(b+v).
\tag{6}
\]

The exact weighted identity in the pencil-limit note has remainder tending to \(12\). Its left side, divided by \(q^2\), is

\[
v(T+3b)C_3^2+(3-T)(1+b+v)C_2^2.
\]

Since \(C_2^2=-2\) and \(C_3^2\ge-2\), its lower limit is at least \(-4\). The coefficient of \(\mathcal E/q\) tends to \(-6\). Therefore

\[
\limsup\frac{\mathcal E}{q}\le\frac83,
\qquad
\boxed{\limsup\frac{x}{q}\le\frac13.}
\tag{7}
\]

The second assertion follows from \(\mathcal E\ge4(T^2-1)=8x+4x^2\).

The K3 square gives the exact identity

\[
qn=12-\frac4T-q\left(T-1+\frac1T\right)-\frac{Q}{2Tq}.
\tag{8}
\]

The first-block sequential cubic, after substituting (8), is

\[
L_1^3=
\frac{q^2x^2}{T}
\left[12x-q(2T^2+T+3)\right]
+\frac{3qx}{2T}Q.
\tag{9}
\]

By (7), the bracket is at most \(-q\) for all sufficiently large terms of the sequence. Since \(L_1^3>0\) and \(x>0\), equations (5) and (9) imply

\[
\boxed{x\le\frac{3Q}{2q^2}\le\frac{3g}{2}A^2.}
\tag{10}
\]

This estimate controls the possibility that \(x\) is much smaller than \(q\).

## Even degree

Suppose first that \(n\) is even along a subsequence. Define

\[
R=C_1-C_2+\frac n2F_0.
\]

Then \(R^2=-2\) and \(F_0R=2\). Riemann–Roch on the K3 surface makes one of \(R,-R\) effective. Nefness of \(F_0\) and \(F_0R>0\) exclude effectivity of \(-R\), so \(R\) is effective.

Equations (1)–(3) and (8) give

\[
\ell R=
\frac{6x^2}{T}
-\frac{q(T^3-2T^2+6T-3)}{2T}
+\frac{(3-T)Q}{4Tq}.
\tag{11}
\]

By (4)–(5), this equals \(-q+O(q^2)\), hence is negative for sufficiently large \(n\). This contradicts ampleness of \(\ell\).

## Odd degree

It remains to consider odd \(n\). Define

\[
K=C_1-C_2+\frac{n+1}{2}F_0.
\tag{12}
\]

Now \(K\) is integral, \(K^2=0\), and \(F_0K=2\). As above, Riemann–Roch and nefness of \(F_0\) show that \(K\) is effective. It is a nonzero future isotropic class; no nefness assertion for \(K\) is needed.

Its exact pairing with the common ample class is

\[
\ell K=
\frac{x^2}{T}\left[6+\frac{q(3-T)}2\right]
+\frac{(3-T)Q}{4Tq}.
\tag{13}
\]

By (5), (10), and \(A=O(q)\),

\[
0<\frac{K\ell}{\alpha}
\le C\left(\frac{x^2}{qA}+A\right)
\le C\left(\frac{A^3}{q}+A\right)
\longrightarrow0.
\tag{14}
\]

The normal-matching relation is

\[
s=J-C_1-C_2=C_3-H.
\]

A direct calculation from (1), (12) gives

\[
KC_1=\frac{n+1}{2},\qquad
KC_2=\frac{3(n+1)}2,\qquad KF_0=2,
\]

and hence

\[
\boxed{Ks=8,\qquad KC_3=KH+8.}
\tag{15}
\]

Set \(\lambda=\beta/\alpha\in(0,1]\). Since \(H\) is integral ample and \(K\) is integral nonzero future isotropic, \(KH\) is a positive integer. Therefore

\[
0<\frac{K\ell}{\alpha}
=(1-\lambda)KH-8\lambda
\ge1-9\lambda.
\tag{16}
\]

Equations (14)–(16) show that \(\lambda\ge1/10\) for all sufficiently large terms. Positivity of \(H\ell\) now gives

\[
e_3=HC_3<\frac g\lambda\le10g\le640.
\tag{17}
\]

Thus the opposite center degree is bounded along the hypothetical escaping sequence.

This contradicts normal matching. On the first side, (1) gives

\[
s^2=(J-C_1-C_2)^2=50-6n\longrightarrow-\infty.
\tag{18}
\]

On the opposite side, smoothness of \(C_3\) gives \(C_3^2\ge-2\), so

\[
s^2=(C_3-H)^2=g-2e_3+C_3^2
\ge g-2e_3-2,
\tag{19}
\]

which is bounded below by (17). This contradiction excludes odd \(n\) as well.

Both parities are impossible. Therefore the later first-block center degree cannot escape. Together with the earlier-center bound and Hodge index, this proves finiteness of the first local weighted Gram data in the residual coefficient chamber \(\alpha\ge\beta,\ a\le b_1\).
