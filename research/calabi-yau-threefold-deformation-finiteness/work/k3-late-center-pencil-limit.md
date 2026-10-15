# A late-center escape forces a critical pencil degree

Date: 2026-10-16. Status: a critical-pencil reduction for an unbounded later center in the residual two-plus-one chamber. Together with the finite pencil calculation and the [line-section endpoint exclusion](k3-line-section-endpoint.md), it bounds the first local weighted Gram matrix when \(\alpha\ge\beta\). It does not assert bounded opposite local data or a mixed graph bound. The argument is new and does not rerun the earlier numerical classifications.

## Setup and conclusion

Use the [sequential-center format](k3-sequential-center.md), with intersecting centers \(C_1,C_2\) on the first block, in that order, and one center \(C_3\) on the second. Assume that the combined restriction rank is three, the first local rank is three, and the opposite local rank is two. Write

\[
J+H=C_1+C_2+C_3,\qquad J^2=h,\quad H^2=g.
\]

Normalize the actual common ample restriction as

\[
\ell=J-pC_1-qC_2=\alpha H-\beta C_3,
\qquad p\ge1,\quad 0<q<p,\quad \alpha\ge\beta>0.
\tag{1}
\]

The earlier-center data

\[
d=JC_1,\qquad c=C_1^2
\]

are assumed to range over the already bounded set. Put

\[
D=JC_2,\quad k=C_1C_2,\quad z=C_2^2,
\quad e=HC_3,\quad z_3=C_3^2,\quad t=JH.
\tag{2}
\]

Suppose \(D\to\infty\). After a subsequence, \(h,g,d,c\) are fixed. The conclusion is that a fixed rational number \(r>1\) exists with

\[
h=dr^2,\qquad c=d\left(\frac2r-1\right),
\qquad r=\frac{2d}{d+c},
\tag{3}
\]

and the rational future isotropic class

\[
F=J-rC_1
\tag{4}
\]

is eventually nef. With

\[
R=r-1,\quad s=FC_1=dR,\quad
\varepsilon=r-p,\quad T=\frac{\varepsilon}{q},
\quad m=FC_2,
\]

every escape satisfies

\[
\boxed{
m=\frac{dR^2}{9}>0,\qquad
T\longrightarrow\frac R3,\qquad
qD\longrightarrow\frac{2drR}{3}.}
\tag{5}
\]

In addition,

\[
\frac{\beta}{q}=O(q),\qquad
\frac{\alpha-\beta}{q}=O(q),\qquad
dT^2-m=O(q),\qquad
\ell^2=O(q^4),
\tag{6}
\]

and \(z=C_2^2\) is bounded. No classification of first-block pencils is needed for (3)–(6).

## Exact late-center cubic

Let

\[
\mathcal A(p)=h-3dp^2+(d+c)p^3,
\qquad B=D-pk,\qquad V=D-k.
\]

The sequential intersection tensor gives

\[
L_1^3=\mathcal A(p)-3q^2B+q^3(V+z).
\tag{7}
\]

The two positive quantities

\[
\rho=\ell C_2=B-qz>0,
\qquad
\nu=L_1^2E_2=2qB-q^2(V+z)>0
\]

give the useful exact form

\[
\boxed{L_1^3=\mathcal A(p)-q^2\rho-q\nu-q^3z.}
\tag{8}
\]

Since \(z\ge-2\), ampleness implies

\[
\mathcal A(p)>-2q^3.
\tag{9}
\]

This keeps the ordered-intersection contribution and is sharper than estimating the later terms separately.

Also \(J\ell=h-pd-qD>0\), so

\[
q=O(D^{-1}),\qquad 1\le p<h/d,
\qquad d<h.
\tag{10}
\]

Positivity of \(L_1^2E_1=2dp-(d+c)p^2-kq^2\) gives \(c<d\). Since

\[
D-k\ge D-pk>qz\ge-2q,
\]

integrality gives \(D-k\ge0\) for sufficiently large \(D\). For \(K=J-C_1\),

\[
K=\ell+(p-1)C_1+qC_2
\]

then implies

\[
K^2=\ell K+(p-1)(d-c)+q(D-k)>0.
\tag{11}
\]

Thus an unbounded later center cannot approach an anticanonical-null earlier-center class.

## The opposite block forces a null earlier class

Put \(A=\alpha-\beta\ge0\). Normal matching reads \(C_3=H+K-C_2\), so

\[
J\ell=A t+\beta(D-JK).
\tag{12}
\]

Since \(JC_3=t+JK-D>0\), one has \(t\ge D-O(1)\). Equation (12) therefore gives

\[
A=O(t^{-1}),\qquad \beta=O(D^{-1}),
\qquad \alpha=O(D^{-1}).
\tag{13}
\]

On the opposite block, positivity on its exceptional surface gives

\[
0<\ell^2=L_2^2S<L_2^2H
=g\alpha^2-e\beta^2<g\alpha^2,
\qquad 0<H\ell\le g\alpha.
\tag{14}
\]

We next show that \(C_2/D\) and \(H/t\) approach the same future null direction. Identify the three-dimensional Lorentz spaces while fixing the nondegenerate pair \(J,C_1\). The lower bounds \(C_i^2\ge-2\) and the fixed \(J\)-degrees of the normalized classes give compact normalized coefficient sets. After a subsequence, write \(H/t\to u\), where \(u^2=0\) and \(Ju=1\), and \(D/t\to\theta\in[0,1]\).

If \(\theta>0\), the relation

\[
H+K=C_2+C_3
\]

expresses the null limit \(u\) as a sum of two future causal limits. They must be collinear, giving \(C_2/D\to u\). If \(\theta=0\), the inequality \(C_3^2\ge-2\) gives

\[
2HC_2\le C_2^2+2HK-2KC_2+g+K^2+2.
\tag{15}
\]

Divide by \(tD\). Hodge index gives \(C_2^2\le D^2/h\), while \(HK=O(t)\) and \(KC_2=O(D)\). The right side tends to zero. Hence the future causal limit of \(C_2/D\) is orthogonal to \(u\), and therefore equals \(u\).

By (14), every limit of \(\ell\) is future causal and orthogonal to \(u\), hence is a nonnegative multiple of \(u\). The same holds for \(qC_2\). Thus, if \(p\to r\),

\[
J-rC_1=\lim(\ell+qC_2)
\]

is a nonzero future null class. It is nonzero because \(J,C_1\) are independent. Consequently

\[
h-2dr+cr^2=0.
\tag{16}
\]

The mixed intersection \(L_1^2J=h-dp^2-Dq^2>0\) and (9) imply

\[
h-dr^2\ge0,\qquad \mathcal A(r)\ge0.
\]

Under (16),

\[
\mathcal A(r)=(1-r)(h-dr^2).
\tag{17}
\]

Since \(r\ge1\), either \(r=1\) or \(h=dr^2\). The first possibility contradicts (11). The second gives exactly (3), with \(r>1\).

## Pencil degree and coefficient ratio

The class \(\mathcal F=J-rE_1\) on the first threefold satisfies \(\mathcal F^2\equiv0\). Mixed positivity gives \(p<r\), so \(\varepsilon=r-p>0\). Hodge index for the threefold bilinear form \((U,V)\mapsto L_1UV\), with its null vector \(\mathcal F\), gives

\[
\boxed{L_1^2\mathcal F=d\varepsilon^2-mq^2>0.}
\tag{18}
\]

The orientation is fixed by \(L_1J\mathcal F=rd\varepsilon>0\). In particular \(dT^2>m\).

If \(m<0\), Lorentz projection onto \(\operatorname{span}(J,F)\) gives

\[
-2\le z\le \frac{2Dm}{JF}-\frac{hm^2}{(JF)^2}.
\tag{19}
\]

As \(m\) belongs to a fixed discrete subgroup of \(\mathbf Q\), this bounds \(D\). Thus \(m\ge0\) along an escape. Moreover,

\[
(J-pC_1)C_2=m+\varepsilon k>0.
\]

The class \(J-pC_1=\ell+qC_2\) is ample on the K3 surface: it is positive on \(C_2\), positive on every other curve, and has positive square.

Choose a fixed integer \(N>0\) with \(NF\) integral. Riemann–Roch makes \(NF\) effective. If \(F\) were non-nef, a curve \(B\) with \(FB<0\) would be a component of an effective divisor in \(|NF|\), so \(JB\le NJF\). Hodge index uniformly bounds \(C_1B\), whereas \(FB\le-1/N\). Then \((F+\varepsilon C_1)B<0\) for sufficiently small \(\varepsilon\), a contradiction. Hence \(F\) is eventually nef.

A primitive nef isotropic class on a K3 surface defines a genus-one pencil; see [Huybrechts, *Lectures on K3 Surfaces*, Proposition 2.3.10](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). If \(m=0\), the curve \(C_2\) is a component of a fiber of the primitive pencil proportional to \(F\), and its \(J\)-degree is bounded. Thus

\[
m>0.
\tag{20}
\]

Pairing the common restriction with \(H\) yields the exact identity

\[
(1-q)FH+q(T-R)HC_1
=(\alpha+q)g-(\beta+q)e.
\tag{21}
\]

The positive number \(FH\) lies in a fixed discrete subgroup of \(\mathbf Q\). The right side is at most \(g(\alpha+q)\to0\). Therefore \(T<R\) eventually. Since \(F\ell=q(sT-m)>0\),

\[
0<m<sR=dR^2.
\tag{22}
\]

There are finitely many possibilities for \(m\); fix one along a subsequence.

For completeness, the ratios used below are bounded without any compactness assumption on the opposite nef cone. Let \(x=FH\). From (21), \(HC_1=O(t)\), and the positive discrete lower bound for \(x\), one obtains \(x\le Cqt\). Equation (12) gives \(At\le h\), hence \(Ax\le Cq\). The exact relation

\[
q(sT-m)=F\ell=Ax-\beta(dR^2-m)
\tag{23}
\]

then bounds \(\beta/q\); the lower bound for \(x\) also bounds \(A/q\). Put

\[
b=\frac\beta q,\qquad v=\frac{\alpha-\beta}{q}.
\tag{24}
\]

Thus \(b,v,T\) are bounded and \(\ell^2=O(q^2)\). The exact K3 square and \(z\ge-2\) then show that \(qD\) is bounded below: otherwise their limit would give \(sT-m=0\), contradicting \(T\ge\sqrt{m/d}\) and (22). Together with (10),

\[
q\asymp D^{-1}.
\tag{25}
\]

## Exact weighted-genus identity

The following identity treats simultaneously the cases in which either opposite coefficient ratio tends to zero. Define

\[
u=1+b,\quad w=T+bR,\quad
A_0=dRT-m,\quad B_0=dR^2-m,
\]

\[
K_0^2=dR^2\frac{r+2}{r},\qquad
C_0=\frac{2dR}{r},\qquad
\Lambda=\frac{R(v+u)+w}{u}.
\]

Put

\[
\begin{aligned}
\mathcal R={}&\Lambda\bigl[v^2g-2b(A_0+bB_0)-cw^2\bigr]\\
&+w\bigl[vg+(v+2b)(K_0^2-2m)+2(TC_0-m)\bigr].
\end{aligned}
\tag{26}
\]

Then

\[
\boxed{
\begin{aligned}
q^2\bigl[vwz_3+(R-T)(u+v)z\bigr]
={}&-\frac{2Rq}{u}
\bigl[dw(w+Rv)-mu(u+v)\bigr]
+q^2\mathcal R.
\end{aligned}}
\tag{27}
\]

One derivation is to write \(n=F+RC_1-C_2\) and

\[
(\alpha-\beta)H=\ell+\beta n,
\]

expand \(H^2=g\) and \(C_3^2=(H+n)^2\), and eliminate \(k=C_1C_2\). This derivation retains both center genera, with nonnegative coefficients on the left of (27). A single new symbolic factorization was used to obtain the displayed remainder; no earlier certificate was rerun.

Since \(z,z_3\ge-2\) and all ratios in (26) are bounded, (27) gives

\[
d\frac{T+bR}{1+b}\frac{T+(b+v)R}{1+b+v}
\le m+O(q).
\tag{28}
\]

Both fractions are at least \(T\). Together with \(dT^2>m\), \(T<R\), and \(m<dR^2\), this forces

\[
T\longrightarrow T_0=\sqrt{m/d},\qquad b,v\longrightarrow0.
\tag{29}
\]

For the sharper rate, expand the bracket in (27):

\[
dw(w+Rv)-mu(u+v)
=dT^2-m+(2b+v)A_0+b(b+v)B_0.
\tag{30}
\]

Every term on the right is nonnegative, and \(A_0\) has a positive limit. Equation (27) therefore gives

\[
dT^2-m=O(q),\qquad b,v=O(q).
\tag{31}
\]

The same identity bounds \(z\) above, since \((R-T)(u+v)\) stays positive and the other genus term is bounded below. Thus \(z\) is bounded. Equations (14) and (31) give \(\ell^2=O(q^4)\), proving (6).

## The critical value

The exact first K3 square is

\[
\ell^2=2q(sT-m)+q^2(cT^2-2kT+z).
\tag{32}
\]

Since \(k=(D-m)/r\), \(z\) is bounded, and \(\ell^2/q\to0\), equations (29) and (32) give

\[
qD\longrightarrow rd(R-T_0).
\tag{33}
\]

The exact exceptional-surface and cubic formulas are

\[
\frac{L_1^2E_1}{q}
=2dT-q\left(k+\frac{2dT^2}{r}\right),
\tag{34}
\]

\[
\frac{L_1^3}{q^2}
=3(dT^2-m)
+q\left[(D-k)+z-3Tk-\frac{2dT^3}{r}\right].
\tag{35}
\]

Their nonnegative limits, using (29), (31), and (33), are respectively

\[
d(3T_0-R)\ge0,
\qquad
d(R-T_0)(R-3T_0)\ge0.
\tag{36}
\]

Since \(T_0<R\), both inequalities force \(T_0=R/3\). This gives (5).

## First local boundedness

The separate finite arithmetic calculation uses the Picard-one Fano volume and index list, the fixed earlier-center restrictions \(0<d<h\), \(c\ge-2\), \(c<d\), and

\[
4d^3=h(d+c)^2.
\]

It gives fourteen possible earlier-center rows. Applying the necessary integrality condition

\[
\operatorname{den}(r)\,m\in\mathbf Z,
\qquad m=\frac{d(r-1)^2}{9},
\]

leaves only

\[
(h,d,c,r,m)=(64,4,-2,4,4).
\tag{37}
\]

This finite calculation is imported from the accompanying endpoint continuation; it was not repeated for this note. In (37), the first Fano is \(\mathbf P^3\), \(C_1\) is a line, and \(F/4\) is the primitive genus-one pencil obtained by projection from that line. Its degree on \(C_2\) is one, so \(C_2\) is a section and \(C_2^2=-2\).

The [line-section endpoint argument](k3-line-section-endpoint.md) excludes this last escape, using (5)–(6) and the two center genera. Therefore \(D=JC_2\) is bounded in the chamber (1). Hodge index then bounds \(C_2^2\) and \(C_1C_2\), so the first local weighted Gram matrix is bounded.

The opposite degree bound used in that endpoint contradiction is conditional on the assumed escape \(D\to\infty\). It does not establish a global bound for \(HC_3\) when \(D\) is bounded.
