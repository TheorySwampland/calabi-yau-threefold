# A numerical twist criterion for deformation finiteness

Date: 2026-10-28. Status: a derived numerical reduction, with an ample categorical interpretation. The new argument awaits independent review. It supplies no uniform bound and no counterexample to the proposition in [the input](../input/56-calabi-yau-threefold-deformation-finiteness.md).

The determinant argument below applies to every Picard number and every nef-big integral line bundle. It converts the existing minimum-volume target into one explicit spectral-radius target for actual derived autoequivalences. The last step still requires geometric selection; finite rank of the numerical category does not supply that selection.

## Numerical statement

Let \(X\) be a smooth strict projective Calabi–Yau threefold, let \(r=\rho(X)\), and let \(L\) be an integral nef and big line bundle. Write

\[
d=L^3>0,\qquad c=c_2(X)L\ge0,\qquad n=\chi(X,L)=\frac d6+\frac c{12}.
\tag{1}
\]

The nonnegativity is ordinary nef Chern positivity, recorded with its Miyaoka source in [Kanazawa–Wilson, §2](https://arxiv.org/pdf/1201.3266v3). Riemann–Roch and Kawamata–Viehweg vanishing give \(n=h^0(X,L)\in\mathbf Z_{>0}\).

Strictness makes \(\mathcal O_X\) a three-spherical object. Thus

\[
\Phi_L=T_{\mathcal O_X}\circ(-\otimes L^{-1})
\tag{2}
\]

is an actual autoequivalence of \(D^b(X)\). Write \([\Phi_L]\) for its action on \(K_{\mathrm{num}}(X)\otimes\mathbf Q\), and set

\[
h_{\mathrm{num}}(X,L)=\log\operatorname{spr}([\Phi_L]).
\tag{3}
\]

Here \(\operatorname{spr}\) denotes spectral radius. This definition does not identify numerical entropy with categorical entropy for a nonample line bundle.

**Theorem.** The characteristic polynomial is

\[
\boxed{
\det(tI-[\Phi_L])=(t-1)^{2r-2}P_{d,n}(t),
}
\tag{4}
\]

where

\[
P_{d,n}(t)=t^4-(n+4)t^3+(2n+6-d)t^2-(n+4)t+1.
\tag{5}
\]

Consequently

\[
\boxed{
h_{\mathrm{num}}(X,L)
=\operatorname{arcosh}\!\left(1+\frac{n+\sqrt{n^2+4d}}4\right)>0.
}
\tag{6}
\]

In particular the nontrivial spectral factor has degree four independently of the Hodge numbers and Picard number.

## Determinant proof

The rational numerical Grothendieck group identifies by the Chern character with even rational cohomology, and has dimension \(2r+2\). Indeed, all of \(H^2(X,\mathbf Q)\) is algebraic because \(h^{2,0}=0\), and multiplication by any ample class identifies it with \(H^4(X,\mathbf Q)\) by hard Lefschetz. Degrees zero and six are also algebraic. Riemann–Roch identifies the numerical Euler pairing with a nondegenerate pairing on this even cohomology.

Let \(E\) be multiplication by \(e^{-c_1(L)}\), let \(u=\operatorname{ch}(\mathcal O_X)=1\), and let \(\ell(v)=\chi(\mathcal O_X,v)\). The defining twist triangle gives

\[
[\Phi_L]=(I-u\ell)E.
\tag{7}
\]

The operator \(E\) is unipotent. The rank-one determinant lemma therefore gives, as a rational-function identity in \(t\),

\[
\det(tI-[\Phi_L])
=(t-1)^{2r+2}\left(1+\ell E(tI-E)^{-1}u\right).
\tag{8}
\]

Expand the resolvent at infinity. Serre duality in dimension three and Riemann–Roch give

\[
\ell E(tI-E)^{-1}u
=\sum_{k\ge1}\chi(X,L^{-k})t^{-k}
=-\sum_{k\ge1}\left(\frac d6k^3+\frac c{12}k\right)t^{-k}.
\tag{9}
\]

Using

\[
\sum_{k\ge1}kz^k=\frac z{(1-z)^2},\qquad
\sum_{k\ge1}k^3z^k=\frac{z(1+4z+z^2)}{(1-z)^4},
\tag{10}
\]

the parenthesis in (8) becomes \(P_{d,n}(t)/(t-1)^4\). This proves (4), including the multiplicity of the trivial factor. The argument does not assume that \(c_2(X)\) is proportional to \(L^2\).

For the roots of the reciprocal quartic, put \(u=t+t^{-1}\). Equation (5) becomes

\[
u^2-(n+4)u+2n+4-d=0,
\qquad
u_\pm=\frac{n+4\pm\sqrt{n^2+4d}}2.
\tag{11}
\]

One has \(u_+>2\), \(u_-<2\), and \(u_+>|u_-|\) whenever \(u_-<0\), since \(u_++u_-=n+4>0\). Hence the largest root modulus comes from \(u_+\) and equals

\[
\lambda=\frac{u_++\sqrt{u_+^2-4}}2.
\tag{12}
\]

Equation (6) follows from \(\lambda+\lambda^{-1}=u_+\).

As a focused algebra check, the rank-one matrix in the rational Chern-character basis \((1,L,L^2,L^3)\) is

\[
\begin{pmatrix}
1+n&-d/2-c/12&d&-d\\
-1&1&0&0\\
1/2&-1&1&0\\
-1/6&1/2&-1&1
\end{pmatrix}.
\tag{13}
\]

An exact SymPy determinant computation returned (5) and determinant one. The proof for arbitrary rank is (8)–(10), rather than this single-rank computation.

## Exact bound from the spectrum

Set

\[
x=2(\cosh h_{\mathrm{num}}-1)
=\lambda+\lambda^{-1}-2.
\tag{14}
\]

Equation (11) gives the exact identity

\[
x^2-nx-d=0,
\qquad n=x-\frac d{x}<x.
\tag{15}
\]

Since \(n\ge d/6\),

\[
\boxed{
d\le\frac{6x^2}{x+6},\qquad
0\le c<12x.
}
\tag{16}
\]

Thus a bounded numerical entropy bounds both integer coefficients of the Hilbert polynomial. It controls more than only the cube of the selected line bundle. The expression (6) is strictly increasing in \(d\) and \(c\) on \(d>0,c\ge0\).

For the reverse quantitative comparison, there is an absolute constant \(A\) such that every integral nef-big \(L\) on every member of the class satisfies

\[
0\le c_2(X)L\le A L^3.
\tag{17}
\]

Here is a self-contained reduction to standard effective freeness and the surface Noether inequality; no optimal value is intended. [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Theorem 1.1 and Remark 1.2, version dated 2008-11-30](https://www.math.nagoya-u.ac.jp/~fujino/effective5.pdf) applies with \((X,0)\), dimension three, and \(a=1\). It gives a single free multiple

\[
m_0L,\qquad m_0=2^4\cdot4!\cdot4=1536.
\tag{18}
\]

A general member \(S\in|m_0L|\) is smooth by Bertini and connected by Kawamata–Viehweg vanishing and Serre duality. The same vanishing in the restriction sequence gives \(q(S)=0\). Adjunction gives a nef and big canonical divisor, so \(S\) is a minimal surface of general type, with

\[
K_S^2=m_0^3d,\qquad
p_g(S)=\frac{2m_0^3d+m_0c}{12}-1.
\tag{19}
\]

Noether's inequality \(K_S^2\ge2p_g(S)-4\), used for Calabi–Yau sections in [Kanazawa–Wilson, Proposition 2.2](https://arxiv.org/pdf/1201.3266v3), now gives

\[
c\le4m_0^2d+\frac{36}{m_0}.
\tag{20}
\]

Both \(c\) and \(4m_0^2d\) are integers, and \(36/m_0<1\). Thus (17) holds with \(A=4m_0^2\). Unlike the ample-section statement of the cited proposition, this argument allows \(L\) on a big nef wall: its surface canonical class need only be nef and big, which suffices for Noether's inequality.

## Optimized invariant

Define

\[
\vartheta(X)=\min_{L\text{ integral nef and big}}
h_{\mathrm{num}}(X,L),
\qquad
\eta(X)=\min_{L\text{ integral nef and big}}L^3.
\tag{21}
\]

The minimum in \(\vartheta\) exists. Choose any one allowed \(L_0\). By (16), only finitely many integer pairs \((d,c)\) can occur with entropy at most \(h_{\mathrm{num}}(X,L_0)\). Entropy depends only on that pair, so the nonempty set of values in this sublevel has a least element. This assertion does not claim finitely many line bundles or finitely many nef chambers.

Let

\[
B(s)=\frac{6[2(\cosh s-1)]^2}{2(\cosh s-1)+6},
\qquad \alpha=\frac16+\frac A{12}.
\tag{22}
\]

Applying (16) to a minimizer of \(\vartheta\), and (17) to a minimizer of \(\eta\), gives

\[
\boxed{
\eta(X)\le B(\vartheta(X)),\qquad
\vartheta(X)\le
\operatorname{arcosh}\!\left(1+\frac{\alpha\eta(X)+\sqrt{\alpha^2\eta(X)^2+4\eta(X)}}4\right).
}
\tag{23}
\]

Consequently uniform bounds on \(\vartheta\) and on \(\eta\) are equivalent, with no Picard-number or fibration hypothesis.

The pinned research input [*Deformation invariance of the nef-big numerical spectrum*, Theorem A, commit `3849a09`](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/deformation-nef-spectrum.md) preserves all pairs \((d,c)\) under the exact smooth deformation relation. Retaining that result at its stated evidence status, \(\vartheta\) is also deformation invariant. Its Theorem B then gives, for any collection \(\mathcal A\) in the problem's class,

\[
\boxed{
\mathcal A\text{ meets finitely many specified deformation classes}
\iff \sup_{X\in\mathcal A}\vartheta(X)<\infty.
}
\tag{24}
\]

The forward implication can be read directly from deformation invariance and finiteness of representatives; the reverse follows from (16) and the retained bounded-volume criterion. Formula (23) gives a separate quantitative comparison without using spectrum invariance. No derived equivalence between different deformation fibers is assumed.

## Picard rank one

Suppose \(\operatorname{Pic}(X)/\mathrm{torsion}=\mathbf ZH\), with \(H\) ample and primitive. Every integral nef-big line class equals \(kH\) numerically for an integer \(k\ge1\), so both its cube and Chern pairing are nondecreasing with \(k\), and its cube is strictly increasing. Therefore

\[
\eta(X)=H^3,\qquad
\vartheta(X)=h_{\mathrm{num}}(X,H).
\tag{25}
\]

Changing the lift of \(H\) by torsion changes neither number. This removes the optimization entirely in rank one: an unbounded sequence of primitive cubes is exactly an unbounded sequence of these particular numerical entropies, not an assertion about arbitrary autoequivalences.

## Categorical interpretation for an ample line bundle

[Fan, *Entropy of an autoequivalence on Calabi–Yau manifolds*, v2, Theorem 3.1 and Remark 4.3](https://arxiv.org/html/1704.06957v2) proves \(h_{\mathrm{cat}}(\Phi_L)=h_{\mathrm{num}}(X,L)\) for very ample \(L\). The argument extends to ample \(L\) as follows. Choose \(mL\) very ample and use split generators \(G=\bigoplus_{j=1}^4\mathcal O_X(jmL)\), \(G'=\bigoplus_{j=1}^4\mathcal O_X(-jmL)\). Kodaira vanishing and the twist triangle imply inductively that \(\operatorname{Hom}^\bullet(G,\Phi_L^kG')\) occurs only in odd degrees. Its total dimension is therefore \(-\chi(G,\Phi_L^kG')\). The split-generator entropy formula gives the upper bound \(h_{\mathrm{cat}}\le\log\operatorname{spr}([\Phi_L])\); the general numerical lower bound gives equality. These are the same two entropy inputs used in Fan's odd-dimensional argument.

No corresponding equality is needed or claimed here when \(L\) is nef-big but nonample. In particular, the minimum in (21) is a minimum of numerical spectral radii, and is not silently replaced by an infimum over all autoequivalences or all categorical entropy values.

## Remaining geometric step

The old surface and topology routes already allow unbounded primitive formal cubic data; see [the prior numerical escape](../../calabi-yau-threefold-deformation-finiteness/work/rank-one-geometry.md#simultaneous-unbounded-numerical-direction) and [smooth spin realization](../../calabi-yau-threefold-deformation-finiteness/work/smoothing-chern.md#smooth-topological-realization). Equations (4)–(6) do not exclude those data: they encode them as an unbounded family of reciprocal quartics. An integral action on a vector space of fixed dimension does not bound its eigenvalues.

Even on a single fixed threefold, replacing an ample \(L\) by \(kL\) makes (6) unbounded. Thus a bound for all tensor–twist composites is false. The required assertion is that every threefold has at least one geometrically supplied integral nef-big \(L\) whose numerical entropy is universally bounded. In rank one, primitivity specifies that choice; in higher rank, the nef cone is indispensable.

The companion [twist-selection obstruction](twist-selection-obstruction.md) tests whether the selected value can be transported through an arbitrary derived equivalence or obtained from a universal local-monodromy condition. Those are extra geometric assertions, not consequences of the characteristic polynomial.

The new target is explicit and general, but the numerical re-expression does not itself create the missing bound. A useful continuation must construct a low-entropy geometric tensor functor, or derive an upper bound on its spectral radius from additional structure that is uniform across the class.
