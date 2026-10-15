# Mori obstruction to an irrational K3 boundary

Date: 2026-10-16. Status: complete obstruction theorem. Under the rank-three restriction hypothesis below, an irrational nef boundary with \(D^2=\lambda DS\), \(\lambda>0\), cannot have pseudoeffective opposite normal \(-S|_S\). This supplies the geometric contradiction once an escape argument has forced that pseudoeffectivity.

## Statement

Let \(Y\) be a smooth complex projective threefold, and let \(S\in|-K_Y|\) be a smooth K3 surface. Suppose restriction identifies \(N^1(Y)_{\mathbb Q}\) with a three-dimensional rational subspace
\[
U_{\mathbb Q}\subset\operatorname{NS}(S)_{\mathbb Q}
\]
whose intersection form has signature \((1,2)\). Put
\[
n=S|_S,\qquad n^2<0.
\tag{1}
\]

Let \(D\) be a nef real divisor class on \(Y\), and set \(f=D|_S\). Assume
\[
f\ne0,\qquad f^2=nf=0,\qquad
D^2=\lambda DS\quad\text{in }N_1(Y)_{\mathbb R},
\qquad\lambda>0.
\tag{2}
\]
Suppose the ray \(\mathbb R_{\ge0}f\) is irrational.

**Theorem.** The class \(-n\) is not pseudoeffective on \(S\).

The proof does not require \(\operatorname{NS}(S)_{\mathbb Q}=U_{\mathbb Q}\). The K3 surface may have additional divisor classes. It also does not assume that \(D\) is semiample.

## Rational orthogonality

First,
\[
\{v\in U_{\mathbb Q}:fv=0\}=\mathbb Qn.
\tag{3}
\]
Indeed, if a rational \(v\) independent of \(n\) were orthogonal to \(f\), the rational plane spanned by \(n,v\) would equal \(f^\perp\cap U_{\mathbb R}\). Its intersection form has one-dimensional radical \(\mathbb Rf\). The kernel of a rational matrix is rational, contradicting the irrationality of that ray.

For later use, any rational divisor class \(E\) on \(Y\) satisfying \(D^2E=0\) therefore satisfies
\[
0=\lambda f(E|_S),\qquad E|_S=cn,\qquad E=cS
\quad\text{in }N^1(Y)_{\mathbb Q}
\tag{4}
\]
for some \(c\in\mathbb Q\). The last implication uses injectivity of restriction.

The class \(D\) has numerical dimension two. Indeed, \(D^3=\lambda D^2S=\lambda f^2=0\), whereas, for an ample divisor \(A\) on \(Y\),
\[
D^2A=\lambda f(A|_S)>0.
\tag{5}
\]

## A negative canonical curve

Suppose, for contradiction, that \(-n\) is pseudoeffective. Take its surface Zariski–Fujita decomposition
\[
-n=P+N,
\tag{6}
\]
where \(P\) is nef, \(N\) is an effective divisor with negative definite intersection matrix, and \(P\) is orthogonal to every component of \(N\). Both parts are rational classes because \(-n\) is rational. Explicitly, the coefficients of \(N\) solve the nonsingular rational linear system obtained by pairing with its components.

This is the usual decomposition for a pseudoeffective rational surface divisor; see [Fujita, *On Zariski problem*, §1](https://doi.org/10.3792/pjaa.55.106). Its rational formulation is also recalled in [Li, *Integral Zariski decompositions on smooth projective surfaces*, §2](https://arxiv.org/pdf/2306.11292#page=4).

Since \(f\) is nef,
\[
0=f(-n)=fP+fN
\]
is a sum of nonnegative terms. Hence \(fP=0\). On the full K3 Néron–Severi space, the Hodge index theorem implies that a nef class orthogonal to the nonzero nef isotropic class \(f\) is a nonnegative multiple of \(f\). Since \(P\) is rational and \(f\) is irrational, \(P=0\) numerically.

Thus \(-n\) is represented numerically by a nonzero effective rational divisor
\[
N=\sum_i a_i\Gamma_i,\qquad a_i>0,\qquad N^2=n^2<0.
\tag{7}
\]
Every component satisfies \(f\Gamma_i=0\). Moreover, at least one component \(\Gamma\) has \(N\Gamma<0\), since \(N^2=\sum_i a_iN\Gamma_i<0\). Regard this curve as a curve on \(Y\). Then
\[
D\Gamma=f\Gamma=0,\qquad
K_Y\Gamma=-n\Gamma=N\Gamma<0.
\tag{8}
\]

The cone theorem now supplies a \(K_Y\)-negative extremal ray \(R\subset D^\perp\). To see the face assertion precisely, choose an ample \(A\) and \(\varepsilon>0\) with \((K_Y+\varepsilon A)\Gamma<0\). The cone theorem decomposes the curve cone into its \((K_Y+\varepsilon A)\)-nonnegative part and finitely many relevant negative extremal rays. Every summand has nonnegative \(D\)-degree. Because \(D\Gamma=0\), each ray occurring with positive coefficient has \(D\)-degree zero, and at least one occurs.

## The contraction

Let
\[
\varphi:Y\longrightarrow Z
\tag{9}
\]
be the elementary contraction of \(R\). The smooth-threefold classification gives a divisorial contraction or a contraction of fiber type; there is no small \(K_Y\)-negative contraction. A divisor having degree zero on \(R\) descends numerically, so
\[
D=\varphi^*L
\tag{10}
\]
for a nef real class \(L\) on \(Z\).

The precise primary references are [Mori, *Threefolds whose canonical bundles are not numerically effective*, Annals of Mathematics 116 (1982), Chapter 3 §1, Theorems (3.1)–(3.5), pp.146–147](https://annals.math.princeton.edu/1982/116-1/p04). Theorem (3.2) gives Picard descent; Theorems (3.3) and (3.5) give the divisorial and fiber-type alternatives. The original accessible announcement states the contraction, birational classification, and fiber-type alternatives in [Mori, PNAS 77 (1980), Theorems 4, 5, and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC349565/pdf/pnas00493-0067.pdf).

### Divisorial contraction

Let \(E\) be its prime exceptional divisor. Since \(\dim\varphi(E)\le1\), the projection formula and (10) give
\[
D^2E=0.
\tag{11}
\]
By (4), \(E=cS\) numerically. Pairing with the square of an ample divisor shows that \(c>0\), since both \(E\) and \(S\) are nonzero effective divisors.

For a nonzero curve class \(r\in R\), the exceptional divisor satisfies \(Er<0\). This follows from the negativity of the exceptional divisor of an elementary divisorial contraction, and is explicit in Mori's classification. But
\[
Er=cSr=-cK_Yr>0,
\tag{12}
\]
a contradiction.

### Contraction of fiber type

Because \(\nu(D)=2\) and \(D=\varphi^*L\), the base must have dimension two and \(L^2>0\). The alternative base dimensions zero and one would give \(D^2=0\).

A general fiber \(F\) is a smooth rational curve and
\[
SF=-K_YF>0.
\tag{13}
\]
Consequently, \(S\) dominates \(Z\); its map to \(Z\) is generically finite of positive degree. The projection formula gives
\[
D^2S=L^2\deg(\varphi|_S)>0,
\tag{14}
\]
contradicting \(D^2S=f^2=0\).

Both contraction types are impossible. This proves the theorem.

## Application to the escape problem

In the sequential two-plus-one format, the first block has Picard rank three and its restriction classes \(J,C_1,C_2\) are independent in the residual rank-three case. The divisor \(S=J-E_1-E_2\) is its smooth anticanonical K3 surface. Thus the restriction hypothesis above holds even when that K3 surface has extra Picard classes.

The [fixed-fiber nef-limit lemma](k3-fixed-fiber-nef-limit.md) places the entire marked sequence of ample lifts and its nef limit on one such block. The residual negative-normal identities then have exactly the form (1)–(2). The [section-growth argument](k3-anticanonical-section-volume.md) forces \(-n\) to be pseudoeffective on this fixed surface, and this theorem excludes the remaining irrational boundary. The resulting gluing bound is assembled in [negative-normal gluing finiteness](k3-negative-normal-gluing-finiteness.md).

This mechanism contracts a \(K_Y\)-negative ray inside the supporting face. It does not assert that the whole face is \(K_Y\)-negative, and is compatible with the [adjoint obstruction](k3-irrational-boundary-adjoint-obstruction.md).
