# Bound for the earlier center in every coefficient chamber

Date: 2026-10-14. Status: a degree and genus bound for the earlier of two sequential centers in every coefficient chamber, and a complete local-data and gluing-degree bound when \(\beta\ge\alpha\) and \(a>b_1\).

## Setup

Use the notation of the [coefficient-chamber argument](k3-two-plus-one-coefficient-chamber.md). Thus \(J,H\) are the two integral ample anticanonical restrictions to the common K3 surface, \(C_1,C_2\) are the ordered first-block centers, and \(C_3\) is the opposite center. Write

\[
J^2=h,\qquad H^2=g,\qquad
J+H=C_1+C_2+C_3,
\]

and let a common ample restriction be

\[
\ell=aJ-b_1C_1-b_2C_2=\alpha H-\beta C_3,
\qquad a,\alpha,\beta,b_2>0,\quad b_1>b_2.
\tag{1}
\]

Assume the independent-center, rank-three first restriction format. In particular \(H,C_3\) are independent: the rank-one opposite case is excluded in the [rank argument](k3-two-plus-one-rank-bound.md). The Fano volumes \(h,g\le64\) range over finite sets.

The coefficient-chamber argument already proves

\[
JC_1\le h+\sqrt{hg}\le128
\tag{2}
\]

whenever \(\alpha\ge\beta\). It remains to treat \(\beta\ge\alpha\).

## A lower bound for the common pairing

Suppose \(\beta\ge\alpha\), and rescale (1) so that \(\alpha=1\). Put

\[
r=\beta\ge1,\qquad T=C_3,\qquad
e=HT,\qquad f=T^2,\qquad N=H-T.
\tag{3}
\]

The opposite blowup \(Z=\operatorname{Bl}_{T}V_2\) is Fano. Indeed, if \(D_r=\pi^*H-rE\) is the actual ample divisor, then

\[
-K_Z=\frac1rD_r+\left(1-\frac1r\right)\pi^*H
\tag{4}
\]

is ample. Hence its restriction \(N\) is integral ample, and

\[
G=N^2=g-2e+f>0,\qquad 1\le e<g,\qquad -2\le f<e.
\tag{5}
\]

For the last two strict inequalities, intersect \((-K_Z)^2\) with the effective surfaces \(\pi^*H\) and \(E\), respectively. Their values are \(g-e\) and \(e-f\). Thus \((g,e,f)\) ranges over a finite set. Independence and Hodge index give \(e^2>gf\).

There is a constant \(u>0\), depending only on these finite local data and the finite set of \(h\), such that

\[
\boxed{J(H-rT)\ge u}
\tag{6}
\]

for every integral ample \(J\) with \(J^2=h\) and every actual ample \(D_r\) with \(r\ge1\). In particular the constant does not depend on \(JH\).

Here is a direct proof using only the intersection polynomials. Set

\[
\begin{aligned}
Q(r)&=(H-rT)^2=g-2er+fr^2,\\
A(r)&=D_r^2\pi^*H=g-er^2,\\
B(r)&=D_r^2E=2er-(e+f)r^2,\\
F(r)&=D_r^3=g-3er^2+(e+f)r^3.
\end{aligned}
\tag{7}
\]

An actual ample class has \(Q,A,F>0\) and \(r<g/e\). Consider the closed set

\[
I=\{r\in[1,g/e]:Q(r)\ge0,\ A(r)\ge0,\ F(r)\ge0\}.
\tag{8}
\]

The function \(Q\) decreases strictly on \([1,g/e]\): this is immediate if \(f\le0\), and otherwise follows from \(gf<e^2\). Moreover \(Q(1)=G>0\) and \(Q(g/e)<0\). Thus it has exactly one zero \(r_0\) in this interval, and \(r_0>1\).

If \(r_0\notin I\), compactness gives \(Q\ge\delta>0\) on \(I\). Reverse Hodge index then gives \(J(H-rT)\ge\sqrt{h\delta}\).

If \(r_0\in I\), the identities

\[
Q=A-B,\qquad F=A-rB
\]

give

\[
0\le F(r_0)=(1-r_0)A(r_0)\le0.
\]

Consequently \(A(r_0)=B(r_0)=0\), and

\[
r_0=\frac{2e}{e+f}\in\mathbb Q.
\tag{9}
\]

Write \(r_0=p/q\) in lowest positive terms. The class \(R=qH-pT\) is integral, nonzero, and future isotropic. Every integral ample \(J\) therefore satisfies \(JR\ge1\). For \(1\le r\le r_0\),

\[
H-rT=\left(1-\frac r{r_0}\right)H+\frac r pR,
\]

so \(J(H-rT)\ge r/p\ge1/p\). Taking the minimum of the resulting positive constants over the finite local data proves (6). This proof does not assume that an arbitrary boundary limit is nef on a fixed threefold.

## Bound for the earlier center

Continue with \(\alpha=1\), so \(\ell=H-rT\), and put

\[
d_1=JC_1,\qquad p_1=b_1/a,\qquad p_2=b_2/a,
\qquad v=JN>0.
\]

Equation (6) and positivity of the center degrees give

\[
u\le J\ell=ah-b_1d_1-b_2JC_2<ah,
\qquad a>u/h.
\tag{10}
\]

If \(p_1\ge1\), the same inequality immediately gives \(d_1<h\). Suppose therefore that \(0<p_2<p_1<1\). Since \(C_1+C_2=J+N\), equation (1) becomes

\[
N+\frac\ell a=(1-p_1)C_1+(1-p_2)C_2.
\tag{11}
\]

Pair with the ample class \(N\). Because \(NT>0\) and \(r\ge1\),

\[
0<N\ell=G-(r-1)NT\le G.
\]

Using (10) and \(1-p_2>1-p_1\), obtain

\[
(1-p_1)(v+G)
\le G+\frac{N\ell}{a}
\le G\left(1+\frac h u\right)=:M.
\tag{12}
\]

If \(v+G\ge2M\), then \(p_1\ge1/2\), so \(d_1<2h\) by \(J\ell>0\). If \(v+G<2M\), then effectivity of \(C_2\) gives

\[
d_1<J(C_1+C_2)=h+v<h+2M.
\]

The quantities \(G,h,u\) range over fixed finite data or uniform positive bounds. Therefore \(d_1\) is uniformly bounded in this chamber as well. Hodge index gives

\[
-2\le C_1^2\le d_1^2/h,
\]

so the earlier center's genus is bounded.

Combining this result with (2), the earlier first-block center has bounded degree and genus in every coefficient chamber of the rank-three two-plus-one format.

## Gluing bound in the opposite-Fano chamber

Continue to assume \(\beta\ge\alpha\), and assume additionally that \(a>b_1\). Then the later center and the mixed gluing degree are bounded as well.

It suffices to bound \(v=JN\): once this is bounded, \(JC_1+JC_2=h+v\) bounds both first-center degrees, and the timelike class \(N\), whose pairings with \(J,H\) are bounded, bounds \(JH\).

Suppose therefore that \(v\to\infty\) along a sequence. Normalize \(\alpha=1\) as above and write

\[
p=b_1/a,\qquad q=b_2/a,\qquad x=1-p,
\qquad 0<q<p<1.
\]

Pass to a subsequence with \(h,g,e,f,d_1,c_1=C_1^2\) fixed. The preceding bound allows this. Now

\[
d_2=JC_2=h+v-d_1\longrightarrow\infty.
\]

Positivity of \(J\ell/a=h-pd_1-qd_2\), together with (12), gives

\[
q=O(v^{-1}),\qquad x=O(v^{-1}).
\tag{13}
\]

Pairing (11) with \(N\) gives

\[
(1-q)NC_2\le G+N\ell/a\le M.
\]

Thus \(NC_2\) is bounded. Since \(N\) is ample, Hodge index bounds \(c_2=C_2^2\). Pass to a further subsequence on which these integers are fixed, and define

\[
M_0=J-C_1=C_2-N.
\]

Then all three numbers

\[
m=M_0^2=h-2d_1+c_1,\qquad
JM_0=h-d_1,\qquad NM_0=NC_2-G
\tag{14}
\]

are fixed. Moreover

\[
k_{12}=C_1C_2=d_2-c_2+NC_2=O(v).
\tag{15}
\]

The exact sequential cubic, divided by \(a^3\), is

\[
\begin{aligned}
L_1^3/a^3={}&h-3(d_1p^2+d_2q^2)
 +(d_1+c_1)p^3+(d_2+c_2)q^3\\
&+k_{12}q^2(3p-q).
\end{aligned}
\]

Equations (13)–(15) show that its limit is \(m\). Since the cube is positive, \(m\ge0\). Also \(JM_0=h-d_1\ge0\), by \(p\to1\) and \(h>pd_1\). The class \(M_0\) is nonzero because \(J,C_1,N\) are independent; this independence is equivalent to the assumed rank-three first restriction image.

If \(m>0\), then \(M_0\) is future timelike. Its fixed square and fixed pairings with \(J,N\) bound \(JN\) by Hodge index in \(M_0^\perp\), a contradiction. Hence \(m=0\). It follows that \(M_0\) is future isotropic and

\[
B_0=NM_0>0.
\tag{16}
\]

The normalized common class is

\[
\ell'=\ell/a=M_0+xC_1-qC_2.
\tag{17}
\]

Its square is \(O(v^{-1})\), by (13), (15), and the fixed pairings \(M_0C_i\). Furthermore,

\[
N\ell'=B_0+xNC_1-qNC_2\ge B_0-o(1).
\]

Since \(N\ell\le G\), this gives a uniform upper bound on \(a\). Equation (10) already gives a positive lower bound. Therefore

\[
\ell^2=a^2(\ell')^2\longrightarrow0.
\tag{18}
\]

After passing to a subsequence, \(r\to r_0\), where \(r_0\) is the null endpoint from (9). Put

\[
F_0=H-r_0T.
\]

The class \(F_0\) is nonzero future isotropic. The integral pairings \(M_0H,M_0T\) are bounded: project each class to the negative definite space \(N^\perp\), using the fixed numbers \(N^2,NM_0,NH,NT,H^2,T^2\) and \(M_0^2=0\). Explicitly, for \(A=H,T\),

\[
\left|M_0A-\frac{B_0\,NA}{G}\right|
\le\frac{B_0}{G}\sqrt{(NA)^2-GA^2}.
\tag{19}
\]

Pass to a subsequence on which these two integral pairings are fixed. Equation (17), boundedness of \(a\), and (13) give

\[
M_0\ell
=a\bigl(xM_0C_1-qM_0C_2\bigr)\longrightarrow0.
\]

Consequently \(M_0F_0=0\) exactly along this subsequence. Two nonzero future isotropic vectors that are orthogonal are proportional. Thus \(M_0\) is proportional to \(F_0\), and

\[
U_2=\operatorname{span}(H,T)=\operatorname{span}(N,M_0).
\]

But (17), or directly (1), gives

\[
\ell=(a-b_1)J+(b_1-b_2)M_0-b_2N.
\]

Because \(J,M_0,N\) are independent while \(\ell\in U_2\), this forces \(a=b_1\), contradicting \(a>b_1\).

This contradiction bounds \(JN\). The timelike estimate

\[
JH\le
\frac{(JN)(HN)+
\sqrt{(JN)^2-hG}\sqrt{(HN)^2-gG}}{G}
\]

then bounds the mixed gluing degree. Both local weighted Gram matrices and all mixed pairings therefore range over finite sets in the chamber \(\beta\ge\alpha,\ a>b_1\).

Together with the [convex-chamber gluing argument](k3-convex-center-gluing.md), this covers every chamber with \(a>b_1\). The established finite-type gluing argument then gives finitely many Calabi–Yau deformation classes within this sequential two-plus-one format and coefficient range. The coefficient range \(a\le b_1\) remains outside this conclusion.
