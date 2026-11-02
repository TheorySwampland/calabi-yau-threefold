# A Čech class from local square integrable primitives

Date: 2026-11-01. Status: a new metric-only selector criterion and a weak radial-homotopy criterion, awaiting independent review. General production of the required local primitives remains open.

## Result

Let \(Z\) be a compact noncollapsed Gromov–Hausdorff limit of the normalized bounded-diameter Ricci-flat strict Calabi–Yau threefolds in [metric-topological-line-selector.md](metric-topological-line-selector.md). Write \(U=Z^{\rm reg}\) for the smooth Einstein regular locus, \(S=Z\setminus U\), and \(\omega\) for its parallel limiting Kähler form. No analytic realization of \(Z\) is assumed.

**Theorem 1.** Retain the local regular-locus first-homology theorem used in [metric-regular-period-gap.md](metric-regular-period-gap.md). Suppose every point of \(Z\) has a neighborhood \(O\) and a weak one-form \(A_O\) on \(O\cap U\) such that

\[
d_UA_O=\omega,
\qquad A_O\in L^2_{\rm loc}(O,\mu),
\tag{1}
\]

where local integrability includes neighborhoods of \(S\), and \(\mu\) is the limiting volume measure. Then

\[
\check H^2(Z,\mathbf R)\ne0,
\]

and \(Z\) carries an actual topological complex line bundle of infinite tensor order. Consequently, in the Picard-one setting, the primitive degrees of the approximants are bounded by the topological selector theorem.

More generally, \(L^2\) in (1) can be replaced by \(L^p\) for any

\[
\frac43<p<4.
\tag{2}
\]

The theorem requires neither bounded local primitives, continuous primitives, local contractibility of \(Z\), nor a general de Rham comparison theorem for the RCD exterior complex. All exterior derivatives below are ordinary distributional derivatives on the smooth manifold \(U\).

The interval (2) has two distinct uses: \(p<4\) removes scalar primitives across \(S\), while \(p'=p/(p-1)<4\) removes the boundary term in the final Stokes argument.

## Metric and local topology input

The standard Einstein-limit package gives

\[
\dim_{\rm H}S\le2,
\qquad \mu(B_r(x))\le Cr^6,
\qquad \mu(S)=0.
\tag{3}
\]

In particular, every compact portion of \(S\) has zero \(W^{1,q}\)-capacity for \(1<q<4\). To see the needed cutoff statement directly, cover it by balls of radii tending to zero with \(\sum r^{6-q}\to0\), and take the maximum of Lipschitz ball cutoffs. The complements \(\chi_j\) satisfy

\[
0\le\chi_j\le1,
\quad\chi_j=0\text{ near }S,
\quad\chi_j\to1\text{ off }S,
\quad\|d\chi_j\|_q\to0.
\tag{4}
\]

The scalar doubling, local Poincaré and Sobolev properties also pass to the limit.

The additional ordinary topology input is [Sun–Wang–Zhang, arXiv:2505.02630v1, Theorem 1.1](https://arxiv.org/html/2505.02630v1): after restricting from a sufficiently small regular ball to a fixed larger one, the image of integral first homology is torsion. Thus any real de Rham class on the larger regular neighborhood restricts to zero in degree one on a smaller neighborhood. Their regular-geodesic statement, Lemma 2.5, allows regular endpoints in a smaller ball to be connected inside a controlled larger ball. These are the same inputs and source status retained in [metric-regular-period-gap.md](metric-regular-period-gap.md#source-input); no higher-degree local homology conclusion is attributed to that source.

## Unbounded scalar primitives extend in Sobolev space

**Lemma 2.** Let \(1<p<4\). If a distributionally closed regular one-form \(\alpha\) is locally \(L^p\) up to \(S\), then every point of \(Z\) has a smaller neighborhood on which

\[
\alpha=d_U f,
\qquad f\in W^{1,p}_{\rm loc}(Z).
\tag{5}
\]

**Proof.** Work with nested balls, leaving room for all paths and restrictions inside the domain where \(\alpha\) is defined. Ordinary distributional de Rham theory on the smooth regular locus associates a real degree-one class to \(\alpha\). The local first-homology statement makes this class zero after shrinking. Hence \(\alpha=d_Uf\) for a distribution \(f\) on the smaller regular region. Since its distributional first derivatives belong to \(L^p\), one has \(f\in W^{1,p}_{\rm loc}(U)\).

Choose the balls so that their still smaller regular portion lies in a single connected component of this exactness domain; regular minimizing geodesics provide this after another shrinking. Fix the additive constant of \(f\) there. The issue is now its possible growth at \(S\).

For \(N>0\), truncate

\[
f_N=\max\{-N,\min\{f,N\}\}.
\]

For each fixed \(N\), boundedness of \(f_N\), its local \(L^p\) gradient bound \(|df_N|\le|\alpha|\), and zero \(p\)-capacity of \(S\) extend it to \(W^{1,p}\) on the smaller metric ball. One can verify this by multiplying by (4): the extra gradient term is at most \(N\|d\chi_j\|_p\), which tends to zero for fixed \(N\).

Apply the local Poincaré inequality on a fixed inner ball \(B\), using a slightly larger ball \(B'\) inside the exactness domain. If \(m_N\) is the average of \(f_N\) over \(B\), then

\[
\|f_N-m_N\|_{L^p(B)}
\le Cr\|\alpha\|_{L^p(B')}.
\tag{6}
\]

Choose a measurable set \(K\Subset B\cap U\) of positive measure on which \(|f|\le M\). Such a set exists because \(f\) is finite almost everywhere on a regular subball. For \(N\ge M\),

\[
|m_N|\mu(K)^{1/p}
\le\|f_N-m_N\|_{L^p(K)}+M\mu(K)^{1/p}.
\tag{7}
\]

Thus the means and the \(W^{1,p}\) norms are uniformly bounded. Weak compactness and \(f_N\to f\) almost everywhere give a \(W^{1,p}\) extension of \(f\), with derivative \(\alpha\) on \(U\). This proves (5). No boundedness or continuity of the untruncated primitive was assumed. ∎

## The sheaf construction

Fix \(p\) in (2). Define sheaves on the metric space \(Z\) by

\[
\mathcal F_p^0=W^{1,p}_{\rm loc},
\qquad
\mathcal F_p^1(O)=
\{A:\ A,d_UA\text{ are locally }L^p\text{ up to }S\text{ in }O\}.
\tag{8}
\]

In the second expression, \(A\) is a measurable one-form on \(O\cap U\), and its exterior derivative is distributional on \(U\). Let

\[
\mathcal Z_p^1=\ker(d_U:\mathcal F_p^1\to L^p_{\rm loc}(\Lambda^2T^*U)),
\qquad
\mathcal B_p^2=\operatorname{im}(d_U:\mathcal F_p^1\to L^p_{\rm loc}(\Lambda^2T^*U))
\tag{9}
\]

where the image is the sheaf image, so being a section of \(\mathcal B_p^2\) means admitting local \(L^p\) primitives.

Ordinary locally Lipschitz partitions of unity preserve both sheaves in (8). For \(\mathcal F_p^1\), the weak product formula is

\[
d_U(\rho A)=d\rho\wedge A+\rho\,d_UA.
\]

Thus \(\mathcal F_p^0\) and \(\mathcal F_p^1\) are fine. No smooth partition on the full singular space is needed. A Sobolev function with zero derivative is locally constant by the local Poincaré inequality; the smooth regular locus has full measure. Lemma 2 therefore proves the exactness of

\[
0\longrightarrow\mathbf R_Z
\longrightarrow\mathcal F_p^0
\xrightarrow{d_U}\mathcal Z_p^1
\longrightarrow0.
\tag{10}
\]

There is also the tautological exact sequence

\[
0\longrightarrow\mathcal Z_p^1
\longrightarrow\mathcal F_p^1
\xrightarrow{d_U}\mathcal B_p^2
\longrightarrow0.
\tag{11}
\]

Their long exact sequences and fineness identify

\[
\frac{\Gamma(Z,\mathcal B_p^2)}
{d_U\Gamma(Z,\mathcal F_p^1)}
\simeq H^1(Z,\mathcal Z_p^1)
\simeq H^2(Z,\mathbf R_Z)
\simeq\check H^2(Z,\mathbf R).
\tag{12}
\]

The last equality is the sheaf–Čech comparison on a paracompact metric space. It is not an identification with arbitrary singular cohomology.

Under (1), the bounded closed form \(\omega\) is a global section of \(\mathcal B_p^2\), and (12) defines its class \(\kappa_\omega\). If that class were zero, there would be a global \(A\in L^p(Z)\) satisfying \(d_UA=\omega\). Here global integrability follows from compactness and the local requirements in (8).

Choose the cutoffs (4) with exponent \(p'<4\). Distributional integration by parts on \(U\) gives

\[
\int_U\chi_j\omega^3
=-\int_Ud\chi_j\wedge A\wedge\omega^2.
\tag{13}
\]

One may smooth each cutoff on its compact regular support before applying this identity. Since \(\omega\) is parallel, its norm is uniformly bounded, and the error is at most

\[
C\|A\|_p\|d\chi_j\|_{p'}\longrightarrow0.
\tag{14}
\]

The left side tends to the positive total Kähler volume. This contradiction proves \(\kappa_\omega\ne0\).

## From the real Čech class to an actual line bundle

For compact metric spaces, no local-connectivity assumption is needed for

\[
\operatorname{Pic}_{\rm top}(Z)\simeq\check H^2(Z,\mathbf Z).
\tag{15}
\]

This follows from the continuous exponential sequence and the fine sheaf of continuous real functions; an explicit primary reference is [Gogić–Timoney, Remark 5.10](https://arxiv.org/pdf/1601.06848v2#page=13).

Finite open covers are cofinal among covers of a compact space. Their nerves are finite simplicial complexes, and flat change of coefficients gives

\[
H^2(N(\mathcal U),\mathbf Z)\otimes\mathbf R
\simeq H^2(N(\mathcal U),\mathbf R).
\]

Tensor products commute with filtered colimits, so

\[
\check H^2(Z,\mathbf Z)\otimes\mathbf R
\simeq\check H^2(Z,\mathbf R).
\tag{16}
\]

Since the right side is nonzero, the integral group contains an infinite-order element. Equation (15) makes this an actual infinite-order complex line bundle, proving Theorem 1. In particular, torsion of every line bundle already forces real Čech degree-two vanishing; a common torsion exponent is stronger than needed for this contradiction.

## A weak radial-homotopy production criterion

The local analytic target in (1) is weaker than a uniform Lipschitz contraction of a whole neighborhood, or controlled representatives for every two-cycle.

**Proposition 3.** Let \(B\) be a sufficiently small metric neighborhood, and suppose a family \(F_t\), \(t\ge0\), is defined on its regular part, with \(F_0=\mathrm{id}\), regular image, and velocity \(b_t\). It suffices that the distributional Cartan identity on \(B\cap U\) holds for every finite \(T\):

\[
F_T^*\omega-\omega
=d_U\int_0^T F_t^*(\iota_{b_t}\omega)\,dt,
\tag{17}
\]

and that

\[
\|F_T^*\omega\|_{L^2(B)}\longrightarrow0,
\qquad
\int_0^\infty
\|F_t^*(\iota_{b_t}\omega)\|_{L^2(B)}\,dt<\infty.
\tag{18}
\]

Then \(\omega\) has an \(L^2\) primitive on \(B\cap U\).

**Proof.** The integral in (17) converges in \(L^2\) by (18). Passing to the limit distributionally gives

\[
A=-\int_0^\infty F_t^*(\iota_{b_t}\omega)\,dt,
\qquad d_UA=\omega.
\tag{19}
\]

This is exactly (1). ∎

For classical smooth flows staying in \(U\), (17) is the ordinary Cartan homotopy formula. For a merely almost-everywhere regular Lagrangian flow, the validity of (17) is an additional step: almost-everywhere existence or a pointwise approximate differential alone is not substituted for a weak exterior-derivative identity.

Here is a quantitative sufficient condition for (18) which permits nonuniform distortion. Suppose, on a ball of radius \(r\),

\[
|b_t(F_tx)|\le Cr e^{-t},
\qquad |dF_t(x)|\le e^{-t+G_t(x)},
\tag{20}
\]

and, for some \(\delta>0\),

\[
\int_B e^{4G_t}\,d\mu\le C_B e^{(4-\delta)t}
\qquad(t\ge0).
\tag{21}
\]

Then boundedness of \(\omega\) gives

\[
\|F_t^*\omega\|_2
\le C e^{-2t}\left(\int_B e^{4G_t}\right)^{1/2}
\le C'e^{-\delta t/2},
\tag{22}
\]

and, by Hölder,

\[
\|F_t^*(\iota_{b_t}\omega)\|_2
\le Cr e^{-2t}\left(\int_Be^{2G_t}\right)^{1/2}
\le C'r e^{-(1+\delta/4)t}.
\tag{23}
\]

Thus (18) holds. A uniform exponential moment in (21) is sufficient, but the displayed subcritical exponential growth is also allowed.

For a smooth inward gradient flow \(b_t=-\nabla f_t\), the differential estimate in (20) follows from

\[
G_t(x)=\int_0^t e_s(F_sx)\,ds,
\qquad
e_s=\max\{0,\lambda_{\max}(I-\operatorname{Hess}f_s)\}.
\tag{24}
\]

Indeed, differentiating the length of a transported tangent vector gives the Gronwall inequality \(\partial_t|dF_tv|\le(-1+e_t(F_tx))|dF_tv|\). This identifies an explicit exponential-moment target for the accumulated failure of radial contraction. Uniform pointwise control of that failure is unnecessary for (21).

An exact Kähler cone satisfies (17)–(21) with \(F_t(r,y)=(e^{-t}r,y)\) and \(G_t=0\), even when its link is singular: radial dilation preserves its smooth regular stratum. The criterion must hold on an actual neighborhood of \(Z\), not only on a tangent cone.

## A published geometric sector

There is also a metric-geometric setting in which the required local primitives are already available. Suppose neighborhoods of \(Z\) admit homeomorphisms to normal real subanalytic pseudomanifolds which identify regular strata by \(C^2\) diffeomorphisms and compare their Riemannian metrics uniformly with the induced Euclidean metrics on those strata. Normality here means the topological pseudomanifold condition of connected regular links; it is not complex-analytic normality.

[Valette, *L∞ cohomology is intersection cohomology*, Theorem 1.2.2, Proposition 3.0.5 and §4.2](https://www.impan.pl/~gvalette/linfinity.pdf) supplies local bounded primitives on such normal subanalytic models. His proof uses bounded weak forms and regular-stratum contractions, with a regularization step in Proposition 4.1.3. Uniform metric comparison transfers the local bounded-primitivity statement to \(Z\), and hence supplies (1). Therefore this real metric-model sector has an infinite-order topological line bundle and satisfies the rank-one degree bound.

This condition does not ask for holomorphic charts. It is nevertheless extra geometric information, and no assertion that every Ricci-flat GH limit possesses such a model is made here.

## What the available Hessian estimate does not yet give

The known \(L^q\), \(q<4\), control of inverse regularity radius or heat-radial Hessians does not by itself yield (18) or (21). The actual RCD flow theorem has an exponential dependence on an accumulated integrable distortion function: see [Bruè–Deng–Semola, *Improved regularity estimates for Lagrangian flows on RCD(K,N) spaces*, Theorem 1.6, equations (1.10)–(1.11)](https://cvgmt.sns.it/media/doc/paper/5080/ImprovedRegularity_final.pdf#page=4). Its control of that exponent in a finite \(L^q\) space does not supply its exponential moment.

This is a genuine estimate gap. On a probability space there are functions in every finite \(L^q\) whose exponential is not integrable, for instance \(G(s)=(\log(1/s))^2\) on \((0,1)\). Nor does an almost-everywhere flow bound control a prescribed two-cycle, which has zero six-dimensional volume. Proposition 3 avoids the prescribed-cycle requirement, but still requires the weak Cartan identity and the two-form pullback estimates in (18).

Thus the new production target is a local weak \(L^2\) homotopy for \(\omega\), with (21) as one concrete sufficient distortion estimate. The sheaf-to-bundle step is complete under that target; the passage from the presently known Hessian estimates to such an actual homotopy remains unresolved. The ordinary Sun–Wang–Zhang source dependency, and its recorded unused-source caveat, remain exactly as stated in the linked one-form-gap note.
