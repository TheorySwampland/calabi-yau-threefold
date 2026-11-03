# Rational restrictions and exceptional hyperplanes of a core cubic

Date: 2026-11-01. Status: new deductions awaiting independent review. The arbitrary-restriction step in BBGW §4 is replaced by a no-rational-line argument. In ten variables, the resulting arithmetic and geometric exceptional-hyperplane bounds are exactly those used in BBGW Corollary 4.4. No localized asymptotic or rank-nine theorem is claimed here.

## Result

The main algebraic statement applies to every rational cubic, without a cone or ampleness hypothesis on its ambient space.

**Theorem 1.** Let \(f\ne0\) be a homogeneous rational cubic in \(m\ge3\) variables. Suppose that \(\{f=0\}\) contains no projective line defined over \(\mathbf Q\). Then its affine singular locus satisfies

\[
\boxed{\dim\{x:\nabla f(x)=0\}\le
\left\lfloor\frac{2m-2}{3}\right\rfloor.}
\tag{1}
\]

Dimensions are geometric, over \(\overline{\mathbf Q}\). Reducibility and conicality are allowed. The case \(m=2\) is excluded: \(f=xy^2\) has a one-dimensional affine singular locus but no two-dimensional rational null subspace.

For a geometrically integral cubic \(Y=\{F=0\}\subset\mathbf P^{n-1}_{\mathbf Q}\), put

\[
B_t=\{[v]:\dim\operatorname{Sing}(Y\cap H_v)\ge t\},
\qquad H_v=\{v\cdot x=0\},
\]

where the hyperplane-section singular locus is interpreted scheme-theoretically. Let \(A_t\) be the Zariski closure of \(B_t(\mathbf Q)\).

**Theorem 2.** If \(Y\) contains no rational projective line and

\[
t\ge\max\{1,\dim\operatorname{Sing}Y\},
\]

then

\[
\boxed{1+\dim A_t\le
\max\left\{0,n-\left\lceil\frac{3t+5}{2}\right\rceil\right\}.}
\tag{2}
\]

We use \(1+\dim\varnothing=0\). In particular, a ten-variable core cubic satisfies

\[
\boxed{B_4(\mathbf Q)\text{ is finite},\qquad
B_5(\mathbf Q)=\varnothing.}
\tag{3}
\]

Together with the retained semistability and Gauss-map results, it also satisfies

\[
\boxed{\dim\operatorname{Sing}Y\le4,\quad
\dim B_4\le3,\quad\dim B_5\le2,\quad B_6=\varnothing.}
\tag{4}
\]

Thus the ten-variable conclusions corresponding to BBGW Corollary 4.4 are available, even though \(Y(\mathbf Q)\) is nonempty. The subspaces used in proving (2) need not contain an ample class.

## Semistable singular locus

We first recall the weight calculation behind the singular-locus bound for a semistable cubic. Write \(\Phi\) for the symmetric polarization of \(f\). If \(f\) is semistable and every occurring monomial has nonnegative weight in some basis over \(\overline{\mathbf Q}\), then the sum of the variable weights is nonnegative. Otherwise subtracting their negative mean would give a determinant-one weighting with every occurring monomial of positive weight, contradicting semistability.

Let \(S\) be a positive-dimensional irreducible component of the affine singular locus, of dimension \(s\). At a generic nonzero smooth point \(x\in S\), let

\[
T=T_xS,\qquad K=\ker\operatorname{Hess}f(x),\qquad
r=\operatorname{rank}\operatorname{Hess}f(x).
\]

The rank is constant on an open subset of \(S\). Differentiating \(\nabla f=0\) gives \(T\subset K\), so \(s\le m-r\). The Hessian tangent identity gives \(\Phi(T,K,K)=0\), and the definition of \(K\) gives \(\Phi(x,K,V)=0\). Choose a basis adapted to

\[
\overline{\mathbf Q}x\subset T\subset K\subset V,
\]

and give these successive pieces weights \(-4,-1,0,2\). A monomial involving \(x\) must have its other two variables in the weight-two piece. A monomial involving the weight-minus-one piece and no \(x\) must have at least one weight-two variable. Consequently every occurring monomial has nonnegative weight, and semistability implies

\[
-4-(s-1)+2r\ge0,
\qquad s\le2r-3.
\]

Combining this with \(s\le m-r\) gives \(3s\le2m-3\). Thus any nonzero semistable cubic in \(m\) variables has

\[
\dim\operatorname{Sing}_{\mathrm{aff}}f
\le\max\left\{0,\left\lfloor\frac{2m-3}{3}\right\rfloor\right\}.
\tag{5}
\]

This is the weight proof in [Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2, Lemmas 3.1 and 3.9](https://arxiv.org/html/2610.08226v2#S3). It uses semistability for this conclusion, not the absence of rational zeros once semistability is supplied.

We also use the rational instability statement already pinned in [core-cubic-semistability.md](core-cubic-semistability.md#weight-reduction): an unstable rational cubic admits a rational basis and rational weights such that every occurring monomial has nonnegative weight and the sum of the weights is negative. The rationality input is [Kempf, *Instability in invariant theory*, published Corollary 4.3](https://annals.math.princeton.edu/1978/108-2/p04); [Theorem 7(c) in the accessible transcription](https://arxiv.org/pdf/1807.02890v1#page=9) gives the required rational destabilizing subgroup. A small common shift of its weights gives the stated normalization.

In particular a rational cubic with no nonzero rational zero is semistable: in any rational basis all pure-cube coefficients are nonzero, so nonnegative monomial weights force every variable weight to be nonnegative. The preceding rational instability criterion excludes instability.

## One negative variable

We prove Theorem 1. If \(f\) is semistable, (5) implies (1). Suppose instead that it is unstable, and choose rational weights as above.

The coordinate subspace spanned by the negative-weight variables is a rational null subspace: every cubic monomial supported there has negative weight and therefore vanishes from \(f\). By the absence of a rational projective line, its vector dimension is at most one. Since the total weight is negative, there is exactly one negative variable, say \(x\), of weight \(-a\), with \(a>0\). Write the other weights as \(b_i\ge0\). They satisfy

\[
\sum_i b_i<a.
\tag{6}
\]

No term \(x^3\) or \(x^2y_i\) can occur. A term \(xy_iy_j\) with \(i\ne j\) would require \(b_i+b_j\ge a\), contrary to (6). A term \(xy_i^2\) requires \(b_i\ge a/2\), and there can be at most one such index. Therefore either \(f\) is independent of \(x\), or, after relabeling the remaining variables,

\[
f(x,y,z)=cxy^2+g(y,z),\qquad c\in\mathbf Q^*,
\quad z=(z_1,\ldots,z_{m-2}).
\tag{7}
\]

This classification of the unstable form is the only additional weight argument needed.

If \(f\) is independent of \(x\), write \(f=g(z)\) in the other \(m-1\) variables. The cubic \(g\) has no nonzero rational zero. Otherwise the line joining the \(x\)-axis point to such a zero would be a rational projective line on \(f=0\). Hence \(g\) is semistable, and

\[
\operatorname{Sing}_{\mathrm{aff}}f
=\mathbf A^1_x\times\operatorname{Sing}_{\mathrm{aff}}g.
\]

Since \(m\ge3\), (5) gives

\[
\dim\operatorname{Sing}_{\mathrm{aff}}f
\le1+\left\lfloor\frac{2(m-1)-3}{3}\right\rfloor
=\left\lfloor\frac{2m-2}{3}\right\rfloor.
\tag{8}
\]

Now consider (7), and put \(g_0(z)=g(0,z)\). Again \(g_0\) has no nonzero rational zero: one would span a rational null plane together with the \(x\)-axis. In particular \(g_0\ne0\), since \(m-2\ge1\), and \(g_0\) is semistable.

At a singular point of \(f\), the equation \(\partial_xf=cy^2=0\) gives \(y=0\). The remaining derivatives in the \(z\)-directions are then the derivatives of \(g_0\). Thus, as reduced sets,

\[
\operatorname{Sing}_{\mathrm{aff}}f
\subset\mathbf A^1_x\times\{0\}_y
\times\operatorname{Sing}_{\mathrm{aff}}g_0.
\tag{9}
\]

The omitted equation \(\partial_y g(0,z)=0\) can only decrease the dimension. Formula (5) yields

\[
\dim\operatorname{Sing}_{\mathrm{aff}}f
\le1+\max\left\{0,
\left\lfloor\frac{2(m-2)-3}{3}\right\rfloor\right\}.
\tag{10}
\]

For \(m=3\), this is at most one, equal to the right side of (1). For \(m\ge4\), it is at most \(\lfloor(2m-4)/3\rfloor\), which is stronger than (1). This proves Theorem 1, including the small-dimensional edge case.

## Arbitrary rational section

The absence of a rational projective line passes to every rational subspace \(M\) of the original variable space. If \(\dim M\ge2\), it also ensures that \(F|_M\) is not identically zero. Consequently, whenever \(\dim M\ge3\), Theorem 1 gives

\[
\dim\operatorname{Sing}_{\mathrm{aff}}(F|_M)
\le\left\lfloor\frac{2\dim M-2}{3}\right\rfloor.
\tag{11}
\]

This statement requires no ample vector in \(M\), no hyperbolicity of \(F|_M\), and no inherited Hodge signature. A restricted cubic can be unstable; (7)–(10) control that possibility directly.

## Exceptional rational hyperplane

We now adapt the geometric argument of [BBGW Proposition 4.1](https://arxiv.org/html/2610.08226v2#S4). Its incidence construction does not require the absence of rational points until the final restriction estimate. We describe the needed interface explicitly.

Let \(Z\) be an irreducible component of the smooth locus of \(A_t\). Since \(A_t\) is the Zariski closure of its rational points, they are dense. After replacing \(Z\) by a suitable nonempty open subset, the incidence family of hyperplane-section singular points has a smooth dominant piece of relative dimension \(e\ge t\). For a vector \(v\) over this open subset, set

\[
M_v=(T_v\widehat Z)^\perp,
\qquad m=\dim M_v=n-1-\dim Z.
\]

Differentiating the incidence relations \(F(x)=v\cdot x=0\) and \(\nabla F(x)\parallel v\) puts the affine cone of the fiber in

\[
\{x\in M_v:\nabla F(x)\in M_v^\perp\}.
\tag{12}
\]

If the chosen incidence piece lies in \(\operatorname{Sing}Y\), the assumption \(t\ge\dim\operatorname{Sing}Y\) makes it generically a product with a maximal singular component, and the same inclusion follows by differentiating \(v\cdot x=0\). Thus (12) has dimension at least \(e+1\).

Choose \(v\) rational in this open subset. Then \(M_v\) is rational. Since \(t\ge1\), we have \(m\ge e+1\ge2\), so \(F|_{M_v}\ne0\) by the null-line condition. The set (12) is precisely the affine singular locus of this restriction. A nonzero cubic has affine singular locus of dimension at most \(m-1\), hence \(m\ge e+2\ge3\). Theorem 1 is therefore applicable, with no small-dimensional exception:

\[
t+1\le e+1
\le\dim\operatorname{Sing}_{\mathrm{aff}}(F|_{M_v})
\le\frac{2m-2}{3}.
\]

It follows that

\[
m\ge\left\lceil\frac{3t+5}{2}\right\rceil,
\qquad
1+\dim Z\le n-\left\lceil\frac{3t+5}{2}\right\rceil.
\]

Taking all components proves (2). If its right side before taking the maximum is nonpositive, no nonempty component can exist.

For ten variables, \(t=4\) gives \(1+\dim A_4\le1\), so \(B_4(\mathbf Q)\) is finite. The choice \(t=5\) gives \(1+\dim A_5\le0\), so \(B_5(\mathbf Q)=\varnothing\). These conclusions require \(\dim\operatorname{Sing}Y\le4\), supplied for the core by semistability as recalled below.

For comparison, in the full range \(n\ge10\), whenever \(\dim\operatorname{Sing}Y\le n-6\), formula (2) makes \(B_{n-5}(\mathbf Q)\) empty. It makes \(B_{n-6}(\mathbf Q)\) finite for \(n=10,11\), and empty for \(n\ge12\). The \(n=11\) statement is weaker than the original no-rational-point conclusion. No such loss occurs in the ten-variable application.

## Geometric hyperplane bound in ten variables

For an accessible ten-variable core cubic, the retained [semistability theorem](core-cubic-semistability.md) and the weight calculation (5) give

\[
s:=\dim\operatorname{Sing}Y\le4.
\tag{13}
\]

The same semistability weight argument in BBGW Lemma 3.11 says that a geometric vector space \(L\) contained in the affine singular locus has \(\dim L\le n/3\). Indeed, assign weights \(-2\) on \(L\) and \(1\) on a complement; the identity \(\Phi(L,L,V)=0\) makes every occurring monomial have nonnegative weight.

Let \(\Gamma\subset Y\times Y^*\) be the conormal variety, and let \(W_t\) be the locus where its fiber over the dual projective space has dimension at least \(t\). The [Gauss-map theorem](core-gauss-map.md) gives generic fiber dimension zero. Thus for every \(t\ge1\), the preimage of \(W_t\) is a proper closed subset of the irreducible \((n-2)\)-dimensional variety \(\Gamma\). Therefore

\[
\dim W_t\le n-3-t.
\tag{14}
\]

For \(t\ge s\), any component of \(\operatorname{Sing}(Y\cap H_v)\) of dimension at least \(t\) either meets \(Y_{\mathrm{sm}}\), in which case \([v]\in W_t\), or is a maximal \(t\)-dimensional component of \(\operatorname{Sing}Y\). In the latter case, if \(t+1>n/3\), its affine cone is not linear by the preceding singular-linear-space bound. Its linear span then has vector dimension at least \(t+2\), and the hyperplanes containing it form a projective space of dimension at most \(n-t-3\). There are finitely many such singular components. Combining this with (14) gives

\[
\dim B_t\le n-t-3
\quad\text{if }t\ge\max\{1,s\}\text{ and }t+1>n/3.
\tag{15}
\]

For \(n=10\), (13) and (15) yield \(\dim B_4\le3\) and \(\dim B_5\le2\).

Finally, every hyperplane section obeys

\[
\dim\operatorname{Sing}(Y\cap H)\le s+1.
\tag{16}
\]

To see this, choose coordinates with \(H=\{x_n=0\}\). On any positive-dimensional projective component \(S\) of the section's singular locus, all derivatives in the hyperplane directions vanish. The one remaining derivative \(\partial_{x_n}F\) is a quadratic section. If it vanishes identically on \(S\), then \(S\subset\operatorname{Sing}Y\). Otherwise its zero set on \(S\) is nonempty of dimension \(\dim S-1\) and lies in \(\operatorname{Sing}Y\). This proves (16), including the empty ambient singular-locus case. Formula (13) then gives \(B_6=\varnothing\), completing (4).

## Scope

The arbitrary rational spaces \(M_v\) in BBGW §4 are now controlled without assuming that they contain an ample class. The unstable restrictions are handled explicitly, and the small loss in (1) disappears from the two critical ten-variable arithmetic conclusions.

Together, (3)–(4) supply the exceptional-hyperplane conclusions needed at that point of the ten-variable stratification. The separate [binary-fiber theorem](core-binary-fiber.md) supplies the second moment, and [core-localized-count.md](core-localized-count.md) assembles the complete localized circle-method argument. Their [rank consequence](core-localized-rank.md) does not give a universal ample Cartier degree bound or a deformation-finiteness theorem.
