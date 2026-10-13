# Filtered cone smoothing and a smooth Fano extension

## Result

Let \(X\) be a smooth strict complex projective Calabi–Yau threefold, let \(L\) be an ample line bundle, and use its full section ring

\[
R(X,L)=\bigoplus_{j\ge0}H^0(X,L^j).
\]

The following conditions are equivalent.

1. There is a smooth affine fourfold \(\operatorname{Spec}B\) with an exhaustive increasing multiplicative filtration \(F_{-1}B=0\), \(F_0B=\mathbf C\), finite-dimensional \(F_jB\), and \(\operatorname{gr}_F B\simeq R(X,L)\).
2. There is a smooth projective Fano fourfold \(Y\) containing \(X\) as a smooth anticanonical divisor, with \(\mathcal O_Y(X)|_X\simeq L\).

The Rees algebra in condition 1 is automatically finitely generated. In particular, an actual negatively graded one-parameter smoothing of the full affine cone supplies condition 1, with the precise meaning given below. Thus this class of threefolds is algebraically bounded, without a Picard-rank assumption.

If \(\rho(X)=1\), write \(L\equiv sL_0\) for the positive primitive numerical class \(L_0\). Then

\[
\boxed{s\le5,\qquad L^3\le625.}
\tag{1}
\]

Both inequalities are sharp for a quintic threefold with \(L=\mathcal O_X(5)\). For any ample line bundle \(M\), the cone associated with \(M^q\) therefore has no negatively graded smoothing when \(q\ge6\), even when \(\rho(X)>1\). This does not exclude a smoothing with positive-weight deformation directions.

The equivalence and its applications are deductions in this note, pending independent review. No existence of a smoothing for a general Calabi–Yau cone is asserted.

## Rees compactification

Assume condition 1 and form

\[
A=\bigoplus_{j\ge0}F_jB\,u^j\subset B[u],
\qquad \deg u=1.
\]

Here \(u\in A\), since \(1\in F_1B\). The regular element \(u\) satisfies \(A/(u)\simeq R(X,L)\). Choose homogeneous generators of the latter ring, of degrees \(w_0,\ldots,w_N\), and lift them to \(A\). Induction on degree shows that these lifts together with \(u\) generate \(A\). Hence

\[
Y=\operatorname{Proj}A\subset\mathbf P(w_0,\ldots,w_N,1),
\qquad X=(u=0),
\qquad D_+(u)=\operatorname{Spec}B.
\tag{2}
\]

The associated graded ring is a domain, so the filtration also shows that \(B\) and \(A\) are domains. Exhaustiveness gives \(A[u^{-1}]=B[u,u^{-1}]\), proving the affine-chart assertion.

The use of the full section ring is essential at the boundary. Its embedding of \(X\) has trivial weighted stabilizers. Indeed, a point with nontrivial stabilizer of order \(a>1\) has all nonzero coordinate weights divisible by \(a\). A homogeneous polynomial of any degree coprime to \(a\) vanishes there. But \(L^j\) is globally generated for all sufficiently large \(j\), including such degrees; every section is a polynomial in the chosen generators. This is a contradiction. The corresponding weighted-embedding fact is [Coughlan–Sano, Lemma 5.1](https://arxiv.org/pdf/1601.02381#page=7).

Consequently the ambient weighted space is smooth near \(X\), and \(\mathcal O(1)\) is invertible there. The equation \(u\) is a nonzerodivisor, and its quotient is the regular local ring of \(X\). Lifting regular parameters and adjoining \(u\) proves that \(Y\) is smooth along \(X\). Away from \(X\), (2) is smooth by hypothesis. The sheaf \(\mathcal O_Y(1)\) is invertible everywhere: it is invertible near \(X\) and trivialized by \(u\) off \(X\). It is ample because a positive power is the usual ample sheaf on this Proj. Thus \(X\) is an ample Cartier divisor on the smooth fourfold \(Y\), with normal bundle \(L\).

Grothendieck–Lefschetz gives \(\operatorname{Pic}(Y)\simeq\operatorname{Pic}(X)\). Adjunction shows that \(\omega_Y(X)\) restricts trivially to \(X\), so it is trivial. Therefore

\[
-K_Y\sim X,\qquad Y\text{ is smooth Fano}.
\tag{3}
\]

Alternatively, (3) follows directly from the full-section-ring argument in [ample-fourfold-extension.md](ample-fourfold-extension.md). That argument does not require any generation-in-degree-one assumption.

## Pole-order filtration

Conversely, let \(Y\) satisfy condition 2, let \(\sigma\) cut out \(X\), and put \(U=Y\setminus X\). Since \(X\) is ample, \(U\) is affine, and it is smooth. Write \(B=\Gamma(U,\mathcal O_U)\) and

\[
F_jB=\left\{\frac{s}{\sigma^j}:s\in H^0(Y,\mathcal O_Y(jX))\right\}.
\]

Every regular function on \(U\) has bounded pole order along \(X\), so this filtration is exhaustive. Its pieces are finite-dimensional and its degree-zero piece is \(\mathbf C\).

For \(j\ge1\), Kodaira vanishing, using \(-K_Y=X\), gives \(H^1(Y,\mathcal O_Y((j-1)X))=0\). The divisor sequence therefore identifies

\[
F_jB/F_{j-1}B
\simeq H^0(X,L^j).
\]

The identification also holds in degree zero and respects multiplication. The Rees algebra is the section ring \(\bigoplus_{j\ge0}H^0(Y,\mathcal O_Y(jX))\), so the asserted equivalence follows.

## Graded smoothing parameter

By a negatively graded one-parameter smoothing here we mean the following actual algebraic data: a finitely generated positively graded algebra \(A_0\), with \((A_0)_0=\mathbf C\), and a homogeneous regular element \(t\) of degree \(m>0\), such that

\[
A_0/(t)\simeq R(X,L),
\qquad B=A_0/(t-1)\text{ is smooth}.
\tag{4}
\]

The deformation direction has weight \(-m\); the parameter has weight \(m\). Flatness over \(\mathbf C[t]\) follows from the regularity and grading. Make the graded base change

\[
A=A_0[u]/(t-u^m),\qquad \deg u=1.
\tag{5}
\]

Then \(u\) is regular, \(A/(u)=R(X,L)\), and the degree-zero part of \(A[u^{-1}]\) is \(B\): a homogeneous element \(a\) of degree \(j\) maps to \(a/u^j\), evaluated at \(t=1\). This presents \(A\) as the Rees algebra of its induced filtration on \(B\). The preceding proof applies.

The base change in (5) matters. The resulting smooth Fano compactification has normal bundle \(L\), regardless of \(m\). The unmodified \(\operatorname{Proj}A_0\) instead has boundary normal bundle \(L^m\), and its affine chart is a finite cyclic quotient of the smooth fiber. Confusing these two compactifications would give an incorrect Fano-index bound on \(m\).

## Numerical consequence

The smooth Fano extension is simply connected, and Lefschetz gives \(\pi_1(X)=\pi_1(Y)=0\). Thus non-simply-connected strict Calabi–Yau threefolds cannot satisfy (4).

The Picard restriction isomorphism also preserves divisibility. More generally, if \(L=M^q\) on \(X\), the extension of \(M\) to \(Y\) is ample because its \(q\)-th power is \(-K_Y\). A smooth Fano fourfold has index at most five. This follows, for example, from the stronger primary statement [Fujino–Miyamoto, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/projective-space5.pdf): an anticanonical Cartier divisibility greater than the dimension forces projective space, whose index is five. Therefore \(q\le5\) in every Picard rank.

When \(\rho(X)=1\), Lefschetz gives \(\rho(Y)=1\), and the index is \(s\). There is no torsion ambiguity: smooth Fano varieties are simply connected and have \(H^1(\mathcal O)=H^2(\mathcal O)=0\), so their Picard groups identify with torsion-free integral second cohomology. [Hwang, On the degrees of Fano four-folds of Picard number 1](https://doi.org/10.1515/CRLL.2003.023) gives

\[
L^3=(-K_Y)^4\le625,
\]

with equality only for \(Y=\mathbf P^4\). The degree statement was checked against the author's published abstract; no new proof of Hwang's theorem is claimed. Taking \(Y=\mathbf P^4\) and a smooth quintic \(X\) gives \(L=\mathcal O_X(5)\), \(s=5\), and \(L^3=625\), and the pole-order construction supplies the smoothing.

Smooth Fano fourfolds form a bounded class. Their anticanonical divisors, or equivalently the bounded-polarization argument in [ample-fourfold-extension.md](ample-fourfold-extension.md), show that all \(X\) in the theorem belong to finitely many smooth deformation types. This conclusion applies also when \(\rho(X)>1\), although the explicit number 625 here was asserted only in rank one.

## Parameter-weight bound

In the rank-one setting of (4), the original \(Y_0=\operatorname{Proj}A_0\) provides a second, possibly singular extension. It is smooth near its boundary by the same full-ring argument. Off the boundary it is the quotient of \(\operatorname{Spec}B\) by \(\boldsymbol\mu_m\), so it is normal with rational quotient singularities. The ample boundary is Cartier, with normal class \(mL\). The extension theorem gives a Gorenstein canonical Fano fourfold, rather than the nonrational generalized-cone case.

Applying [rank-one-ample-extension-degree.md](rank-one-ample-extension-degree.md) gives

\[
\boxed{ms\le10,\qquad (mL)^3\le1024.}
\tag{6}
\]

This bounds the parameter weight separately from the sharper polarization divisibility \(s\le5\). The weight ten is attained: let

\[
f=x_0^{10}+x_1^{10}+x_2^{10}+y^5+z^2,
\qquad \deg(x_0,x_1,x_2,y,z)=(1,1,1,2,5),
\]

and let \(X=(f=0)\subset\mathbf P(1,1,1,2,5)\), \(L=\mathcal O_X(1)\). The earlier degree note checks smoothness, strictness, \(\rho=1\), and \(L^3=1\). The family \(f=t\) has a smooth affine fiber at \(t=1\) and parameter weight ten. After (5), its smooth Fano compactification is \(f=u^{10}\) in \(\mathbf P(1,1,1,2,5,1)\), with anticanonical class \(\mathcal O(1)\). The original compactification is \(\mathbf P(1,1,1,2,5)\), with boundary class \(\mathcal O(10)\).

## Remaining obstruction

A first-order negative-weight class is not an actual smoothing, and an unrestricted affine smoothing need not admit the grading in (4). The theorem supplies a complete geometric interpretation of the stated filtered class, rather than a presentation theorem for every Calabi–Yau threefold. The universal Hodge problem still requires a way to reach this bounded class, or an independent bound outside it.
