# Symmetric-power amplification of the logarithmic test

Date: 2026-10-28. Status: a conditional improvement and explicit geometric obstructions, awaiting independent review. The required asymptotic tilt-stability statement is not proved.

The corrected BMT error can be eliminated by high symmetric powers if their actual tilt-stability thresholds grow sublinearly with the power. This yields the concrete bound (2) below. Two difficulties are established: primitive determinant no longer supplies tilt-stability for these powers, and an actual quintic example rules out sublinear nef or globally generated regularization. The latter does not disprove the required tilt-stability statement.

## Amplification criterion

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), let \(H\) be primitive ample, and assume a **smooth** divisor \(D\in|H|\) exists. Put

\[
G=\Omega_X^1(\log D),\qquad
d=H^3,\quad c=c_2(X)H>0,\quad e=-c_3(X)/2.
\tag{1}
\]

The preceding [stable-sheaf construction](stability-selector.md#a-logarithmic-cotangent-test) gives slope stability of \(G\) and its Chern character. Smoothness here makes symmetric and exterior powers ordinary vector bundles. No extension of this calculation to the unmodified symmetric powers of a nonreflexive sheaf is asserted.

**Proposition.** Suppose there are integers \(m_j\to\infty\) and real numbers \(\alpha_j>0\) such that \(\operatorname{Sym}^{m_j}G\) is actually \(\nu_{\alpha_j,0}\)-semistable and \(\alpha_j/m_j\to0\). Then the external corrected BMT theorem used in the preceding note implies

\[
\boxed{6d(2e-c)\le5c^2.}
\tag{2}
\]

In particular, when \(2e>c\), these hypotheses give

\[
d\le\frac{5c^2}{6(2e-c)}.
\tag{3}
\]

The premise concerns the actual semistability of specified bundles at specified parameters. It is stronger than their ordinary slope stability, and is not established by their logarithmic origin or by the calculations below.

## Exact Chern calculation

Write \(F_m=\operatorname{Sym}^mG\), and define

\[
R_m=\frac{(m+1)(m+2)}2,\qquad
K_m=\frac{m(m+1)(m+2)}6,
\]

\[
I_m=\frac{m(m+1)(m+2)(m+3)}{24},
\]

\[
J_m=\frac{m(m+1)(m+2)(m-1)(m+3)}{120},\qquad
U_m=\frac{m(m+1)(m+2)(m+3)(2m+3)}{120}.
\tag{4}
\]

In integrated Chern-character coordinates \(v_i=H^{3-i}\operatorname{ch}_i\), one has

\[
\boxed{
v(F_m)=\left(
dR_m,\ dK_m,\ -\frac d2K_m-cI_m,
\frac d6K_m-cJ_m+eU_m
\right).
}
\tag{5}
\]

One way to derive this while retaining the actual extension is to use the [Atiyah presentation](logarithmic-stability.md#a-fixed-bundle-behind-every-primitive-divisor)

\[
0\longrightarrow\mathcal O_X(-H)\longrightarrow A_H
\longrightarrow G\longrightarrow0,
\qquad
\operatorname{ch}(A_H)=(4,0,-c_2(X),e).
\tag{6}
\]

The first map is a subbundle when \(D\) is smooth. Taking the symmetric algebra of its quotient gives an exact sequence

\[
0\longrightarrow\mathcal O_X(-H)\otimes\operatorname{Sym}^{m-1}A_H
\longrightarrow\operatorname{Sym}^mA_H
\longrightarrow F_m\longrightarrow0.
\tag{7}
\]

For a rank-four bundle \(A\) with \(c_1(A)=0\), expansion of its four formal Chern roots gives

\[
\operatorname{rk}\operatorname{Sym}^mA=B_m:=\binom{m+3}{3},
\]

\[
\operatorname{ch}_2(\operatorname{Sym}^mA)
=\frac{B_m m(m+4)}{20}\operatorname{ch}_2(A),
\]

\[
\operatorname{ch}_3(\operatorname{Sym}^mA)
=\frac{B_m m(m+4)(m+2)}{60}\operatorname{ch}_3(A).
\tag{8}
\]

Subtract the character of the first term in (7) from that of the middle term. The successive differences in the two coefficients of (8) give \(I_m\) and \(U_m\), while the cross term from multiplication by \(e^{-H}\) gives \(J_m\). This proves (5). The formulas can alternatively be obtained from \(\sum_{a+b+q=m}\exp(ax_1+bx_2+qx_3)\) for the three roots of \(G\).

Consequently,

\[
v_1(F_m)=\frac d6m^3+O(m^2),\quad
v_2(F_m)=-\frac c{24}m^4+O(m^3),
\]

\[
v_3(F_m)=\frac{2e-c}{120}m^5+O(m^4),
\quad
\overline\Delta_H(F_m)
=\frac{d(2d+3c)}{72}m^6+O(m^5).
\tag{9}
\]

Apply [Li–Liu–Perry–Zhao, v1, Theorem 1.1](https://arxiv.org/html/2610.18595v1) to the semistable objects in the proposition. The constant \(\mathsf C(X,H)\) is independent of \(m\). Its correction \(6v_1\mathsf C\sqrt{\overline\Delta_H}\) is \(O(m^6)\), and \(\alpha_j^2\overline\Delta_H=o(m_j^8)\). After division by \(m_j^8\), the remaining expression tends to

\[
\frac{c^2}{144}-\frac{d(2e-c)}{120}
=\frac{5c^2-6d(2e-c)}{720}.
\tag{10}
\]

Nonnegativity proves (2). This is a conditional application of the external theorem, rather than a deduction that its correction vanishes for \(G\) itself.

For comparison, the direct uncorrected test on \(G\) would give \(d(3e-2c)\le2c^2\). The new conditional bound is stronger: its threshold is \(e>c/2\), and its right-hand side in the equivalent form \(e\le c/2+5c^2/(12d)\) is smaller. It still does not bound the entire rank-one sector, including \(e\le c/2\).

## An actual obstruction to sublinear regularization

Take the Fermat quintic

\[
X=\{x_0^5+x_1^5+x_2^5+x_3^5+x_4^5=0\}\subset\mathbf P^4,
\]

with its primitive hyperplane class \(H\), and let \(D=X\cap\{x_0=0\}\). Both \(X\) and \(D\) are smooth, as is immediate from their partial derivatives. The line

\[
R=\{[s:-s:t:-t:0]:[s:t]\in\mathbf P^1\}
\tag{11}
\]

lies on \(X\), and meets \(D\) transversely at the single reduced point \(p\) where \(s=0\).

Pullback of logarithmic differentials along this transverse immersion is surjective:

\[
G|_R\longrightarrow\Omega_R^1(\log p)
\simeq\mathcal O_{\mathbf P^1}(-1).
\tag{12}
\]

This can be checked in local coordinates in which \(D\) and \(p\) are defined by the same transverse parameter: its logarithmic differential, and the ordinary differential along \(R\) away from \(p\), generate the target. Symmetric powers and \(H|_R=\mathcal O_{\mathbf P^1}(1)\) give an actual quotient

\[
F_m(tH)|_R\longrightarrow\mathcal O_{\mathbf P^1}(t-m).
\tag{13}
\]

Therefore

\[
\boxed{
F_m(tH)\text{ nef or globally generated}\quad\Longrightarrow\quad t\ge m.
}
\tag{14}
\]

The conclusion holds for every integer \(t\). This rules out obtaining the amplification premise by a universal sublinear nef or globally generated regularization, even for this one smooth primitive example. It also prevents applying ordinary Schur positivity to the unregularized bundle or to a twist \(t_m=o(m)\).

It does **not** prove that \(F_m\) is tilt-unstable at every \(\alpha_m=o(m),\beta=0\). Nefness, global generation, and tilt stability are different properties. The curve quotient in (13) has not been promoted to a destabilizing subobject in the required first tilted heart.

## Holonomy and the primitive determinant

In this section assume in addition that \(X\) is simply connected. The holonomy input is [Balaji–Kollár, *Holonomy groups of stable vector bundles*, Proposition 4, Theorem 20 and §4, item 45](https://www.cmi.ac.in/~balaji/Publications/HolonomyGroupsOfStableVectorBundles.pdf). Their results give connected reductive algebraic holonomy for a stable bundle on this base, identify tensor summands with invariant representations, and list the rank-three alternatives.

**Lemma.** The algebraic holonomy of \(G\) is \(\mathrm{GL}_3\). In particular, every nonzero irreducible Schur functor of \(G\) is slope-stable.

**Proof.** The rank-three alternatives are \(\mathrm{SL}_3\), \(\mathrm{GL}_3\), \(\mathrm{SO}_3\), and \(\mathrm{GSO}_3\). The determinant \(\det G=H\) is nontorsion, excluding the special-linear and orthogonal cases. A conformal orthogonal reduction would give

\[
G\simeq G^\vee\otimes M
\quad\Longrightarrow\quad
2c_1(H)=3c_1(M)
\tag{15}
\]

for a line bundle \(M\). This contradicts primitivity of \(H\) in the integral free lattice. Thus only \(\mathrm{GL}_3\) remains. Its irreducible representations give stable associated bundles; the same conclusion follows from their irreducibility for an irreducible Hermitian–Einstein connection. \(\square\)

This supplies actual slope stability for all \(F_m\). It does not provide a uniform bound for their tilt-stability thresholds.

There is also an integral obstruction to using the primitive-first-Chern lemma repeatedly. Let \(\mathbb S_\lambda G\) have rank \(R\) and central weight \(w=|\lambda|\). Its first Chern class, after an integral line twist, is

\[
c_1\bigl(\mathbb S_\lambda G\otimes H^{-a}\bigr)
=\frac{R(w-3a)}3H.
\tag{16}
\]

For this to equal \(H\) or \(-H\), one must have \(R\mid3\). The one-dimensional representations are determinant powers; the three-dimensional irreducible representations are the standard and dual-standard representations, each tensored by a determinant power. Thus, after normalization, the only primitive objects obtained from irreducible tensor summands are

\[
H^{\pm1},\qquad G,\qquad G^\vee.
\tag{17}
\]

In particular \(\operatorname{Sym}^mG\), whose rank is \((m+1)(m+2)/2>3\) for \(m\ge2\), cannot be brought back to primitive first Chern class by an integral line twist. Full holonomy also excludes extracting an overlooked smaller holonomy summand from these symmetric powers. The conclusion concerns tensor representations and their summands, not arbitrary extensions or Fourier–Mukai operations.

The simply connected and locally free hypotheses are retained. For nonnormal \(D\), taking a reflexive hull changes higher Chern characters; for a non-simply-connected base, finite holonomy components can alter tensor decompositions. Neither issue is removed here.

## Exterior square and duality

The actual rank-three identity

\[
\bigwedge^2G\simeq G^\vee(H)
\tag{18}
\]

shows what happens to the only nontrivial exterior power. After the twist by \(-H\) and the shift needed for the first tilted heart, it gives \(G^\vee[1]\). Tilt duality preserves semistability in this locally free case and takes \(\nu\) to \(-\nu\); the convention is [Bayer–Macrì–Toda, Proposition 5.1.3(b)](https://arxiv.org/abs/1103.5010), also recalled in [Li–Liu–Perry–Zhao, §4.6](https://arxiv.org/html/2610.18595v1#S4.SS6).

Its integrated character is

\[
v(G^\vee[1])
=\left(-3d,d,c+\frac d2,e+\frac d6\right).
\tag{19}
\]

At \(\beta=0\), the discriminant and the BMT expression agree exactly with those of \(G\): the rank and second character both change sign, and the latter is squared in the remaining term. The corrected error agrees as well. Exterior square and duality therefore supply no second independent inequality in this established stable sector.

## The symmetric Atiyah subobject

There is a concrete wall test for the higher powers. The bundle \(A_H\) in (6) is an extension of \(\mathcal O_X\) by \(\Omega_X^1\), both of slope zero. Symmetric powers of \(A_H\) have a filtration with factors \(\operatorname{Sym}^i\Omega_X^1\), hence are slope-semistable of slope zero in the present simply connected setting. Here the cotangent holonomy is \(\mathrm{SL}_3\), as in [Balaji–Kollár, Proposition 10](https://www.cmi.ac.in/~balaji/Publications/HolonomyGroupsOfStableVectorBundles.pdf#page=5).

For \(-1<\beta<0\), (7) becomes an actual exact sequence in the first tilt:

\[
0\longrightarrow\operatorname{Sym}^mA_H
\longrightarrow F_m
\longrightarrow\bigl(\mathcal O_X(-H)\otimes\operatorname{Sym}^{m-1}A_H\bigr)[1]
\longrightarrow0.
\tag{20}
\]

Set \(x=c/d\), \(a=m/3\). Substituting (5) and (8) gives

\[
\nu_{\alpha,\beta}(\operatorname{Sym}^mA_H)
-\nu_{\alpha,\beta}(F_m)
=\frac{a}{2\beta(a-\beta)}W_m(\alpha,\beta),
\tag{21}
\]

\[
W_m(\alpha,\beta)=\alpha^2+\beta^2+\beta
+\frac{x}{10}\bigl[m(m+4)+(2m+3)\beta\bigr].
\tag{22}
\]

The prefactor is negative on this strip, so \(W_m<0\) gives actual destabilization. At \(m=1\), this recovers the [Atiyah disk](logarithmic-stability.md#an-actual-destabilizing-region).

For fixed \(x>0\), however, this particular obstruction eventually disappears from the strip. Indeed,

\[
W_m\ge\alpha^2-\frac14
+\frac{x}{10}(m-1)(m+3)
\quad(-1<\beta<0).
\tag{23}
\]

Thus the known Atiyah subobject does not itself force a linear lower bound for the required tilt threshold of \(F_m\). Other walls remain uncontrolled. Equations (20)–(23) neither prove nor disprove the amplification premise.

## Connection limit and next step

The logarithmic exterior derivative does not give a regular flat connection on \(G\). Its Leibniz term is \(df\wedge\omega\), whereas a connection retains \(df\otimes\omega\). There is also a direct obstruction to a regular holomorphic connection: restricting its determinant to a smooth complete-intersection curve would give a holomorphic connection on a line bundle of positive degree. Such a connection is flat on a curve and therefore has degree zero. Similarly, projective flatness would require \(\overline\Delta_H(G)=0\), contrary to \(4d^2+6dc>0\). These observations do not exclude connections with logarithmic poles and additional residue data.

The remaining useful assertion is now precise: establish actual tilt semistability of \(\operatorname{Sym}^{m_j}G\) at \((\alpha_j,0)\) for an unbounded sequence with \(\alpha_j=o(m_j)\), or exhibit a genuine tilt wall excluding it. Full holonomy gives slope stability, the primitive determinant argument cannot be reused, and sublinear nef regularization is ruled out by (13). If the actual tilt assertion holds, the square-root correction disappears and (2) follows.
