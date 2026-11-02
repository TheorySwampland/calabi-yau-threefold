# Arithmetic refinement of the canonical core cubic

Date: 2026-11-01. Status: a sharper rank bound deduced from a localized circle-method argument; new deductions await independent review. Bernert's paper is an ordinary preprint input. The earlier rank-eighteen argument remains independently recorded and unchanged.

## Result

Every accessible canonical core \(Z\) satisfies

\[
\boxed{\rho(Z)\le16.}
\tag{1}
\]

For its geometrically integral cubic \(F(D)=D^3\), the more precise constraint is

\[
\boxed{\rho(Z)-3\le h_{\mathbf Q}(F)\le13.}
\tag{2}
\]

This improves the upper bound \(18\) from [core-cubic-rank.md](core-cubic-rank.md). The input produces rational zeros in a prescribed smooth real patch of the actual nef boundary. Full weak approximation is not claimed. The remaining integral degree problem is unchanged.

## Retained geometric interface

Write \(r=\rho(Z)\), \(C=\operatorname{Amp}(Z)\), and \(K=\operatorname{Nef}(Z)\). The preceding note proves that \(C\) is an entire component of \(\{F>0\}\), that \(F\) is Gårding-hyperbolic with respect to every ample class, and that its Hessian at an ample Cartier class is nondegenerate. There is no nonzero rational point of \(\partial C\).

When \(F\) is geometrically integral, there is a nonzero \(B\in\partial C\) with \(dF(B)\ne0\), and a whole neighborhood of \([B]\) in the smooth real cubic \(Y=\{F=0\}\subset\mathbf P^{r-1}\) belongs to the projectivized nef boundary. We use this actual boundary patch, denoted by \(U\).

The rationally reducible case already has \(r\le4\); the rationally irreducible but geometrically reducible case has \(r\le3\). The full rank-three norm case has since been classified by [core-norm-chern.md](core-norm-chern.md). Thus it is enough to improve the bound for geometrically integral \(F\).

## Localized count at the chosen real patch

The source is [Bernert, *Small solutions to homogeneous and inhomogeneous cubic equations*, arXiv:2310.02039v1](https://arxiv.org/pdf/2310.02039v1), dated 2023-10-03. Theorem 1, printed pp. 1–2, concerns a nondegenerate integral cubic polynomial \(\phi\) whose cubic part has \(h\)-invariant at least fourteen. It assumes solubility of \(\phi=0\) modulo every prime power. For a suitable box \(\mathcal B=z+[-1,1]^r\), centered at a nonsingular real zero of the cubic part, it proves

\[
N(T,\mathcal B)
:=\#\{x\in\mathbf Z^r\cap T\mathcal B:\phi(x)=0\}
=(1+o(1))\mathfrak S\mathfrak I\,T^{r-3},
\qquad \mathfrak S,\mathfrak I>0.
\tag{3}
\]

For our homogeneous \(F\), after clearing denominators the congruence condition holds using the zero residue vector. Nondegeneracy follows from the nondegenerate ample Hessian.

The needed freedom to place the box in \(U\) is a deduction from the proof, rather than an additional conclusion quoted from Theorem 1. Here are the relevant choices and dependencies.

Choose a real representative \(p\) of a point in \(U\). A fixed rational linear change of coordinates makes two components of \(\nabla F(p)\), say \(\partial_1F(p)\) and \(\partial_2F(p)\), strictly positive. This is possible because \(dF(p)\ne0\). Rational coordinate changes preserve the \(h\)-invariant and rational points; denominators are cleared once afterward.

Take \(z=Rp\), with \(R\) a sufficiently large fixed real number. Homogeneity gives \(F(z)=0\), and both selected derivatives stay strictly positive throughout \(\mathcal B=z+[-1,1]^r\). The box misses zero. Its projective image is contained in an ambient neighborhood whose intersection with \(Y(\mathbf R)\) lies in \(U\).

In [§4, Lemma 4](https://arxiv.org/pdf/2310.02039v1), the singular-integral argument is stated for such a box with two derivatives bounded away from zero. The other appearances of its center in §3 and §5.4, including (5.9), contribute fixed size or derivative constants. In the fixed-coefficient argument of §7.3, these constants are absorbed while \(T\to\infty\); the major-arc size condition involving \(|z|^2\) is satisfied by the same small-power choices. Lemmas 5–6 construct centers uniform in the coefficient height for the separate small-solution estimates. That coefficient-uniform center is not needed here.

Thus the positive asymptotic (3) holds for a box placed in the prescribed boundary patch. For sufficiently large \(T\), it gives a nonzero integral zero whose projectivization belongs to \(U\). This contradicts the core condition. Therefore

\[
h_{\mathbf Q}(F)\le13.
\tag{4}
\]

The localization uses fixed coefficients and a fixed chosen patch. No estimate uniform over all core cubics, all boundary points, or shrinking patches is asserted or needed.

## Lower bound from a rational zero space

The lower bound \(h_{\mathbf Q}(F)\ge r-3\) was already obtained through Swarbrick Jones's weak-approximation theorem in [core-cubic-rank.md](core-cubic-rank.md). There is also a direct hyperbolic explanation, useful for the remaining arithmetic problem.

Fix an ample rational \(e\). If \(v\ne0\) is a rational cubic zero, then

\[
D_eF(v)<0.
\tag{5}
\]

Indeed, its three hyperbolic eigenvalues have product zero. Their pairwise-product sum is \(D_eF(v)/F(e)\). If this sum were positive, the two nonzero eigenvalues would have the same sign; if it were zero, at least two eigenvalues would vanish. In either case \(v\) or \(-v\) would lie in \(K\). The case of three zero eigenvalues is excluded by pointedness. A nonzero rational nef boundary class would result, proving (5).

Let \(W\subset V_{\mathbf Q}\) be a rational linear subspace on which \(F\) vanishes identically. Equation (5) makes the rational quadratic form \(D_eF|_W\) negative definite: it is negative on every nonzero rational vector, and a kernel of a rational semidefinite matrix would contain a rational vector. On \(\mathbf Re\oplus W_{\mathbf R}\),

\[
F(te+w)
=t\left(F(e)t^2+D_wF(e)t+D_eF(w)\right).
\tag{6}
\]

The parenthesized quadratic form has Lorentz signature \((1,\dim W)\). Its positive component containing \(e\) is exactly the intersection of \(C\) with this subspace; its nonzero null rays are therefore actual nef boundary rays. If \(\dim W\ge4\), Meyer's theorem supplies a nonzero rational null vector of that quadratic form, contradicting the core condition. Thus

\[
\dim W\le3.
\tag{7}
\]

A minimal presentation \(F=\sum_{j=1}^h L_jQ_j\) gives the rational zero space \(L_1=\cdots=L_h=0\), of dimension at least \(r-h\). Equation (7) yields \(h\ge r-3\). Combining this with (4) proves (2), and hence (1), without any need to improve the rational-zero theorem for arbitrary cubics.

## Why ten-variable existence alone does not suffice

[Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2](https://arxiv.org/html/2610.08226v2), revised 2026-10-14, proves existence of a nonzero rational zero for every cubic in at least ten variables. It is an ordinary new preprint input. Its main theorem does not put that zero in the chosen real component, and this note does not use it to claim \(r\le9\).

There is a geometric obstruction to filling this gap with elementary chord constructions. When a real cubic has an oval component, a real projective line meets that component an even number of times, with tangencies counted. Consequently secant and tangent operations starting only on the other component remain there. See [Papanikolopoulos–Siksek, *A Mordell–Weil theorem for cubic hypersurfaces of high dimension*, §4 and Lemma 7.1](https://arxiv.org/pdf/1605.02787v1): their construction first obtains a rational oval point through weak approximation. Unirationality or rational-zero existence on the other component cannot replace that step.

The retained smooth-cubic bound \(r\le9\), singular-locus restrictions, and the classified norm sector remain valid. General singular cubics of ranks ten through sixteen are not eliminated by the present argument. Neither (1) nor (2) bounds an ample Cartier cube or the rank of a smooth source before its exceptional divisors are contracted.
