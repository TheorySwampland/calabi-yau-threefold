# Bounded Coulomb transgression from a square integrable primitive

Date: 2026-11-01. Status: new regularity and transfer theorem, awaiting independent review. Local production of the initial primitives and the arbitrary-rank polarization step remain separate questions.

## Result

Let \(Z\) be a compact noncollapsed GH limit of the unit-volume, bounded-diameter Ricci-flat strict CY threefolds of [the Čech-class construction](metric-cech-class.md). Write \(U=Z^{\mathrm{reg}}\), \(S=Z\setminus U\), and use the limiting metric and measure. Let \(F\) be a smooth real two-form on \(U\), bounded in the limiting metric, and suppose

\[
A_0\in L^2(Z;\Lambda^1T^*U),\qquad d_UA_0=F
\tag{1}
\]

distributionally on \(U\).

**Theorem 1.** There is a real \(f\in W^{1,2}(Z)\) such that

\[
B=A_0-df,\qquad d_UB=F,\qquad d_U^*B=0,
\tag{2}
\]

and \(B\) is smooth on \(U\) and bounded in the limiting metric. Moreover,

\[
\nabla B\in L^q(U)\qquad(1<q<4).
\tag{3}
\]

The boundedness conclusion does not presume that the original \(A_0\) lies in the closure of smooth regular one-forms for a Hodge graph norm. The argument first proves boundedness using critical capacity and a refined Kato estimate. Ordinary cutoff approximation is justified only afterwards.

With the inherited one-form gap, including its Sun–Wang–Zhang source dependency, the bounds may be chosen in terms of the diameter bound and \(\|F\|_\infty\). For boundedness itself, a constant depending additionally on \(\|A_0\|_2\) suffices and does not require that gap.

## Critical capacity of the singular set

[Jiang–Naber, *L² curvature bounds on manifolds with bounded Ricci curvature*, arXiv:1605.05583v2, Theorem 1.15(2), printed p. 6](https://arxiv.org/pdf/1605.05583v2#page=6), gives finite \(\mathcal H^2(S)\) in this compact six-dimensional setting, after the fixed diameter rescaling. The cited version is dated 2020-10-27; the paper was [published in Annals of Mathematics 193 (2021), 107–222](https://annals.math.princeton.edu/2021/193-1/p02). The volume upper bound is \(\mu(B_r(x))\le Cr^6\).

These facts yield the critical cutoff statement

\[
0\le\chi_j\le1,\qquad
\chi_j=0\text{ near }S,\qquad
\chi_j\longrightarrow1\text{ on }U,\qquad
\|d\chi_j\|_4\longrightarrow0.
\tag{4}
\]

Here is a construction, rather than an inference from a dimension inequality at its endpoint. Finite \(\mathcal H^2(S)\) gives, at arbitrarily small scales, finite ball covers with \(\sum_a r_a^2\le C_S\). The maximum of standard ball cutoffs produces a Lipschitz \(\psi\), equal to one near \(S\), supported in the doubled cover, with

\[
\int|d\psi|^4\le C\sum_a r_a^{-4}\mu(B_{2r_a})\le CC_S.
\tag{5}
\]

Choose such \(\psi_k\) recursively, with supports shrinking to \(S\), and the support of \(\psi_{k+1}\) contained in an open region where \(\psi_k=1\). The gradient supports are disjoint. Since those supports are compact subsets of \(U\), smoothing there preserves the nesting and changes (5) by at most a fixed factor. Set

\[
\chi_N=1-\frac1N\sum_{k=1}^N\psi_k.
\]

Then \(\chi_N\) vanishes near \(S\), tends to one off \(S\), and

\[
\int|d\chi_N|^4
\le \frac{C}{N^4}\sum_{k=1}^N1
\le CN^{-3}.
\]

This proves (4). Lower-exponent capacity cutoffs used in earlier notes also remain available.

## Scalar Coulomb projection

On mean-zero \(W^{1,2}(Z)\), solve

\[
\int_Z\langle df,d\varphi\rangle
=\int_Z\langle A_0,d\varphi\rangle
\qquad(\varphi\in W^{1,2}(Z)).
\tag{6}
\]

The compact scalar Poincaré inequality and Lax–Milgram give a solution, unique up to the chosen normalization. It is the orthogonal projection onto scalar gradients, so

\[
\|B\|_2\le\|A_0\|_2.
\tag{7}
\]

On the ordinary smooth locus, \(d_Udf=0\), so (1) and (6) give (2). The local elliptic system \((d_U+d_U^*)B=F\) makes \(B\) smooth on \(U\). This step does not use a Hodge decomposition of arbitrary forms on the whole singular space.

## The refined Kato estimate

Put \(u=|B|\). At a point with \(B\ne0\), choose an orthonormal frame so \(B=u e^1\), and set \(M_{ij}=\nabla_iB_j\). The Coulomb condition says \(\operatorname{tr}M=0\), while the skew part of \(M\) is controlled by \(F=dB\). Write

\[
M=P+Q,\qquad P^T=P,\quad \operatorname{tr}P=0,\quad Q^T=-Q.
\]

For a tracefree symmetric \(6\times6\) matrix,

\[
|Pe_1|^2\le\frac56|P|^2.
\tag{8}
\]

Indeed, the diagonal entry \(P_{11}\) forces the other five diagonal entries to have sum \(-P_{11}\), and hence squared sum at least \(P_{11}^2/5\); the off-diagonal entries in the first column occur twice in the matrix norm. Applying a fixed Young inequality to \(Me_1=Pe_1+Qe_1\) gives

\[
|du|^2\le a|\nabla B|^2+C|F|^2,
\qquad a<1.
\tag{9}
\]

For example, \(a=11/12\) works after adjusting the numerical constant. The estimate extends across the zero set in the usual almost-everywhere sense. For

\[
b=(|B|^2+k^2)^{1/2},\qquad k>0,
\]

one has \(|db|\le|du|\), so (9) also holds with \(db\).

The strict inequality \(a<1\) is the reason a truncated test with a decreasing weight can be used. Ordinary Kato alone would lose precisely this coercivity.

## Truncated testing across the singular set

Fix \(p\ge2\) and \(N>k\). Choose a positive piecewise smooth weight, with an immaterial smoothing at \(N\),

\[
h_N(t)=
\begin{cases}
t^{p-2},&t\le N,\\
N^{p-1}/t,&t\ge N.
\end{cases}
\tag{10}
\]

Its useful properties are

\[
t h_N'(t)\ge-h_N(t),\qquad
|t h_N'(t)|\le C p\,h_N(t),\qquad
t^2h_N(t)\le N^{p-1}t.
\tag{11}
\]

Test the smooth regular-locus Bochner identity with \(\chi_j^2h_N(b)B\). Ricci-flatness and (2) give

\[
\int_U\langle\nabla B,\nabla(\chi_j^2h_N(b)B)\rangle
=\int_U\langle F,d(\chi_j^2h_N(b)B)\rangle.
\tag{12}
\]

The part on the left without \(d\chi_j\) is

\[
\chi_j^2h_N(b)|\nabla B|^2
+\chi_j^2b h_N'(b)|db|^2.
\]

By (9) and the first inequality in (11), it bounds below a fixed positive multiple of \(\chi_j^2h_N(b)|\nabla B|^2\), up to \(C\chi_j^2h_N(b)|F|^2\). The differentiated weight on the right contributes at most \(Cp\chi_j^2h_N(b)|F||\nabla B|\). Young's inequality absorbs that term and the \(d\chi_j\)-cross term, giving

\[
\int_U\chi_j^2h_N(b)|\nabla B|^2
\le Cp^2\int_U\chi_j^2h_N(b)|F|^2
+C\int_Uh_N(b)b^2|d\chi_j|^2.
\tag{13}
\]

For fixed \(N\), the last integral is at most

\[
N^{p-1}\|b\|_2\|d\chi_j\|_4^2\longrightarrow0.
\tag{14}
\]

This is the place where critical four-capacity is needed; \(A_0\in L^2\) and ordinary two-capacity would not justify the same limit. Taking \(j\to\infty\) first yields (13) without its boundary term.

Let \(G_N(t)=\int_k^t\sqrt{h_N(s)}\,ds\). It has growth \(O_N(\sqrt t)\) at infinity, so \(G_N(b)\in L^2\), and (13) gives its finite \(L^2\) gradient. Bounded scalar truncations and the ordinary two-capacity cutoffs extend \(G_N(b)\) to \(W^{1,2}(Z)\). Thus the global scalar Sobolev inequality is applicable; no vector-domain closure assertion is needed.

Take \(k=\|F\|_\infty+\delta\), \(\delta>0\). Since \(|F|\le b\), the preceding estimate, Sobolev, and then \(N\to\infty\) give, whenever \(b\in L^p\),

\[
\int_Z|d(b^{p/2})|^2\le Cp^4\int_Z b^p,
\qquad
\|b\|_{3p/2}\le(Cp^4)^{1/p}\|b\|_p.
\tag{15}
\]

Starting with \(p=2\), which is available from (7), Moser iteration proves

\[
\|B\|_\infty
\le C(D)\bigl(\|A_0\|_2+\|F\|_\infty\bigr).
\tag{16}
\]

Letting \(\delta\downarrow0\) includes \(F=0\). This completes the boundedness part of Theorem 1.

## Energy and derivative control after boundedness

The \(p=2\) part of the argument already gives \(\nabla B\in L^2(U)\). Now use ordinary two-capacity cutoffs in the unweighted identity. Since \(B\) is bounded, the new cutoff error tends to zero, and

\[
\|\nabla B\|_2^2=\|d_UB\|_2^2=\|F\|_2^2.
\tag{17}
\]

This also constructs graph-norm approximations by compactly supported smooth regular one-forms.

The one-form gap from [metric-regular-period-gap.md](metric-regular-period-gap.md) can be applied without assuming a singular-space Hodge comparison: transfer each fixed compactly supported approximation to the smooth \(X_i\), apply their gap, pass to the regular limit, and then remove the cutoff. It gives

\[
\|B\|_2\le C(D)\|F\|_2.
\tag{18}
\]

Applying (16) to this Coulomb primitive gives a bound depending only on \(D\) and \(\|F\|_\infty\). This optional quantitative refinement retains exactly the ordinary topology dependency of the cited gap theorem.

Finally, the regularity-scale Whitney argument already used in [metric-form-correction.md](metric-form-correction.md#derivative-control-below-the-codimension-four-threshold) applies to the real Dirac system \((d+d^*)B=F\) on \(U\). Cheeger–Naber's inverse-scale integral bound passes to the limit on exhausting regular cores. Summing the local first-order elliptic estimates yields

\[
\|\nabla B\|_q\le C(D,q)
\bigl(\|F\|_q+\|B\|_\infty\bigr),
\qquad 1<q<4.
\tag{19}
\]

This proves (3). No endpoint \(q=4\) derivative estimate is claimed.

## What transfers to the approximants

Suppose additionally that smooth bounded forms \(F_i\) on the \(X_i\) converge smoothly to \(F\) on every fixed regular core, and have one uniform norm bound. Choose smooth cutoffs \(\chi_k\), compactly supported in \(U\), with \(\chi_k\to1\) and \(\|d\chi_k\|_q\to0\) for every fixed \(q<4\). Boundedness of \(B\) gives

\[
d_U(\chi_kB)-F
=(\chi_k-1)F+d\chi_k\wedge B\longrightarrow0
\quad\text{in }L^q(U),\qquad q<4,
\tag{20}
\]

and \(d_U^*(\chi_kB)=-\langle d\chi_k,B\rangle\to0\) in the same range.

Transport each fixed \(\chi_kB\) through the smooth convergence embeddings and extend it by zero. A slow diagonal choice gives smooth one-forms \(B_i\) on \(X_i\) with

\[
\|B_i\|_\infty\le C,\qquad
\|dB_i-F_i\|_q+\|d_i^*B_i\|_q\longrightarrow0
\quad(1<q<4).
\tag{21}
\]

The complement of a large regular core has small volume, so the uniform bound for \(F_i\) handles its omitted part. All claimed convergence is in the displayed finite-exponent range.

In particular, if \(F=\omega-\sum_j a_j\alpha_j\) is the transgression obtained from the real Čech class and \(F_i=\omega_i-\sum_j a_j\alpha_{j,i}\), then (21) gives

\[
\omega_i-\sum_j a_j\alpha_{j,i}-dB_i\longrightarrow0
\quad\text{in }L^q,\qquad q<4.
\tag{22}
\]

It does not make this difference identically zero, or give a uniform supremum bound for \(dB_i\). The derivative of the cutoff is the remaining source of possible concentration. Thus the theorem supplies a bounded actual transgression and a precise approximate-curvature transfer, but does not by itself produce a nef integral class or basepoint-free sections in arbitrary Picard rank.

The new ingredients are the critical-capacity construction, the truncated refined-Kato argument, and the domain-safe Coulomb regularization. The scalar Sobolev, regularity-scale, and optional one-form-gap inputs retain their earlier stated scope and source status.
