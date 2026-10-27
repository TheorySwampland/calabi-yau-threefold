# Geometry of the full Chern-zero face

**Scope correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the positive-cube theorem and uniform prime bound used in the proof of negative-prime nullity. Thus the assertion that every negative-Chern prime is fully null, and its two-flop contraction consequence, are conditional on those inputs along the relevant program; they are not established here for arbitrary nonnormal terminal type III. The product structure in the explicitly assumed no-negative-prime branch and the independent section-growth lemma are unaffected by this specific dependency.

Date: 2026-10-23. Status: derived nullity and product-structure theorem for the full Chern-zero face, with an independent integral section-growth estimate. These new arguments remain subject to mathematical review. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: [selection from an attained Chern curve ray](general-proportional-square-selection.md) constructs a rational nef divisor once the real nef reduction has dimension two, even if its map is only rational. The remaining numerical-dimension-two classes then all have nef dimension three. With nonzero Euler characteristic, [growing symmetric differentials](general-symmetric-euler-selection.md) reach a fibration or an attained canonical reduction in every rational rank. [Canonical face descent](general-canonical-face-descent.md) retains the additional curve constraints created by intervening flops.

Continuation: [full null contraction](general-full-null-contraction.md) proves that a real nef numerical-dimension-two class has finitely many fully null primes, at most \(\rho(X)-1\), and contracts all of them through one null program with a compatible smooth crepant source. No rationality assumption is required. The resulting target has no fully null prime, so the null-incidence criterion supplies its ample surface restriction; the minimal rational envelope, its nef cone and its Chern functional are retained.

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold, and put

\[
F_X=\operatorname{Nef}(X)\cap c_2(X)^\perp.
\]

Every prime divisor \(E\) with \(c_2(X)E<0\) is numerically trivial for the restriction of every class in \(F_X\). Thus the entire face lies in the rational intersection of the restriction kernels for the finite set of negative-Chern primes. Any such prime gives an attained crepant divisorial contraction after at most two flops, all preserving the chosen nef Chern-zero class.

For a class \(\alpha\in F_X\) of numerical dimension two, this gives the following global alternative:

1. If \(c_2(X)\) is identically zero, a rational ample class supplies the rational nef selection endpoint.
2. If a negative-Chern prime exists, it is fully \(\alpha\)-null and yields the attained canonical contraction above.
3. Otherwise, \(c_2(X)\ne0\) and

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0.
\tag{1}
\]

In the third case the square ray is rational on the entire numerical divisor space. More strongly, if \(U=\operatorname{span}_{\mathbb R}F_X\) and \(A\) is any ample class, then

\[
uv=\frac{Auv}{c_2(X)A}\,c_2(X)
\quad(u,v\in U).
\tag{2}
\]

The bilinear form \(Auv\) on \(U\) is nondegenerate of signature \((1,\dim U-1)\). Thus the full face has the same one-dimensional product-image structure as classes pulled back from a surface, although no surface morphism is constructed here.

A separate new lemma below proves quadratic section growth for integral approximations \(t\alpha+u+o(1)\) with a fixed displacement \(u\) satisfying \(\alpha^2u>0\). It permits leaving the minimal rational envelope, unlike approximation with absolute error tending to zero. It does not resolve the global square-ray branch: in the no-negative-prime case the whole Chern-zero hyperplane has no big direction, and \(\alpha^2u=0\) for every \(u\) in that hyperplane.

These conclusions leave the canonical-target continuation and rational selection from (1)–(2) open. They do not solve unrestricted deformation finiteness. The actual examples in [the tangent-envelope note](general-tangent-envelope-geometry.md) already show why rational selection cannot be restricted to an arbitrary minimal envelope.

## A surface perturbation lemma

**Lemma.** Let \(S\) be a smooth projective surface, let \(L\) be a big nef real divisor class, and let \(M\) be any real divisor class. If

\[
MC\ge0\quad\text{for every curve }C\subset S\text{ with }LC=0,
\tag{3}
\]

then \(L+\epsilon M\) is nef for every sufficiently small \(\epsilon>0\).

**Proof.** Choose a Kodaira decomposition \(L=A+G\), with \(A\) ample real and \(G\ge0\) a finite real divisor. For small \(\epsilon>0\), the class \(A+\epsilon M\) is ample. Every curve outside the finitely many components of \(G\) then has positive intersection with \(L+\epsilon M\). For a component \(C\) of \(G\) with \(LC>0\), positivity persists for small \(\epsilon\). For a component with \(LC=0\), assumption (3) gives nonnegative intersection. Taking the minimum of finitely many bounds proves the lemma. \(\square\)

## Every negative-Chern prime is null

For this section, let \(\alpha\) be any nef Chern-zero class, without a numerical-dimension restriction. Fix a prime divisor \(E\) with \(c_2(X)E<0\), let \(p:S\to E\) resolve its normalization, and put

\[
L=p^*(\alpha|_E),\qquad
M=p^*(\mathcal O_X(E)|_E).
\tag{5}
\]

The established [positive-cube theorem for a negative-Chern prime](general-null-face-realization.md#positive-cube-of-a-negative-chern-prime) gives \(M^2=E^3>0\). Suppose, for contradiction, that \(L\ne0\). We first produce an \(L\)-null, \(M\)-negative curve.

If \(L^2>0\), then \(L\) is big. If \(M\) were nonnegative on every \(L\)-null curve, the surface lemma would make \(L+\epsilon M\) nef for small positive \(\epsilon\). This implies that \(\alpha+\epsilon E\) is nef on \(X\): curves contained in \(E\) can be lifted to \(S\), while a curve not contained in \(E\) has nonnegative intersection with the effective Cartier divisor \(E\). But

\[
c_2(X)(\alpha+\epsilon E)=\epsilon c_2(X)E<0,
\]

contradicting nonnegativity of the Chern functional on the nef cone.

If \(L^2=0\), surface Hodge index and \(M^2>0\) imply \(LM\ne0\). There are two cases.

* If \(LM>0\), the class \(M\) lies in the positive component of the surface intersection cone: \(M^2>0\) and \(LM>0\) orient it toward an ample class. It is big. This last surface fact follows from Riemann–Roch for rational classes of positive square and positive ample degree, and then by taking rational convex combinations for real classes. Write \(M=A+G\) with \(A\) ample real and \(G\ge0\). If \(M\) is nonnegative on every \(L\)-null curve, then \(L+\epsilon M\) is nef for small \(\epsilon>0\): off \(\operatorname{Supp}G\), use the ample class \(L+\epsilon A\); on its finitely many components, use \(LC>0\) or the assumed sign when \(LC=0\). This gives the same impossible nef class \(\alpha+\epsilon E\).
* If \(LM<0\), normalization adjunction gives \(LK_S=LM-L\Delta<0\), where \(\Delta\ge0\) is the strict transform of the conductor; exceptional terms have zero \(L\)-degree. A nonzero nef square-zero surface class with negative canonical pairing is a positive multiple \(L=aF\) of a ruling fiber class. The proof and the normalization formula are given in [the attained-wall argument](general-null-face-realization.md#attainment-of-a-null-contraction-wall). A general fiber satisfies \(LF=0\) and \(MF=LM/a<0\).

Thus in every case there is a curve \(C\subset S\) with \(LC=0\) and \(MC<0\). A curve contracted by \(p\) has degree zero for both pullback classes in (5). Hence \(C\) maps to a genuine curve \(\gamma\subset E\), and the projection formula gives

\[
\alpha\gamma=0,\qquad E\gamma<0.
\tag{6}
\]

Choose a sufficiently small positive rational \(\delta\) for which \((X,\delta E)\) is klt. The cone theorem applied to the exposed \(\alpha\)-null face containing (6) supplies an \(\alpha\)-null, \(E\)-negative extremal ray. More explicitly, in a cone decomposition of \([\gamma]\), every summand has nonnegative \(\alpha\)-degree; because their sum has degree zero, the negative extremal summand can be chosen in the same null face. The contraction cannot have fiber type, since its curves cover \(X\), whereas an effective divisor cannot be negative on a covering family. If the contraction is divisorial, its exceptional prime is \(E\): the contracted curves cover the exceptional divisor and all lie in \(E\). The contraction and descent facts are [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 1.1(4)–(5)](https://arxiv.org/pdf/0909.4445).

If the contraction is small, flop it, and write \(\alpha^+\) and \(E^+\) for the corresponding classes. The descended real class pulls back nef on the smooth flopped threefold. Since the flop is \(\alpha\)-trivial, the cubic and Chern correction formulas give

\[
(\alpha^+)^2E^+=\alpha^2E,
\qquad c_2(X^+)\alpha^+=0.
\tag{7}
\]

For a primitive integral generator \(\eta\) of the flopped ray, the Chern correction for the prime itself is

\[
c_2(X^+)E^+
=c_2(X)E+2(E\eta)\sum_{d>0}d\,n_d
\le c_2(X)E-2.
\tag{8}
\]

Here \(E\eta\) is a negative integer and the local multiplicities \(n_d\) are nonnegative integers with nonzero sum. The transformed \(E^+\) remains prime. The relevant flop formulas and the uniform prime bound

\[
c_2(Z)F\ge-6
\tag{9}
\]

on every smooth strict Calabi–Yau model \(Z\) are established in [the prime-divisor Chern analysis](general-exceptional-selection.md#a-uniform-lower-bound-for-a-prime-divisor).

Nullity of the restricted class is preserved in both directions through an \(\alpha\)-trivial flop, by taking equal nef pullbacks on a common resolution and restricting to the strict transform of the prime. Hence the assumption \(L\ne0\) persists. Also, \(E^+\) is again a negative-Chern prime, so its cube remains positive by the cited theorem. The preceding surface argument therefore repeats on each new model.

Negative prime degrees are even and lie in \(\{-6,-4,-2\}\). Equation (8) permits at most two small steps before (9) forbids the next one. The attained ray must then give a crepant divisorial contraction \(f:X'\to Y\), with \(\alpha'=f^*\beta\). The Chern correction in [the canonical-target comparison](general-canonical-null-selection.md#the-singular-curve-correction) gives

\[
c_2(X')f^*\beta
=\widehat c_2(Y)\beta
+\sum_i\left(r_i+1-\frac1{|G_i|}\right)\beta C_i.
\]

Every term on the right is nonnegative for nef \(\beta\), and the left side is zero. Thus \(\beta\) has degree zero on every singular curve of \(Y\). If \(f(E')\) is a point, \(\alpha'|_{E'}\) is already trivial. If its image is a curve, that curve is a singular curve of the crepant target, so the same triviality follows from its zero \(\beta\)-degree. Transferring back through the flops contradicts \(L\ne0\). We have proved

\[
\alpha|_E\equiv0
\quad\text{for every nef }\alpha\text{ with }c_2(X)\alpha=0
\text{ and every prime }E\text{ with }c_2(X)E<0.
\tag{10}
\]

Once (10) is known, the attained contraction also exists when the restriction was zero at the start: \(E\) cannot be nef because its Chern degree is negative, so an \(E\)-negative curve exists, lies in \(E\), and is automatically \(\alpha\)-null. Apply the cone theorem and the same finite Chern budget. This proves the asserted nullity and attained contraction.

Negative-Chern primes form a fixed finite set by [the finite-support theorem](general-null-face-realization.md#finite-negative-support). Thus (10) puts the entire face \(F_X=\operatorname{Nef}(X)\cap c_2(X)^\perp\) in the rational subspace

\[
V_-={\bigcap}_{E:\,c_2E<0}
\ker\!\left(N^1(X)_{\mathbb R}\longrightarrow N^1(S_E)_{\mathbb R}\right),
\]

where \(S_E\) resolves the normalization of \(E\). The restriction maps are rational, so this is a constraint on the full face, independent of which irrational class was chosen. No smoothness of the eventual canonical target is inferred.

## Integral section growth with a fixed displacement

The next estimate permits leaving the minimal rational envelope.

**Lemma.** Let \(\alpha\) be nef on a smooth projective threefold \(X\) with \(K_X\simeq\mathcal O_X\), \(\alpha^3=0\), and \(\alpha^2\ne0\). Fix an integral divisor class \(u\) with

\[
d=\alpha^2u>0.
\tag{11}
\]

Suppose integral classes \(L_j\) have the form

\[
L_j=t_j\alpha+u+\delta_j,
\qquad t_j\longrightarrow+\infty,
\qquad \delta_j\in K,
\qquad \alpha^2\delta_j=0.
\tag{12}
\]

Here \(K\) is a fixed compact subset of the numerical divisor space. Then \(h^2(X,L_j)=O_{u,K}(t_j+1)\), and

\[
h^0(X,L_j)\ge\frac d2t_j^2-O_{u,K}(t_j+1)
\longrightarrow+\infty.
\tag{13}
\]

The constants may depend on \(u\) and \(K\); no uniformity as those data vary is asserted or needed.

**Proof.** Choose a very ample integral divisor \(A\) sufficiently positive that \(u+A+\delta\) is ample for every \(\delta\in K\), and choose a smooth surface \(S\in|A|\). For large \(j\),

\[
L_j+A=t_j\alpha+(u+A+\delta_j)
\]

is ample. Kodaira vanishing and the exact sequence

\[
0\longrightarrow\mathcal O_X(L_j)
\longrightarrow\mathcal O_X(L_j+A)
\longrightarrow\mathcal O_S(K_S+L_j|_S)
\longrightarrow0
\]

give

\[
H^2(X,L_j)\simeq H^1(S,K_S+L_j|_S).
\tag{14}
\]

Choose a smooth very ample curve \(C\subset S\) sufficiently positive that \(u|_S+C+\delta|_S\) is ample for every \(\delta\in K\). Then \(L_j|_S+C\) is ample for large \(j\), since it is the sum of the nef class \(t_j\alpha|_S\) and that ample class. Kodaira vanishing on \(S\), together with

\[
0\longrightarrow\mathcal O_S(K_S+L_j|_S)
\longrightarrow\mathcal O_S(K_S+L_j|_S+C)
\longrightarrow\mathcal O_C(K_C+L_j|_C)
\longrightarrow0,
\]

therefore gives

\[
h^2(X,L_j)
\le h^0(C,K_C+L_j|_C)
=O_{u,K}(t_j+1).
\tag{15}
\]

For the last bound, the degree on the fixed smooth curve is \(t_j\alpha C+O_{u,K}(1)\), and a line bundle of nonnegative degree \(e\) has at most \(e+1\) sections; one of negative degree has none.

Riemann–Roch yields

\[
\chi(X,L_j)=\frac{L_j^3}{6}+\frac{c_2(X)L_j}{12}
=\frac d2t_j^2+O_{u,K}(t_j+1).
\tag{16}
\]

The equality \(\alpha^2\delta_j=0\) makes the quadratic coefficient exactly \(d/2\), while the Chern term is at most linear in \(t_j\). Since \(h^0\ge\chi-h^2\), equations (15)–(16) prove (13). \(\square\)

This argument concerns numerical dimension two. For a square-zero class, the corresponding Riemann–Roch growth and the error bound (15) can both be linear in \(t_j\); the same estimate alone does not prove effectivity there.

If a rational subspace \(W\) contains \(\alpha\) and satisfies \(\alpha^2W=0\), ordinary lattice rounding supplies the hypotheses: choose \(\lambda_j\in\Lambda_W\) with \(\lambda_j-t_j\alpha\) in a fixed compact fundamental-domain error set, and put \(L_j=u+\lambda_j\). No density theorem or error tending to zero is needed for this section-growth construction.

## The full-face product structure

Assume there is no negative-Chern prime and \(c_2(X)\ne0\). Then the Chern functional is nonnegative on the entire pseudoeffective divisor cone, since every effective divisor is a nonnegative sum of primes. It is strictly positive on the big cone: a nonzero linear functional nonnegative on a closed full-dimensional cone cannot vanish at an interior point. Therefore

\[
H=c_2(X)^\perp
\quad\text{satisfies}\quad
H\cap\operatorname{Big}(X)=\varnothing.
\tag{17}
\]

Let \(\alpha\in F_X\) have numerical dimension two. If \(u\in H\) had \(\alpha^2u>0\), the weak Morse inequality would make \(\alpha+s u\) big for sufficiently small \(s>0\). Explicitly, choose an ample \(A\) with \(u+A\) ample, and write

\[
P_s=\alpha+s(u+A),\qquad Q_s=sA.
\]

Both are nef, and

\[
\operatorname{vol}(\alpha+s u)
\ge P_s^3-3P_s^2Q_s
=3s\alpha^2u+O(s^2)>0.
\]

This is the same [weak Morse argument used for the transverse envelope](general-exceptional-chern-correction.md#the-transverse-numerical-dimension-two-branch), now on the entire hyperplane \(H\). It contradicts (17). Replacing \(u\) by \(-u\) excludes a negative value as well. Hence \(\alpha^2|_H=0\), and the codimension-one property of \(H\) gives (1). The coefficient is positive by evaluation on an ample class.

The proportionality follows directly from cone geometry; a purported rational-selection subcase with no negative-Chern prime and \(\alpha^2|_H\ne0\) is therefore empty. The section-growth lemma is an independent effectivity result, not a resolution of that nonexistent subcase.

Now fix one numerical-dimension-two class \(\alpha\in F_X\), and let \(\beta\in F_X\) be arbitrary. By (17), no class of \(F_X\) is big. Every \(\alpha+t\beta\), for \(t\ge0\), still has numerical dimension two: its square has positive ample degree because all mixed nef intersections are nonnegative and \(\alpha^2A>0\). Thus

\[
(\alpha+t\beta)^2\in\mathbb R c_2(X)
\quad(t\ge0).
\]

Passing to the quotient of \(N_1(X)_{\mathbb R}\) by \(\mathbb R c_2(X)\) and comparing coefficients of this quadratic polynomial gives \(\alpha\beta,\beta^2\in\mathbb R c_2(X)\). Applying the same statement to sums of two classes of \(F_X\), and polarizing, proves that every product of two elements of \(U=\operatorname{span}_{\mathbb R}F_X\) lies on this line. Evaluation on \(A\) identifies its coefficient and proves (2).

The ambient Hodge-index form \(q_A(u,v)=Auv\) has signature \((1,\rho(X)-1)\). Since \(U\) contains \(\alpha\) with \(q_A(\alpha,\alpha)>0\), its restriction is nondegenerate with signature \((1,\dim U-1)\). Also \(c_2(X)U=0\), so (2) gives \(U^3=0\).

This is a structural constraint on the full face. It does not make \(U\) a rational subspace or produce a rational pseudoeffective class in it. The other remaining branch is an actual contraction whose target may be canonical rather than smooth; the smooth Chern theorem cannot simply be iterated there.

## A limitation of small absolute error

The new construction retains a fixed integral displacement \(u\notin W\). Such a displacement cannot be replaced by an arbitrary error tending to zero while preserving integrality.

If \(V\) is a rational numerical subspace containing \(W\), the image of its integral lattice in \(V/W\) is discrete. Therefore every sequence of integral classes satisfying

\[
L_j=t_j\alpha+o(1)
\]

eventually lies in \(W\): project to \(V/W\), where its lattice images tend to zero and must eventually vanish. Thus the earlier absolute-error construction intrinsically stays in the minimal envelope. Merely observing that the larger hyperplane \(H\) contains a big class does not make that construction escape it. The two-hyperplane estimate above permits the fixed displacement in (12), which is the new mechanism.

Continuation on 2026-10-27, thirty-seventh batch: The [surface-duality theorem](general-smooth-euler-zero-selector.md) supplies rational selection when the minimal rational envelope has zero cubic, and proves that the whole Chern-zero face preserves every actual null curve under the stated no-fully-null-prime hypothesis. The [simultaneous zero-prime shift](general-simultaneous-chern-zero-prime.md) retains those curves while making all zero primes fully null. The real face span is not assumed rational.
