# Binary fibers and the second moment on a rational frequency space

Date: 2026-11-01. Status: a new proof of the binary-fiber and second-moment interface for actual core cubics, awaiting independent review. The ordinary BBGW preprint supplies the downstream sheaf-theoretic statement identified below. No localized counting asymptotic or new core-rank bound is claimed.

## Result

Let \(Z\) be an accessible canonical core, let \(n=\rho(Z)\ge9\), and write its intersection cubic, after choosing rational coordinates and clearing denominators, as

\[
F\in\mathbf Z[x_1,\ldots,x_n],
\qquad Y=\{F=0\}\subset\mathbf P^{n-1}_{\mathbf Q}.
\tag{1}
\]

For a prime power \(q=p^a\), a nontrivial additive character \(\psi:\mathbf F_q\to\mathbf C^\times\), and \(v\in\mathbf F_q^n\), put

\[
T_{q,\psi}(v)
=\sum_{\substack{x\in\mathbf F_q^n\\F(x)=0}}\psi(v\cdot x)
-q^{n-1}\mathbf 1_{v=0}.
\tag{2}
\]

**Theorem.** For every fixed rational linear frequency space \(L\subset(\mathbf Q^n)^*\) of codimension two, there are a finite set of primes \(S_{F,L}\) and a constant \(C_{F,L}\) such that

\[
\boxed{
\sum_{v\in L(\mathbf F_{p^a})}|T_{p^a,\psi}(v)|^2
\le C_{F,L}\,p^{a(2n-3)}
}
\tag{3}
\]

for every \(p\notin S_{F,L}\), every \(a\ge1\), and every nontrivial \(\psi\). Integral models of \(L\) agree after enlarging the finite exceptional set.

The result includes binary restrictions that are pure cubes. Neither \(Y(\mathbf Q)=\varnothing\) nor squarefreeness of every binary restriction is assumed. The constant and exceptional-prime set may depend on the fixed rational space \(L\); the theorem does not assert uniformity as \(L\) varies through all rational spaces.

This proves the interface in [Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2, §9, Lemmas 9.1–9.2](https://arxiv.org/html/2610.08226v2#S9) under the retained actual-core hypotheses. The new step replaces the final binary-squarefreeness argument in Lemma 9.2 by geometric nonconicality.

## Core input

Only three retained properties of the actual cubic are needed:

* \(F\) is geometrically irreducible.
* \(Y\) is not a cone over \(\overline{\mathbf Q}\).
* \(Y\) contains no projective line defined over \(\mathbf Q\).

The first two follow from [core-cubic-rank.md](core-cubic-rank.md) in the present range. In particular, the nondegenerate Hessian at a rational ample class excludes a geometric cone direction. The last is [the rational null-line theorem](core-null-line.md#result), valid for \(n\ge9\).

Let \(W=L^\perp\subset\mathbf Q^n\). This is a rational two-dimensional vector space. The last property gives

\[
F|_W\ne0,
\tag{4}
\]

because otherwise \(\mathbf P(W)\) would be a rational line in \(Y\). Choose a rational decomposition \(\mathbf Q^n=W\oplus U\), with coordinates \((X_1,X_2,T_3,\ldots,T_n)\). We may choose the first basis vector of \(W\) outside the zero set of \(F|_W\). Thus the coefficient of \(X_1^3\) is a nonzero rational constant. Dividing by this constant when proving irreducibility makes the cubic monic in \(X_1\).

No hyperplane-section semistability, rational-point exclusion, or Gauss-map hypothesis is used in the argument below.

## Generic binary fiber

**Lemma 1.** Suppose a homogeneous cubic \(F\) over \(\mathbf Q\) is geometrically irreducible and nonconical, and its restriction to the coordinate binary plane is nonzero. Set

\[
k=\overline{\mathbf Q},
\qquad K=k(T_3,\ldots,T_n),
\qquad f(X_1,X_2)=F(X_1,X_2,T_3,\ldots,T_n).
\tag{5}
\]

Then \(f\) is irreducible in \(\overline K[X_1,X_2]\).

**Proof.** Make the rational binary coordinate change and constant normalization just described. Geometric irreducibility says that \(F\) is irreducible in \(k[T_3,\ldots,T_n,X_1,X_2]\). It has positive degree in the binary variables, so it is primitive over the unique-factorization domain \(k[T_3,\ldots,T_n]\). Gauss's lemma gives irreducibility of \(f\) in \(K[X_1,X_2]\).

Its total binary degree is exactly three, and it is monic of degree three in \(X_1\). Suppose it becomes reducible over \(\overline K\). In characteristic zero its absolute factors are distinct, and the Galois group of \(\overline K/K\) permutes them transitively: otherwise the product over one orbit, normalized to be monic in \(X_1\), would be a proper factor over \(K\). All factors consequently have the same total degree. Since the total degree is three, there must be exactly three linear factors. The degree-three leading coefficient in \(X_1\) makes each factor have nonzero \(X_1\)-coefficient. Normalize each to obtain the exact factorization

\[
f(X_1,X_2)
=\prod_{i=1}^3\bigl(X_1+b_iX_2+c_i\bigr),
\qquad b_i,c_i\in\overline K.
\tag{6}
\]

Here the \(c_i\) may be algebraic functions of the parameters. There is no assertion that they are constant, polynomial, or individually defined over \(K\).

Homogeneity of \(F\) makes the degree-three binary part independent of the parameters. Comparing that part of (6) gives

\[
F(X_1,X_2,0,\ldots,0)
=\prod_{i=1}^3(X_1+b_iX_2)\in k[X_1,X_2].
\tag{7}
\]

Substituting \(X_2=1\) shows that every \(-b_i\) is a root of a fixed monic polynomial over the algebraically closed field \(k\). Thus \(b_i\in k\subset K\). Every element of \(\operatorname{Gal}(\overline K/K)\) therefore fixes every \(b_i\) individually. On the other hand, it acts transitively on the normalized factors in (6). For any \(i,j\), choose an automorphism sending the \(i\)-th factor to the \(j\)-th factor; comparing their \(X_2\)-coefficients yields

\[
b_1=b_2=b_3=:b\in k.
\tag{8}
\]

The equality is exact, rather than equality up to conjugacy, because the entire constant field \(k\) already lies in \(K\).

Consider the fixed derivation

\[
D=\frac{\partial}{\partial X_2}
-b\frac{\partial}{\partial X_1}.
\tag{9}
\]

It treats \(\overline K\) as constants and annihilates every factor in (6), hence \(Df=0\). The inclusion

\[
k[T_3,\ldots,T_n,X_1,X_2]
\hookrightarrow\overline K[X_1,X_2]
\]

is injective, so this is the polynomial identity \(DF=0\) over \(k\). In the linear coordinates \(A=X_1+bX_2\), \(B=X_2\), the derivation is \(\partial/\partial B\). Characteristic zero then implies

\[
F\in k[A,T_3,\ldots,T_n],
\tag{10}
\]

independent of \(B\). The homogeneous projective hypersurface is therefore a geometric cone, a contradiction. Equivalently, the nonzero constant direction \((-b,1,0,\ldots,0)\) would lie in the kernel of every Hessian, contradicting the core's nondegenerate ample Hessian. This proves the lemma. ∎

The proof permits the fixed binary cubic in (7) to be a pure cube. It is the additional hypothetical reducibility of the generic binary fiber that forces the constant cone direction. No descent statement about the intercepts \(c_i\) is needed.

## One polynomial detects integral fibers

Return to a fixed rational decomposition adapted to \(L\). Clearing denominators gives an integral representative of the transformed cubic. Let

\[
f_t(X_1,X_2)=F(X_1,X_2,t_3,\ldots,t_n).
\]

After excluding finitely many primes, every \(f_t\) has degree exactly three: its degree-three binary part is the same fixed nonzero polynomial \(F(X_1,X_2,0,\ldots,0)\). We now produce a nonzero polynomial

\[
G(T_3,\ldots,T_n)\in\mathbf Z[T_3,\ldots,T_n]
\tag{11}
\]

such that, outside a fixed finite set of primes,

\[
G(t)\ne0
\quad\Longrightarrow\quad
f_t\text{ is geometrically integral over }\mathbf F_{p^a}.
\tag{12}
\]

Here is a direct construction. Homogenize the binary family by introducing \(Z\):

\[
\widetilde f_T(X_1,X_2,Z)
=F(X_1,X_2,T_3Z,\ldots,T_nZ).
\tag{13}
\]

Its coefficient vector is a polynomial function of \(T\). A fixed nonzero integer coefficient of the leading binary cubic remains nonzero after inverting that integer, so these vectors define points of the projective space \(\mathbf P^9\) of ternary cubics.

Over \(\mathbf Q\), the multiplication morphism

\[
\mathbf P^2\times\mathbf P^5\longrightarrow\mathbf P^9,
\qquad (\ell,Q)\longmapsto\ell Q
\tag{14}
\]

is proper. Its image is the closed locus of geometrically reducible ternary cubics: over an algebraically closed field, a reducible homogeneous cubic has a linear factor. Lemma 1 says that the generic point of the coefficient family (13) lies outside this closed locus. Homogenization preserves irreducibility here because the affine polynomial has degree exactly three.

Choose a homogeneous polynomial \(H\) with rational coefficients vanishing on the image of (14), but not on the generic coefficient vector of (13). Clear denominators. The relation \(H(\ell Q)=0\) is a polynomial identity in the coefficients of \(\ell\) and \(Q\); after clearing denominators it holds over \(\mathbf Z\), and hence over every retained finite field. Substitution of the coefficient vector of (13) into \(H\) gives a nonzero integer polynomial \(G(T)\). Thus \(G(t)\ne0\) excludes geometric reducibility of \(\widetilde f_t\), proving (12). Enlarge the exceptional-prime set to ensure that the reduction of \(G\) is nonzero.

Consequently, for every retained \(p\) and every \(q=p^a\), the number of bad parameter vectors is

\[
\#\{t\in\mathbf F_q^{n-2}:G(t)=0\}
\ll_{F,L}q^{n-3}.
\tag{15}
\]

This is the elementary polynomial zero count, with \(G\) fixed. No uniform statement across all rational choices of \(L\) is being used.

## Finite-field second moment

The rational coordinate change identifying \(W\) with the first two coordinate directions is invertible modulo every prime outside a finite set. Its dual change identifies

\[
L(\mathbf F_q)=\{v_1=v_2=0\}.
\]

Changing variables in the character sum preserves the pairing \(v\cdot x\). Multiplying the transformed polynomial by a scalar that is nonzero modulo \(p\) preserves its zero set. We may therefore prove (3) in these coordinates.

For \(t\in\mathbf F_q^{n-2}\), define

\[
\nu_q(t)=\#\{(x_1,x_2)\in\mathbf F_q^2:f_t(x_1,x_2)=0\}.
\tag{16}
\]

If \(G(t)\ne0\), this is the point count of a geometrically integral affine plane cubic. The standard degree-uniform Lang–Weil bound gives

\[
|\nu_q(t)-q|\ll q^{1/2}.
\tag{17}
\]

The ordinary primary source is [Lang–Weil, *Number of points of varieties in finite fields*, American Journal of Mathematics 76 (1954), Theorem 1](https://doi.org/10.2307/2372655). One may apply its projective curve estimate and remove at most three geometric points at infinity; the implied constant is uniform because the degree is fixed at three. If \(G(t)=0\), the polynomial \(f_t\) still has degree three and is nonzero. The elementary degree bound gives \(\nu_q(t)\le3q\), and hence \(|\nu_q(t)-q|\le4q\).

For \(v=(0,0,v')\in L(\mathbf F_q)\), orthogonality of the nontrivial character gives the exact identity

\[
T_{q,\psi}(0,0,v')
=\sum_{t\in\mathbf F_q^{n-2}}(\nu_q(t)-q)\psi(v'\cdot t).
\tag{18}
\]

Indeed, the subtracted constant has Fourier transform
\(q\sum_t\psi(v'\cdot t)=q^{n-1}\mathbf 1_{v'=0}\).
Applying orthogonality once more, including \(v'=0\), yields

\[
\sum_{v'\in\mathbf F_q^{n-2}}
|T_{q,\psi}(0,0,v')|^2
=q^{n-2}\sum_{t\in\mathbf F_q^{n-2}}|\nu_q(t)-q|^2.
\tag{19}
\]

There are at most \(q^{n-2}\) good fibers and \(O_{F,L}(q^{n-3})\) bad fibers by (15). Therefore the right-hand side of (19) is at most

\[
O_{F,L}\!\left(
q^{n-2}\bigl(q^{n-2}q+q^{n-3}q^2\bigr)
\right)
=O_{F,L}(q^{2n-3}).
\tag{20}
\]

The character enters only through orthogonality, so the bound is uniform in every nontrivial \(\psi\). The exceptional set was fixed before varying the extension degree \(a\). This proves (3).

## Exact downstream interface

The proof of [BBGW Proposition 9.5](https://arxiv.org/html/2610.08226v2#S9.Thmthm5) uses the second moment on a fixed rational codimension-two frequency space as its only arithmetic input specific to the absence of rational points. The other inputs there are mixed weights, uniform constructibility, the stated trace-function dichotomy, and the degree-versus-linear-span inequality. Retaining these ordinary inputs, its conclusion therefore applies to the present core cubic.

Explicitly, let \(V\subset\mathbf A^n_{\mathbf Q}\) be a geometrically irreducible affine cone of codimension \(r+1\) and degree \(d\). Let \(U\subset V\setminus\{0\}\) satisfy the precise smoothness, lissity, and uniformly bounded total-rank hypotheses of that proposition. Then either

\[
T_{p,\psi}(v)\ll_{F,V,U}p^{(n+r-2)/2}
\quad(v\in U(\mathbf F_p))
\tag{21}
\]

for every sufficiently large prime, or \(d\ge r+1\). To identify the role of (3), if \(d\le r\), the degree-versus-span bound puts \(V\) inside a rational linear space \(L\) of dimension \(n-2\). The alternative lower bound in the trace-function dichotomy has normalization \(p^{a(2n-2)}\). By (3), the corresponding normalized second moment on the larger space \(L\) is \(O_{F,L}(p^{-a})\), which tends to zero. This rules out that alternative. No hyperplane-section assertion from §4 enters this step.

For the usual prime exponential sum, the identity \(S_p(v)=pT_{p,e_p}(v)\) then gives

\[
d\le r\quad\Longrightarrow\quad
S_p(v)\ll_{F,V,U}p^{(n+r)/2}
\quad(v\in U(\mathbf F_p)).
\tag{22}
\]

For any fixed finite collection of such cones and rational frequency spaces, their exceptional-prime sets can be combined into one finite set. This is sufficient for the finite stratification applications that use Proposition 9.5, once the separate hypotheses constructing those strata have been established.

## Scope

The new result closes the pure-cube issue for every rational binary plane arising from an arbitrary fixed rational codimension-two frequency space. Its geometric input is exactly geometric integrality, nonconicality, and the absence of a rational projective line. It does not assume that rational points are absent from the cubic.

The rational contact-jump estimates involving arbitrary restricted cubics in §4 are supplied separately in [core-restricted-cubic.md](core-restricted-cubic.md). The [frequency-stratification transfer](core-frequency-stratification.md) and [localized counting theorem](core-localized-count.md) assemble this binary-fiber result with those estimates and the ordinary-dual count. Their [rank consequence](core-localized-rank.md) leaves the universal ample-degree problem and unrestricted deformation-finiteness problem open.
