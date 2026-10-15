# A growth bound for regular torus ends of primitive bubbles

Date: 2026-10-16. Batch 30 exploration. Status: a new conditional exclusion, proved below and awaiting independent review. A nonflat smooth bubble of unbounded primitive degree cannot be TALE with tangent-cone dimension five or six. This does not prove that an arbitrary bubble is TALE or has quartic growth.

## Statement

Let \((M^6,g,J,\omega)\) be a complete connected Ricci-flat Kähler manifold with one end. Assume that

\[
j:H_c^2(M,\mathbf R)\longrightarrow H^2(M,\mathbf R)
\quad\text{is zero}.
\tag{1}
\]

Use the TALE conditions of [Chen–Li, Definition 1.3](https://arxiv.org/pdf/1908.07248#page=6):

\[
|\operatorname{Rm}|(x)\le r(x)^{-2}K(r(x)),
\qquad
\int_1^\infty K(s)\,\frac{ds}{s}<\infty,
\tag{2}
\]

where \(K\) is positive and nonincreasing, together with strong holonomy control on geodesic loops of length at most a fixed multiple of \(r\). Thus their rotational holonomy angles tend uniformly to zero as \(r\to\infty\).

**Theorem.** If the tangent cone at infinity of \(M\) has dimension \(b\in\{5,6\}\), then \(g\) is flat.

There is no separate curvature-energy hypothesis. The TALE decay theorem gives the finite energy needed in the proof. In particular, every nonflat TALE smooth Kähler limit of a sequence with

\[
H^2(X_i,\mathbf Z)/\operatorname{tors}=\mathbf Z H_i,
\qquad H_i^3\longrightarrow\infty
\tag{3}
\]

has tangent-cone dimension at most four: [integral cubic transport](primitive-collapse-support.md) supplies (1), at every rescaling rate. This conclusion uses neither \(c_2(X_i)H_i=12\) nor a global parallel holomorphic volume form on the limit.

For the five-dimensional case, strong holonomy control need not be a separate hypothesis. Under (2), if the tangent cone has a smooth closed four-dimensional link, [Chen–Li, Theorem 5.20](https://arxiv.org/pdf/1908.07248#page=69) supplies the TALE circle fibration. Such a Ricci-flat Kähler manifold satisfying (1) is therefore flat as well.

## A primitive on a product end

We first prove the elementary analytic input. Suppose an end \(\mathcal E\) has a finite regular cover

\[
\widehat{\mathcal E}
\cong (R_0,\infty)\times S^{b-1}\times T^m,
\qquad b+m=6,
\qquad b\ge5,
\tag{4}
\]

on which the lifted metric is uniformly equivalent to

\[
g_0=dr^2+r^2g_{S^{b-1}}+g_{T^m},
\tag{5}
\]

with a fixed flat torus metric. The radius is comparable to distance from a compact set. Here \(m=0\) or \(1\), so

\[
H^2(S^{b-1}\times T^m,\mathbf R)=0.
\tag{6}
\]

Every bounded smooth closed two-form \(\zeta\) on \(\mathcal E\) has a primitive \(\beta_{\mathcal E}\) with

\[
d\beta_{\mathcal E}=\zeta,
\qquad |\beta_{\mathcal E}|_g=O(r).
\tag{7}
\]

To prove this, work on the cover, choose a fixed radius \(R>R_0\), and write

\[
\zeta=dr\wedge a_r+b_r,
\]

where \(a_r\) and \(b_r\) are forms on the fixed cross-section. Closedness gives \(d_Sb_r=0\) and \(\partial_rb_r=d_Sa_r\). By (6), choose \(\beta_R\) with \(d_S\beta_R=b_R\), and set

\[
\widehat\beta(r)=\beta_R+\int_R^r a_s\,ds.
\tag{8}
\]

Then \(d\widehat\beta=\zeta\). Boundedness of \(\zeta\) and (5) give

\[
|a_s(V)|\le Cs|V|_{S^{b-1}},
\qquad
|a_s(W)|\le C|W|_{T^m}
\tag{9}
\]

for sphere and torus tangent vectors, respectively. Integrating the first estimate gives coefficients \(O(r^2)\), whose covector norm at radius \(r\) is \(O(r)\). Integrating the second gives torus coefficients \(O(r)\). The fixed form \(\beta_R\) is bounded after radial extension. Thus \(|\widehat\beta|=O(r)\).

Average \(\widehat\beta\) over the finite deck group. The lifted original metric is deck-invariant, and all translates of the end radius are comparable to distance. The average retains the estimate and descends to (7). This step does not assume that \(\zeta\) converges to a constant form.

Also, every real degree-one cohomology class on \(\mathcal E\) has a bounded closed representative. On (4), degree one comes only from the fixed torus and has constant bounded representatives. Given a class downstairs, its invariant lifted class can be represented by averaging such a representative over the deck group. Transfer gives the required descended representative.

## A global primitive from compact support

The cohomology sequence of a compact core and its end gives

\[
H_c^2(M,\mathbf R)\xrightarrow{j}H^2(M,\mathbf R)
\longrightarrow H^2(\mathcal E,\mathbf R).
\tag{10}
\]

Finite-cover transfer and (6) imply \(H^2(\mathcal E,\mathbf R)=0\). Equation (1) therefore forces \(H^2(M,\mathbf R)=0\). In particular, \(\omega=d\beta_0\) for some global smooth one-form.

The Kähler form has constant norm, so (7) supplies an end primitive \(\beta_{\mathcal E}\) of linear growth. The difference \(\beta_0-\beta_{\mathcal E}\) is closed on the end. By the preceding bounded-representative assertion, write

\[
\beta_0-\beta_{\mathcal E}=\gamma+df,
\qquad d\gamma=0,
\qquad |\gamma|=O(1).
\]

For a cutoff \(\chi\) that vanishes near the inner end boundary and is one outside a larger compact set, the global form

\[
\beta=\beta_0-d(\chi f)
\tag{11}
\]

satisfies

\[
d\beta=\omega,
\qquad |\beta|\le C(1+r).
\tag{12}
\]

Thus exactness and growth control are both proved; an arbitrary uncontrolled primitive is not used.

## Why the TALE end has the required product control

[Chen–Li, Theorem 1.2 and Theorem 1.4(i)](https://arxiv.org/pdf/1908.07248#page=4) give a torus fibration over an ALE base and, in real dimension six,

\[
\operatorname{Vol}B(p,R)\asymp R^b,
\qquad
|\operatorname{Rm}|=O\!\left(r^{-5(b-2)/3}\right).
\tag{13}
\]

For \(b=6\), the end is ALE and (4)–(5) hold with \(m=0\). Its finite spherical cover has no degree-one or degree-two real cohomology.

For \(b=5\), (13) gives \(|\operatorname{Rm}|=O(r^{-5})\). Apply the fibration theorem with this improved decay, so that \(K(r)=O(r^{-3})\) in (2). Pull the end bundle back to the simply connected ALE base cover \(\mathbf R^5\setminus B\). The finite linear circle monodromy disappears on this cover, and the bundle is principal. It is topologically trivial because \(H^2(S^4,\mathbf Z)=0\).

Let \(\theta\) be the orthogonal principal connection of the invariant metric supplied by the theorem. The vertical-field estimate in the [proof of Proposition 5.18, printed page 68](https://arxiv.org/pdf/1908.07248#page=68), yields

\[
F=d\theta,
\qquad |F|=O(r^{-1}K(r/2))=O(r^{-4}).
\tag{14}
\]

The fiber length tends to a positive constant. In ALE coordinates on the base cover, define

\[
A_j(x)=-\int_1^\infty t\,x^iF_{ij}(tx)\,dt.
\tag{15}
\]

The radial homotopy formula gives \(dA=F\): the pullback of \(F\) under dilation by \(t\) tends to zero since its coefficients are \(O(t^{-2})\). Moreover \(A=O(r^{-3})\). Thus \(\theta-A\) is a flat connection. The base cover is simply connected, so a global product gauge has

\[
\theta=dt+A.
\tag{16}
\]

In this gauge the invariant metric is the ALE base metric plus a positive fiber-length function times \((dt+A)^2\). It is uniformly equivalent to (5). The original metric differs from the invariant metric by a term tending to zero, so it satisfies the same equivalence. These arguments require no higher derivatives of \(F\) and no asymptotic expansion of the complex structure.

The pulled-back circle bundle is a finite regular cover of the original end. Thus (4)–(5), the cohomology vanishing and the bounded degree-one representatives all apply downstairs. A global extension of this cover across the compact core is not assumed.

## The finite-energy contradiction

Equation (13) implies

\[
\int_M|\operatorname{Rm}|^2\,dV<\infty
\tag{17}
\]

for both \(b=5\) and \(b=6\). For example, the curvature-square integral on a dyadic annulus is \(O(R^{5-10})\) when \(b=5\), and \(O(R^{6-40/3})\) when \(b=6\). The sum converges; the compact core contributes a finite amount.

For the Chern form of the Ricci-flat Kähler connection, there are dimensional constants \(a>0\), \(C<\infty\) such that

\[
c_2(g)\wedge\omega=a|\operatorname{Rm}|^2dV,
\qquad |c_2(g)|\le C|\operatorname{Rm}|^2.
\tag{18}
\]

Let \(\chi_R\) be one on a radius-\(R\) compact core, zero beyond radius \(2R\), and satisfy \(|d\chi_R|\le C/R\). Since \(dc_2(g)=0\), equations (12) and (18) give

\[
\begin{aligned}
a\int_M\chi_R|\operatorname{Rm}|^2dV
&=\int_M\chi_Rc_2(g)\wedge d\beta\\
&=-\int_Md\chi_R\wedge c_2(g)\wedge\beta,\\
\left|\int_Md\chi_R\wedge c_2(g)\wedge\beta\right|
&\le C\int_{\{R\lesssim r\lesssim2R\}}|\operatorname{Rm}|^2dV
\longrightarrow0.
\end{aligned}
\tag{19}
\]

Dominated convergence in the left side proves \(\int_M|\operatorname{Rm}|^2=0\). Hence \(g\) is flat, completing the theorem.

## Consequence and limitation

Within the TALE class, a nonflat bubble of unbounded primitive degree must retain at least two torus directions at infinity. The argument supplies the linear-growth primitive which the earlier [exact Kähler energy filter](primitive-collapse-support.md) had required as a separate assumption. It also excludes a regular circle end without using any compact holomorphic surface or an ALE resolution classification.

At tangent-cone dimension four, a finite end cover is \(S^3\times T^2\) times a ray, and \(H^2\) of the end contains the torus-area class. Condition (1) then makes ordinary \(H^2(M)\) inject into that end class; it does not make \(\omega\) exact. The [closed ALE–elliptic models](primitive-closed-ale-quotient.md) show why this surviving period matters.

Nothing here extracts a TALE limit from a compact degree-divergent sequence. In particular, finite \(L^2\) energy alone has not been shown to give (2), strong holonomy control, a torus fibration, or a complete smooth limit. The remaining extraction problem and the holomorphic persistence of any limiting elliptic family are separate from this end exclusion.
