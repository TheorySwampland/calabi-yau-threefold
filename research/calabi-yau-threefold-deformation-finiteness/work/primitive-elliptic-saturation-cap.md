# Curvature and collapse outside a saturated elliptic limit

Date: 2026-10-16. Batch 34. Status: necessary conditions on the actual compact complement when the closed elliptic limit captures all Chern mass. No flat compact completion is assumed or constructed.

## Conclusion

Consider the strict primitive cost-twelve sequence in the [integral-budget note](primitive-elliptic-integral-budget.md), in its actual integral-polarization scale. Suppose its pointed smooth Kähler limit captures all twelve units of Chern mass. The budget forces

\[
M=U_2=(Y_{A_1}\times E)/\mu_2,
\qquad \int_E\omega_E=16.
\tag{1}
\]

There are growing transported cores \(K_j\) such that

\[
\varepsilon_j:=\int_{X_j\setminus K_j}|\mathrm{Rm}_{g_j}|^2\,dV_{g_j}
\longrightarrow0,
\qquad
\int_{K_j}|c_3(g_j)|\longrightarrow0.
\tag{2}
\]

The second assertion uses the product geometry of the limit, whose third Chern form is identically zero, rather than a bound of third curvature moments by second moments.

If \(e(X_j)\ne0\) along a subsequence, the complement contains points \(q_j\), receding from the core, with

\[
Q_j:=|\mathrm{Rm}_{g_j}|(q_j)
\ge\frac{c\,|e(X_j)|}{\varepsilon_j}\longrightarrow\infty.
\tag{3}
\]

At these points every fixed-radius ball collapses:

\[
\operatorname{Vol}_{g_j}B(q_j,r)\longrightarrow0
\qquad\text{for each fixed }r>0.
\tag{4}
\]

More precisely, collapse also occurs at any intermediate radii \(\rho_j\) whose balls remain in the complement and satisfy \(\rho_j^2/\varepsilon_j\to\infty\). At such radii,

\[
\frac{\operatorname{Vol}_{g_j}B(q_j,\rho_j)}{\rho_j^6}
\longrightarrow0.
\tag{5}
\]

Thus a nonzero Euler number cannot be carried by a uniformly noncollapsed part of a complement with vanishing Chern mass. A uniformly bounded-curvature saturated sequence must instead have \(e(X_j)=0\), hence \(h^{2,1}(X_j)=1\), eventually. Neither that Euler-zero case nor the collapsed region in (4)–(5) is excluded here.

## Local regularity using the compact topology

The following local consequence of the retained flat-limit and quotient-collar arguments is useful independently of saturation.

**Lemma.** Let \(X_j\) be compact Ricci-flat Kähler threefolds with trivial canonical bundle, \(b_1(X_j)=0\), and \(b_2(X_j)=1\). Suppose that for points \(q_j\), radii \(\rho_j>0\), and a fixed \(v>0\),

\[
\operatorname{Vol}B(q_j,4\rho_j)\ge v\rho_j^6,
\qquad
\rho_j^{-2}
\int_{B(q_j,4\rho_j)}|\mathrm{Rm}|^2\,dV
\longrightarrow0.
\tag{6}
\]

Then for every integer \(k\ge0\),

\[
\rho_j^{k+2}
\sup_{B(q_j,\rho_j)}|\nabla^k\mathrm{Rm}|
\longrightarrow0.
\tag{7}
\]

There is no global diameter or global noncollapse hypothesis. The conclusion concerns a smooth flat local limit; it does not say that a whole radius-one ball has trivial topology.

### Proof

Rescale by \(\rho_j^{-2}\). Bishop–Gromov comparison propagates the volume bound at \(q_j\) to uniform lower volume bounds for small balls centered in a fixed smaller neighborhood. For example, for \(x\in B(q_j,3)\), the inclusion \(B(q_j,4)\subset B(x,7)\) and Ricci nonnegativity give

\[
\operatorname{Vol}B(x,s)\ge v(s/7)^6
\qquad(0<s\le1).
\tag{8}
\]

If a displayed radius exceeds the diameter, the same comparison uses the corresponding whole-manifold ball; the inequality remains valid. Pointed local compactness therefore gives a noncollapsed Einstein limit on smaller balls. The vanishing \(L^2\) curvature and the uniform upper volume bound imply vanishing \(L^1\) curvature there.

[Chen–Donaldson, Proposition 7](https://arxiv.org/pdf/1112.1594#page=13), makes this limit locally a flat orbifold. Their discussion at the start of \(\S2\), PDF p. 3, explicitly makes the arguments local; the geometry far from the ball plays no role. Thus (8) supplies the noncollapse used here. Parallel complex structures and norm-normalized holomorphic volume forms converge on regular subsets, so every local group lies in \(SU(3)\).

A nonidentity element with a nonzero fixed vector fixes a complex line. At a generic point of such a stratum the local model is \(\mathbf R^2\times(\mathbf R^4/\Gamma)\), with \(\Gamma\ne1\) acting freely on \(S^3\). [Chen–Donaldson, Theorem 1](https://arxiv.org/pdf/1112.1594#page=1), forces a positive \(L^2\) curvature amount on a corresponding ball of fixed rescaled radius, contradicting (6).

Every remaining singularity would be an isolated flat quotient \(\mathbf C^3/G\), with \(G\ne1\) acting freely on \(S^5\). Smooth convergence on a spherical annulus would embed its standard Kähler quotient collar into \(X_j\). The [compact quotient-collar lemma](primitive-diameter-escape.md#a-quotient-collar-obstruction), using \(b_1=0\) and \(b_2=1\), forbids that collar. Its proof does not require a size bound for either complementary component, so it applies to this local configuration.

The local limit is therefore a smooth flat manifold. Smooth Einstein convergence on its regular compact subsets, with elliptic derivative estimates, proves (7). This proves the lemma.

Equivalently, for fixed \(v\) and \(k\), (7) has a non-effective modulus tending to zero with the dimensionless energy in (6). This follows by the same contradiction argument; no numerical modulus is obtained.

## Choosing a saturated exhaustion

Write \(M_R\) for a smooth ALE-radius truncation of (1). The finite product cover gives

\[
c_3(g_M)=0
\tag{9}
\]

pointwise: the elliptic tangent line is flat and the other tangent factor has complex rank two. The curvature of \(M\) is globally bounded and decays at infinity.

For each fixed \(R\), smooth convergence on \(M_{3R}\) controls the metric, curvature, the Chern forms, and their integrals. A diagonal choice of radii \(R_j\to\infty\), growing sufficiently slowly, gives embeddings on \(M_{3R_j}\) such that

\[
\begin{aligned}
K_j&=\Phi_j(M_{R_j}),\\
\int_{K_j}c_2(g_j)\wedge\omega_j&\longrightarrow12,\\
\eta_j:=\int_{\Phi_j(M_{3R_j})}|c_3(g_j)|&\longrightarrow0,\\
\sup_{\Phi_j(M_{3R_j})}|\mathrm{Rm}_{g_j}|&\le C.
\end{aligned}
\tag{10}
\]

Here \(|c_3(g_j)|\) denotes the absolute measure of the top-degree form. Its integral can be made small on each chosen growing truncation because its limiting form is zero, not merely because its limiting integral is zero.

The Ricci-flat Chern–Weil identity gives a fixed constant \(a_{\mathrm{CW}}>0\) with

\[
\int_{X_j\setminus K_j}|\mathrm{Rm}_{g_j}|^2\,dV_{g_j}
=a_{\mathrm{CW}}
\left(12-\int_{K_j}c_2(g_j)\wedge\omega_j\right)
=\varepsilon_j\longrightarrow0.
\tag{11}
\]

This proves (2). It also ensures that every ball disjoint from \(K_j\) has \(L^2\) curvature at most \(\varepsilon_j\), without asserting any lower bound for its volume.

The transported radial function has a uniformly bounded gradient on the annular region. Consequently every path from \(X_j\setminus\Phi_j(M_{2R_j})\) to \(K_j\) must cross an annulus of width comparable to \(R_j\), so

\[
\operatorname{dist}_{g_j}
\bigl(X_j\setminus\Phi_j(M_{2R_j}),K_j\bigr)
\ge cR_j.
\tag{12}
\]

This uses the separation by the actual boundary of the embedded truncation; it does not require the exhaustion embeddings to preserve global distances between arbitrary points.

## The Euler charge in the complement

The pointwise Chern–Weil polynomial has a universal bound

\[
|c_3(g_j)|\le C_3|\mathrm{Rm}_{g_j}|^3\,dV_{g_j}.
\tag{13}
\]

Let \(Q_j\) be the maximum curvature on \(X_j\setminus\operatorname{int}K_j\). If \(e_j=e(X_j)=\int_{X_j}c_3(g_j)\ne0\), (10)–(13) give

\[
|e_j|
\le\eta_j+C_3Q_j\varepsilon_j.
\tag{14}
\]

Since \(e_j\) is a nonzero integer and \(\eta_j\to0\),

\[
Q_j\ge\frac{|e_j|}{2C_3\varepsilon_j}
\longrightarrow\infty.
\tag{15}
\]

Choose a point attaining this maximum. By the uniform curvature bound in (10), it lies outside \(\Phi_j(M_{2R_j})\) for all sufficiently large \(j\). Thus (12) makes its distance from \(K_j\) tend to infinity. This proves (3), including the assertion that the curvature is forced into the distant complement.

There is also a higher-moment statement. For every \(\delta>0\), Hölder interpolation and (13) imply

\[
\begin{aligned}
\int_{X_j\setminus K_j}|\mathrm{Rm}|^3
&\le
\varepsilon_j^{\delta/(1+\delta)}
\left(\int_{X_j\setminus K_j}|\mathrm{Rm}|^{3+\delta}\right)^{1/(1+\delta)},\\
\int_{X_j\setminus K_j}|\mathrm{Rm}|^{3+\delta}
&\ge c_\delta |e_j|^{1+\delta}\varepsilon_j^{-\delta}.
\end{aligned}
\tag{16}
\]

A uniform global \(L^{3+\delta}\) curvature bound would therefore force \(e_j=0\) eventually. A mere uniform critical \(L^3\) bound does not give that conclusion through this interpolation.

## Forced collapse at the Euler-carrying points

Fix \(r>0\). By (12), \(B(q_j,4r)\) is disjoint from \(K_j\) for large \(j\), so its curvature energy is at most \(\varepsilon_j\). If its volume had a positive lower bound along a subsequence, the local lemma, with \(\rho_j=r\), would give \(|\mathrm{Rm}|(q_j)\to0\). This contradicts (15). Bishop–Gromov then gives (4) at every fixed radius.

The same argument works at variable radii. Suppose

\[
4\rho_j<\operatorname{dist}(q_j,K_j),
\qquad \frac{\rho_j^2}{\varepsilon_j}\longrightarrow\infty.
\tag{17}
\]

The dimensionless energy in (6) is at most \(\varepsilon_j/\rho_j^2\to0\), whereas (15) gives

\[
\rho_j^2|\mathrm{Rm}|(q_j)
\ge c|e_j|\frac{\rho_j^2}{\varepsilon_j}
\longrightarrow\infty.
\tag{18}
\]

The local lemma therefore forces

\[
\frac{\operatorname{Vol}B(q_j,4\rho_j)}{\rho_j^6}
\longrightarrow0,
\tag{19}
\]

and (5) follows. For example, radii \(\rho_j=\varepsilon_j^a\) with \(0<a<1/2\) satisfy (17). Thus the collapse can already occur at shrinking radii that are much larger than \(\sqrt{\varepsilon_j}\).

This statement does not determine the volume ratio at the curvature radius \(Q_j^{-1/2}\). It supplies neither a smooth complete bubble there nor an asymptotic description of any extracted bubble.

## A shrinking full-TALE bubble is incompatible with the polarization

There is a further conditional consequence for any successful extraction. Let \(s_j\to0\), and suppose \((X_j,s_j^{-2}g_j,J_j)\), based anywhere, has a complete nonflat smooth Kähler limit \(Z\). For every compact integral two-cycle \(\Sigma\subset Z\), smooth transport gives

\[
\int_\Sigma\omega_Z
=\lim_j s_j^{-2}n_j,
\qquad n_j\in\mathbf Z,
\tag{20}
\]

because \([\omega_j]=c_1(H_j)\). The left side is finite, so \(n_j=0\) for all sufficiently large \(j\). All two-periods of \(\omega_Z\) vanish.

If \(Z\) additionally satisfies the full-TALE hypotheses of the retained classification, the [new global elliptic quotient theorem](primitive-tale-global-elliptic-quotient.md) and [closed quotient classification](primitive-tale-closed-quotient.md) make it one of the nonflat \(U_m\). The primitive support condition is supplied by [compact-support transport](primitive-collapse-support.md), and the normalized parallel volume forms pass to the smooth limit. But every \(U_m\) contains a compact elliptic fiber of positive Kähler area, contradicting (20).

Consequently a shrinking complete nonflat bubble in this primitive sequence cannot have that full-TALE geometry. This uses the stated classification, not an assertion that the high-curvature points in (15) admit such an extraction. Euclidean-growth bubbles with infinite total curvature energy, or collapse without full TALE control, remain outside this exclusion.

## Remaining matching problem

The local lemma proves smooth flatness at noncollapsed points of the vanishing-energy complement. It does not assemble those neighborhoods into a compact flat orbifold, control their global holonomy, or bound the diameter and topology of the intervening collapsed region.

The actual saturation problem is therefore narrower but still open. If the Euler number is nonzero, the sequence must carry its Euler charge in the collapsed curvature region described above. If the Euler number is zero, (14) gives no forced curvature maximum. Neither alternative has yet been excluded by finite fundamental group, the integral polarization and the cost twelve.

## Thirty-fifth-batch continuation

The [integral cap calculation](primitive-elliptic-cap-chern-torsion.md) forces the cap restriction of \(c_2\) to have order divisible by \(h/\gcd(h,12)\). At saturation \(h=16\), this order is divisible by four even when the ambient fourth cohomology is torsion free. Under the additional simply connected and ambient torsion-free hypotheses, the necessary cap group is \(H^4(C;\mathbf Z)\simeq\mathbf Z/32\oplus(\mathbf Z/2)^2\), and \(c_2|_C\) has order four. Integral spin divisibility is compatible with this group. These are necessary constraints on an actual cap, not a flat-cap existence theorem or an energy lower bound.

## Thirty-sixth-batch continuation

With simply connected ambient space, torsion-free fourth cohomology and the saturated embedded core, the [cap-root theorem](primitive-elliptic-cap-root.md) gives a positive holomorphic line bundle \(A\) on the cap with \(A^2=H|_C\), forces \(24\mid H^3\), and proves that every odd power of \(A\) has no holomorphic section. The proof extends sections of globally defined bundles across the strongly 2-complete core, but does not extend \(A\) itself. The [spin index](primitive-elliptic-cap-spin-index.md) sharpens the arithmetic to \(H^3\equiv0\pmod{48}\) when the residual boundary two-torsion parameter is zero, and \(H^3\equiv24\pmod{48}\) otherwise. These compatible parity restrictions do not yet give a cap energy gap or a degree bound.
