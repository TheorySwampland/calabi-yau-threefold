# Cofactor entropy and global foliation extension

Date: 2026-10-27. Status: derived a determinant-degree vanishing theorem for an absolutely continuous directed current, allowing its density to vanish, and a continuation criterion across a fixed analytic subset. An actual compact Chern-null Ricci-flat path also separates the cofactor target from strong trace integrability. Independent mathematical review remains pending. Neither a global holomorphic line nor the required cofactor integrability has been obtained from the unrestricted residual Ricci-flat path.

This continues [cofactor mass and spectral collision](general-cofactor-collision-selection.md) and [trace moment and removable foliation defect](general-trace-moment-foliation.md). The new point is that a positive lower bound for the transverse metric is unnecessary in the determinant-extension step. The weighted expression is of the form \(\rho\log\rho\), so zero cofactor density does not obstruct that step once a holomorphic line has been constructed.

## Result

Let \(X\) be a smooth compact Kähler threefold with \(K_X\simeq\mathcal O_X\). Let \(\mathcal F\subset T_X\) be a saturated coherent rank-one subsheaf. It is a line bundle, although its inclusion can vanish on an analytic subset \(S\) of complex codimension at least two.

Let \(T\) be a positive closed current of bidegree \((2,2)\) whose coefficients belong to \(L^r\), for some \(r>2\), with respect to a fixed smooth metric. Assume that \(T\) is directed by \(\mathcal F\): outside \(S\), its positive tangent bivector belongs to \(\mathcal F\otimes\overline{\mathcal F}\) almost everywhere. Zero density is permitted on an arbitrary measurable set.

Then

\[
\boxed{c_1(\mathcal F^*)[T]=0.}
\tag{GE1}
\]

No representation \(T=\beta^2\) is required. If \(S\) is finite, the same conclusion holds for \(r>3/2\). If \(\mathcal F\) is a regular line subbundle, \(r>1\) suffices.

In particular, let \(\beta\) be a closed positive \((1,1)\)-form with \(L^p\) coefficients, \(p>4\), and let \(\alpha=[\beta]\). Suppose that the direction of \(\beta^2\), wherever its density is positive, agrees with a saturated holomorphic line \(\mathcal F\). Then

\[
c_1(\mathcal F^*)\alpha^2=0.
\tag{GE2}
\]

This conclusion does not require \(\beta\ge a(I-P_{\mathcal F})\), does not require \(\beta\) to have rank two almost everywhere, and imposes no condition on the kernel of \(\beta\) where \(\beta^2=0\).

## Weighted determinant potential

Fix a nowhere-vanishing holomorphic volume form \(\Omega\), a Ricci-flat background metric \(g_0\), and a smooth Hermitian metric \(h_{\mathrm{ref}}\) on \(\mathcal F^*\). The normalization of \(\Omega\) only changes constants below.

On a local trivialization of \(\mathcal F\), let \(v\) be its holomorphic image in \(T_X\), and put

\[
\eta=\iota_v\Omega.
\]

The directedness hypothesis gives, on \(X\setminus S\),

\[
T=\tau\,\eta\wedge\overline\eta,
\qquad \tau\ge0,
\tag{GE3}
\]

with the harmless fixed positivity convention absorbed into \(\tau\). Under a frame change \(v\mapsto gv\), the coefficient changes by \(\tau\mapsto |g|^{-2}\tau\). Thus \(\tau\) is the coefficient of a possibly degenerate Hermitian metric on \(\mathcal F^*\).

Write

\[
b=h_{\mathrm{ref}}(v^*,v^*),
\qquad
a=|\eta|_{g_0}^2 b,
\qquad
\rho=\operatorname{tr}_{g_0}T.
\tag{GE4}
\]

The function \(a\) is globally defined, smooth and nonnegative; its zero set is exactly \(S\). Choose the fixed convention in the trace so that

\[
\rho=\tau|\eta|_{g_0}^2,
\qquad
\frac{\tau}{b}=\frac{\rho}{a}.
\tag{GE5}
\]

Where \(\rho>0\), define

\[
u=-\log(\tau/b)=\log a-\log\rho.
\]

The scalar \(u\) need not be finite or integrable where \(\rho\) vanishes. The object needed by the proof is instead the global \((2,2)\)-form

\[
\boxed{
\Psi=uT=(\log a)T-(\log\rho)T,
}
\tag{GE6}
\]

where \((\log\rho)T\) is set to zero on \(\{\rho=0\}\). Values on \(S\), a set of background measure zero, are immaterial.

For every \(1<s<r\),

\[
\Psi\in L^s(X).
\tag{GE7}
\]

Indeed, positivity gives \(|T|_{g_0}\asymp\rho\), and \(\rho\in L^r\). The inequality

\[
x|\log x|\le C_\epsilon(1+x^{1+\epsilon}),
\qquad x\ge0,
\tag{GE8}
\]

with \(s(1+\epsilon)<r\), controls the second term of (GE6). Locally, \(a\) is comparable to the sum of squared absolute values of finitely many holomorphic functions, times a smooth positive function. Consequently \(\log a\) belongs to every finite local \(L^q\) space. One can see this directly from a local Łojasiewicz lower bound by a power of the distance to its analytic zero set. Hölder's inequality, with \(q=rs/(r-s)\), controls the first term of (GE6).

The factor \(\rho\) in (GE8) is essential. Estimating \(\log\rho\) separately would reintroduce an unjustified inverse-density hypothesis.

## Flow-box identity

On a regular holomorphic flow box, choose coordinates \((z,w_1,w_2)\) with

\[
\mathcal F=\langle\partial_z\rangle,
\qquad
\Omega=f(z,w)\,dz\wedge dw_1\wedge dw_2,
\]

where \(f\) is holomorphic and nowhere zero. Directedness writes

\[
T=q(z,w)\,dV_w,
\tag{GE9}
\]

where \(dV_w\) is the fixed positive transverse \((2,2)\)-form. Since \(dT=0\), distributional differentiation in the leaf coordinate gives

\[
\partial_zq=\bar\partial_zq=0.
\]

Thus \(q=q(w,\bar w)\). In the frame \(v=\partial_z\), (GE3) gives \(\tau=q/|f|^2\), and therefore

\[
\Psi=
\bigl(-q\log q+q\log|f|^2+q\log b\bigr)dV_w.
\tag{GE10}
\]

The first term is a locally integrable transverse top-degree form independent of \(z\), so its \(dd^c\) vanishes. The second term also has zero \(dd^c\), since \(\log|f|^2\) is pluriharmonic and \(T\) is closed. For the last term, the smooth product rule applies. Using \(c_1(\mathcal F^*,h_{\mathrm{ref}})=-dd^c\log b\), we obtain

\[
c_1(\mathcal F^*,h_{\mathrm{ref}})\wedge T+dd^c\Psi=0
\quad\text{on }X\setminus S.
\tag{GE11}
\]

This calculation remains valid on the entire flow box when \(q\) vanishes, using \(0\log0=0\). No separate regularity of the zero-density set is used.

## Removal at the sheaf singularity

Define globally

\[
\mathscr R=
c_1(\mathcal F^*,h_{\mathrm{ref}})\wedge T+dd^c\Psi.
\tag{GE12}
\]

Its support is contained in \(S\). Choose \(2<s<r\). Equation (GE7) implies

\[
\mathscr R\in W^{-2,s}_{\mathrm{loc}},
\qquad
s'=\frac{s}{s-1}<2.
\tag{GE13}
\]

An analytic subset of complex codimension at least two in a threefold has real Hausdorff dimension at most two. The strict inequality

\[
\dim_{\mathrm H}S\le2<6-2s'
\tag{GE14}
\]

makes such a set removable for a distribution in \(W^{-2,s}\). This is [Hewett–Moiola, Theorem 2.12(i), manuscript page 8](https://arxiv.org/pdf/1507.02698#page=8), applied locally with Sobolev order \(-2\). Equivalently, smooth cutoffs equal to one near the analytic set can be chosen with \(W^{2,s'}\) norm tending to zero. Pairing (GE12) with these cutoffs proves \(\mathscr R=0\).

Finally, pair (GE12) with the constant function one. The global \(dd^c\)-term integrates to zero and yields (GE1).

If \(S\) is finite, choose \(3/2<s<r\), so \(s'<3\) and \(0<6-2s'\). The same proof applies. If \(S\) is empty, there is no supported defect to remove, and (GE7) with any \(s>1\) is enough. No assertion is made at an endpoint exponent.

For (GE2), the ordinary coefficient square \(\beta^2\) belongs to \(L^{p/2}\), is closed, and represents \(\alpha^2\). To verify the last two assertions, write \(\beta=\theta+dd^c\phi\), use elliptic regularity to obtain \(\phi\in W^{2,p}\), and approximate \(\phi\) smoothly in that space. The coefficient squares then converge strongly in \(L^{p/2}\). Apply (GE1) to \(T=\beta^2\).

## A fixed analytic exceptional set

There is a useful alternative to constructing a global Sobolev projection with a degree bound.

Suppose \(Z\subset X\) is a fixed analytic subset of complex codimension at least two. Suppose the cofactor current \(T\) has \(L^r\) coefficients for \(r>2\), and its positive-density direction is the restriction of a holomorphic line subbundle

\[
\mathcal L\subset T_X|_{X\setminus Z}.
\tag{GE15}
\]

Then \(\mathcal L\) extends to a saturated coherent rank-one subsheaf \(\mathcal F\subset T_X\), and (GE1) applies. No bound on the degree of approximating spectral lines is required for this continuation statement.

Here the extension is meromorphic before saturation. In a local trivialization of \(T_X\), the line defines a holomorphic map to \(\mathbf P^2\). Its affine coordinate ratios are meromorphic functions on the complement of \(Z\). Levi's meromorphic extension theorem extends them across \(Z\); clearing finitely many local denominators defines a meromorphic line. The local lines agree by uniqueness, and their saturated images give \(\mathcal F\). The codimension-two meromorphic extension theorem is recalled, for example, in [Merker–Porten, §2, manuscript page 3](https://arxiv.org/pdf/0704.3216#page=3). This argument uses the inclusion into the fixed tangent bundle, rather than an extension assertion for an arbitrary abstract line bundle.

Because \(T\) is absolutely continuous, it gives no coefficient mass to \(Z\). Thus its directedness on \(X\setminus Z\) is exactly the almost-everywhere directedness needed in (GE1).

The analytic nature of \(Z\) is a substantive condition. Neither small cofactor mass on a moving collision region nor a measurable zero-density set supplies it. In particular, the flat spectral-charge example in the [collision note](general-cofactor-collision-selection.md#flat-spectral-charge) has a real-codimension-three crossing set and does not satisfy (GE15) for an analytic exceptional set of complex codimension at least two.

## Compact trace obstruction

The direct-current formulation is substantially weaker than requiring a strong metric-trace moment, even along an actual compact linear cohomology path with the Chern-null and proportional-square identities.

Let \(S\to A/\{\pm1\}\) be a Kummer K3 resolution, let \(a\) be the pullback of an ample orbifold class, and let \(E\) be an elliptic curve. Set

\[
X=S\times E,
\qquad
\alpha=p_S^*a,
\qquad
H=p_S^*h+p_E^*e,
\]

where \(h,e\) are Kähler classes. Let \(\omega_{S,t}\) be Ricci-flat in \(a+th\) and let \(\eta_E\in e\) be flat. The unique Ricci-flat metric in \(\alpha+tH\) is

\[
\omega_t=p_S^*\omega_{S,t}+t p_E^*\eta_E.
\tag{GE16}
\]

This path satisfies

\[
\nu(\alpha)=2,
\qquad
c_2(X)\alpha=0,
\qquad
\alpha^2=\frac{a^2}{24}\,c_2(X),
\qquad
c_3(X)=0.
\tag{GE17}
\]

Fix a smooth Ricci-flat \(\omega_{S,0}\) independently of \(t\) and use \(\omega_0=p_S^*\omega_{S,0}+p_E^*\eta_E\). Ricci-flatness on \(S\) gives a spatially constant volume ratio

\[
\omega_{S,t}^2=A_t\omega_{S,0}^2,
\qquad
A_t\longrightarrow A_0>0.
\tag{GE18}
\]

Consequently,

\[
\omega_t^2
=A_t p_S^*\omega_{S,0}^2
+2t p_S^*\omega_{S,t}\wedge p_E^*\eta_E
\longrightarrow A_0p_S^*\omega_{S,0}^2
\quad\text{strongly in }L^1.
\tag{GE19}
\]

The second summand is positive and has \(L^1\) mass \(O(t)\) by cohomology. The limiting cofactor current is smooth and is directed by the global elliptic-factor line.

Nevertheless,

\[
\boxed{
\lim_{t\downarrow0}
\|\operatorname{tr}_{g_0}g_t\|_{L^p}=\infty
\qquad\text{for every }p\ge2.
}
\tag{GE20}
\]

Indeed, the K3 metrics converge smoothly away from the exceptional curves to the pullback of the flat orbifold metric; see [Tosatti, §5, printed page 770](https://ems.press/content/serial-article-files/31676#page=16). In a resolution chart near an exceptional curve, write on a local double cover

\[
(z_1,z_2)=(u^{1/2},u^{1/2}v).
\]

The pullback of the Euclidean metric has

\[
g_{u\bar u}=\frac{1+|v|^2}{4|u|},
\]

and an arbitrary flat positive Hermitian metric is uniformly comparable to it. Its trace against a smooth background is therefore bounded below by \(c/|u|\). The normal-disk integral of \(|u|^{-p}\) diverges for \(p\ge2\). Smooth convergence off the exceptional curve and Fatou's lemma prove (GE20).

This is not a counterexample to residual selection: \(X\) has reduced holonomy, a rational nef Chern-zero class, and Chern-null prime divisors \(C\times E\) for the exceptional curves \(C\). It shows, however, that the compact Ricci-flat equation, \(\nu(\alpha)=2\), \(\alpha^2\propto c_2(X)\), and Euler zero do not imply the trace moments used in the previous extraction argument. A proof of those moments in the residual would have to use its additional geometry. A direct theorem about the cofactor current would avoid imposing a trace estimate that already fails in this genuine compact Chern-null path.

## Consequence in the prime-free residual

Assume the established residual hypotheses

\[
\alpha\in\operatorname{Nef}(X),\qquad
\nu(\alpha)=2,
\qquad \alpha^2=\kappa c_2(X),\quad\kappa>0,
\]

together with strict positivity of \(c_2(X)\) on every prime divisor and the absence of a nonzero rational nef Chern-zero class. The [determinant Chern gap](general-prime-free-null-selection.md#the-determinant-gap) gives

\[
c_2(X)c_1(\mathcal F^*)>0
\tag{GE21}
\]

for every saturated holomorphic line \(\mathcal F\subset T_X\).

It follows from (GE1) that there cannot be a positive closed \(L^r\) current, \(r>2\), in the class \(\kappa c_2(X)\) directed by such a line. Applied to a Ricci-flat cofactor limit, this gives the sharper conditional endpoint:

\[
\boxed{
\begin{gathered}
\sup_t\|\operatorname{tr}_{g_0}g_t\|_{L^p}<\infty,
\quad p>4,\\
\text{the limiting cofactor direction admits a global meromorphic continuation}
\end{gathered}
\quad\Longrightarrow\quad
\text{the stated residual branch is impossible.}
}
\tag{GE22}
\]

The current convergence and weighted rank-one direction needed here are supplied by the [cofactor compactness theorem](general-cofactor-collision-selection.md#conditional-current-and-direction-compactness), which only requires \(p>3\). The stronger exponent in (GE22) is used for removal at possible curve singularities of the continued line. A direct \(L^{2+\epsilon}\) bound for the cofactor current can replace the \(L^{4+\epsilon}\) metric-trace condition in this determinant step.

The theorem removes the global second-eigenvalue lower bound from the determinant half of the earlier argument. It does not remove that hypothesis from the earlier projection-extraction proof, where it supplied a global spectral gap and a fixed line-bundle degree. Nor does weighted directional convergence imply the meromorphic continuation in (GE22).

The remaining geometric task can therefore be stated more narrowly: obtain a global meromorphic continuation of the cofactor direction, or prove local holomorphicity off one fixed analytic subset of codimension at least two, while obtaining sufficient cofactor integrability. The existing finite-curve localization of positive Lelong levels does not place the entire zero-density or derivative-defect set in such a subset. No unconditional rational selector or deformation-finiteness conclusion is obtained here.

Continuation (2026-10-27): [direct cofactor compactness](general-cofactor-holomorphic-selection.md) extracts rank one and weighted direction convergence from a cofactor Lʳ bound, r>1, and retains a continuous-potential positive root for r>3/2 under the prime-free numerical condition. This removes the metric-trace moment from extraction. Proving the cofactor bound and a global meromorphic direction remains necessary before applying the determinant identity here.
