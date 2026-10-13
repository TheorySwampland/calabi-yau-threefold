# Seshadri positivity and mobility of the second Chern class

Date: 2026-10-14. Status: an exact reformulation of the missing uniform first-jet-defect bound, together with a sufficient moving-cycle criterion. No uniform Seshadri bound or moving multiple of \(c_2\) is proved.

## Setting

Let \(X\) be a smooth strict projective Calabi–Yau threefold with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample and primitive},
\qquad c_2(X)H=12.
\]

Put \(d=H^3\). The intended branch has restricted holonomy \(SU(3)\), although the numerical identities below do not require that stronger hypothesis.

Let \(k_0\) be the first order at which the complete evaluation

\[
H^0(X,H)\otimes\mathcal O_X\longrightarrow J^{k_0}(H)
\]

is not generically surjective. It exists because \(h^0(X,H)\) is finite. At a very general point \(x\), the largest generated jet order is therefore \(s(H;x)=k_0-1\). Write \(\varepsilon(H;x)\) for the Seshadri constant.

## The jet comparison

The following inequalities hold:

\[
\boxed{k_0-1\le\varepsilon(H;x)\le k_0+3.}
\tag{1}
\]

The first inequality follows from jet generation: for every curve through \(x\), choose a section with prescribed leading term of order \(s(H;x)\) that does not vanish identically on that curve. Its intersection multiplicity is at least \(s(H;x)\operatorname{mult}_xC\). Equivalently, use [Demailly, equation (6.3) and Theorem 6.4](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/bayreuth.pdf#page=11).

For the other direction, [Demailly, Proposition 6.8(a)](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/bayreuth.pdf#page=13) gives \(k\)-jet generation of \(K_X+H=H\) whenever \(\varepsilon(H;x)>k+3\). In this case the proof is particularly direct. On the blowup \(\pi:Y\to X\) at \(x\), with exceptional divisor \(E\),

\[
K_Y=2E,
\qquad
\pi^*H-(k+1)E
=K_Y+\bigl(\pi^*H-(k+3)E\bigr).
\]

The bracket is ample when \(\varepsilon(H;x)>k+3\). Kodaira vanishing therefore gives the required surjectivity onto \(k\)-jets. Applying its contrapositive to \(k=k_0\) proves the second inequality in (1).

Thus a uniform upper bound on the very-general Seshadri constant is equivalent, up to the displayed additive constants, to a uniform bound on the first defective order. By [the bounded-order defect theorem](primitive-bounded-order-defect.md), either bound would give a degree bound in the intended branch. Equation (1) does not supply such a bound.

## The local second-Chern threshold

Let \(e\) be the class of a line in \(E\simeq\mathbf P^2\), so \(E^2=-e\). Define

\[
\mu_x(c_2)=\sup\left\{t\ge0:
\pi^*c_2(X)-t e\in\overline{\mathrm{NE}}(Y)\right\}.
\tag{2}
\]

Here \(\overline{\mathrm{NE}}(Y)\) is the closed cone of effective real curve classes. Picard rank one gives the exact equality

\[
\boxed{\mu_x(c_2)\,\varepsilon(H;x)=12.}
\tag{3}
\]

This is the specialization of the Picard-one threshold duality in [Fulger, *Seshadri constants for curve classes*, Example 7.6](https://arxiv.org/pdf/1707.07347#page=19). It can also be checked directly. Every nef divisor on \(Y\) has numerical class \(a\pi^*H-bE\), with

\[
a\ge0,\qquad 0\le b\le a\varepsilon(H;x).
\]

Its intersection with the class in (2) is

\[
\bigl(\pi^*c_2(X)-te\bigr)\bigl(a\pi^*H-bE\bigr)
=12a-tb.
\]

Duality between the nef cone and the closed cone of curves proves (3). In particular, a uniform bound \(\varepsilon(H;x)\le B\) is equivalent to

\[
\pi^*c_2(X)-\frac{12}{B}e\in\overline{\mathrm{NE}}(Y)
\tag{4}
\]

at a very general point. Ordinary pseudoeffectivity of \(c_2(X)\) provides no positive uniform value of \(t\) in (2).

## A sufficient moving multiple

Suppose there were a universal positive integer \(M\) such that \(Mc_2(X)\) had effective integral cycle representatives whose supports cover \(X\). At a very general point \(x\), choose such a cycle containing \(x\). Its strict transform has class

\[
M\pi^*c_2(X)-\nu e,
\qquad \nu\in\mathbf Z_{\ge1}.
\]

It is effective. Dividing by \(M\) in (2), and then using (1) and (3), yields

\[
\boxed{\varepsilon(H;x)\le12M,
\qquad k_0\le12M+1.}
\tag{5}
\]

This is a sufficient criterion, not an assertion that the required representatives exist. Effectivity of a single cycle would also be insufficient: coverage of very general points is needed.

Picard rank one gives only

\[
c_2(X)\equiv\frac{12}{d}H^2.
\]

Complete-intersection curves consequently supply a moving multiple with \(M=d/\gcd(d,12)\), which depends on the unknown degree. Numerical membership in the movable cone therefore does not by itself give the uniform integral multiple required in (5).

## The logarithmic candidate and its gap

For this point blowup, \(c_2(Y)=\pi^*c_2(X)\); see [Xie, Proposition 3.8(i)](https://arxiv.org/pdf/math/0402251). The residue sequence and \(K_Y=2E\) give

\[
\begin{aligned}
c_2\bigl(\Omega_Y^1(\log E)\bigr)
&=c_2(Y)+K_YE+E^2\\
&=\pi^*c_2(X)+3E^2
=\pi^*c_2(X)-3e.
\end{aligned}
\tag{6}
\]

Pseudoeffectivity of (6) would imply \(\varepsilon(H;x)\le4\), hence \(k_0\le5\). However, the logarithmic second-Chern positivity theorem of [Rousseau–Taji, Theorem 1.1](https://arxiv.org/pdf/1611.06420#page=2) requires the log canonical class to be movable. Here

\[
K_Y+E=3E
\]

is fixed and nonmovable, so the theorem does not apply. This is an essential hypothesis: blowing up an abelian threefold would give the logarithmic second Chern class \(-3e\), which is not pseudoeffective. No special argument recovering positivity of (6) in the strict Calabi–Yau branch is established here.

## What twisted cotangent generation supplies

For every integer \(t\), the rank-three twisting formula gives

\[
c_2\bigl(\Omega_X^1(tH)\bigr)
=c_2(X)+3t^2H^2.
\tag{7}
\]

In particular, \(\Omega_X^1(2H)\) is globally generated: it is a quotient of the restriction of \(\Omega_{\mathbf P^N}^1(2)\). General sections can therefore represent its second Chern class by an effective degeneracy cycle, but its \(H\)-degree is \(12+12d\). Even if generation of \(\Omega_X^1(H)\) were available, the analogous degree would be \(12+3d\).

Subtracting the complete-intersection contribution in (7) is only an equality of cycle classes. Global generation does not show that these complete-intersection curves occur as removable effective components of the degeneracy cycle. Thus this construction does not produce a uniformly bounded moving multiple of \(c_2(X)\).

The exact remaining input is a uniform positive lower bound for (2), or a sufficient geometric construction such as (5). The identities above isolate that input without proving it, and give no new unconditional primitive-degree bound.
