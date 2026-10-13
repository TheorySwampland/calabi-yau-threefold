# Coefficient chamber for two-plus-one sequential centers

Date: 2026-10-14. Status: a bound for both local weighted Gram matrices in one coefficient chamber, and a bounded-center reduction in the other chambers. A bound for the mixed gluing degree is not proved here.

## Setup

Use the [sequential-center format](k3-sequential-center.md) with two intersecting centers \(C_1,C_2\), blown up in that order, on the first Picard-one Fano block, and one center \(C_3\) on the second. Write \(J,H\) for the two anticanonical restrictions to the common K3 surface and put

\[
J^2=h,\qquad H^2=g,\qquad JH=t,
\qquad J+H=C_1+C_2+C_3.
\tag{1}
\]

Assume the three centers are independent and the first restriction image has rank three. Let

\[
\ell=aJ-b_1C_1-b_2C_2=\alpha H-\beta C_3
\tag{2}
\]

be the restriction of an actual ample divisor on both blocks. Thus

\[
a,\alpha,\beta,b_2>0,\qquad b_1>b_2.
\tag{3}
\]

The last inequality is the strict proximity inequality. Use the degree notation

\[
d_i=JC_i,\qquad e_i=HC_i,\qquad c_i=C_i^2,
\qquad k_{ij}=C_iC_j.
\tag{4}
\]

Every \(d_i,e_i\) is a positive integer, every \(c_i\) is an even integer at least \(-2\), and every \(k_{ij}\) is nonnegative. In particular \(k_{12}>0\). The Fano volumes \(h,g\) belong to finite sets and are at most \(64\).

## Coefficient identity

Solving (1)–(2) for \(J\) gives

\[
J=p_1C_1+p_2C_2+p_3C_3,
\qquad
H=(1-p_1)C_1+(1-p_2)C_2+(1-p_3)C_3,
\tag{5}
\]

where

\[
p_1=\frac{\alpha+b_1}{a+\alpha},\qquad
p_2=\frac{\alpha+b_2}{a+\alpha},\qquad
p_3=\frac{\alpha-\beta}{a+\alpha}.
\tag{6}
\]

Always \(p_1>p_2>p_3\). If \(\alpha\ge\beta\), then \(p_3\ge0\). If also \(a>b_1\), then

\[
0\le p_3<p_2<p_1<1.
\tag{7}
\]

Call (7) the convex coefficient chamber.

## Bound for an endpoint center

Suppose first that \(\alpha\ge\beta\). If \(a\le b_1\), positivity of \(J\ell\) gives \(d_1<h\). If \(a>b_1\), use (5), positivity of the degrees, and \(1-p_i\ge1-p_1\) to obtain

\[
h\ge p_1d_1,
\qquad
g\ge(1-p_1)H(C_1+C_2+C_3)=(1-p_1)(t+g).
\]

Consequently

\[
\boxed{d_1\le h+\frac{hg}{t}\le h+\sqrt{hg}\le128.}
\tag{8}
\]

The same bound holds in the \(a\le b_1\) case. Hodge index then gives

\[
-2\le c_1\le\frac{d_1^2}{h}\le h+2\sqrt{hg}+g\le256,
\tag{9}
\]

so the genus of the earlier first-block center is at most \(129\).

If \(\beta\ge\alpha\), positivity of \(H\ell\) instead gives

\[
e_3<\frac{\alpha}{\beta}g\le g.
\tag{10}
\]

In fact the opposite blowup \(Z=\operatorname{Bl}_{C_3}V_2\) is Fano. If \(L_2=\alpha\pi^*H-\beta E_3\) is its ample divisor, then

\[
-K_Z=\frac1\beta L_2+
\left(1-\frac\alpha\beta\right)\pi^*H
\tag{11}
\]

is ample, since it is the sum of an ample class and a nef class. Thus this whole chamber has bounded opposite local data, and the genus of \(C_3\) is at most \(32\).

## Local boundedness in the convex chamber

Assume (7). In addition to (8), the first identity in (5) gives

\[
h\ge p_3J(C_1+C_2+C_3)=p_3(h+t).
\]

The second identity then yields

\[
\boxed{e_3\le\frac{g}{1-p_3}
\le g+\frac{hg}{t}\le g+\sqrt{hg}\le128.}
\tag{12}
\]

Hence \((d_1,c_1)\) and \((e_3,c_3)\) range over finite sets. Moreover, for every center, either \(p_i\ge1/2\), giving \(d_i\le2h\), or \(p_i\le1/2\), giving \(e_i\le2g\). Thus all three genera are at most \(129\). The next argument also bounds the possibly large local degree \(d_2\).

Suppose to the contrary that a sequence has \(d_2\to\infty\). Pass to a subsequence on which \(h,g,d_1,c_1,e_3,c_3\) are fixed and normalize

\[
a+\alpha=1.
\]

Since \(h\ge p_2d_2\), one has \(p_2=O(d_2^{-1})\). Equations (3) and (6) imply

\[
0<\alpha<p_2,\qquad
0<b_2<p_2,\qquad 0\le p_3<p_2.
\tag{13}
\]

Also \(h+t=d_1+d_2+d_3\), so \(t\to\infty\). The inequality preceding (8) gives \(p_1\to1\). Therefore

\[
a\to1,\qquad b_1\to1,\qquad
\alpha,\beta,b_2\to0,
\qquad b_2=O(d_2^{-1}).
\tag{14}
\]

Meanwhile

\[
e_2\le\frac{g}{1-p_2}
\tag{15}
\]

is bounded. Hodge index bounds \(c_2\), and the Lorentzian intersection bound

\[
k_{23}\le
\frac{e_2e_3+
\sqrt{e_2^2-gc_2}\sqrt{e_3^2-gc_3}}{g}
\tag{16}
\]

bounds \(k_{23}\). Pass again to a subsequence on which these integral data are fixed. Put

\[
M=C_2+C_3-H=J-C_1.
\tag{17}
\]

Then the three numbers

\[
m=M^2=h-2d_1+c_1,
\qquad JM=h-d_1,
\qquad HM=e_2+e_3-g
\tag{18}
\]

are fixed. Another application of the intersection bound, now with \(J\), gives \(k_{12}=O(d_2)\).

The exact first-block cubic is

\[
\begin{aligned}
L_1^3={}&a^3h-3a(d_1b_1^2+d_2b_2^2)
+(d_1+c_1)b_1^3+(d_2+c_2)b_2^3\\
&+k_{12}b_2^2(3b_1-b_2).
\end{aligned}
\tag{19}
\]

Using (14), boundedness of \(c_2\), and \(k_{12}=O(d_2)\), every term involving \(C_2\) tends to zero. Since \(L_1^3>0\),

\[
m=\lim L_1^3\ge0.
\tag{20}
\]

By (8), the fixed integer \(d_1\) satisfies \(d_1\le h\). The class \(M\) is nonzero because \(J,C_1\) are independent. If \(m>0\), it is future timelike, and fixed values of \(M^2,JM,HM,J^2,H^2\) bound \(JH\) by Hodge index in \(M^\perp\), contradicting \(t\to\infty\). Hence \(m=0\). Since a nonzero isotropic class cannot be orthogonal to an ample class, (18) now gives \(JM>0\); thus \(M\) is future isotropic and

\[
HM>0.
\tag{21}
\]

Finally rewrite (2) as

\[
\ell=(a-b_1)J+b_1M-b_2C_2.
\]

The convex chamber has \(a-b_1>0\). Pairing with \(H\) and using (14) therefore gives

\[
H\ell\ge b_1HM-b_2e_2\longrightarrow HM>0.
\tag{22}
\]

But the opposite expression in (2) gives

\[
0<H\ell=\alpha g-\beta e_3\le\alpha g\longrightarrow0,
\tag{23}
\]

a contradiction. This proves boundedness of \(d_2\). Hodge index then bounds \(c_2\) and \(k_{12}\).

Therefore both local weighted Gram matrices

\[
\operatorname{Gram}(J,C_1,C_2),
\qquad \operatorname{Gram}(H,C_3)
\tag{24}
\]

range over finite sets throughout the convex coefficient chamber. This argument does not itself bound the mixed degree \(t=JH\).

## Remaining chamber

Outside the convex chamber, the preceding argument leaves two reductions. If \(\beta\ge\alpha\), the opposite block is Fano by (11), with bounded opposite curve data. If \(\alpha>\beta\) and \(a\le b_1\), the earlier first-block center satisfies \(d_1<h\); positivity of the effective surface \(E_1\) also gives

\[
0<L_1^2E_1=2ab_1d_1-b_1^2(d_1+c_1)-b_2^2k_{12},
\]

and hence \(c_1<d_1\). In the smaller chamber \(a\le b_2\), positivity of \(J\ell\) directly gives \(d_1+d_2<h\), so the first local Gram matrix is bounded there too. Therefore any escape of the first local degree must satisfy \(b_2<a\). This last inequality also follows automatically in the opposite-Fano chamber: the ample class \(H-C_3\) gives \(d_1+d_2=J(J+H-C_3)>h\).

These reductions do not settle simultaneous local boundedness and a mixed gluing-degree bound in the remaining chambers.
